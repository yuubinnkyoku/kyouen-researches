"""Bounded enumeration of the 2-ovoids of W(3,7), and which of them tile.

Repeated solving with a blocking clause enumerates 2-ovoids (100-point sets with
|S cap L| = 2 on every line).  Two questions:

  * how many are there, at least?
  * do they all belong to the BLP four-partition, or are some non-tiling?

The second question is the sharp one: `partition4.py` finds a 2-ovoid that has no
disjoint partner at all, so at least one non-tiling class exists.  This script
measures how prevalent each class is inside a bounded window.

Kept deliberately memory-light: solutions are compared pairwise afterwards, with
no all-pairs disjointness dictionary.
"""

from __future__ import annotations

import json
import time

from pysat.solvers import Minicard

import polar
from geom_path import FORMS, Geometry


def run(cap: int = 600, time_box: float = 150.0):
    g = Geometry(7, FORMS["01+23"])
    lines, n = g.lines, len(g.points)
    env = polar.build(7)
    pairs = polar.polar_pairs(env)
    found = []
    t0 = time.time()
    with Minicard(bootstrap_with=None, use_timer=True) as s:
        for L in lines:
            lits = [i + 1 for i in L]
            s.add_atmost(lits, 2)
            s.add_atmost([-v for v in lits], 6)
        for L, M in pairs:
            lits = [i + 1 for i in sorted(set(L) | set(M))]
            s.add_atmost(lits, 4)
            s.add_atmost([-v for v in lits], 12)
        while len(found) < cap and time.time() - t0 < time_box:
            if not s.solve():
                break
            model = s.get_model()
            found.append(frozenset(v - 1 for v in model if 0 < v <= n))
            # Exclude *exactly this set*.  A model literal `v` means `v` is true
            # and `-v` is false, so the negation of the whole assignment is
            # `-v` for every literal.  Restricting to point variables 1..n keeps
            # Minicard's internal cardinality auxiliaries out of the clause.
            block = [-v for v in model if 0 < abs(v) <= n]
            s.add_clause(block)
            if len(found) % 100 == 0:
                print("  enumerated", len(found), f"{time.time()-t0:.1f}s", flush=True)
    return g, found, round(time.time() - t0, 2)


def main() -> None:
    g, sets, secs = run()
    n = len(g.points)
    # each solution is a genuine 2-ovoid?
    genuine = sum(1 for S in sets if {sum(1 for x in L if x in S) for L in g.lines} == {2})
    # pairwise disjointness counts
    deg = [0] * len(sets)
    for i in range(len(sets)):
        for j in range(i + 1, len(sets)):
            if not (sets[i] & sets[j]):
                deg[i] += 1
                deg[j] += 1
    tiling = [i for i, d in enumerate(deg) if d > 0]
    isolated = [i for i, d in enumerate(deg) if d == 0]
    # any 4 pairwise disjoint?
    quad = None
    for i in range(len(sets)):
        if deg[i] == 0:
            continue
        for j in range(i + 1, len(sets)):
            if sets[i] & sets[j]:
                continue
            for k in range(j + 1, len(sets)):
                if (sets[i] | sets[j]) & sets[k]:
                    continue
                for l in range(k + 1, len(sets)):
                    if not ((sets[i] | sets[j] | sets[k]) & sets[l]):
                        quad = [i, j, k, l]
                        break
                if quad:
                    break
            if quad:
                break
        if quad:
            break
    out = {
        "enumerated": len(sets),
        "all_genuine_2ovoids": genuine == len(sets),
        "degenerate_count": len(sets) - genuine,
        "wall_seconds": secs,
        "has_disjoint_partner": len(tiling),
        "no_disjoint_partner": len(isolated),
        "disjoint_degree_hist": {int(d): deg.count(d) for d in sorted(set(deg))},
        "four_pairwise_disjoint_found": quad is not None,
        "four_indices": quad,
        "four_covers_all_points": (len(set().union(*[sets[i] for i in quad])) == n) if quad else None,
    }
    print(json.dumps({k: v for k, v in out.items()}, indent=1, sort_keys=True))
    with open("output/enum_2ovoids.json", "w") as fh:
        json.dump({**out, "solutions": [sorted(s) for s in sets]}, fh, indent=1, sort_keys=True)


if __name__ == "__main__":
    main()
