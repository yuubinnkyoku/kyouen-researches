#!/usr/bin/env python3
"""Independent class-picture cross-check: for M=1022125, q0=21, enumerate
representations, group into residue classes mod q0, keep primitive classes
with >=5 points, compute ncut5 (min board holding >=5 class points)."""
import sys
from math import isqrt
from itertools import combinations

def reps(M):
    r = isqrt(M); out = []
    for x in range(-r, r+1):
        y2 = M - x*x
        if y2 < 0: continue
        y = isqrt(y2)
        if y*y == y2:
            out.append((x, y))
            if y != 0: out.append((x, -y))
    return sorted(set(out))

def gcd(a, b):
    while b: a, b = b, a % b
    return a

def ncut5_of(pts):
    best = 10**9
    for T in combinations(range(len(pts)), 5):
        tx=[pts[i][0] for i in T]; ty=[pts[i][1] for i in T]
        s = max(max(tx)-min(tx), max(ty)-min(ty)) + 1
        if s < best: best = s
    return best

M = int(sys.argv[1]); q0 = int(sys.argv[2])
zs = reps(M)
print(f"M={M} q0={q0} r2={len(zs)}")
groups = {}
for z in zs:
    groups.setdefault((z[0] % q0, z[1] % q0), []).append(z)
for r, gz in sorted(groups.items()):
    if len(gz) < 5: continue
    if gcd(gcd(r[0], r[1]), q0) != 1: continue
    w0 = ((-r[0]) % q0, (-r[1]) % q0)
    pts = [((z[0]+w0[0])//q0, (z[1]+w0[1])//q0) for z in gz]
    print(f"  class rho={r} size={len(gz)} ncut5={ncut5_of(pts)}")
