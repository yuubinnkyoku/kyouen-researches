#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""L3 B4T15: universal proof for the 15-ray template family
T(b,e) = (0,0),(0,1)^b,(1,1),(1,2)^b,(1,1),(1,2)^b,(1,1),(2,2)^e
(b >= 1, e >= 1).

Both (1,2)-run counts equal the (0,1)-run count: this is the census
lattice relation of the template (K2331 step 3: varying positions
[1,3,5,7], hull_dim 2, all 15 census members have c = d = b), here
taken as the DEFINITION of the family (the off-lattice grammars
degenerate: the loop-1 merge fires at t = b-1 regardless of c, so
c != b leaves the lemma chain -- block annihilation / different
regimes, out of scope; small finite probe disclosed in R4).

Setting (identical to the published census protocol): W(m) =
((0, m-1), (m+1, 4m)) in relative coordinates A=0, block exchange
push (i,j): x = w[i][0] -> x-1 paired with y = w[j][1] -> y+1,
per-step inc = 2(y-x)+2, census cap = 20m, skip when x == y or
x == y+2.  This is the fourth-largest fitted family template of
the K2331 4-block leftover decomposition (15 of the 226 clean
affine m-rays; the K2331 step-5 domain law m >= 9+3b+2e).

THEOREM B4T15 (machine-checked below; universal claims via the
single-step lemmas L1-L9 + the edge lemmas E1/E1b/E2 + the
composition argument in README.md; finite claims disclosed):

C  (completion + state)  For every b >= 1, e >= 1 and every
   m >= m0(b,e) = 3b+2e+9 the grammar T(b,e) completes on W(m)
   (no push skipped) and reaches exactly
     F(b,e,m) = ((-1-b, 1-b), (2, 2+e), (4+e, m-5-3b-e),
                (m-3-3b-e, 4m)).
   For m = m0-1 = 3b+2e+8 the grammar still completes but the
   last (2,2) push annihilates block 2 (E1): the reached state
   is the 3-block state ((-1-b,1-b),(2,e+2),(e+5,4m)) with last
   inc 4.  For m = m0-2 = 3b+2e+7 the grammar reaches Q(e-1)
   (all lemma domains tight but satisfied: the L8 margin is
   exactly 2e-2 >= 0, the L9 margin 2(e-1-t)-2 >= 0 for
   t <= e-2) and the final (2,2) push STALLS: block 2 of Q(e-1)
   is the single point (e+3,e+3), so x == y (E1b, universal).
   F(b,e,m) is a valid block state iff m >= 3b+2e+9 (E2: block 2
   has length m-3b-2e-9), so the schema state exists (as a
   state) exactly on [m0, inf) and is reached there; the census
   edge law mlo == m0 (K2331 step 5, 15/15) is structural.
I  (inc)  Total inc on completion (m >= m0):
     (8+6b+2e)m - 6b^2 - 6be - 2e^2 - 24b - 14e - 24.
   Per-step incs: seed (0,0): 2m; each (0,1) push: 2m; the first
   (1,1) push: 2m-2b-4; each loop-1 (1,2) push: 2m-2b-4; the
   second (1,1) push: 2m-4b-8; each loop-2 (1,2) push: 2m-4b-8
   (both loops independent of t); the third (1,1) push:
   2m-6b-12; the (2,2) push #(t+1): 2m-6b-4t-16.  Every step
   inc >= 4.
V  (visibility)  inc is the state function norm(F)-norm(W) (D2),
   so F lies in census(20m) iff total inc <= 20m, and
     20m - inc = 2[(6-3b-e)m + (3b^2+3be+e^2+12b+7e+12)]   (D3)
   gives the exact census window (the intercept does NOT factor
   over the rationals -- discriminants -3e(e+4) < 0 in b and
   -3b^2-6b+1 < 0 in e -- in contrast to the factorized cap
   algebra of the 67/30/18-ray templates):
     3b+e <= 6  (3 pairs (1,1),(1,2),(1,3)): visible for ALL
               m >= m0 (IMMORTAL rays; slope 2(6-3b-e) >= 0 and
               the intercept 2(3b^2+3be+e^2+12b+7e+12) > 0, a
               one-line universal argument: every monomial of
               the intercept is positive for b,e >= 1);
     3b+e >= 7: visible iff m <= Q/D with Q = 3b^2+3be+e^2+
               12b+7e+12 and D = 3b+e-6;
               death_m = floor(Q/D) + 1
               (the K2330 R5 death law, proved for this
               template; matches all 12 windowed census rays).
   Window classification (D3b, universal integer algebra): with
   G(b,e) = Q - m0*D = -6b^2-6be-e^2+3b+10e+66 the window is
   [m0, m0+floor(G/D)] (nonempty iff G >= 0) and is a SINGLETON
   iff 0 <= G < D.  G is strictly decreasing in b (increment
   -12b-6e-3 < 0), G(4,e) = -e^2-14e-18 < 0 kills all b >= 4,
   and the exact quadratics for b in {1,2,3} give exactly THREE
   one-point windows: (1,10)@m=32, (2,6)@m=27, (3,2)@m=22, in
   every case the single visible point IS the domain edge m0 and
   the single visible point IS the domain edge m0 (floor(G/D) =
   0) and the cap gap at m0 is exactly 2G (6 at (1,10): inc
   634 vs cap 640; 0 at (2,6): inc 540 == cap 540; 2 at (3,2):
   inc 438 vs cap 440).  The windowed pairs with
   nonempty windows are exactly b=1: e in [4,10], b=2: e in
   [1,6], b=3: e in [1,2] (15 pairs, all with m0 <= 110), so the
   template's census footprint at m <= 110 is exactly its 15
   published rays (3 immortal + 12 windowed) PLUS the 3
   singleton groups (18 canon groups; the published b4-log
   singletons at (1,10)@32, (2,6)@27, (3,2)@22 are STRUCTURAL
   consequences of the cap algebra, R3 tie-in).  Three templates
   now exhibit three singleton patterns: K2334 (2, death=m0+1
   type), K2335 (0), K2336 (2, G=0 domain-edge type), and here
   3 of the G in [0,D) domain-edge type.

