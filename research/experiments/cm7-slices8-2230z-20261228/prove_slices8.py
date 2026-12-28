#!/usr/bin/env python3
"""prove_slices8.py - closure checkers for the two c=j-8 boundary slice laws
(next layer after K3712's A9/S8; probe K3714 predicted/observed these).

SLICE S9 (single token, line c=-9): cells X=(m,), R=m+z-9 >= 0, m>=1
  (m=0 is NOT a slice cell: the m=1 removal child is the EMPTY family (),
  0 for all (R,z); the (0,) 0-token row printed by the probe is an artifact,
  out of family, K3695/K3698 convention).
  Claim: base rows 1<=m<=9: ECHO(w,0) with w=8+(m%2):
         2 @ {z<=w: z==w mod 2}, 0 @ {z<=w: z!=w mod 2}, m%2 @ z>w.
         (m=1 is FIT@9 on its visible domain z>=8 - a special case of the
         uniform echo form, exactly like S8's m=1.)
         m>=10: MOVING SANDWICH FIT@m (ALIVE - the K3712 alternation law
         6th point, s=8 even):
         2 @ z=m, (1^sigma) @ z<m, sigma @ z>m, sigma=m%2.
  Children: m>=2 decrement -> (m-1, z); m=1 removal -> empty family (0,
  z+1 irrelevant since empty is 0 everywhere); z-move -> 1^V(m, z-1).
  Self-closed.

SLICE A10 (all-ones, line c=k-10): cells X=(1^k), R=2k+z-10 >= 0.
  Claim: k=0: 0 (empty family, z>=10);
         k=1: 0@8, 2@9, 1@>=10;
         2<=k<=8: ECHO staircase w(k)=7-2*floor((k-2)/2):
           (k=2,3)->w=7, (4,5)->5, (6,7)->3, (8)->1:
           2 @ {z<=w: z==w mod 2}, 0 @ {z<=w: z!=w mod 2}, k%2 @ z>w;
         k=9: FIT@1 (ISOLATED ALIVE ROW): 0@0, 2@1, 1@>=2;
         k>=10: PURE PARITY k%2 (dead).
  Children: remove-a-one -> (k-1, z+1); k=1 removal -> empty (0);
            z-move -> 1^V(k, z-1).  Self-closed.

Universal proof shape (same as prove_slices5/6/7.py, K3700 framework):
  (P1) lex (row, z) induction; empty family H == 0 (R-induction).
  (P2) base rows S9 m<=9 / A10 k<=9: closure on deep grid + raw engine
       cross-check + far spots.
  (P3) S9: m=10 transition row (child row 9 = ECHO(9,0), constant tail 1)
       machine-checked over all z (explicit window + uniform z>=12);
       m>=11 uniform identity: child row m-1 is the FIT@(m-1) sandwich,
       4 z-cases (z<m-1, z=m-1, z=m, z>m) x 2 parities.
       A10: k=10 transition row (child row 9 = FIT@1, constant tail 1)
       machine-checked over all z; k>=11 uniform identity (child row
       k-1 >= 10 pure parity).
"""
import sys
sys.setrecursionlimit(1000000)
from engine import H


def claimS9(m, z):
    if m == 0:
        # EMPTY family (the m=1 removal child): 0 for all R>=0, z>=0.
        return 0
    if m <= 9:
        w = 8 + (m % 2)
        if z <= w:
            return 2 if (z - w) % 2 == 0 else 0
        return m % 2
    sigma = m % 2
    if z < m:
        return 1 ^ sigma
    if z == m:
        return 2
    return sigma


