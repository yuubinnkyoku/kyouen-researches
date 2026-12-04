#!/usr/bin/env python3
"""q=7 structural checks and counting lower bound v(m).

Checks (machine):
  (1) catalog census: circles through >= 7 board points on 4 x m are exactly
      the m-3 local circles C_t (8 points each, 2 per row);
      C_t = rows 0,3: {t+1, t+2}; rows 1,2: {t, t+3}; t = 0..m-4.
  (2) every board point lies on <= 2 catalog circles.
  (3) v(m) = min Sigma >= 1 with 4m - Sigma <= floor(Sigma/6)*(m-6)
                 + 2*min(m-3, floor(Sigma/3))
      and prints v(m) for m = 7..15.

Theorem (proved by hand in the experiment README; this script checks its
arithmetic and structural inputs):
  For q = 7, any maximal safe S on 4 x m (m >= 7) with |S| = Sigma satisfies
  4m - Sigma <= F*(m-6) + 2c, F = #full rows <= floor(Sigma/6),
  c = #six-stone catalog circles <= min(m-3, floor(Sigma/3)).
  Hence mu(4,m) >= v(m).
"""
import sys
from itertools import combinations
from math import gcd, floor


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
    g = gcd(gcd(abs(det), abs(nB)), gcd(abs(nC), abs(nD)))
    if g == 0:
        g = 1
    D, B, C, E = det // g, nB // g, nC // g, nD // g
    if D < 0:
        D, B, C, E = -D, -B, -C, -E
    return (D, B, C, E)


def catalog(m, qmin):
    pts = [(x, y) for y in range(4) for x in range(m)]
    seen = set()
    circles = []
    for p1, p2, p3 in combinations(pts, 3):
        k = circle_key(p1, p2, p3)
        if k is None or k in seen:
            continue
        seen.add(k)
        D, B, C, E = k
        on = [(x, y) for (x, y) in pts if D * (x * x + y * y) + B * x + C * y + E == 0]
        if len(on) >= qmin:
            circles.append(sorted(on))
    return sorted(circles)


def local_circles(m):
    out = []
    for t in range(m - 3):
        on = sorted([(t + 1, 0), (t + 2, 0), (t, 1), (t + 3, 1), (t, 2), (t + 3, 2), (t + 1, 3), (t + 2, 3)])
        out.append(on)
    return sorted(out)


def main():
    ok = True
    for m in range(7, 16):
        cat = catalog(m, 7)
        loc = local_circles(m)
        match = cat == loc
        # point-on-circle incidence
        pts = [(x, y) for y in range(4) for x in range(m)]
        max_inc = max(sum(1 for c in cat if p in c) for p in pts)
        if not match or max_inc > 2:
            ok = False
        print(f"m={m}: catalog={len(cat)} circles, matches local C_t: {match}, max point-incidence: {max_inc}")
    # v(m)
    for m in range(7, 16):
        v = None
        for sigma in range(1, 4 * m + 1):
            lhs = 4 * m - sigma
            rhs = (sigma // 6) * (m - 6) + 2 * min(m - 3, sigma // 3)
            if lhs <= rhs:
                v = sigma
                break
        print(f"v({m}) = {v}   (mu(4,{m}) >= {v} for q=7)")
    print("ALL_STRUCTURAL_CHECKS_PASS" if ok else "STRUCTURAL_CHECK_FAILED")


if __name__ == "__main__":
    main()
