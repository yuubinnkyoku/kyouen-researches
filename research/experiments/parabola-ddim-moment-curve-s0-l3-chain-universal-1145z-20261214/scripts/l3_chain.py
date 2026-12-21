#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""L3 chain: universal proof for the push-chain family G_k = (0,0),(1,1)^k.

Setting (identical to the published census protocol): W(m) =
((0, m-1), (m+1, 4m)) in relative coordinates A=0, block exchange
push (i,j): x = w[i][0] -> x-1 paired with y = w[j][1] -> y+1, per-step
inc = 2(y-x)+2, census cap = 20m, skip when x == y or x == y+2.
G_k = seed push (0,0) followed by k pushes (1,1), each acting on the
SECOND block of the current state.  "Completes" = no push is skipped.

THEOREM CHAIN (machine-checked below, universal claims via the
single-step lemmas L1-L6 + corner cases C1-C4 + the composition
argument in README.md; finite claims disclosed as such):

C  (completion)  G_k completes  <=>  m in {2k} u [2k+2, inf)
   (k >= 0, m >= 1).
F  (final states, on completion)
     general slice   m >= 2k+3 :  A(k) = ((-1,k-1),(k+1,m-k-2),(m-k,4m))
     boundary slice  m == 2k+2 :  F2   = ((-1,k-1),(k+2,4m))
     degenerate sl.  m == 2k   :  F4   = ((-1,k-2),(k,k),(k+2,8k-1),
                                            (8k+1,8k+1))          (k >= 1)
I  (total inc)  general+boundary: 2(k+1)(m-k);  degenerate: 2k^2+16k.
   Per-step incs: seed 2m; loop push t: 2m-4t-4; vanish push: 4;
   final push of the degenerate slice: 14k.
V  (visibility)  the final state lies in census(20m) iff total inc
   <= 20m, i.e.
     general:   (k-9)m <= k(k+1)   (k <= 9 immortal; k >= 10
                m <= k(k+1)/(k-9);  window nonempty iff k <= 17)
     boundary:  k <= 18
     degenerate: k <= 12
S  (stuck states)
     m = 2s+1 (k >= s):  stalls at A(s-1) = ((-1,s-2),(s,s),(s+2,4m)),
                          block1 = (s,s) is a single point (x == y);
     m = 2j   (k >= j+1): stalls at F4(j), block1 = (j,j);
     m = 1:             stalls at the seed, block0 = (0,0).
S2 (stuck census visibility; 1220z in-place extension)
     stuck total incs:  odd 2s(s+2);  even 2j^2+16j (= the degenerate
     completion inc, already proved);  m=1: 0.
     census(20m) membership:  odd iff s <= 18 (m <= 37);
     even iff j <= 12 (m <= 24);  m=1 always visible.
     Corollary: for every m >= 38 the push-chain family contributes
     NO stuck state to census(20m) -- all its census-visible states
     at m >= 38 are completed finals within their V windows.

Machine checks in this file:
  L1  seed step  W -> A(0)                     universal, m >= 3
  L2  loop step  A(t) -> A(t+1)               universal, m >= 2t+5, t >= 0
  L3  vanish step  A(t) -> V(t) at m = 2t+4   universal, t >= 0
  L4  final step  V(t) -> F4(t+2) at m = 2t+4 universal, t >= 0
  L5  odd-stuck: block1 of A(s-1) at m=2s+1 is (s,s)   universal, s >= 1
  L6  even-stuck: block1 of F4(t+2) at m=2t+4 is (t+2,t+2)  universal
  C1-C4  corners m=2 (seed -> D(1); k=1 chain -> F4(1); k=2 stall)
         and m=1 (seed stall)
  D1-D3  inc telescopes (exact polynomial identities, Faulhaber)
  D4     norm identities norm(final) - norm(W) == closed forms
         (independent of D1-D3)
  D5-D7  cap identities + per-k window checks (k <= 60, disclosed)
  D8-D10 (S2) stuck inc telescope 2s(s+2) + norm identity + cap gap
         2(s(18-s)+10) and monotonicity g(s+1)-g(s) = 17-2s with
         g(18)=10, g(19)=-9 (per-s sign sweep s <= 60, disclosed)
  R1     concrete replay on the grid k in [0,30] x m in [1,200] u
         {500,1000} with the PUBLISHED q20_extract.sym_apply:
         completion biconditional, final states, per-step and total
         incs, norm telescope, stall states, stall depths and stall
         totals (S2 closed forms)
  R2     census biconditional for m in [1,110]: membership <=> inc
         <= 20m and BFS inc == closed form (published q20 bfs);
         stalled points additionally checked against the PROVED
         stuck windows (S2)

