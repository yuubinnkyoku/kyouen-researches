#!/usr/bin/env python3
"""Independent census of the 11x11 board {0..10}^2: enumerate ALL C(121,3)
triples, compute exact circumcenters (Fraction), group by circle, recover m
from C(m,3)=triple-count, and list denominators of circles with m >= 5.
No shared code with config_enum (different algorithm: direct board triples
vs translated config enumeration)."""
from fractions import Fraction
from itertools import combinations
from math import comb

N = 11
pts = [(x, y) for x in range(N) for y in range(N)]
circles = {}
for (x1,y1),(x2,y2),(x3,y3) in combinations(pts, 3):
    # circumcenter via perpendicular bisectors, exact
    d = 2*(x1*(y2-y3) + x2*(y3-y1) + x3*(y1-y2))
    if d == 0: continue  # collinear
    a2, b2, c2 = x1*x1+y1*y1, x2*x2+y2*y2, x3*x3+y3*y3
    ux = Fraction(a2*(y2-y3) + b2*(y3-y1) + c2*(y1-y2), d)
    uy = Fraction(a2*(x3-x2) + b2*(x1-x3) + c2*(x2-x1), d)
    r2 = (x1-ux)**2 + (y1-uy)**2  # Fraction
    key = (ux, uy, r2)
    circles[key] = circles.get(key, 0) + 1

m5 = {}
for (ux, uy, r2), cnt in circles.items():
    m = round((6*cnt) ** (1/3)) + 1  # invert C(m,3)=cnt (cubic)
    while comb(m, 3) > cnt: m -= 1
    while comb(m + 1, 3) <= cnt: m += 1
    assert comb(m, 3) == cnt, (cnt, m)
    if m >= 5:
        q0 = ux.denominator if ux.denominator == uy.denominator else None
        assert q0 is not None or ux.denominator != uy.denominator
        dd = max(ux.denominator, uy.denominator)
        # reduced denominator of the center (both coords share it here)
        m5.setdefault(dd, []).append(((ux, uy), m))
print('total distinct circles:', len(circles))
print('circles with m>=5:', sum(len(v) for v in m5.values()))
for dd in sorted(m5):
    ms = [m for _, m in m5[dd]]
    print(f'  denominator {dd}: {len(m5[dd])} circles, m range {min(ms)}..{max(ms)}')
print('denominator set of m>=5 circles:', sorted(m5))

# --- JSON dump: full m>=5 circle list (winning-circle universe of 11x11) ---
import json, sys
out = {'board': '11x11 {0..10}^2', 'totalCircles': len(circles),
       'm5Total': sum(len(v) for v in m5.values()),
       'denomSet': sorted(m5), 'circles': []}
for dd in sorted(m5):
    for (ux, uy), m in m5[dd]:
        r2 = None
        out['circles'].append({'q0': dd, 'cx': [ux.numerator, ux.denominator],
                               'cy': [uy.numerator, uy.denominator], 'm': m})
json.dump(out, open('outputs/board11-m5-circles.json', 'w'))
print('dumped', len(out['circles']), 'm>=5 circles to outputs/board11-m5-circles.json')
