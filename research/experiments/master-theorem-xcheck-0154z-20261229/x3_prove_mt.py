#!/usr/bin/env python3
"""x3_prove_mt.py - INDEPENDENT proof of the K3687 (c=j) master theorem,
with a DIFFERENT proof shape from the authors' kit:

  authors (master-theorem-1915z): single induction on b (b=1 base = BMK K3684,
    an EXTERNAL theorem) + b-independent case table + Lemma Rm=b + Lemma Rj=0.
  this kit (x3): R STRONG INDUCTION + finite SIGNATURE CLASS SYSTEM
    + per-class determination of every child value + window saturation
    + CONSTRUCTIVE signature-space coverage.  No b-induction, no case tables,
    no BMK base.  Self-contained: the only external facts are the engine
    recursion itself and the trivial empty-family lemma E=0.

Structural discovery (differs from the authors' narrative): the engine's
1-removal move increments z, so the B-child of EVERY cell (incl. the m=b=1
all-ones row) lands back IN the F-grid: F(m,b,j-1,z+1).  The ONLY out-of-grid
children are the B-children of b=1, j=0 cells (family (m,1) -> single token),
which form the single boundary slice S0(m,w) = sandwich(w; m, m mod 2).

Pieces:
  P0  engine cross of the S0 slice + empty-family lemma + R=0 base.
  P2  slice S0 (single token (m,)@w, R=m+w-1) class proof.
  P3a determination: child values are parent-class determined (multi reps).
  P3b claim-from-classes consistency (sigF == val) at every witness.
  P3c window saturation: per-signature opts identity + mex == claim.
  P3d constructive coverage of the full signature space.
  P3e base: the unique R=2 cell (1,1,0,0) (grid has no R<=1 cells).

Oracle: my own re-implementation of the claim from the K3687 statement only.
Domain: b>=1, m>=b (m=b double-b; m=b=1 all-ones row), j>=0, z>=0.
Claim: F_b(m,j,z) := H(m+b+2j+z, (m,b,1^j), z)
       = sandwich(z; m-b-1-2j, (m+j+b) mod 2), ZERO exceptions.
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

def val(m, b, j, z):
    """K3687 claim from the statement: family (m,b,1^j), line c=j."""
    zstar = m - b - 1 - 2 * j
    s = (m + j + b) & 1
    if z == zstar:
        return 2
    return (1 ^ s) if z < zstar else s

def valS0(m, w):
    """single-token slice (m,)@w, R=m+w-1 (B-child of (m,1,0) cells)."""
    s = m & 1
    if w == m:
        return 2
    return (1 ^ s) if w < m else s

# ---------------------------------------------------------------- signature system

def jcls_of(j):
    return j if j <= 9 else (10 if (j & 1) == 0 else 11)

def dcls_of(d):
    return d if d <= 13 else (14 if (d & 1) == 0 else 15)

def zrelcls_of(r):
    if -12 <= r <= 9:
        return r
    return 98 if r <= -13 else 99   # FB (<=-13), FA (>=10)

def sig(m, b, j, z):
    d = m - b
    zrel = z - (d - 1 - 2 * j)
    return (jcls_of(j), dcls_of(d), zrelcls_of(zrel),
            1 if b == 1 else 0, 1 if z == 0 else 0)

def sigF(J, D, ZR, B1, Z0):
    """claim value of a cell from its signature classes only."""
    jpar = J if J <= 9 else (0 if J == 10 else 1)
    dpar = D if D <= 13 else (0 if D == 14 else 1)
    s = (jpar + dpar) & 1
    if ZR == 0:
        return 2
    return (1 ^ s) if (ZR < 0 or ZR == 98) else s

# ---------------------------------------------------------------- oracle children

def child_values(m, b, j, z):
    """child VALUES mirroring engine move/dedup semantics on X=(m,b,1^j).
    engine moves: x>=2 -> x-1 (z same); x==1 -> removal (z+1); flip z>=1 (z-1).
    dedup: equal parts give one move."""
    out = []
    # A: decrement m (m>=2); m==b>=2: A and D coincide (single child)
    if m == b:
        if b >= 2:
            out.append(val(b, b - 1, j, z))
    else:
        out.append(val(m - 1, b, j, z))
    # D: decrement b (b>=2, b!=m)
    if b >= 2 and m != b:
        out.append(val(m, b - 1, j, z))
    # B: 1-removal (z+1): exists iff j>=1 or b==1
    if j >= 1:
        out.append(val(m, b, j - 1, z + 1))
    elif b == 1:
        out.append(valS0(m, z + 1))   # family (m,1) -> (m,)@(z+1)
    # C: flip (z>=1)
    if z >= 1:
        out.append(1 ^ val(m, b, j, z - 1))
    return out

def step(m, b, j, z):
    return val(m, b, j, z), mex(set(child_values(m, b, j, z)))

# ---------------------------------------------------------------- P0

def p0_engine_cross():
    BAD = 0
    t = 0
    for m in range(1, 21):
        for w in range(0, 31):
            t += 1
            if valS0(m, w) != H(m + w - 1, (m,), w):
                BAD += 1
                if BAD <= 10: print(f"P0 S0 BAD m={m} w={w}")
    print(f"P0 S0 engine cross: cells={t} BAD={BAD}")
    t = 0
    for R in range(0, 13):
        for w in range(0, 13):
            t += 1
            if H(R, (), w) != 0:
                BAD += 1
                if BAD <= 10: print(f"P0 empty BAD R={R} w={w}")
    print(f"P0 empty-family cross: cells={t} BAD={BAD}")
    if valS0(1, 0) != 0:
        BAD += 1; print("P0 S0 R=0 base BAD")
    print(f"P0 bases checked, BAD total={BAD}")
    return BAD

# ---------------------------------------------------------------- P2: S0 class proof

def s0_children(m, w):
    """child values of S0(m,w); R=m+w-1."""
    out = []
    if m >= 2:
        out.append(valS0(m - 1, w))
    else:
        out.append(0)  # removal -> empty family
    if w >= 1:
        out.append(1 ^ valS0(m, w - 1))
    return out

def p2_sliceS0():
    BAD = 0
    TOT = 0
    for m in range(1, 31):
        for w in range(0, 41):
            R = m + w - 1
            TOT += 1
            if R == 0:
                if valS0(m, w) != 0:
                    BAD += 1; print(f"P2 base BAD m={m} w={w}")
                continue
            if mex(set(s0_children(m, w))) != valS0(m, w):
                BAD += 1
                if BAD <= 10: print(f"P2 BAD m={m} w={w}: claim={valS0(m,w)} mex={mex(set(s0_children(m,w)))}")
    print(f"P2 S0 window closure: cells={TOT} BAD={BAD}")

    # classes: mcls in {1,2,3,>=4 even,>=4 odd}; srelcls = clamp(w-m,-12..9)+FB+FA
    BAD2 = 0
    NW = 0
    for mcls in (1, 2, 3, 4, 5):
        if mcls <= 3:
            mrep = [mcls]
        elif mcls == 4:
            mrep = [4, 6, 10, 20]
        else:
            mrep = [5, 7, 11, 21]
        for srel in list(range(-12, 10)) + [98, 99]:
            if srel == 98:
                cells = [(m, w) for m in mrep for w in (0, 3, 7) if w - m <= -13]
            elif srel == 99:
                cells = [(m, m + 10) for m in mrep] + [(mrep[0], mrep[0] + 15), (mrep[0], mrep[0] + 40)]
            else:
                cells = [(m, m + srel) for m in mrep if m + srel >= 0]
            # dedup
            cells = sorted(set(cells))
            if not cells:
                continue
            NW += 1
            res = set()
            for (m, w) in cells:
                R = m + w - 1
                got = 0 if R == 0 else mex(set(s0_children(m, w)))
                res.add((valS0(m, w), got))
            if len(res) != 1:
                BAD2 += 1; print(f"P2 identity FAIL mcls={mcls} srel={srel}: {res}")
            else:
                c, g = res.pop()
                if c != g:
                    BAD2 += 1; print(f"P2 equation FAIL mcls={mcls} srel={srel}: claim={c} mex={g}")
    print(f"P2 S0 class coverage: combos={NW} BAD={BAD2}")
    return BAD + BAD2

# ---------------------------------------------------------------- P3d helpers

def zcand(d, j, ZR, Z0):
    """z candidates for given (delta, j, target zrel class, z0 flag)."""
    zstar = d - 1 - 2 * j
    out = []
    if ZR == 99:      # FA: zrel >= 10
        if Z0:
            if 1 + 2 * j - d >= 10:
                out.append(0)
        else:
            z = max(10, 2 + 2 * j - d) + zstar
            if z >= 1:
                out += [z, z + 5]
    elif ZR == 98:    # FB: zrel <= -13
        if Z0:
            if 1 + 2 * j - d <= -13:
                out.append(0)
        else:
            if 2 + 2 * j - d <= -13:
                out.append(1)
    else:             # exact zrel
        z = ZR + zstar
        if Z0 and z == 0:
            out.append(0)
        if (not Z0) and z >= 1:
            out.append(z)
    return out

def dcands(j, D, ZR, Z0):
    """(delta, z) candidates with dcls_of(delta)==D, derived from the
    satisfiability relations zrel = z-(delta-1-2j), z>=0, z0 flag."""
    out = []
    def try_d(d):
        if d < 0 or dcls_of(d) != D:
            return
        for z in zcand(d, j, ZR, Z0):
            if z >= 0 and (z == 0) == (Z0 == 1) and zrelcls_of(z - (d - 1 - 2 * j)) == ZR:
                out.append((d, z))
    if D <= 13:
        try_d(D)
    else:
        p = D - 14
        if ZR not in (98, 99) and Z0:
            try_d(1 + 2 * j - ZR)     # pinned: z=0 fixes delta
        lo = 0
        if ZR not in (98, 99) and not Z0:
            lo = 2 * j + 2 - ZR       # z>=1 lower bound on delta
        if ZR == 98:
            lo = 2 * j + (14 if Z0 else 15)
        base = max(14, lo)
        if (base - p) % 2:
            base += 1
        d = base
        while d < base + 60:
            try_d(d)
            d += 14
        for d in (14 + p, 16 + p, 28 + p, 30 + p, 42 + p, 44 + p):
            try_d(d)
    return out

def class_reps(J, D, ZR, B1, Z0):
    """representative cells of a signature class (multi reps in unbounded dims)."""
    jset = [J] if J <= 9 else ([10, 12, 14, 16, 20, 30] if J == 10 else [11, 13, 15, 17, 21, 31])
    reps = []
    for j in jset:
        for (d, z) in dcands(j, D, ZR, Z0):
            cands = []
            if B1:
                cands.append((1, 1 + d))
            else:
                for b in (2, 3, 5, 12):
                    cands.append((b, b + d))
            for (b, m) in cands:
                if m < b:
                    continue
                reps.append((m, b, j, z))
    # self-filter: keep only reps whose sig is exactly the target class
    target = (J, D, ZR, B1, Z0)
    return [r for r in reps if sig(*r) == target]

# ---------------------------------------------------------------- P3a/P3b/P3d

def p3_determination_and_coverage():
    BAD_det = 0
    BAD_eq = 0
    BAD_sigF = 0
    NW = 0
    SAT = 0
    UNSAT = 0
    WIT = 0
    for J in range(0, 12):
        for D in range(0, 16):
            for ZR in list(range(-12, 10)) + [98, 99]:
                for B1 in (0, 1):
                    for Z0 in (0, 1):
                        NW += 1
                        reps = class_reps(J, D, ZR, B1, Z0)
                        if not reps:
                            UNSAT += 1
                            continue
                        SAT += 1
                        WIT += len(reps)
                        res = set()
                        for (m, b, j, z) in reps:
                            vals = tuple(child_values(m, b, j, z))
                            c, g = step(m, b, j, z)
                            res.add((vals, c, g))
                            if sigF(J, D, ZR, B1, Z0) != c:
                                BAD_sigF += 1
                                if BAD_sigF <= 5:
                                    print(f"P3b sigF MISMATCH class={(J,D,ZR,B1,Z0)} cell={(m,b,j,z)}")
                        if len(res) != 1:
                            BAD_det += 1
                            if BAD_det <= 10:
                                print(f"P3a identity FAIL class={(J,D,ZR,B1,Z0)}: {res}")
                        else:
                            vals, c, g = res.pop()
                            if c != g:
                                BAD_eq += 1
                                if BAD_eq <= 10:
                                    print(f"P3d equation FAIL class={(J,D,ZR,B1,Z0)}: claim={c} mex={g}")
    print(f"P3a/P3b/P3d: classes={NW} satisfiable={SAT} unsatisfiable={UNSAT} witnesses={WIT}")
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
    return BAD, set(classes.keys())

# ---------------------------------------------------------------- P3e

def p3e_base():
    BAD = 0
    c, g = step(1, 1, 0, 0)
    if not (c == g == 0):
        BAD += 1; print(f"P3e R=2 base FAIL: claim={c} mex={g}")
    if valS0(1, 0) != 0:
        BAD += 1; print("P3e S0 R=0 base nonzero")
    print(f"P3e bases BAD={BAD}")
    return BAD

# ---------------------------------------------------------------- main

def main():
    print("=== x3: independent proof of K3687 (c=j master theorem) ===")
    total = 0
    total += p0_engine_cross()
    total += p2_sliceS0()
    total += p3_determination_and_coverage()
    bad1, cls1 = p3c_window(12, 30, 11, 30, "W1 b<=12 m<=30 j<=11 z<=30")
    bad2, cls2 = p3c_window(6, 60, 15, 40, "W2 b<=6 m<=60 j<=15 z<=40")
    total += bad1 + bad2
    total += p3e_base()
    print(f"TOTAL BAD={total}")
    print("X3 ALL PASS" if total == 0 else "X3 FAIL")
    return total

if __name__ == "__main__":
    main()
