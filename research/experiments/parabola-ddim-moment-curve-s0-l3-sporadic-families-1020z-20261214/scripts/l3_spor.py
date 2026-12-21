#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""l3_spor.py -- the 16 sporadic residue states (m <= 4) of the 67
uncovered leftover (K2316 R1) are NOT sporadic.

Setting (identical to the published census protocol): d = 2m,
W = [0..m-1] u [m+1..4m], unit exchange step (i,j) via
q20_extract.sym_apply, cumulative inc = sum 2(y-x)+2, cap 20m,
census = BFS reachable set under the cap (m <= 110).

SP1  Accounting correction: 2 of the 16 are TB2 small-m members
     (K2320): TB2(0)@m=2, TB2(1)@m=4.  14 genuine remain.

SP2  Eight new infinite grammar families (all 3-block finals,
     all verified by replay + exact inc):

     G1(k)   = (0,0),(1,2)^k            k >= 1,  m = k+2
              state (-1,k-1) u [m,4m-k] u [4m-k+2,4m+1]
     G2(k)   = (0,1),(1,2)^k            k >= 0,  m = k+1
              state (-1,k-1) u [m+1,3m] u [3m+2,4m+1]
     H(a,m)  = (1,1)^a                  a >= 1, 2a <= 3m-1
              state [0,m+a-1] u [m+a+1,4m-a] u [4m-a+2,4m+1]
     J(a,c,m)= (1,1)^a,(1,2)^(ac)       a,c >= 1, 3m >= ac+2a+1
              state [0,m+ac+a-1] u [m+ac+a+1,4m-a]
                    u [4m+2+c-a,4m+1+c]
     JP(a,m) = (1,1)^a,(1,2)            2a = 3m-1 (m odd >= 3)
              state [0,m+a] u [4m-a+2,4m] u {4m+2}
     KT(a,m) = (1,1)^a,(1,2),(1,3)      2a = 3m-2 (m even >= 2)
              state [0,m+a+1] u [4m-a+2,4m] u {4m+3}
     M(p,m)  = (0,1)^p                  m <= p <= 5m-3
              state {-p} u [2,5m-p-1] u [5m-p+1,4m+1]
     L(a)    = (0,1),(1,1)^a            a >= 1,  m = 2a+1
              state (-1,a-1) u [a+2,4m-1] u {4m+1}
     N(m)    = (0,0),(0,1),(1,2)^(m-2)  m even >= 4
              state (-2,m/2-3) u [m/2+1,7m/2] u [7m/2+2,4m+1]

     Covers 13 of the 14 genuine sporadics:
       S1=M(2,1), S3=G2(0)@1 (=M(1,1)), S4=H(1,1), S5=G2(1)@2,
       S6=H(2,2), S7=KT(2,2), S8=G1(1)@3 (=L(1)@3), S9=H(4,3),
       S10=J(2,1,3), S11=JP(4,3), S12=N(4), S13=G1(2)@4, S14=H(5,4).
     The last one, S2 = {-1},{1},[4,5] @ m=1, is an isolated
     degenerate witness: the L grammar (0,1),(1,1) hits it at m=1
     (its m=1 slice is exactly the single visible state; a >= 2
     slices die at the (1,1) self-collision), and no uniform
     infinite extension was found (posed as an open micro-task).

SP3  Census biconditional (natural domains, m <= 110, cap 20m):
     member in census(m) iff inc <= 20m; inc value match; replay
     witness.  Zero failures for all 9 families.

SP4  Visible-member classification: every visible member lands in
     a known class (residue-67 / covered-106 / ladder / P_vis /
     classified); zero R3-other.

SP5  Full accounting of the 67: 34 DX/Ds + 17 DZ1/TB1*/TB2/MASTER
     + 2 TB2-small + 14 genuine = 67, pairwise disjoint, and the
     14 = 13 family members + 1 degenerate (S2).

SP6  Off-domain audit: 3-block finals of the 9 grammars OUTSIDE
     their natural domains are enumerated (m <= 60 scan); every
     visible one is in the census and lands in a known class.

