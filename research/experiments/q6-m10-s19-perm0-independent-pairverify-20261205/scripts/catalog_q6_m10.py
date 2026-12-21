#!/usr/bin/env python3
"""catalog_q6_m10.py — independent construction of the q=6 circle catalog
for the 4 x 10 integer lattice: all circles through >= 6 lattice points,
built from scratch via Fraction circumcenters of point triples
(perpendicular-bisector intersection). No shared code with the published
search_mu6_census.js generateCircles (which uses the a+b product structure).

Usage: python3 catalog_q6_m10.py [<m>]   (default m=10)
Prints circle count and, with -v, each circle's per-row column masks.
"""
import sys
from fractions import Fraction
from itertools import combinations


def circumcenter(p1, p2, p3):
    (x1, y1), (x2, y2), (x3, y3) = p1, p2, p3
    d = 2 * (x1 * (y2 - y3) + x2 * (y3 - y1) + x3 * (y1 - y2))
    if d == 0:
        return None  # collinear
    a = x1 * x1 + y1 * y1
    b = x2 * x2 + y2 * y2
    c = x3 * x3 + y3 * y3
    ux = Fraction(a * (y2 - y3) + b * (y3 - y1) + c * (y1 - y2), d)
    uy = Fraction(a * (x3 - x2) + b * (x1 - x3) + c * (x2 - x1), d)
    return (ux, uy)


def catalog(m):
    pts = [(x, y) for y in range(4) for x in range(m)]
    circles = {}
    for p1, p2, p3 in combinations(pts, 3):
        cc = circumcenter(p1, p2, p3)
        if cc is None:
            continue
        ux, uy = cc
        r2 = (p1[0] - ux) ** 2 + (p1[1] - uy) ** 2
        key = (ux, uy, r2)
        if key in circles:
            continue
        on = frozenset(p for p in pts
                       if (p[0] - ux) ** 2 + (p[1] - uy) ** 2 == r2)
        circles[key] = on
    return [on for on in circles.values() if len(on) >= 6]


def main():
    m = int(sys.argv[1]) if len(sys.argv) > 1 else 10
    verbose = "-v" in sys.argv
    cat = catalog(m)
    print({"m": m, "circles_ge6": len(cat),
           "expected_published": {6: 17, 7: 24, 8: 35, 9: 46, 10: 61,
                                  11: 76, 12: 95, 13: 114, 14: 137,
                                  15: 162, 16: 191}.get(m)})
    if verbose:
        for on in cat:
            masks = []
            for y in range(4):
                mask = 0
                for (x, yy) in on:
                    if yy == y:
                        mask |= 1 << x
                masks.append(mask)
            print(sorted(on), [bin(mk) for mk in masks])


if __name__ == "__main__":
    main()
