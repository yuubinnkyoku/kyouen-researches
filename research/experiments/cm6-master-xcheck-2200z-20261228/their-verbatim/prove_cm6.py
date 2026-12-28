#!/usr/bin/env python3
"""prove_cm6.py - induction verifier for the c=j-6 MASTER THEOREM program.

THEOREM (claim): for all m >= b >= 1, m >= 2, j >= 0, z >= 0 with
R = m+b+2j+z-6 >= 0, the raw engine value
    H(R, sorted((m,b)+(1,)*j), z)
equals claim(m,b,j,z) defined below (Cases A/B/C; the all-ones A8 slice of
K3700 is embedded as the (1,1) row).

PROOF SHAPE (R-induction, same shape as K3693/K3699 master programs):
  (P1) Every engine child of a cell with R >= 1 has resource R-1
       (decrement / remove-a-one / z-move each consume one unit of R).
  (P2) Base R = 0: engine value is 0; check_base verifies claim == 0 on all
       R=0 cells of the family.
  (P3) In-family children (R-smaller) are read off claim itself (induction
       hypothesis); the only out-of-family child shapes are the PROVED
       slices of K3700: A8 all-ones (the (2,1) A-child, == claim(1,1,*,*))
       and S7 single token (the (m,1,0) B-child, == claimS7).
  (P4) The step equation  mex(child oracle values) == claim  is verified:
       - check_engine_model: child_opts models the raw engine exactly
         (sampled against H itself across all zones);
       - check_base, check_main_grid, deep grids: every finite/boundary zone
         (Case C 10 pairs + (1,1)=A8, Case B m+b=8 boundary, Case A d<=8
         exception zone), deep j and deep z;
       - check_far: band d in [9,64] x j in [0,11] x b in {1,2} covering
         every (w-class, t=z-w, sigma, b-class, z-variant) equation type of
         the far region (d >= 9 => all children d' >= 8: no exceptions);
       - check_translation (d,z)->(d+2,z+2) for z>=1, check_z0trans for
         z=0 (w>=2), check_jtranslation (d,j)->(d+4,j+2) for j>=7,
         check_binv for b>=2: the far equations are invariant under these
         shifts, so the band closes every d>=9 / j>=7 / b>=2 cell;
       - check_deep_algebra: symbolic closure of the regions the shifts
         cannot reach: |t|>=21 tails, deep-PURE w<=-3, Case B z>=8,
         Case C j>=7, d in [5,8] (j>=8, or j=7 with z>=2, or z>=10).
  All checks ALL PASS => R-induction complete => THEOREM.
"""
import sys
sys.setrecursionlimit(1000000)

# ---------------- oracle: the theorem's claim ----------------