Epistemic status: COMPUTED (replay + census biconditional,
m <= 110, cap 20m, zero failures; NO universal claim beyond the
replayed witnesses).  Symbolic proofs are the posed next task.
The 11x11 empty board: UNKNOWN, untouched.  Verdicts: not consumed.
"""
import json
import os
import sys

KIT = os.path.dirname(os.path.abspath(__file__))
SIB1 = os.path.join(KIT, "..", "..",
                    "parabola-ddim-moment-curve-s0-l3-dx-ds-universal-0930z-20261214",
                    "scripts")
SIB2 = os.path.join(KIT, "..", "..",
                    "parabola-ddim-moment-curve-s0-l3-master-family-1000z-20261214",
                    "scripts")
sys.path.insert(0, SIB1)
sys.path.insert(0, SIB2)
sys.path.insert(0, KIT)

from q20_extract import sym_apply, W_blocks
from l3_cover import (MHI, census, parents, ladder3_points, P_state,
                      P_inc, norm_state, norm_W, valid_state)
import anchor_ladders as al
from l3_resid import build_leftover, fam_members_all
from l3_dxe_core import norm_int, norm_W_int, unclassified
from l3_dx import dx_state, dx_m, ds_state, ds_m
from l3_master import (tb2_grammar, tb2_state, tb2_m,
                       master_grammar, master_state, master_m,
                       tb1s_grammar, tb1s_state, tb1s_m,
                       dz_grammar, dz_state, dz_m)

CAPMUL = 20
LOG = []


def log(s):
    LOG.append(s)
    print(s)


# ======================================================================
# family definitions
# ======================================================================

def g1_grammar(k):
    return [(0, 0)] + [(1, 2)] * k


def g1_m(k):
    return k + 2


def g1_state(m, k):
    return ((-1, k - 1), (m, 4 * m - k), (4 * m - k + 2, 4 * m + 1))


def g2_grammar(k):
    return [(0, 1)] + [(1, 2)] * k


def g2_m(k):
    return k + 1


def g2_state(m, k):
    return ((-1, k - 1), (m + 1, 3 * m), (3 * m + 2, 4 * m + 1))


def h_grammar(a):
    return [(1, 1)] * a


def h_state(m, a):
    return ((0, m + a - 1), (m + a + 1, 4 * m - a), (4 * m - a + 2, 4 * m + 1))


def h_ok(a, m):
    return a >= 1 and 2 * a <= 3 * m - 1


def j_grammar(a, c):
    return [(1, 1)] * a + [(1, 2)] * (a * c)


def j_state(m, a, c):
    return ((0, m + a * c + a - 1), (m + a * c + a + 1, 4 * m - a),
            (4 * m + 2 + c - a, 4 * m + 1 + c))


def j_ok(a, c, m):
    return a >= 1 and c >= 1 and 3 * m >= a * c + 2 * a + 1


def jp_grammar(a):
    return [(1, 1)] * a + [(1, 2)]


def jp_a(m):
    return (3 * m - 1) // 2


def jp_state(m, a):
    return ((0, m + a), (4 * m - a + 2, 4 * m), (4 * m + 2, 4 * m + 2))


def jp_ok(m):
    return m >= 3 and m % 2 == 1


def kt_grammar(a):
    return [(1, 1)] * a + [(1, 2), (1, 3)]


def kt_a(m):
    return (3 * m - 2) // 2


def kt_state(m, a):
    return ((0, m + a + 1), (4 * m - a + 2, 4 * m), (4 * m + 3, 4 * m + 3))


def kt_ok(m):
    return m >= 2 and m % 2 == 0


def m_grammar(p):
    return [(0, 1)] * p


def m_state(m, p):
    return ((-p, -p), (2, 5 * m - p - 1), (5 * m - p + 1, 4 * m + 1))


def m_ok(p, m):
    return m >= 1 and m <= p <= 5 * m - 3


def l_grammar(a):
    return [(0, 1)] + [(1, 1)] * a


def l_m(a):
    return 2 * a + 1


def l_state(m, a):
    return ((-1, a - 1), (a + 2, 4 * m - 1), (4 * m + 1, 4 * m + 1))


def n_grammar(m):
    return [(0, 0), (0, 1)] + [(1, 2)] * (m - 2)


def n_state(m):
    h = m // 2
    return ((-2, h - 3), (h + 1, 7 * h), (7 * h + 2, 4 * m + 1))


def n_ok(m):
    return m >= 4 and m % 2 == 0


# family table: name -> (member iterator over (m, params, state),
# grammar getter, natural-domain grid for T1)
def members_g1(mmax):
    return [(g1_m(k), (k,), g1_state(g1_m(k), k))
            for k in range(1, mmax - 1)]


def members_g2(mmax):
    return [(g2_m(k), (k,), g2_state(g2_m(k), k))
            for k in range(0, mmax)]


def members_h(mmax):
    out = []
    for m in range(1, mmax + 1):
        for a in range(1, (3 * m - 1) // 2 + 1):
            if h_ok(a, m):
                out.append((m, (a,), h_state(m, a)))
    return out


def members_j(mmax, amax=15, cmax=15):
    out = []
    for a in range(1, amax + 1):
        for c in range(1, cmax + 1):
            for m in range(1, mmax + 1):
                if j_ok(a, c, m):
                    out.append((m, (a, c), j_state(m, a, c)))
    return out


def members_jp(mmax):
    out = []
    for m in range(3, mmax + 1, 2):
        a = jp_a(m)
        out.append((m, (a,), jp_state(m, a)))
    return out


def members_kt(mmax):
    out = []
    for m in range(2, mmax + 1, 2):
        a = kt_a(m)
        out.append((m, (a,), kt_state(m, a)))
    return out


def members_m(mmax):
    out = []
    for m in range(1, mmax + 1):
        for p in range(m, 5 * m - 3 + 1):
            if m_ok(p, m):
                out.append((m, (p,), m_state(m, p)))
    return out


def members_l(mmax):
    out = []
    for a in range(1, mmax + 1):
        m = l_m(a)
        if m <= mmax:
            out.append((m, (a,), l_state(m, a)))
    return out


def members_n(mmax):
    return [(m, (m,), n_state(m)) for m in range(4, mmax + 1, 2)]


FAMILIES = {
    "G1": (members_g1, lambda par: g1_grammar(par[0])),
    "G2": (members_g2, lambda par: g2_grammar(par[0])),
    "H": (members_h, lambda par: h_grammar(par[0])),
    "J": (members_j, lambda par: j_grammar(par[0], par[1])),
    "JP": (members_jp, lambda par: jp_grammar(par[0])),
    "KT": (members_kt, lambda par: kt_grammar(par[0])),
    "M": (members_m, lambda par: m_grammar(par[0])),
    "L": (members_l, lambda par: l_grammar(par[0])),
    "N": (members_n, lambda par: n_grammar(par[0])),
}

# wide grids for T1 (replay beyond the census range)
T1_GRIDS = {
    "G1": members_g1(300),
    "G2": members_g2(300),
    "H": members_h(130),
    "J": members_j(110),
    "JP": members_jp(201),
    "KT": members_kt(200),
    "M": members_m(60),
    "L": members_l(150),
    "N": members_n(300),
}


# ======================================================================
# replay engine (same semantics as l3_master.replay)
# ======================================================================

def replay(m, path, track=False):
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
# T1: wide-grid replay, formula + inc match
# ======================================================================

def t1():
    log("T1 family wide-grid replay (state formula + exact inc)")
    res = {}
    for name in sorted(T1_GRIDS):
        grid = T1_GRIDS[name]
        gram = FAMILIES[name][1]
        ok = 0
        bad = []
        for (m, par, tgt) in grid:
            if not valid_state(tgt):
                bad.append(("invalid-target", m, par))
                continue
            r = replay(m, gram(par), track=True)
            if r is None:
                bad.append(("replay-fail", m, par))
                continue
            st, inc = r
            if st == tgt and inc == inc_of(tgt, m):
                ok += 1
            else:
                bad.append(("mismatch", m, par, st == tgt,
                            inc, inc_of(tgt, m)))
        res[name] = (len(grid), ok, bad)
        log("  %s: grid=%d ok=%d bad=%d" % (name, len(grid), ok, len(bad)))
        for b in bad[:6]:
            log("    BAD %s" % (b,))
    return res


# ======================================================================
# shared census/accounting context
# ======================================================================

class Ctx:
    def __init__(self):
        self.leftover = build_leftover()
        self.fam = fam_members_all()
        self.unc = self.leftover - self.fam
        self.r17 = set(unclassified())
        self.lad3 = ladder3_points()
        self.pvis = set()
        for r in range(1, 60):
            for d in range(1, 60):
                lo = r + 2 + (r + 1) * d
                if lo > MHI:
                    break
                for m in range(lo, MHI + 1):
                    if P_inc(m, r, d) <= 20 * m:
                        self.pvis.add((m, P_state(m, r, d)))
        self.cls = {}
        self.r3 = set()
        for m in range(1, MHI + 1):
            for st in census(m):
                if len(st) == 3:
                    c = al.classify(st, m)
                    if c is None:
                        self.r3.add((m, st))
                    else:
                        self.cls[(m, st)] = c

    def classify(self, m, st):
        if (m, st) in self.unc:
            return "residue67"
        if (m, st) in self.fam:
            return "covered106"
        if (m, st) in self.lad3:
            return "ladder"
        if (m, st) in self.pvis:
            return "P_vis"
        if (m, st) in self.cls:
            return "classified"
        if (m, st) in self.r3:
            return "R3-other"
        return "?"


# ======================================================================
# T2: census biconditional (natural domain, m <= 110)
# ======================================================================

def t2(ctx):
    log("T2 census biconditional, natural domains, m <= %d, cap 20m" % MHI)
    res = {}
    for name in sorted(FAMILIES):
        mit, gram = FAMILIES[name]
        mem = mit(MHI)
        fails = []
        vis = 0
        for (m, par, st) in mem:
            if not valid_state(st):
                continue
            inc = inc_of(st, m)
            seen = census(m)
            incens = st in seen
            if incens:
                vis += 1
                if seen[st] != inc:
                    fails.append(("incval", m, par, inc, seen[st]))
            if incens != (inc <= CAPMUL * m):
                fails.append(("bicond", m, par, inc, incens))
                continue
            if replay(m, gram(par)) != st:
                fails.append(("replay", m, par))
        res[name] = (len(mem), vis, fails)
        log("  %s: members=%d visible=%d failures=%d"
            % (name, len(mem), vis, len(fails)))
        for f in fails[:6]:
            log("    FAIL %s" % (f,))
    return res


# ======================================================================
# T3: visible-member classification
# ======================================================================

def t3(ctx):
    log("T3 visible-member classification (m <= 110)")
    res = {}
    for name in sorted(FAMILIES):
        mit, gram = FAMILIES[name]
        hist = {}
        r67 = []
        for (m, par, st) in mit(MHI):
            if not valid_state(st):
                continue
            inc = inc_of(st, m)
            if inc > CAPMUL * m:
                continue
            c = ctx.classify(m, st)
            hist[c] = hist.get(c, 0) + 1
            if c == "residue67":
                r67.append((m, par))
        res[name] = (hist, r67)
        log("  %s: %s" % (name, dict(sorted(hist.items()))))
        if r67:
            log("    residue67 members (m,par): %s" % (sorted(r67),))
    return res


# ======================================================================
# T4: sporadic coverage of the 16
# ======================================================================

def t4(ctx):
    log("T4 sporadic coverage: the 16 m<=4 residue states")
    spor = sorted((m, st) for (m, st) in ctx.unc if m <= 4)
    log("  sporadic count: %d" % len(spor))
    cover = {}
    for (m, st) in spor:
        hits = []
        # TB2 (K2320)
        for B in range(0, m):
            if tb2_m(B) == m and tb2_state(m, B) == st:
                if replay(m, tb2_grammar(B)) == st:
                    hits.append(("TB2", (B,)))
        # new families
        for name in sorted(FAMILIES):
            mit, gram = FAMILIES[name]
            for (mm, par, s2) in mit(MHI):
                if mm == m and s2 == st:
                    if replay(m, gram(par)) == st:
                        hits.append((name, par))
        # L0 degenerate witness: (0,1),(1,1) at m=1
        if m == 1 and st == ((-1, -1), (1, 1), (4, 5)):
            if replay(1, [(0, 1), (1, 1)]) == st:
                hits.append(("L0-degenerate", ()))
        cover[(m, st)] = hits
        log("  m=%d %s -> %s" % (m, [list(b) for b in st], hits))
    nofam = [k for k, v in cover.items() if not v]
    log("  uncovered: %d" % len(nofam))
    return spor, cover, nofam


# ======================================================================
# T5: full accounting of the 67
# ======================================================================

def t5(ctx, spor, cover):
    log("T5 full accounting of the 67 uncovered residue states")
    unc = ctx.unc
    assert len(unc) == 67, len(unc)
    # 17 (K2319/K2320 residue)
    r17 = ctx.r17
    assert len(r17) == 17, len(r17)
    assert r17 <= unc
    # TB2 members inside the 67: B=0,1 (m=2,4, inside the 16
    # sporadics) and B=2,3 (m=6,8, inside the 17)
    tb2all = set()
    for (m, st) in unc:
        for B in range(0, m):
            if tb2_m(B) == m and tb2_state(m, B) == st:
                tb2all.add((m, st))
    assert len(tb2all) == 4, tb2all
    tb2s = set((m, st) for (m, st) in tb2all if m <= 4)
    assert len(tb2s) == 2, tb2s
    assert tb2all - tb2s <= r17, sorted(tb2all - tb2s)
    # 34 DX/Ds
    dxm = set()
    dsm = set()
    for m in range(1, MHI + 1):
        for w in range(1, m + 1):
            rem = m - 3
            if rem - 4 * w < 0:
                break
            for p in range(2, rem // w - 1):
                for q in range((rem - w * (p + 2)) // 3 + 1):
                    if dx_m(w, p, q) != m:
                        continue
                    st = dx_state(m, w, p, q)
                    if valid_state(st) and inc_of(st, m) <= 20 * m:
                        dxm.add((m, st))
        if m >= 5 and (m - 5) % 3 == 0:
            t = (m - 5) // 3
            st = ds_state(m, t)
            if valid_state(st) and inc_of(st, m) <= 20 * m:
                dsm.add((m, st))
    dxds = (dxm | dsm) & unc
    log("  DX/Ds visible members: %d, in the 67: %d" % (len(dxm | dsm), len(dxds)))
    # the 14 genuine
    gen = unc - r17 - tb2s - dxds
    log("  17=%d TB2small=%d DX/Ds=%d genuine=%d"
        % (len(r17), len(tb2s), len(dxds), len(gen)))
    assert len(gen) == 14, len(gen)
    assert all(m <= 4 for (m, st) in gen)
    # disjointness
    sets = {"r17": r17, "tb2small": tb2s, "dxds": dxds, "genuine14": gen}
    keys = sorted(sets)
    for i in range(len(keys)):
        for jj in range(i + 1, len(keys)):
            ov = sets[keys[i]] & sets[keys[jj]]
            assert not ov, (keys[i], keys[jj], sorted(ov)[:3])
    log("  disjointness: OK (17+2+34+14 = %d)"
        % (len(r17) + len(tb2s) + len(dxds) + len(gen)))
    # T5b: internal accounting of the 17 (K2320 T4 re-verified)
    cover17 = {"DZ1": 0, "TB1*": 0, "TB2": 0, "MASTER": 0}
    for (m, st) in sorted(r17):
        fams = []
        for w in range(1, m + 1):
            for p in range(1, m + 1):
                if dz_m(w, p, 1) == m and dz_state(m, w, p, 1) == st:
                    if replay(m, dz_grammar(w, p)) == st:
                        fams.append("DZ1")
                if tb1s_m(w, p) == m and tb1s_state(m, w, p) == st:
                    if replay(m, tb1s_grammar(w, p)) == st:
                        fams.append("TB1*")
        for B in range(0, m):
            if tb2_m(B) == m and tb2_state(m, B) == st:
                if replay(m, tb2_grammar(B)) == st:
                    fams.append("TB2")
        for E in range(5, 2 * m):
            for p in range(E - 2, m + 1):
                for w in range(1, m + 1):
                    for pi in range(0, m + 1):
                        if master_m(w, p, E, pi) != m:
                            continue
                        if master_state(m, p, w, E, pi) == st:
                            if replay(m, master_grammar(p, w, E, pi)) == st:
                                fams.append("MASTER")
        fs = sorted(set(fams))
        assert len(fs) == 1, (m, st, fs)
        cover17[fs[0]] += 1
    log("  T5b the 17: %s (sum=%d)" % (cover17, sum(cover17.values())))
    assert cover17 == {"DZ1": 4, "TB1*": 4, "TB2": 2, "MASTER": 7}, cover17
    # coverage of the 14
    infam = 0
    deg = 0
    for (m, st) in sorted(gen):
        fams = [h[0] for h in cover[(m, st)]]
        assert fams, (m, st)
        if "L0-degenerate" in fams:
            deg += 1
        else:
            infam += 1
    log("  of the 14: in infinite families: %d, degenerate (S2): %d"
        % (infam, deg))
    return r17, tb2s, dxds, gen, cover17


# ======================================================================
# T6: off-domain audit
# ======================================================================

def t6(ctx):
    log("T6 off-domain audit (3-block finals outside natural domains)")
    audits = [
        ("G1", lambda k, m: [(0, 0)] + [(1, 2)] * k, lambda k: g1_m(k),
         lambda k, m: g1_state(m, k), [(k, m) for k in range(1, 51)
                                       for m in range(1, 51) if m != g1_m(k)]),
        ("G2", lambda k, m: [(0, 1)] + [(1, 2)] * k, lambda k: g2_m(k),
         lambda k, m: g2_state(m, k), [(k, m) for k in range(0, 51)
                                       for m in range(1, 51) if m != g2_m(k)]),
        ("L", lambda a, m: [(0, 1)] + [(1, 1)] * a, lambda a: l_m(a),
         lambda a, m: l_state(m, a), [(a, m) for a in range(1, 26)
                                       for m in range(1, 51) if m != l_m(a)]),
        ("N", lambda k, m: [(0, 0), (0, 1)] + [(1, 2)] * k, lambda k: k + 2,
         None, [(k, m) for k in range(2, 51, 2)
                for m in range(1, 51) if m != k + 2]),
        ("JP", lambda a, m: [(1, 1)] * a + [(1, 2)],
         lambda a: (2 * a + 1) // 3 if (2 * a + 1) % 3 == 0 else None,
         None, [(a, m) for a in range(1, 41) for m in range(1, 51)
                if not ((2 * a + 1) % 3 == 0 and m == (2 * a + 1) // 3)]),
        ("KT", lambda a, m: [(1, 1)] * a + [(1, 2), (1, 3)],
         lambda a: (2 * a + 2) // 3 if (2 * a + 2) % 3 == 0 else None,
         None, [(a, m) for a in range(1, 41) for m in range(1, 51)
                if not ((2 * a + 2) % 3 == 0 and m == (2 * a + 2) // 3)]),
    ]
    res = {}
    for (name, gram, mstar, _f, pts) in audits:
        n3 = 0
        vis = 0
        incens = 0
        hist = {}
        r67 = []
        for (par, m) in pts:
            st = replay(m, gram(par, m))
            if st is None or len(st) != 3:
                continue
            n3 += 1
            if m > MHI:
                continue
            inc = inc_of(st, m)
            if inc > CAPMUL * m:
                continue
            vis += 1
            incens += 1 if st in census(m) else 0
            c = ctx.classify(m, st)
            hist[c] = hist.get(c, 0) + 1
            if c == "residue67":
                r67.append((par, m))
        res[name] = (n3, vis, incens, hist, r67)
        log("  %s: off-diag 3-block=%d visible=%d in-census=%d %s"
            % (name, n3, vis, incens, dict(sorted(hist.items()))))
        if r67:
            log("    residue67 hits (par,m): %s" % (sorted(r67),))
    # off-domain interval families
    n3 = vis = 0
    hist = {}
    for a in range(1, 41):
        for m in range(1, 41):
            if h_ok(a, m):
                continue
            st = replay(m, h_grammar(a))
            if st is None or len(st) != 3:
                continue
            n3 += 1
            inc = inc_of(st, m)
            if inc > CAPMUL * m:
                continue
            vis += 1
            c = ctx.classify(m, st)
            hist[c] = hist.get(c, 0) + 1
    res["H-offdomain"] = (n3, vis, None, hist, [])
    log("  H off-domain: 3-block=%d visible=%d %s"
        % (n3, vis, dict(sorted(hist.items()))))
    n3 = vis = 0
    hist = {}
    for a in range(1, 9):
        for c in range(1, 9):
            for m in range(1, 41):
                if j_ok(a, c, m):
                    continue
                st = replay(m, j_grammar(a, c))
                if st is None or len(st) != 3:
                    continue
                n3 += 1
                inc = inc_of(st, m)
                if inc > CAPMUL * m:
                    continue
                vis += 1
                cc = ctx.classify(m, st)
                hist[cc] = hist.get(cc, 0) + 1
    res["J-offdomain"] = (n3, vis, None, hist, [])
    log("  J off-domain: 3-block=%d visible=%d %s"
        % (n3, vis, dict(sorted(hist.items()))))
    n3 = vis = 0
    hist = {}
    for m in range(1, 31):
        for p in range(1, 61):
            if m_ok(p, m):
                continue
            st = replay(m, m_grammar(p))
            if st is None or len(st) != 3:
                continue
            n3 += 1
            inc = inc_of(st, m)
            if inc > CAPMUL * m:
                continue
            vis += 1
            c = ctx.classify(m, st)
            hist[c] = hist.get(c, 0) + 1
    res["M-offdomain"] = (n3, vis, None, hist, [])
    log("  M off-domain: 3-block=%d visible=%d %s"
        % (n3, vis, dict(sorted(hist.items()))))
    return res


# ======================================================================

def main():
    log("== l3_spor.py: sporadic residue families ==")
    r = {}
    r["t1"] = t1()
    ctx = Ctx()
    log("  leftover=%d uncovered(67)=%d r17=%d"
        % (len(ctx.leftover), len(ctx.unc), len(ctx.r17)))
    r["t2"] = t2(ctx)
    r["t3"] = t3(ctx)
    spor, cover, nofam = t4(ctx)
    r["t4"] = {"sporadic": len(spor), "uncovered": len(nofam)}
    r17, tb2s, dxds, gen, cover17 = t5(ctx, spor, cover)
    r["t5"] = {"r17": len(r17), "tb2small": len(tb2s),
               "dxds": len(dxds), "genuine": len(gen),
               "cover17": cover17}
    r["t6"] = t6(ctx)
    out = {
        "t1": {k: {"grid": v[0], "ok": v[1], "bad": len(v[2])}
               for k, v in r["t1"].items()},
        "t2": {k: {"members": v[0], "visible": v[1],
                   "failures": len(v[2])} for k, v in r["t2"].items()},
        "t3": {k: {"hist": v[0], "residue67": len(v[1])}
               for k, v in r["t3"].items()},
        "t4": r["t4"],
        "t5": r["t5"],
        "t6": {k: {"n3": v[0], "visible": v[1], "in_census": v[2],
                   "hist": v[3], "residue67_hits": v[4]}
               for k, v in r["t6"].items()},
    }
    jpath = os.path.join(KIT, "..", "output", "spor-log.json")
    with open(jpath, "w") as f:
        json.dump(out, f, indent=1)
    print("wrote %s" % jpath)


if __name__ == "__main__":
    main()
