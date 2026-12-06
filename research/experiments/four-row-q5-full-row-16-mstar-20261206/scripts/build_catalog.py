#!/usr/bin/env python3
"""Build the exact circle catalog for the 4 x m grid (q=5 lane).

A catalog circle = a circle through >= 5 grid points of the 4 x m board.
Circles are normalized as A(x^2+y^2) + Bx + Cy + D = 0 with A > 0,
gcd(A,B,C,D) = 1 (integer, sign-normalized) so that equality is exact.

Output: JSON {m: {n, match, circles: [rows x columns]}}
Published census (K1641, machine-verified both implementations):
m=4..20 -> 5,10,17,28,39,62,85,112,139,170,209,250,287,328,375,434,487
"""
import json
import sys
from math import gcd
from itertools import combinations

PUBLISHED = {4: 5, 5: 10, 6: 17, 7: 28, 8: 39, 9: 62, 10: 85, 11: 112,
             12: 139, 13: 170, 14: 209, 15: 250, 16: 287, 17: 328,
             18: 375, 19: 434, 20: 487}


def circle_through(p1, p2, p3):
    """Return (A,B,C,D) integers, A>0, gcd=1, of circle through 3 points, or None if collinear."""
    x1, y1 = p1; x2, y2 = p2; x3, y3 = p3
    a = (x1*x1 + y1*y1, x1, y1, 1)
    b = (x2*x2 + y2*y2, x2, y2, 1)
    c = (x3*x3 + y3*y3, x3, y3, 1)
    def det3(r1, r2, r3, cols):
        (a0, a1, a2, a3) = r1; (b0, b1, b2, b3) = r2; (c0, c1, c2, c3) = r3
        if cols == (1, 2, 3):
            m = [[a1, a2, a3], [b1, b2, b3], [c1, c2, c3]]
        elif cols == (0, 2, 3):
            m = [[a0, a2, a3], [b0, b2, b3], [c0, c2, c3]]
        elif cols == (0, 1, 3):
            m = [[a0, a1, a3], [b0, b1, b3], [c0, c1, c3]]
        else:
            m = [[a0, a1, a2], [b0, b1, b2], [c0, c1, c2]]
        return (m[0][0]*(m[1][1]*m[2][2] - m[1][2]*m[2][1])
                - m[0][1]*(m[1][0]*m[2][2] - m[1][2]*m[2][0])
                + m[0][2]*(m[1][0]*m[2][1] - m[1][1]*m[2][0]))
    A = det3(a, b, c, (1, 2, 3))
    B = -det3(a, b, c, (0, 2, 3))
    C = det3(a, b, c, (0, 1, 3))
    D = -det3(a, b, c, (0, 1, 2))
    if A == 0:
        return None  # collinear triple
    g = gcd(gcd(gcd(abs(A), abs(B)), abs(C)), abs(D))
    if g > 1:
        A //= g; B //= g; C //= g; D //= g
    if A < 0:
        A, B, C, D = -A, -B, -C, -D
    return (A, B, C, D)


def build(m):
    pts = [(c, y) for y in range(4) for c in range(m)]
    seen = {}
    for p1, p2, p3 in combinations(pts, 3):
        r = circle_through(p1, p2, p3)
        if r is None:
            continue
        seen.setdefault(r, None)
    circles = []
    for r in sorted(seen.keys()):
        A, B, C, D = r
        on = [(x, y) for (x, y) in pts if A*(x*x + y*y) + B*x + C*y + D == 0]
        if len(on) >= 5:
            circles.append(on)
    return circles


def main():
    out = {}
    for m in [int(a) for a in sys.argv[1:]] or list(range(4, 21)):
        circles = build(m)
        pub = PUBLISHED.get(m)
        ok = (pub is None) or (pub == len(circles))
        print(f"m={m}: catalog={len(circles)} published={pub} {'MATCH' if ok else 'MISMATCH'}")
        cl = []
        for on in circles:
            rows = [[] for _ in range(4)]
            for (x, y) in on:
                rows[y].append(x)
            cl.append(rows)
        out[m] = {"n": len(circles), "match": ok, "circles": cl}
    with open("catalog.json", "w") as f:
        json.dump(out, f)
    print("written catalog.json")


if __name__ == "__main__":
    main()
