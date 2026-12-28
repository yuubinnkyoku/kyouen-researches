#!/usr/bin/env python3
"""prove_slices4.py - closure checkers for the two c=j-4 boundary slice laws.

SLICE A6 (all-ones, line c=k-6): cells X=(1^k), R=2k+z-6 >= 0.
  Claim: k=0: 0 (z>=6); k=1: 0@z=4, 2@z=5, 1@z>=6; k=2: 2@z=3 else 0 (z>=2);
         k=3: 2@z in {1,3}, 0@z in {0,2}, 1@z>=4; k=4: 2@z=1 else 0 (z>=0);
         k=5: 0@z=0, 2@z=1, 1@z>=2; k=6: 0 (z>=0); k>=7: k%2 (z>=0).
  Children: remove-a-one -> (k-1, z+1) on slice (R-1 = 2(k-1)+(z+1)-6);
            z-move -> 1^V(k, z-1).  Self-closed.

SLICE S5 (single, line c=-5): cells X=(m,), R=m+z-5 >= 0.
  Claim: m=0 (empty): 0; m=1: same row as A6 k=1; m=2: 2@z=4 else 0 (z>=3);
         m=3: 2@z in {3,5}, 0@z in {2,4}, 1@z>=6; m=4: 2@z in {2,4} else 0 (z>=1);
         m=5: 2@z in {1,3,5}, 0@z in {0,2,4}, 1@z>=6 (triple spike);
         m>=6: sandwich: 1^(m%2) @ z<m, 2 @ z=m, m%2 @ z>m.
  Children: m>=2 decrement -> (m-1, z) on slice; m=1 removal -> empty (0);
            z-move -> 1^V(m, z-1).  Self-closed.

Universal proof shape (mirrors prove_slices.py of cm3):
  (P1) row induction on k (A6) / m (S5): every child is either in row k-1/m-1
       (already proven) or same row at z-1 (z-induction inside the row).
  (P2) base rows k<=7 / m<=6: verified on a wide grid by closure AND by direct
       engine comparison (finite active window + uniform constant tail, whose
       closure equation is checked at machine depth and is z-uniform).
  (P3) step rows k>=8 / m>=7: the closure equation reduces to a uniform algebra
       identity in (parity, z-case) only - checked symbolically here by
       enumerating all case types, and mechanically on a deep grid.
"""
import sys
sys.setrecursionlimit(1000000)
from engine import H

def claimA6(k, z):
    if k == 0:
        return 0
    if k == 1:
        if z == 4: return 0
        if z == 5: return 2
        return 1
    if k == 2:
        return 2 if z == 3 else 0
    if k == 3:
        if z in (1, 3): return 2
        if z in (0, 2): return 0
        return 1
    if k == 4:
        return 2 if z == 1 else 0
    if k == 5:
        if z == 0: return 0
        if z == 1: return 2
        return 1
    if k == 6:
        return 0
    return k % 2

def claimS5(m, z):
    if m == 0:
        return 0  # empty family: H = 0 everywhere
    if m == 1:
        return claimA6(1, z)
    if m == 2:
        return 2 if z == 4 else 0
    if m == 3:
        if z in (3, 5): return 2
        if z in (2, 4): return 0
        return 1
    if m == 4:
        return 2 if z in (2, 4) else 0
    if m == 5:
        if z in (1, 3, 5): return 2
        if z in (0, 2, 4): return 0
        return 1
    if z < m: return 1 ^ (m % 2)
    if z == m: return 2
    return m % 2

def mex(opts):
    g = 0
    while g in opts:
        g += 1
    return g

def closureA6(kmax=300, zmax=700):
    """closure: mex(children claims) == claim, over a deep grid. Claims only."""
    BAD = 0; TOT = 0
    for k in range(0, kmax + 1):
        for z in range(0, zmax + 1):
            R = 2*k + z - 6
            if R < 0:
                continue
            TOT += 1
            if R == 0:
                if claimA6(k, z) != 0:
                    BAD += 1; print(f"A6-BAD base k={k} z={z}")
                continue
            opts = set()
            if k >= 1:
                opts.add(claimA6(k - 1, z + 1))   # R-1 = 2(k-1)+(z+1)-6 >= 0
            if z >= 1:
                opts.add(1 ^ claimA6(k, z - 1))
            got = mex(opts)
            want = claimA6(k, z)
            if got != want:
                BAD += 1
                if BAD <= 20: print(f"A6-BAD k={k} z={z}: claim={want} mex={got} opts={sorted(opts)}")
    print(f"closure A6: cells={TOT} BAD={BAD}")
    return BAD

