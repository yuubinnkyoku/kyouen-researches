#!/usr/bin/env python3
"""prove_slices7.py - closure checkers for the two c=j-7 boundary slice laws.

SLICE A9 (all-ones, line c=k-9): cells X=(1^k), R=2k+z-9 >= 0.
  Claim: k=0: 0 (z>=9, empty family); k=1: 0@7, 2@8, 1@>=9;
         k=2: 2@6 else 0 (z>=5); k=3: 2@{4,6}, 0@{3,5}, 1@>=7;
         k=4: 2@{2,4}, 0 else (z>=1);
         k>=5: PURE PARITY k%2 (all z>=0)  [EARLIEST all-ones death in the
         series: A8 died at k>=8, A9 dies at k>=5].
  Children: remove-a-one -> (k-1, z+1); k=1 removal -> empty (0, z+1 - value
  0 for every z, so claim(0,z)=0 covers it); z-move -> 1^V(k, z-1).
  Self-closed.

SLICE S8 (single, line c=-8): cells X=(m,), R=m+z-8 >= 0, m>=1
  (m=0 is NOT a slice cell: the m=1 removal child is the EMPTY family (),
  which is 0 for all (R,z); the (0,) 0-token row printed by the K3705 probe
  is a probe artifact, out of family, see NOTES).
  Claim: m=1: 0@7, 2@8, 1@>=9; m=2: 2@7 else 0 (z>=6);
         m=3: 2@{6,8}, 0@{5,7}, 1@>=9; m=4: 2@{5,7}, 0 else (z>=4);
         m=5: 2@{4,6,8}, 0@{3,5,7}, 1@>=9 (triple chain);
         m=6: 2@{3,5,7}, 0 else (z>=2) (triple chain);
         m=7: 2@{2,4,6,8}, 0@{1,3,5,7}, 1@>=9 (QUADRUPLE chain);
         m=8: 2@{1,3,5,7}, 0 else (z>=0) (QUADRUPLE chain, odd positions);
         m>=9: PURE PARITY m%2 (all z>=0)  [dead, like S6; S7 was alive].
  Uniform base-row form (1<=m<=8): 2 @ {z in [8-m,8]: z =/= m mod 2},
  0 @ {z in [8-m,8]: z == m mod 2}, m%2 @ z>=9.
  Children: m>=2 decrement -> (m-1, z); m=1 removal -> empty family (0);
            z-move -> 1^V(m, z-1).  Self-closed.

Universal proof shape (same as prove_slices5.py / prove_slices6.py):
  (P1) lex (row, z) induction; empty family H == 0 (R-induction).
  (P2) base rows A9 k<=4 / S8 m<=8: closure on deep grid + raw engine
       cross-check + far spots.
  (P3) A9: k=5 transition row (child row 4 has finite support) machine-checked
       over all z; k>=6 uniform identity mex({1^sigma, 1^sigma}) = sigma.
       S8: m=9 transition row (child row 8 = odd-position quadruple chain,
       finite support) machine-checked over all z; m>=10 uniform identity.
"""
import sys
sys.setrecursionlimit(1000000)
from engine import H


def claimA9(k, z):
    if k == 0:
        return 0
    if k == 1:
        if z == 7:
            return 0
        if z == 8:
            return 2
        return 1
    if k == 2:
        return 2 if z == 6 else 0
    if k == 3:
        if z in (4, 6):
            return 2
        if z in (3, 5):
            return 0
        return 1
    if k == 4:
        return 2 if z in (2, 4) else 0
    return k % 2


def claimS8(m, z):
    if m == 0:
        # EMPTY family (the m=1 removal child): 0 for all R>=0, z>=0.
        # Domain of the m=0 slice row is z>=8, but the value is 0 everywhere.
        return 0
    if m <= 8:
        if z <= 8:
            return 2 if (z - m) % 2 else 0
        return m % 2
    return m % 2


def mex(opts):
    g = 0
    while g in opts:
        g += 1
    return g


def closureA9(kmax=300, zmax=700):
    BAD = 0
    TOT = 0
    for k in range(0, kmax + 1):
        for z in range(0, zmax + 1):
            R = 2 * k + z - 9
            if R < 0:
                continue
            TOT += 1
            if R == 0:
                if claimA9(k, z) != 0:
                    BAD += 1
                    print(f"A9-BAD base k={k} z={z}")
                continue
            opts = set()
            if k >= 1:
                opts.add(claimA9(k - 1, z + 1))
            if z >= 1:
                opts.add(1 ^ claimA9(k, z - 1))
            got = mex(opts)
            want = claimA9(k, z)
            if got != want:
                BAD += 1
                if BAD <= 20:
                    print(f"A9-BAD k={k} z={z}: claim={want} mex={got} opts={sorted(opts)}")
    print(f"closure A9: cells={TOT} BAD={BAD}")
    return BAD


def closureS8(mmax=300, zmax=700):
    BAD = 0
    TOT = 0
    for m in range(0, mmax + 1):
        for z in range(0, zmax + 1):
            R = m + z - 8
            if R < 0:
                continue
            TOT += 1
            if R == 0:
                if claimS8(m, z) != 0:
                    BAD += 1
                    print(f"S8-BAD base m={m} z={z}")
                continue
            opts = set()
            if m >= 1:
                # m=1 removal -> EMPTY family, value 0 == claimS8(0, z)
                # (the empty family is 0 for every (R, z), so the z+1 of the
                # engine's removal child does not change the value).
                opts.add(claimS8(m - 1, z))
            if z >= 1:
                opts.add(1 ^ claimS8(m, z - 1))
            got = mex(opts)
            want = claimS8(m, z)
            if got != want:
                BAD += 1
                if BAD <= 20:
                    print(f"S8-BAD m={m} z={z}: claim={want} mex={got} opts={sorted(opts)}")
    print(f"closure S8: cells={TOT} BAD={BAD}")
    return BAD


