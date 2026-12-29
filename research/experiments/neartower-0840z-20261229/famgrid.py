#!/usr/bin/env python3
"""famgrid.py - d-grids for near-tower families (n, 2^a, 1^j) and (n, 3, 1^j)."""
import sys
sys.path.insert(0, "/home/user/work/row3")
from rowengine import row

def allsig(c, X, ywin):
    sig = sum(X) & 1
    return all(row(c, X, y) == sig for y in range(ywin + 1))

def d_of(X, cmax=16):
    s = sum(X); ywin = 2*s+1; d = 0
    for c in range(1, cmax+1):
        if allsig(c, X, ywin): d += 1
        else: return d, True
    return d, False

def tparam(X):
    n = X[0]; k = len(X); s = sum(X)
    return 2*n - (s+k-1)

fams = []
for a in (0,1,2,3):
    fams.append((f"a={a} (n,2^{a},1^j)", lambda n,j,a=a: tuple(sorted([n]+[2]*a+[1]*j, reverse=True))))
fams.append(("m=3 (n,3,1^j)", lambda n,j: tuple(sorted([n,3]+[1]*j, reverse=True))))
fams.append(("m=4 (n,4,1^j)", lambda n,j: tuple(sorted([n,4]+[1]*j, reverse=True))))

for name, mk in fams:
    print(f"=== {name} ===")
    for n in range(6, 16):
        rowvals = []
        for j in range(0, 23):
            X = mk(n, j)
            s = sum(X)
            if s > 43 or len(X) < 2: rowvals.append("."); continue
            d, exact = d_of(X)
            rowvals.append(d if exact else f"{d}*")
        print(f"n={n:2d} t@j0={tparam(mk(n,0)):3d} d: {' '.join(str(v) for v in rowvals)}")
