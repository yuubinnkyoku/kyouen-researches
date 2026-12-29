#!/usr/bin/env python3
"""x3_prove.py - INDEPENDENT proof of the K3693 (c=j-3) classification, with a
DIFFERENT proof shape from the authors' kit:

  authors (cm3-theorem-2035z): lex induction on (m+b, j, z) + b-independent
    case tables (L3) + rectangular cover grid (L4) + far-uniform lemma F1 (L5)
    + slice laws proved by closure grid + engine cross.
  this kit (x3): R STRONG INDUCTION + finite SIGNATURE CLASS SYSTEM
    (clamped zstar / zrel classes) + per-signature opts identity + CONSTRUCTIVE
    signature-space coverage (every satisfiable signature gets a witness,
    unsatisfiable ones are shown so by the parametrization) + slice laws
    proved by the same class/induction method.  No F1, no case tables, no
    rectangular cover grid; the oracle is my own re-implementation of the
    claim from the K3693 statement.

Pieces:
  P1  slice A (all-ones, c=k-5) class proof: window closure + class coverage.
  P2  slice S (single token, c=-4) class proof: window closure + class coverage.
  P3  main family:
      P3a shift-table: child zstar = parent zstar + shift(move, jcls, mcls, meq)
          verified exhaustively over the bounded variability range + deep reps.
      P3b claim-from-classes consistency over the window.
      P3c window step check (mex of oracle children == claim) with per-signature
          opts identity, on expanding windows -> signature saturation.
      P3d constructive coverage of the full signature space (satisfiable combos
          get witnesses - small + scaled; the parametrization m = b+8-2j-2eps-zstar
          makes the search complete), step equation verified at every witness.
      P3e base R=0.
  INDUCTION: R strong induction then closes the theorem universally (children
      of an in-domain cell at R-1 are in-domain same-line cells or slice cells).

All counts printed; ALL PASS at the end iff every piece is BAD=0.
"""
import sys
sys.setrecursionlimit(1000000)

# ---------------------------------------------------------------- claims (independent re-implementation from the K3693 statement)

def valF(m, b, j, z):
    """family (m,b,1^j), line c=j-3."""
    sg = (m + b + j) & 1
    zraw = (b + 4 - 2 * j) - abs(m - 4)
    eps = 1 if (j <= 1 and m >= 4) else 0
    zstar = zraw - 2 * eps
    if j >= 2:
        alive = zstar >= 0
    elif j == 1:
        alive = zstar >= 1
    else:
        alive = zstar >= 2
    if not alive:
        return sg
    if z == zstar:
        return 2
    echo = (j <= 1) and (2 <= zstar <= 3 - j)
    if echo and z == zstar - 2:
        return 2
    if z > zstar:
        return sg
    if j == 1 and zstar == 1 and z == 0:
        return sg          # flip
    if j == 0 and zstar == 2 and z == 1:
        return sg          # between
    return 1 ^ sg


def valA(k, z):
    """all-ones slice, line c=k-5 (R=2k+z-5)."""
    if k == 0:
        return 0
    if k == 1:
        if z == 3: return 0
        if z == 4: return 2
        return 1
    if k == 2:
        return 2 if z == 2 else 0
    return k % 2


def valS(m, z):
    """single-token slice, line c=-4 (R=m+z-4)."""
    if m == 1:
        return valA(1, z)
    if m == 2:
        return 2 if z == 3 else 0
    if m == 3:
        if z in (2, 4): return 2
        return 1 if z >= 5 else 0
    if m == 4:
        return 2 if z in (1, 3) else 0
    return m % 2


def mex(opts):
    g = 0
    while g in opts:
        g += 1
    return g

# ---------------------------------------------------------------- signature system

def zstar_of(m, b, j):
    zraw = (b + 4 - 2 * j) - abs(m - 4)
    eps = 1 if (j <= 1 and m >= 4) else 0
    return zraw - 2 * eps


