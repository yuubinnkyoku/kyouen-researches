#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""L3 B4T12: universal proof for the 12-ray template family
T(b,d) = (0,0),(0,1)^b,(1,1),(1,2)^d,(2,2),(2,3)^d
(b >= d+1 >= 2, d >= 1 -- the WEDGE).

Both variable run counts ((1,2) and (2,3)) are EQUAL: this is the
census lattice relation of the template (K2331 step 3: varying
positions [1,3,5], hull_dim 2, all 12 census RAYS have c = f),
here taken as the DEFINITION of the family.  The wedge b >= d+1
is the no-merge link of the (1,2) loop (the merge fires at
t = b-1; the loop runs t = 0..d-1) AND the block0/block1 gap of
the final state (b+1-d >= 2) -- so, as in B4T18 (K2336), the
census wedge is STRUCTURAL (W2), not a finite disclosure.

The template's 16 published census groups decompose as
12 on-lattice rays (c = f, wedge) + 4 OFF-LATTICE singletons
(c != f: (4,3,2)@15, (5,3,2)@16, (6,3,2)@17, (5,4,2)@17 --
all with f = 2 < c).  The on-lattice family proof covers the
12 rays; the 4 singletons live in the f < c regime (the (2,3)
loop stops before its merge point t = c-1; the 5-block state
degenerates at small m) -- outside this family, disclosed via
the R4 finite probe (as in B4T15/B4T30).

Setting (identical to the published census protocol): W(m) =
((0, m-1), (m+1, 4m)) in relative coordinates A=0, block
exchange push (i,j): x = w[i][0] -> x-1 paired with y =
w[j][1] -> y+1, per-step inc = 2(y-x)+2, census cap = 20m,
skip when x == y or x == y+2.  This is the fifth-largest fitted
family template of the K2331 4-block leftover decomposition
(12 of the 226 clean affine m-rays; the K2331 step-5 domain law
m >= 7+b+2d).

THEOREM B4T12 (machine-checked below; universal claims via the
single-step lemmas L1-L7 + the edge lemmas E1/E1b/E2 + the
composition argument in README.md; finite claims disclosed):

