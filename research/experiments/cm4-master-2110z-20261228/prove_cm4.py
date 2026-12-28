#!/usr/bin/env python3
"""prove_cm4.py - induction-step verifier for the c=j-4 master theorem program.

Oracle = K3696 conjectural classifier (in-family) + K3695 slice theorems
(A6 all-ones c=k-6, S5 single c=-5) for the two out-of-family children.
For every cell (b,m,j,z) with R=m+b+2j+z-4 >= 1, checks
    mex(children oracle values) == classifier claim.
R=0 base cells are checked separately (claim must be 0).

This verifies the INDUCTION STEPS (not yet a proof writeup): if the steps
hold on a grid covering all case types and the far region is uniform, the
lex induction (m+b, j, z) completes the master theorem.
"""
import sys
sys.setrecursionlimit(1000000)

def claimA6(k, z):
    if k == 0: return 0
    if k == 1:
        if z == 4: return 0
        if z == 5: return 2
        return 1
    if k == 2: return 2 if z == 3 else 0
    if k == 3:
        if z in (1, 3): return 2
        if z in (0, 2): return 0
        return 1
    if k == 4: return 2 if z == 1 else 0
    if k == 5:
        if z == 0: return 0
        if z == 1: return 2
        return 1
    if k == 6: return 0
    return k % 2

def claimS5(m, z):
    if m == 0: return 0
    if m == 1: return claimA6(1, z)
    if m == 2: return 2 if z == 4 else 0
    if m == 3:
        if z in (3, 5): return 2
        if z in (2, 4): return 0
        return 1
    if m == 4: return 2 if z in (2, 4) else 0
    if m == 5:
        if z in (1, 3, 5): return 2
        if z in (0, 2, 4): return 0
        return 1
    if z < m: return 1 ^ (m % 2)
    if z == m: return 2
    return m % 2