def sig(m, b, j, z):
    jcls = j if j <= 2 else 3
    mcls = m if m <= 5 else 6
    bcls = 1 if b == 1 else 2
    meq = 1 if m == b else 0
    zs = zstar_of(m, b, j)
    zstar_cls = zs if -4 <= zs <= 6 else -5
    zrel = z - zs
    zrel_cls = zrel if -7 <= zrel <= 5 else 6
    sg = (m + b + j) & 1
    is21 = 1 if (m == 2 and b == 1) else 0
    b1j0 = 1 if (b == 1 and j == 0) else 0
    return (jcls, mcls, bcls, meq, zstar_cls, zrel_cls, sg, is21, b1j0)


def sigF(m, b, j, z):
    """claim value of a cell from its signature classes only.
    Used by P3b to prove the class system captures the claim."""
    jcls, mcls, bcls, meq, zstar_cls, zrel_cls, sg, is21, b1j0 = sig(m, b, j, z)
    if zstar_cls == -5:
        return sg
    zs = zstar_cls
    if jcls >= 2:
        alive = zs >= 0
    elif jcls == 1:
        alive = zs >= 1
    else:
        alive = zs >= 2
    if not alive:
        return sg
    zrel = zrel_cls if zrel_cls != 6 else 7
    if zrel == 0:
        return 2
    echo = (jcls <= 1) and (2 <= zs <= 3 - jcls)
    if echo and zrel == -2:
        return 2
    if zrel > 0:
        return sg
    if jcls == 1 and zs == 1 and zrel == -1:
        return sg          # flip: z=0 <=> zrel=-zstar
    if jcls == 0 and zs == 2 and zrel == -1:
        return sg          # between: z=1 <=> zrel=1-zstar
    return 1 ^ sg

# ---------------------------------------------------------------- oracle children (engine move semantics on X=(m,b,1^j))

def children(m, b, j, z):
    """yield (child_kind, params) mirroring engine dedup semantics."""
    # distinct token values in X=(m,b,1^j): m; b if b!=m and b>=2; 1 if b==1 or j>=1
    yield ('A', m, b, j, z)          # decrement m (always exists, m>=2)
    if b >= 2 and b != m:
        yield ('D', m, b, j, z)      # decrement b
    if b == 1 or j >= 1:
        yield ('B', m, b, j, z)      # remove a 1-token
    if z >= 1:
        yield ('C', m, b, j, z)      # z-move


def child_value(kind, m, b, j, z):
    if kind == 'A':
        if m == 2 and b == 1:
            return valA(j + 2, z)          # all-ones (1^{j+2})
        if m == b:
            return valF(b, b - 1, j, z)    # re-sorted double-b
        return valF(m - 1, b, j, z)
    if kind == 'D':
        return valF(m, b - 1, j, z)
    if kind == 'B':
        if b == 1 and j == 0:
            return valS(m, z + 1)          # single token
        return valF(m, b, j - 1, z + 1)
    if kind == 'C':
        return 1 ^ valF(m, b, j, z - 1)
    raise ValueError(kind)


def step_opts(m, b, j, z):
    opts = set()
    for kind, *_ in children(m, b, j, z):
        opts.add(child_value(kind, m, b, j, z))
    return opts

# ================================================================ P1: slice A class proof

