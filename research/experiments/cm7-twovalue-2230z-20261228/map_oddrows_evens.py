#!/usr/bin/env python3
"""map_oddrows_evens.py - EVEN-s ODD-ROW deviation atlas vs the TRUE t-odd oracle.
For even s, odd m in [1, s+1], compare T_s(m,j,z) against
  ORACLE(j,z) := H(rho, 1^{j+1}, z),  rho = 2j+z+1-s   (K3717 proved position)
For rho < 0 (left band) the candidate is LB(rho) = 2[rho odd]/0 (K3726 analog).
Print per-(m,j) deviation counts. Engine pin 447f639d."""
import sys
sys.setrecursionlimit(3_000_000)
from engine import H

def T(s, m, j, z):
    return H(m + 2*j + z - s, tuple([m] + [1]*j), z)

def oracle(s, j, z):
    rho = 2*j + z + 1 - s
    if rho < 0:
        return 2 if rho % 2 != 0 else 0
    return H(rho, tuple([1]*(j+1)), z)

def main():
    ZCAP = 46
    for s in [6, 8, 10, 12]:
        print(f"=== s={s} odd rows m in [1,s+1], deviation counts from oracle/LB ===")
        for m in range(1, s + 2, 2):
            row = []
            for j in range(0, s + 5):
                b = n = 0
                for z in range(0, s + ZCAP + 1):
                    R = m + 2*j + z - s
                    if R < 1: continue
                    n += 1
                    if oracle(s, j, z) != T(s, m, j, z): b += 1
                row.append(b if b else '.')
            print(f" m={m:2d} j0..{s+4}: {' '.join(str(x) for x in row)}")

if __name__ == "__main__":
    main()