def claimA10(k, z):
    if k == 0:
        return 0
    if k == 1:
        if z == 8:
            return 0
        if z == 9:
            return 2
        return 1
    if k <= 8:
        w = 7 - 2 * ((k - 2) // 2)
        if z <= w:
            return 2 if (z - w) % 2 == 0 else 0
        return k % 2
    if k == 9:
        if z == 0:
            return 0
        if z == 1:
            return 2
        return 1
    return k % 2


def mex(opts):
    g = 0
    while g in opts:
        g += 1
    return g


def closureS9(mmax=300, zmax=700):
    BAD = 0
    TOT = 0
    for m in range(0, mmax + 1):
        for z in range(0, zmax + 1):
            R = m + z - 9
            if R < 0:
                continue
            TOT += 1
            if R == 0:
                if claimS9(m, z) != 0:
                    BAD += 1
                    print(f"S9-BAD base m={m} z={z}")
                continue
            opts = set()
            if m >= 1:
                # m=1 removal -> EMPTY family, value 0 == claimS9(0, z)
                opts.add(claimS9(m - 1, z))
            if z >= 1:
                opts.add(1 ^ claimS9(m, z - 1))
            got = mex(opts)
            want = claimS9(m, z)
            if got != want:
                BAD += 1
                if BAD <= 20:
                    print(f"S9-BAD m={m} z={z}: claim={want} mex={got} opts={sorted(opts)}")
    print(f"closure S9: cells={TOT} BAD={BAD}")
    return BAD


def closureA10(kmax=300, zmax=700):
    BAD = 0
    TOT = 0
    for k in range(0, kmax + 1):
        for z in range(0, zmax + 1):
            R = 2 * k + z - 10
            if R < 0:
                continue
            TOT += 1
            if R == 0:
                if claimA10(k, z) != 0:
                    BAD += 1
                    print(f"A10-BAD base k={k} z={z}")
                continue
            opts = set()
            if k >= 1:
                opts.add(claimA10(k - 1, z + 1))
            if z >= 1:
                opts.add(1 ^ claimA10(k, z - 1))
            got = mex(opts)
            want = claimA10(k, z)
            if got != want:
                BAD += 1
                if BAD <= 20:
                    print(f"A10-BAD k={k} z={z}: claim={want} mex={got} opts={sorted(opts)}")
    print(f"closure A10: cells={TOT} BAD={BAD}")
    return BAD


def step_algebra_S9():
    """P3 for S9: m=10 transition row (child row 9 = ECHO(9,0), constant
    tail 1 for z>9) machine-checked over the window and beyond; m>=11
    uniform identity: child row m-1 is the FIT@(m-1) sandwich, 4 z-cases
    x 2 parities."""
    BAD = 0
    TOT = 0
    # m=10: sigma=0, claim: 1@z<10, 2@z=10, 0@z>10
    v = {}
    for z in range(0, 16):
        opts = set()
        opts.add(claimS9(9, z))
        if z >= 1:
            opts.add(1 ^ v[z - 1])
        v[z] = mex(opts)
        if v[z] != claimS9(10, z):
            BAD += 1
            print(f"S9-ALG-BAD m=10 z={z}: got {v[z]} want {claimS9(10, z)}")
        TOT += 1
    # uniform z>=12: child row 9 tail = 1, own tail = 0 -> opts {1} -> mex 0
    for z in range(12, 16):
        opts = {claimS9(9, z), 1 ^ claimS9(10, z - 1)}
        if mex(opts) != 0:
            BAD += 1
            print(f"S9-ALG-BAD uniform m=10 z={z}")
        TOT += 1
    # m>=11: child row m-1 = FIT@(m-1); 4 z-cases x 2 parities
    for par in (0, 1):
        sp = 1 ^ par  # sigma' = (m-1)%2
        # case z < m-1: child value = 1^sp = par; z-child = 1^(1^par) = par
        opts = {par}
        if mex(opts) != 1 ^ par:
            BAD += 1
            print(f"S9-ALG-BAD m>=11 par={par} case z<m-1")
        # case z = m-1: child value = 2 (child sandwich); z-child = par
        opts = {2, par}
        if mex(opts) != 1 ^ par:
            BAD += 1
            print(f"S9-ALG-BAD m>=11 par={par} case z=m-1")
        # case z = m: child value = sp (child tail); z-child = 1^(1^par) = par
        opts = {sp, par}
        if mex(opts) != 2:
            BAD += 1
            print(f"S9-ALG-BAD m>=11 par={par} case z=m")
        # case z > m: child value = sp; z-child = 1^par
        opts = {sp, 1 ^ par}
        if mex(opts) != par:
            BAD += 1
            print(f"S9-ALG-BAD m>=11 par={par} case z>m")
        TOT += 4
    print(f"step algebra S9 (m=10 window+uniform; m>=11 4 z-cases x 2 parities): cells={TOT} BAD={BAD}")
    return BAD


def step_algebra_A10():
    """P3 for A10: k=10 transition row (child row 9 = FIT@1: 0@0, 2@1,
    1@>=2, constant tail) machine-checked over all z; k>=11 uniform
    identity (child row k-1 >= 10 is pure parity 1^sigma)."""
    BAD = 0
    TOT = 0
    # k=10: sigma=0, claim 0 everywhere
    v = {}
    for z in range(0, 8):
        opts = set()
        opts.add(claimA10(9, z + 1))
        if z >= 1:
            opts.add(1 ^ v[z - 1])
        v[z] = mex(opts)
        if v[z] != 0:
            BAD += 1
            print(f"A10-ALG-BAD k=10 z={z}: got {v[z]} want 0")
        TOT += 1
    # uniform z>=2: child value 1, own value 0 -> 1^0=1 -> opts {1} -> mex 0
    for z in range(2, 8):
        opts = {claimA10(9, z + 1), 1 ^ claimA10(10, z - 1)}
        if mex(opts) != 0:
            BAD += 1
            print(f"A10-ALG-BAD uniform k=10 z={z}")
        TOT += 1
    # k>=11: child row k-1 pure parity 1^sigma; own value sigma
    for par in (0, 1):
        for zcase in (0, 1):
            opts = set()
            opts.add(1 ^ par)          # child row k-1: (k-1)%2
            if zcase >= 1:
                opts.add(1 ^ par)      # 1 ^ v(z-1) = 1 ^ par
            if mex(opts) != par:
                BAD += 1
                print(f"A10-ALG-BAD par={par} zcase={zcase}")
            TOT += 1
    print(f"step algebra A10 (k=10 window+uniform; k>=11 both parities x z-cases): cells={TOT} BAD={BAD}")
    return BAD


def base_tail_uniformity():
    """P3 supplement: base-row TAIL uniformity beyond the closure grid.

    The claim formulas are piecewise with breakpoints <= 10 (S9: w(m) <= 9;
    A10: staircase w(k) <= 7, k=1 head z=9, k=9 head z=1). For z beyond all
    breakpoints of the row AND of its removal child row, every claim value
    entering the mex is a CONSTANT parity tail, so the step computation is
    literally identical for every such z. This check verifies the constant
    arithmetic once; combined with the piecewise structure it closes the
    z-extension of the base rows beyond the closure grid (z<=700).

    S9: for 1<=m<=9, z>=11: children (m-1,z) [empty 0 if m=1, else base
    tail (m-1)%2 since w(m-1)<=9<11] and (m,z-1) [tail m%2 since w(m)<=9<10].
    opts = {(m-1)%2, 1^(m%2)} = {1^sigma, 1^sigma} -> mex = sigma.
    A10: for 2<=k<=9, z>=10: children (k-1,z+1) [staircase tail (k-1)%2
    since w(k-1)<=7<11; k=1 is the FIT@9 row, tail 1, but k=1's own step
    is checked at its head in-grid; here k>=2 so k-1>=1: k-1=1 tail 1 =
    1%2 consistent] and (k,z-1) [tail k%2 since z-1>=9 > w(k)<=7, and for
    k=9 FIT@1 tail from z>=2]. opts = {(k-1)%2, 1^(k%2)} -> mex = k%2.
    (The same identity closes S8/A9 base rows of K3712 - see NOTES.)
    """
    BAD = 0
    TOT = 0
    # S9 base rows m=1..9, tail regime z>=11
    for m in range(1, 10):
        sigma = m % 2
        opts = {(m - 1) % 2, 1 ^ sigma}
        if mex(opts) != sigma:
            BAD += 1
            print(f"TAIL-S9 m={m}: mex({sorted(opts)}) != {sigma}")
        TOT += 1
    # A10 base rows k=1..9, tail regime z>=10 (k=1: removal child is the
    # EMPTY family 0 == (k-1)%2, same arithmetic)
    for k in range(1, 10):
        sigma = k % 2
        opts = {(k - 1) % 2, 1 ^ sigma}
        if mex(opts) != sigma:
            BAD += 1
            print(f"TAIL-A10 k={k}: mex({sorted(opts)}) != {sigma}")
        TOT += 1
    # instance spot-checks deep in the tail regime (far beyond the grid):
    # the step there must literally reproduce the arithmetic above
    for z in [701, 2000, 10 ** 6]:
        for m in range(1, 10):
            opts = {claimS9(m - 1, z), 1 ^ claimS9(m, z - 1)}
            if mex(opts) != claimS9(m, z):
                BAD += 1
                print(f"TAIL-S9-INST m={m} z={z}")
            TOT += 1
        for k in range(1, 10):
            opts = {claimA10(k - 1, z + 1), 1 ^ claimA10(k, z - 1)}
            if mex(opts) != claimA10(k, z):
                BAD += 1
                print(f"TAIL-A10-INST k={k} z={z}")
            TOT += 1
    print(f"base tail uniformity (S9 m=1..9, A10 k=1..9; arithmetic + deep instances): cells={TOT} BAD={BAD}")
    return BAD


def far_spots():
    """deep-tail engine spots at large z (independent of the grid)."""
    BAD = 0
    TOT = 0
    for k in [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 15, 23, 40]:
        for z in [40, 60, 100, 160]:
            R = 2 * k + z - 10
            if R < 0:
                continue
            TOT += 1
            if H(R, tuple([1] * k), z) != claimA10(k, z):
                BAD += 1
                print(f"FAR-A10 k={k} z={z}")
    for m in [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 15, 23, 40]:
        for dz in [-5, -2, -1, 0, 1, 2, 5, 20, 60]:
            z = 9 + dz
            if z < 0:
                continue
            R = m + z - 9
            if R < 0:
                continue
            TOT += 1
            if H(R, (m,), z) != claimS9(m, z):
                BAD += 1
                print(f"FAR-S9 m={m} z={z}")
    print(f"far spots: cells={TOT} BAD={BAD}")
    return BAD


def cross_engine(kmax=30, zmax=70, mmax=30):
    """independent verification: raw engine vs claims."""
    BAD = 0
    TOT = 0
    for k in range(0, kmax + 1):
        for z in range(0, zmax + 1):
            R = 2 * k + z - 10
            if R < 0:
                continue
            TOT += 1
            if H(R, tuple([1] * k), z) != claimA10(k, z):
                BAD += 1
                print(f"X-A10 k={k} z={z}")
    for m in range(1, mmax + 1):
        for z in range(0, zmax + 1):
            R = m + z - 9
            if R < 0:
                continue
            TOT += 1
            if H(R, (m,), z) != claimS9(m, z):
                BAD += 1
                print(f"X-S9 m={m} z={z}")
    # empty-family sanity: H(R, (), z) == 0 for all R>=0, z>=0 (the m=1
    # and k=1 removal children)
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
    b.append(closureS9())
    b.append(closureA10())
    b.append(step_algebra_S9())
    b.append(step_algebra_A10())
    b.append(base_tail_uniformity())
    b.append(cross_engine())
    b.append(far_spots())
    print("ALL PASS" if sum(b) == 0 else "FAILED")
