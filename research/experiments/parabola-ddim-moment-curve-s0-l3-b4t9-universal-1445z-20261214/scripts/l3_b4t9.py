#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""L3 B4T9: universal proof for the 9-ray template family
T(b,f) = (0,0),(0,1)^b,(1,1),(1,2)^b,(1,1),(1,2)^b,(1,1),(1,2)^b,
         (1,1),(2,2)^f                     (b, f >= 1).

The census lattice relation c1 = c2 = c3 = b (all three (1,2)-loop
counts equal the (0,1) count; K2331 step 3: varying positions
[1,3,5,7,9], hull_dim 2 -- 9 census RAYS, 0 singletons) is taken
as the DEFINITION of the family (K2335/K2337 precedent).  This is
the template K2331 step 3 flagged as the cascade-resistant deg2-loo
anomaly: its 9 members needed leave-one-out fitting, with member 0
(counts all 1) dropped as a "merge-degenerate anomaly".  The
universal proof DERIVES the schema, so the anomaly status resolves:
the true F(b,f,m) formula covers ALL 9 members INCLUDING (1,1) --
the "merge-degenerate" character of (1,1) is simply the b=1 corner
where every (1,2)^b loop is a PURE MERGE (the non-merge segment
t = 0..b-2 is empty; the merge lemmas L4b/L6b/L8b fire at t = 0),
and the loo rank-deficiency was a fitting artifact of the members'
hull coordinates (7 of the 9 points collinear on b=1), not a
state-schema anomaly.  The published b4fam3 endpoint certificate
rows match the universal formula exactly; the published inc
intercept certificate is one of the non-unique certificates valid
on the kept members (v1 in {0,1}) -- the universal inc intercept
adds the -12b^2 term the fit could not see.

Setting (identical to the published census protocol): W(m) =
((0, m-1), (m+1, 4m)) in relative coordinates A=0, block exchange
push (i,j): x = w[i][0] -> x-1 paired with y = w[j][1] -> y+1,
per-step inc = 2(y-x)+2, census cap = 20m, skip when x == y or
x == y+2.  This is the 6th-largest fitted family template of the
K2331 4-block leftover decomposition (9 of the 226 clean affine
m-rays; the K2331 step-5 domain law m >= 11+4b+2f).

THEOREM B4T9 (machine-checked below; universal claims via the
single-step lemmas L1-L10 + the edge lemmas E1/E1b/E2 + the
composition argument in README.md; finite claims disclosed):

C  (completion + state)  For every b >= 1, f >= 1 and every
   m >= m0(b,f) = 4b+2f+11 the grammar T(b,f) completes on W(m)
   (no push skipped) and reaches exactly
     F(b,f,m) = ((-1-b,2-b), (3,f+3), (f+5,m-4b-6-f),
                 (m-4b-4-f,4m)).
   For m = m0-1 = 4b+2f+10 the grammar still completes but the
   final (2,2) push annihilates block 2 (E1): the reached state
   is the 3-block state ((-1-b,2-b),(3,f+3),(f+6,4m)) with last
   inc 4.  For m = m0-2 = 4b+2f+9 the grammar completes every
   push except the final (2,2) (t = f-1), which STALLS with
   x == y == f+4 (E1b -- the K2335/K2337 stall pattern, here
   structural: the L10 margin at t = f-2 is exactly 0 and the
   L9 margin 2f-2 is tight at f = 1).  F(b,f,m) is a valid
   block state iff m >= 4b+2f+11 = m0 (E2: block 2 has
   hi-lo = m-4b-2f-11), so the census edge law mlo == m0
   (K2331 step 5, 9/9 rays) is structural.
I  (inc)  Total inc on completion (m >= m0):
     (10+8b+2f)m - 12b^2 - 8bf - 44b - 2f^2 - 18f - 40.
   Per-step incs: seed (0,0): 2m; each (0,1) push: 2m; the first
   (1,1) push: 2m-2b-4; every loop-1 (1,2) push (b of them,
   including the merge): 2m-2b-4; the second (1,1) push:
   2m-4b-8; every loop-2 (1,2) push: 2m-4b-8; the third (1,1)
   push: 2m-6b-12; every loop-3 (1,2) push: 2m-6b-12; the fourth
   (1,1) push: 2m-8b-16; the t-th (2,2) push (t = 0..f-1):
   2m-8b-4t-20.  Every step inc >= 4.
V  (visibility)  inc is the state function norm(F)-norm(W) (D2),
   so F lies in census(20m) iff total inc <= 20m, and
     20m - inc = 2[(5-4b-f)m + Q],  Q = 6b^2+4bf+f^2+22b+9f+20
   (D3).  The intercept Q is IRREDUCIBLE over Q (the second
   fully-unfactored cap, after K2337): as a quadratic in f over
   Q(b) its discriminant is -8b^2-16b+1 < 0 for b >= 1 (not a
   square in Q(b): negative leading coefficient); as a quadratic
   in b over Q(f) its discriminant is -8f^2-40f+4 < 0 for
   f >= 1; and the slope factor (4b+f-5) does not divide Q
   (at f = 5-4b the intercept is 6b^2-34b+90, nonzero: 62 at
   b=1), so the bracket admits no product-of-linear-forms
   factorization.
     b+2d... rather: 4b+f <= 5 (exactly ONE pair (1,1), the
   first single-immortal template): visible for ALL m >= m0
   (IMMORTAL; slope 2(5-4b-f) >= 0 and the intercept 2Q > 0
   -- a one-line universal argument: every monomial of
   6b^2+4bf+f^2+22b+9f+20 is positive on b,f >= 1);
     4b+f >= 6: visible iff m <= Q/D with D = 4b+f-5;
               death_m = floor(Q/D) + 1
               (the K2330 R5 death law, proved for this
               template; verified for all windowed pairs with
               m0 <= 110).
   Window classification (D3b, universal integer algebra):
   with G(b,f) = Q - m0*D = -10b^2-8bf-f^2-2b+8f+75 the window
   is [m0, m0+floor(G/D)] (nonempty iff G >= 0) and is a
   SINGLETON iff 0 <= G < D.  G is strictly decreasing in b
   (increment -20b-8f-12 < 0); G(3,f) = -f^2-16f-21 < 0 kills
   all b >= 3; the exact tables for b in {1,2} give exactly 8
   windowed pairs: b=1: f in [2,7] (G = 63-f^2, lengths
   60/28/16/10/6/3), b=2: f in {1,2} (G = 22/11, lengths 6/3) --
   and NO one-point window (every windowed pair has G >= D; the
   census footprint at m <= 110 is exactly the 9 published rays
   (1 immortal + 8 windowed), 0 singletons).

