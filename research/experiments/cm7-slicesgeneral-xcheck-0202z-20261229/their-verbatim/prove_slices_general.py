#!/usr/bin/env python3
"""prove_slices_general.py - MASTER THEOREM for the whole single-token
slice family S_c (c >= 0), proved uniformly in c.

THEOREM. For every c >= 0, every m >= 1, every z >= 0 with R = m+z-c >= 0:
  H(R, (m,), z) =
  - base rows 1 <= m <= c:  ECHO(w, 0) with w = c-1 + (m%2):
      2 @ {z <= w: z == w (mod 2)},  0 @ {z <= w: z != w (mod 2)},
      m%2 @ z > w.
    (m=1 is the special case with EMPTY-family removal child; on its
    domain z >= c-1 it reads 0@c-1, 2@c, 1@>=c+1.)
  - rows m >= c+1, c ODD:   MOVING SANDWICH FIT@m (ALIVE):
      2 @ z=m,  (1^sigma) @ z<m,  sigma @ z>m,  sigma = m%2.
  - rows m >= c+1, c EVEN:  PURE PARITY m%2 (DEAD).
  Corollary (boundary alternation law, ALL s): the single-token boundary
  slice at s = c-1 is alive iff c is odd, i.e. dead iff s is odd - now a
  theorem for every s >= -1 (c >= 0), subsuming the individually-proved
  points S4..S9 (K3693..K3712/K3715) and proving S10, S11, ... at once.

PROOF (uniform in c; K3700 framework, symbolic parity-case enumeration).
  (P1) R-induction: every move (token decrement / removal, z-move)
       decreases R by exactly 1; R=0 is terminal with value 0. Induction
       hypothesis: the claim holds at all cells with R' = R-1.
  (P2) The closure equation at a cell (m, z) with R >= 1 is
       mex({A} u {B}) where A = removal-child value (row m-1 at z, or
       the EMPTY family 0 when m=1) and B = 1 ^ own-row value at z-1
       (absent when z=0). Every value entering this computation is
       determined by (row type, z-region, parities of (z-c, m)) ONLY -
       no other dependence on c. Enumerating all row types x regions x
       parities therefore verifies the closure equation for EVERY c at
       once. The enumeration is symbolic_cases() below (~50 identities,
       each pure parity arithmetic).
  (P3) R=0 base: at cells (m, c-m), 1 <= m <= c, the echo value is
       (z-w)%2 = (1-m-(m%2))%2 = 1 for both m parities -> claim 0,
       matching the terminal value.
  The child model (A/B structure) is validated against the raw engine
  by cross_engine(); claim-vs-claim closure grids and far spots guard
  against case-list incompleteness (any missed region would show up as
  BAD on the numeric grids for c=0..15).

Engine pin 447f639d. CPython 3.12 depth cap applies (R >~ 3300 not
directly computable); all grids here stay far below.
"""
import sys
sys.setrecursionlimit(1000000)
from engine import H


def claimSC(c, m, z):
    """the theorem's right-hand side (m=0: EMPTY family, removal child)."""
    if m == 0:
        return 0
    if m <= c:
        w = c - 1 + (m % 2)
        if z <= w:
            return 2 if (z - w) % 2 == 0 else 0
        return m % 2
    if c % 2 == 1:  # alive: moving sandwich
        sigma = m % 2
        if z < m:
            return 1 ^ sigma
        if z == m:
            return 2
        return sigma
    return m % 2  # dead: pure parity


def mex(opts):
    g = 0
    while g in opts:
        g += 1
    return g


