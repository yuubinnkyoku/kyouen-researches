#!/usr/bin/env python3
"""probe_slices7.py - boundary slices of the c=j-7 line (next layer after K3700's A8/S7).

A9 (all-ones family, c=k-9): X=(1^k), R=2k+z-9 >= 0.
S8 (single token, c=-8):    X=(m,), R=m+z-8 >= 0, m>=1.
NOTE: the m=0 row of the K3705 exploration probe (probe_slices78.py) passed
X=(0,) - a 0-TOKEN family, not the empty family. The empty family () is the
m=1 removal child and is 0 for all (R,z). Both rows are printed here for
disclosure. EMPIRICAL PROBE ONLY (claims proved in prove_slices7.py)."""
import sys
sys.setrecursionlimit(1000000)
from engine import H

print("### A9: X=(1^k), R=2k+z-9")
for k in range(0, 14):
    row = []
    for z in range(0, 32):
        R = 2 * k + z - 9
        if R < 0:
            row.append("..")
        else:
            row.append(str(H(R, tuple([1] * k), z)))
    print(f"k={k:2d}: " + " ".join(row))

print()
print("### S8: X=(m,), R=m+z-8 (m>=1; m=0 prints BOTH the empty family () and the 0-token (0,))")
for m in range(0, 15):
    row = []
    for z in range(0, 32):
        R = m + z - 8
        if R < 0:
            row.append("..")
        elif m == 0:
            row.append(str(H(R, (), z)) + "/" + str(H(R, (0,), z)))
        else:
            row.append(str(H(R, (m,), z)))
    print(f"m={m:2d}: " + " ".join(row))
