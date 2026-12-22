"""Fixed tritangent-plane counts per W(E6) class (K2946).

A tritangent plane is a set of 3 pairwise-intersecting lines; for an intersecting pair
(l1,l2) the third line is l3 = h - l1 - l2 in the NS lattice (h = -K).  There are 45
tritangent planes.  For all 51840 elements of W(E6) we count fixed tritangent planes
(setwise) and fixed sixers, aggregate per (order, 27-line cycle type, trace) class.

Checks: counts are constant on each class; sum_g #fix(planes) = 45*1152 = 51840 = |G|.

Writes output/tritangent_fixed_counts.json.
"""
import json
import os
import sys
from collections import defaultdict
from math import gcd

HERE = os.path.dirname(os.path.abspath(__file__))
E6DIR = os.path.join(os.path.dirname(HERE), "w3q-e6-trace-set-20261217")
if E6DIR not in sys.path:
    sys.path.insert(0, E6DIR)
if HERE not in sys.path:
    sys.path.insert(0, HERE)

import e6  # noqa: E402
from sixer_fixed_counts import sixers, cycle_type  # noqa: E402


def tritangent_planes():
    ls = e6.lines()
    m = e6.meet_matrix()
    h = e6.h_class()
    idx = {tuple(v): i for i, v in enumerate(ls)}
    tri = set()
    for i in range(27):
        for j in range(i + 1, 27):
            if m[i][j] == 1:
                v = tuple(h[k] - ls[i][k] - ls[j][k] for k in range(7))
                k = idx.get(v)
                if k is not None:
                    tri.add(frozenset((i, j, k)))
    return sorted(tri, key=lambda s: sorted(s))


def main():
    planes = tritangent_planes()
    six = sixers()
    print("tritangent planes:", len(planes), "sixers:", len(six), flush=True)
    assert len(planes) == 45 and len(six) == 72

    group = e6.enumerate_group(e6.generators())
    oracle = e6.TraceOracle()
    stats = defaultdict(lambda: {"n": 0, "hist_planes": defaultdict(int),
                                 "hist_sixers": defaultdict(int)})
    tot_planes = tot_sixers = 0
    for perm in group:
        t = oracle.trace_num(perm)
        t //= oracle.denom
        ct = cycle_type(perm)
        npl = sum(1 for s in planes if {perm[i] for i in s} == s)
        nsx = sum(1 for s in six if {perm[i] for i in s} == s)
        tot_planes += npl
        tot_sixers += nsx
        st = stats[(ct, t)]
        st["n"] += 1
        st["hist_planes"][npl] += 1
        st["hist_sixers"][nsx] += 1

    assert tot_planes == 45 * 1152 == 51840
    assert tot_sixers == 51840

    def lcm(a, b):
        return a * b // gcd(a, b)

    rows = []
    for (ct, t), st in stats.items():
        order = 1
        for x in ct:
            order = lcm(order, x)
        assert len(st["hist_planes"]) == 1 and len(st["hist_sixers"]) == 1
        rows.append({"order": order, "cycle_type": list(ct), "trace": t, "n": st["n"],
                     "fixed_planes": list(st["hist_planes"])[0],
                     "fixed_sixers": list(st["hist_sixers"])[0]})
    rows.sort(key=lambda r: (r["order"], r["trace"], r["cycle_type"]))
    out = {"n_classes": len(rows), "n_planes": len(planes), "n_sixers": len(six),
           "group": len(group), "total_fixed_planes": tot_planes,
           "total_fixed_sixers": tot_sixers, "rows": rows}
    with open(os.path.join(HERE, "output", "tritangent_fixed_counts.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
    for r in rows:
        print(r["order"], "".join(map(str, r["cycle_type"]))[:20], "t", r["trace"],
              "planes", r["fixed_planes"], "sixers", r["fixed_sixers"], "n", r["n"])
    print("total planes", tot_planes, "total sixers", tot_sixers)


if __name__ == "__main__":
    main()
