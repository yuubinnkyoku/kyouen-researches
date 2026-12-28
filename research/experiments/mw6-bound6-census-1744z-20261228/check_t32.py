#!/usr/bin/env python3
"""check_t32.py - T32 family (3,2,1^k) on the bound-6 diagonal.

Engine pin 447f639d (sha256 952fcdae...). Raw recursion only.
Finite computational observation, NOT a theorem.

X=(3,2,1^k), s=5+k, bound-6: d = s-8+z = k-3+z >= 1, z in {0..5}.
Claim: sandwich 2@z*=5-2k, 1^sig below, sig above.
  k=0: z*=5 (cells z=4 -> 1^sig, z=5 -> 2; z0..3 out of domain)
  k=1: z*=3 (z=3 -> 2; z>=4 -> sig)
  k=2: z*=1 (all in-domain z >= 2 -> sig)
  k>=3: z* < 0 -> pure sig
Absorbs the census sporadics (3,2)@z5 and (3,2,1)@z3.
k in [0,10] -> 56 cells.
"""
import sys
sys.setrecursionlimit(1000000)
from engine import H

BAD = 0
def sig(X):
    return sum(X) % 2

cnt = 0
print("== T32: (3,2,1^k) on bound-6, z*=5-2k, k in [0,10] ==")
for k in range(0, 11):
    X = (3, 2) + (1,) * k
    s = 5 + k
    zstar = 5 - 2 * k
    for z in range(6):
        d = k - 3 + z
        if d < 1:
            continue
        v = H(s + d, X, z)
        c = 2 if z == zstar else ((1 ^ sig(X)) if z < zstar else sig(X))
        cnt += 1
        if v != c:
            BAD += 1
            print(f"BAD: T32 k={k} z={z}: engine={v} claim={c}")
print(f"T32 done: {cnt} cells")
print()
print(f"TOTAL BAD = {BAD}")
print("ALL PASS" if BAD == 0 else "FAILED")