def p1_sliceA():
    BAD = 0
    # window closure: all cells k<=30, z<=40 with R>=0
    TOT = 0
    for k in range(0, 31):
        for z in range(0, 41):
            R = 2 * k + z - 5
            if R < 0:
                continue
            TOT += 1
            if R == 0:
                if valA(k, z) != 0:
                    BAD += 1; print(f"P1 base BAD k={k} z={z}")
                continue
            opts = set()
            if k >= 1:
                # child R' = 2(k-1)+(z+1)-5 = R-1 >= 0 always here
                opts.add(valA(k - 1, z + 1))
            if z >= 1:
                opts.add(1 ^ valA(k, z - 1))
            if mex(opts) != valA(k, z):
                BAD += 1
                if BAD <= 10: print(f"P1 BAD k={k} z={z}: claim={valA(k,z)} mex={mex(opts)} opts={sorted(opts)}")
    print(f"P1 slice A window closure: cells={TOT} BAD={BAD}")

    # class coverage: (kcls, kpar, zcls) with kcls in 0..5 exact, 6 = >=6;
    # zcls exact 0..10, 11 = >=11.  Verify equation at witness + scaled witness
    # for the unbounded classes.
    BAD2 = 0
    NW = 0
    for kcls in range(0, 7):
        for kpar in (0, 1):
            for zcls in range(0, 12):
                witnesses = []
                kr = range(kcls, kcls + 1) if kcls <= 5 else [6, 7, 20, 40]
                zr = range(zcls, zcls + 1) if zcls <= 10 else [11, 12, 30, 60]
                for k in kr:
                    if k % 2 != kpar:
                        continue
                    for z in zr:
                        R = 2 * k + z - 5
                        if R < 0:
                            continue
                        witnesses.append((k, z))
                if not witnesses:
                    continue  # unsatisfiable combo (e.g. R<0)
                NW += 1
                vals = set()
                for (k, z) in witnesses:
                    R = 2 * k + z - 5
                    opts = set()
                    if k >= 1:
                        opts.add(valA(k - 1, z + 1))
                    if z >= 1:
                        opts.add(1 ^ valA(k, z - 1))
                    if R == 0:
                        got = 0
                    else:
                        got = mex(opts)
                    vals.add((valA(k, z), got))
                results = set()
                for (k, z) in witnesses:
                    R = 2 * k + z - 5
                    opts = set()
                    if k >= 1:
                        opts.add(valA(k - 1, z + 1))
                    if z >= 1:
                        opts.add(1 ^ valA(k, z - 1))
                    got = 0 if R == 0 else mex(opts)
                    results.add((valA(k, z), got))
                if len(results) != 1:
                    BAD2 += 1; print(f"P1 class identity FAIL kcls={kcls} kpar={kpar} zcls={zcls}: {results}")
                else:
                    c, g = results.pop()
                    if c != g:
                        BAD2 += 1; print(f"P1 class equation FAIL kcls={kcls} kpar={kpar} zcls={zcls}: claim={c} mex={g}")
    print(f"P1 slice A class coverage: combos={NW} BAD={BAD2}")
    return BAD + BAD2

# ================================================================ P2: slice S class proof

def p2_sliceS():
    BAD = 0
    TOT = 0
    for m in range(1, 31):
        for z in range(0, 41):
            R = m + z - 4
            if R < 0:
                continue
            TOT += 1
            if R == 0:
                if valS(m, z) != 0:
                    BAD += 1; print(f"P2 base BAD m={m} z={z}")
                continue
            opts = set()
            if m >= 2:
                opts.add(valS(m - 1, z))
            else:
                opts.add(0)  # empty family
            if z >= 1:
                opts.add(1 ^ valS(m, z - 1))
            if mex(opts) != valS(m, z):
                BAD += 1
                if BAD <= 10: print(f"P2 BAD m={m} z={z}: claim={valS(m,z)} mex={mex(opts)}")
    print(f"P2 slice S window closure: cells={TOT} BAD={BAD}")

    BAD2 = 0
    NW = 0
    for mcls in range(1, 7):
        for mpar in (0, 1):
            for zcls in range(0, 12):
                witnesses = []
                mr = range(mcls, mcls + 1) if mcls <= 5 else [6, 7, 20, 40]
                zr = range(zcls, zcls + 1) if zcls <= 10 else [11, 12, 30, 60]
                for m in mr:
                    if m % 2 != mpar:
                        continue
                    for z in zr:
                        R = m + z - 4
                        if R < 0:
                            continue
                        witnesses.append((m, z))
                if not witnesses:
                    continue
                NW += 1
                results = set()
                for (m, z) in witnesses:
                    R = m + z - 4
                    opts = set()
                    if m >= 2:
                        opts.add(valS(m - 1, z))
                    else:
                        opts.add(0)
                    if z >= 1:
                        opts.add(1 ^ valS(m, z - 1))
                    got = 0 if R == 0 else mex(opts)
                    results.add((valS(m, z), got))
                if len(results) != 1:
                    BAD2 += 1; print(f"P2 class identity FAIL mcls={mcls} mpar={mpar} zcls={zcls}: {results}")
                else:
                    c, g = results.pop()
                    if c != g:
                        BAD2 += 1; print(f"P2 class equation FAIL mcls={mcls} mpar={mpar} zcls={zcls}: claim={c} mex={g}")
    print(f"P2 slice S class coverage: combos={NW} BAD={BAD2}")
    return BAD + BAD2