Machine checks in this file (variable slots of the MP ring:
(m, r, d, s) = (m, b, f, t)):
  L1  seed    W ->(0,0)-> B(0)       universal, m >= 4
  L2  b-loop  B(t) ->(0,1)-> B(t+1)  universal, m >= t+4, t >= 0
  L3  mid1    B(b) ->(1,1)-> E(0)    universal, m >= b+5, b >= 1
  L4a loop1   E(t) ->(1,2)-> E(t+1)  universal, m >= b+t+6,
      0 <= t <= b-2 (no merge; the Dom r_minus_s link b >= t+2,
      as in K2335/K2336/K2337)
  L4b merge1  E(b-1) ->(1,2)-> M1    universal, m >= 2b+5, b >= 1
      (the wandering singleton -b merges into block 0; at b = 1
      the loop segment is EMPTY and this is the FIRST push -- the
      merge-degenerate corner, handled uniformly)
  L5  mid2    M1 ->(1,1)-> N1(0)     universal, m >= 2b+7
  L6a loop2   N1(t) ->(1,2)-> N1(t+1) universal, m >= 2b+t+8,
      0 <= t <= b-2 (r_minus_s)
  L6b merge2  N1(b-1) ->(1,2)-> M2   universal, m >= 3b+7
  L7  mid3    M2 ->(1,1)-> N2(0)     universal, m >= 3b+9
  L8a loop3   N2(t) ->(1,2)-> N2(t+1) universal, m >= 3b+t+10,
      0 <= t <= b-2 (r_minus_s)
  L8b merge3  N2(b-1) ->(1,2)-> M3   universal, m >= 4b+9
  L9  mid4    M3 ->(1,1)-> Q(0)      universal, m >= 4b+11
  L10 f-loop  Q(t) ->(2,2)-> Q(t+1)  universal, m >= 4b+2t+13,
      t >= 0 (both merges of the (2,2) push are adjacency
      identities; the per-step inc depends on t: 2m-8b-4t-20);
      the worst corner t = f-1 gives m >= 4b+2f+11 = m0 (TIGHT)
  E1  edge m = m0-1: the final (2,2) push completes but
      annihilates block 2; reached state is the 3-block
      ((-1-b,2-b),(3,f+3),(f+6,4m)), last inc 4
  E1b edge m = m0-2: every push except the final (2,2) completes
      (the L10 margin at t = f-2 is exactly 0, the L9 margin
      2f-2 tight at f = 1); the final push stalls with
      x == y == f+4 (block 2 of Q(f-1) is the singleton
      (f+4,f+4), an identity at m = m0-2)
  E2  F(b,f,m) block 2 has hi-lo = m-4b-2f-11 (identity), so F
      is a valid state iff m >= m0; F valid on the whole global
      domain (oracle)
  D1  inc telescope (exact polynomial identity, Faulhaber)
  D2  norm identity norm(F) - norm(W) == closed form
  D3  cap algebra 20m - inc == 2[(5-4b-f)m + Q]; Q irreducible
      over Q (both discriminants negative, slope factor
      non-divisor); per-(b,f) oracle proof of immortality for
      the single wedge pair (1,1) PLUS the one-line universal
      algebra; exact death points for all windowed pairs with
      m0 <= 110 (finite sweep, disclosed)
  D3b window classification algebra (universal): the G identity,
      strict decrease in b, the G(3,f) < 0 kill, the exact
      b in {1,2} tables, the 8 windowed pairs, and the
      NON-existence of one-point windows
  D4  composition margins: m0 minus every lemma's worst-corner
      bound is a nonnegative polynomial on b,f >= 1 (L10 tight
      0, L9 margin 2f, L8b margin 2f+2, L8a margin 2f+3)
  R1  concrete replay grid (b,f) in [1,7]^2, m in
      [m0, m0+30] u {200,500,1000} with the PUBLISHED
      q20_extract.sym_apply: completion, final state, per-step
      incs, total inc, norm telescope (0 mismatches); R1b edge
      m0-1 (3-block state, last inc 4) and m0-2 (stall at the
      FINAL (2,2) push, all earlier pushes complete, stall point
      x == y == f+4) on the whole grid
  R2  census biconditional for m in [1,110], every (b,f) with
      m0(b,f) <= 110 (4b+2f <= 99): membership <=> inc <= 20m
      and BFS inc == closed form (published q20 bfs; the "<="
      direction uses the bfs budget-completeness semantics
      disclosed in README)
  R3  tie-in with the published b4-log.json: the template's 9
      canon groups are exactly the 9 on-lattice rays (c1 = c2 =
      c3 = b, 0 singletons); every ray's mlo == m0(b,f) (the
      census edge law, structural via E2), inc == closed form,
      mhi == predicted (immortal 110 / windowed death-1), rays
      contiguous, and the visible set == R2's visible pairs;
      the anomaly member (1,1) is covered by the same formula
      (the deg2-loo anomaly resolves: no schema anomaly)
  R4  off-lattice disclosure probe (finite, disclosed): for
      (b,c1,c2,c3,f) in [1,3]^5 with NOT(c1=c2=c3=b) the
      grammar leaves the lemma chain (stall, or a state outside
      the family regime); recorded, out of scope

Output: prints notes, writes output/b4t9_output.json, final
line B4T9PROOF_OK.  Deterministic; run twice, byte-identical.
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

BHI = 7    # b sweep bound (census footprint: b <= 2)
FHI = 7    # f sweep bound (census footprint: f <= 7)
MHI = 110  # census window (published)
LEMMA_LOG = {}

# Variable slots of the MP ring: (m, r, d, s) = (m, b, f, t).

W_FORM = ((C(0), Mv() - C(1)), (Mv() + C(1), Mv() * C(4)))
# B(t) = ((-1-t,-1-t),(1,m-2-t),(m-t,4m))
B_FORM = ((C(-1) - Sv(), C(-1) - Sv()),
          (C(1), Mv() - C(2) - Sv()),
          (Mv() - Sv(), Mv() * C(4)))
# E(t) = ((-1-b,-1-b),(-t,-t),(2,m-b-t-3),(m-b-t-1,4m))
E_FORM = ((C(-1) - Rv(), C(-1) - Rv()),
          (C(0) - Sv(), C(0) - Sv()),
          (C(2), Mv() - C(3) - Rv() - Sv()),
          (Mv() - C(1) - Rv() - Sv(), Mv() * C(4)))
# M1 = ((-1-b,-b),(2,m-2b-3),(m-2b-1,4m))
M1_FORM = ((C(-1) - Rv(), C(0) - Rv()),
           (C(2), Mv() - Rv() * C(2) - C(3)),
           (Mv() - Rv() * C(2) - C(1), Mv() * C(4)))
# N1(t) = ((-1-b,-b),(1-t,1-t),(3,m-2b-4-t),(m-2b-2-t,4m))
N1_FORM = ((C(-1) - Rv(), C(0) - Rv()),
           (C(1) - Sv(), C(1) - Sv()),
           (C(3), Mv() - Rv() * C(2) - C(4) - Sv()),
           (Mv() - Rv() * C(2) - C(2) - Sv(), Mv() * C(4)))
# M2 = ((-1-b,1-b),(3,m-3b-4),(m-3b-2,4m))
M2_FORM = ((C(-1) - Rv(), C(1) - Rv()),
           (C(3), Mv() - Rv() * C(3) - C(4)),
           (Mv() - Rv() * C(3) - C(2), Mv() * C(4)))
# N2(t) = ((-1-b,1-b),(2-t,2-t),(4,m-3b-5-t),(m-3b-3-t,4m))
N2_FORM = ((C(-1) - Rv(), C(1) - Rv()),
           (C(2) - Sv(), C(2) - Sv()),
           (C(4), Mv() - Rv() * C(3) - C(5) - Sv()),
           (Mv() - Rv() * C(3) - C(3) - Sv(), Mv() * C(4)))
# M3 = ((-1-b,2-b),(4,m-4b-5),(m-4b-3,4m))
M3_FORM = ((C(-1) - Rv(), C(2) - Rv()),
           (C(4), Mv() - Rv() * C(4) - C(5)),
           (Mv() - Rv() * C(4) - C(3), Mv() * C(4)))
# Q(t) = ((-1-b,2-b),(3,3+t),(t+5,m-4b-6-t),(m-4b-4-t,4m))
Q_FORM = ((C(-1) - Rv(), C(2) - Rv()),
          (C(3), C(3) + Sv()),
          (C(5) + Sv(), Mv() - Rv() * C(4) - C(6) - Sv()),
          (Mv() - Rv() * C(4) - C(4) - Sv(), Mv() * C(4)))
# F(b,f) = ((-1-b,2-b),(3,f+3),(f+5,m-4b-6-f),(m-4b-4-f,4m))
F_FORM = ((C(-1) - Rv(), C(2) - Rv()),
          (C(3), Dv() + C(3)),
          (Dv() + C(5), Mv() - Rv() * C(4) - Dv() - C(6)),
          (Mv() - Rv() * C(4) - Dv() - C(4), Mv() * C(4)))
# inc closed form:
#   (10+8b+2f)m - 12b^2 - 8bf - 44b - 2f^2 - 18f - 40
INC_FORM = (Mv() * (C(10) + Rv() * C(8) + Dv() * C(2))
            - mpow(Rv(), 2) * C(12)
            - Rv() * Dv() * C(8)
            - Rv() * C(44)
            - mpow(Dv(), 2) * C(2)
            - Dv() * C(18)
            - C(40))
# global domain: m >= m0 = 4b+2f+11, b >= 1, f >= 1
M0 = Rv() * C(4) + Dv() * C(2) + C(11)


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
    """b-loop: B(t) ->(0,1)-> B(t+1) on m >= t+4, t >= 0."""
    dom = Dom(m_bound=Sv() + C(4), slo=0)
    orc = Oracle(dom)
    check_valid(B_FORM, orc, "L2/src")
    inc, st = _push_ok(B_FORM, 0, 1, orc, "L2")
    ok(inc == Mv() * C(2), "L2: (0,1) push inc != 2m")
    tgt = subst_state(B_FORM, 3, Sv() + C(1))
    ok(st == tgt, "L2: reached %s want %s" % (st, tgt))
    LEMMA_LOG["L2"] = {"domain": "m >= t+4, t >= 0", "step": "(0,1)",
                       "maps": "B(t) -> B(t+1)", "inc": "2m"}
    note("L2: b-loop B(t) ->(0,1)-> B(t+1) proved on m>=t+4, "
         "t>=0 (inc 2m)")


