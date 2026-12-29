#!/usr/bin/env python3
"""x3_prove_cm2.py - INDEPENDENT proof of the K3689 (c=j-2) master theorem,
with a DIFFERENT proof shape from the authors' kit:

  authors (cm2-theorem-1945z): induction on b with the b=1 base = CK3 (K3683)
    + b-independent case tables (j>=2 / j=1 / j=0-m>=b+5 / j=0 small-m finite
    check / row m=b) + exception propagation through D children.
  this kit (x3): R STRONG INDUCTION + finite SIGNATURE CLASS SYSTEM
    (clamped j / delta / zrel classes with parity splits in the deep tail)
    + per-class determination of every child value + window saturation
    + CONSTRUCTIVE signature-space coverage (every satisfiable signature
    gets witnesses - small + scaled reps; unsatisfiable ones are shown so
    by the parametrization).  No b-induction, no case tables, no CK3 base.

Pieces:
  P0  engine cross of the two NEW slice laws + empty-family lemma + R=0 bases.
  P1  slice A2 (all-ones, R=2k+w-4) class proof: window closure + coverage.
  P2  slice S2 (single token, R=m+w-3) class proof: window closure + coverage.
  P3a determination: child values are parent-class determined - verified over
      the full class space with multi reps in every unbounded dimension
      (j, delta, b, z far classes).
  P3b claim-from-classes consistency (sigF == val2) over window + witnesses.
  P3c window saturation: per-signature opts identity + mex == claim on an
      expanding window.
  P3d constructive coverage of the full signature space; step equation
      verified at every witness; identity across reps.
  P3e base: R=0 (slices) and the unique R=1 cell (2,1,0,0).
  INDUCTION: R strong induction then closes the theorem universally: children
      of an in-domain cell at R-1 are in-domain same-line cells, slice cells,
      or the empty family (value 0, lemma E).

Oracle: my own re-implementation of the claim from the K3689 statement only.
Domain: b>=1, m>=max(b,2), j>=0, z>=0 (m=b double-b included; m=1 excluded).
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

def val2(m, b, j, z):
    """K3689 claim from the statement: family (m,b,1^j), line c=j-2."""
    if j == 0 and z == 0 and m - b in (1, 2, 3):
        return (1, 0, 2)[m - b - 1]
    d = m - b
    zstar = (d - 1) if j == 0 else (d + 1 - 2 * j)
    s = (m + j + 2 - b) & 1
    if z == zstar:
        return 2
    return (1 ^ s) if z < zstar else s

def valA2(k, w):
    """all-ones slice (1^k)@w, R=2k+w-4 (A-child of (2,1,j) on c=j-2)."""
    if k == 0:
        return 0
    if k == 1:
        if w == 3: return 2
        return (1 ^ 1) if w < 3 else 1   # sandwich(w; 3, 1)
    if k == 2:
        return 2 if w == 1 else 0
    if k == 3:
        if w == 1: return 2
        return (1 ^ 1) if w < 1 else 1   # sandwich(w; 1, 1)
    return k % 2

def valS2(m, w):
    """single-token slice (m,)@w, R=m+w-3 (B-child of (m,1,0) on c=j-2)."""
    if m == 1:
        if w == 3: return 2
        return 0 if w < 3 else 1         # sandwich(w; 3, 1)
    if m == 2:
        return 2 if w == 2 else 0
    if m == 3:
        if w in (1, 3): return 2
        if w >= 4: return 1
        return 0
    s = m & 1
    if w == m: return 2
    return (1 ^ s) if w < m else s

def zstar2(m, b, j):
    d = m - b
    return (d - 1) if j == 0 else (d + 1 - 2 * j)

# ---------------------------------------------------------------- signature system

def jcls_of(j):
    return j if j <= 9 else (10 if (j & 1) == 0 else 11)

def dcls_of(d):
    return d if d <= 13 else (14 if (d & 1) == 0 else 15)

def zrelcls_of(r):
    if -12 <= r <= 9:
        return r
    return -13 if r < -12 else 99

def sig(m, b, j, z):
    zrel = z - zstar2(m, b, j)
    return (jcls_of(j), dcls_of(m - b), zrelcls_of(zrel),
            1 if m == 2 else 0, 1 if b == 1 else 0, 1 if z == 0 else 0)

def sigF(J, D, ZR, M2, B1, Z0):
    """claim value of a cell from its signature classes only."""
    if J == 0 and Z0 and D in (1, 2, 3):
        return (1, 0, 2)[D - 1]
    jpar = J if J <= 9 else (0 if J == 10 else 1)
    dpar = D if D <= 13 else (0 if D == 14 else 1)
    s = (dpar + jpar + 2) & 1
    if ZR == -13:
        return 1 ^ s
    if ZR == 99:
        return s
    if ZR == 0:
        return 2
    return (1 ^ s) if ZR < 0 else s

# ---------------------------------------------------------------- oracle children

def child_values(m, b, j, z):
    """child VALUES mirroring engine move/dedup semantics on X=(m,b,1^j)."""
    out = []
    # A: decrement m (always exists, m>=2)
    if m == 2 and b == 1:
        out.append(valA2(j + 2, z))            # all-ones (1^{j+2})@z
    elif m == b:
        out.append(val2(b, b - 1, j, z))      # double-b parent: A=D one child
    elif m - 1 == b:
        out.append(val2(b, b, j, z))          # lands on double-b cell
    else:
        out.append(val2(m - 1, b, j, z))
    # D: decrement b (b>=2, b!=m)
    if b >= 2 and b != m:
        out.append(val2(m, b - 1, j, z))
    # B: remove a 1 (b==1 or j>=1)
    if b == 1 and j == 0:
        out.append(valS2(m, z + 1))           # single token (m,)@(z+1)
    elif b == 1 or j >= 1:
        out.append(val2(m, b, j - 1, z + 1))
    # C: flip (z>=1)
    if z >= 1:
        out.append(1 ^ val2(m, b, j, z - 1))
    return out

def step(m, b, j, z):
    """(claim, mex-of-children) for one cell."""
    return val2(m, b, j, z), mex(set(child_values(m, b, j, z)))

# ---------------------------------------------------------------- P0: engine cross

def p0_engine_cross():
    BAD = 0
    # A2 vs engine
    t = 0
    for k in range(0, 21):
        for w in range(0, 31):
            R = 2 * k + w - 4
            if R < 0:
                continue
            t += 1
            if valA2(k, w) != H(R, tuple([1] * k), w):
                BAD += 1
                if BAD <= 10: print(f"P0 A2 BAD k={k} w={w}")
    print(f"P0 A2 engine cross: cells={t} BAD={BAD}")
    # S2 vs engine
    t = 0
    for m in range(1, 21):
        for w in range(0, 31):
            R = m + w - 3
            if R < 0:
                continue
            t += 1
            if valS2(m, w) != H(R, (m,), w):
                BAD += 1
                if BAD <= 10: print(f"P0 S2 BAD m={m} w={w}")
    print(f"P0 S2 engine cross: cells={t} BAD={BAD}")
    # empty family lemma E(R,(),w)=0
    t = 0
    for R in range(0, 13):
        for w in range(0, 13):
            t += 1
            if H(R, (), w) != 0:
                BAD += 1
                if BAD <= 10: print(f"P0 empty BAD R={R} w={w}")
    print(f"P0 empty-family cross: cells={t} BAD={BAD}")
    # R=0 slice bases
    for (k, w) in [(2, 0), (1, 2), (0, 4)]:
        if valA2(k, w) != 0:
            BAD += 1; print(f"P0 A2 R=0 base BAD k={k} w={w}")
    for (m, w) in [(1, 2), (2, 1), (3, 0)]:
        if valS2(m, w) != 0:
            BAD += 1; print(f"P0 S2 R=0 base BAD m={m} w={w}")
    print(f"P0 R=0 bases checked, BAD total={BAD}")
    return BAD

# ---------------------------------------------------------------- P1: A2 class proof

def p1_sliceA2():
    BAD = 0
    TOT = 0
    for k in range(0, 31):
        for w in range(0, 41):
            R = 2 * k + w - 4
            if R < 0:
                continue
            TOT += 1
            if R == 0:
                if valA2(k, w) != 0:
                    BAD += 1; print(f"P1 base BAD k={k} w={w}")
                continue
            opts = set()
            if k >= 1:
                opts.add(valA2(k - 1, w + 1))
            if w >= 1:
                opts.add(1 ^ valA2(k, w - 1))
            if mex(opts) != valA2(k, w):
                BAD += 1
                if BAD <= 10: print(f"P1 BAD k={k} w={w}: claim={valA2(k,w)} mex={mex(opts)}")
    print(f"P1 A2 window closure: cells={TOT} BAD={BAD}")

    # class coverage: kcls in 0..12 exact, 13=even>=13... use 13e/13o; wcls 0..5, 6+
    BAD2 = 0
    NW = 0
    for kcls in range(0, 13):
        for kpar in (0, 1):
            for wcls in range(0, 7):
                if kcls <= 12:
                    krep = [kcls] if kcls % 2 == kpar else []
                else:
                    krep = []
                for k in krep:
                    wrep = [wcls] if wcls <= 5 else [6, 7, 20, 40]
                    cells = []
                    for w in wrep:
                        if 2 * k + w - 4 >= 0:
                            cells.append((k, w))
                    if not cells:
                        continue
                    NW += 1
                    res = set()
                    for (k, w) in cells:
                        R = 2 * k + w - 4
                        opts = set()
                        if k >= 1:
                            opts.add(valA2(k - 1, w + 1))
                        if w >= 1:
                            opts.add(1 ^ valA2(k, w - 1))
                        got = 0 if R == 0 else mex(opts)
                        res.add((valA2(k, w), got))
                    if len(res) != 1:
                        BAD2 += 1; print(f"P1 identity FAIL k={k} wcls={wcls}: {res}")
                    else:
                        c, g = res.pop()
                        if c != g:
                            BAD2 += 1; print(f"P1 equation FAIL k={k} wcls={wcls}: claim={c} mex={g}")
    # deep k classes (k>=13, parity only)
    for kpar in (0, 1):
        for wcls in range(0, 7):
            krep = [13 + kpar, 15 + kpar, 20, 30] if kpar == (13 % 2) else [14, 16, 21, 31]
            krep = [k for k in krep if k % 2 == kpar]
            wrep = [wcls] if wcls <= 5 else [6, 7, 20, 40]
            cells = [(k, w) for k in krep for w in wrep if 2 * k + w - 4 >= 0]
            if not cells:
                continue
            NW += 1
            res = set()
            for (k, w) in cells:
                opts = set()
                if k >= 1:
                    opts.add(valA2(k - 1, w + 1))
                if w >= 1:
                    opts.add(1 ^ valA2(k, w - 1))
                res.add((valA2(k, w), mex(opts)))
            if len(res) != 1:
                BAD2 += 1; print(f"P1 deep identity FAIL kpar={kpar} wcls={wcls}: {res}")
            else:
                c, g = res.pop()
                if c != g:
                    BAD2 += 1; print(f"P1 deep equation FAIL kpar={kpar} wcls={wcls}: claim={c} mex={g}")
    print(f"P1 A2 class coverage: combos={NW} BAD={BAD2}")
    return BAD + BAD2

# ---------------------------------------------------------------- P2: S2 class proof

def p2_sliceS2():
    BAD = 0
    TOT = 0
    for m in range(1, 31):
        for w in range(0, 41):
            R = m + w - 3
            if R < 0:
                continue
            TOT += 1
            if R == 0:
                if valS2(m, w) != 0:
                    BAD += 1; print(f"P2 base BAD m={m} w={w}")
                continue
            opts = set()
            if m >= 2:
                opts.add(valS2(m - 1, w))
            else:
                opts.add(0)  # empty family
            if w >= 1:
                opts.add(1 ^ valS2(m, w - 1))
            if mex(opts) != valS2(m, w):
                BAD += 1
                if BAD <= 10: print(f"P2 BAD m={m} w={w}: claim={valS2(m,w)} mex={mex(opts)}")
    print(f"P2 S2 window closure: cells={TOT} BAD={BAD}")

    # class coverage: mcls in {1,2,3,4, 5e(>=5 even), 5o(>=5 odd)};
    # srelcls = clamp(w-m, [-3,3]) + FB(<=-4) + FA(>=4); w0 flag.
    BAD2 = 0
    NW = 0
    def s2_reps(mcls, srelcls, w0):
        reps = []
        if mcls <= 4:
            mset = [mcls]
        else:
            mset = [5, 6, 9, 20] if mcls == 5 else [5, 7, 10, 21]
            mset = [m for m in mset if m % 2 == (0 if mcls == 5 else 1)]
        for m in mset:
            if srelcls in (-4, 99):  # FB / FA
                lo = -8 if srelcls == -4 else 4
                sset = [lo, lo - 1, lo - 5, -m if srelcls == -4 else m + 4]
                for srel in sset:
                    if srelcls == -4 and srel > -4:
                        continue
                    if srelcls == 99 and srel < 4:
                        continue
                    w = srel + m
                    if w < 0 or m + w - 3 < 0:
                        continue
                    if (w == 0) != (w0 == 1):
                        continue
                    reps.append((m, w))
            else:
                w = srelcls + m
                if w < 0 or m + w - 3 < 0:
                    continue
                if (w == 0) != (w0 == 1):
                    continue
                reps.append((m, w))
        return reps

    for mcls in range(1, 7):
        for srelcls in [-4, -3, -2, -1, 0, 1, 2, 3, 99]:
            for w0 in (0, 1):
                reps = s2_reps(mcls, srelcls, w0)
                if not reps:
                    continue  # unsatisfiable combo
                NW += 1
                res = set()
                for (m, w) in reps:
                    R = m + w - 3
                    opts = set()
                    if m >= 2:
                        opts.add(valS2(m - 1, w))
                    else:
                        opts.add(0)
                    if w >= 1:
                        opts.add(1 ^ valS2(m, w - 1))
                    got = 0 if R == 0 else mex(opts)
                    res.add((valS2(m, w), got))
                if len(res) != 1:
                    BAD2 += 1; print(f"P2 identity FAIL mcls={mcls} srel={srelcls} w0={w0}: {res}")
                else:
                    c, g = res.pop()
                    if c != g:
                        BAD2 += 1; print(f"P2 equation FAIL mcls={mcls} srel={srelcls} w0={w0}: claim={c} mex={g}")
    print(f"P2 S2 class coverage: combos={NW} BAD={BAD2}")
    return BAD + BAD2

# ---------------------------------------------------------------- P3d helpers: witnesses

def dcls_match(d, D):
    return dcls_of(d) == D

def dcands(j, D, ZR, Z0):
    """delta candidates for a (j, D, ZR, Z0) slice of the class, DERIVED from
    the satisfiability relations (complete: pinned cases exact, inequality
    cases get the minimal valid d plus scaled reps)."""
    if ZR not in (-13, 99):           # exact zrel
        if Z0:                        # z=0 pins zstar = -ZR
            if j == 0:
                d = 1 - ZR
            else:
                d = 2 * j - 1 - ZR
            return [d] if d >= 0 and dcls_match(d, D) else []
        # z >= 1: zstar >= 1 - ZR
        if j == 0:
            bound = 2 - ZR
        else:
            bound = 2 * j - ZR
        out = []
        d = max(0, bound)
        while d < bound + 40 and len(out) < 3:
            if dcls_match(d, D):
                out.append(d)
                out.append(d + 14)   # scaled rep (same parity class if >=14)
            d += 1
        return [x for x in out if x >= max(0, bound) and dcls_match(x, D)]
    if ZR == -13:                     # FB: zrel <= -13
        if Z0:                        # z=0: zstar >= 13
            bound = 14 if j == 0 else 13 + 2 * j
        else:                        # z in [1, zstar-13]: zstar >= 14
            bound = 15 if j == 0 else 14 + 2 * j
        out = []
        d = max(0, bound)
        while d < bound + 40 and len(out) < 3:
            if dcls_match(d, D):
                out.append(d)
                out.append(d + 14)
            d += 1
        return [x for x in out if x >= max(0, bound) and dcls_match(x, D)]
    # FA: zrel >= 10
    if Z0:                            # z=0: zstar <= -10 (j>=1 only)
        if j == 0:
            return []
        hi = 2 * j - 11               # zstar = d+1-2j <= -10
        out = []
        d = 0
        while d <= hi and len(out) < 3:
            if dcls_match(d, D):
                out.append(d)
            d += 1
        return out
    # z >= 1: always satisfiable (z large)
    out = []
    d = 0
    while d < 60 and len(out) < 3:
        if dcls_match(d, D):
            out.append(d)
            out.append(d + 14)
        d += 1
    return [x for x in out if dcls_match(x, D)][:3]

def class_reps(J, D, ZR, M2, B1, Z0):
    """representative cells of a signature class (multi reps in unbounded dims).
    Complete: the d-candidates are derived from the (j, ZR, Z0) relations, the
    b-dimension gets 4 reps, far z classes get several z values."""
    jset = [J] if J <= 9 else ([10, 12, 20] if J == 10 else [11, 13, 21])
    reps = []
    for j in jset:
        for d in dcands(j, D, ZR, Z0):
            zstar = (d - 1) if j == 0 else (d + 1 - 2 * j)
            # (b, m) candidates
            cands = []
            if B1:
                if M2:
                    if d == 1:
                        cands.append((1, 2))
                else:
                    if d >= 2:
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
                if m < max(b, 2):
                    continue
                if ZR == -13:          # FB: zrel <= -13
                    if Z0:
                        zc = [0]
                    else:
                        zc = [z for z in (1, 2, 3, zstar - 13) if 1 <= z <= zstar - 13]
                    for z in zc:
                        if z - zstar <= -13:
                            reps.append((m, b, j, z))
                elif ZR == 99:          # FA: zrel >= 10
                    if Z0:
                        zc = [0]
                    else:
                        zc = [z for z in (max(1, zstar + 10), zstar + 11, zstar + 15) if z >= 1]
                    for z in zc:
                        if z - zstar >= 10:
                            reps.append((m, b, j, z))
                else:                   # exact zrel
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
            for ZR in [-13] + list(range(-12, 10)) + [99]:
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
                                # sanity: class must match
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
                                        print(f"P3b sigF MISMATCH class={(J,D,ZR,M2,B1,Z0)} cell={(m,b,j,z)} sigF={sigF(J,D,ZR,M2,B1,Z0)} claim={c}")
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

# ---------------------------------------------------------------- P3c: window saturation

def p3c_window(b_hi, m_hi, j_hi, z_hi, label):
    BAD = 0
    TOT = 0
    classes = {}
    for b in range(1, b_hi + 1):
        for m in range(max(b, 2), m_hi + 1):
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
                                print(f"P3c opts identity FAIL {label} class={S}: {classes[S]} vs {opts} at {(m,b,j,z)}")
                    else:
                        classes[S] = opts
    print(f"P3c window {label}: cells={TOT} classes={len(classes)} BAD={BAD}")
    return BAD

# ---------------------------------------------------------------- P3e: bases

def p3e_base():
    BAD = 0
    # unique R=1 cm2 cell (2,1,0,0)
    c, g = step(2, 1, 0, 0)
    if not (c == g == 1):
        BAD += 1; print(f"P3e R=1 base FAIL: claim={c} mex={g}")
    # children of (2,1,0,0) are R=0 slices with claim 0
    if valA2(2, 0) != 0 or valS2(2, 1) != 0:
        BAD += 1; print("P3e R=0 slice child nonzero")
    print(f"P3e bases BAD={BAD}")
    return BAD

# ---------------------------------------------------------------- main

def main():
    print("=== x3: independent proof of K3689 (c=j-2 master theorem) ===")
    total = 0
    total += p0_engine_cross()
    total += p1_sliceA2()
    total += p2_sliceS2()
    total += p3_determination_and_coverage()
    total += p3c_window(12, 30, 11, 30, "W1 b<=12 m<=30 j<=11 z<=30")
    total += p3c_window(6, 60, 15, 40, "W2 b<=6 m<=60 j<=15 z<=40")
    total += p3e_base()
    print(f"TOTAL BAD={total}")
    print("X3 ALL PASS" if total == 0 else "X3 FAIL")

if __name__ == "__main__":
    main()
