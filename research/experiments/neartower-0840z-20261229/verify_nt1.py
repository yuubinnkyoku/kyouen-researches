#!/usr/bin/env python3
"""verify_nt1.py - rigorous wide-grid verification of the near-tower law (ell<=1):
   d(n, m, 1^j) = min(2*(j - floor((n-m-1)/2))^+, 4*floor((n-m+1)/4)+1)
   valid regime: 1 <= m <= n-3 (tau2 = m-n+2 < 0), j >= 0.
   m=1 reduces to R4 (towers) with j -> j+1 ones."""
import sys
sys.path.insert(0, "/home/user/work/row3")
from rowengine import row

def allsig(c, X, ywin):
    sig = sum(X) & 1
    return all(row(c, X, y) == sig for y in range(ywin + 1))

def d_of(X, cmax=20):
    s = sum(X); ywin = 2*s+1; d = 0
    for c in range(1, cmax+1):
        if allsig(c, X, ywin): d += 1
        else: return d, True
    return d, False

def law(n, m, j):
    return min(2*max(0, j - (n-m-1)//2), 4*((n-m+1)//4)+1)

total = 0; bad = []; capped = []
try:
    for m in range(1, 13):
        for n in range(m+3, m+16):
            for j in range(0, 17):
                X = tuple(sorted([n, m] + [1]*j, reverse=True))
                s = sum(X)
                if s > 46: continue
                d, exact = d_of(X)
                pred = law(n, m, j)
                total += 1
                if not exact: capped.append((n, m, j, d))
                if d != pred:
                    bad.append((n, m, j, d, pred))
        row.cache_clear()
finally:
    print(f"cells={total} mismatches={len(bad)} capped_cells={len(capped)}")
    for b in bad[:30]: print("BAD:", b)
    for c in capped[:10]: print("CAPPED:", c)