C  (completion + state)  For every b >= d+1 >= 2 and every
   m >= m0(b,d) = b+2d+7 the grammar T(b,d) completes on W(m)
   (no push skipped) and reaches exactly
     F(b,d,m) = ((-1-b,-1-b), (-d,1-d), (3,m-b-2d-4),
                 (m-b-2d-2,4m)).
   For m = m0-1 = b+2d+6 the grammar still completes but the
   last (2,3) push annihilates block 3 (E1): the reached state
   is the 3-block state ((-1-b,-1-b),(-d,1-d),(4,4m)) with last
   inc 2d+4.  For m = m0-2 = b+2d+5 the grammar still completes
   (NO stall -- contrast B4T15's x==y collision) and EXITS the
   family regime (E1b): the reached state is the 4-block
     X(b,d,m) = ((-1-b,-1-b),(-d,1-d),(4,4m-1),(4m+1,4m+1))
   with last inc 8m+2d-2; the convergence point is
     Y(b,d,m) = ((-1-b,-1-b),(-d,-d),(2-d,2-d),(4,4m)),
   reached at the (2,2) push when d = 1 (block 2 of E(1)
   degenerates to (2,3), x+1 > y-1) and at the t = d-2 push of
   the (2,3) loop when d >= 2 (block 3 of Q(d-2) degenerates
   to the singleton (3,3)); the final push then merges the
   singleton (1-d,1-d) into block 1 TIGHTLY (1-d <= -d+1 is an
   identity).  F(b,d,m) is a valid block state iff m >= b+2d+7
   (E2: block 2 has hi-lo = m-b-2d-7) AND b >= d+1 (W2: the
   block0/block1 gap b+1-d >= 2), so the census edge law
   mlo == m0 (K2331 step 5, 12/12 rays) is structural.
I  (inc)  Total inc on completion (m >= m0):
     (6+2b+4d)m - (d+1)(4b+2d+12).
   Per-step incs: seed (0,0): 2m; each (0,1) push: 2m; the
   (1,1) push: 2m-2b-4; each (1,2) push: 2m-2b-4 (independent
   of t); the (2,2) push and every (2,3) push (d of them):
   2m-2b-2d-8 (independent of t).  Every step inc >= 4.
V  (visibility)  inc is the state function norm(F)-norm(W) (D2),
   so F lies in census(20m) iff total inc <= 20m, and
     20m - inc = 2[(7-b-2d)m + (d+1)(2b+d+6)]   (D3)
   gives the exact census window.  The SEMI-FACTORED cap
   algebra is new: the intercept (d+1)(2b+d+6) factors into
   linear forms, but the whole bracket does NOT (7-b-2d does
   not divide the intercept: at b = 7-2d the intercept is
   (d+1)(20-3d) != 0) -- between the fully factored brackets
   of the 67/30/18-ray templates (K2334/35/36) and the fully
   irreducible intercept of the 15-ray template (K2337):
     b+2d <= 7 (5 wedge pairs (2,1),(3,1),(3,2),(4,1),(5,1)):
               visible for ALL m >= m0 (IMMORTAL rays; slope
               2(7-b-2d) >= 0 and the intercept 2(d+1)(2b+d+6)
               > 0, a one-line universal argument: every
               monomial of (d+1)(2b+d+6) = 2bd+d^2+2b+7d+6 is
               positive on b,d >= 1);
     b+2d >= 8: visible iff m <= Q/D with
               Q = (d+1)(2b+d+6) and D = b+2d-7;
               death_m = floor(Q/D) + 1
               (the K2330 R5 death law, proved for this
               template; matches all 7 windowed census rays).
   Window classification (D3b, universal integer algebra):
   with G(b,d) = Q - m0*D = -b^2-2bd+2b-3d^2+7d+55 the window
   is [m0, m0+floor(G/D)] (nonempty iff G >= 0) and is a
   SINGLETON iff 0 <= G < D.  G is strictly decreasing in b
   (increment -2b-2d+1 < 0) and in d on the wedge (increment
   -6d+4-2b < 0); G(8,d) = -3d^2-9d+7 < 0 kills all b >= 8,
   and the exact tables for b in {2..7}, d in [1,b-1] give
   exactly 7 windowed pairs: (4,2) len 34, (4,3) len 6,
   (5,2) len 12, (5,3) len 2, (6,1) len 24, (6,2) len 4,
   (7,1) len 6 -- and NO one-point window (the closest is
   (5,3) with G = 4 = D, window length exactly 2).  So the
   on-lattice census footprint at m <= 110 is exactly the 12
   published rays (5 immortal + 7 windowed), 0 singletons;
   the template's 4 published singleton groups are OFF-LATTICE
   (c != f), outside this family (R4 disclosure).

Machine checks in this file (variable slots of the MP ring:
(m, r, d, s) = (m, b, d, t)):
  L1  seed    W ->(0,0)-> B(0)      universal, m >= 4
  L2  b-loop  B(t) ->(0,1)-> B(t+1) universal, m >= t+4, t >= 0
  L3  mid1    B(b) ->(1,1)-> E(0)   universal, m >= b+5, b >= 1
  L4  d-loop  E(t) ->(1,2)-> E(t+1) universal, m >= b+t+6,
      0 <= t <= b-2 (no merge; the Dom r_minus_s link b >= t+2,
      as in B4T30 L4a / B4T18 L4 -- the wedge d <= b-1 makes
      the loop's worst corner t = d-1 satisfy the link)
  L5  mid2    E(d) ->(2,2)-> Q(0)   universal, m >= b+d+7,
      b >= d+1 (DomW wedge; the output Q(0) needs the
      block0/block1 gap b+1-d >= 2); inc 2m-2b-2d-8
  L6  f-loop  Q(t) ->(2,3)-> Q(t+1) universal, m >= b+d+t+8,
      d >= t+2 (the NEW d_minus_s link -- a DomWD plan combining
      the wedge r >= d+1 with d >= s+2; the merge of the
      singleton (1-t,1-t) into block 1 (-d,-d) would need
      t >= d-1, excluded twice over); inc 2m-2b-2d-8
  L7  merge   Q(d-1) ->(2,3)-> F    universal, m >= b+2d+7 = m0
      (TIGHT), b >= d+1 (DomW); the singleton (1-d,1-d) merges
      into block 1 (-d,-d) with the TIGHT adjacency identity
      1-d <= -d+1; inc 2m-2b-2d-8
  W1  wedge validity of F (DomW oracle)
  W2  off-wedge invalidity: d >= b  =>  the block0/block1 gap
      b+1-d <= 1 < 2 for ALL m (m-free) -- the census wedge is
      structural (as in B4T18)
  E1  edge m = b+2d+6 = m0-1: the last (2,3) push (acting on
      Q(d-1)) completes (no skip) but annihilates block 3
      (the singleton (3,3): x+1 > y-1); the reached state is
      the 3-block state ((-1-b,-1-b),(-d,1-d),(4,4m)) with
      last inc 2d+4
  E1b edge m = b+2d+5 = m0-2: NO stall; the grammar EXITS the
      family regime.  Two cases converge to
      Y = ((-1-b,-1-b),(-d,-d),(2-d,2-d),(4,4m)):
      d = 1: the (2,2) push degenerates (block 2 of E(1) is
             (2,3), x+1 = 3 > y-1 = 2 -- an identity at
             m = b+7); the singleton (4,4) merges into block
             3 (m-b-2,4m) = (5,4m) giving Y;
      d >= 2: L5 and the L6 pushes t = 0..d-3 are inside their
             domains (margins d-2 >= 0 and d-t-3 >= 0, tight
             at d = 2 and t = d-3); the push at t = d-2
             degenerates (block 3 of Q(d-2) is the singleton
             (3,3), an identity at m = m0-2) giving Y;
      then the final (2,3) push on Y merges the singleton
      (1-d,1-d) into block 1 (tight) and reaches
      X = ((-1-b,-1-b),(-d,1-d),(4,4m-1),(4m+1,4m+1)) with
      last inc 8m+2d-2.  (Contrast: B4T15/K2335 stall at m0-2,
      B4T18 exits without a two-case convergence.)
  E2  F(b,d,m) block 2 has hi-lo = m-b-2d-7 (identity), so F
      is a valid state iff m >= b+2d+7 = m0 (given the wedge);
      F valid on the whole global domain (oracle)
  D1  inc telescope (exact polynomial identity, Faulhaber)
  D2  norm identity norm(F) - norm(W) == closed form
  D3  cap algebra 20m - inc == 2[(7-b-2d)m + (d+1)(2b+d+6)];
      the intercept factors as (d+1)(2b+d+6) but the bracket
      does not factor (semi-factored type, new); per-(b,d)
      oracle proofs of immortality for all 5 wedge pairs
      b+2d <= 7 (each universal in m) PLUS the one-line
      universal algebra (positive-monomial intercept); exact
      death points for all windowed wedge pairs with
      m0 <= 110 (finite sweep of the proved identity,
      disclosed)
  D3b window classification algebra (universal): the G-quadratic
      identity Q - m0*D == G, strict decrease in b and (on the
      wedge) in d, the b >= 8 corner, the exact b in {2..7}
      tables, the 7 windowed pairs, and the NON-existence of
      one-point windows (closest: (5,3), G = 4 = D)
  D4  composition margins: m0 minus every lemma's worst-corner
      bound is a nonnegative polynomial on the wedge (L7 tight
      0, L6 margin 1, L5 margin d)
  R1  concrete replay grid (b,d) on the wedge b in [2,12],
      d in [1,min(b-1,11)], m in [m0, m0+30] u {200,500,1000}
      with the PUBLISHED q20_extract.sym_apply: completion,
      final state, per-step incs, total inc, norm telescope
      (0 mismatches); R1b edge m0-1 (3-block state, last inc
      2d+4) and m0-2 (regime-exit state X, last inc
      8m+2d-2, completes -- NO stall) on the whole grid
  R2  census biconditional for m in [1,110], every WEDGE (b,d)
      with m0(b,d) <= 110 (b+2d <= 103): membership <=> inc <=
      20m and BFS inc == closed form (published q20 bfs; the
      "<=" direction uses the bfs budget-completeness
      semantics disclosed in README)
  R3  tie-in with the published b4-log.json: the template's 16
      canon groups decompose as exactly 12 on-lattice rays
      (c = f, wedge) + 4 off-lattice singletons (c != f); every
      ray's mlo == m0(b,d) (the census edge law, now
      structural), inc == closed form, mhi == predicted
      (immortal 110 / windowed death-1), rays contiguous, and
      the visible set == R2's visible pairs; the 4 singletons
      are recorded as off-lattice (out of scope)
  R4  off-lattice disclosure probe (finite, disclosed): for
      (b,c,f) in a small box with NOT(c = f AND b >= c+1) the
      grammar leaves the lemma chain (stall, or a state
      outside the family regime); recorded, out of scope

Output: prints notes, writes output/b4t12_output.json, final
line B4T12PROOF_OK.  Deterministic; run twice, byte-identical.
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

BHI = 12   # b sweep bound (census footprint: b <= 7)
DHI = 11   # d sweep bound (census footprint: d <= 3)
MHI = 110  # census window (published)
LEMMA_LOG = {}

# Variable slots of the MP ring: (m, r, d, s) = (m, b, d, t).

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
# Q(t) = ((-1-b,-1-b),(-d,-d),(1-t,1-t),(3,m-b-d-4-t),
#         (m-b-d-2-t,4m))   [5 blocks]
Q_FORM = ((C(-1) - Rv(), C(-1) - Rv()),
          (C(0) - Dv(), C(0) - Dv()),
          (C(1) - Sv(), C(1) - Sv()),
          (C(3), Mv() - C(4) - Rv() - Dv() - Sv()),
          (Mv() - C(2) - Rv() - Dv() - Sv(), Mv() * C(4)))
# F(b,d) = ((-1-b,-1-b),(-d,1-d),(3,m-b-2d-4),(m-b-2d-2,4m))
F_FORM = ((C(-1) - Rv(), C(-1) - Rv()),
          (C(0) - Dv(), C(1) - Dv()),
          (C(3), Mv() - C(4) - Rv() - Dv() * C(2)),
          (Mv() - C(2) - Rv() - Dv() * C(2), Mv() * C(4)))
# inc closed form: (6+2b+4d)m - (d+1)(4b+2d+12)
INC_FORM = (Mv() * (C(6) + Rv() * C(2) + Dv() * C(4))
            - (Dv() + C(1)) * (Rv() * C(4) + Dv() * C(2) + C(12)))
# global domain: m >= m0 = b+2d+7, b >= d+1 (wedge), d >= 1
M0 = Rv() + Dv() * C(2) + C(7)


class DomW(Dom):
    """Wedge domain: m >= B, b >= d+1, d >= dlo.  Plan:
    r := d+1+R' (R' a fresh nonneg dummy in slot 1), then
    d := dlo+D'.  As in B4T18 (K2336); the published Dom blob is
    subclassed, not modified."""

    def __init__(self, m_bound, dlo=1):
        self.m_bound = m_bound
        self.rlo = None
        self.dlo = dlo
        self.slo = None
        self.r_minus_s = None
        self.wedge = True

    def plan(self):
        return [(1, Dv() + C(1) + Rv()),
                (2, C(self.dlo) + Dv())]

    def __repr__(self):
        return ("m >= (%s), b >= d+1, d >= %d (wedge)"
                % (self.m_bound, self.dlo))


class DomWD(Dom):
    """Wedge + d_minus_s domain: m >= B, b >= d+1, d >= dlo,
    d >= s+2, s >= slo.  Plan: r := d+1+R' (wedge), then
    d := s+2+D' (the NEW d_minus_s link), then s := slo+S'.
    First use of a d-relative no-merge link."""

    def __init__(self, m_bound, dlo=1, slo=0):
        self.m_bound = m_bound
        self.rlo = None
        self.dlo = dlo
        self.slo = slo
        self.r_minus_s = None
        self.wedge = True
        self.d_minus_s = 2

    def plan(self):
        return [(1, Dv() + C(1) + Rv()),
                (2, Sv() + C(2) + Dv()),
                (3, C(self.slo) + Sv())]

    def __repr__(self):
        return ("m >= (%s), b >= d+1, d >= s+2, d >= %d, s >= %d"
                " (wedge + d_minus_s)" % (self.m_bound, self.dlo,
                                          self.slo))


class DomOff(Dom):
    """Off-wedge probe domain: d >= 1, b = d - u with u >= 0
    (i.e. d >= b, a superset of the off-wedge region).  As in
    B4T18."""

    def __init__(self):
        self.m_bound = C(0)
        self.rlo = None
        self.dlo = 1
        self.slo = None
        self.r_minus_s = None

    def plan(self):
        return [(1, Dv() - Rv()),
                (2, C(1) + Dv())]

    def __repr__(self):
        return "d >= 1, b <= d (off-wedge probe)"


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
    """b-loop: B(t) ->(0,1)-> B(t+1) on m >= t+4, t >= 0;
    inc = 2m."""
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
         "t>=0 (inc 2m, independent of t)")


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