def lemma_L3():
    """mid1: B(b) ->(1,1)-> E(0) on m >= b+5, b >= 1;
    inc = 2m-2b-4."""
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
    """loop1: E(t) ->(1,2)-> E(t+1) on m >= b+t+6, b >= 1,
    0 <= t <= b-2; inc = 2m-2b-4 (no merge via b >= t+2)."""
    dom = Dom(m_bound=Rv() + Sv() + C(6), rlo=1, slo=0,
              r_minus_s=2)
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
        "inc": "2m-2b-4", "note": "no merge (needs t = b-1)"}
    note("L4a: loop1 E(t) ->(1,2)-> E(t+1) proved on m>=b+t+6, "
         "0<=t<=b-2 (inc 2m-2b-4; no merge via b >= t+2)")


def lemma_L4b():
    """merge1: E(b-1) ->(1,2)-> M1 on m >= 2b+5, b >= 1;
    inc = 2m-2b-4.  At b = 1 the loop segment is EMPTY and this
    is the FIRST (1,2) push -- the merge-degenerate corner of
    the deg2-loo anomaly member (1,1), handled uniformly."""
    dom = Dom(m_bound=Rv() * C(2) + C(5), rlo=1)
    orc = Oracle(dom)
    src = subst_state(E_FORM, 3, Rv() - C(1))       # t := b-1
    check_valid(src, orc, "L4b/src")
    inc, st = _push_ok(src, 1, 2, orc, "L4b")
    ok(inc == Mv() * C(2) - Rv() * C(2) - C(4),
       "L4b: merge push inc != 2m-2b-4")
    ok(st == M1_FORM, "L4b: reached %s want %s" % (st, M1_FORM))
    LEMMA_LOG["L4b"] = {
        "domain": "m >= 2b+5, b >= 1", "step": "(1,2)",
        "maps": "E(b-1) -> M1", "inc": "2m-2b-4",
        "note": "at b=1 the loop segment is empty (pure merge; "
                "the deg2-loo anomaly corner, uniform)"}
    note("L4b: merge1 E(b-1) ->(1,2)-> M1 proved on m>=2b+5, "
         "b>=1 (inc 2m-2b-4; the b=1 corner is a pure merge)")


def lemma_L5():
    """mid2: M1 ->(1,1)-> N1(0) on m >= 2b+7, b >= 1;
    inc = 2m-4b-8."""
    dom = Dom(m_bound=Rv() * C(2) + C(7), rlo=1)
    orc = Oracle(dom)
    check_valid(M1_FORM, orc, "L5/src")
    inc, st = _push_ok(M1_FORM, 1, 1, orc, "L5")
    ok(inc == Mv() * C(2) - Rv() * C(4) - C(8),
       "L5: (1,1) push inc != 2m-4b-8")
    tgt = subst_state(N1_FORM, 3, C(0))
    ok(st == tgt, "L5: reached %s want %s" % (st, tgt))
    LEMMA_LOG["L5"] = {"domain": "m >= 2b+7, b >= 1",
                        "step": "(1,1)", "maps": "M1 -> N1(0)",
                        "inc": "2m-4b-8"}
    note("L5: mid2 M1 ->(1,1)-> N1(0) proved on m>=2b+7, b>=1 "
         "(inc 2m-4b-8)")


def lemma_L6a():
    """loop2: N1(t) ->(1,2)-> N1(t+1) on m >= 2b+t+8, b >= 1,
    0 <= t <= b-2; inc = 2m-4b-8 (r_minus_s)."""
    dom = Dom(m_bound=Rv() * C(2) + Sv() + C(8), rlo=1, slo=0,
              r_minus_s=2)
    orc = Oracle(dom)
    check_valid(N1_FORM, orc, "L6a/src")
    inc, st = _push_ok(N1_FORM, 1, 2, orc, "L6a")
    ok(inc == Mv() * C(2) - Rv() * C(4) - C(8),
       "L6a: (1,2) push inc != 2m-4b-8")
    tgt = subst_state(N1_FORM, 3, Sv() + C(1))
    ok(st == tgt, "L6a: reached %s want %s" % (st, tgt))
    LEMMA_LOG["L6a"] = {
        "domain": "m >= 2b+t+8, b >= 1, 0 <= t <= b-2",
        "step": "(1,2)", "maps": "N1(t) -> N1(t+1)",
        "inc": "2m-4b-8", "note": "no merge (needs t = b-1)"}
    note("L6a: loop2 N1(t) ->(1,2)-> N1(t+1) proved on "
         "m>=2b+t+8, 0<=t<=b-2 (inc 2m-4b-8)")


def lemma_L6b():
    """merge2: N1(b-1) ->(1,2)-> M2 on m >= 3b+7, b >= 1;
    inc = 2m-4b-8."""
    dom = Dom(m_bound=Rv() * C(3) + C(7), rlo=1)
    orc = Oracle(dom)
    src = subst_state(N1_FORM, 3, Rv() - C(1))       # t := b-1
    check_valid(src, orc, "L6b/src")
    inc, st = _push_ok(src, 1, 2, orc, "L6b")
    ok(inc == Mv() * C(2) - Rv() * C(4) - C(8),
       "L6b: merge push inc != 2m-4b-8")
    ok(st == M2_FORM, "L6b: reached %s want %s" % (st, M2_FORM))
    LEMMA_LOG["L6b"] = {"domain": "m >= 3b+7, b >= 1",
                        "step": "(1,2)",
                        "maps": "N1(b-1) -> M2", "inc": "2m-4b-8"}
    note("L6b: merge2 N1(b-1) ->(1,2)-> M2 proved on m>=3b+7, "
         "b>=1 (inc 2m-4b-8)")


def lemma_L7():
    """mid3: M2 ->(1,1)-> N2(0) on m >= 3b+9, b >= 1;
    inc = 2m-6b-12."""
    dom = Dom(m_bound=Rv() * C(3) + C(9), rlo=1)
    orc = Oracle(dom)
    check_valid(M2_FORM, orc, "L7/src")
    inc, st = _push_ok(M2_FORM, 1, 1, orc, "L7")
    ok(inc == Mv() * C(2) - Rv() * C(6) - C(12),
       "L7: (1,1) push inc != 2m-6b-12")
    tgt = subst_state(N2_FORM, 3, C(0))
    ok(st == tgt, "L7: reached %s want %s" % (st, tgt))
    LEMMA_LOG["L7"] = {"domain": "m >= 3b+9, b >= 1",
                        "step": "(1,1)", "maps": "M2 -> N2(0)",
                        "inc": "2m-6b-12"}
    note("L7: mid3 M2 ->(1,1)-> N2(0) proved on m>=3b+9, b>=1 "
         "(inc 2m-6b-12)")


def lemma_L8a():
    """loop3: N2(t) ->(1,2)-> N2(t+1) on m >= 3b+t+10, b >= 1,
    0 <= t <= b-2; inc = 2m-6b-12 (r_minus_s)."""
    dom = Dom(m_bound=Rv() * C(3) + Sv() + C(10), rlo=1, slo=0,
              r_minus_s=2)
    orc = Oracle(dom)
    check_valid(N2_FORM, orc, "L8a/src")
    inc, st = _push_ok(N2_FORM, 1, 2, orc, "L8a")
    ok(inc == Mv() * C(2) - Rv() * C(6) - C(12),
       "L8a: (1,2) push inc != 2m-6b-12")
    tgt = subst_state(N2_FORM, 3, Sv() + C(1))
    ok(st == tgt, "L8a: reached %s want %s" % (st, tgt))
    LEMMA_LOG["L8a"] = {
        "domain": "m >= 3b+t+10, b >= 1, 0 <= t <= b-2",
        "step": "(1,2)", "maps": "N2(t) -> N2(t+1)",
        "inc": "2m-6b-12", "note": "no merge (needs t = b-1)"}
    note("L8a: loop3 N2(t) ->(1,2)-> N2(t+1) proved on "
         "m>=3b+t+10, 0<=t<=b-2 (inc 2m-6b-12)")