def symbolic_cases():
    """P2: the full parity-case enumeration. Each chk() asserts one
    closure identity; the case conditions are given in the comments.
    Values: E(a,b) = echo cell value with (z-w)%2 = a (a=0 -> 2, a=1 -> 0),
    tails t; FIT values from parities; PURE = sigma."""
    BAD = 0
    TOT = 0

    def chk(name, opts, want):
        nonlocal BAD, TOT
        TOT += 1
        if mex(opts) != want:
            BAD += 1
            print(f"SYM-BAD {name}: mex({sorted(opts)}) != {want}")

    # ---- P3: R=0 base cells (m, c-m), 1<=m<=c: claim must be 0.
    # echo value there: (z-w)%2 = (1 - m - (m%2)) % 2, must be 1 (-> 0).
    for mpar in (0, 1):
        TOT += 1
        if (1 - mpar - mpar) % 2 != 1:
            BAD += 1
            print(f"SYM-BAD B0 mpar={mpar}: R=0 cell not 0")

    # ---- B1: m=1 (w=c, sigma=1), child = EMPTY (A=0). Domain z>=c-1,
    #      R>=1 -> z>=c.
    chk("B1a z=c", {0, 1 ^ 0}, 2)          # own=2, B=1^own(c-1)=1^0
    chk("B1b z=c+1", {0, 1 ^ 2}, 1)        # own=1, B=1^own(c)=3
    chk("B1c z>=c+2", {0, 1 ^ 1}, 1)       # own=1, B=1^1=0

    # ---- B2: m even, 2<=m<=c (w=c-1, sigma=0); child row m-1 odd
    #      (w'=c, sigma'=1). Regions in z.
    chk("B2a z<=c-2, z==c-1(2)", {0, 1}, 2)    # own=2, A=0, B=1^0
    chk("B2b z<=c-2, z==c(2)", {2, 3}, 0)       # own=0, A=2, B=1^2
    chk("B2c z=c-1", {0, 1}, 2)                 # own=2, A=0, B=1^0
    chk("B2d z=c", {2, 3}, 0)                   # own=0(tail), A=2, B=1^2
    chk("B2e z>=c+1", {1, 1}, 0)                # own=0, A=1(tail), B=1^0

    # ---- B3: m odd, 3<=m<=c (w=c, sigma=1); child row m-1 even
    #      (w'=c-1, sigma'=0).
    chk("B3a z<=c-2, z==c(2)", {0, 1}, 2)   # own=2, A=0, B=1^0
    chk("B3b z<=c-2, z==c-1(2)", {2, 3}, 0)  # own=0, A=2, B=1^2
    chk("B3c z=c-1", {2, 3}, 0)              # own=0, A=2, B=1^own(c-2)=1^2
    chk("B3d z=c", {0, 1}, 2)                # own=2, A=0(tail), B=1^0
    chk("B3e z=c+1", {0, 3}, 1)              # own=1(tail), A=0, B=1^2
    chk("B3f z>=c+2", {0, 0}, 1)             # own=1, A=0, B=1^1

    # ---- T1: c ODD, m=c+1 (sigma=0, own=FIT@(c+1)); child = base row c
    #      (odd: w'=c, sigma'=1).
    chk("T1z0 z=0", {0}, 1)                  # A=echo(c,0)=0 (c odd), no B
    chk("T1a 1<=z<=c, z==c(2)", {2, 0}, 1)  # own=1, A=2, B=1^1
    chk("T1b 1<=z<=c, z!=c(2)", {0, 0}, 1)   # own=1, A=0, B=1^1
    chk("T1c z=c+1", {1, 0}, 2)              # own=2, A=1(tail), B=1^1
    chk("T1d z=c+2", {1, 3}, 0)              # own=0, A=1, B=1^2
    chk("T1e z>=c+3", {1, 1}, 0)             # own=0, A=1, B=1^0

    # ---- T2: c ODD, m>=c+2 (sigma=m%2, own=FIT@m); child row m-1
    #      is FIT@(m-1) (sigma'=1^sigma).
    for sigma in (0, 1):
        sp = 1 ^ sigma
        chk(f"T2a z<m-1 s={sigma}", {sigma}, 1 ^ sigma)     # A=1^sp=sigma, B=1^(1^sigma)
        chk(f"T2b z=m-1 s={sigma}", {2, sigma}, 1 ^ sigma)   # A=2 (child head), B=sigma
        chk(f"T2c z=m s={sigma}", {sp, sigma}, 2)            # A=sp, B=sigma -> mex{0,1}
        chk(f"T2d1 z=m+1 s={sigma}", {sp, 3}, sigma)          # A=sp, B=1^own(m)=1^2
        chk(f"T2d2 z>=m+2 s={sigma}", {sp, 1 ^ sigma}, sigma)  # A=sp, B=1^sigma

    # ---- D1: c EVEN >=2, m=c+1 (sigma=1, own=PURE 1); child = base row c
    #      (even: w'=c-1, sigma'=0).
    chk("D1z0 z=0", {0}, 1)                  # A=echo(c-1,0)=0 (c even), no B
    chk("D1a 1<=z<=c-1, z==c-1(2)", {2, 0}, 1)  # own=1, A=2, B=1^1
    chk("D1b 1<=z<=c-1, z!=c-1(2)", {0, 0}, 1)  # own=1, A=0, B=1^1
    chk("D1c z>=c", {0, 0}, 1)                # own=1, A=0(tail), B=1^1

    # ---- D1': c=0, m=1 (sigma=1, own=PURE 1); child = EMPTY (A=0).
    chk("D1p z=0", {0}, 1)                   # A=0, no B
    chk("D1p z>=1", {0, 1 ^ 1}, 1)           # A=0, B=1^1=0

    # ---- D2: c EVEN, m>=c+2 (sigma=m%2, own=PURE); child PURE 1^sigma.
    for sigma in (0, 1):
        chk(f"D2a z=0 s={sigma}", {1 ^ sigma}, sigma)
        chk(f"D2b z>=1 s={sigma}", {1 ^ sigma, 1 ^ sigma}, sigma)

    print(f"symbolic cases: identities={TOT} BAD={BAD}")
    return BAD


