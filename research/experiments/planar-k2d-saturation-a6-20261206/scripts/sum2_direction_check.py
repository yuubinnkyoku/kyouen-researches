#!/usr/bin/env python3
# sum2_direction_check.py — empirical verification of the ANY-DIRECTION Sum2 lemma.
#
# Lemma (proved separately in K1785): let (p,q) be a primitive direction and
# L_c : qx - py = c its parallel lines. If A,B lie on L_c1, C,D on L_c2 (c1 != c2)
# and s_A+s_B = s_C+s_D where s = px+qy, then A,B,C,D are concyclic.
#
# This script enumerates, for several grids and all canonical primitive directions
# with |p|,|q| <= 3, every cross-line pair-of-pairs with equal s-sums and checks
# concyclicity with exact Fraction arithmetic (explicit circumcenter; A,B,C are
# never collinear because C is off the line L_c1 through A,B). It reports the
# number of instances checked and violations found.
#
# Usage: python3 sum2_direction_check.py <out.json>
import json, sys
from fractions import Fraction
from itertools import combinations

GRIDS = [(4, 9), (5, 11), (5, 12), (6, 12), (6, 13)]
DIRS = [(1, 0), (0, 1), (1, 1), (1, -1), (1, 2), (2, 1), (1, -2), (2, -1), (1, 3), (3, 1), (1, -3), (3, -1)]

def circumcenter(p1, p2, p3):
    (x1, y1), (x2, y2), (x3, y3) = p1, p2, p3
    a11, a12 = 2 * (x2 - x1), 2 * (y2 - y1)
    a21, a22 = 2 * (x3 - x1), 2 * (y3 - y1)
    b1 = Fraction(x2 * x2 + y2 * y2 - x1 * x1 - y1 * y1)
    b2 = Fraction(x3 * x3 + y3 * y3 - x1 * x1 - y1 * y1)
    det = Fraction(a11 * a22 - a12 * a21)
    if det == 0:
        return None
    return (b1 * a22 - b2 * a12) / det, (a11 * b2 - a21 * b1) / det

def main():
    out = {"grids": [], "total_instances": 0, "violations": 0}
    for (a, m) in GRIDS:
        pts = [(x, y) for y in range(m) for x in range(a)]
        for (p, q) in DIRS:
            lines = {}
            for pt in pts:
                lines.setdefault(q * pt[0] - p * pt[1], []).append(pt)
            # pair sums per line
            bysum = {}  # s_sum -> list of (c, (A,B))
            for c, lp in lines.items():
                for A, B in combinations(lp, 2):
                    ssum = p * (A[0] + B[0]) + q * (A[1] + B[1])
                    bysum.setdefault(ssum, []).append((c, (A, B)))
            inst = 0
            bad = 0
            for ssum, lst in bysum.items():
                if len(lst) < 2:
                    continue
                for (c1, pr1), (c2, pr2) in combinations(lst, 2):
                    if c1 == c2:
                        continue
                    A, B = pr1
                    C, D = pr2
                    inst += 1
                    o = circumcenter(A, B, C)
                    ok = False
                    if o is not None:
                        cx, cy = o
                        r2 = [(X - cx) ** 2 + (Y - cy) ** 2 for (X, Y) in (A, B, C, D)]
                        ok = r2[0] == r2[1] == r2[2] == r2[3]
                    if not ok:
                        bad += 1
                        if bad <= 5:
                            out.setdefault("examples", []).append(
                                {"a": a, "m": m, "dir": [p, q], "pts": [A, B, C, D]})
            out["grids"].append({"a": a, "m": m, "dir": [p, q], "instances": inst, "violations": bad})
            out["total_instances"] += inst
            out["violations"] += bad
    out["pass"] = out["violations"] == 0
    with open(sys.argv[1], 'w') as f:
        json.dump(out, f, indent=1)
    print(json.dumps({"total_instances": out["total_instances"], "violations": out["violations"], "pass": out["pass"]}))

main()
