#!/usr/bin/env python3
"""prove_cm6.py - induction-step verifier for the c=j-6 MASTER THEOREM program.

Oracle = K3701 conjectural classifier (in-family) + K3700 slice theorems
(A8 all-ones c=k-8, S7 single c=-7) for the two out-of-family children.
For every cell (b,m,j,z) with R=m+b+2j+z-6 >= 1, checks
    mex(children oracle values) == classifier claim.
R=0 base cells are checked separately (claim must be 0).

Closure (L0): children of (m,b,1^j) are
  A: decrement m (m>=2) -> (m-1,b,1^j) at z   [resort if m=b]
       (b,m)=(1,2) -> all-ones 1^{j+2} at z   = A8(j+2, z)      [K3700]
  D: decrement b (b>=2) -> (m,b-1,1^j) at z   [in-family]
       b=1: no D (the b-token is a 1: single value-1 move = B)
  B: value-1 move (iff b=1 or j>=1):
       j>=1 -> (m,b,1^{j-1}) at z+1           [in-family]
       j=0, b=1 -> (m,) at z+1                = S7(m, z+1)      [K3700]
       (b,m)=(1,1): X=1^{j+2} -> 1^{j+1} at z+1 = A8(j+1, z+1) [K3700]
  C: z-move -> 1 ^ claim(z-1).
Lex induction (m+b, j, z) completes the master theorem once the steps
hold on a covering family of regions (see NOTES-cm6thm.md).
"""
import sys
sys.setrecursionlimit(1000000)
from engine import H

# ---------- K3700 slice claims (proved theorems) ----------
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
        return 2 if z in (4, 6) else 0
    if m == 5:
        if z in (3, 5, 7): return 2
        if z in (2, 4, 6): return 0
        return 1
    if m == 6:
        return 2 if z in (2, 4, 6) else 0
    if m == 7:
        if z in (1, 3, 5, 7): return 2
        return 0 if z <= 6 else 1
    sg = m % 2
    if z == m: return 2
    if z < m: return 1 ^ sg
    return sg

