#!/usr/bin/env python3
"""x3_prove_cm1.py - INDEPENDENT proof of the K3688 (c=j-1) master theorem,
with a DIFFERENT proof shape from the authors' kit:

  authors (cm1-theorem-1930z): induction on b with the b=1 base = GU (K3686)
    + case table (m>=b+1, j>=1) + Lemma Rj=0 + Lemma Rm=b.
  this kit (x3): R STRONG INDUCTION + finite SIGNATURE CLASS SYSTEM
    + per-class determination of every child value + window saturation
    + CONSTRUCTIVE signature-space coverage.  No b-induction, no case tables,
    no GU base.  Self-contained: the only external facts are the engine
    recursion itself and the trivial empty-family lemma E=0.

Pieces:
  P0  engine cross of the two slice laws + empty-family lemma + R=0 bases.
  P1  slice A1 (all-ones, R=2k+w-3) class proof.
  P2  slice S1 (single token, R=m+w-2) class proof.
  P3a determination: child values are parent-class determined (multi reps).
  P3b claim-from-classes consistency (sigF == val1) at every witness.
  P3c window saturation: per-signature opts identity + mex == claim.
  P3d constructive coverage of the full signature space.
  P3e base: R=0 (slices) and the unique R=1 cell (1,1,0,0).

Oracle: my own re-implementation of the claim from the K3688 statement only.
Domain: b>=1, m>=b (m=b double-b included; m=b=1 is the all-ones row), j>=0, z>=0.
"""
import sys
sys.setrecursionlimit(10000000)
from engine import H  # used ONLY by P0 (engine cross); the proof is oracle-only

def mex(opts):
    g = 0
    while g in opts:
        g += 1
    return g

# ---------------------------------------------------------------- claims

def val1(m, b, j, z):
    """K3688 claim from the statement: family (m,b,1^j), line c=j-1.
    sandwich(z; b+2-m, (m+j+2-b) mod 2), NO exceptions."""
    zstar = b + 2 - m
    s = (m + j + 2 - b) & 1
    if z == zstar:
        return 2
    return (1 ^ s) if z < zstar else s

def valA1(k, w):
    """all-ones slice (1^k)@w, R=2k+w-3 (A-child of (2,1,j); A=D child of (1,1,j))."""
    if k == 0:
        return 0
    s = k & 1
    if w == 2:
        return 2
    return (1 ^ s) if w < 2 else s

def valS1(m, w):
    """single-token slice (m,)@w, R=m+w-2 (B-child of (m,1,0))."""
    if m == 1:
        return valA1(1, w)              # same cells as A1 k=1
    if m == 2:
        return 2 if w == 1 else 0
    return m & 1

def zstar1(m, b, j):
    return b + 2 - m                    # j-independent

# ---------------------------------------------------------------- signature system

def jcls_of(j):
    return j if j <= 9 else (10 if (j & 1) == 0 else 11)

def dcls_of(d):
    return d if d <= 13 else (14 if (d & 1) == 0 else 15)

def zrelcls_of(r):
    if -2 <= r <= 9:
        return r
    return 99                            # FA (>=10); no FB exists (zrel >= delta-2 >= -2)

def sig(m, b, j, z):
    zrel = z - zstar1(m, b, j)
    return (jcls_of(j), dcls_of(m - b), zrelcls_of(zrel),
            1 if m == 2 else 0, 1 if b == 1 else 0, 1 if z == 0 else 0)

def sigF(J, D, ZR, M2, B1, Z0):
    """claim value of a cell from its signature classes only."""
    jpar = J if J <= 9 else (0 if J == 10 else 1)
    dpar = D if D <= 13 else (0 if D == 14 else 1)
    s = (dpar + jpar + 2) & 1
    if ZR == 99:
        return s
    if ZR == 0:
        return 2
    return (1 ^ s) if ZR < 0 else s

# ---------------------------------------------------------------- oracle children

def child_values(m, b, j, z):
    """child VALUES mirroring engine move/dedup semantics on X=(m,b,1^j)."""
    out = []
    # A: decrement m (always exists, m>=1)
    if m == 2 and b == 1:
        out.append(valA1(j + 2, z))            # all-ones (1^{j+2})@z
    elif m == 1 and b == 1:
        out.append(valA1(j + 1, z + 1))        # A=D: (1^{j+1})@(z+1)
    elif m == b:
        out.append(val1(b, b - 1, j, z))       # double-b parent: A=D one child
    elif m - 1 == b:
        out.append(val1(b, b, j, z))           # lands on double-b cell
    else:
        out.append(val1(m - 1, b, j, z))
    # D: decrement b (b>=2, b!=m)
    if b >= 2 and b != m:
        out.append(val1(m, b - 1, j, z))
    # B: remove a 1 (b==1 or j>=1)
    if b == 1 and j == 0:
        out.append(valS1(m, z + 1))            # single token (m,)@(z+1)
    elif b == 1 or j >= 1:
        out.append(val1(m, b, j - 1, z + 1))
    # C: flip (z>=1)
    if z >= 1:
        out.append(1 ^ val1(m, b, j, z - 1))
    return out

