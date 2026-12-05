#!/usr/bin/env python3
"""catalog_check_q7.py — independent Python (Fraction) census of all circles
through >= 7 grid points of the 4 x m integer lattice, and verification that
they are exactly the m-3 local 8-point circles C_t
(rows 0,3 -> cols t+1,t+2; rows 1,2 -> cols t,t+3).

Independent of wall_q7_dp.js: circumcenter via Fraction perpendicular
bisectors, membership via squared-distance equality, no shared code.

Usage: python3 catalog_check_q7.py <m> [<m> ...]
"""
import sys
from fractions import Fraction
from math import comb


def circumcircle(p1, p2, p3):
    (x1, y1), (x2, y2), (x3, y3) = p1, p2, p3
    d = 2 * (x1 * (y2 - y3) + x2 * (y3 - y1) + x3 * (y1 - y2))
    if d == 0:
        return None  # collinear
    a = x1 * x1 + y1 * y1
    b = x2 * x2 + y2 * y2
    c = x3 * x3 + y3 * y3
    ux = Fraction(a * (y2 - y3) + b * (y3 - y1) + c * (y1 - y2), d)
    uy = Fraction(a * (x3 - x2) + b * (x1 - x3) + c * (x2 - x1), d)
    r2 = (x1 - ux) ** 2 + (y1 - uy) ** 2
    return (ux, uy, r2)


def raw_catalog(m):
    pts = [(x, y) for y in range(4) for x in range(m)]
    n = len(pts)
    circles = {}
    for i in range(n):
        for j in range(i + 1, n):
            for k in range(j + 1, n):
                c = circumcircle(pts[i], pts[j], pts[k])
                if c is None:
                    continue
                if c in circles:
                    continue
                ux, uy, r2 = c
                on = [p for p in pts if (p[0] - ux) ** 2 + (p[1] - uy) ** 2 == r2]
                circles[c] = on
    return [on for on in circles.values() if len(on) >= 7]


def expected_local(m):
    exp = []
    for t in range(m - 3):
        s = set()
        for y in (0, 3):
            for x in (t + 1, t + 2):
                s.add((x, y))
        for y in (1, 2):
            for x in (t, t + 3):
                s.add((x, y))
        exp.append(frozenset(s))
    return exp


def main():
    for m in map(int, sys.argv[1:]):
        got = [frozenset(pts_) for pts_ in raw_catalog(m)]
        exp = expected_local(m)
        gotset, expset = set(got), set(exp)
        missing = expset - gotset
        extra = gotset - expset
        all8 = all(len(g) == 8 for g in got)
        ok = (
            not missing and not extra and all8
            and len(got) == m - 3 == len(exp)
        )
        print({
            "m": m, "circles_ge7": len(got), "expected_local": m - 3,
            "all_8_points": all8, "missing": len(missing), "extra": len(extra),
            "characterization_pass": ok,
        })


if __name__ == "__main__":
    main()
