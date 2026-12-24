"""Ovoids and spreads of GQ(4,2): 200 ovoids in W-orbits 40+160, no spread (K3147).

The 45 tritangent planes form the point graph of GQ(4,2) (SRG(45,12,3,3),
lines = the 27 K5s from K3146).

  * An ovoid is a set of 9 points meeting every line in exactly one point
    (= independent set of size 9 in the collinearity graph).
    Enumeration gives **200 ovoids**; W(E6) has two orbits: sizes **40 and 160**;
    each plane lies in 8 ovoids of the 40-orbit and 32 of the 160-orbit (total 40);
    orbit stabilizers have orders 51840/40=1296 and 51840/160=324.
  * A spread would be a set of 9 lines partitioning the 45 points, i.e. a
    9-column exact cover by line K5s.  Exhaustive exact-cover search finds
    **0 spreads**.

Writes output/gq_ovoids_spreads.json.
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
    adj = [0] * n
    for i in range(n):
        for j in range(n):
            if i != j and P[i] & P[j]:
                adj[i] |= 1 << j
    lines = []
    line_masks = []
    for l in range(27):
        s = sorted(j for j in range(n) if l in P[j])
        lines.append(s)
        line_masks.append(sum(1 << j for j in s))

    ALL = (1 << n) - 1
    ovoids = []

    def rec(R, Pset, need):
        if need == 0:
            ovoids.append(frozenset(R))
            return
        if Pset.bit_count() < need:
            return
        v = (Pset & -Pset).bit_length() - 1
        rec(R + [v], Pset & ~adj[v] & ~(1 << v), need - 1)
        rec(R, Pset & ~(1 << v), need)

    rec([], ALL, 9)
    # every ovoid must meet every line exactly once
    ovoid_line_ok = all(
        all(sum(1 for p in line if p in o) == 1 for line in lines)
        for o in ovoids)

    # W(E6) orbits on planes
    idx = {p: i for i, p in enumerate(P)}
    pact = []
    for g in e6.generators():
        pact.append([idx[frozenset(g[x] for x in P[i])] for i in range(n)])
    seen = set()
    orbits = []
    for o in ovoids:
        if o in seen:
            continue
        stack = [o]
        seen.add(o)
        orb = []
        while stack:
            x = stack.pop()
            orb.append(x)
            for a in pact:
                y = frozenset(a[i] for i in x)
                if y not in seen:
                    seen.add(y)
                    stack.append(y)
        orbits.append(orb)
    orbits_sorted = sorted(orbits, key=len)
    orbit_sizes = [len(o) for o in orbits_sorted]

    per_plane = []
    for orb in orbits_sorted:
        cnt = Counter()
        for o in orb:
            for p in o:
                cnt[p] += 1
        per_plane.append({"min": min(cnt.values()), "max": max(cnt.values()),
                          "values": sorted(set(cnt.values()))})

    # exact cover by lines = spread
    spread_count = [0]

    def dfs(covered, chosen, avail):
        if covered == ALL:
            if len(chosen) == 9:
                spread_count[0] += 1
            return
        if len(chosen) >= 9:
            return
        bestp = None
        bestl = None
        for p in range(n):
            if covered >> p & 1:
                continue
            cand = [li for li in avail if line_masks[li] >> p & 1]
            if bestp is None or len(cand) < len(bestl):
                bestp, bestl = p, cand
                if len(cand) == 0:
                    return
        for li in bestl:
            newavail = [x for x in avail if x != li
                        and not (line_masks[x] & line_masks[li])]
            dfs(covered | line_masks[li], chosen + [li], newavail)

    dfs(0, [], list(range(27)))

    checks = {
        "ovoid_count_200": len(ovoids) == 200,
        "all_ovoids_meet_every_line_once": ovoid_line_ok,
        "W_orbits_on_ovoids_40_160": orbit_sizes == [40, 160],
        "per_plane_40_orbit_8_160_orbit_32": (
            per_plane[0]["values"] == [8]
            and per_plane[1]["values"] == [32]),
        "total_ovoids_per_plane_40": sum(per_plane[i]["values"][0]
                                         for i in range(2)) == 40,
        "stabilizers_1296_and_324": (
            51840 // orbit_sizes[0] == 1296
            and 51840 // orbit_sizes[1] == 324),
        "no_spread": spread_count[0] == 0,
    }
    out = {
        "title": "GQ(4,2) ovoids and spreads: 200 ovoids in W-orbits 40+160, no spread",
        "num_ovoids": len(ovoids),
        "ovoid_examples": [sorted(o) for o in orbits_sorted[0][:2]]
                          + [sorted(o) for o in orbits_sorted[1][:2]],
        "W_orbit_sizes_on_ovoids": orbit_sizes,
        "ovoids_per_plane_by_orbit": per_plane,
        "stabilizer_orders": [51840 // k for k in orbit_sizes],
        "num_spreads": spread_count[0],
        "checks": checks,
    }
    with open(os.path.join(OUT, "gq_ovoids_spreads.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print("ovoids", len(ovoids), "W orbits", orbit_sizes,
          "per plane", per_plane, "spreads", spread_count[0])
    print("checks:", checks)
    assert all(checks.values()), [k for k, v in checks.items() if not v]
    return out


if __name__ == "__main__":
    main()