def lemma_L8b():
    """merge3: N2(b-1) ->(1,2)-> M3 on m >= 4b+9, b >= 1;
    inc = 2m-6b-12."""
    dom = Dom(m_bound=Rv() * C(4) + C(9), rlo=1)
    orc = Oracle(dom)
    src = subst_state(N2_FORM, 3, Rv() - C(1))       # t := b-1
    check_valid(src, orc, "L8b/src")
    inc, st = _push_ok(src, 1, 2, orc, "L8b")
    ok(inc == Mv() * C(2) - Rv() * C(6) - C(12),
       "L8b: merge push inc != 2m-6b-12")
    ok(st == M3_FORM, "L8b: reached %s want %s" % (st, M3_FORM))
    LEMMA_LOG["L8b"] = {"domain": "m >= 4b+9, b >= 1",
                        "step": "(1,2)",
                        "maps": "N2(b-1) -> M3", "inc": "2m-6b-12"}
    note("L8b: merge3 N2(b-1) ->(1,2)-> M3 proved on m>=4b+9, "
         "b>=1 (inc 2m-6b-12)")


def lemma_L9():
    """mid4: M3 ->(1,1)-> Q(0) on m >= 4b+11, b >= 1;
    inc = 2m-8b-16."""
    dom = Dom(m_bound=Rv() * C(4) + C(11), rlo=1)
    orc = Oracle(dom)
    check_valid(M3_FORM, orc, "L9/src")
    inc, st = _push_ok(M3_FORM, 1, 1, orc, "L9")
    ok(inc == Mv() * C(2) - Rv() * C(8) - C(16),
       "L9: (1,1) push inc != 2m-8b-16")
    tgt = subst_state(Q_FORM, 3, C(0))
    ok(st == tgt, "L9: reached %s want %s" % (st, tgt))
    LEMMA_LOG["L9"] = {"domain": "m >= 4b+11, b >= 1",
                        "step": "(1,1)", "maps": "M3 -> Q(0)",
                        "inc": "2m-8b-16"}
    note("L9: mid4 M3 ->(1,1)-> Q(0) proved on m>=4b+11, b>=1 "
         "(inc 2m-8b-16)")


def lemma_L10():
    """f-loop: Q(t) ->(2,2)-> Q(t+1) on m >= 4b+2t+13, b >= 1,
    t >= 0; inc = 2m-8b-4t-20 (the per-step inc DEPENDS on t).
    Both merges of the (2,2) push are adjacency identities
    (the singleton t+4 into block 1 (3,3+t); the singleton
    m-4b-5-t into block 3).  The worst corner t = f-1 gives
    m >= 4b+2f+11 = m0 (TIGHT)."""
    dom = Dom(m_bound=Rv() * C(4) + Sv() * C(2) + C(13), rlo=1,
              slo=0)
    orc = Oracle(dom)
    check_valid(Q_FORM, orc, "L10/src")
    inc, st = _push_ok(Q_FORM, 2, 2, orc, "L10")
    ok(inc == Mv() * C(2) - Rv() * C(8) - Sv() * C(4) - C(20),
       "L10: (2,2) push inc != 2m-8b-4t-20")
    tgt = subst_state(Q_FORM, 3, Sv() + C(1))
    ok(st == tgt, "L10: reached %s want %s" % (st, tgt))
    LEMMA_LOG["L10"] = {
        "domain": "m >= 4b+2t+13, b >= 1, t >= 0",
        "step": "(2,2)", "maps": "Q(t) -> Q(t+1)",
        "inc": "2m-8b-4t-20",
        "note": "both merges are adjacency identities; the "
                "worst corner t = f-1 is exactly m0 (tight)"}
    note("L10: f-loop Q(t) ->(2,2)-> Q(t+1) proved on "
         "m>=4b+2t+13, t>=0 (inc 2m-8b-4t-20, t-dependent; the "
         "corner t=f-1 is exactly m0, TIGHT)")


def lemma_E1():
    """Edge m = m0-1 = 4b+2f+10: the final (2,2) push (acting on
    Q(f-1)) completes (no skip) but annihilates block 2 (which
    is (f+4,f+5): x+1 = f+5 > y-1 = f+4); the reached state is
    the 3-block state ((-1-b,2-b),(3,f+3),(f+6,4m)) with last
    inc 4.  All earlier pushes are inside their lemma domains
    (the L10 margin at t = f-2 is 1; the L9 margin is 2f-1 >=
    1)."""
    orc = Oracle(Dom(m_bound=C(0), rlo=1, dlo=1))
    src = subst_state(Q_FORM, 3, Dv() - C(1))          # t := f-1
    src = subst_state(src, 0, Rv() * C(4) + Dv() * C(2) + C(10))
    check_valid(src, orc, "E1/src")
    x = src[2][0]
    y = src[2][1]
    ok(x == Dv() + C(4) and y == Dv() + C(5),
       "E1: block2 of Q(f-1) at m=m0-1 is not (f+4,f+5)")
    inc, st = _push_ok(src, 2, 2, orc, "E1")
    ok(inc == C(4), "E1: edge push inc != 4")
    tgt = ((C(-1) - Rv(), C(2) - Rv()),
           (C(3), Dv() + C(3)),
           (Dv() + C(6),
            (Rv() * C(4) + Dv() * C(2) + C(10)) * C(4)))
    ok(st == tgt, "E1: reached %s want %s" % (st, tgt))
    ok(len(st) == 3, "E1: edge final state is not 3-block")
    LEMMA_LOG["E1"] = {
        "domain": "m = 4b+2f+10, b >= 1, f >= 1", "step": "(2,2)",
        "maps": "Q(f-1) -> ((-1-b,2-b),(3,f+3),(f+6,4m))",
        "inc": "4",
        "note": "completes (no skip); block2 vanishes; the "
                "schema state F is NOT reached at m0-1"}
    note("E1: edge m=4b+2f+10 proved: the grammar completes but "
         "block2 annihilates; reached state is the 3-block "
         "((-1-b,2-b),(3,f+3),(f+6,4m)), last inc 4")


def lemma_E1b():
    """Edge m = m0-2 = 4b+2f+9: every push except the final
    (2,2) completes (the L10 margin at t = f-2 is exactly 0,
    tight; the L9 margin 2f-2 is tight at f = 1); the final push
    (t = f-1) STALLS with x == y == f+4 (block 2 of Q(f-1) is
    the singleton (f+4,f+4), an identity at m = m0-2).  The
    K2335/K2337 stall pattern, structural here."""
    orc = Oracle(Dom(m_bound=C(0), rlo=1, dlo=1))
    src = subst_state(Q_FORM, 3, Dv() - C(1))          # t := f-1
    src = subst_state(src, 0, Rv() * C(4) + Dv() * C(2) + C(9))
    check_valid(src, orc, "E1b/src")
    x = src[2][0]
    y = src[2][1]
    ok(x == Dv() + C(4) and y == Dv() + C(4),
       "E1b: block2 of Q(f-1) at m=m0-2 is not the singleton "
       "(f+4,f+4)")
    ok(x == y, "E1b: x != y (no stall)")
    # margins of the earlier pushes at m = m0-2
    def _nonneg(p):
        q = subst(p, 1, C(1) + Rv())
        q = subst(q, 2, C(1) + Dv())
        return all(v >= 0 for v in q.c.values())
    # L9 margin: (m0-2)-(4b+11) = 2f-2 >= 0 (tight at f=1)
    marg_L9 = (Rv() * C(4) + Dv() * C(2) + C(9)) \
        - (Rv() * C(4) + C(11))
    ok(marg_L9 == Dv() * C(2) - C(2) and _nonneg(marg_L9),
       "E1b: L9 margin at m0-2 is not 2f-2 >= 0 (tight at f=1)")
    # L10 margin at push t (t <= f-2): (m0-2)-(4b+2t+13)
    # = 2f-2t-4 >= 0 for t <= f-2 (worst t = f-2 gives
    # 2f-2f+4-4 = 0 exactly -- tight).
    marg_L10 = Dv() * C(2) - Sv() * C(2) - C(4)
    ok(subst(marg_L10, 3, Dv() - C(2)) == C(0),
       "E1b: L10 margin at t=f-2 is not exactly 0 (tight)")
    LEMMA_LOG["E1b"] = {
        "domain": "m = 4b+2f+9, b >= 1, f >= 1", "step": "(2,2)",
        "maps": "Q(f-1) -> STALL (x == y == f+4)",
        "inc": None,
        "note": "all earlier pushes complete; the L10 margin at "
                "t=f-2 is exactly 0 and the L9 margin 2f-2 is "
                "tight at f=1; the K2335/K2337 stall pattern"}
    note("E1b: edge m=4b+2f+9 proved: STALL at the final (2,2) "
         "push with x==y==f+4 (all earlier pushes complete; "
         "margins tight at t=f-2 and, when f=1, at L9)")


