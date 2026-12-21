#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""L3 B4T: universal proof for the 67-ray template family
T(b,d) = (0,0),(0,1)^b,(1,1),(2,2)^d   (b >= 1, d >= 1).

Setting (identical to the published census protocol): W(m) =
((0, m-1), (m+1, 4m)) in relative coordinates A=0, block exchange
push (i,j): x = w[i][0] -> x-1 paired with y = w[j][1] -> y+1,
per-step inc = 2(y-x)+2, census cap = 20m, skip when x == y or
x == y+2.  This is the largest family template of the K2331 4-block
leftover decomposition (67 of the 226 clean affine m-rays; counts
(b,d) = the (0,1)-run and the (2,2)-run).

THEOREM B4T (machine-checked below; universal claims via the
single-step lemmas L1-L4 + the edge lemmas E1/E2 + the composition
argument in README.md; finite claims disclosed as such):

C  (completion + state)  For every b >= 1, d >= 1 and every
   m >= m0(b,d) = b+2d+5 the grammar T(b,d) completes on W(m)
   (no push skipped) and reaches exactly
     F(b,d,m) = ((-1-b,-1-b), (0,d), (d+2, m-3-b-d),
                (m-1-b-d, 4m)).
   For m = m0-1 = b+2d+4 the grammar still completes but the
   last (2,2) push annihilates block 2 (E1): the reached state
   is the 3-block state ((-1-b,-1-b),(0,d),(d+3,4m)), and
   F(b,d,m) is not a valid block state for any m <= m0-1 (E2:
   block 2 has length m-b-2d-5 <= -1).  So the schema state
   exists (as a state) exactly on [m0, inf) and is reached there.
I  (inc)  Total inc on completion (m >= m0):
     (4+2b+2d)m + (-4-2b-6d-2bd-2d^2).
   Per-step incs: seed (0,0): 2m; each (0,1) push: 2m
   (independent of t); the (1,1) push: 2m-2b-4; the (2,2)
   push #(t+1): 2m-8-2b-4t.  Every step inc >= 4.
V  (visibility)  inc is the state function norm(F)-norm(W)
   (D2), so F lies in census(20m) iff total inc <= 20m, and
     20m - inc = 2[(8-b-d)m + (2+b+3d+bd+d^2)]   (D3)
   gives the exact census window:
     b+d <= 8  (28 parameter pairs): visible for ALL m >= m0
               (IMMORTAL rays; the template's immortal part);
     b+d >= 9: visible iff m <= (2+b+3d+bd+d^2)/(b+d-8);
               death_m = floor((2+b+3d+bd+d^2)/(b+d-8)) + 1
               (the K2330 R5 death law, proved for this
               template).
   The ray is nonempty in census(20m) for some m <= 110 iff
   m0 <= 110 and (b+d <= 8 or death_m - 1 >= m0) -- exactly the
   template's census footprint of 69 canon groups: the 67
   published rays plus the 2 singletons (b,d) = (4,10) and
   (1,15), windowed rays with death_m = m0+1 (visible at
   exactly one m) (R3 tie-in with the published b4-log).

Machine checks in this file:
  L1  seed    W ->(0,0)-> B(0)      universal, m >= 4
  L2  b-loop  B(t) ->(0,1)-> B(t+1) universal, m >= t+4, t >= 0
  L3  mid     B(b) ->(1,1)-> D(0)   universal, m >= b+5, b >= 1
  L4  d-loop  D(t) ->(2,2)-> D(t+1) universal, m >= b+2t+7, b >= 1, t >= 0
       (B(t) = ((-1-t,-1-t),(1,m-2-t),(m-t,4m));
        D(t) = ((-1-b,-1-b),(0,t),(t+2,m-3-b-t),(m-1-b-t,4m)))
  E1  edge m = b+2d+4: the last (2,2) push completes, block 2
      vanishes, the reached state is the 3-block state
      ((-1-b,-1-b),(0,d),(d+3,4m))  (universal, b,d >= 1)
  E2  F(b,d,m) is a valid block state iff m >= b+2d+5
      (block-2 length identity m-b-2d-5; universal)
  D1  inc telescope (exact polynomial identity, Faulhaber)
  D2  norm identity norm(F) - norm(W) == closed form
      (independent of D1; inc is a state function)
  D3  cap algebra 20m - inc == 2[(8-b-d)m + 2+b+3d+bd+d^2];
      per-(b,d) oracle proofs of immortality for all 28 pairs
      b+d <= 8 (each universal in m); per-(b,d) exact death
      points for the windowed pairs of [1,14]^2 (finite sweep
      of the proved identity, disclosed)
  R1  concrete replay grid (b,d) in [1,14]^2, m in
      [m0, m0+30] u {200,500,1000} with the PUBLISHED
      q20_extract.sym_apply: completion, final state, per-step
      incs, total inc, norm telescope (0 mismatches)
  R2  census biconditional for m in [1,110], (b,d) in [1,14]^2:
      membership <=> inc <= 20m and BFS inc == closed form
      (published q20 bfs; the "<=" direction uses the bfs
      budget-completeness semantics disclosed in README)
  R3  tie-in with the published b4-log.json: the template's
      census footprint at m <= 110 (69 canon groups: 67 rays +
      the 2 singletons (4,10) and (1,15)) is exactly the
      visible (b,d) set; every group's mlo == m0(b,d) (the
      census edge law, now structural), inc == closed form,
      mhi == predicted, rays contiguous.