def step(m, b, j, z):
    return val1(m, b, j, z), mex(set(child_values(m, b, j, z)))

# ---------------------------------------------------------------- P0

def p0_engine_cross():
    BAD = 0
    t = 0
    for k in range(0, 21):
        for w in range(0, 31):
            R = 2 * k + w - 3
            if R < 0:
                continue
            t += 1
            if valA1(k, w) != H(R, tuple([1] * k), w):
                BAD += 1
                if BAD <= 10: print(f"P0 A1 BAD k={k} w={w}")
    print(f"P0 A1 engine cross: cells={t} BAD={BAD}")
    t = 0
    for m in range(1, 21):
        for w in range(0, 31):
            R = m + w - 2
            if R < 0:
                continue
            t += 1
            if valS1(m, w) != H(R, (m,), w):
                BAD += 1
                if BAD <= 10: print(f"P0 S1 BAD m={m} w={w}")
    print(f"P0 S1 engine cross: cells={t} BAD={BAD}")
    t = 0
    for R in range(0, 13):
        for w in range(0, 13):
            t += 1
            if H(R, (), w) != 0:
                BAD += 1
                if BAD <= 10: print(f"P0 empty BAD R={R} w={w}")
    print(f"P0 empty-family cross: cells={t} BAD={BAD}")
    for (k, w) in [(1, 1), (0, 3)]:
        if valA1(k, w) != 0:
            BAD += 1; print(f"P0 A1 R=0 base BAD k={k} w={w}")
    for (m, w) in [(1, 1), (2, 0)]:
        if valS1(m, w) != 0:
            BAD += 1; print(f"P0 S1 R=0 base BAD m={m} w={w}")
    print(f"P0 R=0 bases checked, BAD total={BAD}")
    return BAD

# ---------------------------------------------------------------- P1: A1 class proof

def p1_sliceA1():
    BAD = 0
    TOT = 0
    for k in range(0, 31):
        for w in range(0, 41):
            R = 2 * k + w - 3
            if R < 0:
                continue
            TOT += 1
            if R == 0:
                if valA1(k, w) != 0:
                    BAD += 1; print(f"P1 base BAD k={k} w={w}")
                continue
            opts = set()
            if k >= 1:
                opts.add(valA1(k - 1, w + 1))
            if w >= 1:
                opts.add(1 ^ valA1(k, w - 1))
            if mex(opts) != valA1(k, w):
                BAD += 1
                if BAD <= 10: print(f"P1 BAD k={k} w={w}: claim={valA1(k,w)} mex={mex(opts)}")
    print(f"P1 A1 window closure: cells={TOT} BAD={BAD}")

    # classes: kcls in {0, 1, >=2 even, >=2 odd}; wcls in {0,1,2,3,>=4}
    BAD2 = 0
    NW = 0
    for kcls in (0, 1, 2, 3):
        for wcls in (0, 1, 2, 3, 4):
            if kcls == 0:
                krep = [0]
            elif kcls == 1:
                krep = [1]
            elif kcls == 2:
                krep = [2, 4, 10, 20, 30]
            else:
                krep = [3, 5, 11, 21, 31]
            wrep = [wcls] if wcls <= 3 else [4, 5, 20, 40]
            cells = [(k, w) for k in krep for w in wrep if 2 * k + w - 3 >= 0]
            if not cells:
                continue
            NW += 1
            res = set()
            for (k, w) in cells:
                R = 2 * k + w - 3
                opts = set()
                if k >= 1:
                    opts.add(valA1(k - 1, w + 1))
                if w >= 1:
                    opts.add(1 ^ valA1(k, w - 1))
                got = 0 if R == 0 else mex(opts)
                res.add((valA1(k, w), got))
            if len(res) != 1:
                BAD2 += 1; print(f"P1 identity FAIL kcls={kcls} wcls={wcls}: {res}")
            else:
                c, g = res.pop()
                if c != g:
                    BAD2 += 1; print(f"P1 equation FAIL kcls={kcls} wcls={wcls}: claim={c} mex={g}")
    print(f"P1 A1 class coverage: combos={NW} BAD={BAD2}")
    return BAD + BAD2

# ---------------------------------------------------------------- P2: S1 class proof