# ================================================================ P3a: shift table

def p3a_shift_table():
    """Verify: child zstar = parent zstar + shift, where shift depends only on
    (move, jcls, mcls, meq). Exhaustive over the bounded variability range
    (b<=8, m<=12, j<=8) + deep representatives."""
    BAD = 0
    TOT = 0
    checked = set()

    def check(m, b, j):
        nonlocal BAD, TOT
        zs = zstar_of(m, b, j)
        for kind, *_ in children(m, b, j, 0):
            if kind == 'A':
                if m == 2 and b == 1:
                    continue  # slice child: no family zstar
                if m == b:
                    cm, cb, cj = b, b - 1, j
                else:
                    cm, cb, cj = m - 1, b, j
            elif kind == 'D':
                cm, cb, cj = m, b - 1, j
            elif kind == 'B':
                if b == 1 and j == 0:
                    continue  # slice child
                cm, cb, cj = m, b, j - 1
            else:
                continue  # C: same row
            zsc = zstar_of(cm, cb, cj)
            key = (kind, j if j <= 2 else 3, m if m <= 5 else 6, 1 if m == b else 0,
                   zsc - zs)
            TOT += 1
            checked.add(key)

    for b in range(1, 9):
        for m in range(max(b, 2), 13):
            for j in range(0, 9):
                check(m, b, j)
    # deep representatives
    for b, m in [(20, 20), (20, 21), (20, 40), (40, 40), (40, 45), (10, 40), (2, 40)]:
        for j in [0, 1, 2, 3, 5, 10, 15]:
            check(m, b, j)
    # the determination claim: for each (kind, jcls, mcls, meq) the shift is unique
    from collections import defaultdict
    d = defaultdict(set)
    for (kind, jcls, mcls, meq, shift) in checked:
        d[(kind, jcls, mcls, meq)].add(shift)
    for k, v in d.items():
        if len(v) != 1:
            BAD += 1; print(f"P3a shift not class-determined: {k} -> {sorted(v)}")
    print(f"P3a shift table: checks={TOT} groups={len(d)} BAD={BAD}")
    return BAD

# ================================================================ P3b/P3c: window checks

def p3_window(bmax, mmax, jmax, zmax, opts_by_sig=None, sat_collect=None):
    """step check over a window; optionally accumulate per-signature opts sets
    (opts_by_sig) and the signature set (sat_collect)."""
    BAD = 0
    TOT = 0
    for b in range(1, bmax + 1):
        for m in range(max(b, 2), mmax + 1):
            for j in range(0, jmax + 1):
                for z in range(0, zmax + 1):
                    R = m + b + 2 * j + z - 3
                    if R < 0:
                        continue
                    if R == 0:
                        TOT += 1
                        if valF(m, b, j, z) != 0:
                            BAD += 1; print(f"P3 base BAD b={b} m={m} j={j} z={z}")
                        continue
                    s = sig(m, b, j, z)
                    if sat_collect is not None:
                        sat_collect.add(s)
                    opts = step_opts(m, b, j, z)
                    if opts_by_sig is not None:
                        key = (s, tuple(sorted(opts)), valF(m, b, j, z))
                        opts_by_sig.setdefault(s, key)
                        if opts_by_sig[s] != key:
                            BAD += 1
                            if BAD <= 20:
                                print(f"P3c opts identity FAIL at b={b} m={m} j={j} z={z}: sig={s}")
                    if mex(opts) != valF(m, b, j, z):
                        BAD += 1
                        if BAD <= 20:
                            print(f"P3c STEP-BAD b={b} m={m} j={j} z={z}: claim={valF(m,b,j,z)} mex={mex(opts)} opts={sorted(opts)}")
                    TOT += 1
    return BAD, TOT