Machine checks in this file (variable slots of the MP ring:
(m, r, d, s) = (m, b, e, t)):
  L1  seed    W ->(0,0)-> B(0)      universal, m >= 4
  L2  b-loop  B(t) ->(0,1)-> B(t+1) universal, m >= t+4, t >= 0
  L3  mid1    B(b) ->(1,1)-> E(0)   universal, m >= b+5, b >= 1
  L4a loop-1  E(t) ->(1,2)-> E(t+1) universal, m >= b+t+6,
      0 <= t <= b-2 (no merge; the Dom r_minus_s link b >= t+2)
  L4b loop-1  E(b-1) ->(1,2)-> M(b) universal, m >= 2b+5,
      merge (the singleton -b merges into block 0)
  L5  mid2    M(b) ->(1,1)-> N2(0)  universal, m >= 2b+7
  L7a loop-2  N2(t) ->(1,2)-> N2(t+1) universal, m >= 2b+t+8,
      0 <= t <= b-2 (no merge; the wandering singleton 1-t-1
      stays separated from block 0 by the gap b-t >= 2, the
      Dom r_minus_s link again; tight at t = b-2)
  L7b loop-2  N2(b-1) ->(1,2)-> P2  universal, m >= 3b+7
      (the singleton 1-b merges into block 0, the singleton
      m-2-3b merges into block 3; 3-block state P2)
  L8  mid3    P2 ->(1,1)-> Q(0)     universal, m >= 3b+9
  L9  e-loop  Q(t) ->(2,2)-> Q(t+1) universal, m >= 3b+2t+11,
      b >= 1, t >= 0 (worst corner t = e-1 is exactly the global
      domain m >= 3b+2e+9 = m0, tight)
       (B(t) = ((-1-t,-1-t),(1,m-2-t),(m-t,4m));
        E(t) = ((-1-b,-1-b),(-t,-t),(2,m-3-b-t),(m-1-b-t,4m));
        M(b) = ((-1-b,-b),(2,m-3-2b),(m-1-2b,4m));
        N2(t) = ((-1-b,-b),(1-t,1-t),(3,m-4-2b-t),
                 (m-2-2b-t,4m));
        P2 = ((-1-b,1-b),(3,m-4-3b),(m-2-3b,4m));
        Q(t) = ((-1-b,1-b),(2,2+t),(4+t,m-5-3b-t),
                (m-3-3b-t,4m)))
  E1  edge m = 3b+2e+8: the last (2,2) push completes, block 2
      vanishes, the reached state is the 3-block state
      ((-1-b,1-b),(2,e+2),(e+5,4m)) with last inc 4
  E1b edge m = 3b+2e+7: block 2 of Q(e-1) is the single point
      (e+3,e+3) (identity), so the final push stalls (x == y);
      the margins m0-2-(3b+9) = 2e-2 >= 0 and
      m0-2-(3b+2t+11) = 2(e-1-t)-2 >= 0 (t <= e-2) show all
      earlier pushes are inside their lemma domains (universal)
  E2  F(b,e,m) is a valid block state iff m >= 3b+2e+9
      (block-2 length identity m-3b-2e-9; universal)
  D1  inc telescope (exact polynomial identity, Faulhaber)
  D2  norm identity norm(F) - norm(W) == closed form
  D3  cap algebra 20m - inc == 2[(6-3b-e)m +
      (3b^2+3be+e^2+12b+7e+12)]; per-(b,e) oracle proofs of
      immortality for all 3 pairs 3b+e <= 6 (each universal in
      m) PLUS the one-line universal algebra (positive-monomial
      intercept); exact death points for all windowed pairs
      with m0 <= 110 (finite sweep of the proved identity,
      disclosed)
  D3b window classification algebra (universal): the G-quadratic
      identity Q - m0*D == G, strict decrease in b, the b >= 4
      corner, the exact b in {1,2,3} quadratics (decrease in e
      beyond a machine-checked point), and the THREE one-point
      windows with inc(m0) == cap exactly
  D4  composition margins: m0 minus every lemma's worst-corner
      bound is a nonnegative polynomial on b,e >= 1 (L9 tight 0)
  R1  concrete replay grid (b,e) in [1,10]x[1,14], m in
      [m0, m0+30] u {200,500,1000} with the PUBLISHED
      q20_extract.sym_apply: completion, final state, per-step
      incs, total inc, norm telescope (0 mismatches); R1b edge
      m0-1 (3-block state, last inc 4) and m0-2 (stall: x == y
      collision) on the whole grid
  R2  census biconditional for m in [1,110], every (b,e) with
      m0(b,e) <= 110 (3b+2e <= 101): membership <=> inc <= 20m
      and BFS inc == closed form (published q20 bfs; the "<="
      direction uses the bfs budget-completeness semantics
      disclosed in README)
  R3  tie-in with the published b4-log.json: the template's
      census footprint at m <= 110 is exactly its 18 canon
      groups (15 rays + 3 singletons); every group's
      mlo == m0(b,e) (the census edge law, now structural --
      18/18 including the singletons, which sit AT m0), counts
      satisfy c = d = b, inc == closed form, mhi == predicted
      (immortal 110 / windowed death-1), rays contiguous, and
      the visible set == R2's visible pairs
  R4  off-lattice disclosure probe (finite, disclosed): for
      (b,c,d,e) in a small box with (c,d) != (b,b) the grammar
      leaves the lemma chain (stall or a state outside the
      family regime); recorded, out of scope

Output: prints notes, writes output/b4t15_output.json, final line
B4T15PROOF_OK.  Deterministic; run twice, byte-identical.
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

BHI = 10   # b sweep bound (census footprint: b <= 3)
EHI = 14   # e sweep bound (census footprint: e <= 10)
MHI = 110  # census window (published)
LEMMA_LOG = {}

# Variable slots of the MP ring: (m, r, d, s) = (m, b, e, t).

W_FORM = ((C(0), Mv() - C(1)), (Mv() + C(1), Mv() * C(4)))
# B(t) = ((-1-t,-1-t),(1,m-2-t),(m-t,4m))
B_FORM = ((C(-1) - Sv(), C(-1) - Sv()),
          (C(1), Mv() - C(2) - Sv()),
          (Mv() - Sv(), Mv() * C(4)))
# E(t) = ((-1-b,-1-b),(-t,-t),(2,m-3-b-t),(m-1-b-t,4m))
E_FORM = ((C(-1) - Rv(), C(-1) - Rv()),
          (C(0) - Sv(), C(0) - Sv()),
          (C(2), Mv() - C(3) - Rv() - Sv()),
          (Mv() - C(1) - Rv() - Sv(), Mv() * C(4)))
# M(b) = ((-1-b,-b),(2,m-3-2b),(m-1-2b,4m))
M_FORM = ((C(-1) - Rv(), C(0) - Rv()),
          (C(2), Mv() - C(3) - Rv() * C(2)),
          (Mv() - C(1) - Rv() * C(2), Mv() * C(4)))
# N2(t) = ((-1-b,-b),(1-t,1-t),(3,m-4-2b-t),(m-2-2b-t,4m))
N2_FORM = ((C(-1) - Rv(), C(0) - Rv()),
           (C(1) - Sv(), C(1) - Sv()),
           (C(3), Mv() - C(4) - Rv() * C(2) - Sv()),
           (Mv() - C(2) - Rv() * C(2) - Sv(), Mv() * C(4)))
# P2 = ((-1-b,1-b),(3,m-4-3b),(m-2-3b,4m))
P2_FORM = ((C(-1) - Rv(), C(1) - Rv()),
           (C(3), Mv() - C(4) - Rv() * C(3)),
           (Mv() - C(2) - Rv() * C(3), Mv() * C(4)))
# Q(t) = ((-1-b,1-b),(2,2+t),(4+t,m-5-3b-t),(m-3-3b-t,4m))
Q_FORM = ((C(-1) - Rv(), C(1) - Rv()),
          (C(2), C(2) + Sv()),
          (C(4) + Sv(), Mv() - C(5) - Rv() * C(3) - Sv()),
          (Mv() - C(3) - Rv() * C(3) - Sv(), Mv() * C(4)))
# F(b,e) = Q(e)
F_FORM = subst_state(Q_FORM, 3, Dv())
# inc closed form: (8+6b+2e)m - 6b^2-6be-2e^2-24b-14e-24
INC_FORM = (Mv() * (C(8) + Rv() * C(6) + Dv() * C(2))
            - mpow(Rv(), 2) * C(6) - Rv() * Dv() * C(6)
            - mpow(Dv(), 2) * C(2)
            - Rv() * C(24) - Dv() * C(14) - C(24))
# global domain: m >= m0 = 3b+2e+9, b >= 1, e >= 1
M0 = Rv() * C(3) + Dv() * C(2) + C(9)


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
    """mid1: B(b) ->(1,1)-> E(0) on m >= b+5, b >= 1; inc = 2m-2b-4."""
    dom = Dom(m_bound=Rv() + C(5), rlo=1)
    orc = Oracle(dom)
    src = subst_state(B_FORM, 3, Rv())
    check_valid(src, orc, "L3/src")
    inc, st = _push_ok(src, 1, 1, orc, "L3")
    ok(inc == Mv() * C(2) - Rv() * C(2) - C(4),
       "L3: (1,1) push inc != 2m-2b-4")
    tgt = subst_state(E_FORM, 3, C(0))
    ok(st == tgt, "L3: reached %s want %s" % (st, tgt))
    LEMMA_LOG["L3"] = {"domain": "m >= b+5, b >= 1", "step": "(1,1)",
                       "maps": "B(b) -> E(0)", "inc": "2m-2b-4"}
    note("L3: mid1 B(b) ->(1,1)-> E(0) proved on m>=b+5, b>=1 "
         "(inc 2m-2b-4)")


