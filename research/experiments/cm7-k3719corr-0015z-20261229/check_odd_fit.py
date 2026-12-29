#!/usr/bin/env python3
"""Extra check for K3731: odd-row FIT value form at large j (s=2 mod 4).
Claim: for s=2(4), odd m in [3,s+1], at large j the column is exactly
FIT@floor with sigma=(m+j)%2:  (1^sg)@z<f, 2@z=f, sg@z>f,
floor f = (s-m+3)/2 (m=1 mod 4) or (s-m+1)/2 (m=3 mod 4)."""
import sys
sys.setrecursionlimit(3000000)
from engine import H

def T(s, m, j, z):
    return H(m + 2*j + z - s, tuple([m] + [1]*j), z)

bad = 0; chk = 0
for s in (6, 10, 14, 18):
    for m in range(3, s + 2, 2):
        f = (s - m + 3)//2 if m % 4 == 1 else (s - m + 1)//2
        if f < 0: f = 0
        for j in (26, 28, 30):
            sg = (m + j) % 2
            for z in range(0, s + 50 + 1):
                if m + 2*j + z - s < 1: continue
                v = T(s, m, j, z)
                exp = (1 ^ sg) if z < f else (2 if z == f else sg)
                chk += 1
                if v != exp:
                    bad += 1
                    if bad <= 8:
                        print(f"BAD s={s} m={m} j={j} z={z}: got {v} exp {exp} (f={f} sg={sg})")
print(f"odd-row FIT form at large j: {chk} cells, BAD={bad}")
print("RESULT:", "ALL PASS" if bad == 0 else "FAILED")
