#!/usr/bin/env python3
"""probe_cm2.py - (m,2,1^j) on the c=j-2 line: structure probe (next-lane prep).

Line: C2(m,j,z) := value of (m,2,1^j)@(d,z) with c=d-z=j-2,
d=j-2+z, R=m+2+j+d=m+2j+z. b=1 instance = CK3 (K3683):
(m,1^{j+1}) on c=j-2 = c=k-3 (k=j+1): z*=m-2 (k=1, j=0) / m+2-2k=m-2j
(j>=1), 3 exceptions at (j=0, z=0, m in {2,3,4}).

(1) (m,2) on c=-2 (j=0 row): table.
(2) (m,2,1^j) on c=j-2: tables m in [2,10], j in [0,8], z in [0,13].
(3) spike positions per (m,j).
"""
import sys
sys.setrecursionlimit(1000000)
from functools import lru_cache
from engine import H

@lru_cache(maxsize=None)
def C2(m, j, z):
    X = tuple(sorted((m, 2) + (1,) * j, reverse=True))
    R = m + 2 * j + z
    return H(R, X, z)

print("== (1) (m,2) on c=-2: rows m=2..14, cols z=0..15 ==")
for m in range(2, 15):
    row = [C2(m, 0, z) for z in range(16)]
    print(f"  m={m:2d} : " + " ".join(f"{v:2d}" for v in row))

print()
print("== (2) (m,2,1^j) on c=j-2: m in [2,10], j in [0,8], z in [0,13] ==")
for m in range(2, 11):
    for j in range(0, 9):
        row = [C2(m, j, z) for z in range(14)]
        print(f"  m={m:2d} j={j} : " + " ".join(f"{v:2d}" for v in row))

print()
print("== (3) spike positions (z with value 2) ==")
for m in range(2, 13):
    for j in range(0, 10):
        zs = [z for z in range(14) if C2(m, j, z) == 2]
        if zs:
            print(f"  m={m:2d} j={j} : spikes {zs}")
