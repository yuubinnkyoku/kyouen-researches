#!/usr/bin/env python3
"""prove_slices6.py - closure checkers for the two c=j-6 boundary slice laws.

SLICE A8 (all-ones, line c=k-8): cells X=(1^k), R=2k+z-8 >= 0.
  Claim: k=0: 0 (z>=8, empty family); k=1: 0@6, 2@7, 1@>=8;
         k=2: 2@5 else 0 (z>=4); k=3: 2@{3,5}, 0@{2,4}, 1@>=6;
         k=4: 2@{1,3}, 0 else; k=5: 2@{1,3}, 0@{0,2}, 1@>=4;
         k=6: 2@1 else 0; k=7: 2@1, 0@0, 1@>=2;
         k>=8: PURE PARITY k%2 (all z>=0)  [FIRST DEAD all-ones slice].
  Children: remove-a-one -> (k-1, z+1); k=1 removal -> empty (0);
            z-move -> 1^V(k, z-1).  Self-closed.

SLICE S7 (single, line c=-7): cells X=(m,), R=m+z-7 >= 0 (m=0: empty).
  Claim: m=0: 0 (z>=7); m=1: 0@6, 2@7, 1@>=8; m=2: 2@6 else 0 (z>=5);
         m=3: 2@{5,7}, 0@{4,6}, 1@>=8; m=4: 2@{4,6}, 0@{3,5}, 0@>=7;
         m=5: 2@{3,5,7}, 0@{2,4,6}, 1@>=8; m=6: 2@{2,4,6}, 0 else (z>=1);
         m=7: 2@{1,3,5,7}, 0@{0,2,4,6}, 1@>=8 (QUADRUPLE chain);
         m>=8: MOVING SANDWICH @ z=m: 2@z=m, 1^(m%2) @ z<m, m%2 @ z>m
         [FIRST moving sandwich: z* = m, slope +1 -> ALIVE, non-collapse].
  Children: m>=2 decrement -> (m-1, z); m=1 removal -> empty (0);
            z-move -> 1^V(m, z-1).  Self-closed.

Universal proof shape (same as prove_slices5.py / K3698):
  (P1) lex (row, z) induction; empty family H == 0 (R-induction).
  (P2) base rows k<=7 / m<=7: closure on deep grid + raw engine cross-check.
  (P3) A8: k=8 transition row (child row 7 has finite support) machine-checked;
       k>=9 uniform identity mex({1^sigma, 1^sigma}) = sigma.
       S7: m=8 transition row (child row 7 = quadruple chain) machine-checked;
       m>=9 uniform 5-case algebra (z-cases: early / m-1 / m / m+1 / tail).
"""
import sys
sys.setrecursionlimit(1000000)
from engine import H

def claimA8(k, z):
    if k == 0:
        return 0
    if k == 1:
        if z == 6: return 0
        if z == 7: return 2
        return 1
    if k == 2:
        return 2 if z == 5 else 0
    if k == 3:
        if z in (3, 5): return 2
        if z in (2, 4): return 0
        return 1
    if k == 4:
        return 2 if z in (1, 3) else 0
    if k == 5:
        if z in (1, 3): return 2
        if z in (0, 2): return 0
        return 1
    if k == 6:
        return 2 if z == 1 else 0
    if k == 7:
        if z == 1: return 2
        if z == 0: return 0
        return 1
    return k % 2

def claimS7(m, z):
    if m == 0:
        return 0
    if m == 1:
        if z == 6: return 0
        if z == 7: return 2
        return 1
    if m == 2:
        return 2 if z == 6 else 0
    if m == 3:
        if z in (5, 7): return 2
        if z in (4, 6): return 0
        return 1
    if m == 4:
        if z in (4, 6): return 2
        return 0
    if m == 5:
        if z in (3, 5, 7): return 2
        if z in (2, 4, 6): return 0
        return 1
    if m == 6:
        if z in (2, 4, 6): return 2
        return 0
    if m == 7:
        if z in (1, 3, 5, 7): return 2
        return 0 if z <= 6 else 1
    sg = m % 2
    if z == m: return 2
    if z < m: return 1 ^ sg
    return sg