Output: prints notes, writes output/chain_output.json, final line
CHAINPROOF_OK.  Deterministic; run twice, byte-identical.
"""
import json
import os
import sys
from fractions import Fraction

KIT = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(KIT)
SIB = os.path.join(os.path.dirname(ROOT),
                   "parabola-ddim-moment-curve-s0-l3-dx-ds-universal-"
                   "0930z-20261214", "scripts")
sys.path.insert(0, SIB)
sys.path.insert(0, KIT)

from q20_extract import W_blocks, sym_apply  # noqa: E402
import pair_push_family as pf                # noqa: E402
from pair_push_family import (               # noqa: E402
    MP, Mv, Rv, Dv, Sv, C, mpow, subst, subst_state, Dom, Oracle,
    sym_apply_poly, check_valid, step_inc, norm_state, NORM_W, sqn,
    sum_shift, ok, note, CHECKS, LOG, ProofFail, census, valid_state)

MHI = 110
KHI = 30
MGRID = list(range(1, 201)) + [500, 1000]

# Variable slots of the MP ring: (m, r, d, s) = (m, k, unused, t).

W_FORM = ((C(0), Mv() - C(1)), (Mv() + C(1), Mv() * C(4)))
# A(t) = ((-1,t-1),(t+1,m-t-2),(m-t,4m))
A_FORM = ((C(-1), Sv() - C(1)),
          (Sv() + C(1), Mv() - Sv() - C(2)),
          (Mv() - Sv(), Mv() * C(4)))
# V(t) = ((-1,t),(t+3,4m))  (post-vanish 2-block state)
V_FORM = ((C(-1), Sv()), (Sv() + C(3), Mv() * C(4)))
# F4(s-form) = ((-1,s),(s+2,s+2),(s+4,4m-1),(4m+1,4m+1))  at m = 2s+4
F4S_FORM = ((C(-1), Sv()),
            (Sv() + C(2), Sv() + C(2)),
            (Sv() + C(4), Mv() * C(4) - C(1)),
            (Mv() * C(4) + C(1), Mv() * C(4) + C(1)))
# F2(k) = ((-1,k-1),(k+2,4m))  at m = 2k+2
F2_FORM = ((C(-1), Rv() - C(1)), (Rv() + C(2), Mv() * C(4)))
# F4(k-form) = ((-1,k-2),(k,k),(k+2,4m-1),(4m+1,4m+1))  at m = 2k
F4K_FORM = ((C(-1), Rv() - C(2)),
            (Rv(), Rv()),
            (Rv() + C(2), Mv() * C(4) - C(1)),
            (Mv() * C(4) + C(1), Mv() * C(4) + C(1)))

LEMMA_LOG = {}


def _push_ok(src, i, j, orc, tag):
    inc = step_inc(src[i][0], src[j][1])
    ok(orc.ge(inc, C(4)), "%s: inc < 4" % tag)
    st = sym_apply_poly(src, i, j, orc)
    check_valid(st, orc, tag + "/out")
    return inc, st


def lemma_L1():
    """Seed: W ->(0,0)-> A(0) on m >= 3; inc = 2m."""
    dom = Dom(m_bound=C(3))
    orc = Oracle(dom)
    check_valid(W_FORM, orc, "L1/W")
    inc, st = _push_ok(W_FORM, 0, 0, orc, "L1")
    ok(inc == Mv() * C(2), "L1: seed inc != 2m")
    tgt = subst_state(A_FORM, 3, C(0))
    ok(st == tgt, "L1: reached %s want %s" % (st, tgt))
    LEMMA_LOG["L1"] = {"domain": "m >= 3", "step": "(0,0)",
                       "maps": "W -> A(0)", "inc": "2m"}
    note("L1: seed W ->(0,0)-> A(0) proved on m>=3 (inc 2m)")


def lemma_L2():
    """Loop: A(t) ->(1,1)-> A(t+1) on m >= 2t+5, t >= 0; inc = 2m-4t-4."""
    dom = Dom(m_bound=C(2) * Sv() + C(5), slo=0)
    orc = Oracle(dom)
    check_valid(A_FORM, orc, "L2/src")
    inc, st = _push_ok(A_FORM, 1, 1, orc, "L2")
    ok(inc == Mv() * C(2) - Sv() * C(4) - C(4), "L2: inc != 2m-4t-4")
    tgt = subst_state(A_FORM, 3, Sv() + C(1))
    ok(st == tgt, "L2: reached %s want %s" % (st, tgt))
    LEMMA_LOG["L2"] = {"domain": "m >= 2t+5, t >= 0", "step": "(1,1)",
                       "maps": "A(t) -> A(t+1)", "inc": "2m-4t-4"}
    note("L2: loop A(t) ->(1,1)-> A(t+1) proved on m>=2t+5, t>=0 "
         "(inc 2m-4t-4)")


def lemma_L3():
    """Vanish: A(t) ->(1,1)-> V(t) at m = 2t+4, t >= 0; inc = 4."""
    dom = Dom(m_bound=C(0), slo=0)
    orc = Oracle(dom)
    src = subst_state(A_FORM, 0, C(2) * Sv() + C(4))
    check_valid(src, orc, "L3/src")
    inc, st = _push_ok(src, 1, 1, orc, "L3")
    ok(inc == C(4), "L3: vanish inc != 4")
    tgt = subst_state(V_FORM, 0, C(2) * Sv() + C(4))
    ok(st == tgt, "L3: reached %s want %s" % (st, tgt))
    LEMMA_LOG["L3"] = {"domain": "m = 2t+4, t >= 0", "step": "(1,1)",
                       "maps": "A(t) -> V(t)", "inc": "4"}
    note("L3: vanish A(t) ->(1,1)-> V(t) proved at m=2t+4, t>=0 (inc 4)")


def lemma_L4():
    """Final: V(t) ->(1,1)-> F4(t+2) at m = 2t+4, t >= 0; inc = 14t+28."""
    dom = Dom(m_bound=C(0), slo=0)
    orc = Oracle(dom)
    src = subst_state(V_FORM, 0, C(2) * Sv() + C(4))
    check_valid(src, orc, "L4/src")
    inc, st = _push_ok(src, 1, 1, orc, "L4")
    ok(inc == Sv() * C(14) + C(28), "L4: final inc != 14t+28 (=14k)")
    tgt = subst_state(F4S_FORM, 0, C(2) * Sv() + C(4))
    ok(st == tgt, "L4: reached %s want %s" % (st, tgt))
    LEMMA_LOG["L4"] = {"domain": "m = 2t+4, t >= 0", "step": "(1,1)",
                       "maps": "V(t) -> F4(t+2)", "inc": "14t+28 = 14k"}
    note("L4: final V(t) ->(1,1)-> F4(t+2) proved at m=2t+4, t>=0 "
         "(inc 14t+28 = 14k, k = t+2)")


def lemma_L5():
    """Odd-stuck: block1 of A(s-1) at m = 2s+1 is the single point (s,s),
    s >= 1, so the next (1,1) push has x == y and is skipped."""
    dom = Dom(m_bound=C(0), slo=1)
    orc = Oracle(dom)
    src = subst_state(A_FORM, 3, Sv() - C(1))
    src = subst_state(src, 0, C(2) * Sv() + C(1))
    check_valid(src, orc, "L5/src")
    ok(src[1][0] == src[1][1],
       "L5: block1 of A(s-1) at m=2s+1 is not a single point")
    ok(src[1][0] == Sv(), "L5: block1 != (s,s)")
    LEMMA_LOG["L5"] = {"domain": "m = 2s+1, s >= 1",
                       "stall_state": "A(s-1) = ((-1,s-2),(s,s),(s+2,4m))",
                       "reason": "block1 = (s,s): x == y, push skipped"}
    note("L5: odd-stuck proved: at m=2s+1 the push after A(s-1) sees "
         "block1 = (s,s), x == y, skipped (s >= 1)")


def lemma_L6():
    """Even-stuck: block1 of F4(t+2) at m = 2t+4 is the single point
    (t+2,t+2), t >= 0, so the next (1,1) push is skipped."""
    dom = Dom(m_bound=C(0), slo=0)
    orc = Oracle(dom)
    src = subst_state(F4S_FORM, 0, C(2) * Sv() + C(4))
    check_valid(src, orc, "L6/src")
    ok(src[1][0] == src[1][1],
       "L6: block1 of F4(t+2) at m=2t+4 is not a single point")
    ok(src[1][0] == Sv() + C(2), "L6: block1 != (t+2,t+2)")
    LEMMA_LOG["L6"] = {"domain": "m = 2t+4, t >= 0 (j = t+2 >= 2)",
                       "stall_state": "F4(j)",
                       "reason": "block1 = (j,j): x == y, push skipped"}
    note("L6: even-stuck proved: at m=2j (j >= 2) the push after F4(j) "
         "sees block1 = (j,j), x == y, skipped")


def lemma_C1():
    """Corner m=2: seed W(2) ->(0,0)-> D(1) = ((-1,-1),(2,8)); inc = 4."""
    dom = Dom(m_bound=C(2))
    orc = Oracle(dom)
    src = subst_state(W_FORM, 0, C(2))
    check_valid(src, orc, "C1/src")
    inc, st = _push_ok(src, 0, 0, orc, "C1")
    ok(inc == C(4), "C1: seed inc at m=2 != 4 (=2m)")
    tgt = subst_state(V_FORM, 3, C(-1))
    tgt = subst_state(tgt, 0, C(2))
    ok(st == tgt, "C1: reached %s want %s" % (st, tgt))
    LEMMA_LOG["C1"] = {"domain": "m = 2", "step": "(0,0)",
                       "maps": "W(2) -> D(1) = ((-1,-1),(2,8))",
                       "inc": "4"}
    note("C1: corner m=2 seed -> D(1) = ((-1,-1),(2,8)) proved (inc 4)")


def lemma_C2():
    """Corner m=2, k=1: D(1) ->(1,1)-> F4(1) = ((-1,-1),(1,1),(3,7),(9,9));
    inc = 14 (= 14k)."""
    dom = Dom(m_bound=C(2))
    orc = Oracle(dom)
    src = subst_state(V_FORM, 3, C(-1))
    src = subst_state(src, 0, C(2))
    check_valid(src, orc, "C2/src")
    inc, st = _push_ok(src, 1, 1, orc, "C2")
    ok(inc == C(14), "C2: final inc != 14 (= 14k, k=1)")
    tgt = subst_state(F4K_FORM, 1, C(1))
    tgt = subst_state(tgt, 0, C(2))
    ok(st == tgt, "C2: reached %s want %s" % (st, tgt))
    LEMMA_LOG["C2"] = {"domain": "m = 2, k = 1", "step": "(1,1)",
                       "maps": "D(1) -> F4(1)", "inc": "14"}
    note("C2: corner m=2, k=1: D(1) -> F4(1) proved (inc 14 = 14k)")


def lemma_C3():
    """Corner m=2, k=2: block1 of F4(1) is the single point (1,1), so the
    next (1,1) push is skipped."""
    dom = Dom(m_bound=C(2))
    orc = Oracle(dom)
    src = subst_state(F4K_FORM, 1, C(1))
    src = subst_state(src, 0, C(2))
    check_valid(src, orc, "C3/src")
    ok(src[1][0] == src[1][1] == C(1),
       "C3: block1 of F4(1) != (1,1)")
    LEMMA_LOG["C3"] = {"domain": "m = 2, k >= 2",
                       "stall_state": "F4(1)",
                       "reason": "block1 = (1,1): x == y, push skipped"}
    note("C3: corner m=2, k>=2: push after F4(1) sees block1 = (1,1), "
         "skipped")


def lemma_C4():
    """Corner m=1: block0 of W(1) is the single point (0,0), so the seed
    push (0,0) is skipped for every k."""
    dom = Dom(m_bound=C(1))
    orc = Oracle(dom)
    src = subst_state(W_FORM, 0, C(1))
    check_valid(src, orc, "C4/src")
    ok(src[0][0] == src[0][1] == C(0),
       "C4: block0 of W(1) != (0,0)")
    LEMMA_LOG["C4"] = {"domain": "m = 1, k >= 0",
                       "stall_state": "W(1)",
                       "reason": "block0 = (0,0): x == y, seed skipped"}
    note("C4: corner m=1: seed push sees block0 = (0,0), skipped")


def part_D():
    """D1-D3: inc telescopes; D4: norm identities; D5-D7: cap algebra."""
    # D1 general: 2m + sum_{t=0}^{k-1}(2m-4t-4) == 2(k+1)(m-k)
    rsum = sum_shift(Rv(), Mv() * C(2) - C(4), C(-4), 3)
    tot = Mv() * C(2) + rsum
    ok(tot == (Mv() - Rv()) * (Rv() + C(1)) * C(2),
       "D1: general telescope != 2(k+1)(m-k)")
    CHECKS[0] += 1
    # D2 boundary: at m = 2k+2 (k >= 1):
    #   2m + sum_{t=0}^{k-2}(2m-4t-4) + 4 == 2(k+1)(k+2)
    tot_b = Mv() * C(2) + sum_shift(Rv() - C(1), Mv() * C(2) - C(4),
                                    C(-4), 3) + C(4)
    tot_b2 = subst(tot_b, 0, C(2) * Rv() + C(2))
    ok(tot_b2 == (Rv() + C(1)) * (Rv() + C(2)) * C(2),
       "D2: boundary telescope at m=2k+2 != 2(k+1)(k+2)")
    CHECKS[0] += 1
    # D3 degenerate: at m = 2k (k >= 2):
    #   2m + sum_{t=0}^{k-3}(2m-4t-4) + 4 + 14k == 2k^2 + 16k
    tot_d = (Mv() * C(2)
             + sum_shift(Rv() - C(2), Mv() * C(2) - C(4), C(-4), 3)
             + C(4) + Rv() * C(14))
    tot_d2 = subst(tot_d, 0, C(2) * Rv())
    ok(tot_d2 == mpow(Rv(), 2) * C(2) + Rv() * C(16),
       "D3: degenerate telescope at m=2k != 2k^2+16k")
    CHECKS[0] += 1
    # D3b degenerate k=1 corner: 4 + 14 == 2*1^2 + 16*1
    ok(C(4) + C(14) == subst(mpow(Rv(), 2) * C(2) + Rv() * C(16), 1, C(1)),
       "D3b: degenerate k=1 corner != 18")
    CHECKS[0] += 1
    # D4a norm identity, general: norm(A(k)) - norm(W) == 2(k+1)(m-k)
    ak = subst_state(A_FORM, 3, Rv())
    ok(norm_state(ak) - NORM_W == (Mv() - Rv()) * (Rv() + C(1)) * C(2),
       "D4a: norm(A(k)) - norm(W) != 2(k+1)(m-k)")
    CHECKS[0] += 1
    # D4b norm identity, boundary (m = 2k+2):
    f2 = subst_state(F2_FORM, 0, C(2) * Rv() + C(2))
    nw_b = subst(NORM_W, 0, C(2) * Rv() + C(2))
    ok(norm_state(f2) - nw_b == (Rv() + C(1)) * (Rv() + C(2)) * C(2),
       "D4b: norm(F2) - norm(W) at m=2k+2 != 2(k+1)(k+2)")
    CHECKS[0] += 1
    # D4c norm identity, degenerate (m = 2k):
    f4 = subst_state(F4K_FORM, 0, C(2) * Rv())
    nw_d = subst(NORM_W, 0, C(2) * Rv())
    ok(norm_state(f4) - nw_d == mpow(Rv(), 2) * C(2) + Rv() * C(16),
       "D4c: norm(F4) - norm(W) at m=2k != 2k^2+16k")
    CHECKS[0] += 1
    # D5 cap algebra, general: 20m - 2(k+1)(m-k) == 2(k(k+1) - (k-9)m)
    f = Mv() * C(20) - (Mv() - Rv()) * (Rv() + C(1)) * C(2)
    ok(f == (Rv() * Rv() + Rv() - (Rv() - C(9)) * Mv()) * C(2),
       "D5: 20m - 2(k+1)(m-k) != 2(k(k+1)-(k-9)m)")
    CHECKS[0] += 1
    # D5b per-k window checks, general slice (universal in m, k <= 60
    # disclosed as a finite sweep of the proved identity):
    #   k <= 9: f >= 0 for all m >= 2k+3 (immortal)
    #   k >= 10: f >= 0 iff m <= floor(k(k+1)/(k-9))
    windows = {}
    for k in range(0, 61):
        fk = subst(f, 1, C(k))
        if k <= 9:
            orc = Oracle(Dom(m_bound=C(2 * k + 3)))
            ok(orc.ge(fk, C(0)),
               "D5b: k=%d not immortal on the general slice" % k)
            CHECKS[0] += 1
            hi = "inf"
        else:
            star = Fraction(k * (k + 1), k - 9)
            hi = star.numerator // star.denominator
            lo_state = subst(fk, 0, C(hi))
            hi_state = subst(fk, 0, C(hi + 1))
            ok(all(v >= 0 for v in lo_state.c.values())
               and hi_state.c and all(v < 0 for v in hi_state.c.values()),
               "D5b: k=%d window edge mismatch" % k)
            CHECKS[0] += 1
        windows[k] = hi
    # D6 cap algebra, boundary (m = 2k+2):
    #   20m - 2(k+1)(m-k) at m=2k+2 == 2(18-k)(k+1)  => visible iff k <= 18
    f_b = subst(f, 0, C(2) * Rv() + C(2))
    ok(f_b == (C(18) - Rv()) * (Rv() + C(1)) * C(2),
       "D6: boundary cap != 2(18-k)(k+1)")
    CHECKS[0] += 1
    # D7 cap algebra, degenerate (m = 2k):
    #   20m - (2k^2+16k) at m=2k == 2k(12-k)  => visible iff k <= 12
    f_d = subst(Mv() * C(20), 0, C(2) * Rv()) - (
        mpow(Rv(), 2) * C(2) + Rv() * C(16))
    ok(f_d == Rv() * (C(12) - Rv()) * C(2),
       "D7: degenerate cap != 2k(12-k)")
    CHECKS[0] += 1
    note("D1-D4: inc telescopes and norm identities verified as exact "
         "polynomial identities; D5-D7: cap algebra verified "
         "(general (k-9)m <= k(k+1), boundary k <= 18, degenerate k <= 12)")
    return windows


def part_S2():
    """S2: stuck-state total incs and census visibility windows.

    D8   odd stuck inc telescope: 2m + sum_{t=0}^{s-2}(2m-4t-4)
         at m = 2s+1  ==  2s(s+2)                        (s >= 1)
    S2a  the odd stuck state IS A(s-1) at m = 2s+1 (consistency with L5)
    D9   norm identity: norm(stuck) - norm(W) == 2s(s+2) at m = 2s+1
         (independent of D8)
    D10  cap algebra: 20(2s+1) - 2s(s+2) == 2(s(18-s)+10);
         monotonicity identity g(s+1)-g(s) = 17-2s with g(18) = 10 > 0
         and g(19) = -9 < 0, g concave (parabola opening downward),
         => odd stuck census-visible iff s <= 18 (universal; the
         per-s sign sweep s in [1,60] is a disclosed finite check of
         the proved identity, mirroring D5b)
    Even stuck (m = 2j, k >= j+1): the stuck state IS F4(j); its inc
    2j^2+16j and window j <= 12 are D3/D4c/D7, already proved.
    m = 1: the seed is skipped, total inc 0 <= 20, always visible.
    """
    # D8 odd stuck inc telescope
    tot = Mv() * C(2) + sum_shift(Sv() - C(1), Mv() * C(2) - C(4),
                                  C(-4), 3)
    tot2 = subst(tot, 0, C(2) * Sv() + C(1))
    ok(tot2 == Sv() * (Sv() + C(2)) * C(2),
       "D8: odd stuck telescope at m=2s+1 != 2s(s+2)")
    CHECKS[0] += 1
    # S2a the odd stuck state is A(s-1) at m = 2s+1
    stuck = ((C(-1), Sv() - C(2)), (Sv(), Sv()),
             (Sv() + C(2), Mv() * C(4)))
    stuck_m = subst_state(stuck, 0, C(2) * Sv() + C(1))
    a_sm1 = subst_state(subst_state(A_FORM, 3, Sv() - C(1)),
                        0, C(2) * Sv() + C(1))
    ok(stuck_m == a_sm1,
       "S2a: odd stuck state != A(s-1) at m=2s+1")
    CHECKS[0] += 1
    # D9 norm identity (independent of D8)
    nw = subst(NORM_W, 0, C(2) * Sv() + C(1))
    ok(norm_state(stuck_m) - nw == Sv() * (Sv() + C(2)) * C(2),
       "D9: norm(stuck) - norm(W) at m=2s+1 != 2s(s+2)")
    CHECKS[0] += 1
    # D10 cap algebra + monotonicity
    gap = subst(Mv() * C(20), 0, C(2) * Sv() + C(1)) - (
        Sv() * (Sv() + C(2)) * C(2))
    ok(gap == (Sv() * (C(18) - Sv()) + C(10)) * C(2),
       "D10: odd stuck cap gap != 2(s(18-s)+10)")
    CHECKS[0] += 1
    g = Sv() * (C(18) - Sv()) + C(10)
    ok(subst(g, 3, Sv() + C(1)) - g == C(17) - Sv() * C(2),
       "D10: monotonicity identity g(s+1)-g(s) != 17-2s")
    CHECKS[0] += 1
    ok(subst(g, 3, C(18)) == C(10) and subst(g, 3, C(19)) == C(-9),
       "D10: g(18) != 10 or g(19) != -9")
    CHECKS[0] += 1
    # disclosed finite sign sweep s in [1,60] (mirrors D5b)
    for s in range(1, 61):
        gs = subst(g, 3, C(s))
        pos = all(v >= 0 for v in gs.c.values())
        ok(pos == (s <= 18),
           "S2 sweep: s=%d sign/window mismatch" % s)
        CHECKS[0] += 1
    note("S2: stuck incs proved (odd 2s(s+2) by the D8 telescope and "
         "independently the D9 norm identity; even 2j^2+16j and m=1 "
         "zero already proved); odd stuck census-visible iff s <= 18 "
         "(cap gap 2(s(18-s)+10), monotonicity 17-2s, g(18)=10, "
         "g(19)=-9), even iff j <= 12 (D7), m=1 always; corollary: no "
         "push-chain stuck state in census(20m) for m >= 38")
    return {"odd_window_s": 18, "even_window_j": 12}


def _norm_conc(st):
    return sum(x * x for lo, hi in st for x in range(lo, hi + 1))


def _pred_final(k, m):
    """Predicted (final state, total inc, per-step incs) on completion."""
    if m >= 2 * k + 3:
        fin = ((-1, k - 1), (k + 1, m - k - 2), (m - k, 4 * m))
        tot = 2 * (k + 1) * (m - k)
        steps = [2 * m] + [2 * m - 4 * t - 4 for t in range(k)]
    elif m == 2 * k + 2:
        fin = ((-1, k - 1), (k + 2, 4 * m))
        tot = 2 * (k + 1) * (m - k)
        steps = [2 * m]
        if k >= 1:
            steps += [2 * m - 4 * t - 4 for t in range(k - 1)] + [4]
    elif m == 2 * k:
        fin = ((-1, k - 2), (k, k), (k + 2, 8 * k - 1), (8 * k + 1,
                                                        8 * k + 1))
        tot = 2 * k * k + 16 * k
        if k == 1:
            steps = [2 * m, 14]
        else:
            steps = ([2 * m] + [2 * m - 4 * t - 4 for t in range(k - 2)]
                     + [4, 14 * k])
    else:
        raise AssertionError("pred_final on non-completing (k=%d,m=%d)"
                             % (k, m))
    return fin, tot, steps


def _pred_vis(k, m, windows):
    """Proved visibility of the final state (from D5-D7)."""
    if m == 2 * k:
        return k <= 12
    if m == 2 * k + 2:
        return k <= 18
    if m >= 2 * k + 3:
        if k <= 9:
            return True
        return m <= windows[k]
    return False


def replay(k, m):
    """Run G_k with the published concrete sym_apply."""
    st = W_blocks(m)
    total = 0
    steps = []
    x, y = st[0][0], st[0][1]
    if x == y or x == y + 2:
        return False, steps, total, st, "seed"
    total += 2 * (y - x) + 2
    steps.append(2 * (y - x) + 2)
    st = sym_apply(st, 0, 0)
    for t in range(k):
        if len(st) < 2:
            return False, steps, total, st, t
        x, y = st[1][0], st[1][1]
        if x == y or x == y + 2:
            return False, steps, total, st, t
        total += 2 * (y - x) + 2
        steps.append(2 * (y - x) + 2)
        st = sym_apply(st, 1, 1)
    return True, steps, total, st, None


def _pred_stuck_vis(m):
    """Proved census visibility of the stuck state (S2: D10/D7)."""
    if m == 1:
        return True
    if m % 2 == 1:
        return (m - 1) // 2 <= 18
    return m // 2 <= 12


def part_R(windows):
    """R1 concrete replay grid; R2 census biconditional (m <= 110)."""
    n_pts = 0
    n_vis = 0
    n_census = 0
    bad = 0
    for k in range(0, KHI + 1):
        for m in MGRID:
            comp, steps, total, st, where = replay(k, m)
            pred = (m == 2 * k) or (m >= 2 * k + 2)
            n_pts += 1
            if comp != pred:
                bad += 1
                continue
            if comp:
                fin, tot, psteps = _pred_final(k, m)
                if (st != fin or total != tot or steps != psteps
                        or not valid_state(st)
                        or _norm_conc(st) - _norm_conc(W_blocks(m))
                        != total):
                    bad += 1
                    continue
                vis = total <= 20 * m
                if vis != _pred_vis(k, m, windows):
                    bad += 1
                    continue
                if vis:
                    n_vis += 1
                if m <= MHI:
                    n_census += 1
                    cen = census(m)
                    if (st in cen) != vis:
                        bad += 1
                    elif vis and cen[st] != total:
                        bad += 1
            else:
                # stalled: check the predicted stall state, depth and
                # total inc (S2 closed forms)
                if m == 1:
                    if (st != W_blocks(1) or where != "seed"
                            or total != 0):
                        bad += 1
                elif m % 2 == 1:
                    s = (m - 1) // 2
                    exp = ((-1, s - 2), (s, s), (s + 2, 4 * m))
                    if (k < s or st != exp or len(steps) != s
                            or total != 2 * s * (s + 2)):
                        bad += 1
                else:
                    j = m // 2
                    exp = ((-1, j - 2), (j, j), (j + 2, 8 * j - 1),
                           (8 * j + 1, 8 * j + 1))
                    if (k < j + 1 or st != exp or len(steps) != j + 1
                            or total != 2 * j * j + 16 * j):
                        bad += 1
                if m <= MHI:
                    n_census += 1
                    cen = census(m)
                    if (st in cen) != (total <= 20 * m):
                        bad += 1
                    elif total <= 20 * m and cen[st] != total:
                        bad += 1
                    if (st in cen) != _pred_stuck_vis(m):
                        bad += 1
    ok(bad == 0, "R: %d mismatches of %d grid points" % (bad, n_pts))
    note("R1: replay grid k in [0,%d] x m in [1,200]u{500,1000} "
         "(%d points): completion biconditional, final states, per-step "
         "incs, totals, norm telescopes, stall states/depths/totals "
         "all match the proved forms (0 mismatches)" % (KHI, n_pts))
    note("R2: census biconditional on m in [1,110] (%d stalled or "
         "completed points checked): membership <=> inc <= 20m, BFS inc "
         "== closed form, stalled points also match the PROVED stuck "
         "windows (0 mismatches); %d visible finals on the grid"
         % (n_census, n_vis))
    return {"grid_points": n_pts, "census_points": n_census,
            "visible_finals": n_vis, "mismatches": bad}


def main():
    print("== L3 chain: push-chain family (0,0),(1,1)^k ==")
    lemma_L1()
    lemma_L2()
    lemma_L3()
    lemma_L4()
    lemma_L5()
    lemma_L6()
    lemma_C1()
    lemma_C2()
    lemma_C3()
    lemma_C4()
    print("== D: telescopes, norms, cap algebra ==")
    windows = part_D()
    print("== S2: stuck incs + census visibility ==")
    part_S2()
    print("== R: replay grid + census ==")
    rrep = part_R(windows)
    # window table (k <= 30) derived from the proved cap identities
    wtab = []
    for k in range(0, KHI + 1):
        gen = None
        if k <= 9:
            gen = [2 * k + 3, "inf"]
        else:
            hi = windows[k]
            if 2 * k + 3 <= hi:
                gen = [2 * k + 3, hi]
        wtab.append({
            "k": k,
            "general_slice_m": gen,
            "boundary_m": (2 * k + 2) if k <= 18 else None,
            "degenerate_m": (2 * k) if k <= 12 else None,
        })
    out = {
        "checks": CHECKS[0],
        "log": list(LOG),
        "theorem": {
            "family": "G_k = (0,0),(1,1)^k on W(m)",
            "completion": "m in {2k} u [2k+2,inf)",
            "final_states": {
                "general_m>=2k+3":
                    "((-1,k-1),(k+1,m-k-2),(m-k,4m))",
                "boundary_m=2k+2": "((-1,k-1),(k+2,4m))",
                "degenerate_m=2k":
                    "((-1,k-2),(k,k),(k+2,8k-1),(8k+1,8k+1))",
            },
            "total_inc": {"general_boundary": "2(k+1)(m-k)",
                          "degenerate": "2k^2+16k"},
            "visibility": {
                "general": "(k-9)m <= k(k+1)",
                "boundary": "k <= 18",
                "degenerate": "k <= 12",
            },
            "stuck": {
                "m=2s+1,k>=s": "A(s-1), block1=(s,s)",
                "m=2j,k>=j+1": "F4(j), block1=(j,j)",
                "m=1": "W(1), block0=(0,0)",
            },
            "stuck_visibility": {
                "odd_m=2s+1": {"inc": "2s(s+2)",
                                "cap_gap": "2(s(18-s)+10)",
                                "visible_iff": "s <= 18 (m <= 37)"},
                "even_m=2j": {"inc": "2j^2+16j",
                              "cap_gap": "2j(12-j)",
                              "visible_iff": "j <= 12 (m <= 24)"},
                "m=1": {"inc": "0", "visible": True},
                "corollary": ("for every m >= 38 no stuck state of "
                              "any G_k is in census(20m); the "
                              "family's census-visible states at "
                              "m >= 38 are exactly its completed "
                              "finals within their V windows"),
            },
        },
        "lemmas": LEMMA_LOG,
        "replay": rrep,
        "windows_k_le_30": wtab,
        "epistemic": {
            "universal": "L1-L6/C1-C4 step lemmas + D1-D10 identities "
                         "are machine-checked polynomial proofs; the "
                         "composition/induction argument and the "
                         "bfs budget-completeness reading are given "
                         "in README.md",
            "finite": "R1 grid (k<=30, m<=200 u {500,1000}) and R2 "
                      "census (m<=110) are finite computations",
            "window_sweep": "D5b per-k sweep k<=60 and the S2 per-s "
                            "sign sweep s<=60 are finite checks of "
                            "the proved identities",
        },
    }
    with open(os.path.join(ROOT, "output", "chain_output.json"), "w",
              encoding="utf-8") as f:
        json.dump(out, f, indent=1, sort_keys=True)
        f.write("\n")
    print("PAIRCHAIN checks=%d grid=%d census=%d vis=%d"
          % (CHECKS[0], rrep["grid_points"], rrep["census_points"],
             rrep["visible_finals"]))
    print("CHAINPROOF_OK")


if __name__ == "__main__":
    main()