def lemma_E2():
    """F(b,f,m) block 2 has hi-lo = m-4b-2f-11 (identity), so F
    is a valid state iff m >= m0; F valid on the whole global
    domain (oracle)."""
    lo = F_FORM[2][0]
    hi = F_FORM[2][1]
    ok(hi - lo == Mv() - Rv() * C(4) - Dv() * C(2) - C(11),
       "E2: block2 hi-lo != m-4b-2f-11")
    ok(subst(hi - lo, 0, Rv() * C(4) + Dv() * C(2) + C(10))
       == C(-1), "E2: block2 hi-lo at m0-1 != -1")
    orc = Oracle(Dom(m_bound=M0, rlo=1, dlo=1))
    check_valid(F_FORM, orc, "E2/F")
    LEMMA_LOG["E2"] = {
        "domain": "b >= 1, f >= 1 (symbolic in m)",
        "claim": "block2 hi-lo == m-4b-2f-11, so F is a valid "
                 "state iff m >= m0; F valid on the whole "
                 "global domain (oracle)"}
    note("E2: F(b,f,m) valid iff m >= 4b+2f+11 (block2 hi-lo "
         "identity m-4b-2f-11; the census edge law mlo == m0 is "
         "structural)")


def part_D1():
    """D1: inc telescope == closed form."""
    seed = Mv() * C(2)
    bpart = sum_shift(Rv(), Mv() * C(2), C(0), 3)
    mid1 = Mv() * C(2) - Rv() * C(2) - C(4)
    loop1 = sum_shift(Rv(), Mv() * C(2) - Rv() * C(2) - C(4),
                      C(0), 3)
    mid2 = Mv() * C(2) - Rv() * C(4) - C(8)
    loop2 = sum_shift(Rv(), Mv() * C(2) - Rv() * C(4) - C(8),
                      C(0), 3)
    mid3 = Mv() * C(2) - Rv() * C(6) - C(12)
    loop3 = sum_shift(Rv(), Mv() * C(2) - Rv() * C(6) - C(12),
                      C(0), 3)
    mid4 = Mv() * C(2) - Rv() * C(8) - C(16)
    floop = sum_shift(Dv(), Mv() * C(2) - Rv() * C(8) - C(20),
                      C(-4), 3)
    ok(seed + bpart + mid1 + loop1 + mid2 + loop2 + mid3 + loop3
       + mid4 + floop == INC_FORM,
       "D1: telescope != closed form")
    CHECKS[0] += 1
    note("D1: inc telescope 2m + 2m*b + (2m-2b-4)(1+b) + "
         "(2m-4b-8)(1+b) + (2m-6b-12)(1+b) + (2m-8b-16) + "
         "sum_{t<f}(2m-8b-4t-20) == (10+8b+2f)m - 12b^2-8bf-44b"
         "-2f^2-18f-40 verified as an exact polynomial identity")


def part_D2():
    """D2: norm identity (inc is a state function)."""
    ok(norm_state(F_FORM) - NORM_W == INC_FORM,
       "D2: norm(F)-norm(W) != closed form")
    CHECKS[0] += 1
    note("D2: norm identity norm(F(b,f,m)) - norm(W(m)) == inc "
         "closed form verified (independent of D1)")


def _Qpoly(b, f):
    return 6 * b * b + 4 * b * f + f * f + 22 * b + 9 * f + 20


def _Dden(b, f):
    return 4 * b + f - 5


def _death_star(b, f):
    return _Qpoly(b, f) // _Dden(b, f)


def part_D3():
    """D3: cap algebra + irreducibility + immortality + death
    sweep."""
    gap = Mv() * C(20) - INC_FORM
    Q = (mpow(Rv(), 2) * C(6) + Rv() * Dv() * C(4)
         + mpow(Dv(), 2) + Rv() * C(22) + Dv() * C(9) + C(20))
    ok(gap == (C(5) - Rv() * C(4) - Dv()) * Mv() * C(2) + Q * C(2),
       "D3: cap gap != 2[(5-4b-f)m + Q]")
    CHECKS[0] += 1
    # irreducibility: as a quadratic in f over Q(b) the
    # discriminant is -8b^2-16b+1 < 0 on b >= 1 (not a square in
    # Q(b): negative leading coefficient)
    disc_f = mpow(Rv(), 2) * C(-8) + Rv() * C(-16) + C(1)
    ok(disc_f == mpow(C(4) * Rv() + C(9), 2) * C(1)
       - C(4) * (mpow(Rv(), 2) * C(6) + Rv() * C(22) + C(20)),
       "D3: f-discriminant != -8b^2-16b+1")
    sh = subst((disc_f - C(1)) * C(-1), 1, C(1) + Rv())
    ok(all(v > 0 for v in sh.c.values()),
       "D3: f-discriminant not < 0 on b >= 1")
    CHECKS[0] += 1
    # as a quadratic in b over Q(f): discriminant
    # -8f^2-40f+4 < 0 on f >= 1
    disc_b = mpow(Dv(), 2) * C(-8) + Dv() * C(-40) + C(4)
    ok(disc_b == mpow(C(4) * Dv() + C(22), 2)
       - C(24) * (mpow(Dv(), 2) + Dv() * C(9) + C(20)),
       "D3: b-discriminant != -8f^2-40f+4")
    sh2 = subst((disc_b - C(1)) * C(-1), 2, C(1) + Dv())
    ok(all(v > 0 for v in sh2.c.values()),
       "D3: b-discriminant not < 0 on f >= 1")
    CHECKS[0] += 1
    # the slope factor (4b+f-5) does not divide Q: at f = 5-4b
    # the intercept is 6b^2-34b+90 (nonzero: 62 at b=1)
    atline = subst(Q, 2, C(5) - Rv() * C(4))
    ok(atline == mpow(Rv(), 2) * C(6) - Rv() * C(34) + C(90),
       "D3: intercept at f=5-4b != 6b^2-34b+90")
    ok(subst(atline, 1, C(1)) == C(62),
       "D3: intercept at f=5-4b is the zero polynomial -- the "
       "bracket WOULD factor")
    CHECKS[0] += 1
    # one-line universal algebra: every monomial of Q is
    # positive on b,f >= 1
    shifted = subst(subst(Q, 1, C(1) + Rv()), 2, C(1) + Dv())
    ok(all(v > 0 for v in shifted.c.values()),
       "D3: intercept not strictly positive on b,f >= 1")
    CHECKS[0] += 1
    # immortality: the single pair (1,1), oracle universal in m
    immortals = []
    for b in range(1, 8):
        for f in range(1, 8):
            if 4 * b + f <= 5:
                g = subst(subst(gap, 1, C(b)), 2, C(f))
                orc = Oracle(Dom(m_bound=C(4 * b + 2 * f + 11)))
                ok(orc.ge(g, C(0)),
                   "D3: immortal (%d,%d) gap < 0 somewhere"
                   % (b, f))
                CHECKS[0] += 1
                immortals.append((b, f))
    ok(immortals == [(1, 1)],
       "D3: immortal pair set != {(1,1)}: %s" % (immortals,))
    CHECKS[0] += 1
    # windowed: exact death points (finite sweep of the proved
    # identity over every (b,f) with m0 <= 110, disclosed)
    windows = {}
    n_empty = 0
    for b in range(1, 25):
        for f in range(1, 49):
            if 4 * b + 2 * f > 99:
                continue
            if 4 * b + f <= 5:
                windows[(b, f)] = "immortal"
                continue
            mstar = _death_star(b, f)
            incf = lambda mm: (10 + 8 * b + 2 * f) * mm - (
                12 * b * b + 8 * b * f + 44 * b + 2 * f * f
                + 18 * f + 40)
            ok(incf(mstar) <= 20 * mstar,
               "D3: (%d,%d) gap(m*) < 0" % (b, f))
            CHECKS[0] += 1
            ok(incf(mstar + 1) > 20 * (mstar + 1),
               "D3: (%d,%d) gap(m*+1) >= 0" % (b, f))
            CHECKS[0] += 1
            windows[(b, f)] = mstar
            if mstar < 4 * b + 2 * f + 11:
                n_empty += 1
    n_win = sum(1 for v in windows.values() if v != "immortal")
    note("D3: cap algebra proved: 20m-inc == 2[(5-4b-f)m + Q], "
         "Q = 6b^2+4bf+f^2+22b+9f+20 IRREDUCIBLE over Q (both "
         "discriminants negative on the domain; the slope factor "
         "4b+f-5 does not divide Q: at f=5-4b the intercept is "
         "6b^2-34b+90, nonzero) -- the second fully-unfactored "
         "cap after K2337; immortality of the SINGLE pair (1,1) "
         "(the first single-immortal template) proved universal "
         "in m (oracle PLUS the one-line positive-monomial "
         "intercept algebra); exact death points m* = "
         "floor(Q/D) verified for all %d windowed pairs with "
         "m0 <= 110, of which %d have an EMPTY window (finite "
         "sweep of the proved identity, disclosed)"
         % (n_win, n_empty))
    return windows


