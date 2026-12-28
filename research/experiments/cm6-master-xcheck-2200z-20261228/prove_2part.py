#!/usr/bin/env python3
"""prove_2part.py - universal theorem prover for the 2-part family (m,1^j)
on the c=j-6 line (K3702 law PROMOTED TO THEOREM).

Family: X = (m, 1^j), R = m + 2j + z - 6 >= 0, sig = (m+j) % 2.

CLAIM (K3702, empirical -> proved here):
  m = 1: all-ones A7 (K3698, PROVED): k = j+1:
         k=1: 0@5, 2@6, 1@>=7; k=2: 2@4 else 0; k=3: 2@{2,4}, 0@{1,3}, 1@>=5;
         k>=4: sandwich@4.
  m = 2: j in {0,1}: ECHO(5,0); j in {2,3}: ECHO(3,0); j>=4: SANDWICH@3
  m = 3: j=0: ECHO(6,0); j=1: ECHO(4,0); j=2: PURE; j in {3,4}: ECHO(2,0);
         j>=5: SANDWICH@2
  m = 4: j in {0,1}: ECHO(5,0); j in {2,3}: ECHO(3,0); j=4: ECHO(1,0);
         j>=5: SANDWICH@1
  m = 5: j=0: ECHO(6,0); j=1: S@6; j=2: ECHO(4,0); j=3: S@4; j=4: ECHO(2,0);
         j>=5: SANDWICH@2
  m = 6: j in {0,1}: ECHO(5,0); j in {2,3}: ECHO(3,0); j=4: ECHO(1,0);
         j>=5: SANDWICH@1
  m = 7: j in {0,2,4}: PURE; j in {1,3}: ECHO(4,0)/(2,0); j>=5: SANDWICH@0
  m >= 8: PURE(sig) for ALL j.
ECHO(w,lo): 2@{z: lo<=z<=w, z==w mod 2}, 0@other z<=w, sig@z>w.
SANDWICH@w: 2@w, 1^sig@z<w, sig@z>w.  All restricted to R >= 0.

PROOF SHAPE (P1-P3, mirrors prove_slices5.py / K3698):
  (P1) CLOSURE. For interior rows (m>=2, j>=1) every engine child is:
         A: decrement m (m>=2) -> (m-1, 1^j) at z, R-1
              = family row (m-1, j, z)   [m-1=1 -> the A7 row, PROVED]
         B: remove a 1 (j>=1) -> (m, 1^{j-1}) at z+1, R-1
              = family row (m, j-1, z+1) [j-1=0 -> the S6 row, PROVED]
         C: z-move -> 1 ^ V(m, j, z-1)  (same row).
       No other children exist (value dedup in the engine: one value-1 move).
       Lex induction on (m, j, z): A lowers m, B lowers j at equal m,
       C lowers z. Bases m=1 (A7, K3698) and j=0 (S6, K3698) are proved
       theorems; R=0 cells have H=0 (claim checked = 0).
       => if mex(children oracle values) == claim on ALL interior cells
          (R>=1), the claim is a universal theorem.
       Oracle = claim2 itself (in-family) with A7/S6 rows embedded.
  (P2) BASE GRID. m in {2..7}, j in {1..5} (30 rows): closure checked
       numerically for all z <= 40 (R>=1); every structural position in
       these rows is <= 6, so z <= 40 covers support + deep tail.
  (P3) STEP ROWS.
       (a) core j>=6: for every m in {2..8} the row type is fixed
           (S@z*_m or PURE) and both children rows are fixed types whose
           values depend only on (row, sig, z); the equation depends only
           on (m, sig, z). Checked at j=6 and j=7 (both sig parities).
       (b) m=8 transition, j in {1..5}: A-child is the m=7 core row
           (echo/pure by j parity); checked numerically, all z <= 40.
       (c) m>=9: A-child (m-1>=8) PURE, B-child (m, j-1) PURE (m>=8),
           C-child 1^sig; opts = {1^sig}; mex = sig. Symbolic identity
           (both parities x z-cases) + numerical spots.
  (PT) TAIL LEMMA. Every row's claim is constant sig for z >= 8 (max
       structural position over all row types is 6: echo(6,0), S@6, A7
       sandwich@4, S6 supports <= 6). For z >= 8 all children sit in
       their constant regions with value 1^sig (token count -1) or
       1^sig (C-child), so opts = {1^sig} and mex = sig = claim.
       Machine-checked identity + claim-constancy checks.
  (X) CROSS-ENGINE. Raw engine vs claim on a fresh grid (independent of
      K3702's own verification).

Sections: base R=0 / core grid / step core-j>=6 / step m=8 / step m>=9 /
tail / cross-engine. ALL PASS => theorem.
"""
import sys
sys.setrecursionlimit(1000000)
from engine import H

