#!/usr/bin/env python3
"""probe_oddrows_vals.py - values at deviating cells for even-s odd rows.
Print (m, j, z, rho, oracle, T) for all deviations, s=12 and s=10."""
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
    for s in [10, 12]:
        print(f"=== s={s} deviating cells (m, j, z, rho, oracle, T) ===")
        for m in range(1, s + 2, 2):
            for j in range(0, s + 5):
                out = []
                for z in range(0, s + ZCAP + 1):
                    R = m + 2*j + z - s
                    if R < 1: continue
                    ov = oracle(s, j, z)
                    tv = T(s, m, j, z)
                    if ov != tv:
                        out.append(f"z{z}(r{2*j+z+1-s}):{ov}->{tv}")
                if out:
                    print(f" m={m:2d} j={j:2d}: " + ' '.join(out))
        print()

if __name__ == "__main__":
    main()