def closureS5(mmax=300, zmax=700):
    BAD = 0; TOT = 0
    for m in range(0, mmax + 1):
        for z in range(0, zmax + 1):
            R = m + z - 5
            if R < 0:
                continue
            TOT += 1
            if R == 0:
                if claimS5(m, z) != 0:
                    BAD += 1; print(f"S5-BAD base m={m} z={z}")
                continue
            opts = set()
            opts.add(claimS5(m - 1, z))           # R-1 = (m-1)+z-5 >= 0
            if z >= 1:
                opts.add(1 ^ claimS5(m, z - 1))
            got = mex(opts)
            want = claimS5(m, z)
            if got != want:
                BAD += 1
                if BAD <= 20: print(f"S5-BAD m={m} z={z}: claim={want} mex={got} opts={sorted(opts)}")
    print(f"closure S5: cells={TOT} BAD={BAD}")
    return BAD

def step_algebra_A6():
    """P3 for A6: for k>=8 the closure equation is the uniform identity
    mex({(k-1)%2, 1 xor k%2}) == k%2, for both parities and z=0 / z>=1."""
    BAD = 0
    for par in (0, 1):
        for zcase in (0, 1):
            opts = set()
            opts.add((par + 1) % 2)               # (k-1)%2 with k%2=par
            if zcase >= 1:
                opts.add(1 ^ par)                 # 1 xor claim(k,z-1)=k%2=par
            if mex(opts) != par:
                BAD += 1; print(f"A6-ALG-BAD par={par} zcase={zcase}")
    print(f"step algebra A6 (k>=8): {'PASS' if BAD == 0 else 'FAIL'}")
    return BAD

def step_algebra_S5():
    """P3 for S5: for m>=7 (sigma=m%2, child row m-1>=6 is a sandwich with
    z*'=m-1) the closure equation per z-case is uniform in (sigma, z-case)."""
    BAD = 0; TOT = 0
    # enumerate z cases explicitly against the closed-form rows;
    # m=7 (odd) and m=8 (even) represent both parities of the uniform step.
    for m in (7, 8, 9, 10):
        sig = m % 2
        for z in range(0, m + 4):
                opts = set()
                opts.add(claimS5(m - 1, z))
                if z >= 1:
                    opts.add(1 ^ claimS5(m, z - 1))
                if mex(opts) != claimS5(m, z):
                    BAD += 1; print(f"S5-ALG-BAD m={m} z={z}")
                TOT += 1
    print(f"step algebra S5 (m in {{7,8,9,10}}, all z-cases): cells={TOT} BAD={BAD}")
    return BAD

def far_spots():
    """deep-tail engine spots: rows whose claims are constant far out,
    checked against the raw engine at large z (independent of the grid)."""
    BAD = 0; TOT = 0
    for k in [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 15, 23]:
        for z in [40, 60, 100, 160]:
            R = 2*k + z - 6
            if R < 0: continue
            TOT += 1
            if H(R, tuple([1]*k), z) != claimA6(k, z):
                BAD += 1; print(f"FAR-A6 k={k} z={z}")
    for m in [1, 2, 3, 4, 5, 6, 7, 8, 9, 15, 23]:
        for z in [40, 60, 100, 160]:
            R = m + z - 5
            if R < 0: continue
            TOT += 1
            if H(R, (m,), z) != claimS5(m, z):
                BAD += 1; print(f"FAR-S5 m={m} z={z}")
    print(f"far spots: cells={TOT} BAD={BAD}")
    return BAD

def cross_engine(kmax=24, zmax=40, mmax=24):
    """independent verification: raw engine vs claims."""
    BAD = 0; TOT = 0
    for k in range(0, kmax + 1):
        for z in range(0, zmax + 1):
            R = 2*k + z - 6
            if R < 0: continue
            TOT += 1
            if H(R, tuple([1]*k), z) != claimA6(k, z):
                BAD += 1; print(f"X-A6 k={k} z={z}")
    for m in range(1, mmax + 1):
        for z in range(0, zmax + 1):
            R = m + z - 5
            if R < 0: continue
            TOT += 1
            if H(R, (m,), z) != claimS5(m, z):
                BAD += 1; print(f"X-S5 m={m} z={z}")
    print(f"cross-engine: cells={TOT} BAD={BAD}")
    return BAD

if __name__ == "__main__":
    b = []
    b.append(closureA6())
    b.append(closureS5())
    b.append(step_algebra_A6())
    b.append(step_algebra_S5())
    b.append(cross_engine())
    b.append(far_spots())
    print("ALL PASS" if sum(b) == 0 else "FAILED")
