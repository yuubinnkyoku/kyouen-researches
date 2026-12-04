#!/usr/bin/env python3
"""Independent exact derivation of the violation-circle catalogs.

4 x m, q=8 : all circles through >= 8 grid points (rows y=0..3, cols x=0..m-1)
3 x m, q=5 : all circles through >= 5 grid points (rows y=0..2)
3 x m, q=6 : all circles through >= 6 grid points
3 x m, q=4 : all circles through >= 4 grid points

Exact integer arithmetic only (no floating point): a circle is generated from 3
non-collinear grid points; membership is tested with the exact integer equation
A(x^2+y^2) + Bx + Cy + D = 0 (Fractions -> integer scaling).
"""
import json
from math import gcd
from itertools import combinations
from fractions import Fraction

def circle_key(p1, p2, p3):
    (x1, y1), (x2, y2), (x3, y3) = p1, p2, p3
    d12 = (x1 - x2) * (y1 - y3) - (x1 - x3) * (y1 - y2)
    if d12 == 0:
        return None  # collinear
    r1 = Fraction(-(x1**2 - x2**2) - (y1**2 - y2**2))
    r2 = Fraction(-(x1**2 - x3**2) - (y1**2 - y3**2))
    b = (r1 * (y1 - y3) - r2 * (y1 - y2)) / d12
    c = ((x1 - x2) * r2 - (x1 - x3) * r1) / d12
    d = Fraction(-x1**2 - y1**2) - b * x1 - c * y1
    den = (b.denominator * c.denominator * d.denominator)
    A = den
    B = int(b * den); C = int(c * den); D = int(d * den)
    for (x, y) in (p1, p2, p3):
        assert A*(x*x+y*y) + B*x + C*y + D == 0, "circle solve failed"
    return (A, B, C, D)

def norm_key(k):
    A, B, C, D = k
    g = gcd(gcd(abs(A), abs(B)), gcd(abs(C), abs(D)))
    if g == 0: g = 1
    A, B, C, D = A//g, B//g, C//g, D//g
    if A < 0 or (A == 0 and B < 0):
        A, B, C, D = -A, -B, -C, -D
    return (A, B, C, D)

def catalog(w, m, q):
    pts = [(x, y) for y in range(w) for x in range(m)]
    circles = {}
    for p1, p2, p3 in combinations(pts, 3):
        k = circle_key(p1, p2, p3)
        if k is None:
            continue
        k = norm_key(k)
        A, B, C, D = k
        on = [(x, y) for (x, y) in pts if A*(x*x+y*y) + B*x + C*y + D == 0]
        if len(on) >= q:
            rowmap = {}
            for (x, y) in on:
                rowmap.setdefault(y, []).append(x)
            key = json.dumps([rowmap.get(y, []) for y in range(w)])
            if key not in circles:
                circles[key] = {"eq": list(k), "pts": [rowmap.get(y, []) for y in range(w)], "n": len(on)}
    return list(circles.values())

def local_family_4xm(m):
    fam = []
    for s in range(0, m - 3):
        fam.append([[s+1, s+2], [s, s+3], [s, s+3], [s+1, s+2]])
    return fam

def main():
    out = {"four_row_q8": {}, "three_row_q5": {}, "three_row_q6": {}, "three_row_q4": {}}
    M4 = 24
    for m in range(1, M4 + 1):
        cat = catalog(4, m, 8)
        lf = local_family_4xm(m)
        match = sorted([json.dumps(c["pts"]) for c in cat]) == sorted(json.dumps(p) for p in lf)
        out["four_row_q8"][str(m)] = {
            "count": len(cat),
            "expected_local": max(0, m - 3),
            "is_exactly_local_family": match,
            "circles": [c["pts"] for c in cat] if m <= 16 else None,
        }
        print(f"4xm q8 m={m}: {len(cat)} circles, local-family match={match}", flush=True)
    M3 = 16
    for m in range(1, M3 + 1):
        cat4 = catalog(3, m, 4)
        out["three_row_q4"][str(m)] = {"count": len(cat4), "circles": [c["pts"] for c in cat4]}
        print(f"3xm q4 m={m}: {len(cat4)} circles (>=4 pts)", flush=True)
    for m in range(1, M3 + 1):
        cat5 = catalog(3, m, 5)
        cat6 = catalog(3, m, 6)
        out["three_row_q5"][str(m)] = {"count": len(cat5), "circles": [c["pts"] for c in cat5]}
        out["three_row_q6"][str(m)] = {"count": len(cat6), "circles": [c["pts"] for c in cat6]}
        print(f"3xm q5 m={m}: {len(cat5)} circles (>=5 pts); q6: {len(cat6)} (>=6 pts)", flush=True)
    with open("output/catalogs_exact.json", "w") as f:
        json.dump(out, f, indent=1)
    print("written output/catalogs_exact.json")

if __name__ == "__main__":
    main()
