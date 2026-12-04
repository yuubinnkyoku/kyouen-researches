#!/usr/bin/env python3
"""Exact circle catalogs for 4 x m boards.

A 'catalog circle' for parameter q is a circle through >= q board points
(such a circle can carry q stones; circles through < q points are irrelevant
for both safety and maximality at parameter q, since a circle meets each of
the 4 horizontal rows in <= 2 points, hence <= 8 board points).

Circles are normalized exactly over Q by the integer quadruple
(D, B, C, E) with D*(x^2+y^2) + B*x + C*y + E = 0, D > 0, gcd = 1.

Usage: python3 catalog_q67.py <q> <m_from> <m_to>
Prints one JSON line per m: {m, total, by_k: {...}, by_type: {...}}

Verbatim copy of research/experiments/four-row-q6-q7-mu-20261204/scripts/catalog_q67.py
(published independent catalog builder, reused unchanged; q=7 gives the
>= 7-point catalog used as the cross-check of the Node (h,s,c,d) catalog).
"""
import sys
from fractions import Fraction
from math import gcd, comb


def circle_key(p1, p2, p3):
    (x1, y1), (x2, y2), (x3, y3) = p1, p2, p3
    a11, a12 = x2 - x1, y2 - y1
    a21, a22 = x3 - x1, y3 - y1
    det = a11 * a22 - a12 * a21
    if det == 0:
        return None
    r1 = x1 * x1 + y1 * y1
    r2 = x2 * x2 + y2 * y2
    r3 = x3 * x3 + y3 * y3
    b1 = -(r2 - r1)
    b2 = -(r3 - r1)
    nB = b1 * a22 - b2 * a12
    nC = a11 * b2 - a21 * b1
    nD = -(r1 * det + nB * x1 + nC * y1)
    g = 0
    for v in (det, nB, nC, nD):
        g = gcd(g, abs(v))
    if g == 0:
        g = 1
    D, B, C, E = det // g, nB // g, nC // g, nD // g
    if D < 0:
        D, B, C, E = -D, -B, -C, -E
    return (D, B, C, E)


def build(m, qmin):
    pts = [(x, y) for y in range(4) for x in range(m)]
    n = len(pts)
    seen = set()
    circles = {}
    for i in range(n):
        for j in range(i + 1, n):
            for k in range(j + 1, n):
                key = circle_key(pts[i], pts[j], pts[k])
                if key is None or key in seen:
                    continue
                seen.add(key)
                D, B, C, E = key
                on = []
                for (x, y) in pts:
                    if D * (x * x + y * y) + B * x + C * y + E == 0:
                        on.append((x, y))
                if len(on) >= qmin:
                    circles[key] = sorted(on)
    return circles


def main():
    q = int(sys.argv[1])
    m_from = int(sys.argv[2])
    m_to = int(sys.argv[3])
    for m in range(m_from, m_to + 1):
        circles = build(m, q)
        by_k = {}
        for key, on in circles.items():
            by_k[len(on)] = by_k.get(len(on), 0) + 1
        # row pattern: counts per row (n0,n1,n2,n3)
        by_type = {}
        for key, on in circles.items():
            rc = [0, 0, 0, 0]
            for (x, y) in on:
                rc[y] += 1
            tp = tuple(rc)
            by_type[tp] = by_type.get(tp, 0) + 1
        print({"m": m, "q": q, "total": len(circles), "by_k": by_k, "by_type": by_type})


if __name__ == "__main__":
    main()