def law_zstar(b, m, j):
    d = m - b
    if j <= 3:
        return d - 1 - 2 * (j // 2)
    return d - 2 * j + 3

def classify(b, m, j, z):
    sig = (m + b + j) % 2
    if m >= 4:
        law = law_zstar(b, m, j)
        if j == 0 and law == 3:
            return 2 if z in (1, 3) else (sig if z >= 4 else 0)
        if j == 0 and law == 4:
            return 2 if z in (0, 2, 4) else (sig if z >= 5 else 0)
        if j == 1 and law == 2:
            return 2 if z in (0, 2) else (sig if z >= 3 else 0)
        if j == 1 and law == 3:
            return 2 if z in (1, 3) else (sig if z >= 4 else 0)
        if j == 2 and law == 1:
            return 2 if z == 1 else (sig if z >= 2 else 0)
        if j == 2 and law == 2:
            return 2 if z in (0, 2) else (sig if z >= 3 else 0)
        if law >= max(0, 3 - j):
            return 2 if z == law else ((1 ^ sig) if z < law else sig)
        return sig
    key = (b, m, j)
    if key == (1, 2, 0): return 2 if z in (2, 4) else (1 if z >= 5 else 0)
    if key == (1, 2, 1): return 2 if z == 4 else (1 if z < 4 else 0)
    if key == (1, 2, 2): return 2 if z in (0, 2) else (1 if z >= 3 else 0)
    if key == (1, 2, 3): return 2 if z == 2 else (1 if z < 2 else 0)
    if key == (1, 2, 4): return 2 if z == 0 else 1
    if key == (1, 3, 0): return 2 if z in (1, 3) else 0
    if key == (1, 3, 1): return 2 if z in (1, 3) else (1 if z >= 4 else 0)
    if key == (1, 3, 2): return 2 if z == 1 else 0
    if key == (1, 3, 3): return 2 if z == 1 else (0 if z < 1 else 1)
    if key == (2, 2, 0): return 2 if z in (1, 3) else 0
    if key == (2, 2, 1): return 2 if z in (1, 3) else (1 if z >= 4 else 0)
    if key == (2, 2, 2): return 2 if z == 1 else 0
    if key == (2, 2, 3): return 2 if z == 1 else (0 if z < 1 else 1)
    if key == (2, 3, 1): return 2 if z in (0, 2) else 0
    if key == (2, 3, 3): return 2 if z == 0 else 0
    return sig

def mex(opts):
    g = 0
    while g in opts:
        g += 1
    return g

def child_opts(b, m, j, z):
    """oracle values of all engine children of (m,b,1^j) at resource R-1."""
    opts = set()
    # A: decrement the m-token
    if (b, m) == (1, 2):
        opts.add(claimA6(j + 2, z))            # all-ones 1^{j+2}, same z
    else:
        m2, b2 = m - 1, b
        if m2 < b2: m2, b2 = b2, m2            # m=b double: re-sort
        opts.add(classify(b2, m2, j, z))
    # D: decrement the b-token (b>=2)
    if b >= 2:
        opts.add(classify(b - 1, m, j, z))
    # B: remove a 1 (j>=1); if b=1 and j=0 the b-token itself is removed
    if j >= 1:
        opts.add(classify(b, m, j - 1, z + 1))
    elif b == 1:
        opts.add(claimS5(m, z + 1))            # single token, z+1
    # C: z-move
    if z >= 1:
        opts.add(1 ^ classify(b, m, j, z - 1))
    return opts

def check_base():
    """R=0 cells: engine value 0; claim must be 0."""
    BAD = 0; TOT = 0
    for b in range(1, 6):
        for m in range(max(b, 2), 8):
            for j in range(0, 4):
                for z in range(0, 6):
                    R = m + b + 2*j + z - 4
                    if R != 0: continue
                    TOT += 1
                    if classify(b, m, j, z) != 0:
                        BAD += 1; print(f"BASE-BAD b={b} m={m} j={j} z={z}")
    print(f"base cells: {TOT} BAD={BAD}")
    return BAD

def check_grid(bmax, mmax, jmax, zmax, tag):
    BAD = 0; TOT = 0; badrows = set()
    for b in range(1, bmax + 1):
        for m in range(max(b, 2), mmax + 1):
            for j in range(0, jmax + 1):
                for z in range(0, zmax + 1):
                    R = m + b + 2*j + z - 4
                    if R < 1: continue
                    TOT += 1
                    got = mex(child_opts(b, m, j, z))
                    want = classify(b, m, j, z)
                    if got != want:
                        BAD += 1; badrows.add((b, m, j))
                        if BAD <= 20:
                            print(f"BAD {tag} b={b} m={m} j={j} z={z}: claim={want} mex={got} opts={sorted(child_opts(b, m, j, z))}")
    print(f"grid {tag}: steps={TOT} BAD={BAD} badrows={sorted(badrows)}")
    return BAD

def check_far():
    """far region: j>=4 regime-2 rows over all law in [-6, 12], both parities,
    deep z. Case type depends only on (law, sigma, z-law) for j>=4."""
    BAD = 0; TOT = 0; badrows = set()
    for j in range(4, 13):
        for law in range(-6, 121):
            for b in (1, 2):
                d = law + 2*j - 3
                m = d + b
                if m < max(b, 2) or m > 250: continue
                zcap = min(34, law + 14)
                for z in range(0, zcap + 1):
                    R = m + b + 2*j + z - 4
                    if R < 1: continue
                    TOT += 1
                    got = mex(child_opts(b, m, j, z))
                    want = classify(b, m, j, z)
                    if got != want:
                        BAD += 1; badrows.add((b, m, j, law))
                        if BAD <= 20:
                            print(f"FAR-BAD b={b} m={m} j={j} law={law} z={z}: claim={want} mex={got}")
    print(f"far grid: steps={TOT} BAD={BAD} badrows={sorted(badrows)}")
    return BAD

def check_core_far():
    """core rows (m<=3) with large j: the PURE-tail step type is uniform in j;
    verify j<=40, z<=44 directly."""
    BAD = 0; TOT = 0; badrows = set()
    for (b, m) in [(1, 2), (1, 3), (2, 2), (2, 3), (3, 3)]:
        for j in range(0, 41):
            for z in range(0, 45):
                R = m + b + 2*j + z - 4
                if R < 1: continue
                TOT += 1
                got = mex(child_opts(b, m, j, z))
                want = classify(b, m, j, z)
                if got != want:
                    BAD += 1; badrows.add((b, m, j))
                    if BAD <= 10:
                        print(f"CORE-BAD b={b} m={m} j={j} z={z}: claim={want} mex={got}")
    print(f"core far: steps={TOT} BAD={BAD} badrows={sorted(badrows)}")
    return BAD

def check_jlow_far():
    """j in {0,1,2,3} with large law (up to 40): the FIT-FIT step type is
    uniform in law beyond the anomaly/threshold band; verify directly."""
    BAD = 0; TOT = 0; badrows = set()
    for j in range(0, 4):
        for law in range(-4, 121):
            for b in (1, 2):
                d = law + 1 + 2 * (j // 2)
                m = d + b
                if m < 4 or m > 250: continue
                zcap = min(54, law + 12)
                for z in range(0, zcap + 1):
                    R = m + b + 2*j + z - 4
                    if R < 1: continue
                    TOT += 1
                    got = mex(child_opts(b, m, j, z))
                    want = classify(b, m, j, z)
                    if got != want:
                        BAD += 1; badrows.add((b, m, j, law))
                        if BAD <= 10:
                            print(f"JLOW-BAD b={b} m={m} j={j} law={law} z={z}: claim={want} mex={got}")
    print(f"jlow far: steps={TOT} BAD={BAD} badrows={sorted(badrows)}")
    return BAD

def check_translation():
    """translation invariance: for m>=4 rows the step equation is invariant
    under (law, z) -> (law+2, z+2) (same sigma), for every j and b-class.
    Together with the far grids covering law in [-6, 120], this closes all
    law > 120: the equation at any law > 120 equals the one at law-2k in the
    verified band."""
    BAD = 0; TOT = 0
    for j in range(0, 13):
        for law in range(6, 100):
            for b in (1, 2):
                d1 = law + (1 + 2*(j//2) if j <= 3 else 2*j - 3)
                d2 = d1 + 2
                m1, m2 = d1 + b, d2 + b
                if m1 < 4 or m2 < 4: continue
                for z in range(0, 12):
                    R1 = m1 + b + 2*j + z - 4
                    R2 = m2 + b + 2*j + (z + 2) - 4
                    if R1 < 1 or R2 < 1: continue
                    TOT += 1
                    r1 = (mex(child_opts(b, m1, j, z)), classify(b, m1, j, z), sorted(child_opts(b, m1, j, z)))
                    r2 = (mex(child_opts(b, m2, j, z + 2)), classify(b, m2, j, z + 2), sorted(child_opts(b, m2, j, z + 2)))
                    if r1 != r2:
                        BAD += 1
                        if BAD <= 10: print(f"TRANS-BAD j={j} law={law} b={b} z={z}: {r1} vs {r2}")
    print(f"translation: checks={TOT} BAD={BAD}")
    return BAD


def mex0(s):
    g = 0
    while g in s: g += 1
    return g

def check_deep_algebra():
    """Symbolic closure of the three deep regions (L6 lemmas).

    (i) deep-FIT: parent (m>=4) alive FIT@law with law >= 6.  All children
        are alive FIT rows (child law' in {law-1, law+1, law, law+2} >= 5,
        past all thresholds max(0,3-j') <= 3 and the anomaly band law'<=4),
        except (b=1, j=0) whose B-child is the S5 slice, which plays exactly
        the law'=law+2 role (spike at z+1 = m = law+2, sandwich sigma/2/
        1^sigma at z+1 </=/> m).  Full case analysis: 5 z-cases x sigma x
        D-present x B-shift {0,+2} x S5-substitution.
    (ii) deep-dead: j >= 4, law <= -7.  Every child row is dead
        (law' <= -5 < 0 = threshold), every child value is 1 xor sigma
        (C-child flips the dead-row value sigma), opts = {1^sigma},
        mex = sigma = claim.
    (iii) core-tail: core (b,m), j >= 6.  Every child is a PURE row (or the
        A6 slice for (1,2), whose row k=j+2>=8 is pure parity k%2 = 1^sigma),
        every child value is 1 xor sigma, opts = {1^sigma}, mex = sigma.
    The opts-derivations are the written lemmas (NOTES L6); this check
    machine-verifies the mex algebra over those opts, and for (i) the full
    case analysis including opts construction.
    """
    BAD = 0; TOT = 0
    # (i) deep-FIT, law >= 6 (any law >= 6 is case-equivalent; use P=10)
    P = 10
    for sg in (0, 1):
        for bcase in ("b>=2", "b>=2,j=0", "b=1,j>=1", "b=1,j=0"):
            for bshift in (0, 2):
                if bcase in ("b=1,j=0", "b>=2,j=0") and bshift == 0:
                    continue  # S5 plays the law+2 role; j=0,b>=2 has no B-child
                for zc in range(-2, 14):  # z = P + zc: all 5 z-cases
                    z = P + zc
                    opts = set()
                    # A-child: FIT@(law-1), sigma_A = 1^sg
                    if z < P - 1: opts.add(sg)
                    elif z == P - 1: opts.add(2)
                    else: opts.add(1 ^ sg)
                    # D-child (b>=2 only): FIT@(law+1), sigma_D = 1^sg
                    if bcase in ("b>=2", "b>=2,j=0"):
                        if z < P + 1: opts.add(sg)
                        elif z == P + 1: opts.add(2)
                        else: opts.add(1 ^ sg)
                    # B-child: FIT@law' with law' = P + bshift, sigma_B = 1^sg
                    # (b=1,j=0: S5 slice, spike at z+1 = m = P+2)
                    if bcase == "b=1,j=0":
                        if z + 1 < P + 2: opts.add(sg)
                        elif z + 1 == P + 2: opts.add(2)
                        else: opts.add(1 ^ sg)
                    elif bcase == "b>=2,j=0":
                        pass  # no 1-tokens: no B-child
                    else:
                        lw = P + bshift
                        if z + 1 < lw: opts.add(sg)
                        elif z + 1 == lw: opts.add(2)
                        else: opts.add(1 ^ sg)
                    # C-child: 1 xor parent-claim(z-1)
                    if z >= 1:
                        pc = (1 ^ sg) if z - 1 < P else (2 if z - 1 == P else sg)
                        opts.add(1 ^ pc)
                    TOT += 1
                    want = (1 ^ sg) if z < P else (2 if z == P else sg)
                    got = mex0(opts)
                    if got != want:
                        BAD += 1
                        print(f"DEEPFIT-BAD sg={sg} {bcase} bshift={bshift} z={z}: want={want} opts={sorted(opts)}")
    # (ii) deep-dead and (iii) core-tail share the algebra {1^sigma} -> sigma
    for name in ("deep-dead", "core-tail"):
        for sg in (0, 1):
            TOT += 1
            if mex0({1 ^ sg}) != sg:
                BAD += 1
                print(f"{name.upper()}-BAD sg={sg}")
    print(f"deep algebra: checks={TOT} BAD={BAD}")
    return BAD

if __name__ == "__main__":
    bad = 0
    bad += check_base()
    bad += check_grid(14, 18, 10, 22, "MAIN")
    bad += check_far()
    bad += check_core_far()
    bad += check_jlow_far()
    bad += check_translation()
    bad += check_deep_algebra()
    print("ALL PASS" if bad == 0 else "FAILED")
