"""Enumerate the 2-ovoids of W(3,7).

A 2-ovoid is a 100-point set meeting every line in exactly 2 points.  Repeated
solving with a blocking clause enumerates them.  Two questions:

  * how many are there?
  * do they form the BLP four-partition, i.e. do four pairwise disjoint 2-ovoids
    cover all 400 points?

The second matters because K1649's local pattern cut ("at most one of the four
labelled pairs on a line can be doubled") needs a genuine four-partition of the
point set into 2-ovoids.
"""

from __future__ import annotations

import itertools
import json
import time

from pysat.solvers import Minicard

import polar
from geom_path import FORMS, Geometry


def enumerate_2ovoids(cap: int = 4000, time_box: float = 240.0, sym: bool = False):
    g = Geometry(7, FORMS["01+23"])
    lines = g.lines
    n = len(lines[0]) and len(g.points)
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
                return found, True, round(time.time() - t0, 2)
            model = s.get_model()
            S = tuple(sorted(v - 1 for v in model if 0 < v <= n))
            found.append(S)
            s.add_clause([-v for v in model if 0 < v <= n])
    return found, False, round(time.time() - t0, 2)


def main() -> None:
    sols, exhausted, secs = enumerate_2ovoids()
    sets = [set(s) for s in sols]
    # pairwise structure
    caps = [len(a & b) for a, b in itertools.combinations(sets, 2)]
    out = {
        "count": len(sols),
        "exhausted": exhausted,
        "wall_seconds": secs,
        "pairwise_intersection_hist": {int(v): caps.count(v) for v in sorted(set(caps))} if caps else {},
        "pairwise_disjoint_pairs": sum(1 for v in caps if v == 0),
    }
    # look for a four-partition by backtracking over disjointness only
    four = None
    disjoint = {i: [j for j in range(len(sets)) if j != i and not (sets[i] & sets[j])] for i in range(len(sets))}

    def extend(chosen):
        if len(chosen) == 4:
            return list(chosen) if len(set().union(*[sets[i] for i in chosen])) == 400 else None
        pool = range(len(sets)) if not chosen else disjoint[chosen[-1]]
        for j in pool:
            if chosen and j <= chosen[-1]:
                continue
            if chosen and any(sets[j] & sets[i] for i in chosen):
                continue
            r = extend(tuple(chosen) + (j,))
            if r:
                return r
        return None

    four = extend(())
    out["four_partition_found"] = four is not None
    out["four_partition_indices"] = four
    print(json.dumps(out, indent=1, sort_keys=True))
    with open("output/enum_2ovoids.json", "w") as fh:
        json.dump({**out, "solutions": [list(s) for s in sols]}, fh, indent=1, sort_keys=True)


if __name__ == "__main__":
    main()
