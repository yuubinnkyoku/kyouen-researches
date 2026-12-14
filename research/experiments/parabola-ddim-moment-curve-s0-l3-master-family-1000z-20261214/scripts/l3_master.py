#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""l3_master.py -- MASTER family: one grammar unifying DX (K2318) with
the G4/TB1 residue schemas, and the corrected TB1/TB2/DZ grammars
(computed observation; erratum for K2319).

Setting (identical to the published census protocol): d = 2m,
W = [0..m-1] u [m+1..4m], unit exchange step (i,j) via
q20_extract.sym_apply, cumulative inc = sum 2(y-x)+2, cap 20m.

M1  MASTER family.  For E >= 4, p >= E-2, w >= 1, pi >= 0:

      F(p,w,E,pi) = (0,0),(0,1)^p,[(1,1),(1,2)^p]^(w-1),
                    (1,1),(1,2)^(E-3),[(2,2),(2,3)^(E-3)]^pi

    reaches, exactly on the diagonal

      m* = w(p+2) + (E-1)(pi+1),

    the 3-block state

      [-(p+1), w-p-2] u [w+2-E, t] u [t+E, 4m],   t = pi+w-E+2,

    with every intermediate state valid and cumulative inc equal to
    norm(state) - norm(W).  Verified on the grid E in [4,14],
    p in [E-2, E+8], w in [1,8], pi in [0,8] (T1), and the master
    shape is hit ONLY at m* on full m-scans (T1b).

    E=4 slice is IDENTICAL to DX of K2318: same grammar, same
    diagonal, same state (T2).  E=5,6 give the TRUE diagonals of the
    G4 residue schema; E>=7 is a NEW infinite family (K2319 tested
    E in {7,8} against a wrong diagonal and recorded failures).
    Domain sharpness: on full m-scans the master shape is hit
    exactly at m* for p >= E-2 and NEVER for p < E-2 (T1b).

M2  Census biconditional (m <= 110, cap 20m): every master member
    with m <= 110 satisfies: state in census(m) iff inc <= 20m.
    Zero failures (T3).  Member counts by E reported.

M3  Residue coverage: each of the 17 published unclassified residue
    states is reached by exactly one of DZ1 / TB1* / TB2 / MASTER
    at its corrected diagonal, by grammar replay (T4).

M4  Corrected residue families (all grammar-replayed):
    - TB1*(w,p) = (0,0),(0,1)^p,[(1,1),(1,2)^p]^(w-2),
      m* = pw+2w-p-3, state [-(p+1),w-p-3] u [w,4m-1] u {4m+1}.
      Domain: w >= 2, p >= 1 (scan T5; w=2 is the seed-only slice).
      K2319's diagonal 3(w+p+1)-10 agrees with m* ONLY on p=1 or
      w=4; all 4 published TB1 residue fits lie on that locus (T8).
      K2319's recorded failures at w in {2,3} are artifacts of the
      wrong diagonal: at m* the grammar hits for every w >= 2.
    - TB2(B) = (0,0),(1,1)^(B-1),(1,2),(1,3) (B=0: (0,0),(1,1),(1,3)),
      m* = 2B+2 (unchanged from K2319) (T6).
    - DZ(w,p,q): grammar (0,0),(0,1)^p,[(1,1),(1,2)^p]^(w-1),(1,1),
      m* = 3q+w(p+2)-1 (unchanged).  q=1: 3-block state
      [-(p+1),w-p-2] u {w-1} u [w+2,4m] (the 4 residue rows);
      q=0: the 4-BLOCK state
      [-(p+1),w-p-2] u {w} u [w+2,4m-2] u [4m,4m+1]
      (l3_dxe_core.dxe_state(q=0) as published is degenerate: its
      middle block (w-1,w-2) is empty) (T7).

