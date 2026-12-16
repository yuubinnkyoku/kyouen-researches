#!/usr/bin/env python3
"""Independent census re-derivation for the 4x23 q=5 board (pure Python, Fraction-free integer arithmetic).

A circle through 3 non-collinear integer points (x1,y1),(x2,y2),(x3,y3):
center (a,b) with 2a = A/D etc. Use exact integer determinant formulas; store as
scaled integer quadruple (A,B,C,D): A x + B y + C = x^2 + y^2 scaled... Instead:
use the standard formula with 2x2 determinants; represent center as (cx/2d, cy/2d)
and r^2 via Fraction-free comparison: point (x,y) on circle iff
(x - cx)^2 + (y - cy)^2 == r^2, computed with common denominator d^2.
"""
from fractions import Fraction
from itertools import combinations

W, M, Q = 4, 23, 5
P = [(x, y) for y in range(W) for x in range(M)]
n = len(P)

def circle3(p1, p2, p3):
    (x1,y1),(x2,y2),(x3,y3) = p1,p2,p3
    d = 2*(x1*(y2-y3) + x2*(y3-y1) + x3*(y1-y2))
    if d == 0: return None
    s1 = x1*x1+y1*y1; s2 = x2*x2+y2*y2; s3 = x3*x3+y3*y3
    cx = Fraction(s1*(y2-y3) + s2*(y3-y1) + s3*(y1-y2), d)
    cy = Fraction(s1*(x3-x2) + s2*(x1-x3) + s3*(x2-x1), d)
    r2 = (x1-cx)**2 + (y1-cy)**2
    return (cx, cy, r2)

def line2(p1, p2):
    (x1,y1),(x2,y2) = p1,p2
    a = y2-y1; b = x1-x2; c = x2*y1 - x1*y2
    g = 0
    import math
    g = math.gcd(math.gcd(abs(a),abs(b)),abs(c)) or 1
    if a < 0 or (a == 0 and b < 0): g = -g
    return (a//g, b//g, c//g)

lines = {}
for i, j in combinations(range(n), 2):
    lo = line2(P[i], P[j])
    lines.setdefault(lo, None)
line_curves = []
for lo in lines:
    s = [i for i in range(n) if lo[0]*P[i][0] + lo[1]*P[i][1] + lo[2] == 0]
    if len(s) >= Q: line_curves.append((lo, s))

circles = {}
for i, j, k in combinations(range(n), 3):
    c = circle3(P[i], P[j], P[k])
    if c is None: continue
    circles.setdefault(c, None)
circle_curves = []
for co in circles:
    cx, cy, r2 = co
    s = [i for i in range(n) if (P[i][0]-cx)**2 + (P[i][1]-cy)**2 == r2]
    if len(s) >= Q: circle_curves.append((co, s))

from collections import Counter
print('lines>=5:', len(line_curves), 'sizes:', sorted(len(s) for _, s in line_curves))
print('circles>=5:', len(circle_curves), 'hist:', dict(sorted(Counter(len(s) for _, s in circle_curves).items())))