# ---------- K3701 classifier (conjecture -> theorem) ----------
def claim6(b, m, j, z):
    d = m - b
    sg = (m + b + j) % 2
    def sandwich(w):
        if z == w: return 2
        return (1 ^ sg) if z < w else sg
    def echo(w, lo=0):
        if z > w: return sg
        if z >= lo and (z - w) % 2 == 0: return 2
        return 0
    # ---- Case C tables ----
    if d <= 4 and m + b <= 7:
        if (m, b) == (1, 1):
            k = j + 2   # A8
            return claimA8(k, z)
        if (m, b) in ((3,1),(5,1),(2,2),(4,2),(3,3)):      # T5
            if j <= 1: return echo(5)
            if j <= 3: return echo(3)
            if j == 4: return echo(1)
            if j == 5: return sandwich(1)
            return sg
        if (m, b) in ((4,1),(3,2)):                        # T6S
            if j == 0: return echo(6)
            if j == 1: return sandwich(6)
            if j == 2: return echo(4)
            if j == 3: return sandwich(4)
            if j == 4: return echo(2)
            if j == 5: return sandwich(2)
            if j == 6: return sandwich(0)
            return sg
        if (m, b) == (2, 1):                               # T4P with j=0 echo
            if j == 0: return echo(6)
            if j == 1: return echo(4)
            if j == 3: return echo(2)
            if j == 5: return sandwich(0)
            return sg
        if (m, b) in ((4,3),(5,2)):                        # T4P
            if j == 1: return echo(4)
            if j == 3: return echo(2)
            if j == 5: return sandwich(0)
            return sg
        return None  # unreachable
    # ---- Case B ----
    if d <= 4:
        return sg  # m+b >= 8: PURE
    # ---- Case A ----
    w = (d - 1 - 2*(j//2)) if j <= 6 else (d + 5 - 2*j)
    if w < 0:
        return sg
    if d == 5 and j <= 4:
        return sg if j % 2 == 0 else echo(w)
    if d == 6 and j <= 4:
        return echo(w)
    if d == 7 and j <= 4 and j % 2 == 0:
        return echo(w)
    return sandwich(w)

def mex(opts):
    g = 0
    while g in opts:
        g += 1
    return g

def child_opts(b, m, j, z):
    """oracle values of all engine children of (m,b,1^j) at resource R-1."""
    opts = set()
    if (b, m) == (1, 1):
        # X = 1^{j+2}: single value-1 move -> A8(j+1, z+1); plus z-move.
        opts.add(claimA8(j + 1, z + 1))
        if z >= 1:
            opts.add(1 ^ claim6(b, m, j, z - 1))
        return opts
    # A: decrement the m-token
    if (b, m) == (1, 2):
        opts.add(claimA8(j + 2, z))            # all-ones 1^{j+2}, same z
    else:
        m2, b2 = m - 1, b
        if m2 < b2: m2, b2 = b2, m2            # m=b double: re-sort
        opts.add(claim6(b2, m2, j, z))
    # D: decrement the b-token (b>=2)
    if b >= 2:
        opts.add(claim6(b - 1, m, j, z))
    # B: remove a 1 (j>=1); if b=1 and j=0 the b-token itself is removed
    if j >= 1:
        opts.add(claim6(b, m, j - 1, z + 1))
    elif b == 1:
        opts.add(claimS7(m, z + 1))            # single token, z+1
    # C: z-move
    if z >= 1:
        opts.add(1 ^ claim6(b, m, j, z - 1))
    return opts

def check_cell(b, m, j, z):
    R = m + b + 2*j + z - 6
    if R < 1:
        return None
    got = mex(child_opts(b, m, j, z))
    want = claim6(b, m, j, z)
    return (got == want, got, want)

# ---------- sections ----------
def sec_base():
    """R=0 cells: engine value 0; claim must be 0 (domain + A8/S7 oracles)."""
    BAD = 0; TOT = 0
    for b in range(1, 12):
        for m in range(max(b, 2), 24):
            for j in range(0, 12):
                z = 6 - m - b - 2*j
                if z < 0: continue
                TOT += 1
                if claim6(b, m, j, z) != 0:
                    BAD += 1; print(f"BASE-BAD b={b} m={m} j={j} z={z} claim={claim6(b, m, j, z)}")
    for k in range(0, 12):
        z = 8 - 2*k
        if z < 0: continue
        TOT += 1
        if claimA8(k, z) != 0: BAD += 1; print(f"BASE-A8 k={k} z={z}")
    for m in range(0, 12):
        z = 7 - m
        if z < 0: continue
        TOT += 1
        if claimS7(m, z) != 0: BAD += 1; print(f"BASE-S7 m={m} z={z}")
    print(f"base R=0 cells: {TOT} BAD={BAD}")
    return BAD

def sec_main():
    """MAIN grid: all near case types (Case C pairs, s=8 Case B rows,
    echo band d in {5..8} x j<=6, doubles, (1,2)/(1,1) specials, S7-child
    rows b=1 j=0 m<=16, d=4 rows s<=20)."""
    BAD = 0; TOT = 0; badrows = set()
    for b in range(1, 9):
        for m in range(max(b, 2), 17):
            for j in range(0, 11):
                for z in range(0, 27):
                    r = check_cell(b, m, j, z)
                    if r is None: continue
                    ok, got, want = r
                    TOT += 1
                    if not ok:
                        BAD += 1; badrows.add((b, m, j))
                        if BAD <= 20:
                            print(f"MAIN-BAD b={b} m={m} j={j} z={z}: claim={want} mex={got} opts={sorted(child_opts(b, m, j, z))}")
    print(f"grid MAIN: steps={TOT} BAD={BAD} badrows={sorted(badrows)}")
    return BAD

def sec_fard():
    """far-d grid: Case A d in {5..12}, j in {0..14} (echo band j<=6,
    threshold band j in {7..14}), b in {1,2} (cover) + 3 (L3 sanity),
    z <= 24 (covers all structural positions: w <= 11, S7 child at z=d<=12)."""
    BAD = 0; TOT = 0; badrows = set()
    for d in range(5, 13):
        for b in (1, 2, 3):
            m = b + d
            for j in range(0, 15):
                for z in range(0, 25):
                    r = check_cell(b, m, j, z)
                    if r is None: continue
                    ok, got, want = r
                    TOT += 1
                    if not ok:
                        BAD += 1; badrows.add((b, m, j))
                        if BAD <= 20:
                            print(f"FARD-BAD b={b} m={m} j={j} z={z}: claim={want} mex={got}")
    print(f"far-d grid: steps={TOT} BAD={BAD} badrows={sorted(badrows)}")
    return BAD

def sec_deadcore():
    """dead core far: d=4 with s>=22 (j<=8 numerical; j>=7 uniform by algebra),
    d<=3 s>=9 spots (uniform algebra covers all)."""
    BAD = 0; TOT = 0; badrows = set()
    for b in (9, 12):
        m = b + 4
        for j in range(0, 9):
            for z in range(0, 25):
                r = check_cell(b, m, j, z)
                if r is None: continue
                ok, got, want = r
                TOT += 1
                if not ok:
                    BAD += 1; badrows.add((b, m, j))
                    if BAD <= 10: print(f"DC-BAD b={b} m={m} j={j} z={z}: claim={want} mex={got}")
    for (b, m) in [(9, 11), (10, 12), (12, 12), (8, 9), (10, 11), (9, 10)]:
        for j in range(0, 9):
            for z in range(0, 25):
                r = check_cell(b, m, j, z)
                if r is None: continue
                ok, got, want = r
                TOT += 1
                if not ok:
                    BAD += 1; badrows.add((b, m, j))
                    if BAD <= 10: print(f"DCSPOT-BAD b={b} m={m} j={j} z={z}: claim={want} mex={got}")
    print(f"dead-core far: steps={TOT} BAD={BAD} badrows={sorted(badrows)}")
    return BAD

def sec_coretail():
    """Case C 11 pairs + Case B s=8 pairs, j in {7..10} (tail rows; j>=7
    uniform by the {1^sig} algebra)."""
    BAD = 0; TOT = 0; badrows = set()
    pairs = [(1,1),(1,2),(1,3),(1,4),(1,5),(2,3),(2,2),(2,4),(3,3),(3,4),(2,5),
             (4,4),(3,5),(2,6)]
    for (b, m) in pairs:
        for j in range(7, 11):
            for z in range(0, 25):
                r = check_cell(b, m, j, z)
                if r is None: continue
                ok, got, want = r
                TOT += 1
                if not ok:
                    BAD += 1; badrows.add((b, m, j))
                    if BAD <= 10: print(f"CT-BAD b={b} m={m} j={j} z={z}: claim={want} mex={got}")
    print(f"core tail (j=7..10): steps={TOT} BAD={BAD} badrows={sorted(badrows)}")
    return BAD

def fit(w, sg, z):
    """Case A row claim with sandwich position w (w<0: dead PURE)."""
    if w < 0: return sg
    if z == w: return 2
    return (1 ^ sg) if z < w else sg

def sec_deepalg():
    """deep algebra for d>=9: children d' in {d-1,d,d+1} >= 8 have no
    exception cells; every child claim is fit(w', 1^sg, .) with
    w' in {w-1 (A), w+1 (D), w+delta (B, delta in {0,2})}, and for
    b=1, j=0 the S7 child S7(d+1, z+1) with d = w+1 (j=0 -> w=d-1>=8).
    Parent claim: fit(w, sg, z). Parametric in (w, sg, b-case, delta, z).
    Reality constraints: j=0 -> w=d-1>=8 (b1j0/b2j0 anchored at w=8,
    translation-uniform); delta=0 (j odd <=5) -> w>=2; delta=2 (j even
    <=6 or j>=7) -> any w (j>=8 gives w<0). w>=3 translation-uniform
    (checked w=3,4); w<=-4 uniform dead identity.
    b-cases:
      b2j1: A + D + B(delta) + C
      b2j0: A + D + C           (no 1-tokens: no B)
      b1j1: A + B(delta) + C    (no D)
      b1j0: A + S7(d+1=w+2, z+1) + C
    """
    BAD = 0; TOT = 0
    for w in range(-3, 5):
        for sg in (0, 1):
            sp = 1 ^ sg   # children sigma
            for bcase in ("b2j1", "b2j0", "b1j1", "b1j0"):
                for delta in (0, 2):
                    if bcase in ("b2j0", "b1j0") and delta == 0:
                        continue
                    if bcase == "b1j0" and w < 2:
                        continue   # j=0 -> w=d-1>=8; translation-uniform, anchored below
                    if bcase == "b2j0" and w < 0:
                        continue   # j=0 -> w>=8; w in 0..4 are translation reps
                    if bcase != "b2j0" and bcase != "b1j0" and delta == 0 and w < 2:
                        continue   # delta=0 only occurs with w>=2
                    zmax = max(w + 4, 6)
                    for z in range(0, zmax + 1):
                        opts = set()
                        opts.add(fit(w - 1, sp, z))          # A
                        if bcase in ("b2j1", "b2j0"):
                            opts.add(fit(w + 1, sp, z))      # D
                        if bcase == "b1j1":
                            opts.add(fit(w + delta, sp, z + 1))  # B
                        elif bcase == "b1j0":
                            # S7 child S7(d+1, z+1), d = w+1; real cells have
                            # m = w+2 >= 10 >= 8: the MOVING SANDWICH row,
                            # which is exactly fit(w+2, sp, .) with sp = m%2.
                            opts.add(fit(w + 2, sp, z + 1))
                        elif bcase == "b2j1":
                            opts.add(fit(w + delta, sp, z + 1))  # B
                        if z >= 1:
                            opts.add(1 ^ fit(w, sg, z - 1))  # C
                        got = mex(opts)
                        want = fit(w, sg, z)
                        TOT += 1
                        if got != want:
                            BAD += 1
                            if BAD <= 20:
                                print(f"DEEP-BAD w={w} sg={sg} {bcase} delta={delta} z={z}: want={want} mex={got} opts={sorted(opts)}")
    # anchors at w=8,9 (real j=0 cells have w=d-1>=8, sg=(w+1)%2) for the
    # j=0 b-cases, using the TRUE S7 claim (ties fit() to claimS7 at the
    # moving-sandwich rows m=w+2 in {9,10}).
    for w in (8, 9):
        sg = (w + 1) % 2   # real parity: sigma = d%2 = (w+1)%2 for j=0
        sp = 1 ^ sg
        for bcase in ("b2j0", "b1j0"):
            for z in range(0, w + 4):
                opts = set()
                opts.add(fit(w - 1, sp, z))
                if bcase == "b2j0":
                    opts.add(fit(w + 1, sp, z))
                else:
                    opts.add(claimS7(w + 2, z + 1))
                if z >= 1:
                    opts.add(1 ^ fit(w, sg, z - 1))
                got = mex(opts)
                want = fit(w, sg, z)
                TOT += 1
                if got != want:
                    BAD += 1
                    print(f"DEEPANCHOR-BAD w={w} sg={sg} {bcase} z={z}: want={want} mex={got}")
    # uniform identities: w <= -4 (all children dead)
    for sg in (0, 1):
        for w in (-4, -5):
            for bcase in ("b2j1", "b2j0", "b1j1"):
                for delta in (0, 2):
                    if bcase == "b2j0" and delta == 0: continue
                    for z in (0, 3):
                        opts = {1 ^ sg}
                        TOT += 1
                        if mex(opts) != sg:
                            BAD += 1; print(f"DEEPDEAD-BAD w={w} sg={sg} {bcase}")
    print(f"deep algebra (d>=9): checks={TOT} BAD={BAD}")
    return BAD

def sec_deep_anchors():
    """real-cell anchors: closure on actual d>=9 cells across all b-cases,
    delta types and w signs, using the REAL oracle (claim6/A8/S7), tying
    the fit() abstraction of sec_deepalg to the classifier."""
    BAD = 0; TOT = 0; badrows = set()
    cells = [
        (1, 10, 0),   # d=9  b1j0 w=8
        (2, 11, 0),   # d=9  b2j0 w=8
        (4, 13, 0),   # d=9  b>=3 j=0
        (2, 11, 1),   # d=9  delta=0 w=8
        (1, 10, 2),   # d=9  b1j1 delta=2 w=6
        (1, 10, 6),   # d=9  j=6 w=-2 (dead, B-child FIT@0)
        (2, 11, 8),   # d=9  j=8 w=-2
        (3, 12, 7),   # d=9  j=7 w=0 (FIT@0 parent)
        (1, 12, 8),   # d=11 j=8 w=0 b=1
        (2, 12, 7),   # d=10 j=7 w=1
        (1, 11, 7),   # d=10 j=7 w=1 b=1
        (2, 15, 12),  # d=13 j=12 w=-6 (deep dead)
        (1, 14, 0),   # d=13 b1j0 w=12 (S7 child at z=13)
        (2, 20, 5),   # d=18 j=5 delta=2 w=13
        (1, 21, 6),   # d=20 j=6 w=13
        (2, 22, 8),   # d=20 j=8 w=9
        (3, 23, 10),  # d=20 j=10 w=5
        (1, 24, 12),  # d=23 j=12 w=4
        (2, 25, 14),  # d=23 j=14 w=0
        (1, 26, 16),  # d=25 j=16 w=-2
        (2, 30, 20),  # d=28 j=20 w=-7
        (5, 19, 3),   # d=14 b=5 delta=0 w=11
        (6, 26, 9),   # d=20 b=6 j=9 w=6
    ]
    for (b, m, j) in cells:
        d = m - b
        assert d >= 9, (b, m, j)
        for z in range(0, max(28, d + 6)):
            r = check_cell(b, m, j, z)
            if r is None: continue
            ok, got, want = r
            TOT += 1
            if not ok:
                BAD += 1; badrows.add((b, m, j))
                if BAD <= 10: print(f"ANCHOR-BAD b={b} m={m} j={j} z={z}: claim={want} mex={got}")
    print(f"deep anchors (real d>=9 cells): steps={TOT} BAD={BAD} badrows={sorted(badrows)}")
    return BAD

def sec_uniform_tails():
    """symbolic uniform regions:
    (i)  d in {5..8}, j >= 15: all children dead or PURE -> {1^sg} -> sg.
    (ii) d <= 3, s >= 9 (all j, z): children all PURE 1^sg -> sg.
    (iii) d = 4, s >= 9, j >= 7: D-child d=5 row dead (w=10-2j <= -4),
          others PURE -> {1^sg} -> sg.
    (iv) Case C / s=8 rows, j >= 7: children PURE or A8 parity -> {1^sg} -> sg.
    The identity mex({1^sg}) = sg covers all four; the numerical part
    confirms the child-value claims (every child = 1^sg) at representative
    cells of each region.
    """
    BAD = 0; TOT = 0
    for sg in (0, 1):
        TOT += 1
        if mex({1 ^ sg}) != sg:
            BAD += 1; print(f"UNIF-BAD sg={sg}")
    # region (i): d in {5..8}, j>=15 - A/D/B children all 1^sg
    for d in (5, 6, 7, 8):
        for b in (1, 2):
            m = b + d
            for j in (15, 20):
                sg = (m + b + j) % 2
                m2, b2 = m - 1, b
                if m2 < b2: m2, b2 = b2, m2
                av = claimA8(j + 2, 0) if (b, m) == (1, 2) else claim6(b2, m2, j, 0)
                TOT += 1
                if av != (1 ^ sg): BAD += 1; print(f"UNIF1-BAD d={d} b={b} j={j}: A={av}")
                if b >= 2:
                    dv = claim6(b - 1, m, j, 0)
                    TOT += 1
                    if dv != (1 ^ sg): BAD += 1; print(f"UNIF1-BAD d={d} b={b} j={j}: D={dv}")
                bv = claim6(b, m, j - 1, 1)
                TOT += 1
                if bv != (1 ^ sg): BAD += 1; print(f"UNIF1-BAD d={d} b={b} j={j}: B={bv}")
    # regions (ii)+(iii): d<=4, s>=9 - children all 1^sg (spot pairs)
    for (b, m) in [(9, 11), (10, 12), (12, 12), (8, 9), (9, 13), (12, 16)]:
        for j in (7, 9, 15, 20):
            sg = (m + b + j) % 2
            m2, b2 = m - 1, b
            if m2 < b2: m2, b2 = b2, m2
            av = claim6(b2, m2, j, 0)
            TOT += 1
            if av != (1 ^ sg): BAD += 1; print(f"UNIF23-BAD b={b} m={m} j={j}: A={av}")
            dv = claim6(b - 1, m, j, 0)
            TOT += 1
            if dv != (1 ^ sg): BAD += 1; print(f"UNIF23-BAD b={b} m={m} j={j}: D={dv}")
            bv = claim6(b, m, j - 1, 1)
            TOT += 1
            if bv != (1 ^ sg): BAD += 1; print(f"UNIF23-BAD b={b} m={m} j={j}: B={bv}")
    # region (iv): Case C + s=8 pairs, j>=7 - children PURE or A8 parity
    for (b, m) in [(1,1),(1,2),(1,3),(1,4),(1,5),(2,3),(2,2),(2,4),(3,3),(3,4),(2,5),
                   (4,4),(3,5),(2,6)]:
        for j in (7, 9, 15):
            sg = (m + b + j) % 2
            if (b, m) == (1, 1):
                av = claimA8(j + 1, 1)   # value-1 child
            elif (b, m) == (1, 2):
                av = claimA8(j + 2, 0)   # A child
            else:
                m2, b2 = m - 1, b
                if m2 < b2: m2, b2 = b2, m2
                av = claim6(b2, m2, j, 0)
            TOT += 1
            if av != (1 ^ sg): BAD += 1; print(f"UNIF4-BAD b={b} m={m} j={j}: A={av} want={1^sg}")
            if b >= 2:
                dv = claim6(b - 1, m, j, 0)
                TOT += 1
                if dv != (1 ^ sg): BAD += 1; print(f"UNIF4-BAD b={b} m={m} j={j}: D={dv}")
            if j >= 1:
                bv = claim6(b, m, j - 1, 1)
                TOT += 1
                if bv != (1 ^ sg): BAD += 1; print(f"UNIF4-BAD b={b} m={m} j={j}: B={bv}")
    print(f"uniform tails: checks={TOT} BAD={BAD}")
    return BAD

def sec_buniform():
    """L3 numerical sanity: for d>=5 the equation is b-class dependent only;
    verify opts(b=2) == opts(b=3) as sets over a sample."""
    BAD = 0; TOT = 0
    for d in range(5, 13):
        for j in range(0, 9):
            for z in range(0, 25):
                o2 = child_opts(2, 2 + d, j, z)
                o3 = child_opts(3, 3 + d, j, z)
                TOT += 1
                if o2 != o3:
                    BAD += 1
                    if BAD <= 10: print(f"BU-BAD d={d} j={j} z={z}: {sorted(o2)} vs {sorted(o3)}")
    print(f"b-uniformity (b=2 vs b=3, d>=5): checks={TOT} BAD={BAD}")
    return BAD

def sec_cross_engine():
    """X: raw engine vs classifier on a fresh grid + spots."""
    BAD = 0; TOT = 0
    for b in range(1, 6):
        for m in range(max(b, 2), 13):
            for j in range(0, 8):
                for z in range(0, 20):
                    R = m + b + 2*j + z - 6
                    if R < 0: continue
                    TOT += 1
                    got = H(R, tuple(sorted((m, b) + (1,)*j, reverse=True)), z)
                    want = claim6(b, m, j, z)
                    if got != want:
                        BAD += 1
                        if BAD <= 10: print(f"X-BAD b={b} m={m} j={j} z={z}: engine={got} claim={want}")
    spots = [(1, 6, 0), (1, 7, 0), (1, 8, 0), (1, 12, 0), (2, 9, 0), (1, 9, 3),
             (1, 10, 6), (2, 12, 7), (1, 20, 0), (3, 10, 5), (2, 2, 6), (1, 1, 8),
             (1, 2, 9), (4, 9, 8), (2, 20, 12), (1, 30, 15)]
    for (b, m, j) in spots:
        for z in range(0, 60):
            R = m + b + 2*j + z - 6
            if R < 0: continue
            TOT += 1
            got = H(R, tuple(sorted((m, b) + (1,)*j, reverse=True)), z)
            want = claim6(b, m, j, z)
            if got != want:
                BAD += 1
                if BAD <= 10: print(f"XSPOT-BAD b={b} m={m} j={j} z={z}: engine={got} claim={want}")
    print(f"cross-engine: cells={TOT} BAD={BAD}")
    return BAD

def sec_tail_z():
    """z-cap sanity: beyond the numerical caps the closure reduces to
    {1^sg} -> sg; verify the closure still holds at z in {25..32} for a
    sample of rows from every numerical region (positions are all << 25)."""
    BAD = 0; TOT = 0
    rows = [(1, 2, 0), (1, 3, 0), (1, 6, 0), (1, 12, 0), (2, 9, 0), (2, 8, 3),
            (1, 8, 6), (2, 13, 7), (3, 12, 5), (2, 2, 6), (1, 1, 9), (1, 5, 4),
            (9, 13, 3), (12, 16, 8), (9, 11, 8), (1, 9, 14), (2, 10, 14)]
    for (b, m, j) in rows:
        for z in range(25, 33):
            r = check_cell(b, m, j, z)
            if r is None: continue
            ok, got, want = r
            TOT += 1
            if not ok:
                BAD += 1
                if BAD <= 10: print(f"TAILZ-BAD b={b} m={m} j={j} z={z}: claim={want} mex={got}")
    print(f"tail-z sanity: steps={TOT} BAD={BAD}")
    return BAD

if __name__ == "__main__":
    bad = 0
    bad += sec_base()
    bad += sec_main()
    bad += sec_fard()
    bad += sec_deadcore()
    bad += sec_coretail()
    bad += sec_deepalg()
    bad += sec_deep_anchors()
    bad += sec_uniform_tails()
    bad += sec_buniform()
    bad += sec_cross_engine()
    bad += sec_tail_z()
    print("ALL PASS" if bad == 0 else "FAILED")
