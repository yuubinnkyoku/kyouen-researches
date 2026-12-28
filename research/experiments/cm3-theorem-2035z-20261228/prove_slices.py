#!/usr/bin/env python3
"""prove_slices.py - closure checkers for the two boundary slice laws.

SLICE A (all-ones, line c=k-5): cells X=(1^k), R=2k+z-5 >= 0.
  Claim: k=0: 0 (z>=5); k=1: 0@z=3, 2@z=4, 1@z>=5; k=2: 2@z=2 else 0
         (z>=1); k>=3: k%2.
  Children: remove-a-one -> (k-1, z+1) on slice; z-move -> 1^V(k, z-1).

SLICE S (single, line c=-4): cells X=(m,), R=m+z-4 >= 0.
  Claim: m=1: same row as all-ones k=1; m=2: 2@z=3 else 0 (z>=2);
         m=3: 2@z in {2,4}, 1@z>=5, else 0 (z>=1); m=4: 2@z in {1,3}
         else 0; m>=5: m%2.
  Children: decrement -> (m-1, z) on slice [m-1=0: empty at (R-1, z),
         claim 0]; z-move -> 1^V(m, z-1).

Both slices are self-closed; if mex(children-claims) == claim on a wide
grid and the far regions are uniform, the slice laws are proved.
"""
import sys
sys.setrecursionlimit(1000000)
from engine import H

def claimA(k, z):
    if k == 0:
        return 0
    if k == 1:
        if z == 3: return 0
        if z == 4: return 2
        return 1
    if k == 2:
        return 2 if z == 2 else 0
    return k % 2

def claimS(m, z):
    if m == 1:
        return claimA(1, z)
    if m == 2:
        return 2 if z == 3 else 0
    if m == 3:
        if z in (2, 4): return 2
        return 1 if z >= 5 else 0
    if m == 4:
        return 2 if z in (1, 3) else 0
    return m % 2

def mex(opts):
    g = 0
    while g in opts:
        g += 1
    return g

def checkA(kmax=24, zmax=26):
    BAD = 0; TOT = 0
    for k in range(0, kmax + 1):
        for z in range(0, zmax + 1):
            R = 2*k + z - 5
            if R < 0:
                continue
            TOT += 1
            if R == 0:
                if claimA(k, z) != 0:
                    BAD += 1; print(f"A-BAD base k={k} z={z}")
                continue
            opts = set()
            if k >= 1:
                opts.add(claimA(k - 1, z + 1) if (2*(k-1)+(z+1)-5) >= 0 else None)
                opts.discard(None)
            if z >= 1:
                opts.add(1 ^ claimA(k, z - 1))
            got = mex(opts)
            want = claimA(k, z)
            if got != want:
                BAD += 1
                if BAD <= 20: print(f"A-BAD k={k} z={z}: claim={want} mex={got} opts={sorted(opts)}")
    print(f"slice A: cells={TOT} BAD={BAD}")
    return BAD

def checkS(mmax=24, zmax=26):
    BAD = 0; TOT = 0
    for m in range(1, mmax + 1):
        for z in range(0, zmax + 1):
            R = m + z - 4
            if R < 0:
                continue
            TOT += 1
            if R == 0:
                if claimS(m, z) != 0:
                    BAD += 1; print(f"S-BAD base m={m} z={z}")
                continue
            opts = set()
            if m >= 2:
                opts.add(claimS(m - 1, z) if ((m-1)+z-4) >= 0 else None)
                opts.discard(None)
            else:
                opts.add(0)  # empty family: H = 0
            if z >= 1:
                opts.add(1 ^ claimS(m, z - 1))
            got = mex(opts)
            want = claimS(m, z)
            if got != want:
                BAD += 1
                if BAD <= 20: print(f"S-BAD m={m} z={z}: claim={want} mex={got} opts={sorted(opts)}")
    print(f"slice S: cells={TOT} BAD={BAD}")
    return BAD

def cross_engine(kmax=14, zmax=16, mmax=14):
    """cross-check both slice claims against the raw engine."""
    BAD = 0; TOT = 0
    for k in range(0, kmax + 1):
        for z in range(0, zmax + 1):
            R = 2*k + z - 5
            if R < 0: continue
            TOT += 1
            if H(R, tuple([1]*k), z) != claimA(k, z):
                BAD += 1; print(f"X-A k={k} z={z}")
    for m in range(1, mmax + 1):
        for z in range(0, zmax + 1):
            R = m + z - 4
            if R < 0: continue
            TOT += 1
            if H(R, (m,), z) != claimS(m, z):
                BAD += 1; print(f"X-S m={m} z={z}")
    print(f"cross-engine: cells={TOT} BAD={BAD}")
    return BAD

if __name__ == "__main__":
    b1 = checkA()
    b2 = checkS()
    b3 = cross_engine()
    print("ALL PASS" if (b1 + b2 + b3) == 0 else "FAILED")
