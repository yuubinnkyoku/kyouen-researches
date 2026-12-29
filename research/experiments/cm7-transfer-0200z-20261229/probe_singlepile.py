#!/usr/bin/env python3
"""probe_singlepile.py - single-pile stabilization: S(R,n,z) = H(R,(n,),z)
settles to n mod 2 for all R >= T(n,z), with
T(n,z) = n+z  (z <= n)   /   n + [n odd]  (z > n).
Empirical: n <= 16, z <= 12, R < 60.  Engine pin 447f639d."""
import sys
sys.setrecursionlimit(3000000)
from engine import H


def main():
    Rcap = 60
    print("single-pile stabilization threshold T(n,z):")
    bad = 0
    for n in range(1, 17):
        row = []
        for z in range(0, 13):
            thr = None
            for R in range(0, Rcap):
                if all(H(Rp, (n,), z) == n % 2 for Rp in range(R, Rcap)):
                    thr = R
                    break
            row.append(thr)
            pred = n + z if z <= n else n + (n % 2)
            if thr != pred:
                bad += 1
                print(f"  T-BAD n={n} z={z}: actual={thr} pred={pred}")
        print(f"  n={n:2d}: " + " ".join(str(v) for v in row))
    print(f"TOTAL BAD={bad} -> {'ALL PASS' if bad == 0 else 'FAILED'}")


if __name__ == "__main__":
    main()
