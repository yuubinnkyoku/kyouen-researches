"""GQ(3,3) from the 40 parallel classes: no ovoids (alpha=7), 36 spreads, W-orbits (K3168).

The parallel-class graph is SRG(40,12,2,4)=GQ(3,3) point graph with 40 lines
(K4s) (K3166/K3167).  On this GQ(3,3):

  * maximum independent set size alpha = 7 (so no ovoid of size st+1=10);
  * spreads (partitions of the 40 points into 10 disjoint lines) = 36;
  * W(E6) acts on the 36 spreads; we compute the orbits (via the natural
    bijection class -> 40-orbit ovoid).

Writes output/gq33_spreads_ovoids.json.
"""
import json
import os
import sys
import time
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
E6DIR = os.path.join(os.path.dirname(HERE), "w3q-e6-trace-set-20261217")
for _p in (E6DIR, HERE):
    if _p not in sys.path:
        sys.path.insert(0, _p)

import e6  # noqa: E402
from tritangent_fixed_counts import tritangent_planes  # noqa: E402

OUT = os.path.join(HERE, "output")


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
    m = len(parts)
    o40 = [next(iter([o for o in p if orb_of[o] == 40])) for p in parts]
    o40_index = {o: i for i, o in enumerate(o40)}
    # load K4 lines (class indices) from K3167
    lines_data = json.load(open(os.path.join(
        OUT, "ovoid_parallel_class_lines.json"), encoding="utf-8"))
    k4 = [tuple(sorted(c)) for c in lines_data["K4s"]]
    line_masks = [sum(1 << i for i in c) for c in k4]
    # adjacency from lines
    adj = [0] * m
    for c in k4:
        for a in c:
            for b in c:
                if a != b:
                    adj[a] |= 1 << b
    # alpha via branch-and-bound
    best = [0]

    def mis(R, S):
        if len(R) + S.bit_count() <= best[0]:
            return
        if S == 0:
            best[0] = max(best[0], len(R))
            return
        v = (S & -S).bit_length() - 1
        mis(R + [v], S & ~adj[v] & ~(1 << v))
        mis(R, S & ~(1 << v))

    mis([], (1 << m) - 1)
    ALLM = (1 << m) - 1
    spreads = []

    def dfs(cov, chosen, avail):
        if cov == ALLM:
            if len(chosen) == 10:
                spreads.append(frozenset(k4[i] for i in chosen))
            return
        if len(chosen) >= 10:
            return
        bp = None
        bl = None
        for p in range(m):
            if cov >> p & 1:
                continue
            cand = [i for i in avail if line_masks[i] >> p & 1]
            if bp is None or len(cand) < len(bl):
                bp, bl = p, cand
                if len(cand) == 0:
                    return
        for li in bl:
            na = [i for i in avail if i != li
                  and not (line_masks[i] & line_masks[li])]
            dfs(cov | line_masks[li], chosen + [li], na)

    dfs(0, [], list(range(len(k4))))
    # W action on classes via o40
    act_cls = []
    for a in acts:
        act_cls.append([o40_index[frozenset(a[i] for i in o)] for o in o40])
    seenS = set()
    spread_orbits = []
    for sp in spreads:
        if sp in seenS:
            continue
        stack = [sp]
        seenS.add(sp)
        orb = []
        while stack:
            x = stack.pop()
            orb.append(x)
            for ac in act_cls:
                y = frozenset(tuple(sorted(ac[i] for i in line))
                              for line in x)
                if y not in seenS:
                    seenS.add(y)
                    stack.append(y)
        spread_orbits.append(orb)
    orbit_sizes = sorted(len(o) for o in spread_orbits)
    checks = {
        "alpha_7_no_ovoid": best[0] == 7,
        "36_spreads": len(spreads) == 36,
        "spread_size_10_partition_40": all(
            len(sp) == 10 and len(set().union(*sp)) == 40
            for sp in spreads),
        "W_orbits_on_spreads": orbit_sizes,
    }
    out = {
        "title": "GQ(3,3) on the 40 parallel classes: alpha7, 36 spreads, W-orbits",
        "alpha": best[0],
        "num_spreads": len(spreads),
        "num_spreads_by_orbit": orbit_sizes,
        "checks": checks,
    }
    with open(os.path.join(OUT, "gq33_spreads_ovoids.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print("alpha", best[0], "spreads", len(spreads), "orbits", orbit_sizes)
    print("checks:", checks)
    assert all(checks.values()), [k for k, v in checks.items() if not v]
    return out


if __name__ == "__main__":
    main()
