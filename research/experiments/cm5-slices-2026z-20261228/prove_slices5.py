#!/usr/bin/env python3
"""prove_slices5.py - closure checkers for the two c=j-5 boundary slice laws.

SLICE A7 (all-ones, line c=k-7): cells X=(1^k), R=2k+z-7 >= 0.
  Claim: k=0: 0 (z>=7, empty family); k=1: 0@z=5, 2@z=6, 1@z>=7;
         k=2: 2@z=4 else 0 (z>=3); k=3: 2@z in {2,4}, 0@z in {1,3}, 1@z>=5;
         k>=4: sandwich@4: 2@z=4, 1^(k%2 xor 1) @ z<4, k%2 @ z>4 (z>=0).
  Children: remove-a-one -> (k-1, z+1) on slice (R-1 = 2(k-1)+(z+1)-7);
            k=1 removal -> empty family (H == 0 everywhere);
            z-move -> 1^V(k, z-1).  Self-closed.

SLICE S6 (single, line c=-6): cells X=(m,), R=m+z-6 >= 0 (m=0: empty).
  Claim: m=0 (empty): 0 (z>=6); m=1: same row as A7 k=1; m=2: 2@z=5 else 0
         (z>=4); m=3: 2@z in {4,6}, 0@z in {3,5}, 1@z>=7;
         m=4: 2@z in {3,5}, 0 else (z>=2);
         m=5: 2@z in {2,4,6}, 0@z in {1,3,5}, 1@z>=7 (triple chain);
         m=6: 2@z in {1,3,5}, 0@z in {0,2,4}, 0@z>=6 (triple chain);
         m>=7: pure parity m%2 (z>=0)  [FIRST DEAD single-token slice].
  Children: m>=2 decrement -> (m-1, z) on slice; m=1 removal -> empty (0);
            z-move -> 1^V(m, z-1).  Self-closed.

Universal proof shape (mirrors prove_slices4.py of K3695 / prove_slices.py of cm3):
  (P1) row induction on k (A7) / m (S6): every child is either in row k-1/m-1
       (already proven) or same row at z-1 (z-induction inside the row);
       lex (row, z) induction. Empty family H == 0 (base, proved by R-induction).
  (P2) base rows k<=4 / m<=6: verified on a wide grid by closure AND by direct
       engine comparison (finite active window + uniform constant tail).
  (P3) step rows: A7 k>=5 (child row k-1>=4 is sandwich@4, sigma' = 1 xor sigma):
       the closure equation reduces to a uniform algebra identity in
       (parity, z-case) - checked symbolically over z-cases {0..6}.
       S6 m=7 (child row 6 = triple chain, finite support): machine-checked
       over all z; S6 m>=8 (child row m-1>=7 is parity 1 xor sigma):
       uniform identity in (parity, z-case).
"""
import sys
sys.setrecursionlimit(1000000)
from engine import H

def claimA7(k, z):
    if k == 0:
        return 0  # empty family: H = 0 everywhere
    if k == 1:
        if z == 5: return 0
        if z == 6: return 2
        return 1
    if k == 2:
        return 2 if z == 4 else 0
    if k == 3:
        if z in (2, 4): return 2
        if z in (1, 3): return 0
        return 1
    sg = k % 2
    if z == 4: return 2
    if z < 4: return 1 ^ sg
    return sg

def claimS6(m, z):
    if m == 0:
        return 0  # empty family: H = 0 everywhere
    if m == 1:
        return claimA7(1, z)
    if m == 2:
        return 2 if z == 5 else 0
    if m == 3:
        if z in (4, 6): return 2
        if z in (3, 5): return 0
        return 1
    if m == 4:
        return 2 if z in (3, 5) else 0
    if m == 5:
        if z in (2, 4, 6): return 2
        if z in (1, 3, 5): return 0
        return 1
    if m == 6:
        if z in (1, 3, 5): return 2
        return 0
    return m % 2

def mex(opts):
    g = 0
    while g in opts:
        g += 1
    return g

def closureA7(kmax=300, zmax=700):
    """closure: mex(children claims) == claim, over a deep grid. Claims only."""
    BAD = 0; TOT = 0
    for k in range(0, kmax + 1):
        for z in range(0, zmax + 1):
            R = 2*k + z - 7
            if R < 0:
                continue
            TOT += 1
            if R == 0:
                if claimA7(k, z) != 0:
                    BAD += 1; print(f"A7-BAD base k={k} z={z}")
                continue
            opts = set()
            if k >= 1:
                opts.add(claimA7(k - 1, z + 1))   # R-1 = 2(k-1)+(z+1)-7 >= 0
            if z >= 1:
                opts.add(1 ^ claimA7(k, z - 1))
            got = mex(opts)
            want = claimA7(k, z)
            if got != want:
                BAD += 1
                if BAD <= 20: print(f"A7-BAD k={k} z={z}: claim={want} mex={got} opts={sorted(opts)}")
    print(f"closure A7: cells={TOT} BAD={BAD}")
    return BAD