def mex(opts):
    g = 0
    while g in opts:
        g += 1
    return g

def closureA8(kmax=300, zmax=700):
    BAD = 0; TOT = 0
    for k in range(0, kmax + 1):
        for z in range(0, zmax + 1):
            R = 2*k + z - 8
            if R < 0:
                continue
            TOT += 1
            if R == 0:
                if claimA8(k, z) != 0:
                    BAD += 1; print(f"A8-BAD base k={k} z={z}")
                continue
            opts = set()
            if k >= 1:
                opts.add(claimA8(k - 1, z + 1))
            if z >= 1:
                opts.add(1 ^ claimA8(k, z - 1))
            got = mex(opts)
            want = claimA8(k, z)
            if got != want:
                BAD += 1
                if BAD <= 20: print(f"A8-BAD k={k} z={z}: claim={want} mex={got} opts={sorted(opts)}")
    print(f"closure A8: cells={TOT} BAD={BAD}")
    return BAD

def closureS7(mmax=300, zmax=700):
    BAD = 0; TOT = 0
    for m in range(0, mmax + 1):
        for z in range(0, zmax + 1):
            R = m + z - 7
            if R < 0:
                continue
            TOT += 1
            if R == 0:
                if claimS7(m, z) != 0:
                    BAD += 1; print(f"S7-BAD base m={m} z={z}")
                continue
            opts = set()
            if m >= 1:
                # m=0 is the EMPTY family: no token, no m-move child.
                # m=1 removal -> empty family, value 0 == claimS7(0, z).
                opts.add(claimS7(m - 1, z))
            if z >= 1:
                opts.add(1 ^ claimS7(m, z - 1))
            got = mex(opts)
            want = claimS7(m, z)
            if got != want:
                BAD += 1
                if BAD <= 20: print(f"S7-BAD m={m} z={z}: claim={want} mex={got} opts={sorted(opts)}")
    print(f"closure S7: cells={TOT} BAD={BAD}")
    return BAD

def step_algebra_A8():
    """P3 for A8: k=8 transition (child row 7: 2@1, 0@0, 1@>=2, finite
    support) machine-checked over all z; k>=9 (child row k-1>=8 is pure
    parity 1^sigma) uniform identity."""
    BAD = 0; TOT = 0
    # k=8: sigma=0, claim 0 everywhere
    v = {}
    for z in range(0, 12):
        opts = set()
        opts.add(claimA8(7, z + 1))
        if z >= 1:
            opts.add(1 ^ v[z - 1])
        v[z] = mex(opts)
        if v[z] != 0:
            BAD += 1; print(f"A8-ALG-BAD k=8 z={z}: got {v[z]} want 0")
        TOT += 1
    # k>=9: both parities, z=0 and z>=1
    for par in (0, 1):
        for zcase in (0, 1):
            opts = set()
            opts.add(1 ^ par)          # child row k-1: (k-1)%2 = 1 xor par
            if zcase >= 1:
                opts.add(1 ^ par)      # 1 xor v(z-1) = 1 xor par
            if mex(opts) != par:
                BAD += 1; print(f"A8-ALG-BAD par={par} zcase={zcase}")
            TOT += 1
    print(f"step algebra A8 (k=8 all z; k>=9 both parities x z-cases): cells={TOT} BAD={BAD}")
    return BAD

