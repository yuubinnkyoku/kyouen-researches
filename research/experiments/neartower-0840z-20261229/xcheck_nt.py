#!/usr/bin/env python3
"""xcheck_nt.py - X1-style cross-check: rowengine row(c,X,y) vs raw engine
H(y+B(X)-c, X, y) on NEW cells (near-tower families + s=17..19 census comps)."""
import sys
sys.path.insert(0, "/home/user/work/row3")
from rowengine import row, B
from engine import H, partitions

cells = 0; bad = 0
samples = []
# near-tower sample: one cell per (m, n-parity, regime)
for m in range(1, 9):
    for n in (m+3, m+8, m+13):
        for j in (2, 6, 10):
            samples.append(tuple(sorted([n, m]+[1]*j, reverse=True)))
# census s=17..19 comps with d>=4 (witnesses) + a slice of others
for s in (17, 18, 19):
    cnt = 0
    for X in partitions(s):
        cnt += 1
        if cnt % 37 == 0:
            samples.append(X)
for X in sorted(set(samples)):
    s = sum(X); sig = s & 1
    for c in range(1, 9):
        for y in range(0, min(2*s+2, 27)):
            cells += 1
            if row(c, X, y) != H(y + B(X) - c, X, y):
                bad += 1
                if bad <= 10:
                    print(f"MISMATCH X={X} c={c} y={y}: row={row(c,X,y)} H={H(y+B(X)-c,X,y)}")
print(f"cells={cells} mismatches={bad}")