def lemma_L4():
    """d-loop: E(t) ->(1,2)-> E(t+1) on m >= b+t+6, b >= 1,
    0 <= t <= b-2; inc = 2m-2b-4.  No merge (the singleton
    -t-1 would merge into block 0 (-1-b,-1-b) only at
    t = b-1, excluded by the domain link b >= t+2, the Dom
    r_minus_s plan as in B4T30 L4a / B4T18 L4).  The wedge
    d <= b-1 makes the loop's worst corner t = d-1 satisfy
    the link."""
    dom = Dom(m_bound=Rv() + Sv() + C(6), rlo=1, slo=0,
              r_minus_s=2)
    orc = Oracle(dom)
    check_valid(E_FORM, orc, "L4/src")
    inc, st = _push_ok(E_FORM, 1, 2, orc, "L4")
    ok(inc == Mv() * C(2) - Rv() * C(2) - C(4),
       "L4: (1,2) push inc != 2m-2b-4")
    tgt = subst_state(E_FORM, 3, Sv() + C(1))
    ok(st == tgt, "L4: reached %s want %s" % (st, tgt))
    LEMMA_LOG["L4"] = {
        "domain": "m >= b+t+6, b >= 1, 0 <= t <= b-2",
        "step": "(1,2)", "maps": "E(t) -> E(t+1)",
        "inc": "2m-2b-4",
        "note": "no merge (needs t = b-1, excluded by b >= t+2); "
                "the wedge d <= b-1 puts the worst corner t = d-1 "
                "inside the link"}
    note("L4: d-loop E(t) ->(1,2)-> E(t+1) proved on m>=b+t+6, "
         "0<=t<=b-2 (inc 2m-2b-4; no merge via b >= t+2)")


def lemma_L5():
    """mid2: E(d) ->(2,2)-> Q(0) on m >= b+d+7, b >= d+1 (DomW
    wedge -- the output Q(0) needs the block0/block1 gap
    b+1-d >= 2); inc = 2m-2b-2d-8."""
    dom = DomW(m_bound=Rv() + Dv() + C(7), dlo=1)
    orc = Oracle(dom)
    src = subst_state(E_FORM, 3, Dv())            # t := d
    check_valid(src, orc, "L5/src")
    inc, st = _push_ok(src, 2, 2, orc, "L5")
    ok(inc == Mv() * C(2) - Rv() * C(2) - Dv() * C(2) - C(8),
       "L5: (2,2) push inc != 2m-2b-2d-8")
    tgt = subst_state(Q_FORM, 3, C(0))
    ok(st == tgt, "L5: reached %s want %s" % (st, tgt))
    LEMMA_LOG["L5"] = {
        "domain": "m >= b+d+7, b >= d+1, d >= 1 (wedge)",
        "step": "(2,2)", "maps": "E(d) -> Q(0)",
        "inc": "2m-2b-2d-8",
        "note": "first (2,2) push of the template; the 5-block "
                "state Q(0) needs the wedge (block0/block1 gap "
                "b+1-d >= 2)"}
    note("L5: mid2 E(d) ->(2,2)-> Q(0) proved on m>=b+d+7, "
         "wedge (inc 2m-2b-2d-8; 5-block state)")


def lemma_L6():
    """f-loop: Q(t) ->(2,3)-> Q(t+1) on m >= b+d+t+8, b >= d+1,
    d >= t+2, t >= 0; inc = 2m-2b-2d-8 (independent of t).
    The wandering singleton (1-t,1-t) does NOT merge into
    block 1 (-d,-d) on this domain (merge would need
    t >= d-1, excluded twice: by d >= t+2 AND by the output
    validity); the d >= s+2 link is the NEW d_minus_s plan
    (DomWD), the first loop whose no-merge link is relative to
    the loop's OWN count."""
    dom = DomWD(m_bound=Rv() + Dv() + Sv() + C(8), dlo=1, slo=0)
    orc = Oracle(dom)
    check_valid(Q_FORM, orc, "L6/src")
    inc, st = _push_ok(Q_FORM, 2, 3, orc, "L6")
    ok(inc == Mv() * C(2) - Rv() * C(2) - Dv() * C(2) - C(8),
       "L6: (2,3) push inc != 2m-2b-2d-8")
    tgt = subst_state(Q_FORM, 3, Sv() + C(1))
    ok(st == tgt, "L6: reached %s want %s" % (st, tgt))
    LEMMA_LOG["L6"] = {
        "domain": "m >= b+d+t+8, b >= d+1, d >= t+2, t >= 0",
        "step": "(2,3)", "maps": "Q(t) -> Q(t+1)",
        "inc": "2m-2b-2d-8",
        "note": "no merge (needs t >= d-1, excluded by the NEW "
                "d_minus_s link d >= t+2 -- first loop-relative "
                "no-merge link)"}
    note("L6: f-loop Q(t) ->(2,3)-> Q(t+1) proved on "
         "m>=b+d+t+8, d>=t+2 (inc 2m-2b-2d-8; no merge via the "
         "NEW d_minus_s link -- the loop's own count)")


def lemma_L7():
    """Merge: Q(d-1) ->(2,3)-> F on m >= b+2d+7 = m0 (TIGHT),
    b >= d+1 (DomW); inc = 2m-2b-2d-8.  The singleton
    (1-d,1-d) merges into block 1 (-d,-d) with the TIGHT
    adjacency identity 1-d <= -d+1 (always, an identity); the
    block0/block1 gap of F is b+1-d >= 2 (the wedge)."""
    dom = DomW(m_bound=Rv() + Dv() * C(2) + C(7), dlo=1)
    orc = Oracle(dom)
    src = subst_state(Q_FORM, 3, Dv() - C(1))      # t := d-1
    check_valid(src, orc, "L7/src")
    inc, st = _push_ok(src, 2, 3, orc, "L7")
    ok(inc == Mv() * C(2) - Rv() * C(2) - Dv() * C(2) - C(8),
       "L7: merge push inc != 2m-2b-2d-8")
    ok(st == F_FORM, "L7: reached %s want %s" % (st, F_FORM))
    LEMMA_LOG["L7"] = {
        "domain": "m >= b+2d+7 = m0 (tight), b >= d+1, d >= 1",
        "step": "(2,3)", "maps": "Q(d-1) -> F",
        "inc": "2m-2b-2d-8",
        "note": "the singleton (1-d,1-d) merges into block 1 "
                "(-d,-d) with the TIGHT identity 1-d <= -d+1; "
                "the domain corner is exactly the global m0"}
    note("L7: merge Q(d-1) ->(2,3)-> F proved on m>=b+2d+7=m0 "
         "(TIGHT), wedge (inc 2m-2b-2d-8; tight merge)")