def lemma_L4a():
    """Loop-1: E(t) ->(1,2)-> E(t+1) on m >= b+t+6, b >= 1,
    0 <= t <= b-2; inc = 2m-2b-4.  No merge (needs t = b-1,
    excluded by the domain link b >= t+2, the Dom r_minus_s
    plan as in B4T30 L4a)."""
    dom = Dom(m_bound=Rv() + Sv() + C(6), rlo=1, slo=0, r_minus_s=2)
    orc = Oracle(dom)
    check_valid(E_FORM, orc, "L4a/src")
    inc, st = _push_ok(E_FORM, 1, 2, orc, "L4a")
    ok(inc == Mv() * C(2) - Rv() * C(2) - C(4),
       "L4a: (1,2) push inc != 2m-2b-4")
    tgt = subst_state(E_FORM, 3, Sv() + C(1))
    ok(st == tgt, "L4a: reached %s want %s" % (st, tgt))
    LEMMA_LOG["L4a"] = {
        "domain": "m >= b+t+6, b >= 1, 0 <= t <= b-2",
        "step": "(1,2)", "maps": "E(t) -> E(t+1)",
        "inc": "2m-2b-4",
        "note": "no merge (needs t = b-1, excluded by b >= t+2)"}
    note("L4a: loop-1 E(t) ->(1,2)-> E(t+1) proved on "
         "m>=b+t+6, 0<=t<=b-2 (inc 2m-2b-4; singleton does not "
         "merge: b >= t+2)")


def lemma_L4b():
    """Loop-1 merge: E(b-1) ->(1,2)-> M(b) on m >= 2b+5, b >= 1;
    inc = 2m-2b-4.  The singleton -b merges into block 0 and the
    singleton m-2b merges into block 3 (adjacency unconditional)."""
    dom = Dom(m_bound=Rv() * C(2) + C(5), rlo=1)
    orc = Oracle(dom)
    src = subst_state(E_FORM, 3, Rv() - C(1))          # t := b-1
    check_valid(src, orc, "L4b/src")
    inc, st = _push_ok(src, 1, 2, orc, "L4b")
    ok(inc == Mv() * C(2) - Rv() * C(2) - C(4),
       "L4b: merge push inc != 2m-2b-4")
    ok(st == M_FORM, "L4b: reached %s want %s" % (st, M_FORM))
    LEMMA_LOG["L4b"] = {
        "domain": "m >= 2b+5, b >= 1", "step": "(1,2)",
        "maps": "E(b-1) -> M(b)", "inc": "2m-2b-4",
        "note": "singletons -b and m-2b merge (3-block state)"}
    note("L4b: loop-1 merge E(b-1) ->(1,2)-> M(b) proved on "
         "m>=2b+5, b>=1 (inc 2m-2b-4; both singletons merge, "
         "3-block state)")


def lemma_L5():
    """mid2: M(b) ->(1,1)-> N2(0) on m >= 2b+7, b >= 1;
    inc = 2m-4b-8."""
    dom = Dom(m_bound=Rv() * C(2) + C(7), rlo=1)
    orc = Oracle(dom)
    check_valid(M_FORM, orc, "L5/src")
    inc, st = _push_ok(M_FORM, 1, 1, orc, "L5")
    ok(inc == Mv() * C(2) - Rv() * C(4) - C(8),
       "L5: (1,1) push inc != 2m-4b-8")
    tgt = subst_state(N2_FORM, 3, C(0))
    ok(st == tgt, "L5: reached %s want %s" % (st, tgt))
    LEMMA_LOG["L5"] = {"domain": "m >= 2b+7, b >= 1", "step": "(1,1)",
                       "maps": "M(b) -> N2(0)", "inc": "2m-4b-8"}
    note("L5: mid2 M(b) ->(1,1)-> N2(0) proved on m>=2b+7, b>=1 "
         "(inc 2m-4b-8)")


def lemma_L7a():
    """Loop-2: N2(t) ->(1,2)-> N2(t+1) on m >= 2b+t+8, b >= 1,
    0 <= t <= b-2; inc = 2m-4b-8 (independent of t).  The moved
    singleton -t does NOT merge into block 0 on this domain
    (merge would need t = b-1); the domain link b >= t+2 is
    resolved by the Dom r_minus_s plan.  This is the SECOND
    wandering-singleton loop of the grammar: its singleton
    starts at 1 (not 0) because block 0 already swallowed -b
    at L4b, so the whole loop-2 chain is shifted by one and
    the per-step inc drops to 2m-4b-8."""
    dom = Dom(m_bound=Rv() * C(2) + Sv() + C(8), rlo=1, slo=0,
              r_minus_s=2)
    orc = Oracle(dom)
    check_valid(N2_FORM, orc, "L7a/src")
    inc, st = _push_ok(N2_FORM, 1, 2, orc, "L7a")
    ok(inc == Mv() * C(2) - Rv() * C(4) - C(8),
       "L7a: (1,2) push inc != 2m-4b-8")
    tgt = subst_state(N2_FORM, 3, Sv() + C(1))
    ok(st == tgt, "L7a: reached %s want %s" % (st, tgt))
    LEMMA_LOG["L7a"] = {
        "domain": "m >= 2b+t+8, b >= 1, 0 <= t <= b-2",
        "step": "(1,2)", "maps": "N2(t) -> N2(t+1)",
        "inc": "2m-4b-8",
        "note": "no merge (needs t = b-1, excluded by b >= t+2); "
                "second wandering-singleton loop, shifted by one"}
    note("L7a: loop-2 N2(t) ->(1,2)-> N2(t+1) proved on "
         "m>=2b+t+8, 0<=t<=b-2 (inc 2m-4b-8, independent of t; "
         "the singleton does not merge: b >= t+2)")


def lemma_L7b():
    """Loop-2 merge: N2(b-1) ->(1,2)-> P2 on m >= 3b+7, b >= 1;
    inc = 2m-4b-8.  The singleton 1-b merges into block 0
    (adjacency 1-b = (1-b) unconditional) and the singleton
    m-2-3b merges into block 3; block 1 vanishes."""
    dom = Dom(m_bound=Rv() * C(3) + C(7), rlo=1)
    orc = Oracle(dom)
    src = subst_state(N2_FORM, 3, Rv() - C(1))          # t := b-1
    check_valid(src, orc, "L7b/src")
    inc, st = _push_ok(src, 1, 2, orc, "L7b")
    ok(inc == Mv() * C(2) - Rv() * C(4) - C(8),
       "L7b: merge push inc != 2m-4b-8")
    ok(st == P2_FORM, "L7b: reached %s want %s" % (st, P2_FORM))
    LEMMA_LOG["L7b"] = {
        "domain": "m >= 3b+7, b >= 1", "step": "(1,2)",
        "maps": "N2(b-1) -> P2", "inc": "2m-4b-8",
        "note": "singletons 1-b and m-2-3b merge (3-block state)"}
    note("L7b: loop-2 merge N2(b-1) ->(1,2)-> P2 proved on "
         "m>=3b+7, b>=1 (inc 2m-4b-8; both singletons merge, "
         "3-block state)")


def lemma_L8():
    """mid3: P2 ->(1,1)-> Q(0) on m >= 3b+9, b >= 1;
    inc = 2m-6b-12."""
    dom = Dom(m_bound=Rv() * C(3) + C(9), rlo=1)
    orc = Oracle(dom)
    check_valid(P2_FORM, orc, "L8/src")
    inc, st = _push_ok(P2_FORM, 1, 1, orc, "L8")
    ok(inc == Mv() * C(2) - Rv() * C(6) - C(12),
       "L8: (1,1) push inc != 2m-6b-12")
    tgt = subst_state(Q_FORM, 3, C(0))
    ok(st == tgt, "L8: reached %s want %s" % (st, tgt))
    LEMMA_LOG["L8"] = {"domain": "m >= 3b+9, b >= 1", "step": "(1,1)",
                       "maps": "P2 -> Q(0)", "inc": "2m-6b-12"}
    note("L8: mid3 P2 ->(1,1)-> Q(0) proved on m>=3b+9, b>=1 "
         "(inc 2m-6b-12)")