def claimA7(k, z):
    if k == 0:
        return 0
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
        return 0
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

def claim2(m, j, z):
    """K3702 law (m=1 rows = A7 with k=j+1; j=0 rows = S6)."""
    sg = (m + j) % 2
    def sandwich(w):
        if z == w: return 2
        return (1 ^ sg) if z < w else sg
    def echo(w, lo=0):
        if z > w: return sg
        if z >= lo and (z - w) % 2 == 0: return 2
        return 0
    if m == 1:
        return claimA7(j + 1, z)
    if m == 2:
        if j <= 1: return echo(5)
        if j <= 3: return echo(3)
        return sandwich(3)
    if m == 3:
        if j == 0: return echo(6)
        if j == 1: return echo(4)
        if j == 2: return sg
        if j <= 4: return echo(2)
        return sandwich(2)
    if m == 4:
        if j <= 1: return echo(5)
        if j <= 3: return echo(3)
        if j == 4: return echo(1)
        return sandwich(1)
    if m == 5:
        if j == 0: return echo(6)
        if j == 1: return sandwich(6)
        if j == 2: return echo(4)
        if j == 3: return sandwich(4)
        if j == 4: return echo(2)
        return sandwich(2)
    if m == 6:
        if j <= 1: return echo(5)
        if j <= 3: return echo(3)
        if j == 4: return echo(1)
        return sandwich(1)
    if m == 7:
        if j == 1: return echo(4)
        if j == 3: return echo(2)
        if j <= 4: return sg
        return sandwich(0)
    return sg  # m >= 8: PURE

def mex(opts):
    g = 0
    while g in opts:
        g += 1
    return g

def child_opts(m, j, z):
    """oracle values of all engine children of (m,1^j) at resource R-1.
    Interior rows only (m>=2, j>=1)."""
    opts = set()
    opts.add(claim2(m - 1, j, z))       # A: (m-1, 1^j) at z   (m=2 -> A7 row)
    opts.add(claim2(m, j - 1, z + 1))   # B: (m, 1^{j-1}) at z+1 (j=1 -> S6 row)
    if z >= 1:
        opts.add(1 ^ claim2(m, j, z - 1))  # C: z-move
    return opts

def check_row(m, j, zmax, tag):
    BAD = 0; TOT = 0
    for z in range(0, zmax + 1):
        R = m + 2*j + z - 6
        if R < 1:
            continue
        TOT += 1
        got = mex(child_opts(m, j, z))
        want = claim2(m, j, z)
        if got != want:
            BAD += 1
            if BAD <= 10:
                print(f"BAD {tag} m={m} j={j} z={z}: claim={want} mex={got} opts={sorted(child_opts(m, j, z))}")
    return BAD, TOT

def sec_base():
    """R=0 cells: engine value 0; claim must be 0. All (m,j,z) with
    m+2j+z=6, plus A7/S6 R=0 cells used as child oracles."""
    BAD = 0; TOT = 0
    for m in range(1, 40):
        for j in range(0, 40):
            z = 6 - m - 2*j
            if z < 0: continue
            TOT += 1
            if claim2(m, j, z) != 0:
                BAD += 1; print(f"BASE-BAD m={m} j={j} z={z} claim={claim2(m, j, z)}")
    # A7 / S6 R=0 oracle cells
    for k in range(0, 40):
        z = 7 - 2*k
        if z < 0: continue
        TOT += 1
        if claimA7(k, z) != 0:
            BAD += 1; print(f"BASE-A7 k={k} z={z}")
    for m in range(0, 40):
        z = 6 - m
        if z < 0: continue
        TOT += 1
        if claimS6(m, z) != 0:
            BAD += 1; print(f"BASE-S6 m={m} z={z}")
    print(f"base R=0 cells: {TOT} BAD={BAD}")
    return BAD

def sec_core_grid():
    """P2: m in {2..7}, j in {1..5}, all z <= 40."""
    BAD = 0; TOT = 0
    for m in range(2, 8):
        for j in range(1, 6):
            bad, tot = check_row(m, j, 40, "CORE")
            BAD += bad; TOT += tot
    print(f"core grid (m=2..7, j=1..5, z<=40): steps={TOT} BAD={BAD}")
    return BAD