def part_D3b():
    """D3b: window classification algebra (universal).

    With D = 4b+f-5 > 0, Q = 6b^2+4bf+f^2+22b+9f+20,
    m0 = 4b+2f+11: visible iff m <= Q/D = m0 + G/D with
      G = Q - m0*D = -10b^2-8bf-f^2-2b+8f+75,
    so the window is [m0, m0+floor(G/D)] (nonempty iff G >= 0)
    and is a SINGLETON iff 0 <= G < D.
    (i)   G strictly decreasing in b: increment
          -20b-8f-12 < 0 on b,f >= 1;
    (ii)  G(3,f) = -f^2-16f-21 < 0 on f >= 1 kills all b >= 3
          (by (i));
    (iii) b = 1: G = 63-f^2, windowed iff f >= 2 (D = f-1 > 0)
          and f <= 7 (G >= 0): f in [2,7], lengths
          60/28/16/10/6/3;
    (iv)  b = 2: G = -f^2-8f+31, windowed f in {1,2}
          (G = 22/11, D = 4/5, lengths 6/3), f >= 3 empty
          (G(2,3) = -2 and G decreasing in f);
    (v)   NO one-point window (every windowed pair has
          G >= D; the b=1 closest is (1,7) with G = 14 vs D = 6,
          the b=2 closest is (2,2) with G = 11 vs D = 5).
    So the census footprint at m <= 110 is exactly the 9
    published rays (1 immortal + 8 windowed), 0 singletons.
    """
    Qf = (mpow(Rv(), 2) * C(6) + Rv() * Dv() * C(4)
          + mpow(Dv(), 2) + Rv() * C(22) + Dv() * C(9) + C(20))
    Gf = (mpow(Rv(), 2) * C(-10) - Rv() * Dv() * C(8)
          - mpow(Dv(), 2) - Rv() * C(2) + Dv() * C(8) + C(75))
    ok(Qf - M0 * (Rv() * C(4) + Dv() - C(5)) == Gf,
       "D3b: Q - m0*D != G")
    CHECKS[0] += 1
    # (i) strict decrease in b (universal)
    diff_b = subst(Gf, 1, Rv() + C(1)) - Gf
    ok(diff_b == C(-20) * Rv() - Dv() * C(8) - C(12),
       "D3b: G(b+1,f)-G(b,f) != -20b-8f-12")
    neg = diff_b * C(-1)
    sh = subst(subst(neg, 1, C(1) + Rv()), 2, C(1) + Dv())
    ok(all(v > 0 for v in sh.c.values()),
       "D3b: G not strictly decreasing in b on b,f >= 1")
    CHECKS[0] += 1
    # (ii) the b >= 3 kill: G(3,f) = -f^2-16f-21 < 0
    g3 = subst(Gf, 1, C(3))
    ok(g3 == C(-1) * mpow(Dv(), 2) - Dv() * C(16) - C(21),
       "D3b: G(3,f) != -f^2-16f-21")
    sh3 = subst((g3 - C(1)) * C(-1), 2, C(1) + Dv())
    ok(all(v > 0 for v in sh3.c.values()),
       "D3b: G(3,f) not < 0 on f >= 1")
    CHECKS[0] += 1
    # (iii)+(iv) exact tables for b in {1,2}
    windowed = []
    for b in (1, 2):
        for f in range(1, 12):
            G = _Qpoly(b, f) - (4 * b + 2 * f + 11) * _Dden(b, f)
            ok(G == (-10 * b * b - 8 * b * f - f * f - 2 * b
                     + 8 * f + 75),
               "D3b: table G mismatch at (%d,%d)" % (b, f))
            CHECKS[0] += 1
            D = _Dden(b, f)
            if D > 0 and G >= 0:
                windowed.append((b, f, G, D))
    ok(windowed == [(1, 2, 59, 1), (1, 3, 54, 2), (1, 4, 47, 3),
                    (1, 5, 38, 4), (1, 6, 27, 5), (1, 7, 14, 6),
                    (2, 1, 22, 4), (2, 2, 11, 5)],
       "D3b: windowed table != the exact 8 pairs: %s"
       % (windowed,))
    CHECKS[0] += 1
    # (v) no one-point window
    for (b, f, G, D) in windowed:
        ok(not (0 <= G < D),
           "D3b: one-point window at (%d,%d)" % (b, f))
        CHECKS[0] += 1
    # window lengths match the census rays
    lens = {(b, f): G // D + 1 for (b, f, G, D) in windowed}
    ok(lens == {(1, 2): 60, (1, 3): 28, (1, 4): 16, (1, 5): 10,
                (1, 6): 6, (1, 7): 3, (2, 1): 6, (2, 2): 3},
       "D3b: window lengths != census")
    CHECKS[0] += 1
    note("D3b: window classification PROVED universal: window "
         "= [m0, m0+floor(G/D)] with G = -10b^2-8bf-f^2-2b+8f+75, "
         "nonempty iff G >= 0, singleton iff 0 <= G < D; G "
         "strictly decreasing in b; G(3,f) = -f^2-16f-21 < 0 "
         "kills b >= 3; the exact b in {1,2} tables give "
         "exactly 8 windowed pairs (b=1: f in [2,7] lengths "
         "60/28/16/10/6/3; b=2: f in {1,2} lengths 6/3) and NO "
         "one-point window (closest: (1,7) G=14 vs D=6, (2,2) "
         "G=11 vs D=5) -- so the census footprint at m <= 110 "
         "is exactly the 9 published rays (1 immortal + 8 "
         "windowed), 0 singletons")


def part_D4():
    """D4: composition margins: m0 minus every lemma's
    worst-corner bound is a nonnegative polynomial on b,f >= 1
    (L10 tight 0, L9 margin 2f, L8b margin 2f+2, L8a margin
    2f+3)."""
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
        "L6a@t=b-2": M0 - (Rv() * C(3) + C(6)),
        "L6b": M0 - (Rv() * C(3) + C(7)),
        "L7": M0 - (Rv() * C(3) + C(9)),
        "L8a@t=b-2": M0 - (Rv() * C(4) + C(8)),
        "L8b": M0 - (Rv() * C(4) + C(9)),
        "L9": M0 - (Rv() * C(4) + C(11)),
        "L10@t=f-1": M0 - (Rv() * C(4) + Dv() * C(2) + C(11)),
    }
    for k, v in margins.items():
        ok(_nonneg(v), "D4: margin %s negative on b,f >= 1" % k)
        CHECKS[0] += 1
    ok(margins["L10@t=f-1"] == C(0),
       "D4: L10 margin != 0 (tight)")
    CHECKS[0] += 1
    ok(margins["L9"] == Dv() * C(2), "D4: L9 margin != 2f")
    CHECKS[0] += 1
    ok(margins["L8b"] == Dv() * C(2) + C(2),
       "D4: L8b margin != 2f+2")
    CHECKS[0] += 1
    note("D4: composition margins proved: m0 = 4b+2f+11 covers "
         "every lemma's worst-corner domain (L2 @t=b-1, L4a/L6a/"
         "L8a @t=b-2, the three merges, L9, L10 @t=f-1), the "
         "L10 margin exactly 0 (tight), L9 margin 2f, L8b "
         "margin 2f+2, L8a margin 2f+3; the composition "
         "argument is in README")


