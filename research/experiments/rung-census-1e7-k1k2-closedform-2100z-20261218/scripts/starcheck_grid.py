"""Third independent check: direct exact evaluation of W vs 2M/2h1/2h2 on a
Farey grid of rational t in (1, TMAX), denominators <= DMAX. No Sturm, no
cells, no clustering — pure Fraction evaluation of the 8 candidates."""
import sys
import os
from fractions import Fraction

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from poly import peval
from starverify import region_polys, CAND_NAMES

F = Fraction
G_POLY = [F(-1), F(-2), F(1)]

TMAX = F(20)
DMAX = 120
bad = 0
n = 0
for b in range(1, DMAX + 1):
    for a in range(b + 1, int(TMAX * b) + 1):
        from math import gcd
        if gcd(a, b) != 1:
            continue
        t = F(a, b)
        region = 'Rminus' if peval(G_POLY, t) < 0 else 'Rplus'
        P = region_polys(region)
        vals = {name: peval(P[name], t) for name in ('M', 'x1', 'x2', 'h1', 'h2')}
        for j in CAND_NAMES:
            for idx, e in enumerate(P['cands'][j]):
                vals[(j, idx)] = peval(e, t)
        W = min(max(vals[(j, idx)] for idx in range(len(P['cands'][j])))
                for j in CAND_NAMES)
        n += 1
        if W == 2 * vals['M'] or W == 2 * vals['h1'] or W == 2 * vals['h2']:
            bad += 1
            print(f'  DANGEROUS t={t} W={W}')
print(f'grid points: {n} (1 < t < {TMAX}, denom <= {DMAX})')
print(f'dangerous: {bad}')
