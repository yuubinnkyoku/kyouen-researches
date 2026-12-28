#!/usr/bin/env python3
"""probe_cm2b3.py - (m,3,1^j) on the c=j-2 line: b=3 spot probe.

Conjecture from b=1 (CK3) and b=2 probes: on c=j-2,
z* = m-b-1 (j=0) / m-b+1-2j (j>=1), sigma = (m+j+2-b) mod 2,
exceptions concentrated in the j=0 row.
b=3 prediction: z* = m-4 (j=0) / m-2-2j (j>=1), sigma = (m+j-1) mod 2.
"""
import sys
sys.setrecursionlimit(1000000)
from functools import lru_cache
from engine import H

@lru_cache(maxsize=None)
def C3(m, j, z):
    X = tuple(sorted((m, 3) + (1,) * j, reverse=True))
    R = m + 3 + 2 * j + z - 2
    return H(R, X, z)

print("== (m,3) on c=-2 (j=0): rows m=3..14, cols z=0..15 ==")
for m in range(3, 15):
    row = [C3(m, 0, z) for z in range(16)]
    print(f"  m={m:2d} : " + " ".join(f"{v:2d}" for v in row))

print()
print("== (m,3,1^j) on c=j-2: m in [3,10], j in [0,6], z in [0,13] ==")
for m in range(3, 11):
    for j in range(0, 7):
        row = [C3(m, j, z) for z in range(14)]
        print(f"  m={m:2d} j={j} : " + " ".join(f"{v:2d}" for v in row))

print()
print("== spikes ==")
for m in range(3, 13):
    for j in range(0, 8):
        zs = [z for z in range(14) if C3(m, j, z) == 2]
        if zs:
            print(f"  m={m:2d} j={j} : spikes {zs}")