def p2_sliceS1():
    BAD = 0
    TOT = 0
    for m in range(1, 31):
        for w in range(0, 41):
            R = m + w - 2
            if R < 0:
                continue
            TOT += 1
            if R == 0:
                if valS1(m, w) != 0:
                    BAD += 1; print(f"P2 base BAD m={m} w={w}")
                continue
            opts = set()
            if m >= 2:
                opts.add(valS1(m - 1, w))
            else:
                opts.add(0)  # empty family
            if w >= 1:
                opts.add(1 ^ valS1(m, w - 1))
            if mex(opts) != valS1(m, w):
                BAD += 1
                if BAD <= 10: print(f"P2 BAD m={m} w={w}: claim={valS1(m,w)} mex={mex(opts)}")
    print(f"P2 S1 window closure: cells={TOT} BAD={BAD}")

    # classes: mcls in {1,2,3,>=4 even, >=4 odd}; wcls in {0,1,2,3,>=4}
    BAD2 = 0
    NW = 0
    for mcls in (1, 2, 3, 4, 5):
        for wcls in (0, 1, 2, 3, 4):
            if mcls <= 3:
                mrep = [mcls]
            elif mcls == 4:
                mrep = [4, 6, 10, 20]
            else:
                mrep = [5, 7, 11, 21]
            wrep = [wcls] if wcls <= 3 else [4, 5, 20, 40]
            cells = [(m, w) for m in mrep for w in wrep if m + w - 2 >= 0]
            if not cells:
                continue
            NW += 1
            res = set()
            for (m, w) in cells:
                R = m + w - 2
                opts = set()
                if m >= 2:
                    opts.add(valS1(m - 1, w))
                else:
                    opts.add(0)
                if w >= 1:
                    opts.add(1 ^ valS1(m, w - 1))
                got = 0 if R == 0 else mex(opts)
                res.add((valS1(m, w), got))
            if len(res) != 1:
                BAD2 += 1; print(f"P2 identity FAIL mcls={mcls} wcls={wcls}: {res}")
            else:
                c, g = res.pop()
                if c != g:
                    BAD2 += 1; print(f"P2 equation FAIL mcls={mcls} wcls={wcls}: claim={c} mex={g}")
    print(f"P2 S1 class coverage: combos={NW} BAD={BAD2}")
    return BAD + BAD2

# ---------------------------------------------------------------- P3d helpers

def dcls_match(d, D):
    return dcls_of(d) == D

def dcands(j, D, ZR, Z0):
    """delta candidates DERIVED from the (j-free!) satisfiability relations.
    zrel = z + delta - 2 >= delta - 2 (z>=0); zrel exact in [-2..9] or FA >=10."""
    if ZR != 99:                          # exact zrel
        if Z0:                            # z=0 pins zrel = delta-2
            d = ZR + 2
            return [d] if d >= 0 and dcls_match(d, D) else []
        # z >= 1: zrel = ZR => z = ZR - delta + 2 >= 1 => delta <= ZR + 1
        out = []
        d = 0
        while d <= ZR + 1 and len(out) < 3:
            if dcls_match(d, D):
                out.append(d)
                if d + 14 <= ZR + 1:
                    out.append(d + 14)
            d += 1
        return out
    # FA: zrel >= 10
    if Z0:                                # z=0: zrel = delta-2 >= 10 => delta >= 12
        out = []
        d = 12
        while d < 60 and len(out) < 3:
            if dcls_match(d, D):
                out.append(d)
                out.append(d + 14)
            d += 1
        return [x for x in out if x >= 12 and dcls_match(x, D)][:3]
    # z >= 1: z = max(1, 12 - delta) gives zrel >= 10; any delta works
    out = []
    d = 0
    while d < 60 and len(out) < 3:
        if dcls_match(d, D):
            out.append(d)
            out.append(d + 14)
        d += 1
    return [x for x in out if dcls_match(x, D)][:3]

def class_reps(J, D, ZR, M2, B1, Z0):
    """representative cells of a signature class (multi reps in unbounded dims)."""
    jset = [J] if J <= 9 else ([10, 12, 20] if J == 10 else [11, 13, 21])
    reps = []
    for j in jset:
        for d in dcands(j, D, ZR, Z0):
            # (b, m) candidates
            cands = []
            if B1:
                # b=1, m=1+d; M2 iff m==2 iff d==1
                if M2:
                    if d == 1:
                        cands.append((1, 2))
                else:
                    if d != 1:
                        cands.append((1, 1 + d))
            else:
                if M2:
                    b = 2 - d
                    if b >= 2:
                        cands.append((b, 2))
                else:
                    for b in (2, 3, 5, 12):
                        m = b + d
                        if m >= 3:
                            cands.append((b, m))
            for (b, m) in cands:
                if m < b:
                    continue
                zstar = 2 - d
                if ZR == 99:              # FA: zrel >= 10
                    if Z0:
                        zc = [0]
                    else:
                        zc = [max(1, 12 - d), max(1, 12 - d) + 1, max(1, 12 - d) + 5]
                    for z in zc:
                        if z - zstar >= 10:
                            reps.append((m, b, j, z))
                else:
                    z = ZR + zstar
                    if z >= 0 and (z == 0) == (Z0 == 1):
                        reps.append((m, b, j, z))
    return reps