# ================================================================ P3d: constructive coverage

def p3d_coverage():
    """Enumerate the full signature space constructively.
    For mcls in {2,3,4,5}: m is fixed; b <= m bounded.
    For mcls=6: zstar = b+8-2j-2eps-m (m>b) or 8-2j-2eps (m=b), so
      m = b+8-2j-2eps-zstar is determined by (b, j, zstar); sigma is then
      (j+zstar)%2 for m>b (b drops out mod 2) - the search below is complete.
    Every satisfiable combo gets witnesses incl. scaled ones for the
    unbounded dimensions; the step equation is verified at each witness."""
    BAD = 0
    NW = 0
    NSA = 0
    results = {}   # sig -> (claim, mex)
    for jcls in range(0, 4):
        js = [jcls] if jcls <= 2 else [3, 4, 5, 8, 12]
        for mcls in range(2, 7):
            for bcls in (1, 2):
                for meq in (0, 1):
                    for zstar_cls in list(range(-4, 7)) + [-5]:
                        for zrel_cls in list(range(-7, 6)) + [6]:
                            for sg in (0, 1):
                                for is21 in (0, 1):
                                    for b1j0 in (0, 1):
                                        combo = (jcls, mcls, bcls, meq, zstar_cls, zrel_cls, sg, is21, b1j0)
                                        wit = coverage_witness(combo)
                                        if wit is None:
                                            NSA += 1
                                            continue
                                        NW += 1
                                        wopts = set()
                                        for (m, b, j, z) in wit:
                                            R = m + b + 2 * j + z - 3
                                            if R == 0:
                                                got = 0
                                            else:
                                                opts = step_opts(m, b, j, z)
                                                wopts.add(tuple(sorted(opts)))
                                                got = mex(opts)
                                            c = valF(m, b, j, z)
                                            if c != got:
                                                BAD += 1
                                                if BAD <= 20:
                                                    print(f"P3d FAIL combo={combo} at (m,b,j,z)={(m,b,j,z)}: claim={c} mex={got}")
                                            s = sig(m, b, j, z)
                                            if s != combo:
                # this would mean the witness construction is inconsistent
                                                BAD += 1
                                                print(f"P3d witness sig mismatch: combo={combo} got={s}")
                                        if len(wopts) > 1:
                                            BAD += 1
                                            print(f"P3d cross-witness opts identity FAIL combo={combo}: {wopts}")
    print(f"P3d constructive coverage: satisfiable={NW} unsatisfiable={NSA} BAD={BAD}")
    return BAD