def step_algebra_S7():
    """P3 for S7: m=8 transition (child row 7 = quadruple chain, finite
    support) machine-checked over all z; m>=9 (child row m-1>=8 is the
    moving sandwich at z=m-1 with sigma' = 1 xor sigma) uniform 5-case
    algebra. Child option c(z) = claimS7(m-1, z):
      z <= m-2: 1^sigma' = sigma; z = m-1: 2; z >= m: sigma' = 1^sigma."""
    BAD = 0; TOT = 0
    # m=8: sigma=0, claim: 2@8, 1@z<8, 0@z>8
    v = {}
    for z in range(0, 14):
        opts = set()
        opts.add(claimS7(7, z))
        if z >= 1:
            opts.add(1 ^ v[z - 1])
        v[z] = mex(opts)
        want = 2 if z == 8 else (1 if z < 8 else 0)
        if v[z] != want:
            BAD += 1; print(f"S7-ALG-BAD m=8 z={z}: got {v[z]} want {want}")
        TOT += 1
    # m>=9: both parities, z-cases: 0 (early, incl. z=0), m-1, m, m+1, tail
    for par in (0, 1):
        sp = 1 ^ par   # sigma' of child row m-1
        v = {}
        # build left-to-right over symbolic z-cases 0..m+2 (relative layout)
        # z-cases in order: early(0..m-2), m-1, m, m+1, tail(m+2..)
        # we simulate with a small relative grid: positions 0..12 with
        # m-1 -> 9, m -> 10, m+1 -> 11, tail -> 12, early -> 0..8
        for z in range(0, 13):
            opts = set()
            if z <= 8:
                opts.add(1 ^ sp)       # c = sigma (early)
            elif z == 9:
                opts.add(2)            # c = 2 (z = m-1)
            else:
                opts.add(sp)           # c = sigma' (z >= m)
            if z >= 1:
                opts.add(1 ^ v[z - 1])
            v[z] = mex(opts)
            if z <= 8:
                want = 1 ^ par
            elif z == 9:
                want = 1 ^ par
            elif z == 10:
                want = 2
            elif z == 11:
                want = par
            else:
                want = par
            if v[z] != want:
                BAD += 1; print(f"S7-ALG-BAD par={par} z={z}: got {v[z]} want {want}")
            TOT += 1
    print(f"step algebra S7 (m=8 all z; m>=9 both parities x 5 z-cases): cells={TOT} BAD={BAD}")
    return BAD

def far_spots():
    """deep-tail engine spots at large z (independent of the grid)."""
    BAD = 0; TOT = 0
    for k in [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 15, 23, 40]:
        for z in [40, 60, 100, 160]:
            R = 2*k + z - 8
            if R < 0: continue
            TOT += 1
            if H(R, tuple([1]*k), z) != claimA8(k, z):
                BAD += 1; print(f"FAR-A8 k={k} z={z}")
    # S7: sandwich moves with m; check around z=m
    for m in [1, 2, 3, 4, 5, 6, 7, 8, 9, 15, 23, 40]:
        for dz in [-5, -2, -1, 0, 1, 2, 5, 20, 60]:
            z = m + dz
            if z < 0: continue
            R = m + z - 7
            if R < 0: continue
            TOT += 1
            if H(R, (m,), z) != claimS7(m, z):
                BAD += 1; print(f"FAR-S7 m={m} z={z}")
    print(f"far spots: cells={TOT} BAD={BAD}")
    return BAD

def cross_engine(kmax=30, zmax=70, mmax=30):
    """independent verification: raw engine vs claims."""
    BAD = 0; TOT = 0
    for k in range(0, kmax + 1):
        for z in range(0, zmax + 1):
            R = 2*k + z - 8
            if R < 0: continue
            TOT += 1
            if H(R, tuple([1]*k), z) != claimA8(k, z):
                BAD += 1; print(f"X-A8 k={k} z={z}")
    for m in range(1, mmax + 1):
        for z in range(0, zmax + 1):
            R = m + z - 7
            if R < 0: continue
            TOT += 1
            if H(R, (m,), z) != claimS7(m, z):
                BAD += 1; print(f"X-S7 m={m} z={z}")
    print(f"cross-engine: cells={TOT} BAD={BAD}")
    return BAD

if __name__ == "__main__":
    b = []
    b.append(closureA8())
    b.append(closureS7())
    b.append(step_algebra_A8())
    b.append(step_algebra_S7())
    b.append(cross_engine())
    b.append(far_spots())
    print("ALL PASS" if sum(b) == 0 else "FAILED")