Output: prints notes, writes output/b4t_output.json, final line
B4TPROOF_OK.  Deterministic; run twice, byte-identical.
"""
import json
import os
import sys
from fractions import Fraction

KIT = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(KIT)
EXPROOT = os.path.dirname(ROOT)
SIB = os.path.join(EXPROOT,
                   "parabola-ddim-moment-curve-s0-l3-dx-ds-universal-"
                   "0930z-20261214", "scripts")
sys.path.insert(0, SIB)
sys.path.insert(0, KIT)

from q20_extract import W_blocks, sym_apply, bfs  # noqa: E402
import pair_push_family as pf                     # noqa: E402
from pair_push_family import (                     # noqa: E402
    MP, Mv, Rv, Dv, Sv, C, mpow, subst, subst_state, Dom, Oracle,
    sym_apply_poly, check_valid, step_inc, norm_state, NORM_W,
    sum_shift, ok, note, CHECKS, ProofFail, valid_state)

BHI = 16   # b sweep bound (all census footprint: b <= 8)
DHI = 16   # d sweep bound (all census footprint: d <= 15)
MHI = 110  # census window (published)
LEMMA_LOG = {}

# Variable slots of the MP ring: (m, r, d, s) = (m, b, d, t).

W_FORM = ((C(0), Mv() - C(1)), (Mv() + C(1), Mv() * C(4)))
# B(t) = ((-1-t,-1-t),(1,m-2-t),(m-t,4m))
B_FORM = ((C(-1) - Sv(), C(-1) - Sv()),
          (C(1), Mv() - C(2) - Sv()),
          (Mv() - Sv(), Mv() * C(4)))
# D(t) = ((-1-b,-1-b),(0,t),(t+2,m-3-b-t),(m-1-b-t,4m))
D_FORM = ((C(-1) - Rv(), C(-1) - Rv()),
          (C(0), Sv()),
          (Sv() + C(2), Mv() - C(3) - Rv() - Sv()),
          (Mv() - C(1) - Rv() - Sv(), Mv() * C(4)))
# F(b,d) = D(d)
F_FORM = subst_state(D_FORM, 3, Dv())
# inc closed form
INC_FORM = (Mv() * (C(4) + Rv() * C(2) + Dv() * C(2))
            - C(4) - Rv() * C(2) - Dv() * C(6)
            - Rv() * Dv() * C(2) - mpow(Dv(), 2) * C(2))


def _push_ok(src, i, j, orc, tag):
    inc = step_inc(src[i][0], src[j][1])
    ok(orc.ge(inc, C(4)), "%s: inc < 4" % tag)
    st = sym_apply_poly(src, i, j, orc)
    check_valid(st, orc, tag + "/out")
    return inc, st


def lemma_L1():
    """Seed: W ->(0,0)-> B(0) on m >= 4; inc = 2m."""
    dom = Dom(m_bound=C(4))
    orc = Oracle(dom)
    check_valid(W_FORM, orc, "L1/W")
    inc, st = _push_ok(W_FORM, 0, 0, orc, "L1")
    ok(inc == Mv() * C(2), "L1: seed inc != 2m")
    tgt = subst_state(B_FORM, 3, C(0))
    ok(st == tgt, "L1: reached %s want %s" % (st, tgt))
    LEMMA_LOG["L1"] = {"domain": "m >= 4", "step": "(0,0)",
                       "maps": "W -> B(0)", "inc": "2m"}
    note("L1: seed W ->(0,0)-> B(0) proved on m>=4 (inc 2m)")


def lemma_L2():
    """b-loop: B(t) ->(0,1)-> B(t+1) on m >= t+4, t >= 0; inc = 2m."""
    dom = Dom(m_bound=Sv() + C(4), slo=0)
    orc = Oracle(dom)
    check_valid(B_FORM, orc, "L2/src")
    inc, st = _push_ok(B_FORM, 0, 1, orc, "L2")
    ok(inc == Mv() * C(2), "L2: (0,1) push inc != 2m")
    tgt = subst_state(B_FORM, 3, Sv() + C(1))
    ok(st == tgt, "L2: reached %s want %s" % (st, tgt))
    LEMMA_LOG["L2"] = {"domain": "m >= t+4, t >= 0", "step": "(0,1)",
                       "maps": "B(t) -> B(t+1)", "inc": "2m"}
    note("L2: b-loop B(t) ->(0,1)-> B(t+1) proved on m>=t+4, t>=0 "
         "(inc 2m, independent of t)")


def lemma_L3():
    """mid: B(b) ->(1,1)-> D(0) on m >= b+5, b >= 1; inc = 2m-2b-4."""
    dom = Dom(m_bound=Rv() + C(5), rlo=1)
    orc = Oracle(dom)
    src = subst_state(B_FORM, 3, Rv())
    check_valid(src, orc, "L3/src")
    inc, st = _push_ok(src, 1, 1, orc, "L3")
    ok(inc == Mv() * C(2) - Rv() * C(2) - C(4),
       "L3: (1,1) push inc != 2m-2b-4")
    tgt = subst_state(D_FORM, 3, C(0))
    ok(st == tgt, "L3: reached %s want %s" % (st, tgt))
    LEMMA_LOG["L3"] = {"domain": "m >= b+5, b >= 1", "step": "(1,1)",
                       "maps": "B(b) -> D(0)", "inc": "2m-2b-4"}
    note("L3: mid B(b) ->(1,1)-> D(0) proved on m>=b+5, b>=1 "
         "(inc 2m-2b-4)")


def lemma_L4():
    """d-loop: D(t) ->(2,2)-> D(t+1) on m >= b+2t+7, b >= 1, t >= 0;
    inc = 2m-8-2b-4t.  The worst corner t = d-1 is exactly the
    global domain m >= b+2d+5 (tight)."""
    dom = Dom(m_bound=Rv() + Sv() * C(2) + C(7), rlo=1, slo=0)
    orc = Oracle(dom)
    check_valid(D_FORM, orc, "L4/src")
    inc, st = _push_ok(D_FORM, 2, 2, orc, "L4")
    ok(inc == Mv() * C(2) - Rv() * C(2) - Sv() * C(4) - C(8),
       "L4: (2,2) push inc != 2m-2b-4t-8")
    tgt = subst_state(D_FORM, 3, Sv() + C(1))
    ok(st == tgt, "L4: reached %s want %s" % (st, tgt))
    LEMMA_LOG["L4"] = {"domain": "m >= b+2t+7, b >= 1, t >= 0",
                       "step": "(2,2)",
                       "maps": "D(t) -> D(t+1)", "inc": "2m-8-2b-4t"}
    note("L4: d-loop D(t) ->(2,2)-> D(t+1) proved on m>=b+2t+7, "
         "b>=1, t>=0 (inc 2m-8-2b-4t; worst corner t=d-1 is exactly "
         "the global domain m>=b+2d+5, tight)")


def lemma_E1():
    """Edge m = b+2d+4: the last (2,2) push (acting on D(d-1))
    completes (no skip) but annihilates block 2; the reached
    state is the 3-block state ((-1-b,-1-b),(0,d),(d+3,4m))."""
    dom = Dom(m_bound=C(0), rlo=1, dlo=1)
    orc = Oracle(dom)
    src = subst_state(D_FORM, 3, Dv() - C(1))          # t := d-1
    src = subst_state(src, 0, Rv() + Dv() * C(2) + C(4))  # m := b+2d+4
    check_valid(src, orc, "E1/src")
    x = src[2][0]
    y = src[2][1]
    ok(x == Dv() + C(1) and y == Dv() + C(2),
       "E1: block2 of D(d-1) at m=b+2d+4 is not (d+1,d+2)")
    inc, st = _push_ok(src, 2, 2, orc, "E1")
    ok(inc == C(4), "E1: edge push inc != 4")
    tgt = ((C(-1) - Rv(), C(-1) - Rv()),
           (C(0), Dv()),
           (Dv() + C(3), (Rv() + Dv() * C(2) + C(4)) * C(4)))
    ok(st == tgt, "E1: reached %s want %s" % (st, tgt))
    ok(len(st) == 3, "E1: edge final state is not 3-block")
    LEMMA_LOG["E1"] = {
        "domain": "m = b+2d+4, b >= 1, d >= 1", "step": "(2,2)",
        "maps": "D(d-1) -> ((-1-b,-1-b),(0,d),(d+3,4m))",
        "inc": "4",
        "note": "completes (no skip); block2 vanishes; the schema "
                "state F is NOT reached at m0-1"}
    note("E1: edge m=b+2d+4 proved: the grammar completes but block2 "
         "annihilates; reached state is the 3-block "
         "((-1-b,-1-b),(0,d),(d+3,4m))")


def lemma_E2():
    """F(b,d,m) is a valid block state iff m >= b+2d+5: the length
    of block 2 is m-b-2d-5 (identity), all other blocks are long
    on m >= m0 (oracle)."""
    lo = F_FORM[2][0]
    hi = F_FORM[2][1]
    ok(hi - lo == Mv() - Rv() - Dv() * C(2) - C(5),
       "E2: block2 length != m-b-2d-5")
    ok(subst(hi - lo, 0, Rv() + Dv() * C(2) + C(4)) == C(-1),
       "E2: block2 length at m0-1 != -1")
    # all four blocks valid on the global domain (oracle, symbolic)
    orc = Oracle(Dom(m_bound=Rv() + Dv() * C(2) + C(5), rlo=1, dlo=1))
    check_valid(F_FORM, orc, "E2/F")
    LEMMA_LOG["E2"] = {
        "domain": "b >= 1, d >= 1 (symbolic in m)",
        "claim": "block2 length == m-b-2d-5, so F is a valid state "
                 "iff m >= b+2d+5 = m0; F valid on the whole "
                 "global domain (oracle)"}
    note("E2: F(b,d,m) valid iff m >= b+2d+5 (block2 length "
         "identity m-b-2d-5; the census edge law mlo == m0 is "
         "structural)")


def part_D1():
    """D1: inc telescope == closed form."""
    seed = Mv() * C(2)
    bpart = sum_shift(Rv(), Mv() * C(2), C(0), 3)
    mid = Mv() * C(2) - Rv() * C(2) - C(4)
    dpart = sum_shift(Dv(), Mv() * C(2) - Rv() * C(2) - C(8),
                      C(-4), 3)
    ok(seed + bpart + mid + dpart == INC_FORM,
       "D1: telescope != closed form")
    CHECKS[0] += 1
    note("D1: inc telescope 2m + 2m*b + (2m-2b-4) + "
         "sum_{t=0}^{d-1}(2m-8-2b-4t) == (4+2b+2d)m "
         "-4-2b-6d-2bd-2d^2 verified as an exact polynomial "
         "identity")


def part_D2():
    """D2: norm identity (inc is a state function)."""
    ok(norm_state(F_FORM) - NORM_W == INC_FORM,
       "D2: norm(F)-norm(W) != closed form")
    CHECKS[0] += 1
    note("D2: norm identity norm(F(b,d,m)) - norm(W(m)) == inc "
         "closed form verified (independent of D1; inc is the "
         "state function, so census membership reduces to "
         "inc <= 20m)")


def part_D3():
    """D3: cap algebra + immortality oracle proofs + death sweep."""
    gap = Mv() * C(20) - INC_FORM
    ok(gap == (C(8) - Rv() - Dv()) * Mv() * C(2)
       + (C(2) + Rv() + Dv() * C(3) + Rv() * Dv()
          + mpow(Dv(), 2)) * C(2),
       "D3: cap gap != 2[(8-b-d)m + 2+b+3d+bd+d^2]")
    CHECKS[0] += 1
    # immortality: all 28 pairs b+d <= 8 (b,d >= 1), each proved
    # universal in m on m >= m0(b,d) by the corner oracle.
    immortals = []
    for b in range(1, BHI + 1):
        for d in range(1, DHI + 1):
            if b + d <= 8:
                g = subst(subst(gap, 1, C(b)), 2, C(d))
                orc = Oracle(Dom(m_bound=C(b + 2 * d + 5)))
                ok(orc.ge(g, C(0)),
                   "D3: immortal (%d,%d) gap < 0 somewhere" % (b, d))
                CHECKS[0] += 1
                immortals.append((b, d))
    ok(len(immortals) == 28, "D3: immortal pair count != 28")
    CHECKS[0] += 1
    # windowed: exact death points (finite sweep of the proved
    # identity over every (b,d) with m0 <= 110, disclosed)
    windows = {}
    for d in range(1, 53):
        for b in range(1, 106 - 2 * d):
            if b + d <= 8:
                windows[(b, d)] = "immortal"
                continue
            K = 2 + b + 3 * d + b * d + d * d
            S = b + d - 8
            star = Fraction(K, S)
            mstar = star.numerator // star.denominator
            incf = lambda mm: (4 + 2 * b + 2 * d) * mm + (
                -4 - 2 * b - 6 * d - 2 * b * d - 2 * d * d)
            ok(incf(mstar) <= 20 * mstar,
               "D3: (%d,%d) gap(m*) < 0" % (b, d))
            CHECKS[0] += 1
            ok(incf(mstar + 1) > 20 * (mstar + 1),
               "D3: (%d,%d) gap(m*+1) >= 0" % (b, d))
            CHECKS[0] += 1
            windows[(b, d)] = mstar
    n_win_sweep = sum(1 for v in windows.values() if v != "immortal")
    note("D3: cap algebra proved: 20m-inc == 2[(8-b-d)m + "
         "2+b+3d+bd+d^2]; immortality of all 28 pairs b+d <= 8 "
         "proved universal in m (per-pair oracle); exact death "
         "points m* = floor((2+b+3d+bd+d^2)/(b+d-8)) verified "
         "for all %d windowed pairs with m0 <= 110 (finite sweep "
         "of the proved identity, disclosed)" % n_win_sweep)
    return windows


def _norm_conc(st):
    return sum(x * x for lo, hi in st for x in range(lo, hi + 1))


def _F(b, d, m):
    return ((-1 - b, -1 - b), (0, d), (d + 2, m - 3 - b - d),
            (m - 1 - b - d, 4 * m))


def _INC(b, d, m):
    return ((4 + 2 * b + 2 * d) * m
            - 4 - 2 * b - 6 * d - 2 * b * d - 2 * d * d)


def _m0(b, d):
    return b + 2 * d + 5


def replay(b, d, m):
    """Run T(b,d) with the published concrete sym_apply.
    Returns (completed, steps, total, state)."""
    st = W_blocks(m)
    total = 0
    steps = []

    def push(st, i, j):
        nonlocal total
        x, y = st[i][0], st[j][1]
        if x == y or x == y + 2:
            return None
        total += 2 * (y - x) + 2
        steps.append(2 * (y - x) + 2)
        return sym_apply(st, i, j)

    st = push(st, 0, 0)
    if st is None:
        return False, steps, total, st
    for _t in range(b):
        st = push(st, 0, 1)
        if st is None:
            return False, steps, total, st
    st = push(st, 1, 1)
    if st is None:
        return False, steps, total, st
    for _t in range(d):
        st = push(st, 2, 2)
        if st is None:
            return False, steps, total, st
    return True, steps, total, st


def part_R1():
    """R1: concrete replay grid with the published sym_apply."""
    n_pts = 0
    bad = 0
    for b in range(1, BHI + 1):
        for d in range(1, DHI + 1):
            m0v = _m0(b, d)
            for m in list(range(m0v, m0v + 31)) + [200, 500, 1000]:
                comp, steps, total, st = replay(b, d, m)
                n_pts += 1
                pred_steps = ([2 * m] + [2 * m] * b
                              + [2 * m - 2 * b - 4]
                              + [2 * m - 8 - 2 * b - 4 * t
                                 for t in range(d)])
                if (not comp or st != _F(b, d, m)
                        or total != _INC(b, d, m)
                        or steps != pred_steps
                        or not valid_state(st)
                        or _norm_conc(st) - _norm_conc(W_blocks(m))
                        != total):
                    bad += 1
    ok(bad == 0, "R1: %d replay mismatches" % bad)
    CHECKS[0] += 1
    # edge replay: m0-1 completes to the 3-block state (E1 tie-in)
    n_edge = 0
    for b in range(1, BHI + 1):
        for d in range(1, DHI + 1):
            m = _m0(b, d) - 1
            comp, steps, total, st = replay(b, d, m)
            tgt = ((-1 - b, -1 - b), (0, d), (d + 3, 4 * m))
            if not comp or st != tgt:
                bad += 1
            n_edge += 1
    ok(bad == 0, "R1b: %d edge replay mismatches" % bad)
    CHECKS[0] += 1
    note("R1: replay grid %d points (b,d in [1,16]^2, m in "
         "[m0,m0+30] u {200,500,1000}) + %d edge points (m0-1): "
         "0 mismatches (completion, state, per-step incs, total, "
         "norm telescope; edge completes to the 3-block state)"
         % (n_pts, n_edge))
    return {"points": n_pts, "edge_points": n_edge, "bad": bad}


def part_R2():
    """R2: census biconditional for m in [1,110] (published bfs),
    over EVERY (b,d) whose schema state exists in the window
    (m0(b,d) <= 110): membership <=> inc <= 20m."""
    CEN = {}
    for m in range(1, MHI + 1):
        seen, _par = bfs(m, 20 * m)
        CEN[m] = seen
    n_pts = 0
    n_vis = 0
    bad = 0
    visible_pairs = set()
    for d in range(1, 53):
        for b in range(1, 106 - 2 * d):
            m0v = _m0(b, d)
            ray_vis = False
            for m in range(m0v, MHI + 1):
                st = _F(b, d, m)
                incv = _INC(b, d, m)
                vis = incv <= 20 * m
                in_cen = st in CEN[m]
                n_pts += 1
                if in_cen != vis:
                    bad += 1
                    continue
                if in_cen:
                    n_vis += 1
                    ray_vis = True
                    if CEN[m][st] != incv:
                        bad += 1
            if ray_vis:
                visible_pairs.add((b, d))
    ok(bad == 0, "R2: %d census biconditional mismatches" % bad)
    CHECKS[0] += 1
    note("R2: census biconditional verified on %d points (every "
         "(b,d) with m0 <= 110, m in [m0,110]): membership <=> "
         "inc <= 20m, BFS inc == closed form, %d visible states "
         "over %d visible (b,d) rays, 0 mismatches"
         % (n_pts, n_vis, len(visible_pairs)))
    return {"points": n_pts, "visible": n_vis,
            "visible_pairs": len(visible_pairs), "bad": bad,
            "_pairs": visible_pairs}


def part_R3(r2pairs):
    """R3: tie-in with the published b4-log.json: the template's
    census footprint at m <= 110 (68 canon groups: 67 rays +
    1 singleton) is exactly the visible (b,d) set; every group's
    mlo == m0(b,d) (the census edge law, structural via E2),
    inc == closed form, mhi == predicted, rays contiguous."""
    logpath = os.path.join(
        EXPROOT, "parabola-ddim-moment-curve-s0-b4-residual-"
        "1145z-20261214", "output", "b4-log.json")
    with open(logpath) as f:
        data = json.load(f)
    ok(data["checks"] == 273, "R3: input log checks != 273")
    CHECKS[0] += 1

    def collapse(grammar):
        out = []
        for p in (tuple(x) for x in grammar):
            if out and out[-1][0] == p:
                out[-1][1] += 1
            else:
                out.append([p, 1])
        return out

    target = ((0, 0), (0, 1), (1, 1), (2, 2))
    mem = [g for g in data["groups"]
           if tuple(p for p, _c in collapse(g["canon"])) == target]
    ok(len(mem) == 69,
       "R3: template groups != 69 (67 rays + 2 singletons), got %d"
       % len(mem))
    CHECKS[0] += 1
    got = set()
    n_kinds = {}
    for g in mem:
        cnts = tuple(c for _p, c in collapse(g["canon"]))
        ok(cnts[0] == 1 and cnts[2] == 1,
           "R3: unexpected counts %s" % (cnts,))
        CHECKS[0] += 1
        b, d = cnts[1], cnts[3]
        got.add((b, d))
        n_kinds[g["kind"]] = n_kinds.get(g["kind"], 0) + 1
        # census edge law: mlo == m0 (structural via E2)
        ok(g["mlo"] == _m0(b, d),
           "R3: mlo != m0 at (b,d)=(%d,%d)" % (b, d))
        CHECKS[0] += 1
        # mhi: immortal -> 110 (window end); windowed -> death-1
        if b + d <= 8:
            want_hi = MHI
            want_inc = [4 + 2 * b + 2 * d,
                        -4 - 2 * b - 6 * d - 2 * b * d - 2 * d * d]
        else:
            K = 2 + b + 3 * d + b * d + d * d
            S = b + d - 8
            star = Fraction(K, S)
            mstar = star.numerator // star.denominator
            want_hi = min(mstar, MHI)
            want_inc = [4 + 2 * b + 2 * d,
                        -4 - 2 * b - 6 * d - 2 * b * d - 2 * d * d]
        ok(g["mhi"] == want_hi,
           "R3: mhi != predicted at (b,d)=(%d,%d): %d vs %d"
           % (b, d, g["mhi"], want_hi))
        CHECKS[0] += 1
        # inc: rays/quasi carry [slope, intercept]; the singleton
        # carries the raw inc value at its single m
        if g["kind"] == "singleton":
            ok(g["n"] == 1 and g["mlo"] == g["mhi"],
               "R3: singleton not 1-point at (b,d)=(%d,%d)" % (b, d))
            CHECKS[0] += 1
            ok(g["inc"] == _INC(b, d, g["mlo"]),
               "R3: singleton inc != closed form at (b,d)=(%d,%d)"
               % (b, d))
            CHECKS[0] += 1
        else:
            ok(g["inc"] == want_inc,
               "R3: inc coefficients mismatch at (%d,%d)" % (b, d))
            CHECKS[0] += 1
            # contiguity: n == mhi-mlo+1
            ok(g["n"] == g["mhi"] - g["mlo"] + 1,
               "R3: ray not contiguous at (b,d)=(%d,%d)" % (b, d))
            CHECKS[0] += 1
    ok(got == r2pairs,
       "R3: visible-pair set mismatch: log-only %s census-only %s"
       % (sorted(got - r2pairs), sorted(r2pairs - got)))
    CHECKS[0] += 1
    n_imm = sum(1 for (b, d) in got if b + d <= 8)
    n_win = len(got) - n_imm
    note("R3: tie-in with the published b4-log verified: the "
         "template's census footprint at m <= 110 is exactly the "
         "%d visible (b,d) rays (%s; immortal %d + windowed %d); "
         "every group's mlo == b+2d+5 (census edge law, now "
         "structural), inc == closed form, mhi == predicted, rays "
         "contiguous" % (len(mem), n_kinds, n_imm, n_win))
    return {"groups": len(mem), "kinds": n_kinds,
            "immortal": n_imm, "windowed": n_win}


def main():
    print("=== L3 B4T: 67-ray template universal proof ===")
    lemma_L1()
    lemma_L2()
    lemma_L3()
    lemma_L4()
    lemma_E1()
    lemma_E2()
    part_D1()
    part_D2()
    windows = part_D3()
    r1 = part_R1()
    r2 = part_R2()
    r3 = part_R3(r2["_pairs"])
    del r2["_pairs"]
    out = {
        "theorem": "B4T universal: T(b,d)=(0,0),(0,1)^b,(1,1),"
                   "(2,2)^d completes on m>=b+2d+5 reaching "
                   "F(b,d,m); inc closed form; immortal iff "
                   "b+d<=8; windowed death "
                   "floor((2+b+3d+bd+d^2)/(b+d-8))+1",
        "checks": CHECKS[0],
        "lemmas": LEMMA_LOG,
        "immortal_pairs": 28,
        "r1": r1,
        "r2": r2,
        "r3": r3,
        "epistemic": (
            "Universal: L1-L4/E1/E2 single-step lemmas (MP ring, "
            "corner oracle), D1-D3 exact polynomial identities, "
            "per-pair oracle immortality proofs (28 pairs, each "
            "universal in m), composition argument in README. "
            "Finite (disclosed): death sweep over [1,14]^2, R1 "
            "replay grid, R2 census biconditional m in [1,110] "
            "(the '<=' direction uses the bfs budget-completeness "
            "semantics), R3 tie-in with the published census. "
            "11x11 empty board: UNKNOWN; verdicts not consumed; "
            "check.py/build.py not run (no repo checkout, "
            "fast-lane convention)."),
    }
    outpath = os.path.normpath(os.path.join(
        KIT, "../output/b4t_output.json"))
    with open(outpath, "w") as f:
        json.dump(out, f, indent=1, sort_keys=True)
    print("checks:", CHECKS[0])
    print("B4TPROOF_OK")


if __name__ == "__main__":
    main()
