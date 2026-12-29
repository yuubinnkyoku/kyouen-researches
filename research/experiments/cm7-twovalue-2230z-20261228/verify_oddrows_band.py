#!/usr/bin/env python3
"""verify_oddrows_band.py - EVEN-s ODD-ROW COLLAPSE BAND (empirical law):
for even s, odd m in [1, s-1], and j < j0(m) = (s+1-m)/2,
T_s(m,j,z) = ORACLE(j,z) := H(rho, 1^{j+1}, z) for rho >= 0,
           = LB(rho) = 2[rho odd]/0 for rho < 0   (left band)
Big grid core + pure holdout. Engine pin 447f639d."""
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
    core = [6, 8, 10, 12, 14, 16, 18]
    hold = [20, 22, 24]
    tot = bad = 0
    fails = []
    for s in core + hold:
        sn = sbad = 0
        for m in range(1, s, 2):
            j0 = (s + 1 - m) // 2
            for j in range(0, j0):
                for z in range(0, s + ZCAP + 1):
                    R = m + 2*j + z - s
                    if R < 1: continue
                    sn += 1
                    if oracle(s, j, z) != T(s, m, j, z):
                        sbad += 1
                        if len(fails) < 8: fails.append((s, m, j, z))
        tot += sn; bad += sbad
        print(f"s={s:2d} [{'core' if s in core else 'HOLD'}] odd band: {sn} cells BAD={sbad}")
    print(f"TOTAL: {tot} cells BAD={bad}")
    for f in fails: print("  FAIL", f)

if __name__ == "__main__":
    main()
