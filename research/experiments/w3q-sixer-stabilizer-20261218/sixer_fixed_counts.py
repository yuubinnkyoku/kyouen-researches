"""Fixed-sixer counts per W(E6) class — is 'S6 class' exactly 'fixes a sixer'? (K2945)

A sixer is a set of 6 pairwise disjoint lines (72 of them; stabiliser S6 of order 720).
A class is an S6 class iff some (equiv. every) element of it fixes some sixer setwise.
We enumerate W(E6) (51840 permutations on the 27 lines, e6.enumerate_group), compute
trace (TraceOracle), 27-line cycle type, and the number of sixers fixed setwise.

Writes output/sixer_fixed_counts.json and compares with the 11 classes of model["orbits"].
"""
import json
import os
import sys
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
E6DIR = os.path.join(os.path.dirname(HERE), "w3q-e6-trace-set-20261217")
if E6DIR not in sys.path:
    sys.path.insert(0, E6DIR)

import e6  # noqa: E402


def sixers(ls=None):
    ls = ls or e6.lines()
    n = len(ls)
    meet = e6.meet_matrix()
    adj = [[j for j in range(n) if j != i and meet[i][j] == 0] for i in range(n)]
    out = []

    def rec(chosen, cand):
        if len(chosen) == 6:
            out.append(frozenset(chosen))
            return
        for idx, v in enumerate(cand):
            nxt = [w for w in cand[idx + 1:] if w in adj_set[v]]
            if len(chosen) + 1 + len(nxt) < 6:
                continue
            rec(chosen + [v], nxt)

    adj_set = [set(a) for a in adj]
    rec([], list(range(n)))
    return sorted(set(out), key=lambda s: sorted(s))


def cycle_type(perm):
    seen = [False] * 27
    cyc = []
    for i in range(27):
        if not seen[i]:
            j = i
            ln = 0
            while not seen[j]:
                seen[j] = True
                j = perm[j]
                ln += 1
            cyc.append(ln)
    return tuple(sorted(cyc, reverse=True))


def main():
    six = sixers()
    print("sixers:", len(six), flush=True)
    assert len(six) == 72
    sg = [set(s) for s in six]

    gens = e6.generators()
    group = e6.enumerate_group(gens)
    print("group:", len(group), flush=True)
    assert len(group) == 51840
    oracle = e6.TraceOracle()

    stats = defaultdict(lambda: {"n": 0, "with_fixed": 0, "fixed_hist": defaultdict(int)})
    total_fixed = 0
    for perm in group:
        t = oracle.trace_num(perm)
        assert t % oracle.denom == 0
        t //= oracle.denom
        ct = cycle_type(perm)
        k = (len(ct), ct, t)  # "order" here just key placeholder; recompute below
        nfix = 0
        for s in sg:
            if {perm[i] for i in s} == s:
                nfix += 1
        total_fixed += nfix
        st = stats[(ct, t)]
        st["n"] += 1
        st["fixed_hist"][nfix] += 1
        if nfix > 0:
            st["with_fixed"] += 1

    assert total_fixed == len(group) * 1  # sum_g #fix(g) = 72*720 = |G|
    # order of a permutation = lcm of its cycle lengths
    from math import gcd

    def lcm(a, b):
        return a * b // gcd(a, b)

    rows = []
    for (ct, t), st in stats.items():
        order = 1
        for x in ct:
            order = lcm(order, x)
        rows.append({"order": order, "cycle_type": list(ct), "trace": t,
                     "n": st["n"], "with_fixed_sixer": st["with_fixed"],
                     "fixed_hist": {str(k): v for k, v in sorted(st["fixed_hist"].items())}})
    rows.sort(key=lambda r: (r["order"], r["trace"], r["cycle_type"]))
    s6 = {(x["order"], tuple(sorted(x["cycle_type_on_27_lines"], reverse=True)), x["trace"])
          for x in json.load(open(os.path.join(HERE, "output", "model.json")))["orbits"]}
    match = 0
    for r in rows:
        k = (r["order"], tuple(r["cycle_type"]), r["trace"])
        r["is_s6_from_orbits"] = k in s6
        r["has_fixed_sixer"] = r["with_fixed_sixer"] > 0
        assert r["has_fixed_sixer"] == (k in s6), (k, r["with_fixed_sixer"])
        match += 1
    out = {"n_classes": len(rows), "n_sixers": len(six), "group": len(group),
           "total_fixed_sum": total_fixed, "all_match_orbits": match == len(rows),
           "rows": rows}
    with open(os.path.join(HERE, "output", "sixer_fixed_counts.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
    print("classes:", len(rows), "match orbits:", match == len(rows))
    for r in rows:
        print(r["order"], "".join(map(str, r["cycle_type"]))[:20], "t", r["trace"],
              "with_fixed", r["with_fixed_sixer"], "/", r["n"],
              "hist", r["fixed_hist"], "S6" if r["is_s6_from_orbits"] else "")
    print("total fixed", total_fixed, "== group", len(group))


if __name__ == "__main__":
    main()