def sec_step_core_j6():
    """P3(a): m in {2..8}, j in {6,7} (both sig parities), z <= 40.
    For j>=6 all involved row types are fixed (S@z*_m / PURE / A7
    sandwich@4), so the equation depends only on (m, sig, z)."""
    BAD = 0; TOT = 0
    for m in range(2, 9):
        for j in (6, 7):
            bad, tot = check_row(m, j, 40, "STEPJ6")
            BAD += bad; TOT += tot
    print(f"step core j>=6 (m=2..8, j in {6,7}, z<=40): steps={TOT} BAD={BAD}")
    return BAD

def sec_step_m8():
    """P3(b): m=8, j in {1..5}, z <= 40 (A-child = m=7 core row)."""
    BAD = 0; TOT = 0
    for j in range(1, 6):
        bad, tot = check_row(8, j, 40, "STEPM8")
        BAD += bad; TOT += tot
    print(f"step m=8 (j=1..5, z<=40): steps={TOT} BAD={BAD}")
    return BAD

def sec_step_m9():
    """P3(c): m>=9 uniform identity + numerical spots."""
    BAD = 0; TOT = 0
    for sg in (0, 1):
        for zcase in (0, 1):
            opts = {1 ^ sg}
            if zcase >= 1:
                opts.add(1 ^ sg)
            if mex(opts) != sg:
                BAD += 1; print(f"M9-ALG-BAD sg={sg} zcase={zcase}")
            TOT += 1
    for m in (9, 10, 11, 12, 20):
        for j in (1, 2, 6, 9, 15):
            bad, tot = check_row(m, j, 40, "M9SPOT")
            BAD += bad; TOT += tot
    print(f"step m>=9 (symbolic + spots): checks={TOT} BAD={BAD}")
    return BAD

def sec_tail():
    """PT: (i) every row type is constant sig for z >= 8; (ii) tail identity
    mex({1^sig}) = sig. Max structural position over all types is 6."""
    BAD = 0; TOT = 0
    for m in range(1, 41):
        for j in range(0, 25):
            sg = (m + j) % 2
            for z in range(8, 13):
                R = m + 2*j + z - 6
                if R < 0: continue
                TOT += 1
                if claim2(m, j, z) != sg:
                    BAD += 1
                    if BAD <= 10: print(f"TAIL-BAD m={m} j={j} z={z}: {claim2(m, j, z)} != {sg}")
    for sg in (0, 1):
        TOT += 1
        if mex({1 ^ sg}) != sg:
            BAD += 1; print(f"TAIL-ALG-BAD sg={sg}")
    print(f"tail (claim constancy z in 8..12 + identity): checks={TOT} BAD={BAD}")
    return BAD

def sec_cross_engine():
    """X: raw engine vs claim on a fresh grid + deep spots."""
    BAD = 0; TOT = 0
    for m in range(1, 15):
        for j in range(0, 12):
            for z in range(0, 36):
                R = m + 2*j + z - 6
                if R < 0: continue
                TOT += 1
                got = H(R, tuple(sorted((m,) + (1,)*j, reverse=True)), z)
                want = claim2(m, j, z)
                if got != want:
                    BAD += 1
                    if BAD <= 10: print(f"X-BAD m={m} j={j} z={z}: engine={got} claim={want}")
    for (m, j) in [(2, 4), (3, 5), (5, 5), (7, 5), (8, 0), (8, 1), (8, 5), (9, 7),
                   (12, 10), (20, 15), (30, 20), (40, 24), (1, 20), (6, 30)]:
        for z in range(0, 120):
            R = m + 2*j + z - 6
            if R < 0: continue
            TOT += 1
            got = H(R, tuple(sorted((m,) + (1,)*j, reverse=True)), z)
            want = claim2(m, j, z)
            if got != want:
                BAD += 1
                if BAD <= 10: print(f"XSPOT-BAD m={m} j={j} z={z}: engine={got} claim={want}")
    print(f"cross-engine: cells={TOT} BAD={BAD}")
    return BAD

if __name__ == "__main__":
    b = []
    b.append(sec_base())
    b.append(sec_core_grid())
    b.append(sec_step_core_j6())
    b.append(sec_step_m8())
    b.append(sec_step_m9())
    b.append(sec_tail())
    b.append(sec_cross_engine())
    print("ALL PASS" if sum(b) == 0 else "FAILED")