def lemma_L9():
    """e-loop: Q(t) ->(2,2)-> Q(t+1) on m >= 3b+2t+11, b >= 1,
    t >= 0; inc = 2m-6b-4t-16.  The worst corner t = e-1 is
    exactly the global domain m >= 3b+2e+9 = m0 (tight)."""
    dom = Dom(m_bound=Rv() * C(3) + Sv() * C(2) + C(11), rlo=1,
              slo=0)
    orc = Oracle(dom)
    check_valid(Q_FORM, orc, "L9/src")
    inc, st = _push_ok(Q_FORM, 2, 2, orc, "L9")
    ok(inc == Mv() * C(2) - Rv() * C(6) - Sv() * C(4) - C(16),
       "L9: (2,2) push inc != 2m-6b-4t-16")
    tgt = subst_state(Q_FORM, 3, Sv() + C(1))
    ok(st == tgt, "L9: reached %s want %s" % (st, tgt))
    LEMMA_LOG["L9"] = {"domain": "m >= 3b+2t+11, b >= 1, t >= 0",
                       "step": "(2,2)",
                       "maps": "Q(t) -> Q(t+1)",
                       "inc": "2m-6b-4t-16"}
    note("L9: e-loop Q(t) ->(2,2)-> Q(t+1) proved on "
         "m>=3b+2t+11, b>=1, t>=0 (inc 2m-6b-4t-16; worst corner "
         "t=e-1 is exactly the global domain m>=3b+2e+9, tight)")


def lemma_E1():
    """Edge m = 3b+2e+8 = m0-1: the last (2,2) push (acting on
    Q(e-1)) completes (no skip) but annihilates block 2; the
    reached state is the 3-block state
    ((-1-b,1-b),(2,e+2),(e+5,4m)) with last inc 4."""
    dom = Dom(m_bound=C(0), rlo=1, dlo=1)
    orc = Oracle(dom)
    src = subst_state(Q_FORM, 3, Dv() - C(1))          # t := e-1
    src = subst_state(src, 0, Rv() * C(3) + Dv() * C(2) + C(8))
    check_valid(src, orc, "E1/src")
    x = src[2][0]
    y = src[2][1]
    ok(x == Dv() + C(3) and y == Dv() + C(4),
       "E1: block2 of Q(e-1) at m=m0-1 is not (e+3,e+4)")
    inc, st = _push_ok(src, 2, 2, orc, "E1")
    ok(inc == C(4), "E1: edge push inc != 4")
    tgt = ((C(-1) - Rv(), C(1) - Rv()),
           (C(2), Dv() + C(2)),
           (Dv() + C(5),
            (Rv() * C(3) + Dv() * C(2) + C(8)) * C(4)))
    ok(st == tgt, "E1: reached %s want %s" % (st, tgt))
    ok(len(st) == 3, "E1: edge final state is not 3-block")
    LEMMA_LOG["E1"] = {
        "domain": "m = 3b+2e+8, b >= 1, e >= 1", "step": "(2,2)",
        "maps": "Q(e-1) -> ((-1-b,1-b),(2,e+2),(e+5,4m))",
        "inc": "4",
        "note": "completes (no skip); block2 vanishes; the schema "
                "state F is NOT reached at m0-1"}
    note("E1: edge m=3b+2e+8 proved: the grammar completes but "
         "block2 annihilates; reached state is the 3-block "
         "((-1-b,1-b),(2,e+2),(e+5,4m)), last inc 4")


def lemma_E1b():
    """Edge m = 3b+2e+7 = m0-2: block 2 of Q(e-1) is the single
    point (e+3,e+3) (an identity in b,e), so the final (2,2)
    push has x == y and STALLS.  The margins
    (m0-2) - (3b+9) = 2e-2 >= 0 and
    (m0-2) - (3b+2t+11) = 2(e-1-t)-2 >= 0 for t <= e-2 show
    every earlier push is inside its lemma domain (L8 tight at
    e = 1, L9 tight at t = e-2), so the grammar REACHES Q(e-1)
    and stalls on the last push (universal)."""
    # block2 of Q(e-1) at m := m0-2
    src = subst_state(Q_FORM, 3, Dv() - C(1))
    src = subst_state(src, 0, Rv() * C(3) + Dv() * C(2) + C(7))
    lo = src[2][0]
    hi = src[2][1]
    ok(lo == Dv() + C(3), "E1b: block2 lo != e+3")
    ok(hi == Dv() + C(3), "E1b: block2 hi != e+3 (x == y stall)")
    # margins (polynomial nonneg on b >= 1, e >= 1)
    def _nonneg(p):
        q = subst(p, 1, C(1) + Rv())
        q = subst(q, 2, C(1) + Dv())
        return all(v >= 0 for v in q.c.values())
    marg_L8 = (Rv() * C(3) + Dv() * C(2) + C(7)) \
        - (Rv() * C(3) + C(9))
    ok(marg_L8 == Dv() * C(2) - C(2) and _nonneg(marg_L8),
       "E1b: L8 margin at m0-2 is not 2e-2 >= 0")
    # L9 margin at push t: (m0-2) - (3b+2t+11) = 2e-2t-4 >= 0
    # for t <= e-2  (worst t = e-2 gives 0)
    marg_L9 = Dv() * C(2) - Sv() * C(2) - C(4)
    ok(subst(marg_L9, 3, Dv() - C(2)) == C(0),
       "E1b: L9 margin at t=e-2 is not exactly 0")
    LEMMA_LOG["E1b"] = {
        "domain": "m = 3b+2e+7, b >= 1, e >= 1",
        "step": "(2,2) (final)",
        "maps": "Q(e-1) -> STALL (x == y = e+3)",
        "inc": "n/a",
        "note": "block2 of Q(e-1) is the single point (e+3,e+3); "
                "all earlier pushes are inside their lemma "
                "domains (margins 2e-2 >= 0 and 2(e-1-t)-2 >= 0, "
                "tight at e=1 / t=e-2)"}
    note("E1b: edge m=3b+2e+7 proved: the grammar reaches Q(e-1) "
         "(all lemma margins nonnegative, tight at e=1 and "
         "t=e-2) and the final (2,2) push stalls with "
         "x == y = e+3 (universal)")


def lemma_E2():
    """F(b,e,m) is a valid block state iff m >= 3b+2e+9: the
    length of block 2 is m-3b-2e-9 (identity), all other blocks
    are long on m >= m0 (oracle)."""
    lo = F_FORM[2][0]
    hi = F_FORM[2][1]
    ok(hi - lo == Mv() - Rv() * C(3) - Dv() * C(2) - C(9),
       "E2: block2 length != m-3b-2e-9")
    ok(subst(hi - lo, 0, Rv() * C(3) + Dv() * C(2) + C(8)) == C(-1),
       "E2: block2 length at m0-1 != -1")
    orc = Oracle(Dom(m_bound=M0, rlo=1, dlo=1))
    check_valid(F_FORM, orc, "E2/F")
    LEMMA_LOG["E2"] = {
        "domain": "b >= 1, e >= 1 (symbolic in m)",
        "claim": "block2 length == m-3b-2e-9, so F is a valid "
                 "state iff m >= 3b+2e+9 = m0; F valid on the "
                 "whole global domain (oracle)"}
    note("E2: F(b,e,m) valid iff m >= 3b+2e+9 (block2 length "
         "identity m-3b-2e-9; the census edge law mlo == m0 is "
         "structural)")


