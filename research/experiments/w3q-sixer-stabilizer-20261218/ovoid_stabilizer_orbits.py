"""Orbits of S_40 (ovoid stabilizer, order 1296) on the 200 GQ(4,2) ovoids (K3161).

The 45 tritangent planes form GQ(4,2) with 200 ovoids (K3148), split into
W(E6)-orbits 40+160.  Fix a 40-orbit ovoid O; its stabilizer S_40 (order 1296,
K3149) acts on all 200 ovoids.  Orbits and intersection with O:

  size  1, |O∩O'|=9  : O itself
  size 12, |∩|=3     : the 12 SRG(40) neighbours
  size 27, |∩|=1     : the 27 distance-2 ovoids (K3155)
  size 108,|∩|=2     : 160-orbit part
  size 12, |∩|=6     : 160-orbit part
  size 4,  |∩|=0     : part of the 40 disjoint 160-orbit ovoids
  size 36, |∩|=0     : the other part

(sum 200).  The 40 disjoint ovoids split as 4+36; all other intersection
strata are single S_40-orbits.  Orbit stabilizer orders are 1296/size.

Writes output/ovoid_stabilizer_orbits.json.
"""
import json
import os
import sys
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
        if len(orb) == 40:
            orb40 = orb
    V = sorted(orb40, key=lambda s: sorted(s))
    O = V[0]
    stab = [acts[gi] for gi in range(len(G))
            if frozenset(acts[gi][i] for i in O) == O]
    # orbits of stab on all 200 ovoids (as plane-index sets)
    oset = set(ovoids)
    seen2 = set()
    orbits = []
    for o in ovoids:
        if o in seen2:
            continue
        orb = {frozenset(a[i] for i in o) for a in stab}
        assert orb <= oset
        orbits.append({
            "size": len(orb),
            "intersection_with_O": len(O & o),
            "representative": sorted(o),
            "stabilizer_order": len(stab) // len(orb),
        })
        seen2 |= orb
    orbits.sort(key=lambda r: (r["intersection_with_O"], r["size"]))
    dist = Counter((r["intersection_with_O"], r["size"]) for r in orbits)
    exp_dist = {(9, 1): 1, (3, 12): 1, (1, 27): 1, (2, 108): 1,
                (6, 12): 1, (0, 4): 1, (0, 36): 1}
    checks = {
        "seven_S40_orbits_total200": (
            len(orbits) == 7
            and sum(r["size"] for r in orbits) == 200),
        "distribution_1_12_27_108_12_4_36_by_intersection": (
            dict(dist) == exp_dist),
        "intersection0_splits_4_plus_36": (
            sorted(r["size"] for r in orbits
                   if r["intersection_with_O"] == 0) == [4, 36]),
        "other_intersection_strata_single_orbit": all(
            sum(1 for r in orbits
                if r["intersection_with_O"] == t) == 1
            for t in (1, 2, 3, 6, 9)),
        "stabilizer_orders": all(
            r["stabilizer_order"] * r["size"] == 1296 for r in orbits),
    }
    out = {
        "title": "S_40 orbits on the 200 GQ(4,2) ovoids",
        "O": sorted(O),
        "num_orbits": len(orbits),
        "orbits": orbits,
        "distribution": {"|intersection|,size": sorted(
            [[k[0], k[1], v] for k, v in dist.items()])},
        "checks": checks,
    }
    with open(os.path.join(OUT, "ovoid_stabilizer_orbits.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print("orbits", [(r["intersection_with_O"], r["size"],
                      r["stabilizer_order"]) for r in orbits])
    print("checks:", checks)
    assert all(checks.values()), [k for k, v in checks.items() if not v]
    return out


if __name__ == "__main__":
    main()
