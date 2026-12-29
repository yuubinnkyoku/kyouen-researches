#!/usr/bin/env python3
"""verify_band_sharp.py - SHARPNESS of the even-s odd-row collapse band:
for odd m in [3, s-1], the row at j = j0(m) = (s+1-m)/2 must actually
DEVIATE from the oracle/LB (band boundary is tight, not conservative).
Also: m = s+1 (j0 = 0) deviates at j = 0. Engine pin 447f639d."""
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

def devcount(s, m, j, zcap=46):
    b = 0
    for z in range(0, s + zcap + 1):
        R = m + 2*j + z - s
        if R < 1: continue
        if oracle(s, j, z) != T(s, m, j, z): b += 1
    return b

def main():
    allsharp = True
    for s in [6, 8, 10, 12, 14, 16, 18, 20, 22, 24]:
        for m in list(range(3, s, 2)) + [s + 1]:
            j0 = (s + 1 - m) // 2
            d = devcount(s, m, j0)
            if d == 0:
                allsharp = False
                print(f"NOT SHARP: s={s} m={m} j0={j0} devcount=0")
    print("SHARPNESS:", "ALL ROWS DEVIATE AT j0" if allsharp else "see above")

if __name__ == "__main__":
    main()
