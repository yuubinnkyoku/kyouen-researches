#!/usr/bin/env python3
"""probe_slices2.py - derive the two NEW slice laws needed by the c=j-2 line:
  A2: all-ones (1^k)@w with R = 2k+w-4  (A-child of (2,1,j) on c=j-2)
  S2: single token (m,)@w with R = m+w-3  (B-child of (m,1,0) on c=j-2)
Empirical tables vs the pinned engine."""
import sys
sys.setrecursionlimit(1000000)
from engine import H

print("=== A2: (1^k)@w, R=2k+w-4 ===")
for k in range(0, 26):
    row = []
    for w in range(0, 26):
        R = 2*k + w - 4
        if R < 0:
            row.append(".")
            continue
        row.append(str(H(R, tuple([1]*k), w)))
    print(f"k={k:2d} R0w={4-2*k:3d} " + " ".join(row))

print()
print("=== S2: (m,)@w, R=m+w-3 ===")
for m in range(1, 27):
    row = []
    for w in range(0, 26):
        R = m + w - 3
        if R < 0:
            row.append(".")
            continue
        row.append(str(H(R, (m,), w)))
    print(f"m={m:2d} R0w={3-m:3d} " + " ".join(row))