def case_instantiations():
    """Machine-validation of the symbolic opts values: for each case, a
    concrete representative (c, m, z) satisfying the case conditions;
    the REAL closure opts (computed from claimSC children) must equal
    the symbolic opts used in symbolic_cases(), and the real closure
    must hold. Catches hand-derivation slips in the case values."""
    reps = [
        # (name, c, m, z, symbolic_opts, want)
        ("B1a", 5, 1, 5, {0, 1}, 2),
        ("B1b", 5, 1, 6, {0, 3}, 1),
        ("B1c", 5, 1, 7, {0}, 1),
        ("B2a", 6, 4, 3, {0, 1}, 2),
        ("B2b", 6, 4, 4, {2, 3}, 0),
        ("B2c", 6, 2, 5, {0, 1}, 2),
        ("B2d", 6, 2, 6, {2, 3}, 0),
        ("B2e", 6, 2, 7, {1}, 0),
        ("B3a", 6, 3, 4, {0, 1}, 2),
        ("B3b", 6, 5, 3, {2, 3}, 0),
        ("B3c", 6, 3, 5, {2, 3}, 0),
        ("B3d", 6, 3, 6, {0, 1}, 2),
        ("B3e", 6, 3, 7, {0, 3}, 1),
        ("B3f", 6, 3, 8, {0}, 1),
        ("T1z0", 5, 6, 0, {0}, 1),
        ("T1a", 5, 6, 5, {2, 0}, 1),
        ("T1b", 5, 6, 4, {0}, 1),
        ("T1c", 5, 6, 6, {1, 0}, 2),
        ("T1d", 5, 6, 7, {1, 3}, 0),
        ("T1e", 5, 6, 8, {1}, 0),
        ("T2a-s0", 5, 8, 6, {0}, 1),
        ("T2b-s0", 5, 8, 7, {2, 0}, 1),
        ("T2c-s0", 5, 8, 8, {1, 0}, 2),
        ("T2d1-s0", 5, 8, 9, {1, 3}, 0),
        ("T2d2-s0", 5, 8, 10, {1}, 0),
        ("T2a-s1", 5, 9, 7, {1}, 0),
        ("T2b-s1", 5, 9, 8, {2, 1}, 0),
        ("T2c-s1", 5, 9, 9, {0, 1}, 2),
        ("T2d1-s1", 5, 9, 10, {0, 3}, 1),
        ("T2d2-s1", 5, 9, 11, {0}, 1),
        ("D1z0", 6, 7, 0, {0}, 1),
        ("D1a", 6, 7, 5, {2, 0}, 1),
        ("D1b", 6, 7, 4, {0}, 1),
        ("D1c", 6, 7, 6, {0}, 1),
        ("D1p-z0", 0, 1, 0, {0}, 1),
        ("D1p-z1", 0, 1, 1, {0}, 1),
        ("D2a-s0", 6, 8, 0, {1}, 0),
        ("D2b-s0", 6, 8, 1, {1}, 0),
        ("D2a-s1", 6, 9, 0, {0}, 1),
        ("D2b-s1", 6, 9, 1, {0}, 1),
    ]
    BAD = 0
    for name, c, m, z, sym_opts, want in reps:
        R = m + z - c
        if R < 1:
            print(f"INST-BAD {name}: representative has R={R} < 1")
            BAD += 1
            continue
        real_opts = set()
        real_opts.add(claimSC(c, m - 1, z))
        if z >= 1:
            real_opts.add(1 ^ claimSC(c, m, z - 1))
        if real_opts != sym_opts:
            BAD += 1
            print(f"INST-BAD {name}: real opts {sorted(real_opts)} != symbolic {sorted(sym_opts)}")
        if mex(real_opts) != want or claimSC(c, m, z) != want:
            BAD += 1
            print(f"INST-BAD {name}: closure/want mismatch (mex={mex(real_opts)}, claim={claimSC(c, m, z)}, want={want})")
    print(f"case instantiations: reps={len(reps)} BAD={BAD}")
    return BAD