def lemma_W1():
    """Wedge validity: F(b,d) is a valid block state for all
    b >= d+1 >= 2 and m >= b+2d+7 (DomW)."""
    orc = Oracle(DomW(m_bound=M0, dlo=1))
    check_valid(F_FORM, orc, "W1/F")
    LEMMA_LOG["W1"] = {
        "domain": "b >= d+1, d >= 1, m >= b+2d+7",
        "claim": "F(b,d,m) is a valid block state on the whole "
                 "wedge domain (oracle via the DomW plan, as in "
                 "B4T18)"}
    note("W1: F(b,d,m) valid on the wedge b>=d+1, d>=1, "
         "m>=b+2d+7 (DomW wedge plan)")


def lemma_W2():
    """Off-wedge invalidity: d >= b  =>  the block0/block1 gap
    b+1-d <= 1 < 2, so F is NOT a valid block state for ANY m
    (the gap is m-free).  The census wedge of this template is
    STRUCTURAL (a theorem), as in B4T18."""
    orc = Oracle(DomOff())
    gap = F_FORM[1][0] - F_FORM[0][1]      # (-d) - (-1-b) = b+1-d
    ok(gap == Rv() - Dv() + C(1),
       "W2: gap polynomial != b+1-d")
    ok(orc.le(gap, C(1)),
       "W2: gap b+1-d > 1 somewhere on d >= b")
    ok(all(e[0] == 0 for e in gap.c),
       "W2: gap is not m-free")
    LEMMA_LOG["W2"] = {
        "domain": "d >= 1, b <= d (off-wedge probe, m-free)",
        "claim": "gap b+1-d <= 1 < 2, so F is not a valid block "
                 "state for ANY m when d >= b; the census "
                 "lattice wedge d <= b-1 is structural"}
    note("W2: off-wedge d>=b => gap b+1-d <= 1 < 2 => F invalid "
         "for all m (universal; the census wedge is a theorem)")


def lemma_E1():
    """Edge m = b+2d+6 = m0-1: the last (2,3) push (acting on
    Q(d-1)) completes (no skip) but annihilates block 3 (the
    singleton (3,3): x+1 > y-1); the reached state is the
    3-block state ((-1-b,-1-b),(-d,1-d),(4,4m)) with last inc
    2d+4.  All earlier pushes are inside their lemma domains
    (the L6 margin at the corner t = d-2 is exactly 0)."""
    orc = Oracle(DomW(m_bound=C(0), dlo=1))
    src = subst_state(Q_FORM, 3, Dv() - C(1))      # t := d-1
    src = subst_state(src, 0, Rv() + Dv() * C(2) + C(6))  # m0-1
    check_valid(src, orc, "E1/src")
    x = src[3][0]
    y = src[3][1]
    ok(x == C(3) and y == C(3),
       "E1: block3 of Q(d-1) at m=m0-1 is not the singleton (3,3)")
    inc, st = _push_ok(src, 2, 3, orc, "E1")
    ok(inc == Dv() * C(2) + C(4), "E1: edge push inc != 2d+4")
    tgt = ((C(-1) - Rv(), C(-1) - Rv()),
           (C(0) - Dv(), C(1) - Dv()),
           (C(4), (Rv() + Dv() * C(2) + C(6)) * C(4)))
    ok(st == tgt, "E1: reached %s want %s" % (st, tgt))
    ok(len(st) == 3, "E1: edge final state is not 3-block")
    LEMMA_LOG["E1"] = {
        "domain": "m = b+2d+6, b >= d+1, d >= 1",
        "step": "(2,3)", "maps":
        "Q(d-1) -> ((-1-b,-1-b),(-d,1-d),(4,4m))",
        "inc": "2d+4",
        "note": "completes (no skip); block3 vanishes (the "
                "singleton (3,3)); the schema state F is NOT "
                "reached at m0-1"}
    note("E1: edge m=b+2d+6 proved: the grammar completes but "
         "block3 annihilates; reached state is the 3-block "
         "((-1-b,-1-b),(-d,1-d),(4,4m)), last inc 2d+4")


# Y = ((-1-b,-1-b),(-d,-d),(2-d,2-d),(4,4m))  [4 blocks]
Y_FORM = ((C(-1) - Rv(), C(-1) - Rv()),
          (C(0) - Dv(), C(0) - Dv()),
          (C(2) - Dv(), C(2) - Dv()),
          (C(4), Mv() * C(4)))
# X = ((-1-b,-1-b),(-d,1-d),(4,4m-1),(4m+1,4m+1))  [4 blocks]
X_FORM = ((C(-1) - Rv(), C(-1) - Rv()),
          (C(0) - Dv(), C(1) - Dv()),
          (C(4), Mv() * C(4) - C(1)),
          (Mv() * C(4) + C(1), Mv() * C(4) + C(1)))