def step_algebra_A9():
    """P3 for A9: k=5 transition (child row 4: 2@{2,4}, 0 elsewhere, finite
    support) machine-checked over all z; k>=6 (child row k-1>=5 is pure
    parity 1^sigma) uniform identity."""
    BAD = 0
    TOT = 0
    # k=5: sigma=1, claim 1 everywhere
    v = {}
    for z in range(0, 14):
        opts = set()
        opts.add(claimA9(4, z + 1))
        if z >= 1:
            opts.add(1 ^ v[z - 1])
        v[z] = mex(opts)
        if v[z] != 1:
            BAD += 1
            print(f"A9-ALG-BAD k=5 z={z}: got {v[z]} want 1")
        TOT += 1
    # k>=6: both parities, z=0 and z>=1
    for par in (0, 1):
        for zcase in (0, 1):
            opts = set()
            opts.add(1 ^ par)          # child row k-1: (k-1)%2 = 1 xor par
            if zcase >= 1:
                opts.add(1 ^ par)      # 1 xor v(z-1) = 1 xor par
            if mex(opts) != par:
                BAD += 1
                print(f"A9-ALG-BAD par={par} zcase={zcase}")
            TOT += 1
    print(f"step algebra A9 (k=5 all z; k>=6 both parities x z-cases): cells={TOT} BAD={BAD}")
    return BAD


def step_algebra_S8():
    """P3 for S8: m=9 transition (child row 8 = odd-position quadruple
    chain 2@{1,3,5,7}, 0 elsewhere incl. tail 8%2=0, finite support)
    machine-checked over all z; m>=10 (child row m-1>=9 is pure parity)
    uniform identity (simpler than S7: no moving sandwich, the child row
    is a CONSTANT sigma' for all z)."""
    BAD = 0
    TOT = 0
    # m=9: sigma=1, claim 1 everywhere
    v = {}
    for z in range(0, 16):
        opts = set()
        opts.add(claimS8(8, z))
        if z >= 1:
            opts.add(1 ^ v[z - 1])
        v[z] = mex(opts)
        if v[z] != 1:
            BAD += 1
            print(f"S8-ALG-BAD m=9 z={z}: got {v[z]} want 1")
        TOT += 1
    # m>=10: both parities; child row m-1 is the constant (1 xor par)
    for par in (0, 1):
        for zcase in (0, 1):
            opts = set()
            opts.add(1 ^ par)          # child row m-1: constant (m-1)%2
            if zcase >= 1:
                opts.add(1 ^ par)      # 1 xor v(z-1) = 1 xor par
            if mex(opts) != par:
                BAD += 1
                print(f"S8-ALG-BAD par={par} zcase={zcase}")
            TOT += 1
    print(f"step algebra S8 (m=9 all z; m>=10 both parities x z-cases): cells={TOT} BAD={BAD}")
    return BAD


def far_spots():
    """deep-tail engine spots at large z (independent of the grid)."""
    BAD = 0
    TOT = 0
    for k in [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 15, 23, 40]:
        for z in [40, 60, 100, 160]:
            R = 2 * k + z - 9
            if R < 0:
                continue
            TOT += 1
            if H(R, tuple([1] * k), z) != claimA9(k, z):
                BAD += 1
                print(f"FAR-A9 k={k} z={z}")
    # S8: check the tail far beyond the window and around the window edge
    for m in [1, 2, 3, 4, 5, 6, 7, 8, 9, 15, 23, 40]:
        for dz in [-5, -2, -1, 0, 1, 2, 5, 20, 60]:
            z = 8 + dz
            if z < 0:
                continue
            R = m + z - 8
            if R < 0:
                continue
            TOT += 1
            if H(R, (m,), z) != claimS8(m, z):
                BAD += 1
                print(f"FAR-S8 m={m} z={z}")
    print(f"far spots: cells={TOT} BAD={BAD}")
    return BAD


def cross_engine(kmax=30, zmax=70, mmax=30):
    """independent verification: raw engine vs claims."""
    BAD = 0
    TOT = 0
    for k in range(0, kmax + 1):
        for z in range(0, zmax + 1):
            R = 2 * k + z - 9
            if R < 0:
                continue
            TOT += 1
            if H(R, tuple([1] * k), z) != claimA9(k, z):
                BAD += 1
                print(f"X-A9 k={k} z={z}")
    for m in range(1, mmax + 1):
        for z in range(0, zmax + 1):
            R = m + z - 8
            if R < 0:
                continue
            TOT += 1
            if H(R, (m,), z) != claimS8(m, z):
                BAD += 1
                print(f"X-S8 m={m} z={z}")
    # empty-family sanity: H(R, (), z) == 0 for all R>=0, z>=0 (the m=1
    # removal child and the k=1 removal child)
    for R in range(0, 20):
        for z in range(0, 20):
            TOT += 1
            if H(R, (), z) != 0:
                BAD += 1
                print(f"X-EMPTY R={R} z={z}")
    print(f"cross-engine: cells={TOT} BAD={BAD}")
    return BAD


if __name__ == "__main__":
    b = []
    b.append(closureA9())
    b.append(closureS8())
    b.append(step_algebra_A9())
    b.append(step_algebra_S8())
    b.append(cross_engine())
    b.append(far_spots())
    print("ALL PASS" if sum(b) == 0 else "FAILED")
