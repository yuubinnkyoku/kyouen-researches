#!/usr/bin/env python3
"""probe_oddrows_z.py - for even-s odd rows deviating from the t-odd oracle,
extract the exact deviating z sets. Engine pin 447f639d."""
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
    for s in [8, 12]:
        print(f"=== s={s}: deviating (m, j) -> z-set (valid z only) ===")
        for m in range(1, s + 2, 2):
            for j in range(0, s + 5):
                devs = []
                for z in range(0, s + ZCAP + 1):
                    R = m + 2*j + z - s
                    if R < 1: continue
                    if oracle(s, j, z) != T(s, m, j, z):
                        devs.append(z)
                if devs:
                    # compact: check if devs = {z: zmin<=z, z odd/even} etc. Just print
                    print(f" m={m:2d} j={j:2d} rho@z0={2*j+0+1-s}: devs={devs}")
        print()

if __name__ == "__main__":
    main()
