"""Dump the q = 7 geometry built by geom_from_scratch.py, plus elementary checks.

Writes runs/geometry_q7.json with the point list (normalised coordinate tuples),
the 400 isotropic lines (as index lists) and the spread.  Also checks the
pair-count identity: every pair of distinct points spans at most one line, so
the number of collinear pairs must be 400 * C(8,2) = 11,200, and the number of
non-collinear pairs C(400,2) - 11,200 = 68,600.
"""

import json
import sys
from itertools import combinations

import geom_from_scratch as G


def main():
    q = 7
    pts, lines = G.build_isotropic_lines(q)
    inc = G.incidence(len(pts), lines)
    spread, log = G.build_spread(len(pts), lines, inc, q)
    v = len(pts)
    assert v == (q + 1) * (q * q + 1) == 400
    assert len(lines) == 400
    assert all(len(l) == q + 1 for l in lines)
    assert all(len(a) == q + 1 for a in inc)

    pairs = set()
    for l in lines:
        for a, b in combinations(l, 2):
            pairs.add((a, b))
    assert len(pairs) == 400 * 28, "a pair must not lie on two lines"
    noncol = v * (v - 1) // 2 - len(pairs)

    covered = set()
    for li in spread:
        covered.update(lines[li])
    assert len(covered) == v and sum(len(lines[li]) for li in spread) == v

    out = {
        "q": q,
        "points_normalised_coordinates": [list(p) for p in pts],
        "lines": [list(l) for l in lines],
        "spread_line_ids": list(spread),
        "counts": {
            "points": v, "lines": len(lines),
            "points_per_line": q + 1, "lines_per_point": q + 1,
            "incidences": sum(len(l) for l in lines),
            "collinear_pairs": len(pairs),
            "noncollinear_pairs": noncol,
            "spread_size": len(spread),
        },
        "spread_construction_log": log,
    }
    with open("runs/geometry_q7.json", "w", encoding="utf-8") as f:
        json.dump(out, f)
    print(json.dumps(out["counts"], indent=1))
    print("spread construction log:", json.dumps(log))
    return 0


if __name__ == "__main__":
    sys.exit(main())
