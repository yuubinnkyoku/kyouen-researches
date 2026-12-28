#!/usr/bin/env python3
"""probe_slices4.py - the two boundary slices of the c=j-4 line.
Slice A6: all-ones (1^k) on c=k-6: R = 2k+z-6.
Slice S5: single (m,) on c=-5: R = m+z-5.
Print full value tables to identify the laws.
"""
import sys
sys.setrecursionlimit(1000000)
from engine import H

print("=== slice A6: (1^k) on c=k-6, R=2k+z-6 ===")
for k in range(0, 16):
    vals = []
    for z in range(0, 20):
        R = 2*k + z - 6
        if R < 0: continue
        vals.append((z, H(R, tuple([1]*k), z)))
    if vals:
        print(f"k={k:2d}: " + " ".join(f"z{z}={v}" for z, v in vals))

print("=== slice S5: (m,) on c=-5, R=m+z-5 ===")
for m in range(1, 16):
    vals = []
    for z in range(0, 20):
        R = m + z - 5
        if R < 0: continue
        vals.append((z, H(R, (m,), z)))
    if vals:
        print(f"m={m:2d}: " + " ".join(f"z{z}={v}" for z, v in vals))
