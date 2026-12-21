"""Extract the four-partition of W(3,7) into 2-ovoids, and the K1649 local cut.

Iterated solving is much cheaper than enumerating every 2-ovoid: find one, force
it out, find the next.  Four disjoint 2-ovoids cover all 400 points.

The point of getting the partition is K1649's local pattern cut.  Every line
carries 8 points, which the four 2-ovoids split into four labelled *pairs*
({p : p in L cap P_i}).  A 3-ovoid takes 3 of those 8 points, so with four pairs
of size 2 the only shapes are (2,1,0,0) and (1,1,1,0): **at most one pair can be
doubled**.  That is implied by the line conditions, so it is safe to add.
"""

from __future__ import annotations

import json

from pysat.solvers import Minicard

import polar
from geom_path import FORMS, Geometry


def base_solver(g, pairs, m):
    s = Minicard(bootstrap_with=None, use_timer=True)
    for L in g.lines:
        lits = [i + 1 for i in L]
        s.add_atmost(lits, m)
        s.add_atmost([-v for v in lits], g.q + 1 - m)
    for L, M in pairs:
        lits = [i + 1 for i in sorted(set(L) | set(M))]
        s.add_atmost(lits, 2 * m)
        s.add_atmost([-v for v in lits], 2 * (g.q + 1) - 2 * m)
    return s


def four_partition(q: int = 7):
    g = Geometry(q, FORMS["01+23"])
    env = polar.build(q)
    pairs = polar.polar_pairs(env)
    n = len(g.points)
    parts = []
    with base_solver(g, pairs, 2) as s:
        for _ in range(4):
            assert s.solve(), "no further disjoint 2-ovoid"
            model = s.get_model()
            S = sorted(v - 1 for v in model if 0 < v <= n)
            parts.append(S)
            for v in model:
                if 0 < v <= n:
                    s.add_clause([-v])
        # a fifth must not exist
        fifth = s.solve()
    return g, parts, fifth


def main() -> None:
    g, parts, fifth = four_partition(7)
    out = {
        "part_sizes": [len(p) for p in parts],
        "disjoint": all(not (set(a) & set(b)) for i, a in enumerate(parts) for b in parts[i + 1:]),
        "union_size": len(set().union(*[set(p) for p in parts])),
        "fifth_disjoint_2ovoid_exists": fifth,
    }
    # verify each part is a genuine 2-ovoid
    ok = []
    for p in parts:
        Sp = set(p)
        loads = {sum(1 for x in L if x in Sp) for L in g.lines}
        ok.append(loads == {2})
    out["each_part_is_2ovoid"] = ok

    # K1649 cut: on each line the 4 parts give 4 pairs, at most one doubled.
    part_of = {}
    for i, p in enumerate(parts):
        for x in p:
            part_of[x] = i
    doubled_counts = {}
    for L in g.lines:
        sizes = [0, 0, 0, 0]
        for x in L:
            sizes[part_of[x]] += 1
        doubled_counts[tuple(sorted(sizes))] = doubled_counts.get(tuple(sorted(sizes)), 0) + 1
    out["line_pair_size_shapes"] = {str(k): v for k, v in doubled_counts.items()}
    print(json.dumps(out, indent=1, sort_keys=True))
    with open("output/partition4.json", "w") as fh:
        json.dump({**out, "parts": parts}, fh, indent=1, sort_keys=True)


if __name__ == "__main__":
    main()