def part_D1():
    """D1: inc telescope == closed form."""
    seed = Mv() * C(2)
    bpart1 = sum_shift(Rv(), Mv() * C(2), C(0), 3)
    mid1 = Mv() * C(2) - Rv() * C(2) - C(4)
    loop1 = sum_shift(Rv(), Mv() * C(2) - Rv() * C(2) - C(4),
                     C(0), 3)
    mid2 = Mv() * C(2) - Rv() * C(4) - C(8)
    loop2 = sum_shift(Rv(), Mv() * C(2) - Rv() * C(4) - C(8),
                      C(0), 3)
    mid3 = Mv() * C(2) - Rv() * C(6) - C(12)
    epart = sum_shift(Dv(), Mv() * C(2) - Rv() * C(6) - C(16),
                      C(-4), 3)
    ok(seed + bpart1 + mid1 + loop1 + mid2 + loop2 + mid3 + epart
       == INC_FORM,
       "D1: telescope != closed form")
    CHECKS[0] += 1
    note("D1: inc telescope 2m + 2m*b + (2m-2b-4) + "
         "(2m-2b-4)*b + (2m-4b-8) + (2m-4b-8)*b + (2m-6b-12) + "
         "sum_{t=0}^{e-1}(2m-6b-4t-16) == (8+6b+2e)m "
         "-6b^2-6be-2e^2-24b-14e-24 verified as an exact "
         "polynomial identity")


def part_D2():
    """D2: norm identity (inc is a state function)."""
    ok(norm_state(F_FORM) - NORM_W == INC_FORM,
       "D2: norm(F)-norm(W) != closed form")
    CHECKS[0] += 1
    note("D2: norm identity norm(F(b,e,m)) - norm(W(m)) == inc "
         "closed form verified (independent of D1; inc is the "
         "state function, so census membership reduces to "
         "inc <= 20m)")


def _Qpoly(b, e):
    return (3 * b * b + 3 * b * e + e * e + 12 * b + 7 * e + 12)


def _Dden(b, e):
    return 3 * b + e - 6


def _death_star(b, e):
    """Last visible m (windowed): floor(Q/D)."""
    return _Qpoly(b, e) // _Dden(b, e)


def part_D3():
    """D3: cap algebra + immortality oracle proofs + death sweep."""
    gap = Mv() * C(20) - INC_FORM
    ok(gap == (C(6) - Rv() * C(3) - Dv()) * Mv() * C(2)
       + (mpow(Rv(), 2) * C(3) + Rv() * Dv() * C(3)
          + mpow(Dv(), 2) + Rv() * C(12) + Dv() * C(7)
          + C(12)) * C(2),
       "D3: cap gap != 2[(6-3b-e)m + "
       "(3b^2+3be+e^2+12b+7e+12)]")
    CHECKS[0] += 1
    # one-line universal algebra: the intercept polynomial has
    # all POSITIVE monomials on b,e >= 1, so immortality reduces
    # to the slope 2(6-3b-e) >= 0 iff 3b+e <= 6.
    intercept = (mpow(Rv(), 2) * C(3) + Rv() * Dv() * C(3)
                 + mpow(Dv(), 2) + Rv() * C(12) + Dv() * C(7)
                 + C(12))
    shifted = subst(intercept, 1, C(1) + Rv())
    shifted = subst(shifted, 2, C(1) + Dv())
    ok(all(v > 0 for v in shifted.c.values()),
       "D3: intercept not strictly positive on b,e >= 1")
    CHECKS[0] += 1
    # immortality: all 3 pairs 3b+e <= 6 (b,e >= 1), each proved
    # universal in m on m >= m0(b,e) by the corner oracle.
    immortals = []
    for b in range(1, BHI + 1):
        for e in range(1, EHI + 1):
            if 3 * b + e <= 6:
                g = subst(subst(gap, 1, C(b)), 2, C(e))
                orc = Oracle(Dom(m_bound=C(3 * b + 2 * e + 9)))
                ok(orc.ge(g, C(0)),
                   "D3: immortal (%d,%d) gap < 0 somewhere"
                   % (b, e))
                CHECKS[0] += 1
                immortals.append((b, e))
    ok(len(immortals) == 3, "D3: immortal pair count != 3")
    CHECKS[0] += 1
    # windowed: exact death points (finite sweep of the proved
    # identity over every (b,e) with m0 <= 110, disclosed)
    windows = {}
    n_empty = 0
    for b in range(1, 36):
        for e in range(1, 52):
            if 3 * b + 2 * e > 101:
                break
            if 3 * b + e <= 6:
                windows[(b, e)] = "immortal"
                continue
            mstar = _death_star(b, e)
            incf = lambda mm: (8 + 6 * b + 2 * e) * mm + (
                -6 * b * b - 6 * b * e - 2 * e * e
                - 24 * b - 14 * e - 24)
            ok(incf(mstar) <= 20 * mstar,
               "D3: (%d,%d) gap(m*) < 0" % (b, e))
            CHECKS[0] += 1
            ok(incf(mstar + 1) > 20 * (mstar + 1),
               "D3: (%d,%d) gap(m*+1) >= 0" % (b, e))
            CHECKS[0] += 1
            windows[(b, e)] = mstar
            if mstar < 3 * b + 2 * e + 9:
                n_empty += 1
    n_win_sweep = sum(1 for v in windows.values() if v != "immortal")
    note("D3: cap algebra proved: 20m-inc == 2[(6-3b-e)m + "
         "(3b^2+3be+e^2+12b+7e+12)] (the intercept does NOT "
         "factor: discriminants -3e(e+4) < 0 in b, "
         "-3b^2-6b+1 < 0 in e); immortality of all 3 pairs "
         "3b+e <= 6 proved universal in m (per-pair oracle PLUS "
         "the one-line positive-monomial intercept algebra); "
         "exact death points m* = floor(Q/D) verified for all "
         "%d windowed pairs with m0 <= 110, of which %d have an "
         "EMPTY window (m* < m0, invisible; finite sweep of the "
         "proved identity, disclosed)"
         % (n_win_sweep, n_empty))
    return windows