def closureS6(mmax=300, zmax=700):
    BAD = 0; TOT = 0
    for m in range(0, mmax + 1):
        for z in range(0, zmax + 1):
            R = m + z - 6
            if R < 0:
                continue
            TOT += 1
            if R == 0:
                if claimS6(m, z) != 0:
                    BAD += 1; print(f"S6-BAD base m={m} z={z}")
                continue
            opts = set()
            if m >= 1:
                # m=0 is the EMPTY family: no token, no m-move child.
                # m=1 removal -> empty family, value 0 == claimS6(0, z).
                opts.add(claimS6(m - 1, z))       # R-1 = (m-1)+z-6 >= 0
            if z >= 1:
                opts.add(1 ^ claimS6(m, z - 1))
            got = mex(opts)
            want = claimS6(m, z)
            if got != want:
                BAD += 1
                if BAD <= 20: print(f"S6-BAD m={m} z={z}: claim={want} mex={got} opts={sorted(opts)}")
    print(f"closure S6: cells={TOT} BAD={BAD}")
    return BAD

def step_algebra_A7():
    """P3 for A7: for k>=5 (sigma=k%2, child row k-1>=4 is sandwich@4 with
    sigma' = 1 xor sigma) the closure equation per z-case is uniform in
    (sigma, z-case). Child option c(z) = claimA7(k-1, z+1):
      z<=2: 1^(sigma') = sigma; z=3: 2; z>=4: sigma' = 1 xor sigma."""
    BAD = 0; TOT = 0
    for par in (0, 1):
        # v(z) built left-to-right from the uniform child option
        v = {}
        for z in range(0, 7):
            opts = set()
            if z <= 2:
                opts.add(par)          # 1 xor sigma' = par
            elif z == 3:
                opts.add(2)
            else:
                opts.add(1 ^ par)      # sigma' = 1 xor par
            if z >= 1:
                opts.add(1 ^ v[z - 1])
            v[z] = mex(opts)
            want = (2 if z == 4 else ((1 ^ par) if z < 4 else par))
            if v[z] != want:
                BAD += 1; print(f"A7-ALG-BAD par={par} z={z}: got {v[z]} want {want}")
            TOT += 1
        # constant tail z>=7: mex({1^par, 1^par}) = par
        if mex({1 ^ par}) != par:
            BAD += 1; print(f"A7-ALG-BAD tail par={par}")
        TOT += 1
    print(f"step algebra A7 (k>=5, both parities, z-cases 0..6 + tail): cells={TOT} BAD={BAD}")
    return BAD

def step_algebra_S6():
    """P3 for S6: m=7 (child row 6 = triple chain, finite support) machine-
    checked over all z; m>=8 (child row m-1>=7 is parity 1 xor sigma) is the
    uniform identity mex({1^sigma, 1^v(z-1)}) == sigma."""
    BAD = 0; TOT = 0
    # m=7 transition row: sigma=1, child = claimS6(6, z), claim = 1 everywhere
    v = {}
    for z in range(0, 12):
        opts = set()
        opts.add(claimS6(6, z))
        if z >= 1:
            opts.add(1 ^ v[z - 1])
        v[z] = mex(opts)
        if v[z] != 1:
            BAD += 1; print(f"S6-ALG-BAD m=7 z={z}: got {v[z]} want 1")
        TOT += 1
    # uniform step m>=8: both parities, z=0 and z>=1
    for par in (0, 1):
        for zcase in (0, 1):
            opts = set()
            opts.add(1 ^ par)          # child row m-1: (m-1)%2 = 1 xor par
            if zcase >= 1:
                opts.add(1 ^ par)      # 1 xor v(z-1) = 1 xor par
            if mex(opts) != par:
                BAD += 1; print(f"S6-ALG-BAD par={par} zcase={zcase}")
            TOT += 1
    print(f"step algebra S6 (m=7 all z; m>=8 both parities x z-cases): cells={TOT} BAD={BAD}")
    return BAD

def far_spots():
    """deep-tail engine spots: rows whose claims are constant far out,
    checked against the raw engine at large z (independent of the grid)."""
    BAD = 0; TOT = 0
    for k in [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 15, 23]:
        for z in [40, 60, 100, 160]:
            R = 2*k + z - 7
            if R < 0: continue
            TOT += 1
            if H(R, tuple([1]*k), z) != claimA7(k, z):
                BAD += 1; print(f"FAR-A7 k={k} z={z}")
    for m in [1, 2, 3, 4, 5, 6, 7, 8, 9, 15, 23]:
        for z in [40, 60, 100, 160]:
            R = m + z - 6
            if R < 0: continue
            TOT += 1
            if H(R, (m,), z) != claimS6(m, z):
                BAD += 1; print(f"FAR-S6 m={m} z={z}")
    print(f"far spots: cells={TOT} BAD={BAD}")
    return BAD

def cross_engine(kmax=24, zmax=40, mmax=24):
    """independent verification: raw engine vs claims."""
    BAD = 0; TOT = 0
    for k in range(0, kmax + 1):
        for z in range(0, zmax + 1):
            R = 2*k + z - 7
            if R < 0: continue
            TOT += 1
            if H(R, tuple([1]*k), z) != claimA7(k, z):
                BAD += 1; print(f"X-A7 k={k} z={z}")
    for m in range(1, mmax + 1):
        for z in range(0, zmax + 1):
            R = m + z - 6
            if R < 0: continue
            TOT += 1
            if H(R, (m,), z) != claimS6(m, z):
                BAD += 1; print(f"X-S6 m={m} z={z}")
    print(f"cross-engine: cells={TOT} BAD={BAD}")
    return BAD

if __name__ == "__main__":
    b = []
    b.append(closureA7())
    b.append(closureS6())
    b.append(step_algebra_A7())
    b.append(step_algebra_S6())
    b.append(cross_engine())
    b.append(far_spots())
    print("ALL PASS" if sum(b) == 0 else "FAILED")