M5  Erratum vs K2319 (T8), machine-checked by expansion:
    - TB1:  m_K2319 - m* = -(p-1)(w-4).
    - G4 E=5: m_K2319 - m* = -(p-3)(w-2).
    - G4 E=6: m_K2319 - m* = -((p-3)(w-2)+pi).
    Reinterpretation of the K2319 falsification table: the recorded
    failures (TB1 w in {2,3}; G4 outside domain; G4 E in {7,8})
    are artifacts of testing at the wrong diagonal (T8b).

Nothing here claims reachability beyond the replayed witnesses and
the census range m <= 110; a symbolic proof is the posed next task.
"""
import json
import os
import sys

KIT = os.path.dirname(os.path.abspath(__file__))
SIB = os.path.join(KIT, "..", "..",
                   "parabola-ddim-moment-curve-s0-l3-dx-ds-universal-0930z-20261214",
                   "scripts")
sys.path.insert(0, SIB)
sys.path.insert(0, KIT)

from q20_extract import sym_apply, W_blocks
from l3_cover import census, valid_state, MHI
from l3_dxe_core import norm_int, norm_W_int, unclassified
from l3_dx import dx_state, dx_m, dx_grammar

CAPMUL = 20
LOG = []


def log(s):
    LOG.append(s)
    print(s)


# ======================================================================
# family definitions
# ======================================================================

def master_grammar(p, w, E, pi):
    k = E - 3
    return ([(0, 0)] + [(0, 1)] * p
            + ([(1, 1)] + [(1, 2)] * p) * (w - 1)
            + [(1, 1)] + [(1, 2)] * k
            + ([(2, 2)] + [(2, 3)] * k) * pi)


def master_m(w, p, E, pi):
    return w * (p + 2) + (E - 1) * (pi + 1)


def master_state(m, p, w, E, pi):
    t = pi + w - E + 2
    return ((-(p + 1), w - p - 2), (w + 2 - E, t), (t + E, 4 * m))


def master_ok(p, w, E, pi):
    return E >= 4 and p >= E - 2 and w >= 1 and pi >= 0


def tb1s_grammar(w, p):
    return [(0, 0)] + [(0, 1)] * p + ([(1, 1)] + [(1, 2)] * p) * (w - 2)


def tb1s_m(w, p):
    return p * w + 2 * w - p - 3


def tb1s_state(m, w, p):
    return ((-(p + 1), w - p - 3), (w, 4 * m - 1), (4 * m + 1, 4 * m + 1))


def tb2_grammar(B):
    if B == 0:
        return [(0, 0), (1, 1), (1, 3)]
    return [(0, 0)] + [(1, 1)] * (B - 1) + [(1, 2), (1, 3)]


def tb2_m(B):
    return 2 * B + 2


def tb2_state(m, B):
    return ((-1, B), (B + 3, 4 * m - 1), (4 * m + 2, 4 * m + 2))


def dz_grammar(w, p):
    return ([(0, 0)] + [(0, 1)] * p
            + ([(1, 1)] + [(1, 2)] * p) * (w - 1) + [(1, 1)])


def dz_m(w, p, q):
    return 3 * q + w * (p + 2) - 1


def dz_state(m, w, p, q):
    """q=1: 3-block; q=0: 4-block (the published l3_dxe_core q=0
    row is degenerate; this is the actual reached state)."""
    if q == 1:
        return ((-(p + 1), w - p - 2), (w - 1, w - 1), (w + 2, 4 * m))
    return ((-(p + 1), w - p - 2), (w, w), (w + 2, 4 * m - 2),
            (4 * m, 4 * m + 1))


# K2319 (published) diagonals, for the erratum
def tb1_m_k2319(w, p):
    return 3 * (w + p + 1) - 10


def g4_m_k2319(A, w, t, E):
    return 4 * t - 2 * A + w + 5 * E - 17


# ======================================================================
# replay engine
# ======================================================================

def replay(m, path, track=False):
    """Apply grammar; return (state, cum_inc) or None on any illegal
    step.  Every intermediate state must be valid."""
    st = W_blocks(m)
    inc = 0
    for (i, j) in path:
        if i >= len(st) or j >= len(st):
            return None
        x, y = st[i][0], st[j][1]
        st = sym_apply(st, i, j)
        if st is None or not valid_state(st):
            return None
        inc += 2 * (y - x) + 2
    return (st, inc) if track else st


def inc_of(state, m):
    return norm_int(state) - norm_W_int(m)


# ======================================================================
# T1: master wide grid replay
# ======================================================================

def t1():
    log("T1 master wide grid: E in [4,14], p in [E-2,E+8], w in [1,8], pi in [0,8]")
    n = ok = 0
    bad = []
    for E in range(4, 15):
        for p in range(E - 2, E + 9):
            for w in range(1, 9):
                for pi in range(0, 9):
                    m = master_m(w, p, E, pi)
                    g = master_grammar(p, w, E, pi)
                    tgt = master_state(m, p, w, E, pi)
                    if not valid_state(tgt):
                        bad.append(("invalid-target", E, p, w, pi))
                        continue
                    n += 1
                    r = replay(m, g, track=True)
                    if r is None:
                        bad.append(("replay-fail", E, p, w, pi, m))
                        continue
                    st, inc = r
                    if st == tgt and inc == inc_of(tgt, m):
                        ok += 1
                    else:
                        bad.append(("mismatch", E, p, w, pi, m, st == tgt,
                                    inc, inc_of(tgt, m)))
    log("  grid=%d ok=%d bad=%d" % (n, ok, len(bad)))
    for b in bad[:10]:
        log("  BAD %s" % (b,))
    return n, ok, bad


def t1b():
    """Diagonal exactness + domain sharpness: full m-scan.
    For p >= E-2 (on-domain): master shape hit exactly at m*.
    For p < E-2 (off-domain): master shape NEVER hit (any m)."""
    log("T1b diagonal exactness + domain sharpness: full m-scan, E in [4,8], p in [2,8], w in [1,3], pi in [0,2]")
    off_star = 0
    off_dom = 0
    tot = dom = 0
    for E in range(4, 9):
        for p in range(2, 9):
            for w in (1, 2, 3):
                for pi in range(0, 3):
                    ms = []
                    for m in range(2, 90):
                        st = replay(m, master_grammar(p, w, E, pi))
                        if st is None or len(st) != 3:
                            continue
                        (a1, a2), (b1, b2), (c1, c2) = st
                        if (a1 == -(p + 1) and a2 == w - p - 2
                                and b1 == w + 2 - E
                                and c1 == b2 + E and c2 == 4 * m):
                            ms.append(m)
                    tot += 1
                    mstar = master_m(w, p, E, pi)
                    if p >= E - 2:
                        dom += 1
                        if ms != [mstar]:
                            off_star += 1
                            log("  OFF-DIAG E=%d p=%d w=%d pi=%d hits=%s m*=%d"
                                % (E, p, w, pi, ms, mstar))
                    else:
                        if ms != []:
                            off_dom += 1
                            log("  OFF-DOMAIN HIT E=%d p=%d w=%d pi=%d hits=%s"
                                % (E, p, w, pi, ms))
    log("  cases=%d on-domain=%d (hits==[m*] violations: %d); "
        "off-domain=%d (unexpected hits: %d)"
        % (tot, dom, off_star, tot - dom, off_dom))
    return tot, off_star, off_dom


# ======================================================================
# T2: DX identity (E=4 slice)
# ======================================================================

def t2():
    log("T2 DX identity: E=4 slice vs K2318 dx_* (w in [1,6], p in [2,8], q in [0,5])")
    n = ok = 0
    bad = []
    for w in range(1, 7):
        for p in range(2, 9):
            for q in range(0, 6):
                n += 1
                same_g = master_grammar(p, w, 4, q) == dx_grammar(w, p, q)
                same_m = master_m(w, p, 4, q) == dx_m(w, p, q)
                m = dx_m(w, p, q)
                same_s = master_state(m, p, w, 4, q) == dx_state(m, w, p, q)
                if same_g and same_m and same_s:
                    ok += 1
                else:
                    bad.append((w, p, q, same_g, same_m, same_s))
    log("  grid=%d ok=%d bad=%d" % (n, ok, len(bad)))
    return n, ok, bad


# ======================================================================
# T3: census biconditional for the master family, m <= 110
# ======================================================================

def master_members(mmax):
    out = []
    for E in range(4, mmax):
        if w_min_m(E) > mmax:
            break
        for p in range(E - 2, mmax):
            if 1 * (p + 2) + (E - 1) > mmax:
                break
            for w in range(1, mmax):
                if w * (p + 2) + (E - 1) > mmax:
                    break
                for pi in range(0, mmax):
                    m = master_m(w, p, E, pi)
                    if m > mmax:
                        break
                    st = master_state(m, p, w, E, pi)
                    if valid_state(st):
                        out.append((m, (p, w, E, pi), st))
    return out


def w_min_m(E):
    return master_m(1, E - 2, E, 0)


def t3():
    log("T3 master census biconditional, m <= 110, cap 20m")
    mem = master_members(MHI)
    log("  members=%d" % len(mem))
    byE = {}
    fails = []
    vis = 0
    for (m, par, st) in mem:
        p, w, E, pi = par
        inc = inc_of(st, m)
        seen = census(m)
        incens = st in seen
        if incens:
            vis += 1
        if incens != (inc <= CAPMUL * m):
            fails.append((m, par, inc, incens))
        # replay witness for every member (cheap)
        if replay(m, master_grammar(p, w, E, pi)) != st:
            fails.append(("replay", m, par))
    byE = {}
    for (m, (p, w, E, pi), st) in mem:
        byE[E] = byE.get(E, 0) + 1
    log("  by E: %s" % (sorted(byE.items()),))
    log("  visible(in census)=%d failures=%d" % (vis, len(fails)))
    for f in fails[:10]:
        log("  FAIL %s" % (f,))
    return len(mem), vis, fails, byE


# ======================================================================
# T4: residue coverage of the 17
# ======================================================================

def t4():
    log("T4 residue coverage: the 17 unclassified states")
    unc = unclassified()
    log("  unclassified=%d" % len(unc))
    cover = {"DZ1": 0, "TB1*": 0, "TB2": 0, "MASTER": 0}
    fails = []
    for (m, st) in unc:
        hit = []
        # DZ q=1
        for w in range(1, m + 1):
            for p in range(1, m + 1):
                if dz_m(w, p, 1) == m and dz_state(m, w, p, 1) == st:
                    if replay(m, dz_grammar(w, p)) == st:
                        hit.append(("DZ1", (w, p, 1)))
        # TB1*
        for w in range(1, m + 1):
            for p in range(1, m + 1):
                if tb1s_m(w, p) == m and tb1s_state(m, w, p) == st:
                    if replay(m, tb1s_grammar(w, p)) == st:
                        hit.append(("TB1*", (w, p)))
        # TB2
        for B in range(0, m):
            if tb2_m(B) == m and tb2_state(m, B) == st:
                if replay(m, tb2_grammar(B)) == st:
                    hit.append(("TB2", (B,)))
        # MASTER (E >= 5; E = 4 is DX, already covered per K2318)
        for E in range(5, 2 * m):
            for p in range(E - 2, m + 1):
                for w in range(1, m + 1):
                    for pi in range(0, m + 1):
                        if master_m(w, p, E, pi) != m:
                            continue
                        if master_state(m, p, w, E, pi) == st:
                            if replay(m, master_grammar(p, w, E, pi)) == st:
                                hit.append(("MASTER", (p, w, E, pi)))
        fams = sorted(set(h[0] for h in hit))
        if len(fams) != 1:
            fails.append((m, st, fams))
        else:
            cover[fams[0]] += 1
        log("  m=%d %s -> %s %s" % (m, st, fams, hit[:4]))
    log("  cover=%s failures=%d" % (cover, len(fails)))
    return cover, fails


# ======================================================================
# T5: TB1* domain scan + biconditional
# ======================================================================

def t5():
    log("T5 TB1* domain scan: w in [2,30], p in [1,20], replay at m*")
    dom = []
    for w in range(2, 31):
        for p in range(1, 21):
            m = tb1s_m(w, p)
            if m < 1 or m > 200:
                continue
            if replay(m, tb1s_grammar(w, p)) == tb1s_state(m, w, p):
                dom.append((w, p))
    ws = sorted(set(w for (w, p) in dom))
    log("  hit (w,p) count=%d; w values with hits: %s" % (len(dom), ws))
    # domain conjecture: all w >= w0, all p >= 1
    w0 = min(ws)
    full = all((w, p) in set(dom) for w in range(w0, 31) for p in range(1, 21)
               if 1 <= tb1s_m(w, p) <= 200)
    log("  domain = {w >= %d, p >= 1} complete on scan box: %s" % (w0, full))
    # negative: w = w0 - 1 must fail for all p
    wneg = [p for p in range(1, 21)
            if 1 <= tb1s_m(w0 - 1, p) <= 200
            and replay(tb1s_m(w0 - 1, p), tb1s_grammar(w0 - 1, p))
            == tb1s_state(tb1s_m(w0 - 1, p), w0 - 1, p)]
    log("  w=%d hits (must be empty): %s" % (w0 - 1, wneg))
    # biconditional m <= 110
    fails = []
    n = vis = 0
    for w in range(w0, 40):
        for p in range(1, 40):
            m = tb1s_m(w, p)
            if m > MHI:
                continue
            st = tb1s_state(m, w, p)
            if not valid_state(st):
                continue
            n += 1
            inc = inc_of(st, m)
            incens = st in census(m)
            if incens:
                vis += 1
            if incens != (inc <= CAPMUL * m):
                fails.append((w, p, m, inc, incens))
    log("  biconditional: n=%d visible=%d failures=%d" % (n, vis, len(fails)))
    for f in fails[:6]:
        log("   FAIL %s" % (f,))
    return w0, dom, fails


# ======================================================================
# T6: TB2 replay + biconditional
# ======================================================================

def t6():
    log("T6 TB2: B in [0,54] replay + biconditional (m = 2B+2 <= 110)")
    fails = []
    n = ok = vis = 0
    for B in range(0, 55):
        m = tb2_m(B)
        st = tb2_state(m, B)
        n += 1
        if replay(m, tb2_grammar(B)) == st:
            ok += 1
        else:
            fails.append(("replay", B))
        inc = inc_of(st, m)
        incens = st in census(m)
        if incens:
            vis += 1
        if incens != (inc <= CAPMUL * m):
            fails.append(("bic", B, m, inc, incens))
    log("  n=%d replay_ok=%d failures=%d visible=%d" % (n, ok, len(fails), vis))
    for f in fails[:6]:
        log("   FAIL %s" % (f,))
    return n, ok, fails


# ======================================================================
# T7: DZ replay + biconditional (q=0 two-block, q=1 three-block)
# ======================================================================

def t7():
    log("T7 DZ: w,p in [1,25], q in {0,1}, replay at m* = 3q+w(p+2)-1")
    fails = []
    n = ok = 0
    for w in range(1, 26):
        for p in range(1, 26):
            for q in (0, 1):
                m = dz_m(w, p, q)
                if m < 1 or m > 200:
                    continue
                st = dz_state(m, w, p, q)
                n += 1
                if replay(m, dz_grammar(w, p)) == st:
                    ok += 1
                else:
                    fails.append(("replay", w, p, q, m))
    log("  n=%d ok=%d failures=%d" % (n, ok, len(fails)))
    for f in fails[:8]:
        log("   FAIL %s" % (f,))
    # biconditional m <= 110 (both q)
    bfails = []
    bn = vis = 0
    for w in range(1, 60):
        for p in range(1, 60):
            for q in (0, 1):
                m = dz_m(w, p, q)
                if m > MHI:
                    continue
                st = dz_state(m, w, p, q)
                if not valid_state(st):
                    continue
                bn += 1
                inc = inc_of(st, m)
                incens = st in census(m)
                if incens:
                    vis += 1
                if incens != (inc <= CAPMUL * m):
                    bfails.append((w, p, q, m, inc, incens))
    log("  biconditional: n=%d visible=%d failures=%d" % (bn, vis, len(bfails)))
    for f in bfails[:8]:
        log("   FAIL %s" % (f,))
    return n, ok, fails, bn, bfails


# ======================================================================
# T8: erratum vs K2319
# ======================================================================

def t8():
    log("T8 erratum: diagonal differences (machine-checked)")
    # TB1: m_K2319 - m* = -(p-1)(w-4)
    bad = 0
    for w in range(1, 30):
        for p in range(1, 30):
            d = tb1_m_k2319(w, p) - tb1s_m(w, p)
            if d != -(p - 1) * (w - 4):
                bad += 1
    log("  TB1: m_K2319 - m* == -(p-1)(w-4) on [1,29]^2: bad=%d" % bad)
    # agreement locus: p=1 or w=4
    loc = [(w, p) for w in range(1, 30) for p in range(1, 30)
           if tb1_m_k2319(w, p) == tb1s_m(w, p)]
    expect = [(w, p) for w in range(1, 30) for p in range(1, 30)
              if p == 1 or w == 4]
    log("  TB1 agreement locus == {p=1} u {w=4}: %s" % (loc == expect))
    # the 4 published TB1 fits lie on the locus
    fits = [(4, 1), (4, 2), (5, 1), (6, 1)]
    onloc = all(p == 1 or w == 4 for (w, p) in fits)
    log("  published TB1 fits %s on locus: %s" % (fits, onloc))

    # G4: master params (p,w,E,pi) vs K2319 (A,w,t,E): A=-(p+1), t=pi+w-E+2
    def g4diff(p, w, E, pi):
        A = -(p + 1)
        t = pi + w - E + 2
        return g4_m_k2319(A, w, t, E) - master_m(w, p, E, pi)
    # E=5: -(p-3)(w-2)
    bad5 = sum(1 for w in range(1, 20) for p in range(3, 20) for pi in range(0, 10)
               if g4diff(p, w, 5, pi) != -(p - 3) * (w - 2))
    log("  G4 E=5: diff == -(p-3)(w-2): bad=%d" % bad5)
    # E=6: -((p-3)(w-2)+pi)
    bad6 = sum(1 for w in range(1, 20) for p in range(4, 20) for pi in range(0, 10)
               if g4diff(p, w, 6, pi) != -((p - 3) * (w - 2) + pi))
    log("  G4 E=6: diff == -((p-3)(w-2)+pi): bad=%d" % bad6)
    # E=4 (DX territory): diff = -(wp-3w-2p+6-pi)
    bad4 = sum(1 for w in range(1, 20) for p in range(2, 20) for pi in range(0, 10)
               if g4diff(p, w, 4, pi) != -(w * p - 3 * w - 2 * p + 6 - pi))
    log("  G4 E=4: diff == -(wp-3w-2p+6-pi): bad=%d" % bad4)
    # published G4 fits: agreement of the two diagonals at the fit params
    gf = [(-4, 2, -1, 5), (-5, 2, -1, 5), (-5, 2, -2, 6), (-4, 1, 0, 5),
          (-4, 2, 0, 5), (-4, 3, 0, 5), (-4, 1, 1, 5)]
    agree = []
    for (A, w, t, E) in gf:
        p = -A - 1
        pi = t - w + E - 2
        agree.append(g4_m_k2319(A, w, t, E) == master_m(w, p, E, pi))
    log("  published G4 fits: K2319 m == master m at all 7 fits: %s" % (all(agree),))

    # T8b: reinterpretation of the falsification table
    log("T8b falsification reinterpretation")
    # (i) TB1 w=3: does the corrected family hit at w=3?
    w3 = [p for p in range(1, 21)
          if replay(tb1s_m(3, p), tb1s_grammar(3, p)) == tb1s_state(tb1s_m(3, p), 3, p)]
    log("  TB1 w=3 hits at corrected diagonal (K2319 recorded 1 failure): %s"
        % (w3,))
    # (ii) G4 outside domain (E=5, w=1, A <= -5 i.e. p >= 4): master members
    n = 0
    for p in range(4, 15):
        for pi in range(0, 6):
            m = master_m(1, p, 5, pi)
            if m > MHI:
                break
            st = master_state(m, p, 1, 5, pi)
            if (st in census(m)) != (inc_of(st, m) <= CAPMUL * m):
                n += 1
    log("  G4 w=1 p>=4 (10 recorded failures): biconditional failures=%d" % n)
    # (iii) G4 E in {7,8}: master members, biconditional
    n78 = 0
    cnt78 = 0
    for E in (7, 8):
        for p in range(E - 2, 30):
            for w in range(1, 6):
                for pi in range(0, 6):
                    m = master_m(w, p, E, pi)
                    if m > MHI:
                        continue
                    st = master_state(m, p, w, E, pi)
                    cnt78 += 1
                    if (st in census(m)) != (inc_of(st, m) <= CAPMUL * m):
                        n78 += 1
    log("  G4 E in {7,8} (1 recorded failure): members=%d biconditional failures=%d"
        % (cnt78, n78))
    return bad, bad5, bad6, bad4


# ======================================================================

def main():
    r = {}
    r["t1"] = t1()
    r["t1b"] = t1b()
    r["t2"] = t2()
    r["t3"] = t3()
    r["t4"] = t4()
    r["t5"] = t5()
    r["t6"] = t6()
    r["t7"] = t7()
    r["t8"] = t8()
    log("DONE")
    out = {
        "t1_master_grid": {"grid": r["t1"][0], "ok": r["t1"][1],
                           "bad": len(r["t1"][2])},
        "t1b_exactness": {"cases": r["t1b"][0],
                          "offdiag_violations": r["t1b"][1],
                          "offdomain_hits": r["t1b"][2]},
        "t2_dx_identity": {"grid": r["t2"][0], "ok": r["t2"][1],
                           "bad": len(r["t2"][2])},
        "t3_biconditional": {"members": r["t3"][0], "visible": r["t3"][1],
                             "failures": len(r["t3"][2]),
                             "by_E": r["t3"][3]},
        "t4_residue_cover": r["t4"][0],
        "t4_failures": len(r["t4"][1]),
        "t5_tb1s": {"w_min": r["t5"][0], "hits": len(r["t5"][1]),
                    "biconditional_failures": len(r["t5"][2])},
        "t6_tb2": {"n": r["t6"][0], "replay_ok": r["t6"][1],
                   "failures": len(r["t6"][2])},
        "t7_dz": {"replay_n": r["t7"][0], "replay_ok": r["t7"][1],
                  "replay_failures": len(r["t7"][2]),
                  "biconditional_n": r["t7"][3],
                  "biconditional_failures": len(r["t7"][4])},
        "t8_erratum": {"tb1_bad": r["t8"][0], "g4_e5_bad": r["t8"][1],
                       "g4_e6_bad": r["t8"][2], "g4_e4_bad": r["t8"][3]},
    }
    jpath = os.path.join(KIT, "..", "output", "master-log.json")
    with open(jpath, "w") as f:
        json.dump(out, f, indent=1)
    print("wrote %s" % jpath)


if __name__ == "__main__":
    main()
