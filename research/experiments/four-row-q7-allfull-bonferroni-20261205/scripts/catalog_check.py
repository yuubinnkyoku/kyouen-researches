#!/usr/bin/env python3
# catalog_check.py — INDEPENDENT catalog verification for the ALL-FULL
# level (q=7, 4 x m), used to extend the Bonferroni theorem's unconditional
# range to m = 19, 20 (cells whose N(m,24) is not yet computed).  The
# catalog is built by exhaustive three-point circumcircles (build_catalog
# taken VERBATIM from the published count_allfull.py, itself taken from
# census_stage2.py): every triple of board points determines a
# Fraction circumcenter; the full point set of each circle is then read
# off the board.  This is complete by construction (any circle with >= 7
# board points contains a triple).  For each m in argv, checks:
#   (a) the catalog has exactly m-3 circles,
#   (b) every circle has exactly 8 board points,
#   (c) every circle has exactly 2 points in each of the 4 rows,
# and emits one JSON line per m with the sorted point sets (y*m+x).
#   python3 catalog_check.py 19 20
import sys, json
from fractions import Fraction
from itertools import combinations

def build_catalog(m):
    pts = [(x, y) for y in range(4) for x in range(m)]
    circles = {}
    for p, q, r in combinations(pts, 3):
        d = (q[0]-p[0])*(r[1]-p[1]) - (q[1]-p[1])*(r[0]-p[0])
        if d == 0:
            continue
        ax, ay = p; bx, by = q; cx, cy = r
        d2 = 2*(ax*(by-cy) + bx*(cy-ay) + cx*(ay-by))
        ux = ((ax*ax+ay*ay)*(by-cy) + (bx*bx+by*by)*(cy-ay) + (cx*cx+cy*cy)*(ay-by)) / d2
        uy = ((ax*ax+ay*ay)*(cx-bx) + (bx*bx+by*by)*(ax-cx) + (cx*cx+cy*cy)*(bx-ax)) / d2
        r2 = (ax-ux)**2 + (ay-uy)**2
        circles.setdefault((ux, uy, r2), set()).update([p, q, r])
    fam = set()
    for (ux, uy, r2), _ in circles.items():
        full = frozenset((x, y) for (x, y) in pts if (x-ux)**2 + (y-uy)**2 == r2)
        if len(full) >= 7:
            fam.add(full)
    return [frozenset(c) for c in fam]

def main():
    for arg in sys.argv[1:]:
        m = int(arg)
        cat = build_catalog(m)
        NC = len(cat)
        sets = sorted(sorted(y * m + x for (x, y) in c) for c in cat)
        ok_count = (NC == m - 3)
        ok_8 = all(len(c) == 8 for c in cat)
        ok_rows = all(
            sum(1 for (x, y) in c if y == row) == 2
            for c in cat for row in range(4)
        )
        print(json.dumps({"mode": "catalog_check", "impl": "python",
                          "m": m, "NC": NC, "expected_NC": m - 3,
                          "ok_count": ok_count, "all_8_points": ok_8,
                          "two_per_row": ok_rows, "circles": sets}))
        if not (ok_count and ok_8 and ok_rows):
            sys.exit(1)

main()