def lemma_E1b():
    """Edge m = b+2d+5 = m0-2: NO stall; the grammar EXITS the
    family regime.  Two cases converge to
    Y = ((-1-b,-1-b),(-d,-d),(2-d,2-d),(4,4m)):
      d = 1:  the (2,2) push degenerates (block 2 of E(1) is
              (2,3) at m = b+7, an identity; x+1 = 3 > y-1 = 2),
              the singleton (4,4) merges into block 3
              (m-b-2,4m) = (5,4m), giving Y;
      d >= 2: L5 (margin d-2 >= 0, tight at d=2) and the L6
              pushes t = 0..d-3 (margin d-t-3 >= 0, tight at
              t = d-3) are inside their domains; the push at
              t = d-2 degenerates (block 3 of Q(d-2) is the
              singleton (3,3), an identity at m = m0-2),
              giving Y;
    then the final (2,3) push on Y merges the singleton
    (1-d,1-d) into block 1 (TIGHT identity 1-d <= -d+1) and
    reaches X = ((-1-b,-1-b),(-d,1-d),(4,4m-1),(4m+1,4m+1))
    with last inc 8m+2d-2.  The L4 margin at the corner
    t = d-1 is exactly 0 (tight) in both cases."""
    # ---- case d = 1: the (2,2) push at m = b+7 ----
    orc1 = Oracle(Dom(m_bound=C(0), rlo=2))
    src1 = subst_state(E_FORM, 3, C(1))             # t := 1 = d
    src1 = subst_state(src1, 2, C(1))               # d := 1
    src1 = subst_state(src1, 0, Rv() + C(7))         # m := b+7
    check_valid(src1, orc1, "E1b/d1/src")
    x = src1[2][0]
    y = src1[2][1]
    ok(x == C(2) and y == C(3),
       "E1b: block2 of E(1) at m=b+7 is not (2,3)")
    _inc1, st1 = _push_ok(src1, 2, 2, orc1, "E1b/d1")
    tgt1 = subst_state(subst_state(Y_FORM, 2, C(1)), 0,
                       Rv() + C(7))
    ok(st1 == tgt1, "E1b/d1: reached %s want %s" % (st1, tgt1))
    # ---- case d >= 2: the push at t = d-2 ----
    orc2 = Oracle(DomW(m_bound=C(0), dlo=2))
    src2 = subst_state(Q_FORM, 3, Dv() - C(2))       # t := d-2
    src2 = subst_state(src2, 0, Rv() + Dv() * C(2) + C(5))  # m0-2
    check_valid(src2, orc2, "E1b/dge2/src")
    x = src2[3][0]
    y = src2[3][1]
    ok(x == C(3) and y == C(3),
       "E1b: block3 of Q(d-2) at m=m0-2 is not the singleton "
       "(3,3)")
    _inc2, st2 = _push_ok(src2, 2, 3, orc2, "E1b/dge2")
    tgt2 = subst_state(Y_FORM, 0, Rv() + Dv() * C(2) + C(5))
    ok(st2 == tgt2, "E1b/dge2: reached %s want %s" % (st2, tgt2))
    # ---- the final push: Y ->(2,3)-> X, universal in m ----
    # (Y is a valid state on the wedge for all m >= 1 and the
    # push completes for all m >= 2: block 3 (4,4m-1) is
    # nonempty; the merge (1-d,1-d) into (-d,-d) is the TIGHT
    # identity 1-d <= -d+1 -- so the edge claim at m = m0-2 is
    # the specialization of a universal step)
    orc3 = Oracle(DomW(m_bound=C(2), dlo=1))
    check_valid(Y_FORM, orc3, "E1b/final/src")
    inc3, st3 = _push_ok(Y_FORM, 2, 3, orc3, "E1b/final")
    ok(inc3 == Mv() * C(8) + Dv() * C(2) - C(2),
       "E1b: final push inc != 8m+2d-2")
    ok(st3 == X_FORM, "E1b/final: reached %s want %s"
       % (st3, X_FORM))
    # ---- margins of the earlier pushes at m = m0-2 ----
    def _nonneg(p):
        q = subst(p, 1, C(2) + Rv())   # wedge b >= d+1 >= 2
        q = subst(q, 2, C(1) + Dv())
        return all(v >= 0 for v in q.c.values())
    # L4 margin at corner t = d-1: (m0-2)-(b+d+6) = d-1 >= 0
    marg_L4 = (Rv() + Dv() * C(2) + C(5)) - (Rv() + Dv() + C(6))
    ok(marg_L4 == Dv() - C(1) and _nonneg(marg_L4),
       "E1b: L4 margin at m0-2 is not d-1 >= 0 (tight at d=1)")
    # L5 margin: (m0-2)-(b+d+7) = d-2 >= 0 for d >= 2
    marg_L5 = (Rv() + Dv() * C(2) + C(5)) - (Rv() + Dv() + C(7))
    ok(marg_L5 == Dv() - C(2),
       "E1b: L5 margin at m0-2 is not d-2 (tight at d=2)")
    # L6 margin at push t: (m0-2)-(b+d+t+8) = d-t-3 >= 0 for
    # t <= d-3 (worst t = d-3 gives 0)
    marg_L6 = Dv() - Sv() - C(3)
    ok(subst(marg_L6, 3, Dv() - C(3)) == C(0),
       "E1b: L6 margin at t=d-3 is not exactly 0")
    LEMMA_LOG["E1b"] = {
        "domain": "m = b+2d+5, b >= d+1, d >= 1",
        "step": "(2,3) (final)", "maps":
        "Y(b,d,m) -> X(b,d,m) (regime exit, NO stall)",
        "inc": "8m+2d-2",
        "note": "two cases converge to Y (d=1: the (2,2) push "
                "degenerates; d>=2: the t=d-2 push degenerates); "
                "the final merge is tight; margins: L4 tight at "
                "d=1, L5 tight at d=2, L6 tight at t=d-3"}
    note("E1b: edge m=b+2d+5 proved: NO stall (contrast "
         "B4T15/K2335); two cases converge to Y and the final "
         "push reaches the regime-exit state X with last inc "
         "8m+2d-2 (margins tight at d=1 / d=2 / t=d-3)")


def lemma_E2():
    """F(b,d,m) block 2 has hi-lo = m-b-2d-7 (identity), so
    (given the wedge) F is a valid state iff m >= b+2d+7 = m0;
    F valid on the whole global domain (oracle; W1)."""
    lo = F_FORM[2][0]
    hi = F_FORM[2][1]
    ok(hi - lo == Mv() - Rv() - Dv() * C(2) - C(7),
       "E2: block2 hi-lo != m-b-2d-7")
    ok(subst(hi - lo, 0, Rv() + Dv() * C(2) + C(6)) == C(-1),
       "E2: block2 hi-lo at m0-1 != -1")
    LEMMA_LOG["E2"] = {
        "domain": "b >= d+1, d >= 1 (symbolic in m)",
        "claim": "block2 hi-lo == m-b-2d-7, so F is a valid "
                 "state iff m >= b+2d+7 = m0; F valid on the "
                 "whole global domain (oracle, W1)"}
    note("E2: F(b,d,m) valid iff m >= b+2d+7 (block2 hi-lo "
         "identity m-b-2d-7; the census edge law mlo == m0 is "
         "structural)")