def closure_grid(cs, mmax=300, zmax=700):
    """claim-vs-claim closure per c (catches region mistakes at larger
    m than the engine grids; belt-and-suspenders for the case list)."""
    BAD = 0
    TOT = 0
    for c in cs:
        for m in range(0, mmax + 1):
            for z in range(0, zmax + 1):
                R = m + z - c
                if R < 0:
                    continue
                TOT += 1
                if R == 0:
                    if claimSC(c, m, z) != 0:
                        BAD += 1
                        print(f"CLO-BAD base c={c} m={m} z={z}")
                    continue
                opts = set()
                opts.add(claimSC(c, m - 1, z))     # m=1 -> empty (0)
                if z >= 1:
                    opts.add(1 ^ claimSC(c, m, z - 1))
                if mex(opts) != claimSC(c, m, z):
                    BAD += 1
                    if BAD <= 20:
                        print(f"CLO-BAD c={c} m={m} z={z}")
    print(f"closure grids (c in {cs}, m<={mmax}, z<={zmax}): cells={TOT} BAD={BAD}")
    return BAD


def cross_engine(cs, mmax=120, zmax=500):
    """raw engine vs the theorem claim (also validates the child model
    per c)."""
    BAD = 0
    TOT = 0
    for c in cs:
        for m in range(1, mmax + 1):
            for z in range(0, zmax + 1):
                R = m + z - c
                if R < 0:
                    continue
                TOT += 1
                if H(R, (m,), z) != claimSC(c, m, z):
                    BAD += 1
                    if BAD <= 20:
                        print(f"X-BAD c={c} m={m} z={z}")
    # empty-family sanity (removal child of m=1)
    for R in range(0, 20):
        for z in range(0, 20):
            TOT += 1
            if H(R, (), z) != 0:
                BAD += 1
                print(f"X-EMPTY R={R} z={z}")
    print(f"cross-engine (c in {cs}, m<={mmax}, z<={zmax} + empty 400): cells={TOT} BAD={BAD}")
    return BAD


def far_spots():
    """deep-tail engine spots per c (z far beyond the base-row window)."""
    BAD = 0
    TOT = 0
    for c in range(0, 16):
        for m in [1, 2, 3, c // 2, c - 1, c, c + 1, c + 2, c + 3, 2 * c + 7, 40]:
            if m < 1:
                continue
            for z in [c - 2, c - 1, c, c + 1, c + 2, 2 * c + 9, 160, 400]:
                if z < 0:
                    continue
                R = m + z - c
                if R < 0:
                    continue
                TOT += 1
                if H(R, (m,), z) != claimSC(c, m, z):
                    BAD += 1
                    print(f"FAR-BAD c={c} m={m} z={z}")
    print(f"far spots (c=0..15): cells={TOT} BAD={BAD}")
    return BAD


if __name__ == "__main__":
    cs = list(range(0, 16))
    b = []
    b.append(symbolic_cases())
    b.append(case_instantiations())
    b.append(closure_grid(cs))
    b.append(cross_engine(cs))
    b.append(far_spots())
    print("ALL PASS" if sum(b) == 0 else "FAILED")
