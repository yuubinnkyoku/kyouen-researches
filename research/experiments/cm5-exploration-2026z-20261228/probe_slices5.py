#!/usr/bin/env python3
"""probe_slices5.py - boundary slices of the c=j-5 family (empirical tables).

Out-of-family children of (m,b,1^j) on c=j-5 (R = m+b+2j+z-5):
  A-child of (2,1,j): all-ones (1^{j+2}) on c=k-7  ->  A7: H(2k+z-7, (1,)*k, z)
  B-child of (m,1,0): single token (m,) on c=-6    ->  S6: H(m+z-6, (m,), z)
(the 1-removal move increments z, which shifts the child line by -1 more)

Prints value tables for k (resp. m) <= KMAX, z <= ZMAX.
EMPIRICAL PROBE ONLY - no proof claims."""
import sys
sys.setrecursionlimit(1000000)
from engine import H

def series_A7(k, zmax):
    vals = {}
    for z in range(0, zmax + 1):
        R = 2*k + z - 7
        if R < 0:
            continue
        vals[z] = H(R, (1,)*k, z)
    return vals

def series_S6(m, zmax):
    vals = {}
    for z in range(0, zmax + 1):
        R = m + z - 6
        if R < 0:
            continue
        vals[z] = H(R, (m,), z)
    return vals

def show(name, f, nmax, zmax):
    print(f"### {name}")
    for n in range(0, nmax + 1):
        vals = f(n, zmax)
        if not vals:
            print(f"  n={n}: (empty)")
            continue
        table = " ".join(f"z{z}={v}" for z, v in sorted(vals.items()))
        print(f"  n={n}: {table}")

if __name__ == "__main__":
    kmax = int(sys.argv[1]); zmax = int(sys.argv[2])
    show("A7: all-ones (1^k) on c=k-7, R=2k+z-7", series_A7, kmax, zmax)
    show("S6: single token (m) on c=-6, R=m+z-6", series_S6, kmax, zmax)