# ---------------------------------------------------------------- P3a/P3b/P3d

def p3_determination_and_coverage():
    BAD_det = 0
    BAD_eq = 0
    BAD_sigF = 0
    NW = 0
    SAT = 0
    UNSAT = 0
    for J in range(0, 12):
        for D in range(0, 16):
            for ZR in list(range(-2, 10)) + [99]:
                for M2 in (0, 1):
                    for B1 in (0, 1):
                        for Z0 in (0, 1):
                            NW += 1
                            reps = class_reps(J, D, ZR, M2, B1, Z0)
                            if not reps:
                                UNSAT += 1
                                continue
                            SAT += 1
                            res = set()
                            for (m, b, j, z) in reps:
                                if sig(m, b, j, z) != (J, D, ZR, M2, B1, Z0):
                                    BAD_det += 1
                                    print(f"P3a rep class MISMATCH {(m,b,j,z)}: {sig(m,b,j,z)} vs {(J,D,ZR,M2,B1,Z0)}")
                                    break
                                vals = tuple(child_values(m, b, j, z))
                                c, g = step(m, b, j, z)
                                res.add((vals, c, g))
                                if sigF(J, D, ZR, M2, B1, Z0) != c:
                                    BAD_sigF += 1
                                    if BAD_sigF <= 5:
                                        print(f"P3b sigF MISMATCH class={(J,D,ZR,M2,B1,Z0)} cell={(m,b,j,z)}")
                            if len(res) != 1:
                                BAD_det += 1
                                if BAD_det <= 10:
                                    print(f"P3a identity FAIL class={(J,D,ZR,M2,B1,Z0)}: {res}")
                            else:
                                vals, c, g = res.pop()
                                if c != g:
                                    BAD_eq += 1
                                    if BAD_eq <= 10:
                                        print(f"P3d equation FAIL class={(J,D,ZR,M2,B1,Z0)}: claim={c} mex={g}")
    print(f"P3a/P3b/P3d: classes={NW} satisfiable={SAT} unsatisfiable={UNSAT}")
    print(f"P3a determination BAD={BAD_det}  P3b sigF BAD={BAD_sigF}  P3d equation BAD={BAD_eq}")
    return BAD_det + BAD_sigF + BAD_eq

# ---------------------------------------------------------------- P3c

def p3c_window(b_hi, m_hi, j_hi, z_hi, label):
    BAD = 0
    TOT = 0
    classes = {}
    for b in range(1, b_hi + 1):
        for m in range(b, m_hi + 1):
            for j in range(0, j_hi + 1):
                for z in range(0, z_hi + 1):
                    TOT += 1
                    S = sig(m, b, j, z)
                    opts = frozenset(child_values(m, b, j, z))
                    c, g = step(m, b, j, z)
                    if c != g:
                        BAD += 1
                        if BAD <= 10:
                            print(f"P3c BAD {label} m={m} b={b} j={j} z={z}: claim={c} mex={g}")
                    if S in classes:
                        if classes[S] != opts:
                            BAD += 1
                            if BAD <= 10:
                                print(f"P3c opts identity FAIL {label} class={S} at {(m,b,j,z)}")
                    else:
                        classes[S] = opts
    print(f"P3c window {label}: cells={TOT} classes={len(classes)} BAD={BAD}")
    return BAD

# ---------------------------------------------------------------- P3e

def p3e_base():
    BAD = 0
    c, g = step(1, 1, 0, 0)
    if not (c == g == 1):
        BAD += 1; print(f"P3e R=1 base FAIL: claim={c} mex={g}")
    if valA1(1, 1) != 0 or valS1(1, 1) != 0 or valS1(2, 0) != 0:
        BAD += 1; print("P3e R=0 slice child nonzero")
    print(f"P3e bases BAD={BAD}")
    return BAD

# ---------------------------------------------------------------- main

def main():
    print("=== x3: independent proof of K3688 (c=j-1 master theorem) ===")
    total = 0
    total += p0_engine_cross()
    total += p1_sliceA1()
    total += p2_sliceS1()
    total += p3_determination_and_coverage()
    total += p3c_window(12, 30, 11, 30, "W1 b<=12 m<=30 j<=11 z<=30")
    total += p3c_window(6, 60, 15, 40, "W2 b<=6 m<=60 j<=15 z<=40")
    total += p3e_base()
    print(f"TOTAL BAD={total}")
    print("X3 ALL PASS" if total == 0 else "X3 FAIL")

if __name__ == "__main__":
    main()
