#!/usr/bin/env python3
"""Independent geometric witness verification (pure Python, no shared code
with config_enum): for each (q0, g, M, first), enumerate ALL lattice points
of the circle with center g/q0 and radius sqrt(M)/q0 by scanning the bounding
square of the circle, then verify:
  - the circle has >= 5 lattice points,
  - the minimum 5-subset span equals first-1,
  - the reduced denominator of the center is exactly q0,
  - M = |g|^2 and M's prime factors are all 1 mod 4 (or M=0).
"""
import json, sys
from itertools import combinations
from math import isqrt

def gcd(a, b):
    a, b = abs(a), abs(b)
    while b: a, b = b, a % b
    return a

def points_on_circle(q0, gx, gy, M):
    R2 = M  # radius^2 * q0^2 = M => R = sqrt(M)/q0
    R = isqrt(M)  # floor; real R = sqrt(M)/q0
    # center (gx/q0, gy/q0); scan integer box around it
    cx, cy = gx / q0, gy / q0
    rad = isqrt(M) / q0 + 1
    xlo, xhi = int(cx - rad) - 1, int(cx + rad) + 2
    ylo, yhi = int(cy - rad) - 1, int(cy + rad) + 2
    pts = []
    for x in range(xlo, xhi + 1):
        for y in range(ylo, yhi + 1):
            if q0 * (x * x + y * y) == 2 * (gx * x + gy * y):
                pts.append((x, y))
    return pts

def min_span5(pts):
    best = None
    for T in combinations(range(len(pts)), 5):
        tx = [pts[i][0] for i in T]; ty = [pts[i][1] for i in T]
        s = max(max(tx) - min(tx), max(ty) - min(ty))
        if best is None or s < best: best = s
    return best

def factor_1mod4(M):
    """all prime factors of M must be 1 mod 4 (M is a sum of two squares norm
    with representations; 3mod4 primes appear with even exponent)"""
    m = M
    p = 2
    while p * p <= m:
        while m % p == 0:
            m //= p
            if p % 4 == 3: return False
        p += 1
    if m > 1 and m % 4 == 3: return False
    return True

summary = json.load(open('outputs/ext81-100-summary.json'))
bad = []
for q, v in sorted(summary.items(), key=lambda kv: int(kv[0])):
    q0 = int(q); g = v['g']; M = v['witnessM']; first = v['first']
    assert g[0]*g[0] + g[1]*g[1] == M, (q, 'M != |g|^2')
    assert gcd(gcd(g[0] % q0, g[1] % q0), q0) == 1, (q, 'denom not exact')
    assert factor_1mod4(M), (q, 'M has 3mod4 prime with odd exponent... checking r2')
    pts = points_on_circle(q0, g[0], g[1], M)
    if len(pts) < 5: bad.append((q, 'fewer than 5 points', len(pts))); continue
    ms = min_span5(pts)
    if ms != first - 1:
        bad.append((q, 'min span mismatch', ms, first - 1)); continue
    print(f'q0={q}: nPoints={len(pts)} minSpan5={ms} first={first} OK')
print('independent witness verification:', 'ALL OK (20/20)' if not bad else bad)
sys.exit(0 if not bad else 1)
