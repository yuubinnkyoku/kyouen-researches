#!/usr/bin/env python3
"""probe_slices0.py - boundary slices of the K3687 (c=j) grid.
A0: all-ones (1^k)@(d,w), d=k-1+w (c=k-1), R=2k+w-1.
    A=D child of the m=b=1 row F(1,1,j,z) -> A0(j+1, z).
S0: single token (m,)@(d,w), d=w-1 (c=-1), R=m+w-1.
    B child of b=1,j=0 cells F(m,1,0,z) -> S0(m, z+1).
"""
import sys
sys.setrecursionlimit(1000000)
from engine import H

print("=== A0: (1^k)@w, R=2k+w-1 ===")
for k in range(0, 16):
    row = []
    for w in range(0, 20):
        R = 2 * k + w - 1
        row.append("." if R < 0 else str(H(R, tuple([1] * k), w)))
    print(f"k={k:2d} R0w={2*k-1:3d} " + " ".join(row))

print()
print("=== S0: (m,)@w, R=m+w-1 ===")
for m in range(1, 22):
    row = []
    for w in range(0, 20):
        R = m + w - 1
        row.append("." if R < 0 else str(H(R, (m,), w)))
    print(f"m={m:2d} R0w={m-1:3d} " + " ".join(row))

print()
print("=== empty family E(R,(),w) ===")
bad = 0
for R in range(0, 15):
    for w in range(0, 15):
        if H(R, (), w) != 0:
            bad += 1
            print(f"  EMPTY BAD R={R} w={w}: {H(R, (), w)}")
print(f"empty-family cross: BAD={bad}")
