#!/usr/bin/env python3
"""probe_slices1.py - derive the two slice laws needed by the c=j-1 line:
  A1: all-ones (1^k)@w with R=2k+w-3  (A-child of (2,1,j) on c=j-1; also the m=b=1 row)
  S1: single token (m,)@w with R=m+w-2  (B-child of (m,1,0) on c=j-1)
Empirical tables vs the pinned engine."""
import sys
sys.setrecursionlimit(1000000)
from engine import H

print("=== A1: (1^k)@w, R=2k+w-3 ===")
for k in range(0, 24):
    row = []
    for w in range(0, 24):
        R = 2*k + w - 3
        if R < 0:
            row.append(".")
            continue
        row.append(str(H(R, tuple([1]*k), w)))
    print(f"k={k:2d} R0w={3-2*k:3d} " + " ".join(row))

print()
print("=== S1: (m,)@w, R=m+w-2 ===")
for m in range(1, 25):
    row = []
    for w in range(0, 24):
        R = m + w - 2
        if R < 0:
            row.append(".")
            continue
        row.append(str(H(R, (m,), w)))
    print(f"m={m:2d} R0w={2-m:3d} " + " ".join(row))
