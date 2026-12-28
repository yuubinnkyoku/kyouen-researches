#!/usr/bin/env python3
"""probe_slices6.py - boundary slices of the c=j-6 line (next layer after K3698's A7/S6).

A8 (all-ones family, c=k-8): X=(1^k), R=2k+z-8 >= 0.
S7 (single token, c=-7):     X=(m,), R=m+z-7 >= 0 (m=0: empty family X=()).
Full value tables, small k/m, wide z. EMPIRICAL PROBE ONLY."""
import sys
sys.setrecursionlimit(1000000)
from engine import H

print("### A8: X=(1^k), R=2k+z-8")
for k in range(0, 13):
    row = []
    for z in range(0, 40):
        R = 2*k + z - 8
        if R < 0:
            row.append("..")
        else:
            row.append(str(H(R, tuple([1]*k), z)))
    print(f"k={k:2d}: " + " ".join(row))

print()
print("### S7: X=(m,), R=m+z-7 (m=0: empty family)")
for m in range(0, 15):
    row = []
    for z in range(0, 40):
        R = m + z - 7
        if R < 0:
            row.append("..")
        else:
            X = () if m == 0 else (m,)
            row.append(str(H(R, X, z)))
    print(f"m={m:2d}: " + " ".join(row))