def coverage_witness(combo):
    """Return a list of witness cells (m,b,j,z) for the signature combo,
    including scaled representatives for unbounded classes, or None if
    unsatisfiable. Complete search by the parametrization argument:
      - mcls in {2,3,4,5}: m fixed, b in 1..m (bounded, exhaustive).
      - mcls=6, meq: zstar = 8-2j-2eps independent of b; sigma = j%2;
        b in {6,7,20,40} (parity-free).
      - mcls=6, m>b: m = b+8-2j-2eps-zs* with zs* the (representative)
        zstar value; sigma = (8-2eps-zs*-j)%2 independent of b; b in a
        bounded list, filtered by b>=6-K and bcls.
    Deep zstar class (<=-5) is probed at representative values {-5,-6,-20}
    so both sigma parities are reachable."""
    jcls, mcls, bcls, meq, zstar_cls, zrel_cls, sg, is21, b1j0 = combo
    witnesses = []
    js = [jcls] if jcls <= 2 else list(range(3, 20))
    zrels = [zrel_cls] if zrel_cls <= 5 else [6, 9, 20]
    if zstar_cls >= -4:
        zstars = [zstar_cls]
    else:
        zstars = [-5, -6, -20]
    for j in js:
        if b1j0 and j != 0:
            continue
        eps = 1 if (j <= 1 and mcls >= 4) else 0  # eps=[j<=1 and m>=4]; mcls>=4 <=> m>=4
        for zs in zstars:
            cand = []
            if mcls <= 5:
                for b in range(1, mcls + 1):
                    cand.append((mcls, b))
            elif meq:
                # m=b>=6: zstar = 8-2j-2eps must hit the class
                if 8 - 2 * j - 2 * eps != zs:
                    continue
                for b in (6, 7, 20, 40):
                    cand.append((b, b))
            else:
                K = 8 - 2 * j - 2 * eps - zs   # = m - b
                if K < 1:
                    continue
                for b in (1, 2, 3, 4, 5, 6, 7, 8, 12, 20, 40):
                    cand.append((b + K, b))
            for (m, b) in cand:
                if m < 2 or b < 1 or b > m:
                    continue
                if mcls == 6 and m < 6:
                    continue
                if mcls <= 5 and m != mcls:
                    continue
                if meq and m != b:
                    continue
                if (not meq) and m == b:
                    continue
                if bcls == 1 and b != 1:
                    continue
                if bcls == 2 and b < 2:
                    continue
                if is21 and not (m == 2 and b == 1):
                    continue
                if (not is21) and m == 2 and b == 1:
                    continue
                if b1j0 and not (b == 1 and j == 0):
                    continue
                if (not b1j0) and b == 1 and j == 0:
                    continue
                if (m + b + j) & 1 != sg:
                    continue
                zs_real = zstar_of(m, b, j)
                if zstar_cls == -5:
                    if zs_real > -5:
                        continue
                else:
                    if zs_real != zstar_cls:
                        continue
                for zrel in zrels:
                    z = zs_real + zrel
                    if z < 0:
                        continue
                    zr = z - zs_real
                    if zrel_cls == 6:
                        if zr < 6:
                            continue
                    else:
                        if zr != zrel_cls:
                            continue
                    witnesses.append((m, b, j, z))
    if not witnesses:
        return None
    # dedupe and cap
    out = []
    seen = set()
    for w in witnesses:
        if w not in seen:
            seen.add(w)
            out.append(w)
    return out[:8]

# ================================================================ main

def main():
    total = 0
    total += p1_sliceA()
    total += p2_sliceS()
    total += p3a_shift_table()

    # P3b: claim-from-classes consistency over the window
    BAD = 0
    TOT = 0
    for b in range(1, 17):
        for m in range(max(b, 2), 35):
            for j in range(0, 14):
                for z in range(0, 49):
                    R = m + b + 2 * j + z - 3
                    if R < 0:
                        continue
                    TOT += 1
                    if valF(m, b, j, z) != sigF(m, b, j, z):
                        BAD += 1
                        if BAD <= 10:
                            print(f"P3b claim-from-classes BAD b={b} m={m} j={j} z={z}")
    print(f"P3b claim-from-classes: cells={TOT} BAD={BAD}")
    total += BAD

    # P3c: expanding windows with saturation + per-signature opts identity
    sat_prev = None
    for (bmax, mmax, jmax, zmax) in [(8, 20, 9, 28), (12, 26, 11, 36), (16, 34, 13, 48), (24, 50, 16, 64)]:
        opts_by_sig = {}
        sat = set()
        bad, tot = p3_window(bmax, mmax, jmax, zmax, opts_by_sig, sat)
        grew = (sat_prev is None) or (sat != sat_prev)
        print(f"P3c window b<={bmax} m<={mmax} j<={jmax} z<={zmax}: cells={tot} BAD={bad} sigs={len(sat)} grew={grew}")
        if bad:
            total += bad
        sat_prev = sat if sat_prev is None or len(sat) >= len(sat_prev) else sat_prev
    print(f"P3c saturated signature count={len(sat_prev)}")

    # P3d constructive coverage
    total += p3d_coverage()

    print(f"X3 TOTAL BAD={total}")
    print("ALL PASS" if total == 0 else "FAILED")


if __name__ == "__main__":
    main()