def _norm_conc(st):
    return sum(x * x for lo, hi in st for x in range(lo, hi + 1))


def _F(b, f, m):
    return ((-1 - b, 2 - b), (3, f + 3),
            (f + 5, m - 4 * b - 6 - f),
            (m - 4 * b - 4 - f, 4 * m))


def _INC(b, f, m):
    return ((10 + 8 * b + 2 * f) * m
            - 12 * b * b - 8 * b * f - 44 * b - 2 * f * f
            - 18 * f - 40)


def _m0(b, f):
    return 4 * b + 2 * f + 11


def replay(b, f, m):
    """Run T(b,f) with the published concrete sym_apply.
    Returns (completed, steps, total, state); on a stall the
    state is the PRE-stall state (the last valid one)."""
    st = W_blocks(m)
    total = 0
    steps = []

    def push(i, j):
        nonlocal st, total
        x, y = st[i][0], st[j][1]
        if x == y or x == y + 2:
            return False
        total += 2 * (y - x) + 2
        steps.append(2 * (y - x) + 2)
        st = sym_apply(st, i, j)
        return True

    if not push(0, 0):
        return False, steps, total, st
    for _t in range(b):
        if not push(0, 1):
            return False, steps, total, st
    if not push(1, 1):
        return False, steps, total, st
    for _t in range(b):
        if not push(1, 2):
            return False, steps, total, st
    if not push(1, 1):
        return False, steps, total, st
    for _t in range(b):
        if not push(1, 2):
            return False, steps, total, st
    if not push(1, 1):
        return False, steps, total, st
    for _t in range(b):
        if not push(1, 2):
            return False, steps, total, st
    if not push(1, 1):
        return False, steps, total, st
    for _t in range(f):
        if not push(2, 2):
            return False, steps, total, st
    return True, steps, total, st


def part_R1():
    """R1: concrete replay grid with the published sym_apply."""
    n_pts = 0
    bad = 0
    for b in range(1, BHI + 1):
        for f in range(1, FHI + 1):
            m0v = _m0(b, f)
            for m in list(range(m0v, m0v + 31)) + [200, 500,
                                                  1000]:
                comp, steps, total, st = replay(b, f, m)
                n_pts += 1
                pred_steps = ([2 * m] + [2 * m] * b
                              + [2 * m - 2 * b - 4] * (b + 1)
                              + [2 * m - 4 * b - 8] * (b + 1)
                              + [2 * m - 6 * b - 12] * (b + 1)
                              + [2 * m - 8 * b - 16]
                              + [2 * m - 8 * b - 4 * t - 20
                                 for t in range(f)])
                if (not comp or st != _F(b, f, m)
                        or total != _INC(b, f, m)
                        or steps != pred_steps
                        or not valid_state(st)
                        or _norm_conc(st) - _norm_conc(W_blocks(m))
                        != total):
                    bad += 1
    ok(bad == 0, "R1: %d replay mismatches" % bad)
    CHECKS[0] += 1
    # edge replay: m0-1 completes to the 3-block state (E1);
    # m0-2 stalls at the FINAL (2,2) push (E1b).
    n_edge = 0
    n_stall = 0
    for b in range(1, BHI + 1):
        for f in range(1, FHI + 1):
            m = _m0(b, f) - 1
            comp, steps, total, st = replay(b, f, m)
            tgt = ((-1 - b, 2 - b), (3, f + 3), (f + 6, 4 * m))
            if (not comp or st != tgt or steps[-1] != 4):
                bad += 1
            n_edge += 1
            m = _m0(b, f) - 2
            comp2, steps2, _total2, st2 = replay(b, f, m)
            # the stall is at the FINAL push: all but the last
            # complete, and the pre-stall state is Q(f-1) with
            # block2 = (f+4,f+4); completed steps = full
            # grammar length (4b+f+5) minus the stalled final
            # push = 4b+f+4
            exp_len = 4 * b + f + 4
            if (comp2 or st2 is None
                    or st2[2] != (f + 4, f + 4)
                    or len(steps2) != exp_len):
                bad += 1
            n_stall += 1
    ok(bad == 0, "R1b: %d edge/stall mismatches" % bad)
    CHECKS[0] += 1
    note("R1: replay grid %d points (b,f in [1,7]^2, m in "
         "[m0,m0+30] u {200,500,1000}): 0 mismatches "
         "(completion, state, per-step incs, total, norm "
         "telescope); R1b: %d edge points (m0-1 completes to "
         "the 3-block state, last inc 4) and %d stall points "
         "(m0-2 stalls at the FINAL (2,2) push with x==y==f+4, "
         "all earlier pushes complete)" % (n_pts, n_edge,
                                          n_stall))
    return {"points": n_pts, "edge_points": n_edge,
            "stall_points": n_stall, "bad": bad}


def part_R2():
    """R2: census biconditional for m in [1,110] (published
    bfs), over EVERY (b,f) with m0(b,f) <= 110 (4b+2f <= 99):
    membership <=> inc <= 20m."""
    CEN = {}
    for m in range(1, MHI + 1):
        seen, _par = bfs(m, 20 * m)
        CEN[m] = seen
    n_pts = 0
    n_vis = 0
    bad = 0
    visible_pairs = set()
    for b in range(1, 25):
        for f in range(1, 49):
            if 4 * b + 2 * f > 99:
                continue
            m0v = _m0(b, f)
            ray_vis = False
            for m in range(m0v, MHI + 1):
                st = _F(b, f, m)
                incv = _INC(b, f, m)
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
                visible_pairs.add((b, f))
    ok(bad == 0, "R2: %d census biconditional mismatches" % bad)
    CHECKS[0] += 1
    ok(len(visible_pairs) == 9,
       "R2: visible pair count != 9 (1 immortal + 8 windowed "
       "rays expected), got %d" % len(visible_pairs))
    CHECKS[0] += 1
    note("R2: census biconditional verified on %d points (every "
         "(b,f) with m0 <= 110, m in [m0,110]): membership "
         "<=> inc <= 20m, BFS inc == closed form, %d visible "
         "states over exactly %d visible (b,f) pairs (the 9 "
         "published rays: 1 immortal + 8 windowed, matching "
         "D3b), 0 mismatches"
         % (n_pts, n_vis, len(visible_pairs)))
    return {"points": n_pts, "visible": n_vis,
            "visible_pairs": len(visible_pairs), "bad": bad,
            "_pairs": visible_pairs}