def part_D1():
    """D1: inc telescope == closed form."""
    seed = Mv() * C(2)
    bpart = sum_shift(Rv(), Mv() * C(2), C(0), 3)
    mid1 = Mv() * C(2) - Rv() * C(2) - C(4)
    loop1 = sum_shift(Dv(), Mv() * C(2) - Rv() * C(2) - C(4),
                      C(0), 3)
    tail = sum_shift(Dv() + C(1),
                     Mv() * C(2) - Rv() * C(2) - Dv() * C(2)
                     - C(8), C(0), 3)
    ok(seed + bpart + mid1 + loop1 + tail == INC_FORM,
       "D1: telescope != closed form")
    CHECKS[0] += 1
    note("D1: inc telescope 2m + 2m*b + (2m-2b-4) + "
         "(2m-2b-4)*d + (2m-2b-2d-8)*(d+1) == (6+2b+4d)m "
         "- (d+1)(4b+2d+12) verified as an exact polynomial "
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


def _Qpoly(b, d):
    return (d + 1) * (2 * b + d + 6)


def _Dden(b, d):
    return b + 2 * d - 7


def _death_star(b, d):
    """Last visible m (windowed): floor(Q/D)."""
    return _Qpoly(b, d) // _Dden(b, d)


def part_D3():
    """D3: cap algebra + immortality oracle proofs + death
    sweep."""
    gap = Mv() * C(20) - INC_FORM
    ok(gap == (C(7) - Rv() - Dv() * C(2)) * Mv() * C(2)
       + (Dv() + C(1)) * (Rv() * C(2) + Dv() + C(6)) * C(2),
       "D3: cap gap != 2[(7-b-2d)m + (d+1)(2b+d+6)]")
    CHECKS[0] += 1
    # semi-factored disclosure: the intercept factors, the
    # bracket does not (7-b-2d does not divide the intercept:
    # at b = 7-2d the intercept is (d+1)(20-3d) != 0 for d>=1)
    intercept = (Dv() + C(1)) * (Rv() * C(2) + Dv() + C(6))
    atcorner = subst(subst(intercept, 1, C(7) - Dv() * C(2)),
                     2, C(1) + Dv())
    ok(atcorner == (Dv() + C(2)) * (C(17) - Dv() * C(3)),
       "D3: intercept at b=7-2d != (d+1)(20-3d)")
    ok(subst(atcorner, 2, C(0)) == C(34),
       "D3: intercept at b=7-2d is the zero polynomial -- the "
       "bracket WOULD factor")
    CHECKS[0] += 1
    # one-line universal algebra: the intercept polynomial has
    # all POSITIVE monomials on b,d >= 1, so immortality
    # reduces to the slope 2(7-b-2d) >= 0 iff b+2d <= 7.
    shifted = subst(intercept, 1, C(1) + Rv())
    shifted = subst(shifted, 2, C(1) + Dv())
    ok(all(v > 0 for v in shifted.c.values()),
       "D3: intercept not strictly positive on b,d >= 1")
    CHECKS[0] += 1
    # immortality: all 5 wedge pairs b+2d <= 7, each proved
    # universal in m on m >= m0(b,d) by the corner oracle.
    immortals = []
    for b in range(2, BHI + 1):
        for d in range(1, min(b, DHI + 1)):
            if b < d + 1:
                continue
            if b + 2 * d <= 7:
                g = subst(subst(gap, 1, C(b)), 2, C(d))
                orc = Oracle(Dom(m_bound=C(b + 2 * d + 7)))
                ok(orc.ge(g, C(0)),
                   "D3: immortal (%d,%d) gap < 0 somewhere"
                   % (b, d))
                CHECKS[0] += 1
                immortals.append((b, d))
    ok(len(immortals) == 5, "D3: immortal pair count != 5")
    CHECKS[0] += 1
    # windowed: exact death points (finite sweep of the proved
    # identity over every wedge (b,d) with m0 <= 110,
    # disclosed)
    windows = {}
    n_empty = 0
    for b in range(2, 104):
        for d in range(1, 52):
            if b < d + 1 or b + 2 * d > 103:
                continue
            if b + 2 * d <= 7:
                windows[(b, d)] = "immortal"
                continue
            mstar = _death_star(b, d)
            incf = lambda mm: (6 + 2 * b + 4 * d) * mm - (
                (d + 1) * (4 * b + 2 * d + 12))
            ok(incf(mstar) <= 20 * mstar,
               "D3: (%d,%d) gap(m*) < 0" % (b, d))
            CHECKS[0] += 1
            ok(incf(mstar + 1) > 20 * (mstar + 1),
               "D3: (%d,%d) gap(m*+1) >= 0" % (b, d))
            CHECKS[0] += 1
            windows[(b, d)] = mstar
            if mstar < b + 2 * d + 7:
                n_empty += 1
    n_win_sweep = sum(1 for v in windows.values()
                      if v != "immortal")
    note("D3: cap algebra proved: 20m-inc == 2[(7-b-2d)m + "
         "(d+1)(2b+d+6)] -- SEMI-FACTORED (the intercept "
         "factors into linear forms, the bracket does not: at "
         "b=7-2d the intercept is (d+1)(20-3d), nonzero (34 at d=1), so "
         "7-b-2d does not divide it; between the fully "
         "factored 67/30/18-ray caps and the fully irreducible "
         "15-ray cap); immortality of all 5 wedge pairs "
         "b+2d <= 7 proved universal in m (per-pair oracle "
         "PLUS the one-line positive-monomial intercept "
         "algebra); exact death points m* = floor(Q/D) "
         "verified for all %d windowed wedge pairs with "
         "m0 <= 110, of which %d have an EMPTY window "
         "(m* < m0, invisible; finite sweep of the proved "
         "identity, disclosed)" % (n_win_sweep, n_empty))
    return windows


def part_D3b():
    """D3b: window classification algebra (universal).

    With D = b+2d-7 > 0, Q = (d+1)(2b+d+6), m0 = b+2d+7:
      visible iff m <= Q/D = m0 + G/D with
      G = Q - m0*D = -b^2-2bd+2b-3d^2+7d+55,
    so the window is [m0, m0+floor(G/D)] (nonempty iff
    G >= 0) and is a SINGLETON iff 0 <= G < D.
    (i)  G strictly decreasing in b: G(b+1,d)-G(b,d) =
         -2b-2d+1 < 0 on b,d >= 1;
    (ii) G strictly decreasing in d on the wedge b >= 2:
         G(b,d+1)-G(b,d) = -6d+4-2b < 0 on d >= 1, b >= 2;
    (iii) b >= 8: G(8,d) = -3d^2-9d+7 < 0 on d >= 1, so ALL
         windows empty (by (i));
    (iv) b in {2..7}, d in [1,b-1] (the wedge): exact tables
         give exactly 7 windowed pairs (D > 0, G >= 0):
         (4,2) len 34, (4,3) len 6, (5,2) len 12, (5,3) len 2,
         (6,1) len 24, (6,2) len 4, (7,1) len 6;
    (v)  NO one-point window exists (0 <= G < D fails for
         every windowed pair; the closest is (5,3) with
         G = 4 = D, window length exactly 2).
    So the on-lattice census footprint at m <= 110 is exactly
    the 12 published rays (5 immortal + 7 windowed),
    0 singletons.
    """
    # identity Q - m0*D == G (symbolic)
    Qf = (Dv() + C(1)) * (Rv() * C(2) + Dv() + C(6))
    Gf = (C(-1) * mpow(Rv(), 2) - C(2) * Rv() * Dv()
          + C(2) * Rv() - C(3) * mpow(Dv(), 2)
          + C(7) * Dv() + C(55))
    ok(Qf - M0 * (Rv() + Dv() * C(2) - C(7)) == Gf,
       "D3b: Q - m0*D != G")
    CHECKS[0] += 1
    # (i) strict decrease in b (universal)
    diff_b = subst(Gf, 1, Rv() + C(1)) - Gf
    ok(diff_b == C(-2) * Rv() - C(2) * Dv() + C(1),
       "D3b: G(b+1,d)-G(b,d) != -2b-2d+1")
    neg = diff_b * C(-1)
    sh = subst(subst(neg, 1, C(1) + Rv()), 2, C(1) + Dv())
    ok(all(v > 0 for v in sh.c.values()),
       "D3b: G not strictly decreasing in b on b,d >= 1")
    CHECKS[0] += 1
    # (ii) strict decrease in d on the wedge b >= 2
    diff_d = subst(Gf, 2, Dv() + C(1)) - Gf
    ok(diff_d == C(-6) * Dv() - C(2) * Rv() + C(4),
       "D3b: G(b,d+1)-G(b,d) != -6d-2b+4")
    neg2 = diff_d * C(-1)
    sh2 = subst(subst(neg2, 1, C(2) + Rv()), 2, C(1) + Dv())
    ok(all(v > 0 for v in sh2.c.values()),
       "D3b: G not strictly decreasing in d on d>=1, b>=2")
    CHECKS[0] += 1
    # (iii) the b >= 8 corner
    g8 = subst(Gf, 1, C(8))
    ok(g8 == C(-3) * mpow(Dv(), 2) - C(9) * Dv() + C(7),
       "D3b: G(8,d) != -3d^2-9d+7")
    sh3 = subst((g8 - C(1)) * C(-1), 2, C(1) + Dv())
    ok(all(v > 0 for v in sh3.c.values()),
       "D3b: G(8,d) not < 0 on d >= 1")
    CHECKS[0] += 1
    # (iv)+(v) exact tables for b in {2..7}, wedge d in [1,b-1]
    windowed = []
    for b in range(2, 8):
        for d in range(1, b):
            G = _Qpoly(b, d) - (b + 2 * d + 7) * _Dden(b, d)
            ok(G == (-b * b - 2 * b * d + 2 * b - 3 * d * d
                     + 7 * d + 55),
               "D3b: table G mismatch at (%d,%d)" % (b, d))
            CHECKS[0] += 1
            if _Dden(b, d) > 0 and G >= 0:
                windowed.append((b, d, G, _Dden(b, d)))
    ok(windowed == [(4, 2, 33, 1), (4, 3, 17, 3), (5, 2, 22, 2),
                    (5, 3, 4, 4), (6, 1, 23, 1), (6, 2, 9, 3),
                    (7, 1, 10, 2)],
       "D3b: windowed table != the exact 7 pairs: %s"
       % (windowed,))
    CHECKS[0] += 1
    for (b, d, G, D) in windowed:
        ok(not (0 <= G < D),
           "D3b: one-point window at (%d,%d)" % (b, d))
        CHECKS[0] += 1
    note("D3b: window classification PROVED universal: window "
         "= [m0, m0+floor(G/D)] with G = -b^2-2bd+2b-3d^2+7d+55, "
         "nonempty iff G >= 0, singleton iff 0 <= G < D; G "
         "strictly decreasing in b and (on the wedge) in d; "
         "G(8,d) = -3d^2-9d+7 < 0 kills b >= 8; the exact "
         "b in {2..7} wedge tables give exactly 7 windowed "
         "pairs ((4,2) len 34, (4,3) len 6, (5,2) len 12, "
         "(5,3) len 2, (6,1) len 24, (6,2) len 4, (7,1) len 6) "
         "and NO one-point window (closest: (5,3) with G = 4 "
         "= D, length exactly 2) -- so the on-lattice census "
         "footprint at m <= 110 is exactly the 12 published "
         "rays (5 immortal + 7 windowed), 0 singletons")


def part_D4():
    """D4: composition margins: m0 minus every lemma's
    worst-corner bound is a nonnegative polynomial on the
    wedge b >= d+1 >= 2 (L7 tight 0, L6 margin 1, L5 margin
    d)."""
    def _nonneg(p):
        q = subst(p, 1, C(2) + Rv())   # wedge b >= d+1 >= 2
        q = subst(q, 2, C(1) + Dv())
        return all(v >= 0 for v in q.c.values())
    margins = {
        "L1": M0 - C(4),
        "L2@t=b-1": M0 - (Rv() + C(3)),
        "L3": M0 - (Rv() + C(5)),
        "L4@t=d-1": M0 - (Rv() + Dv() + C(6)),
        "L5": M0 - (Rv() + Dv() + C(7)),
        "L6@t=d-2": M0 - (Rv() + Dv() * C(2) + C(6)),
        "L7": M0 - (Rv() + Dv() * C(2) + C(7)),
    }
    for k, v in margins.items():
        ok(_nonneg(v), "D4: margin %s negative on the wedge" % k)
        CHECKS[0] += 1
    ok(margins["L7"] == C(0), "D4: L7 margin != 0 (tight)")
    CHECKS[0] += 1
    ok(margins["L6@t=d-2"] == C(1),
       "D4: L6 margin != 1")
    CHECKS[0] += 1
    ok(margins["L5"] == Dv(),
       "D4: L5 margin != d")
    CHECKS[0] += 1
    note("D4: composition margins proved: m0 = b+2d+7 covers "
         "every lemma's worst-corner domain (L2 @t=b-1, L4 "
         "@t=d-1, L6 @t=d-2, L7 @m0), the L7 margin "
         "exactly 0 (tight), L6 margin 1, L5 margin d; the "
         "composition argument is in README")


def _norm_conc(st):
    return sum(x * x for lo, hi in st for x in range(lo, hi + 1))


def _F(b, d, m):
    return ((-1 - b, -1 - b), (-d, 1 - d),
            (3, m - b - 2 * d - 4), (m - b - 2 * d - 2, 4 * m))


def _INC(b, d, m):
    return ((6 + 2 * b + 4 * d) * m
            - (d + 1) * (4 * b + 2 * d + 12))


def _m0(b, d):
    return b + 2 * d + 7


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
        st = push(st, 1, 2)
        if st is None:
            return False, steps, total, st
    st = push(st, 2, 2)
    if st is None:
        return False, steps, total, st
    for _t in range(d):
        st = push(st, 2, 3)
        if st is None:
            return False, steps, total, st
    return True, steps, total, st


def part_R1():
    """R1: concrete replay grid with the published sym_apply
    (wedge pairs only)."""
    n_pts = 0
    bad = 0
    for b in range(2, BHI + 1):
        for d in range(1, min(b, DHI + 1)):
            if b < d + 1:
                continue
            m0v = _m0(b, d)
            for m in list(range(m0v, m0v + 31)) + [200, 500,
                                                  1000]:
                comp, steps, total, st = replay(b, d, m)
                n_pts += 1
                pred_steps = ([2 * m] + [2 * m] * b
                             + [2 * m - 2 * b - 4]
                             + [2 * m - 2 * b - 4] * d
                             + [2 * m - 2 * b - 2 * d - 8]
                             * (d + 1))
                if (not comp or st != _F(b, d, m)
                        or total != _INC(b, d, m)
                        or steps != pred_steps
                        or not valid_state(st)
                        or _norm_conc(st) - _norm_conc(W_blocks(m))
                        != total):
                    bad += 1
    ok(bad == 0, "R1: %d replay mismatches" % bad)
    CHECKS[0] += 1
    # edge replay: m0-1 completes to the 3-block state (E1);
    # m0-2 completes to the regime-exit state X (E1b, NO
    # stall).
    n_edge = 0
    n_exit = 0
    for b in range(2, BHI + 1):
        for d in range(1, min(b, DHI + 1)):
            if b < d + 1:
                continue
            m = _m0(b, d) - 1
            comp, steps, total, st = replay(b, d, m)
            tgt = ((-1 - b, -1 - b), (-d, 1 - d), (4, 4 * m))
            if (not comp or st != tgt
                    or steps[-1] != 2 * d + 4):
                bad += 1
            n_edge += 1
            m = _m0(b, d) - 2
            comp2, steps2, _total2, st2 = replay(b, d, m)
            tgt2 = ((-1 - b, -1 - b), (-d, 1 - d),
                    (4, 4 * m - 1), (4 * m + 1, 4 * m + 1))
            if (not comp2 or st2 != tgt2
                    or steps2[-1] != 8 * m + 2 * d - 2):
                bad += 1
            n_exit += 1
    ok(bad == 0, "R1b: %d edge/exit mismatches" % bad)
    CHECKS[0] += 1
    ok(n_exit == n_edge,
       "R1b: exit count != edge count (m0-2 must always "
       "complete)")
    CHECKS[0] += 1
    note("R1: replay grid %d points (wedge b in [2,12], d in "
         "[1,min(b-1,11)], m in [m0,m0+30] u {200,500,1000}): "
         "0 mismatches (completion, state, per-step incs, "
         "total, norm telescope); R1b: %d edge points (m0-1 "
         "completes to the 3-block state, last inc 2d+4) and "
         "%d exit points (m0-2 completes to the regime-exit "
         "state X, last inc 8m+2d-2, NO stall)"
         % (n_pts, n_edge, n_exit))
    return {"points": n_pts, "edge_points": n_edge,
            "exit_points": n_exit, "bad": bad}


def part_R2():
    """R2: census biconditional for m in [1,110] (published
    bfs), over EVERY wedge (b,d) whose schema state can exist
    in the window (m0(b,d) <= 110, i.e. b+2d <= 103):
    membership <=> inc <= 20m."""
    CEN = {}
    for m in range(1, MHI + 1):
        seen, _par = bfs(m, 20 * m)
        CEN[m] = seen
    n_pts = 0
    n_vis = 0
    bad = 0
    visible_pairs = set()
    for b in range(2, 104):
        for d in range(1, 52):
            if b < d + 1 or b + 2 * d > 103:
                continue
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
    ok(len(visible_pairs) == 12,
       "R2: visible pair count != 12 (5 immortal + 7 windowed "
       "rays expected), got %d" % len(visible_pairs))
    CHECKS[0] += 1
    note("R2: census biconditional verified on %d points (every "
         "wedge (b,d) with m0 <= 110, m in [m0,110]): membership "
         "<=> inc <= 20m, BFS inc == closed form, %d visible "
         "states over exactly %d visible (b,d) pairs (the 12 "
         "published rays: 5 immortal + 7 windowed, matching "
         "D3b), 0 mismatches"
         % (n_pts, n_vis, len(visible_pairs)))
    return {"points": n_pts, "visible": n_vis,
            "visible_pairs": len(visible_pairs), "bad": bad,
            "_pairs": visible_pairs}


def part_R3(r2pairs):
    """R3: tie-in with the published b4-log.json: the
    template's 16 canon groups decompose as exactly 12
    on-lattice rays (c = f, wedge b >= d+1) + 4 OFF-LATTICE
    singletons (c != f); every ray's mlo == m0(b,d) (the
    census edge law, structural via E2), inc == closed form,
    mhi == predicted, rays contiguous; the 4 singletons are
    recorded as off-lattice (out of scope, R4)."""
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

    target = ((0, 0), (0, 1), (1, 1), (1, 2), (2, 2), (2, 3))
    mem = [g for g in data["groups"]
           if tuple(p for p, _c in collapse(g["canon"])) == target]
    ok(len(mem) == 16,
       "R3: template groups != 16, got %d" % len(mem))
    CHECKS[0] += 1
    got = set()
    offlattice = []
    n_kinds = {}
    for g in mem:
        cnts = tuple(c for _p, c in collapse(g["canon"]))
        ok(cnts[0] == 1 and cnts[2] == 1 and cnts[4] == 1,
           "R3: unexpected fixed counts %s" % (cnts,))
        CHECKS[0] += 1
        b, c, d2, f = cnts[1], cnts[3], cnts[4], cnts[5]
        n_kinds[g["kind"]] = n_kinds.get(g["kind"], 0) + 1
        if c != f:
            offlattice.append((b, c, f, g["mlo"], g["kind"]))
            continue
        d = c
        ok(b >= d + 1,
           "R3: census wedge b >= d+1 violated at (%d,%d)"
           % (b, d))
        CHECKS[0] += 1
        got.add((b, d))
        # census edge law: mlo == m0 (structural via E2)
        ok(g["mlo"] == _m0(b, d),
           "R3: mlo != m0 at (b,d)=(%d,%d)" % (b, d))
        CHECKS[0] += 1
        # mhi: immortal -> 110 (window end); windowed -> death
        if b + 2 * d <= 7:
            want_hi = MHI
        else:
            want_hi = min(_death_star(b, d), MHI)
        ok(g["mhi"] == want_hi,
           "R3: mhi != predicted at (b,d)=(%d,%d): %d vs %d"
           % (b, d, g["mhi"], want_hi))
        CHECKS[0] += 1
        # inc == closed form (rays carry [slope, intercept])
        want_inc = [6 + 2 * b + 4 * d,
                    -(d + 1) * (4 * b + 2 * d + 12)]
        ok(g["inc"] == want_inc,
           "R3: inc coefficients mismatch at (b,d)=(%d,%d)"
           % (b, d))
        CHECKS[0] += 1
        # contiguity: n == mhi-mlo+1
        ok(g["n"] == g["mhi"] - g["mlo"] + 1,
           "R3: ray not contiguous at (b,d)=(%d,%d)" % (b, d))
        CHECKS[0] += 1
    ok(got == r2pairs,
       "R3: visible-pair set mismatch: log-only %s census-only "
       "%s" % (sorted(got - r2pairs),
               sorted(r2pairs - got)))
    CHECKS[0] += 1
    ok(len(offlattice) == 4
       and all(k == "singleton" for (_b, _c, _f, _m, k)
               in offlattice),
       "R3: off-lattice groups != 4 singletons: %s"
       % (offlattice,))
    CHECKS[0] += 1
    n_imm = sum(1 for (b, d) in got if b + 2 * d <= 7)
    n_win = len(got) - n_imm
    note("R3: tie-in with the published b4-log verified: the "
         "template's 16 canon groups decompose as exactly 12 "
         "on-lattice rays (c = f, wedge; immortal %d + "
         "windowed %d) + 4 OFF-LATTICE singletons (c != f: "
         "%s); every ray's mlo == b+2d+7 (census edge law, now "
         "structural, 12/12), inc == closed form, mhi == "
         "predicted, rays contiguous, visible set == R2's "
         "pairs; the 4 singletons are outside the family "
         "(f < c regime, R4 disclosure)"
         % (n_imm, n_win, offlattice))
    return {"groups": len(mem), "kinds": n_kinds,
            "immortal": n_imm, "windowed": n_win,
            "offlattice_singletons": len(offlattice)}


def part_R4():
    """R4: off-lattice disclosure probe (FINITE, disclosed as
    computation, no universal claim).  For (b,c,f) in a small
    box with NOT(c = f AND b >= c+1) the grammar leaves the
    lemma chain: c > b-1 fires the (1,2)-loop merge at t = b-1
    mid-loop (a different regime); c = f but b <= c is
    off-wedge (F invalid there by W2); f > c fires the (2,3)
    merge at t = c-1 mid-loop; f < c stops the (2,3) loop
    before its merge point (a 5-block state, or a degenerate
    state at small m -- the 4 published singletons live here).
    Recorded, out of scope."""
    def replay3(b, c, f, m):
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
        st = push(st, 2, 2)
        for _t in range(f):
            st = push(st, 2, 3)
        return st, total

    n_probed = 0
    n_stall = 0
    n_other = 0
    n_family = 0
    for b in range(1, 5):
        for c in range(1, 5):
            for f in range(1, 5):
                if c == f and b >= c + 1:
                    continue          # the family itself
                m = max(b + 2 * c + 7, b + 2 * f + 7, 40)
                st, _tot = replay3(b, c, f, m)
                n_probed += 1
                if st is None:
                    n_stall += 1
                elif st == _F(b, c, m):
                    n_family += 1
                else:
                    n_other += 1
    ok(n_family == 0,
       "R4: off-lattice grammar reached the family state F")
    CHECKS[0] += 1
    note("R4: off-lattice probe (FINITE, disclosed): %d "
         "grammars (b,c,f) in [1,4]^3 with NOT(c=f and "
         "b>=c+1) probed at large m: %d stalled, %d completed "
         "to a state OUTSIDE the family regime, 0 reached the "
         "family state F (the (1,2) merge fires at t=b-1 "
         "regardless of c; the (2,3) merge needs f = c; "
         "out of scope, as in B4T15/B4T30)"
         % (n_probed, n_stall, n_other))
    return {"probed": n_probed, "stalled": n_stall,
            "other_regime": n_other, "family": n_family}


def main():
    print("=== L3 B4T12: 12-ray template universal proof ===")
    lemma_L1()
    lemma_L2()
    lemma_L3()
    lemma_L4()
    lemma_L5()
    lemma_L6()
    lemma_L7()
    lemma_W1()
    lemma_W2()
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
        "theorem": ("B4T12 universal: T(b,d)=(0,0),(0,1)^b,"
                    "(1,1),(1,2)^d,(2,2),(2,3)^d completes on "
                    "m>=b+2d+7 (wedge b>=d+1) reaching F(b,d,m); "
                    "inc closed form; immortal iff b+2d<=7 (5 "
                    "pairs); windowed death floor(Q/D)+1; "
                    "exactly 7 windowed pairs and NO one-point "
                    "window (closest (5,3): G=4=D, length 2); "
                    "on-lattice footprint = the 12 published "
                    "rays, 0 singletons (the template's 4 "
                    "singletons are OFF-LATTICE c!=f, out of "
                    "scope)"),
        "checks": CHECKS[0],
        "lemmas": LEMMA_LOG,
        "immortal_pairs": 5,
        "r1": r1,
        "r2": r2,
        "r3": r3,
        "r4": r4,
        "epistemic": (
            "Universal: L1-L7/W1/W2/E1/E1b/E2 single-step "
            "lemmas (MP ring, corner oracle; the (1,2)-loop "
            "no-merge via the Dom r_minus_s link, the (2,3)"
            "-loop no-merge via the NEW d_minus_s link "
            "(DomWD) -- the first loop-relative no-merge "
            "link; the final merge is a tight identity), "
            "D1-D4 exact polynomial identities, D3b integer "
            "algebra, per-pair oracle immortality proofs (5 "
            "pairs, each universal in m) plus the one-line "
            "universal positive-monomial intercept argument, "
            "composition argument in README.  Finite "
            "(disclosed): death sweep over all wedge (b,d) "
            "with m0 <= 110, R1 replay grid, R1b edge/exit "
            "points, R2 census biconditional m in [1,110] "
            "(the '<=' direction uses the bfs "
            "budget-completeness semantics), R3 tie-in with "
            "the published census (12 on-lattice rays; the 4 "
            "off-lattice singletons disclosed), R4 "
            "off-lattice probe.  Scope: the c = f wedge "
            "family (the census lattice relation as the "
            "family definition, K2335 precedent); off-lattice "
            "grammars degenerate (R4 finite probe, "
            "disclosed, out of scope).  11x11 empty board: "
            "UNKNOWN; verdicts not consumed; check.py/"
            "build.py not run (no repo checkout, fast-lane "
            "convention)."),
    }
    outpath = os.path.normpath(os.path.join(
        KIT, "../output/b4t12_output.json"))
    with open(outpath, "w") as f:
        json.dump(out, f, indent=1, sort_keys=True)
    print("checks:", CHECKS[0])
    print("B4T12PROOF_OK")


if __name__ == "__main__":
    main()