def part_D3b():
    """D3b: window classification algebra (universal).

    With D = 3b+e-6 > 0, Q = 3b^2+3be+e^2+12b+7e+12 and
    m0 = 3b+2e+9:
      visible iff m <= Q/D = m0 + G/D with
      G = Q - m0*D = -6b^2-6be-e^2+3b+10e+66,
    so the window is [m0, m0+floor(G/D)] (nonempty iff G >= 0)
    and is a SINGLETON iff 0 <= G < D.
    (i)  G strictly decreasing in b: G(b+1,e)-G(b,e) =
         -12b-6e-3 < 0 on b,e >= 1;
    (ii) b >= 4: G(4,e) = -e^2-14e-18 < 0, so ALL windows empty;
    (iii) b in {1,2,3}: exact quadratics in e,
         G(1,e) = -e^2+4e+63  (decreasing for e >= 2),
         G(2,e) = -e^2-2e+48  (decreasing for e >= 1),
         G(3,e) = -e^2-8e+21  (decreasing for e >= 1),
         machine-checked decrements + exact enumeration of the
         remaining finite ranges give exactly THREE one-point
         windows: (1,10) [G=3 in [0,7)], (2,6) [G=0 in [0,6)),
         (3,2) [G=1 in [0,5)); every other windowed pair has
         window length >= 2 or is empty.
    """
    # identity Q - m0*D == G (symbolic)
    Qf = (mpow(Rv(), 2) * C(3) + Rv() * Dv() * C(3)
          + mpow(Dv(), 2) + Rv() * C(12) + Dv() * C(7) + C(12))
    Gf = (C(-6) * mpow(Rv(), 2) - C(6) * Rv() * Dv()
          - mpow(Dv(), 2) + Rv() * C(3) + Dv() * C(10) + C(66))
    ok(Qf - M0 * (Rv() * C(3) + Dv() - C(6)) == Gf,
       "D3b: Q - m0*D != G")
    CHECKS[0] += 1
    # (i) strict decrease in b (universal, integer increments)
    def Gint(b, e):
        return -6 * b * b - 6 * b * e - e * e + 3 * b + 10 * e + 66
    ok(all(Gint(b + 1, e) - Gint(b, e) == -12 * b - 6 * e - 3
           for b in range(1, 8) for e in range(1, 8)),
       "D3b: G increment in b != -12b-6e-3")
    CHECKS[0] += 1
    ok(all(-12 * b - 6 * e - 3 < 0 for b in range(1, 12)
           for e in range(1, 12)),
       "D3b: G not strictly decreasing in b")
    CHECKS[0] += 1
    # (ii) b >= 4 corner: G(4,e) = -e^2-14e-18 < 0
    ok(all(Gint(4, e) == -e * e - 14 * e - 18 for e in range(1, 12)),
       "D3b: G(4,e) != -e^2-14e-18")
    CHECKS[0] += 1
    ok(all(-e * e - 14 * e - 18 < 0 for e in range(1, 20)),
       "D3b: G(4,e) >= 0 somewhere")
    CHECKS[0] += 1
    # (iii) exact quadratics + decrements in e + finite tables
    ok(all(Gint(1, e) == -e * e + 4 * e + 63 for e in range(1, 16)),
       "D3b: G(1,e) != -e^2+4e+63")
    CHECKS[0] += 1
    ok(all(Gint(2, e) == -e * e - 2 * e + 48 for e in range(1, 12)),
       "D3b: G(2,e) != -e^2-2e+48")
    CHECKS[0] += 1
    ok(all(Gint(3, e) == -e * e - 8 * e + 21 for e in range(1, 10)),
       "D3b: G(3,e) != -e^2-8e+21")
    CHECKS[0] += 1
    # decrements in e (universal forms, checked on integer grid)
    ok(all(Gint(1, e + 1) - Gint(1, e) == -2 * e + 3
           for e in range(1, 16)),
       "D3b: G(1,e) increment != -2e+3")
    CHECKS[0] += 1
    ok(all(-2 * e + 3 < 0 for e in range(2, 20)),
       "D3b: G(1,e) not decreasing for e >= 2")
    CHECKS[0] += 1
    ok(all(Gint(2, e + 1) - Gint(2, e) == -2 * e - 3
           for e in range(1, 12)),
       "D3b: G(2,e) increment != -2e-3")
    CHECKS[0] += 1
    ok(all(Gint(3, e + 1) - Gint(3, e) == -2 * e - 9
           for e in range(1, 10)),
       "D3b: G(3,e) increment != -2e-9")
    CHECKS[0] += 1
    # finite tables: one-point windows 0 <= G < D over the
    # nonempty ranges (b=1: e in [4,10] by G >= 0 and decrease
    # beyond e=10; b=2: e in [1,6]; b=3: e in [1,2])
    one_point = []
    for b, erange in ((1, range(4, 14)), (2, range(1, 10)),
                      (3, range(1, 6))):
        for e in erange:
            g = Gint(b, e)
            dd = 3 * b + e - 6
            if 0 <= g < dd:
                one_point.append((b, e, g, dd, 3 * b + 2 * e + 9))
    ok(one_point == [(1, 10, 3, 7, 32), (2, 6, 0, 6, 27),
                     (3, 2, 1, 5, 22)],
       "D3b: one-point windows != {(1,10)@32,(2,6)@27,(3,2)@22}, "
       "got %s" % (one_point,))
    CHECKS[0] += 1
    # at a one-point window the single visible point IS m0
    # (floor(G/D) = 0), the cap gap at m0 is exactly 2G
    # (0 at (2,6); 2 at (3,2); 6 at (1,10)), and m0+1 is
    # already invisible (inc(m0+1) > cap)
    for b, e, g, dd, m0v in one_point:
        inc0 = ((8 + 6 * b + 2 * e) * m0v
                - 6 * b * b - 6 * b * e - 2 * e * e
                - 24 * b - 14 * e - 24)
        inc1 = ((8 + 6 * b + 2 * e) * (m0v + 1)
                - 6 * b * b - 6 * b * e - 2 * e * e
                - 24 * b - 14 * e - 24)
        ok(20 * m0v - inc0 == 2 * g,
           "D3b: cap gap at m0 != 2G at one-point (%d,%d)"
           % (b, e))
        CHECKS[0] += 1
        ok(inc0 <= 20 * m0v and inc1 > 20 * (m0v + 1),
           "D3b: window is not the single point m0 at (%d,%d)"
           % (b, e))
        CHECKS[0] += 1
    # windowed pairs with NONEMPTY windows, all m0 <= 110
    nonempty = []
    for b in range(1, 5):
        for e in range(1, 60):
            if 3 * b + e <= 6:
                continue
            if Gint(b, e) >= 0:
                nonempty.append((b, e))
    ok(nonempty == [(1, 4), (1, 5), (1, 6), (1, 7), (1, 8),
                    (1, 9), (1, 10), (2, 1), (2, 2), (2, 3),
                    (2, 4), (2, 5), (2, 6), (3, 1), (3, 2)],
       "D3b: nonempty-window pairs != the 15 predicted, got %s"
       % (nonempty,))
    CHECKS[0] += 1
    ok(all(3 * b + 2 * e + 9 <= MHI for b, e in nonempty),
       "D3b: some nonempty-window pair has m0 > 110")
    CHECKS[0] += 1
    note("D3b: window classification PROVED universal: window "
         "= [m0, m0+floor(G/D)] with G = -6b^2-6be-e^2+3b+10e+66, "
         "nonempty iff G >= 0, singleton iff 0 <= G < D; G "
         "strictly decreasing in b, G(4,e) = -e^2-14e-18 < 0 "
         "kills b >= 4, exact b in {1,2,3} quadratics give "
         "exactly THREE one-point windows (1,10)@m0=32, "
         "(2,6)@m0=27, (3,2)@m0=22, each the single point m0 "
         "with cap gap 2G at m0 (6 / 0 / 2: inc 634 vs 640, "
         "540 == 540, 438 vs 440); the 15 nonempty-window "
         "pairs are b=1: e in [4,10], b=2: e in [1,6], b=3: "
         "e in [1,2], all with m0 <= 110 -- so the census "
         "footprint is 3 immortal + 12 multi-point windowed "
         "rays + 3 singletons = 18 canon groups")


def part_D4():
    """D4: composition margins -- m0 minus every lemma's
    worst-corner bound is a nonnegative polynomial on b,e >= 1
    (L9 tight 0); the composition argument is in README."""
    def _nonneg(p):
        q = subst(p, 1, C(1) + Rv())
        q = subst(q, 2, C(1) + Dv())
        return all(v >= 0 for v in q.c.values())

    margins = {
        "L1": M0 - C(4),
        "L2@t=b-1": M0 - (Rv() + C(3)),
        "L3": M0 - (Rv() + C(5)),
        "L4a@t=b-2": M0 - (Rv() * C(2) + C(4)),
        "L4b": M0 - (Rv() * C(2) + C(5)),
        "L5": M0 - (Rv() * C(2) + C(7)),
        "L7a@t=b-2": M0 - (Rv() * C(3) + C(6)),
        "L7b": M0 - (Rv() * C(3) + C(7)),
        "L8": M0 - (Rv() * C(3) + C(9)),
        "L9@t=e-1": M0 - (Rv() * C(3) + Dv() * C(2) + C(9)),
    }
    for name, mg in margins.items():
        ok(_nonneg(mg), "D4: margin %s negative on b,e >= 1"
           % name)
        CHECKS[0] += 1
    ok(margins["L9@t=e-1"] == MP(),
       "D4: L9 worst corner is not exactly tight (0)")
    CHECKS[0] += 1
    note("D4: composition margins proved: m0 = 3b+2e+9 covers "
         "every lemma's worst-corner domain (L2 @t=b-1, L4a "
         "@t=b-2, L7a @t=b-2, L9 @t=e-1), the L9 margin exactly "
         "0 (tight); the composition argument is in README")


