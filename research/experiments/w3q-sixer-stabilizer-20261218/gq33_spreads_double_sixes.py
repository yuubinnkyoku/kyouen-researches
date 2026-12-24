"""The 36 GQ(3,3) spreads and the 36 double sixes are isomorphic W(E6)-sets (K3169).

K3168 found 36 spreads of the GQ(3,3) on the 40 parallel classes, forming one
W(E6)-orbit of size 36.  The 36 double sixes of the cubic surface also form one
W(E6)-orbit of size 36.  We compute the permutation characters of W(E6) on both
sets (fixed counts for representatives of all 25 classes) and find them equal.

For a finite group, transitive G-sets G/H are isomorphic iff their permutation
characters are equal; hence the two 36-element W-sets are isomorphic (there is
a W-equivariant bijection between 36 spreads and 36 double sixes).

Writes output/gq33_spreads_double_sixes.json.
"""
import json
import os
import sys
import math
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
E6DIR = os.path.join(os.path.dirname(HERE), "w3q-e6-trace-set-20261217")
for _p in (E6DIR, HERE):
    if _p not in sys.path:
        sys.path.insert(0, _p)

import e6  # noqa: E402
from tritangent_fixed_counts import tritangent_planes  # noqa: E402

OUT = os.path.join(HERE, "output")


def cyc_type(g):
    n = len(g)
    seen = [False] * n
    out = []
    for i in range(n):
        if seen[i]:
            continue
        j = i
        c = 0
        while not seen[j]:
            seen[j] = True
            c += 1
            j = g[j]
        out.append(c)
    return tuple(sorted(out, reverse=True))


def order_of(g):
    o = 1
    for c in cyc_type(g):
        o = o * c // math.gcd(o, c)
    return o


def main():
    P = [frozenset(p) for p in tritangent_planes()]
    n = 45
    adjp = [0] * n
    for i in range(n):
        for j in range(n):
            if i != j and P[i] & P[j]:
                adjp[i] |= 1 << j
    ALL = (1 << n) - 1
    ovoids = []

    def rec(R, S, need):
        if need == 0:
            ovoids.append(frozenset(R))
            return
        if S.bit_count() < need:
            return
        v = (S & -S).bit_length() - 1
        rec(R + [v], S & ~adjp[v] & ~(1 << v), need - 1)
        rec(R, S & ~(1 << v), need)

    rec([], ALL, 9)
    idx = {p: i for i, p in enumerate(P)}
    G = list(e6.enumerate_group(e6.generators()))
    acts = [[idx[frozenset(g[x] for x in P[i])] for i in range(n)] for g in G]
    seen = set()
    orb40 = None
    orb_of = {}
    for o in ovoids:
        if o in seen:
            continue
        stack = [o]
        seen.add(o)
        orb = []
        while stack:
            x = stack.pop()
            orb.append(x)
            for a in acts:
                y = frozenset(a[i] for i in x)
                if y not in seen:
                    seen.add(y)
                    stack.append(y)
        for x in orb:
            orb_of[x] = len(orb)
        if len(orb) == 40:
            orb40 = orb
    V = sorted(orb40, key=lambda s: sorted(s))
    O = V[0]
    stab = [acts[gi] for gi in range(len(G))
            if frozenset(acts[gi][i] for i in O) == O]
    o4 = None
    for o in ovoids:
        if O & o:
            continue
        orb = {frozenset(a[i] for i in o) for a in stab}
        if len(orb) == 4:
            o4 = sorted(orb, key=lambda s: sorted(s))
            break
    base = [O] + o4
    parts = set()
    for a in acts:
        parts.add(frozenset(frozenset(a[i] for i in o) for o in base))
    parts = sorted(parts, key=lambda p: sorted(sorted(x) for x in p))
    m = 40
    o40 = [next(iter([o for o in p if orb_of[o] == 40])) for p in parts]
    o40_index = {o: i for i, o in enumerate(o40)}
    ld = json.load(open(os.path.join(OUT, "ovoid_parallel_class_lines.json"),
                        encoding="utf-8"))
    k4 = [tuple(sorted(c)) for c in ld["K4s"]]
    lm = [sum(1 << i for i in c) for c in k4]
    ALLM = (1 << m) - 1
    spreads = []

    def dfs(cov, ch, av):
        if cov == ALLM:
            if len(ch) == 10:
                spreads.append(frozenset(k4[i] for i in ch))
            return
        if len(ch) >= 10:
            return
        bp = None
        bl = None
        for p in range(m):
            if cov >> p & 1:
                continue
            cand = [i for i in av if lm[i] >> p & 1]
            if bp is None or len(cand) < len(bl):
                bp, bl = p, cand
                if not cand:
                    return
        for li in bl:
            na = [i for i in av if i != li and not (lm[i] & lm[li])]
            dfs(cov | lm[li], ch + [li], na)

    dfs(0, [], list(range(40)))
    # action of each g on class indices via o40
    act_cls = [[o40_index[frozenset(a[i] for i in o)] for o in o40]
               for a in acts]
    # class reps by (order, trace, line cycle type)
    fs = json.load(open(os.path.join(OUT, "field_spectrum.json"),
                        encoding="utf-8"))
    pc = {e["short_label"]: e for e in fs["per_class"]}
    labels = sorted(pc, key=lambda c: int(c[1:]))
    key2lab = {(pc[c]["order"], pc[c]["trace"],
                tuple(pc[c]["cycle_type_27"])): c for c in labels}
    oracle = e6.TraceOracle()
    reps = {}
    for gi, g in enumerate(G):
        ct = cyc_type(g)
        ordg = order_of(g)
        try:
            t = oracle.trace_num(g) // oracle.denom
        except Exception:
            continue
        lab = key2lab.get((ordg, t, ct))
        if lab is not None and lab not in reps:
            reps[lab] = gi
        if len(reps) == 25:
            break
    cen = json.load(open(os.path.join(OUT, "we6_set_census.json"),
                         encoding="utf-8"))
    ct_cen = cen["cycle_types"]
    spread_fixed = {}
    ds_fixed = {}
    for C in labels:
        gi = reps[C]
        ac = act_cls[gi]
        fx = 0
        for sp in spreads:
            img = frozenset(tuple(sorted(ac[i] for i in line))
                            for line in sp)
            if img == sp:
                fx += 1
        spread_fixed[C] = fx
        ds_fixed[C] = ct_cen["ds36"][C].count(1)
    equal = spread_fixed == ds_fixed
    checks = {
        "25_class_reps_found": len(reps) == 25,
        "36_spreads": len(spreads) == 36,
        "permutation_characters_equal_spreads_ds36": equal,
        "fixed_counts_list": sorted(spread_fixed.values()),
    }
    out = {
        "title": "36 GQ(3,3) spreads and 36 double sixes are isomorphic W(E6)-sets",
        "spread_fixed_counts": spread_fixed,
        "double_six_fixed_counts": ds_fixed,
        "checks": checks,
    }
    with open(os.path.join(OUT, "gq33_spreads_double_sixes.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print("equal", equal)
    if not equal:
        print("spreads", spread_fixed)
        print("ds", ds_fixed)
    print("checks:", checks)
    assert all(checks.values()), [k for k, v in checks.items() if not v]
    return out


if __name__ == "__main__":
    main()