def part_R3(r2pairs):
    """R3: tie-in with the published b4-log.json: the
    template's 9 canon groups are exactly the 9 on-lattice rays
    (c1 = c2 = c3 = b; 0 singletons); every ray's mlo == m0
    (census edge law, structural via E2), inc == closed form,
    mhi == predicted, rays contiguous; the anomaly member (1,1)
    is covered by the same formula (the deg2-loo anomaly
    resolves)."""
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
              (1, 1), (1, 2), (1, 1), (2, 2))
    mem = [g for g in data["groups"]
           if tuple(p for p, _c in collapse(g["canon"])) == target]
    ok(len(mem) == 9,
       "R3: template groups != 9, got %d" % len(mem))
    CHECKS[0] += 1
    got = set()
    kinds = {}
    for g in mem:
        cnts = tuple(c for _p, c in collapse(g["canon"]))
        ok(cnts[0] == 1 and cnts[2] == 1 and cnts[4] == 1
           and cnts[6] == 1 and cnts[8] == 1,
           "R3: unexpected fixed counts %s" % (cnts,))
        CHECKS[0] += 1
        b, c1, c2, c3, f = (cnts[1], cnts[3], cnts[5], cnts[7],
                            cnts[9])
        kinds[g["kind"]] = kinds.get(g["kind"], 0) + 1
        # the family relation c1 = c2 = c3 = b (the definition)
        ok(c1 == b and c2 == b and c3 == b,
           "R3: family relation c1=c2=c3=b violated at b=%d "
           "(%d,%d,%d)" % (b, c1, c2, c3))
        CHECKS[0] += 1
        got.add((b, f))
        # census edge law: mlo == m0 (structural via E2)
        ok(g["mlo"] == _m0(b, f),
           "R3: mlo != m0 at (b,f)=(%d,%d)" % (b, f))
        CHECKS[0] += 1
        # mhi: immortal -> 110; windowed -> death-1
        if 4 * b + f <= 5:
            want_hi = MHI
        else:
            want_hi = min(_death_star(b, f), MHI)
        ok(g["mhi"] == want_hi,
           "R3: mhi != predicted at (b,f)=(%d,%d): %d vs %d"
           % (b, f, g["mhi"], want_hi))
        CHECKS[0] += 1
        # inc == closed form (rays carry [slope, intercept])
        want_inc = [10 + 8 * b + 2 * f,
                    -(12 * b * b + 8 * b * f + 44 * b
                      + 2 * f * f + 18 * f + 40)]
        ok(g["inc"] == want_inc,
           "R3: inc coefficients mismatch at (b,f)=(%d,%d)"
           % (b, f))
        CHECKS[0] += 1
        # contiguity
        ok(g["n"] == g["mhi"] - g["mlo"] + 1,
           "R3: ray not contiguous at (b,f)=(%d,%d)" % (b, f))
        CHECKS[0] += 1
    ok(got == r2pairs,
       "R3: visible-pair set mismatch: log-only %s census-only "
       "%s" % (sorted(got - r2pairs),
               sorted(r2pairs - got)))
    CHECKS[0] += 1
    ok(kinds == {"ray": 9},
       "R3: group kinds != 9 rays: %s" % (kinds,))
    CHECKS[0] += 1
    ok((1, 1) in got,
       "R3: the deg2-loo anomaly member (1,1) missing")
    CHECKS[0] += 1
    n_imm = sum(1 for (b, f) in got if 4 * b + f <= 5)
    n_win = len(got) - n_imm
    note("R3: tie-in with the published b4-log verified: the "
         "template's 9 canon groups are exactly the 9 "
         "on-lattice rays (c1=c2=c3=b, kinds %s -- 0 "
         "singletons, matching D3b); every ray's mlo == "
         "4b+2f+11 (census edge law, structural, 9/9), inc == "
         "closed form, mhi == predicted, rays contiguous, "
         "visible set == R2's pairs; the deg2-loo anomaly "
         "member (1,1) is covered by the same universal "
         "formula (its merge-degenerate character is the b=1 "
         "pure-merge corner; the loo rank-deficiency was a "
         "fitting artifact of the collinear members, not a "
         "schema anomaly)" % (kinds,))
    return {"groups": len(mem), "kinds": kinds,
            "immortal": n_imm, "windowed": n_win}


def part_R4():
    """R4: off-lattice disclosure probe (FINITE, disclosed as
    computation, no universal claim).  For (b,c1,c2,c3,f) in
    [1,3]^5 with NOT(c1=c2=c3=b) the grammar leaves the lemma
    chain: a count c > b fires the corresponding merge mid-loop
    and the grammar continues in a different regime; c < b
    stops the loop before its merge.  Recorded, out of scope."""
    def replay5(b, c1, c2, c3, f, m):
        st = W_blocks(m)

        def push(st, i, j):
            if st is None:
                return None
            x, y = st[i][0], st[j][1]
            if x == y or x == y + 2:
                return None
            return sym_apply(st, i, j)

        st = push(st, 0, 0)
        for _t in range(b):
            st = push(st, 0, 1)
        st = push(st, 1, 1)
        for _t in range(c1):
            st = push(st, 1, 2)
        st = push(st, 1, 1)
        for _t in range(c2):
            st = push(st, 1, 2)
        st = push(st, 1, 1)
        for _t in range(c3):
            st = push(st, 1, 2)
        st = push(st, 1, 1)
        for _t in range(f):
            st = push(st, 2, 2)
        return st

    n_probed = 0
    n_stall = 0
    n_other = 0
    n_family = 0
    for b in range(1, 4):
        for c1 in range(1, 4):
            for c2 in range(1, 4):
                for c3 in range(1, 4):
                    for f in range(1, 4):
                        if c1 == b and c2 == b and c3 == b:
                            continue      # the family itself
                        m = 4 * 3 + 2 * 3 + 11 + 20
                        st = replay5(b, c1, c2, c3, f, m)
                        n_probed += 1
                        if st is None:
                            n_stall += 1
                        elif st == _F(b, f, m):
                            n_family += 1
                        else:
                            n_other += 1
    ok(n_family == 0,
       "R4: off-lattice grammar reached the family state F")
    CHECKS[0] += 1
    note("R4: off-lattice probe (FINITE, disclosed): %d "
         "grammars (b,c1,c2,c3,f) in [1,3]^5 with "
         "NOT(c1=c2=c3=b) probed at large m: %d stalled, %d "
         "completed to a state OUTSIDE the family regime, 0 "
         "reached the family state F (a count c > b fires the "
         "merge mid-loop; c < b stops before the merge; out "
         "of scope, as in K2335/K2337)"
         % (n_probed, n_stall, n_other))
    return {"probed": n_probed, "stalled": n_stall,
            "other_regime": n_other, "family": n_family}


def main():
    print("=== L3 B4T9: 9-ray template universal proof ===")
    lemma_L1()
    lemma_L2()
    lemma_L3()
    lemma_L4a()
    lemma_L4b()
    lemma_L5()
    lemma_L6a()
    lemma_L6b()
    lemma_L7()
    lemma_L8a()
    lemma_L8b()
    lemma_L9()
    lemma_L10()
    lemma_E1()
    lemma_E1b()
    lemma_E2()
    part_D1()
    part_D2()
    part_D3()
    part_D3b()
    part_D4()
    r1 = part_R1()
    r2 = part_R2()
    r3 = part_R3(r2["_pairs"])
    del r2["_pairs"]
    r4 = part_R4()
    out = {
        "theorem": ("B4T9 universal: T(b,f)=(0,0),(0,1)^b,"
                    "(1,1),(1,2)^b,(1,1),(1,2)^b,(1,1),(1,2)^b,"
                    "(1,1),(2,2)^f completes on m>=4b+2f+11 "
                    "(b,f>=1) reaching F(b,f,m); inc closed "
                    "form; immortal iff 4b+f<=5 (exactly ONE "
                    "pair (1,1) -- the first single-immortal "
                    "template); windowed death floor(Q/D)+1; "
                    "exactly 8 windowed pairs and NO one-point "
                    "window; footprint = the 9 published rays, "
                    "0 singletons; the deg2-loo anomaly member "
                    "(1,1) is the b=1 pure-merge corner, "
                    "covered uniformly (no schema anomaly)"),
        "checks": CHECKS[0],
        "lemmas": LEMMA_LOG,
        "immortal_pairs": 1,
        "r1": r1,
        "r2": r2,
        "r3": r3,
        "r4": r4,
        "epistemic": (
            "Universal: L1-L10/E1/E1b/E2 single-step lemmas (MP "
            "ring, corner oracle; THREE conditional-merge (1,2)^b "
            "loops each resolved by the same Dom r_minus_s link "
            "-- the third use, after K2337's double use; the "
            "(2,2)^f loop's two merges are adjacency identities "
            "with a t-dependent per-step inc), D1-D4 exact "
            "polynomial identities, D3b integer algebra, the "
            "single-pair immortality oracle PLUS the one-line "
            "universal positive-monomial intercept argument, "
            "composition argument in README.  Finite "
            "(disclosed): death sweep over all (b,f) with "
            "m0 <= 110, R1 replay grid, R1b edge/stall points, "
            "R2 census biconditional m in [1,110] (the '<=' "
            "direction uses the bfs budget-completeness "
            "semantics), R3 tie-in with the published census "
            "(9 on-lattice rays, 0 singletons; the anomaly "
            "member covered), R4 off-lattice probe.  Scope: "
            "the c1=c2=c3=b family (the census lattice relation "
            "as the family definition, K2335/K2337 precedent); "
            "off-lattice grammars degenerate (R4 finite probe, "
            "disclosed, out of scope).  11x11 empty board: "
            "UNKNOWN; verdicts not consumed; check.py/build.py "
            "not run (no repo checkout, fast-lane convention)."),
    }
    outpath = os.path.normpath(os.path.join(
        KIT, "../output/b4t9_output.json"))
    with open(outpath, "w") as f:
        json.dump(out, f, indent=1, sort_keys=True)
    print("checks:", CHECKS[0])
    print("B4T9PROOF_OK")


if __name__ == "__main__":
    main()