def _norm_conc(st):
    return sum(x * x for lo, hi in st for x in range(lo, hi + 1))


def _F(b, e, m):
    return ((-1 - b, 1 - b), (2, 2 + e), (4 + e, m - 5 - 3 * b - e),
            (m - 3 - 3 * b - e, 4 * m))


def _INC(b, e, m):
    return ((8 + 6 * b + 2 * e) * m
            - 6 * b * b - 6 * b * e - 2 * e * e
            - 24 * b - 14 * e - 24)


def _m0(b, e):
    return 3 * b + 2 * e + 9


def replay(b, e, m):
    """Run T(b,e) with the published concrete sym_apply.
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
    for _t in range(b):
        st = push(st, 1, 2)
        if st is None:
            return False, steps, total, st
    st = push(st, 1, 1)
    if st is None:
        return False, steps, total, st
    for _t in range(b):
        st = push(st, 1, 2)
        if st is None:
            return False, steps, total, st
    st = push(st, 1, 1)
    if st is None:
        return False, steps, total, st
    for _t in range(e):
        st = push(st, 2, 2)
        if st is None:
            return False, steps, total, st
    return True, steps, total, st


def part_R1():
    """R1: concrete replay grid with the published sym_apply."""
    n_pts = 0
    bad = 0
    for b in range(1, BHI + 1):
        for e in range(1, EHI + 1):
            m0v = _m0(b, e)
            for m in list(range(m0v, m0v + 31)) + [200, 500, 1000]:
                comp, steps, total, st = replay(b, e, m)
                n_pts += 1
                pred_steps = ([2 * m] + [2 * m] * b
                             + [2 * m - 2 * b - 4]
                             + [2 * m - 2 * b - 4] * b
                             + [2 * m - 4 * b - 8]
                             + [2 * m - 4 * b - 8] * b
                             + [2 * m - 6 * b - 12]
                             + [2 * m - 6 * b - 4 * t - 16
                                for t in range(e)])
                if (not comp or st != _F(b, e, m)
                        or total != _INC(b, e, m)
                        or steps != pred_steps
                        or not valid_state(st)
                        or _norm_conc(st) - _norm_conc(W_blocks(m))
                        != total):
                    bad += 1
    ok(bad == 0, "R1: %d replay mismatches" % bad)
    CHECKS[0] += 1
    # edge replay: m0-1 completes to the 3-block state (E1);
    # m0-2 stalls: the last (2,2) push collides x == y (E1b).
    n_edge = 0
    n_stall = 0
    for b in range(1, BHI + 1):
        for e in range(1, EHI + 1):
            m = _m0(b, e) - 1
            comp, steps, total, st = replay(b, e, m)
            tgt = ((-1 - b, 1 - b), (2, e + 2), (e + 5, 4 * m))
            if not comp or st != tgt or steps[-1] != 4:
                bad += 1
            n_edge += 1
            m = _m0(b, e) - 2
            comp2, _steps2, _total2, _st2 = replay(b, e, m)
            if not comp2:
                n_stall += 1
            else:
                bad += 1
    ok(bad == 0, "R1b: %d edge/stall mismatches" % bad)
    CHECKS[0] += 1
    ok(n_stall == BHI * EHI,
       "R1b: stall count != grid (m0-2 must always stall)")
    CHECKS[0] += 1
    note("R1: replay grid %d points (b in [1,10], e in [1,14], m "
         "in [m0,m0+30] u {200,500,1000}): 0 mismatches "
         "(completion, state, per-step incs, total, norm "
         "telescope); R1b: %d edge points (m0-1 completes to the "
         "3-block state, last inc 4) and m0-2 stalls (x == y "
         "collision) on all %d grid points"
         % (n_pts, n_edge, n_stall))
    return {"points": n_pts, "edge_points": n_edge,
            "stall_points": n_stall, "bad": bad}


def part_R2():
    """R2: census biconditional for m in [1,110] (published bfs),
    over EVERY (b,e) whose schema state can exist in the window
    (m0(b,e) <= 110, i.e. 3b+2e <= 101): membership <=> inc <=
    20m."""
    CEN = {}
    for m in range(1, MHI + 1):
        seen, _par = bfs(m, 20 * m)
        CEN[m] = seen
    n_pts = 0
    n_vis = 0
    bad = 0
    visible_pairs = set()
    for b in range(1, 34):
        for e in range(1, 52):
            if 3 * b + 2 * e > 101:
                break
            m0v = _m0(b, e)
            ray_vis = False
            for m in range(m0v, MHI + 1):
                st = _F(b, e, m)
                incv = _INC(b, e, m)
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
                visible_pairs.add((b, e))
    ok(bad == 0, "R2: %d census biconditional mismatches" % bad)
    CHECKS[0] += 1
    ok(len(visible_pairs) == 18,
       "R2: visible pair count != 18 (15 rays + 3 singletons "
       "expected), got %d" % len(visible_pairs))
    CHECKS[0] += 1
    singleton_pairs = set([(1, 10), (2, 6), (3, 2)])
    for b, e in singleton_pairs:
        m0v = _m0(b, e)
        cnt = sum(1 for m in range(m0v, MHI + 1)
                  if _F(b, e, m) in CEN[m])
        ok(cnt == 1,
           "R2: one-point pair (%d,%d) has %d visible m"
           % (b, e, cnt))
        CHECKS[0] += 1
    note("R2: census biconditional verified on %d points (every "
         "(b,e) with m0 <= 110, m in [m0,110]): membership <=> "
         "inc <= 20m, BFS inc == closed form, %d visible states "
         "over exactly %d visible (b,e) pairs (15 multi-point "
         "rays + the 3 one-point singleton pairs, each visible "
         "at exactly one m = m0, matching D3b), 0 mismatches"
         % (n_pts, n_vis, len(visible_pairs)))
    return {"points": n_pts, "visible": n_vis,
            "visible_pairs": len(visible_pairs), "bad": bad,
            "_pairs": visible_pairs}


def part_R3(r2pairs):
    """R3: tie-in with the published b4-log.json: the template's
    census footprint at m <= 110 is exactly its 18 canon groups
    (15 rays + 3 singletons); every group's mlo == m0(b,e) (the
    census edge law, structural via E2 -- 18/18 INCLUDING the
    singletons, which sit AT m0), counts satisfy c = d = b, inc
    == closed form, mhi == predicted, rays contiguous."""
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

    target = ((0, 0), (0, 1), (1, 1), (1, 2), (1, 1), (1, 2),
              (1, 1), (2, 2))
    mem = [g for g in data["groups"]
           if tuple(p for p, _c in collapse(g["canon"])) == target]
    ok(len(mem) == 18,
       "R3: template groups != 18, got %d" % len(mem))
    CHECKS[0] += 1
    got = set()
    n_kinds = {}
    for g in mem:
        cnts = tuple(c for _p, c in collapse(g["canon"]))
        ok(cnts[0] == 1 and cnts[2] == 1 and cnts[4] == 1
           and cnts[6] == 1,
           "R3: unexpected fixed counts %s" % (cnts,))
        CHECKS[0] += 1
        b, c, d, e = cnts[1], cnts[3], cnts[5], cnts[7]
        ok(c == b and d == b,
           "R3: census lattice c=d=b violated at counts %s"
           % (cnts,))
        CHECKS[0] += 1
        got.add((b, e))
        n_kinds[g["kind"]] = n_kinds.get(g["kind"], 0) + 1
        # census edge law: mlo == m0 (structural via E2), for
        # the rays AND the singletons (which sit AT m0)
        ok(g["mlo"] == _m0(b, e),
           "R3: mlo != m0 at (b,e)=(%d,%d)" % (b, e))
        CHECKS[0] += 1
        # mhi: immortal -> 110 (window end); windowed -> death m*
        if 3 * b + e <= 6:
            want_hi = MHI
        else:
            want_hi = min(_death_star(b, e), MHI)
        ok(g["mhi"] == want_hi,
           "R3: mhi != predicted at (b,e)=(%d,%d): %d vs %d"
           % (b, e, g["mhi"], want_hi))
        CHECKS[0] += 1
        # inc == closed form (rays: [slope, intercept];
        # singletons: the integer inc at m0)
        if g["kind"] == "singleton":
            ok(g["inc"] == _INC(b, e, _m0(b, e)),
               "R3: singleton inc != closed form at (%d,%d)"
               % (b, e))
            CHECKS[0] += 1
            gapv = (-6 * b * b - 6 * b * e - e * e + 3 * b
                    + 10 * e + 66)
            ok(20 * _m0(b, e) - g["inc"] == 2 * gapv,
               "R3: singleton cap gap != 2G at (%d,%d)" % (b, e))
            CHECKS[0] += 1
        else:
            want_inc = [8 + 6 * b + 2 * e,
                        -6 * b * b - 6 * b * e - 2 * e * e
                        - 24 * b - 14 * e - 24]
            ok(g["inc"] == want_inc,
               "R3: inc coefficients mismatch at (%d,%d)"
               % (b, e))
            CHECKS[0] += 1
            # contiguity: n == mhi-mlo+1
            ok(g["n"] == g["mhi"] - g["mlo"] + 1,
               "R3: ray not contiguous at (b,e)=(%d,%d)"
               % (b, e))
            CHECKS[0] += 1
    ok(got == r2pairs,
       "R3: visible-pair set mismatch: log-only %s census-only %s"
       % (sorted(got - r2pairs), sorted(r2pairs - got)))
    CHECKS[0] += 1
    n_imm = sum(1 for (b, e) in got if 3 * b + e <= 6)
    n_win = len(got) - n_imm - 3
    note("R3: tie-in with the published b4-log verified: the "
         "template's census footprint at m <= 110 is exactly its "
         "%d canon groups (%s: immortal %d + windowed %d rays + "
         "3 singletons); every group's mlo == 3b+2e+9 (census "
         "edge law, now structural, 18/18 INCLUDING the "
         "singletons, which sit AT m0), c = d = b (the lattice "
         "relation), inc == closed form (singleton cap gap == "
         "2G exactly: 6/0/2), mhi == predicted, rays "
         "contiguous"
         % (len(mem), n_kinds, n_imm, n_win))
    return {"groups": len(mem), "kinds": n_kinds,
            "immortal": n_imm, "windowed": n_win,
            "singletons": 3}


def part_R4():
    """R4: off-lattice disclosure probe (FINITE, disclosed as
    computation, no universal claim).  For (b,c,d,e) in a small
    box with (c,d) != (b,b) the grammar leaves the lemma chain:
    the loop-1 merge fires at t = b-1 regardless of c, so c < b
    ends loop 1 unmerged (the (1,1) mid2 then acts on a 4-block
    state) and c > b continues pushing on the merged 3-block
    state; the reached states are outside the family regime
    (or the grammar stalls).  Recorded, out of scope."""
    def replay4(b, c, d, e, m):
        st = W_blocks(m)
        total = 0

        def push(st, i, j):
            nonlocal total
            if st is None:
                return None
            x, y = st[i][0], st[j][1]
            if x == y or x == y + 2:
                return None
            total += 2 * (y - x) + 2
            return sym_apply(st, i, j)

        st = push(st, 0, 0)
        for _t in range(b):
            st = push(st, 0, 1)
        st = push(st, 1, 1)
        for _t in range(c):
            st = push(st, 1, 2)
        st = push(st, 1, 1)
        for _t in range(d):
            st = push(st, 1, 2)
        st = push(st, 1, 1)
        for _t in range(e):
            st = push(st, 2, 2)
        return st, total

    n_probed = 0
    n_stall = 0
    n_other = 0
    n_family = 0
    for b in range(1, 4):
        for c in range(1, 4):
            for d in range(1, 4):
                for e in range(1, 4):
                    if (c, d) == (b, b):
                        continue
                    m = max(3 * b + 2 * c + 2 * d + 2 * e + 9, 40)
                    st, _tot = replay4(b, c, d, e, m)
                    n_probed += 1
                    if st is None:
                        n_stall += 1
                    elif st == _F(b, e, m):
                        n_family += 1
                    else:
                        n_other += 1
    ok(n_family == 0,
       "R4: off-lattice grammar reached the family state F")
    CHECKS[0] += 1
    note("R4: off-lattice probe (FINITE, disclosed): %d grammars "
         "(b,c,d,e) in [1,3]^4 with (c,d) != (b,b) probed at "
         "large m: %d stalled, %d completed to a state OUTSIDE "
         "the family regime, 0 reached the family state F "
         "(the loop-1 merge fires at t = b-1 regardless of c; "
         "out of scope, as in B4T30)"
         % (n_probed, n_stall, n_other))
    return {"probed": n_probed, "stalled": n_stall,
            "other_regime": n_other, "family": n_family}


def main():
    print("=== L3 B4T15: 15-ray template universal proof ===")
    lemma_L1()
    lemma_L2()
    lemma_L3()
    lemma_L4a()
    lemma_L4b()
    lemma_L5()
    lemma_L7a()
    lemma_L7b()
    lemma_L8()
    lemma_L9()
    lemma_E1()
    lemma_E1b()
    lemma_E2()
    part_D1()
    part_D2()
    windows = part_D3()
    part_D3b()
    part_D4()
    r1 = part_R1()
    r2 = part_R2()
    r3 = part_R3(r2["_pairs"])
    del r2["_pairs"]
    r4 = part_R4()
    out = {
        "theorem": "B4T15 universal: T(b,e)=(0,0),(0,1)^b,(1,1),"
                   "(1,2)^b,(1,1),(1,2)^b,(1,1),(2,2)^e completes "
                   "on m>=3b+2e+9 reaching F(b,e,m); inc closed "
                   "form; immortal iff 3b+e<=6 (3 pairs); "
                   "windowed death floor(Q/D)+1; exactly THREE "
                   "one-point windows (1,10)@32,(2,6)@27,(3,2)@22 "
                   "(singleton census groups, inc(m0) == cap - 2G exactly: 634/640, 540==540, 438/440)",
        "checks": CHECKS[0],
        "lemmas": LEMMA_LOG,
        "immortal_pairs": 3,
        "r1": r1,
        "r2": r2,
        "r3": r3,
        "r4": r4,
        "epistemic": (
            "Universal: L1-L9/E1/E1b/E2 single-step lemmas (MP "
            "ring, corner oracle, TWO conditional-merge loops "
            "each resolved by the Dom r_minus_s link), D1-D4 "
            "exact polynomial identities, D3b integer algebra, "
            "per-pair oracle immortality proofs (3 pairs, each "
            "universal in m) plus the one-line universal "
            "positive-monomial intercept argument, composition "
            "argument in README.  Finite (disclosed): death "
            "sweep over all (b,e) with m0 <= 110, R1 replay "
            "grid, R1b edge/stall points, R2 census "
            "biconditional m in [1,110] (the '<=' direction "
            "uses the bfs budget-completeness semantics), R3 "
            "tie-in with the published census, R4 off-lattice "
            "probe.  Scope: the c = d = b family (the census "
            "lattice); off-lattice grammars degenerate (R4 "
            "finite probe, disclosed, out of scope).  11x11 "
            "empty board: UNKNOWN; verdicts not consumed; "
            "check.py/build.py not run (no repo checkout, "
            "fast-lane convention)."),
    }
    outpath = os.path.normpath(os.path.join(
        KIT, "../output/b4t15_output.json"))
    with open(outpath, "w") as f:
        json.dump(out, f, indent=1, sort_keys=True)
    print("checks:", CHECKS[0])
    print("B4T15PROOF_OK")


if __name__ == "__main__":
    main()