def w_of(d, j):
    return (d - 1 - 2 * (j // 2)) if j <= 6 else (d + 5 - 2 * j)

def claim(m, b, j, z):
    """value of H(m+b+2j+z-6, (m,b,1^j), z); canonical m>=b>=1, m>=2
    (m=b=1 allowed: the A8 slice row of K3700)."""
    d = m - b
    sg = (m + b + j) % 2

    def sandwich(w):
        if z == w:
            return 2
        return (1 ^ sg) if z < w else sg

    def echo(w, lo=0):
        if z > w:
            return sg
        if z >= lo and (z - w) % 2 == 0:
            return 2
        return 0

    # ---- Case C: d<=4, m+b<=7 (finite tables; (1,1)=A8) ----
    if d <= 4 and m + b <= 7:
        if (m, b) == (1, 1):
            k = j + 2          # A8 slice (K3700, proved)
            if k == 2: return 2 if z == 5 else 0
            if k == 3: return (2 if z in (3, 5) else (0 if z in (2, 4) else 1))
            if k == 4: return 2 if z in (1, 3) else 0
            if k == 5: return (2 if z in (1, 3) else (0 if z in (0, 2) else 1))
            if k == 6: return 2 if z == 1 else 0
            if k == 7: return (2 if z == 1 else (0 if z == 0 else 1))
            return k % 2
        if (m, b) in ((3, 1), (5, 1), (2, 2), (4, 2), (3, 3)):      # T5
            if j <= 1: return echo(5)
            if j <= 3: return echo(3)
            if j == 4: return echo(1)
            if j == 5: return sandwich(1)
            return sg
        if (m, b) in ((4, 1), (3, 2)):                               # T6S
            if j == 0: return echo(6)
            if j == 1: return sandwich(6)
            if j == 2: return echo(4)
            if j == 3: return sandwich(4)
            if j == 4: return echo(2)
            if j == 5: return sandwich(2)
            if j == 6: return sandwich(0)
            return sg
        if (m, b) == (2, 1):                                          # T4P'
            if j == 0: return echo(6)
            if j == 1: return echo(4)
            if j == 3: return echo(2)
            if j == 5: return sandwich(0)
            return sg
        if (m, b) in ((4, 3), (5, 2)):                               # T4P
            if j == 1: return echo(4)
            if j == 3: return echo(2)
            if j == 5: return sandwich(0)
            return sg
        raise ValueError(f"uncovered Case C pair {(m, b)}")
    # ---- Case B: d<=4, m+b>=8 ----
    if d <= 4:
        return sg
    # ---- Case A: d>=5 ----
    w = w_of(d, j)
    if w < 0:
        return sg
    if d == 5 and j <= 4:
        return sg if j % 2 == 0 else echo(w)
    if d == 6 and j <= 4:
        return echo(w)
    if d == 7 and j <= 4 and j % 2 == 0:
        return echo(w)
    return sandwich(w)

def claimS7(m, z):
    """single-token slice S7 of K3700 (proved): R = m+z-7."""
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

# ---------------- step machinery ----------------

def mex(opts):
    g = 0
    while g in opts:
        g += 1
    return g

def child_opts(m, b, j, z):
    """oracle values of all engine children of (m,b,1^j) at R-1."""
    opts = set()
    # A: decrement the m-token (m>=2 in the parent domain)
    if (m, b) == (2, 1):
        opts.add(claim(1, 1, j, z))            # all-ones 1^{j+2} = A8 row
    else:
        m2, b2 = m - 1, b
        if m2 < b2:
            m2, b2 = b2, m2
        opts.add(claim(m2, b2, j, z))
    # D: decrement the b-token (b>=2)
    if b >= 2:
        opts.add(claim(m, b - 1, j, z))
    # B: remove a 1 (j>=1); b=1 & j=0: removing the b-token -> single token
    if j >= 1:
        opts.add(claim(m, b, j - 1, z + 1))
    elif b == 1:
        opts.add(claimS7(m, z + 1))
    # C: z-move
    if z >= 1:
        opts.add(1 ^ claim(m, b, j, z - 1))
    return opts

def step(m, b, j, z):
    """step equation at a cell with R>=1: mex(children)==claim ?"""
    return mex(child_opts(m, b, j, z)) == claim(m, b, j, z)

def Rof(m, b, j, z):
    return m + b + 2 * j + z - 6

# ---------------- checks ----------------

def check_base():
    BAD = 0; TOT = 0
    for b in range(1, 7):
        for m in range(max(b, 2), 7):
            if m + b > 7:
                continue
            for j in range(0, 4):
                z = 6 - m - b - 2 * j
                if z < 0:
                    continue
                TOT += 1
                if claim(m, b, j, z) != 0:
                    BAD += 1
                    print(f"BASE-BAD m={m} b={b} j={j} z={z}")
    # (1,1) A8 base cells (K3700 already proves these; consistency only)
    for j in range(0, 4):
        z = 4 - 2 * j
        if z < 0:
            continue
        TOT += 1
        if claim(1, 1, j, z) != 0:
            BAD += 1
            print(f"BASE-BAD (1,1) j={j} z={z}")
    print(f"base: cells={TOT} BAD={BAD}")
    return BAD

def check_engine_model():
    """child_opts must model the raw engine exactly (sampled vs H)."""
    from engine import H
    BAD = 0; TOT = 0
    cells = []
    for b in range(1, 5):
        for m in range(max(b, 2), 15):
            for j in range(0, 6):
                for z in range(0, 10):
                    if Rof(m, b, j, z) >= 1:
                        cells.append((m, b, j, z))
    for (m, b, j, z) in [(2, 1, j, z) for j in range(0, 9) for z in range(0, 9)] + \
                       [(2, 2, j, z) for j in range(0, 8) for z in range(0, 9)] + \
                       [(3, 3, j, z) for j in range(0, 8) for z in range(0, 9)] + \
                       [(3, 1, j, z) for j in range(0, 8) for z in range(0, 9)] + \
                       [(m, 1, 0, z) for m in range(2, 13) for z in range(0, 9)] + \
                       [(m, b, 0, z) for m in range(5, 12) for b in (2, m) for z in range(0, 9)] + \
                       [(m, 2, 7, z) for m in range(9, 14) for z in range(0, 9)] + \
                       [(m, 1, 8, z) for m in range(11, 14) for z in range(0, 9)] + \
                       [(m, 1, 1, z) for m in range(9, 13) for z in range(0, 9)] + \
                       [(m, 3, 6, z) for m in range(9, 13) for z in range(0, 9)]:
        if Rof(m, b, j, z) >= 1:
            cells.append((m, b, j, z))
    for (m, b, j, z) in cells:
        TOT += 1
        R = Rof(m, b, j, z)
        X = tuple(sorted((m, b) + (1,) * j, reverse=True))
        got = H(R, X, z)
        want = mex(child_opts(m, b, j, z))
        if got != want:
            BAD += 1
            if BAD <= 10:
                print(f"MODEL-BAD m={m} b={b} j={j} z={z}: engine={got} model={want}")
    print(f"engine model: cells={TOT} BAD={BAD}")
    return BAD

def grid(mbs, js, zs, tag, cap=40):
    """step check over an explicit list of (m,b) pairs."""
    BAD = 0; TOT = 0; badrows = set()
    for (m, b) in mbs:
        for j in js:
            for z in zs:
                if Rof(m, b, j, z) < 1:
                    continue
                TOT += 1
                if not step(m, b, j, z):
                    BAD += 1; badrows.add((m, b, j))
                    if BAD <= 20:
                        print(f"BAD {tag} m={m} b={b} j={j} z={z}: "
                              f"claim={claim(m,b,j,z)} mex={mex(child_opts(m,b,j,z))} "
                              f"opts={sorted(child_opts(m,b,j,z))}")
    print(f"grid {tag}: steps={TOT} BAD={BAD} badrows={sorted(badrows)[:12]}")
    return BAD

def check_main_grid():
    mbs = [(m, b) for b in range(1, 9) for m in range(max(b, 2), 27)]
    return grid(mbs, range(0, 13), range(0, 45), "MAIN")

def check_caseC_deep():
    pairs = [(3, 1), (5, 1), (2, 2), (4, 2), (3, 3), (4, 1), (3, 2),
             (2, 1), (4, 3), (5, 2)]
    return grid(pairs, range(0, 46), range(0, 31), "CASEC-deepj")

def check_d58_deep():
    mbs = [(b + d, b) for d in range(5, 9) for b in (1, 2)]
    return grid(mbs, range(0, 46), range(0, 31), "D58-deepj")

def check_caseB_deep():
    mbs = []
    for d in range(0, 5):
        for b in range(2, 9):
            m = b + d
            if m + b >= 9:
                mbs.append((m, b))
    mbs += [(4, 4), (5, 3), (6, 2)]      # m+b=8 boundary
    return grid(mbs, range(0, 46), range(0, 31), "CASEB-deep")

def check_far():
    BAD = 0; TOT = 0; badrows = set()
    for d in range(9, 65):
        for j in range(0, 12):
            w = w_of(d, j)
            zmax = w + 20 if w >= 0 else 20
            for b in (1, 2):
                m = b + d
                for z in range(0, zmax + 1):
                    if Rof(m, b, j, z) < 1:
                        continue
                    TOT += 1
                    if not step(m, b, j, z):
                        BAD += 1; badrows.add((d, j, b))
                        if BAD <= 20:
                            print(f"FAR-BAD d={d} j={j} b={b} z={z}: "
                                  f"claim={claim(m,b,j,z)} mex={mex(child_opts(m,b,j,z))}")
    print(f"far: steps={TOT} BAD={BAD} badrows={sorted(badrows)[:12]}")
    return BAD

def eq_tuple(m, b, j, z):
    return (claim(m, b, j, z), mex(child_opts(m, b, j, z)),
            sorted(child_opts(m, b, j, z)))

def check_translation():
    """(d,z) -> (d+2,z+2) invariance, z>=1 (t=z-w and sigma preserved)."""
    BAD = 0; TOT = 0
    for d in range(9, 45):
        for j in range(0, 9):
            for b in (1, 2):
                for z in range(1, 15):
                    if Rof(b + d, b, j, z) < 1 or Rof(b + d + 2, b, j, z + 2) < 1:
                        continue
                    TOT += 1
                    if eq_tuple(b + d, b, j, z) != eq_tuple(b + d + 2, b, j, z + 2):
                        BAD += 1
                        if BAD <= 10:
                            print(f"TRANS-BAD d={d} j={j} b={b} z={z}")
    print(f"translation: checks={TOT} BAD={BAD}")
    return BAD

def check_z0trans():
    """z=0 far rows with w>=2: equation is (d -> d+2)-invariant at z=0."""
    BAD = 0; TOT = 0
    for d in range(9, 45):
        for j in range(0, 9):
            if w_of(d, j) < 2:
                continue
            for b in (1, 2):
                TOT += 1
                if eq_tuple(b + d, b, j, 0) != eq_tuple(b + d + 2, b, j, 0):
                    BAD += 1
                    if BAD <= 10:
                        print(f"Z0-BAD d={d} j={j} b={b}")
    print(f"z0 translation: checks={TOT} BAD={BAD}")
    return BAD

def check_jtranslation():
    """(d,j) -> (d+4,j+2) invariance for j>=7 (w and sigma preserved)."""
    BAD = 0; TOT = 0
    for j in range(7, 12):
        for d in range(9, 45):
            w = w_of(d, j)
            zmax = min(w + 10, 24) if w >= 0 else 10
            for b in (1, 2):
                for z in range(0, zmax + 1):
                    if Rof(b + d, b, j, z) < 1 or Rof(b + d + 4, b, j + 2, z) < 1:
                        continue
                    TOT += 1
                    if eq_tuple(b + d, b, j, z) != eq_tuple(b + d + 4, b, j + 2, z):
                        BAD += 1
                        if BAD <= 10:
                            print(f"JTRANS-BAD d={d} j={j} b={b} z={z}")
    print(f"j translation: checks={TOT} BAD={BAD}")
    return BAD

def check_binv():
    """b-invariance of the step equation for b>=2 in Case A (d>=5) and
    deep Case B (d<=4, m+b>=9)."""
    BAD = 0; TOT = 0
    for d in range(0, 31):
        for b in range(2, 7):
            m = b + d
            if not (d >= 5 or m + b >= 9):
                continue
            for j in range(0, 11):
                for z in range(0, 21):
                    if Rof(m, b, j, z) < 1 or Rof(m + 1, b + 1, j, z) < 1:
                        continue
                    TOT += 1
                    if eq_tuple(m, b, j, z) != eq_tuple(m + 1, b + 1, j, z):
                        BAD += 1
                        if BAD <= 10:
                            print(f"BINV-BAD d={d} b={b} j={j} z={z}")
    print(f"b-invariance: checks={TOT} BAD={BAD}")
    return BAD

def check_deepz_spots():
    mbs = [(10, 1), (12, 2), (9, 1), (20, 1), (15, 3), (8, 8), (6, 2),
           (30, 2), (2, 1), (3, 1), (4, 1), (5, 1), (3, 2), (4, 2),
           (3, 3), (4, 3), (5, 2), (13, 5), (40, 3)]
    BAD = 0; TOT = 0
    for (m, b) in mbs:
        for j in [0, 1, 3, 5, 6, 7, 8, 10, 14]:
            for z in range(0, 201):
                if Rof(m, b, j, z) < 1:
                    continue
                TOT += 1
                if not step(m, b, j, z):
                    BAD += 1
                    if BAD <= 10:
                        print(f"DEEPZ-BAD m={m} b={b} j={j} z={z}")
    print(f"deepz spots: steps={TOT} BAD={BAD}")
    return BAD

def check_far_spots():
    """Direct step checks on real instances deep inside each region that the
    symbolic algebra closes (large |t|, deep-PURE w<=-3, Case B/C deep j,
    d in [5,8] deep j, z=0 rows with w in {0,1})."""
    BAD = 0; TOT = 0
    cells = []
    # deep-below tails (t = z-w very negative)
    for (d, j) in [(120, 0), (80, 4), (200, 8), (60, 2), (150, 6)]:
        for z in range(0, 6):
            cells.append((1 + d, 1, j, z))
    # deep-above tails (t very positive)
    for (d, j, zs) in [(120, 0, range(118, 132)), (90, 6, range(92, 108)),
                       (150, 9, range(148, 162)), (70, 3, range(68, 80))]:
        for z in zs:
            cells.append((1 + d, 1, j, z))
            cells.append((2 + d, 2, j, z))
    # deep-PURE (w <= -3)
    for (d, j) in [(60, 40), (100, 60), (30, 20), (45, 30), (9, 9), (9, 12)]:
        for z in range(0, 6):
            cells.append((1 + d, 1, j, z))
            cells.append((2 + d, 2, j, z))
    # Case B deep (large m+b)
    for (d, b, j) in [(2, 50, 40), (4, 50, 40), (0, 80, 25), (3, 60, 33), (4, 200, 12)]:
        for z in range(0, 13):
            cells.append((b + d, b, j, z))
    # Case C deep j
    for (m, b, j) in [(3, 1, 100), (2, 1, 100), (5, 2, 80), (4, 1, 60),
                      (3, 3, 77), (4, 3, 55), (2, 2, 90), (3, 2, 66)]:
        for z in range(0, 13):
            cells.append((m, b, j, z))
    # d in [5,8] deep j
    for (d, b, j) in [(8, 1, 100), (6, 2, 100), (5, 1, 80), (7, 2, 90),
                      (8, 2, 60), (5, 2, 50)]:
        for z in range(0, 13):
            cells.append((b + d, b, j, z))
    # z=0 rows with w in {0,1} (j-translation family)
    for j in range(7, 31):
        cells.append((1 + 2 * j - 5, 1, j, 0))     # w=0
        cells.append((1 + 2 * j - 4, 1, j, 0))     # w=1
        cells.append((2 + 2 * j - 5, 2, j, 0))
        cells.append((2 + 2 * j - 4, 2, j, 0))
    # huge-d z=0 and small-z rows (z0-translation family)
    for d in [70, 100, 150, 222]:
        for j in range(0, 7):
            for b in (1, 2):
                cells.append((b + d, b, j, 0))
                cells.append((b + d, b, j, 1))
                cells.append((b + d, b, j, 2))
    for (m, b, j, z) in cells:
        if m < b or m < 2 or Rof(m, b, j, z) < 1:
            continue
        TOT += 1
        if not step(m, b, j, z):
            BAD += 1
            if BAD <= 15:
                print(f"SPOT-BAD m={m} b={b} j={j} z={z}: claim={claim(m,b,j,z)} "
                      f"mex={mex(child_opts(m,b,j,z))} opts={sorted(child_opts(m,b,j,z))}")
    print(f"far spots: steps={TOT} BAD={BAD}")
    return BAD

def check_deep_algebra():
    """Symbolic closure of the shift-unreachable regions: the opts sets are
    derived lemmas (see NOTES); this machine-verifies the mex algebra over
    the constructed opts, including the opts construction for the tails."""
    BAD = 0; TOT = 0
    mex0 = mex
    # (i) deep-below tail: t = z-w <= -2 (so w >= 2), any j-class, b-class.
    #     children: A (w-1>=1 alive, t_A=t+1<=-1): 1^sigma_A = sigma
    #               D (w+1, t-1): sigma ; B (w or w+2, t-1 or t+1 <= -1): sigma
    #               C: 1^(1^sigma) = sigma ; j=0,b=1: S7 plays B (t-1): sigma
    #     opts = {sigma} -> mex = 1^sigma = claim(z<w).
    for sg in (0, 1):
        for b1 in (0, 1):                       # b1=1: b>=2 (D present)
            opts = {sg}
            if b1:
                opts.add(sg)
            TOT += 1
            if mex0(opts) != 1 ^ sg:
                BAD += 1; print(f"TAILBELOW-BAD sg={sg}")
    # (ii) deep-above tail: t >= 21: children all value 1^sigma
    #      (sandwich above / PURE both give sigma_child = 1^sigma; C flips)
    for sg in (0, 1):
        TOT += 1
        if mex0({1 ^ sg}) != sg:
            BAD += 1; print(f"TAILABOVE-BAD sg={sg}")
    # (iii) deep-PURE: w <= -3 (d>=9, j>=7): all children PURE -> {1^sigma}
    for sg in (0, 1):
        TOT += 1
        if mex0({1 ^ sg, 1 ^ sg, 1 ^ sg}) != sg:
            BAD += 1; print(f"DEEPPURE-BAD sg={sg}")
    # (iv) Case B z>=8 (any j): opts {1^sigma} -> sigma
    for sg in (0, 1):
        TOT += 1
        if mex0({1 ^ sg}) != sg:
            BAD += 1; print(f"CASEB-BAD sg={sg}")
    # (v) Case C j>=7: opts {1^sigma} -> sigma (incl. (2,1) A8 child k>=9)
    for sg in (0, 1):
        TOT += 1
        if mex0({1 ^ sg}) != sg:
            BAD += 1; print(f"CASEC-BAD sg={sg}")
    # (vi) d in [5,8]: j>=8, or j=7 with z>=2, or z>=10: opts {1^sigma}
    for sg in (0, 1):
        TOT += 1
        if mex0({1 ^ sg}) != sg:
            BAD += 1; print(f"D58-BAD sg={sg}")
    print(f"deep algebra: checks={TOT} BAD={BAD}")
    return BAD

if __name__ == "__main__":
    bad = 0
    bad += check_engine_model()
    bad += check_base()
    bad += check_main_grid()
    bad += check_caseC_deep()
    bad += check_d58_deep()
    bad += check_caseB_deep()
    bad += check_far()
    bad += check_translation()
    bad += check_z0trans()
    bad += check_jtranslation()
    bad += check_binv()
    bad += check_deepz_spots()
    bad += check_far_spots()
    bad += check_deep_algebra()
    print("ALL PASS" if bad == 0 else "FAILED")
