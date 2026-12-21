#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""L3 B4T7: universal proof for the 7-ray template family
T(b,d) = (0,0),(0,1)^b,(1,1),(1,2)^d,(2,2),(2,3)^d,(2,2),(2,3)^d
(b >= d+1 >= 2, d >= 1 -- the WEDGE).

All three variable run counts ((1,2) and BOTH (2,3) loops) are
EQUAL: this is the census lattice relation of the template
(K2331 step 2: the 7 census RAYS all have c = d = f), here
taken as the DEFINITION of the family (K2335/K2338/K2339
precedent).  The wedge b >= d+1 is the no-merge link of the
(1,2) loop (the merge fires at t = b-1; the loop runs
t = 0..d-1) AND the block0/block1 gap of the final state
(b+1-d >= 2) -- so, as in B4T18 (K2336) and B4T12 (K2338),
the census wedge is STRUCTURAL (W2), not a finite disclosure.

The template is the B4T12 grammar (K2338, proved) plus a
SECOND (2,2),(2,3)^d loop; the first seven lemmas L1-L7 are
the same states as K2338's (re-proved here, self-contained),
and the new lemmas L8-L10 continue the chain:
  L8  F ->(2,2)-> P(0)      (the second (2,2) push)
  L9  P(t) ->(2,3)-> P(t+1) (the second (2,3) loop; the
      d_minus_s link d >= t+2 used for the SECOND time in
      the series -- the first template with the loop-relative
      no-merge link in TWO loops)
  L10 P(d-1) ->(2,3)-> G    (the final tight merge)

The template's 7 published census groups are ALL on-lattice
rays (c = d = f, wedge); there are NO off-lattice singleton
groups for this template (contrast K2338's 4 off-lattice
singletons; same perfect-match grade as K2339).

Setting (identical to the published census protocol): W(m) =
((0, m-1), (m+1, 4m)) in relative coordinates A=0, block
exchange push (i,j): x = w[i][0] -> x-1 paired with y =
w[j][1] -> y+1, per-step inc = 2(y-x)+2, census cap = 20m,
skip when x == y or x == y+2.  This is the seventh-largest
fitted family template of the K2331 4-block leftover
decomposition (7 of the 226 clean affine m-rays; the K2331
step-5 domain law m >= 9+b+3d).

THEOREM B4T7 (machine-checked below; universal claims via the
single-step lemmas L1-L10 + the edge lemmas E1/E1b/E2 + the
composition argument in README.md; finite claims disclosed):

C  (completion + state)  For every b >= d+1 >= 2 and every
   m >= m0(b,d) = b+3d+9 the grammar T(b,d) completes on W(m)
   (no push skipped) and reaches exactly
     G(b,d,m) = ((-1-b,-1-b), (-d,2-d), (4,m-b-3d-5),
                 (m-b-3d-3,4m)).
   For m = m0-1 = b+3d+8 the grammar still completes but the
   last (2,3) push annihilates block 3 (E1): the reached state
   is the 3-block state ((-1-b,-1-b),(-d,2-d),(5,4m)) with
   last inc 2d+4.  For m = m0-2 = b+3d+7 the grammar still
   completes (NO stall) and EXITS the family regime (E1b):
   two cases converge to
     Y(b,d,m) = ((-1-b,-1-b),(-d,1-d),(3-d,3-d),(5,4m)),
   reached at the second (2,2) push when d = 1 (block 2 of F
   degenerates to (3,4), the push empties it) and at the
   t = d-2 push of the second (2,3) loop when d >= 2 (block 3
   of P(d-2) degenerates to the singleton (4,4)); the final
   push then merges the singleton (2-d,2-d) into block 1
   TIGHTLY (2-d = (1-d)+1, an identity) and reaches
     X(b,d,m) = ((-1-b,-1-b),(-d,2-d),(5,4m-1),(4m+1,4m+1))
   with last inc 8m+2d-4 (the same exit shape as K2338's X).
   G(b,d,m) is a valid block state iff m >= b+3d+9 (E2: block
   2 has hi-lo = m-b-3d-9) AND b >= d+1 (W2: the block0/block1
   gap b+1-d >= 2), so the census edge law mlo == m0 (K2331
   step 5, 7/7 rays) is structural.
I  (inc)  Total inc on completion (m >= m0):
     (2b+6d+8)m - 6bd - 6b - 6d^2 - 30d - 24.
   Per-step incs: seed (0,0): 2m; each (0,1) push: 2m; the
   (1,1) push: 2m-2b-4; each (1,2) push: 2m-2b-4 (independent
   of t); the first (2,2) push and every first-(2,3) push (d
   of them): 2m-2b-2d-8 (independent of t); the second (2,2)
   push and every second-(2,3) push (d of them):
   2m-2b-4d-12 (independent of t).  Every step inc >= 4.
V  (visibility)  inc is the state function norm(G)-norm(W) (D2),
   so G lies in census(20m) iff total inc <= 20m, and
     20m - inc = 2[(6-b-3d)m + 3(d+1)(b+d+4)]   (D3)
   gives the exact census window.  The cap algebra is FULLY
   FACTORED (the intercept 3(d+1)(b+d+4) factors into linear
   forms) -- the K2334/K2335/K2336 pattern, returning after
   the irreducible intercept of K2337/K2339 and the
   semi-factored bracket of K2338:
     b+3d <= 6 (2 wedge pairs (2,1),(3,1)): visible for ALL
               m >= m0 (IMMORTAL rays; slope 2(6-b-3d) >= 0
               and the intercept 6(d+1)(b+d+4) > 0, a one-line
               universal argument: every monomial of
               (d+1)(b+d+4) = bd+b+d^2+5d+4 is positive on
               b,d >= 1);
     b+3d >= 7: visible iff m <= Q/D with
               Q = 3(d+1)(b+d+4) and D = b+3d-6;
               death_m = floor(Q/D) + 1
               (the K2330 R5 death law, proved for this
               template; matches all 5 windowed census rays).
   Window classification (D3b, universal integer algebra):
   with G(b,d) = Q - m0*D = -b^2-3bd-6d^2+6d+66 the window is
   [m0, m0+floor(G/D)] (nonempty iff G >= 0) and is a
   SINGLETON iff 0 <= G < D.  G is strictly decreasing in b
   (increment -2b-3d-1 < 0) and in d (increment -3b-12d < 0);
   G(7,d) = -6d^2-15d+17 < 0 kills all b >= 7, the wedge
   corner G(d+1,d) = -10d^2+d+65 < 0 kills all d >= 3, and the
   exact tables for d in {1,2}, b in [2,6] give:
   * windowed pairs: exactly 5 -- (4,1) len 39, (5,1) len 14,
     (6,1) len 5, (3,2) len 10, (4,2) len 4 (all with
     m0 <= 110);
   * one-point windows: NONE (the closest is (4,2) with
     G = 14 = 3.5*D).
   So the census footprint at m <= 110 is exactly the 7
   published rays (2 immortal + 5 windowed), 0 singletons,
   0 off-lattice groups.

Machine checks in this file (variable slots of the MP ring:
(m, r, d, s) = (m, b, d, t)):
  L1  seed    W ->(0,0)-> B(0)      universal, m >= 4
  L2  b-loop  B(t) ->(0,1)-> B(t+1) universal, m >= t+4, t >= 0
  L3  mid1    B(b) ->(1,1)-> E(0)   universal, m >= b+5, b >= 1
  L4  d-loop  E(t) ->(1,2)-> E(t+1) universal, m >= b+t+6,
      0 <= t <= b-2 (no merge; the Dom r_minus_s link b >= t+2,
      as in B4T30 L4a / B4T18 L4 / K2338 L4)
  L5  mid2    E(d) ->(2,2)-> Q(0)   universal, m >= b+d+7,
      b >= d+1 (DomW wedge; the output Q(0) needs the
      block0/block1 gap b+1-d >= 2); inc 2m-2b-2d-8
  L6  c-loop  Q(t) ->(2,3)-> Q(t+1) universal, m >= b+d+t+8,
      d >= t+2 (the d_minus_s link, DomWD -- K2338 L6);
      inc 2m-2b-2d-8
  L7  merge   Q(d-1) ->(2,3)-> F    universal, m >= b+2d+7,
      b >= d+1 (DomW); the singleton (1-d,1-d) merges into
      block 1 (-d,-d) TIGHTLY; inc 2m-2b-2d-8
  L8  mid3    F ->(2,2)-> P(0)      universal, m >= b+2d+9,
      b >= d+1 (DomW); inc 2m-2b-4d-12 (NEW: the second (2,2)
      push; the 5-block state P(0))
  L9  f2-loop P(t) ->(2,3)-> P(t+1) universal, m >= b+2d+t+10,
      d >= t+2 (the d_minus_s link, DomWD -- the SECOND use
      of the loop-relative no-merge link, the first template
      with it in TWO loops); inc 2m-2b-4d-12 (t-independent)
  L10 merge2  P(d-1) ->(2,3)-> G     universal, m >= b+3d+9
      = m0 (TIGHT), b >= d+1 (DomW); the singleton (3-d,3-d)
      merges into block 1 (-d,1-d) with the TIGHT adjacency
      identity 2-d = (1-d)+1; inc 2m-2b-4d-12
  W1  wedge validity of G (DomW oracle)
  W2  off-wedge invalidity: d >= b  =>  the block0/block1 gap
      b+1-d <= 1 < 2 for ALL m (m-free) -- the census wedge is
      structural (as in B4T18/K2338)
  E1  edge m = b+3d+8 = m0-1: the last (2,3) push (acting on
      P(d-1)) completes (no skip) but annihilates block 3 (the
      singleton (4,4): the remainder [4,3] is empty); the
      reached state is the 3-block state
      ((-1-b,-1-b),(-d,2-d),(5,4m)) with last inc 2d+4
  E1b edge m = b+3d+7 = m0-2: NO stall; the grammar EXITS the
      family regime.  Two cases converge to
      Y = ((-1-b,-1-b),(-d,1-d),(3-d,3-d),(5,4m)):
      d = 1: the second (2,2) push degenerates (block 2 of F
             is (3,4) at m = b+10; the push empties it; the
             singleton (5,5) merges into block 3 (6,4m));
      d >= 2: L8 (margin d-2 >= 0, tight at d=2) and the L9
             pushes t = 0..d-3 (margin d-t-3 >= 0, tight at
             t = d-3) are inside their domains; the push at
             t = d-2 degenerates (block 3 of P(d-2) is the
             singleton (4,4), the remainder empties) giving Y;
      then the final (2,3) push on Y merges the singleton
      (3-d,3-d) into block 1 TIGHTLY and reaches
      X = ((-1-b,-1-b),(-d,2-d),(5,4m-1),(4m+1,4m+1)) with
      last inc 8m+2d-4 (universal in m on m >= 2; the same
      exit shape as K2338's E1b X).  Margins: L8 tight at d=2,
      L9 tight at t=d-3, and the d=1 case is exactly the L8
      margin -1 (the degeneration point).
  E2  G(b,d,m) block 2 has hi-lo = m-b-3d-9 (identity), so G
      is a valid state iff m >= b+3d+9 = m0 (given the wedge);
      G valid on the whole global domain (oracle)
  D1  inc telescope (exact polynomial identity, Faulhaber)
  D2  norm identity norm(G) - norm(W) == closed form
  D3  cap algebra 20m - inc == 2[(6-b-3d)m + 3(d+1)(b+d+4)];
      FULLY FACTORED intercept (the K2334/35/36 pattern);
      per-(b,d) oracle proofs of immortality for both 2 wedge
      pairs b+3d <= 6 (each universal in m) PLUS the one-line
      universal algebra (positive-monomial intercept); exact
      death points for all windowed wedge pairs with
      m0 <= 110 (finite sweep of the proved identity,
      disclosed)
  D3b window classification algebra (universal): the G-quadratic
      identity Q - m0*D == G, strict decrease in b and in d,
      the b >= 7 corner, the wedge corner d >= 3, the exact
      d in {1,2} tables, the 5 windowed pairs, and the
      NON-existence of one-point windows (closest: (4,2),
      G = 14 = 3.5*D)
  D4  composition margins: m0 minus every lemma's worst-corner
      bound is a nonnegative polynomial on the wedge
      (L10 tight 0, L9 margin 1, L8 margin d)
  R1  concrete replay grid (b,d) on the wedge b in [2,12],
      d in [1,min(b-1,11)], m in [m0, m0+30] u {200,500,1000}
      with the PUBLISHED q20_extract.sym_apply: completion,
      final state, per-step incs, total inc, norm telescope
      (0 mismatches); R1b edge m0-1 (3-block state, last inc
      2d+4) and m0-2 (regime-exit state X, last inc 8m+2d-4,
      completes -- NO stall) on the whole grid
  R2  census biconditional for m in [1,110], every WEDGE (b,d)
      with m0(b,d) <= 110 (b+3d <= 101): membership <=> inc <=
      20m and BFS inc == closed form (published q20 bfs; the
      "<=" direction uses the bfs budget-completeness
      semantics disclosed in README)
  R3  tie-in with the published b4-log.json: the template's 7
      canon groups are ALL on-lattice rays (c = d = f, wedge);
      every ray's mlo == m0(b,d) (the census edge law, now
      structural), inc == closed form, mhi == predicted
      (immortal 110 / windowed death-1), rays contiguous, and
      the visible set == R2's visible pairs; 0 off-lattice
      groups (a perfect match, as in K2339)
  R4  off-lattice disclosure probe (finite, disclosed): for
      (b,c,d,f) in a small box with NOT(c = d = f AND b >= d+1)
      the grammar leaves the lemma chain (stall, or a state
      outside the family regime); recorded, out of scope

Output: prints notes, writes output/b4t7_output.json, final
line B4T7PROOF_OK.  Deterministic; run twice, byte-identical.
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

BHI = 12   # b sweep bound (census footprint: b <= 6)
DHI = 11   # d sweep bound (census footprint: d <= 2)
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
# P(t) = ((-1-b,-1-b),(-d,1-d),(2-t,2-t),(4,m-b-2d-5-t),
#         (m-b-2d-3-t,4m))   [5 blocks]  (the second-loop state)
P_FORM = ((C(-1) - Rv(), C(-1) - Rv()),
          (C(0) - Dv(), C(1) - Dv()),
          (C(2) - Sv(), C(2) - Sv()),
          (C(4), Mv() - C(5) - Rv() - Dv() * C(2) - Sv()),
          (Mv() - C(3) - Rv() - Dv() * C(2) - Sv(), Mv() * C(4)))
# G(b,d) = ((-1-b,-1-b),(-d,2-d),(4,m-b-3d-5),(m-b-3d-3,4m))
G_FORM = ((C(-1) - Rv(), C(-1) - Rv()),
          (C(0) - Dv(), C(2) - Dv()),
          (C(4), Mv() - C(5) - Rv() - Dv() * C(3)),
          (Mv() - C(3) - Rv() - Dv() * C(3), Mv() * C(4)))
# inc closed form: (2b+6d+8)m - 6bd - 6b - 6d^2 - 30d - 24
INC_FORM = (Mv() * (Rv() * C(2) + Dv() * C(6) + C(8))
            - Rv() * Dv() * C(6) - Rv() * C(6)
            - mpow(Dv(), 2) * C(6) - Dv() * C(30) - C(24))
# global domain: m >= m0 = b+3d+9, b >= d+1 (wedge), d >= 1
M0 = Rv() + Dv() * C(3) + C(9)


class DomW(Dom):
    """Wedge domain: m >= B, b >= d+1, d >= dlo.  Plan:
    r := d+1+R' (R' a fresh nonneg dummy in slot 1), then
    d := dlo+D'.  As in B4T18/K2338; the published Dom blob is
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
    d := s+2+D' (the d_minus_s link, K2338 L6), then
    s := slo+S'."""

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
    B4T18/K2338."""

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
    r_minus_s plan as in B4T30 L4a / B4T18 L4 / K2338 L4).
    The wedge d <= b-1 makes the loop's worst corner t = d-1
    satisfy the link."""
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
    b+1-d >= 2); inc = 2m-2b-2d-8.  (K2338 L5.)"""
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
        "note": "first (2,2) push; the 5-block state Q(0) needs "
                "the wedge (block0/block1 gap b+1-d >= 2)"}
    note("L5: mid2 E(d) ->(2,2)-> Q(0) proved on m>=b+d+7, "
         "wedge (inc 2m-2b-2d-8; 5-block state)")


def lemma_L6():
    """c-loop: Q(t) ->(2,3)-> Q(t+1) on m >= b+d+t+8, b >= d+1,
    d >= t+2, t >= 0; inc = 2m-2b-2d-8 (independent of t).
    The wandering singleton (1-t,1-t) does NOT merge into
    block 1 (-d,-d) on this domain (merge would need
    t >= d-1, excluded by d >= t+2); the d_minus_s link
    (DomWD) as in K2338 L6."""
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
        "note": "no merge (needs t >= d-1, excluded by the "
                "d_minus_s link d >= t+2)"}
    note("L6: c-loop Q(t) ->(2,3)-> Q(t+1) proved on "
         "m>=b+d+t+8, d>=t+2 (inc 2m-2b-2d-8; no merge via the "
         "d_minus_s link)")


def lemma_L7():
    """Merge: Q(d-1) ->(2,3)-> F on m >= b+2d+7, b >= d+1
    (DomW); inc = 2m-2b-2d-8.  The singleton (1-d,1-d) merges
    into block 1 (-d,-d) with the TIGHT adjacency identity
    1-d <= -d+1.  (K2338 L7.)"""
    dom = DomW(m_bound=Rv() + Dv() * C(2) + C(7), dlo=1)
    orc = Oracle(dom)
    src = subst_state(Q_FORM, 3, Dv() - C(1))      # t := d-1
    check_valid(src, orc, "L7/src")
    inc, st = _push_ok(src, 2, 3, orc, "L7")
    ok(inc == Mv() * C(2) - Rv() * C(2) - Dv() * C(2) - C(8),
       "L7: merge push inc != 2m-2b-2d-8")
    ok(st == F_FORM, "L7: reached %s want %s" % (st, F_FORM))
    LEMMA_LOG["L7"] = {
        "domain": "m >= b+2d+7, b >= d+1, d >= 1",
        "step": "(2,3)", "maps": "Q(d-1) -> F",
        "inc": "2m-2b-2d-8",
        "note": "the singleton (1-d,1-d) merges into block 1 "
                "(-d,-d) with the TIGHT identity 1-d <= -d+1"}
    note("L7: merge Q(d-1) ->(2,3)-> F proved on m>=b+2d+7, "
         "wedge (inc 2m-2b-2d-8; tight merge)")


def lemma_L8():
    """mid3 (NEW): F ->(2,2)-> P(0) on m >= b+2d+9, b >= d+1
    (DomW wedge); inc = 2m-2b-4d-12.  The second (2,2) push:
    x = 3 -> 2 (the new singleton (2,2), separated from
    block 1 (-d,1-d) by exactly the wedge at d = 1), y =
    m-b-2d-4 -> m-b-2d-3 (extends block 3 down TIGHTLY:
    block 3 lo = m-b-2d-3 = hi(block2 remainder)+2, an
    identity); block 2 shrinks to [4, m-b-2d-5]."""
    dom = DomW(m_bound=Rv() + Dv() * C(2) + C(9), dlo=1)
    orc = Oracle(dom)
    check_valid(F_FORM, orc, "L8/src")
    inc, st = _push_ok(F_FORM, 2, 2, orc, "L8")
    ok(inc == Mv() * C(2) - Rv() * C(2) - Dv() * C(4) - C(12),
       "L8: (2,2) push inc != 2m-2b-4d-12")
    tgt = subst_state(P_FORM, 3, C(0))
    ok(st == tgt, "L8: reached %s want %s" % (st, tgt))
    LEMMA_LOG["L8"] = {
        "domain": "m >= b+2d+9, b >= d+1, d >= 1 (wedge)",
        "step": "(2,2)", "maps": "F -> P(0)",
        "inc": "2m-2b-4d-12",
        "note": "the SECOND (2,2) push; the 5-block state P(0); "
                "block3/4 adjacency is a tight identity"}
    note("L8: mid3 F ->(2,2)-> P(0) proved on m>=b+2d+9, wedge "
         "(inc 2m-2b-4d-12; the second (2,2) push, 5-block "
         "state)")


def lemma_L9():
    """f2-loop (NEW): P(t) ->(2,3)-> P(t+1) on m >= b+2d+t+10,
    b >= d+1, d >= t+2, t >= 0; inc = 2m-2b-4d-12 (independent
    of t).  The wandering singleton (2-t,2-t) does NOT merge
    into block 1 (-d,1-d) on this domain (merge would need
    t >= d-1, excluded by d >= t+2 AND by the output
    validity); the d >= s+2 link (DomWD) is used for the
    SECOND time in the series -- the first template whose
    loop-relative no-merge link guards TWO loops."""
    dom = DomWD(m_bound=Rv() + Dv() * C(2) + Sv() + C(10),
                dlo=1, slo=0)
    orc = Oracle(dom)
    check_valid(P_FORM, orc, "L9/src")
    inc, st = _push_ok(P_FORM, 2, 3, orc, "L9")
    ok(inc == Mv() * C(2) - Rv() * C(2) - Dv() * C(4) - C(12),
       "L9: (2,3) push inc != 2m-2b-4d-12")
    tgt = subst_state(P_FORM, 3, Sv() + C(1))
    ok(st == tgt, "L9: reached %s want %s" % (st, tgt))
    LEMMA_LOG["L9"] = {
        "domain": "m >= b+2d+t+10, b >= d+1, d >= t+2, t >= 0",
        "step": "(2,3)", "maps": "P(t) -> P(t+1)",
        "inc": "2m-2b-4d-12",
        "note": "no merge (needs t >= d-1, excluded by the "
                "d_minus_s link d >= t+2); SECOND use of the "
                "loop-relative link (with L6)"}
    note("L9: f2-loop P(t) ->(2,3)-> P(t+1) proved on "
         "m>=b+2d+t+10, d>=t+2 (inc 2m-2b-4d-12; no merge via "
         "the d_minus_s link -- its SECOND use, with L6)")


def lemma_L10():
    """Merge2 (NEW): P(d-1) ->(2,3)-> G on m >= b+3d+9 = m0
    (TIGHT), b >= d+1 (DomW); inc = 2m-2b-4d-12.  The
    singleton (3-d,3-d) merges into block 1 (-d,1-d) with the
    TIGHT adjacency identity 2-d = (1-d)+1 (always, an
    identity); the output block 2 [4, m-b-3d-5] has hi-lo =
    m-b-3d-9 >= 0 exactly on the global domain -- the domain
    corner IS the global m0."""
    dom = DomW(m_bound=M0, dlo=1)
    orc = Oracle(dom)
    src = subst_state(P_FORM, 3, Dv() - C(1))      # t := d-1
    check_valid(src, orc, "L10/src")
    inc, st = _push_ok(src, 2, 3, orc, "L10")
    ok(inc == Mv() * C(2) - Rv() * C(2) - Dv() * C(4) - C(12),
       "L10: merge push inc != 2m-2b-4d-12")
    ok(st == G_FORM, "L10: reached %s want %s" % (st, G_FORM))
    LEMMA_LOG["L10"] = {
        "domain": "m >= b+3d+9 = m0 (tight), b >= d+1, d >= 1",
        "step": "(2,3)", "maps": "P(d-1) -> G",
        "inc": "2m-2b-4d-12",
        "note": "the singleton (3-d,3-d) merges into block 1 "
                "(-d,1-d) with the TIGHT identity 2-d = (1-d)+1; "
                "the domain corner is exactly the global m0"}
    note("L10: merge2 P(d-1) ->(2,3)-> G proved on "
         "m>=b+3d+9=m0 (TIGHT), wedge (inc 2m-2b-4d-12; tight "
         "merge)")


def lemma_W1():
    """Wedge validity: G(b,d) is a valid block state for all
    b >= d+1 >= 2 and m >= b+3d+9 (DomW)."""
    orc = Oracle(DomW(m_bound=M0, dlo=1))
    check_valid(G_FORM, orc, "W1/G")
    LEMMA_LOG["W1"] = {
        "domain": "b >= d+1, d >= 1, m >= b+3d+9",
        "claim": "G(b,d,m) is a valid block state on the whole "
                 "wedge domain (oracle via the DomW plan, as "
                 "in B4T18/K2338)"}
    note("W1: G(b,d,m) valid on the wedge b>=d+1, d>=1, "
         "m>=b+3d+9 (DomW wedge plan)")


def lemma_W2():
    """Off-wedge invalidity: d >= b  =>  the block0/block1 gap
    b+1-d <= 1 < 2, so G is NOT a valid block state for ANY m
    (the gap is m-free).  The census wedge of this template is
    STRUCTURAL (a theorem), as in B4T18/K2338."""
    orc = Oracle(DomOff())
    gap = G_FORM[1][0] - G_FORM[0][1]      # (-d) - (-1-b) = b+1-d
    ok(gap == Rv() - Dv() + C(1),
       "W2: gap polynomial != b+1-d")
    ok(orc.le(gap, C(1)),
       "W2: gap b+1-d > 1 somewhere on d >= b")
    ok(all(e[0] == 0 for e in gap.c),
       "W2: gap is not m-free")
    LEMMA_LOG["W2"] = {
        "domain": "d >= 1, b <= d (off-wedge probe, m-free)",
        "claim": "gap b+1-d <= 1 < 2, so G is not a valid block "
                 "state for ANY m when d >= b; the census "
                 "lattice wedge d <= b-1 is structural"}
    note("W2: off-wedge d>=b => gap b+1-d <= 1 < 2 => G invalid "
         "for all m (universal; the census wedge is a theorem)")


def lemma_E1():
    """Edge m = b+3d+8 = m0-1: the last (2,3) push (acting on
    P(d-1)) completes (no skip) but annihilates block 3 (the
    singleton (4,4): the remainder [4,3] is empty); the
    reached state is the 3-block state
    ((-1-b,-1-b),(-d,2-d),(5,4m)) with last inc 2d+4.  All
    earlier pushes are inside their lemma domains (the L9
    margin at the corner t = d-2 is exactly 0, TIGHT; the L8
    margin is d-1, tight at d = 1)."""
    orc = Oracle(DomW(m_bound=C(0), dlo=1))
    src = subst_state(P_FORM, 3, Dv() - C(1))      # t := d-1
    src = subst_state(src, 0, Rv() + Dv() * C(3) + C(8))  # m0-1
    check_valid(src, orc, "E1/src")
    x = src[3][0]
    y = src[3][1]
    ok(x == C(4) and y == C(4),
       "E1: block3 of P(d-1) at m=m0-1 is not the singleton (4,4)")
    inc, st = _push_ok(src, 2, 3, orc, "E1")
    ok(inc == Dv() * C(2) + C(4), "E1: edge push inc != 2d+4")
    tgt = ((C(-1) - Rv(), C(-1) - Rv()),
           (C(0) - Dv(), C(2) - Dv()),
           (C(5), (Rv() + Dv() * C(3) + C(8)) * C(4)))
    ok(st == tgt, "E1: reached %s want %s" % (st, tgt))
    ok(len(st) == 3, "E1: edge final state is not 3-block")
    LEMMA_LOG["E1"] = {
        "domain": "m = b+3d+8, b >= d+1, d >= 1",
        "step": "(2,3)", "maps":
        "P(d-1) -> ((-1-b,-1-b),(-d,2-d),(5,4m))",
        "inc": "2d+4",
        "note": "completes (no skip); block3 vanishes (the "
                "singleton (4,4), the remainder empties); the "
                "schema state G is NOT reached at m0-1"}
    note("E1: edge m=b+3d+8 proved: the grammar completes but "
         "block3 annihilates; reached state is the 3-block "
         "((-1-b,-1-b),(-d,2-d),(5,4m)), last inc 2d+4")


# Y = ((-1-b,-1-b),(-d,1-d),(3-d,3-d),(5,4m))  [4 blocks]
Y_FORM = ((C(-1) - Rv(), C(-1) - Rv()),
          (C(0) - Dv(), C(1) - Dv()),
          (C(3) - Dv(), C(3) - Dv()),
          (C(5), Mv() * C(4)))
# X = ((-1-b,-1-b),(-d,2-d),(5,4m-1),(4m+1,4m+1))  [4 blocks]
X_FORM = ((C(-1) - Rv(), C(-1) - Rv()),
          (C(0) - Dv(), C(2) - Dv()),
          (C(5), Mv() * C(4) - C(1)),
          (Mv() * C(4) + C(1), Mv() * C(4) + C(1)))


def lemma_E1b():
    """Edge m = b+3d+7 = m0-2: NO stall; the grammar EXITS the
    family regime.  Two cases converge to
    Y = ((-1-b,-1-b),(-d,1-d),(3-d,3-d),(5,4m)):
      d = 1:  the second (2,2) push degenerates (block 2 of
              F is (3,4) at m = b+10; the push fires and
              empties it; the singleton (5,5) merges into
              block 3 (6,4m)), giving Y;
      d >= 2: L8 (margin d-2 >= 0, tight at d=2) and the L9
              pushes t = 0..d-3 (margin d-t-3 >= 0, tight at
              t = d-3) are inside their domains; the push at
              t = d-2 degenerates (block 3 of P(d-2) is the
              singleton (4,4), the remainder empties), giving
              Y;
    then the final (2,3) push on Y merges the singleton
    (3-d,3-d) into block 1 TIGHTLY (2-d = (1-d)+1, an
    identity) and reaches
    X = ((-1-b,-1-b),(-d,2-d),(5,4m-1),(4m+1,4m+1)) with last
    inc 8m+2d-4 (universal in m on m >= 2; the same exit
    shape as K2338's E1b).  The d=1 case is exactly the L8
    margin -1 (the degeneration point)."""
    # ---- case d = 1: the second (2,2) push at m = b+10 ----
    orc1 = Oracle(Dom(m_bound=C(0), rlo=2))
    src1 = subst_state(F_FORM, 2, C(1))             # d := 1
    src1 = subst_state(src1, 0, Rv() + C(10))       # m := b+10
    check_valid(src1, orc1, "E1b/d1/src")
    x = src1[2][0]
    y = src1[2][1]
    ok(x == C(3) and y == C(4),
       "E1b: block2 of F at m=b+10 (d=1) is not (3,4)")
    _inc1, st1 = _push_ok(src1, 2, 2, orc1, "E1b/d1")
    tgt1 = subst_state(subst_state(Y_FORM, 2, C(1)), 0,
                       Rv() + C(10))
    ok(st1 == tgt1, "E1b/d1: reached %s want %s" % (st1, tgt1))
    # ---- case d >= 2: the push at t = d-2 ----
    orc2 = Oracle(DomW(m_bound=C(0), dlo=2))
    src2 = subst_state(P_FORM, 3, Dv() - C(2))       # t := d-2
    src2 = subst_state(src2, 0, Rv() + Dv() * C(3) + C(7))  # m0-2
    check_valid(src2, orc2, "E1b/dge2/src")
    x = src2[3][0]
    y = src2[3][1]
    ok(x == C(4) and y == C(4),
       "E1b: block3 of P(d-2) at m=m0-2 is not the singleton "
       "(4,4)")
    _inc2, st2 = _push_ok(src2, 2, 3, orc2, "E1b/dge2")
    tgt2 = subst_state(Y_FORM, 0, Rv() + Dv() * C(3) + C(7))
    ok(st2 == tgt2, "E1b/dge2: reached %s want %s" % (st2, tgt2))
    # ---- the final push: Y ->(2,3)-> X, universal in m ----
    # (Y is a valid state on the wedge for all m >= 2 and the
    # push completes for all m >= 2: block 3 [5,4m] is
    # nonempty; the merge (2-d,2-d) into (-d,1-d) is the TIGHT
    # identity 2-d = (1-d)+1 -- so the edge claim at m = m0-2
    # is the specialization of a universal step)
    orc3 = Oracle(DomW(m_bound=C(2), dlo=1))
    check_valid(Y_FORM, orc3, "E1b/final/src")
    inc3, st3 = _push_ok(Y_FORM, 2, 3, orc3, "E1b/final")
    ok(inc3 == Mv() * C(8) + Dv() * C(2) - C(4),
       "E1b: final push inc != 8m+2d-4")
    ok(st3 == X_FORM, "E1b/final: reached %s want %s"
       % (st3, X_FORM))
    # ---- margins of the earlier pushes at m = m0-2 ----
    def _nonneg(p):
        q = subst(p, 1, C(2) + Rv())   # wedge b >= d+1 >= 2
        q = subst(q, 2, C(1) + Dv())
        return all(v >= 0 for v in q.c.values())
    # L4 margin at corner t = d-1: (m0-2)-(b+d+6) = 2d+1 >= 0
    marg_L4 = (Rv() + Dv() * C(3) + C(7)) - (Rv() + Dv() + C(6))
    ok(marg_L4 == Dv() * C(2) + C(1) and _nonneg(marg_L4),
       "E1b: L4 margin at m0-2 is not 2d+1 >= 0")
    # L5 margin: (m0-2)-(b+d+7) = 2d >= 0
    marg_L5 = (Rv() + Dv() * C(3) + C(7)) - (Rv() + Dv() + C(7))
    ok(marg_L5 == Dv() * C(2),
       "E1b: L5 margin at m0-2 is not 2d")
    # L6 margin at push t: (m0-2)-(b+d+t+8) = 2d-t-1 >= 0
    # for t <= d-2 (worst t = d-2 gives d+1)
    marg_L6 = Dv() * C(2) - Sv() - C(1)
    ok(subst(marg_L6, 3, Dv() - C(2)) == Dv() + C(1),
       "E1b: L6 margin at t=d-2 is not d+1")
    # L7 margin: (m0-2)-(b+2d+7) = d >= 0
    marg_L7 = (Rv() + Dv() * C(3) + C(7)) - (
        Rv() + Dv() * C(2) + C(7))
    ok(marg_L7 == Dv(),
       "E1b: L7 margin at m0-2 is not d")
    # L8 margin: (m0-2)-(b+2d+9) = d-2 >= 0 for d >= 2 (the
    # d = 1 case is exactly this margin at -1: the degeneration)
    marg_L8 = (Rv() + Dv() * C(3) + C(7)) - (
        Rv() + Dv() * C(2) + C(9))
    ok(marg_L8 == Dv() - C(2),
       "E1b: L8 margin at m0-2 is not d-2 (tight at d=2; the "
       "d=1 case is the degeneration)")
    # L9 margin at push t: (m0-2)-(b+2d+t+10) = d-t-3 >= 0
    # for t <= d-3 (worst t = d-3 gives 0, TIGHT)
    marg_L9 = Dv() - Sv() - C(3)
    ok(subst(marg_L9, 3, Dv() - C(3)) == C(0),
       "E1b: L9 margin at t=d-3 is not exactly 0 (tight)")
    LEMMA_LOG["E1b"] = {
        "domain": "m = b+3d+7, b >= d+1, d >= 1",
        "step": "(2,3) (final)", "maps":
        "Y(b,d,m) -> X(b,d,m) (regime exit, NO stall)",
        "inc": "8m+2d-4",
        "note": "two cases converge to Y (d=1: the second (2,2) "
                "push empties block 2; d>=2: the t=d-2 push "
                "empties block 3); the final merge is tight; "
                "margins: L4 2d+1, L5 2d, L6 d+1 at t=d-2, "
                "L7 d, L8 tight at d=2 (d=1 degenerates), L9 "
                "tight at t=d-3"}
    note("E1b: edge m=b+3d+7 proved: NO stall; two cases "
         "converge to Y and the final push reaches the "
         "regime-exit state X with last inc 8m+2d-4 (the same "
         "exit shape as K2338 E1b; margins tight at d=2 / "
         "t=d-3, the d=1 case degenerates at L8)")


def lemma_E2():
    """G(b,d,m) block 2 has hi-lo = m-b-3d-9 (identity), so
    (given the wedge) G is a valid state iff m >= b+3d+9 = m0;
    G valid on the whole global domain (oracle; W1)."""
    lo = G_FORM[2][0]
    hi = G_FORM[2][1]
    ok(hi - lo == Mv() - Rv() - Dv() * C(3) - C(9),
       "E2: block2 hi-lo != m-b-3d-9")
    ok(subst(hi - lo, 0, Rv() + Dv() * C(3) + C(8)) == C(-1),
       "E2: block2 hi-lo at m0-1 != -1")
    LEMMA_LOG["E2"] = {
        "domain": "b >= d+1, d >= 1 (symbolic in m)",
        "claim": "block2 hi-lo == m-b-3d-9, so G is a valid "
                 "state iff m >= b+3d+9 = m0; G valid on the "
                 "whole global domain (oracle, W1)"}
    note("E2: G(b,d,m) valid iff m >= b+3d+9 (block2 hi-lo "
         "identity m-b-3d-9; the census edge law mlo == m0 is "
         "structural)")


def part_D1():
    """D1: inc telescope == closed form."""
    seed = Mv() * C(2)
    bpart = sum_shift(Rv(), Mv() * C(2), C(0), 3)
    mid1 = Mv() * C(2) - Rv() * C(2) - C(4)
    loop1 = sum_shift(Dv(), Mv() * C(2) - Rv() * C(2) - C(4),
                      C(0), 3)
    tail1 = sum_shift(Dv() + C(1),
                      Mv() * C(2) - Rv() * C(2) - Dv() * C(2)
                      - C(8), C(0), 3)
    tail2 = sum_shift(Dv() + C(1),
                      Mv() * C(2) - Rv() * C(2) - Dv() * C(4)
                      - C(12), C(0), 3)
    ok(seed + bpart + mid1 + loop1 + tail1 + tail2 == INC_FORM,
       "D1: telescope != closed form")
    CHECKS[0] += 1
    note("D1: inc telescope 2m + 2m*b + (2m-2b-4) + "
         "(2m-2b-4)*d + (2m-2b-2d-8)*(d+1) + "
         "(2m-2b-4d-12)*(d+1) == (2b+6d+8)m - 6bd-6b-6d^2-30d-24 "
         "verified as an exact polynomial identity")


def part_D2():
    """D2: norm identity (inc is a state function)."""
    ok(norm_state(G_FORM) - NORM_W == INC_FORM,
       "D2: norm(G)-norm(W) != closed form")
    CHECKS[0] += 1
    note("D2: norm identity norm(G(b,d,m)) - norm(W(m)) == inc "
         "closed form verified (independent of D1; inc is the "
         "state function, so census membership reduces to "
         "inc <= 20m)")


def _Qpoly(b, d):
    return 3 * (d + 1) * (b + d + 4)


def _Dden(b, d):
    return b + 3 * d - 6


def _death_star(b, d):
    """Last visible m (windowed): floor(Q/D)."""
    return _Qpoly(b, d) // _Dden(b, d)


def part_D3():
    """D3: cap algebra + immortality oracle proofs + death
    sweep."""
    gap = Mv() * C(20) - INC_FORM
    ok(gap == (C(6) - Rv() - Dv() * C(3)) * Mv() * C(2)
       + (Dv() + C(1)) * (Rv() + Dv() + C(4)) * C(6),
       "D3: cap gap != 2[(6-b-3d)m + 3(d+1)(b+d+4)]")
    CHECKS[0] += 1
    # fully-factored disclosure: the HALVED intercept
    # Q = 3(d+1)(b+d+4) factors into linear forms -- the
    # K2334/35/36 pattern, returning after the irreducible
    # K2337/K2339 intercepts and the semi-factored K2338
    # bracket; the death law below uses this Q
    intercept = (Dv() + C(1)) * (Rv() + Dv() + C(4)) * C(3)
    ok(intercept == (Dv() + C(1)) * (Rv() + Dv() + C(4)) * C(3),
       "D3: intercept factorization identity")
    CHECKS[0] += 1
    # one-line universal algebra: the intercept polynomial has
    # all POSITIVE monomials on b,d >= 1, so immortality
    # reduces to the slope 2(6-b-3d) >= 0 iff b+3d <= 6.
    shifted = subst(intercept, 1, C(1) + Rv())
    shifted = subst(shifted, 2, C(1) + Dv())
    ok(all(v > 0 for v in shifted.c.values()),
       "D3: intercept not strictly positive on b,d >= 1")
    CHECKS[0] += 1
    # immortality: both 2 wedge pairs b+3d <= 6, each proved
    # universal in m on m >= m0(b,d) by the corner oracle.
    immortals = []
    for b in range(2, BHI + 1):
        for d in range(1, min(b, DHI + 1)):
            if b < d + 1:
                continue
            if b + 3 * d <= 6:
                g = subst(subst(gap, 1, C(b)), 2, C(d))
                orc = Oracle(Dom(m_bound=C(b + 3 * d + 9)))
                ok(orc.ge(g, C(0)),
                   "D3: immortal (%d,%d) gap < 0 somewhere"
                   % (b, d))
                CHECKS[0] += 1
                immortals.append((b, d))
    ok(len(immortals) == 2, "D3: immortal pair count != 2")
    CHECKS[0] += 1
    # windowed: exact death points (finite sweep of the proved
    # identity over every wedge (b,d) with m0 <= 110,
    # disclosed)
    windows = {}
    n_empty = 0
    for b in range(2, 102):
        for d in range(1, 34):
            if b < d + 1 or b + 3 * d > 101:
                continue
            if b + 3 * d <= 6:
                windows[(b, d)] = "immortal"
                continue
            mstar = _death_star(b, d)
            incf = lambda mm: (2 * b + 6 * d + 8) * mm - (
                6 * b * d + 6 * b + 6 * d * d + 30 * d + 24)
            ok(incf(mstar) <= 20 * mstar,
               "D3: (%d,%d) gap(m*) < 0" % (b, d))
            CHECKS[0] += 1
            ok(incf(mstar + 1) > 20 * (mstar + 1),
               "D3: (%d,%d) gap(m*+1) >= 0" % (b, d))
            CHECKS[0] += 1
            windows[(b, d)] = mstar
            if mstar < b + 3 * d + 9:
                n_empty += 1
    n_win_sweep = sum(1 for v in windows.values()
                      if v != "immortal")
    note("D3: cap algebra proved: 20m-inc == 2[(6-b-3d)m + "
         "3(d+1)(b+d+4)] -- FULLY FACTORED (the intercept "
         "factors into linear forms (d+1)(b+d+4); the "
         "K2334/35/36 pattern, returning after the irreducible "
         "K2337/K2339 intercepts and the semi-factored K2338 "
         "bracket); immortality of both 2 wedge pairs "
         "b+3d <= 6 proved universal in m (per-pair oracle "
         "PLUS the one-line positive-monomial intercept "
         "algebra); exact death points m* = floor(Q/D) "
         "verified for all %d windowed wedge pairs with "
         "m0 <= 110, of which %d have an EMPTY window "
         "(m* < m0, invisible; finite sweep of the proved "
         "identity, disclosed)" % (n_win_sweep, n_empty))
    return windows


def part_D3b():
    """D3b: window classification algebra (universal).

    With D = b+3d-6 > 0, Q = 3(d+1)(b+d+4), m0 = b+3d+9:
      visible iff m <= Q/D = m0 + G/D with
      G = Q - m0*D = -b^2-3bd-6d^2+6d+66,
    so the window is [m0, m0+floor(G/D)] (nonempty iff
    G >= 0) and is a SINGLETON iff 0 <= G < D.
    (i)  G strictly decreasing in b: G(b+1,d)-G(b,d) =
         -2b-3d-1 < 0 on b,d >= 1;
    (ii) G strictly decreasing in d: G(b,d+1)-G(b,d) =
         -3b-12d < 0 on b,d >= 1;
    (iii) b >= 7: G(7,d) = -6d^2-15d+17 < 0 on d >= 1, so
         ALL windows empty (by (i));
    (iv) d >= 3 on the wedge: G(d+1,d) = -10d^2+d+65 < 0
         on d >= 3 (increment -20d-9 < 0), so ALL windows
         empty (by (i));
    (v)  the exact tables for d in {1,2}, b in [2,6] (the
         wedge) give exactly 5 windowed pairs (D > 0,
         G >= 0): (4,1) len 39, (5,1) len 14, (6,1) len 5,
         (3,2) len 10, (4,2) len 4;
    (vi) NO one-point window exists (0 <= G < D fails for
         every windowed pair; the closest is (4,2) with
         G = 14 = 3.5*D).
    So the census footprint at m <= 110 is exactly the 7
    published rays (2 immortal + 5 windowed), 0 singletons,
    0 off-lattice groups.
    """
    # identity Q - m0*D == G (symbolic)
    Qf = (Dv() + C(1)) * (Rv() + Dv() + C(4)) * C(3)
    Gf = (C(-1) * mpow(Rv(), 2) - C(3) * Rv() * Dv()
          - C(6) * mpow(Dv(), 2) + C(6) * Dv() + C(66))
    ok(Qf - M0 * (Rv() + Dv() * C(3) - C(6)) == Gf,
       "D3b: Q - m0*D != G")
    CHECKS[0] += 1
    # (i) strict decrease in b (universal)
    diff_b = subst(Gf, 1, Rv() + C(1)) - Gf
    ok(diff_b == C(-2) * Rv() - C(3) * Dv() - C(1),
       "D3b: G(b+1,d)-G(b,d) != -2b-3d-1")
    neg = diff_b * C(-1)
    sh = subst(subst(neg, 1, C(1) + Rv()), 2, C(1) + Dv())
    ok(all(v > 0 for v in sh.c.values()),
       "D3b: G not strictly decreasing in b on b,d >= 1")
    CHECKS[0] += 1
    # (ii) strict decrease in d (universal)
    diff_d = subst(Gf, 2, Dv() + C(1)) - Gf
    ok(diff_d == C(-3) * Rv() - Dv() * C(12),
       "D3b: G(b,d+1)-G(b,d) != -3b-12d")
    neg2 = diff_d * C(-1)
    sh2 = subst(subst(neg2, 1, C(1) + Rv()), 2, C(1) + Dv())
    ok(all(v > 0 for v in sh2.c.values()),
       "D3b: G not strictly decreasing in d on d>=1, b>=1")
    CHECKS[0] += 1
    # (iii) the b >= 7 corner
    g7 = subst(Gf, 1, C(7))
    ok(g7 == C(-6) * mpow(Dv(), 2) - Dv() * C(15) + C(17),
       "D3b: G(7,d) != -6d^2-15d+17")
    sh3 = subst((g7 - C(1)) * C(-1), 2, C(1) + Dv())
    ok(all(v > 0 for v in sh3.c.values()),
       "D3b: G(7,d) not < 0 on d >= 1")
    CHECKS[0] += 1
    # (iv) the wedge corner d >= 3: G(d+1,d) = -10d^2+d+65
    gc = subst(Gf, 1, Dv() + C(1))
    ok(gc == C(-10) * mpow(Dv(), 2) + Dv() + C(65),
       "D3b: G(d+1,d) != -10d^2+d+65")
    sh4 = subst((subst(gc, 2, C(3)) - C(1)) * C(-1), 2,
                C(3) + Dv())
    ok(subst(gc, 2, C(3)) == C(-22),
       "D3b: G(d+1,d) at d=3 != -22")
    ok(all(v > 0 for v in sh4.c.values()),
       "D3b: G(d+1,d) not < 0 on d >= 3")
    dincr = subst(gc, 2, Dv() + C(1)) - gc
    ok(dincr == C(-20) * Dv() - C(9),
       "D3b: G(d+1,d) increment != -20d-9")
    CHECKS[0] += 1
    # (v)+(vi) exact tables for d in {1,2}, b in [2,6]
    windowed = []
    for d in (1, 2):
        for b in range(2, 7):
            if b < d + 1:
                continue
            G = _Qpoly(b, d) - (b + 3 * d + 9) * _Dden(b, d)
            ok(G == (-b * b - 3 * b * d - 6 * d * d
                     + 6 * d + 66),
               "D3b: table G mismatch at (%d,%d)" % (b, d))
            CHECKS[0] += 1
            if _Dden(b, d) > 0 and G >= 0:
                windowed.append((b, d, G, _Dden(b, d)))
    ok(windowed == [(4, 1, 38, 1), (5, 1, 26, 2), (6, 1, 12, 3),
                    (3, 2, 27, 3), (4, 2, 14, 4)],
       "D3b: windowed table != the exact 5 pairs: %s"
       % (windowed,))
    CHECKS[0] += 1
    for (b, d, G, D) in windowed:
        ok(not (0 <= G < D),
           "D3b: one-point window at (%d,%d)" % (b, d))
        CHECKS[0] += 1
    note("D3b: window classification PROVED universal: window "
         "= [m0, m0+floor(G/D)] with G = -b^2-3bd-6d^2+6d+66, "
         "nonempty iff G >= 0, singleton iff 0 <= G < D; G "
         "strictly decreasing in b (-2b-3d-1) and in d "
         "(-3b-12d); G(7,d) = -6d^2-15d+17 < 0 kills b >= 7; "
         "the wedge corner G(d+1,d) = -10d^2+d+65 < 0 kills "
         "d >= 3; the exact d in {1,2} tables give exactly 5 "
         "windowed pairs ((4,1) len 39, (5,1) len 14, (6,1) "
         "len 5, (3,2) len 10, (4,2) len 4) and NO one-point "
         "window (closest: (4,2) with G = 14 = 3.5*D) -- so "
         "the census footprint at m <= 110 is exactly the 7 "
         "published rays (2 immortal + 5 windowed), 0 "
         "singletons, 0 off-lattice groups")


def part_D4():
    """D4: composition margins: m0 minus every lemma's
    worst-corner bound is a nonnegative polynomial on the
    wedge b >= d+1 >= 2 (L10 tight 0, L9 margin 1, L8 margin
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
        "L8": M0 - (Rv() + Dv() * C(2) + C(9)),
        "L9@t=d-2": M0 - (Rv() + Dv() * C(3) + C(8)),
        "L10": M0 - (Rv() + Dv() * C(3) + C(9)),
    }
    for k, v in margins.items():
        ok(_nonneg(v), "D4: margin %s negative on the wedge" % k)
        CHECKS[0] += 1
    ok(margins["L10"] == C(0), "D4: L10 margin != 0 (tight)")
    CHECKS[0] += 1
    ok(margins["L9@t=d-2"] == C(1),
       "D4: L9 margin != 1")
    CHECKS[0] += 1
    ok(margins["L8"] == Dv(),
       "D4: L8 margin != d")
    CHECKS[0] += 1
    note("D4: composition margins proved: m0 = b+3d+9 covers "
         "every lemma's worst-corner domain (L2 @t=b-1, L4 "
         "@t=d-1, L6 @t=d-2, L9 @t=d-2, L10 @m0), the L10 "
         "margin exactly 0 (tight), L9 margin 1, L8 margin d; "
         "the composition argument is in README")


def _norm_conc(st):
    return sum(x * x for lo, hi in st for x in range(lo, hi + 1))


def _G(b, d, m):
    return ((-1 - b, -1 - b), (-d, 2 - d),
            (4, m - b - 3 * d - 5), (m - b - 3 * d - 3, 4 * m))


def _INC(b, d, m):
    return ((2 * b + 6 * d + 8) * m
            - 6 * b * d - 6 * b - 6 * d * d - 30 * d - 24)


def _m0(b, d):
    return b + 3 * d + 9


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
                             * (d + 1)
                             + [2 * m - 2 * b - 4 * d - 12]
                             * (d + 1))
                if (not comp or st != _G(b, d, m)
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
            tgt = ((-1 - b, -1 - b), (-d, 2 - d), (5, 4 * m))
            if (not comp or st != tgt
                    or steps[-1] != 2 * d + 4):
                bad += 1
            n_edge += 1
            m = _m0(b, d) - 2
            comp2, steps2, _total2, st2 = replay(b, d, m)
            tgt2 = ((-1 - b, -1 - b), (-d, 2 - d),
                    (5, 4 * m - 1), (4 * m + 1, 4 * m + 1))
            if (not comp2 or st2 != tgt2
                    or steps2[-1] != 8 * m + 2 * d - 4):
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
         "state X, last inc 8m+2d-4, NO stall)"
         % (n_pts, n_edge, n_exit))
    return {"points": n_pts, "edge_points": n_edge,
            "exit_points": n_exit, "bad": bad}


def part_R2():
    """R2: census biconditional for m in [1,110] (published
    bfs), over EVERY wedge (b,d) whose schema state can exist
    in the window (m0(b,d) <= 110, i.e. b+3d <= 101):
    membership <=> inc <= 20m."""
    CEN = {}
    for m in range(1, MHI + 1):
        seen, _par = bfs(m, 20 * m)
        CEN[m] = seen
    n_pts = 0
    n_vis = 0
    bad = 0
    visible_pairs = set()
    for b in range(2, 102):
        for d in range(1, 34):
            if b < d + 1 or b + 3 * d > 101:
                continue
            m0v = _m0(b, d)
            ray_vis = False
            for m in range(m0v, MHI + 1):
                st = _G(b, d, m)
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
    ok(len(visible_pairs) == 7,
       "R2: visible pair count != 7 (2 immortal + 5 windowed "
       "rays expected), got %d" % len(visible_pairs))
    CHECKS[0] += 1
    note("R2: census biconditional verified on %d points (every "
         "wedge (b,d) with m0 <= 110, m in [m0,110]): membership "
         "<=> inc <= 20m, BFS inc == closed form, %d visible "
         "states over exactly %d visible (b,d) pairs (the 7 "
         "published rays: 2 immortal + 5 windowed, matching "
         "D3b), 0 mismatches"
         % (n_pts, n_vis, len(visible_pairs)))
    return {"points": n_pts, "visible": n_vis,
            "visible_pairs": len(visible_pairs), "bad": bad,
            "_pairs": visible_pairs}


def part_R3(r2pairs):
    """R3: tie-in with the published b4-log.json: the
    template's 7 canon groups are ALL on-lattice rays
    (c = d = f, wedge b >= d+1); every ray's mlo == m0(b,d)
    (the census edge law, structural via E2), inc == closed
    form, mhi == predicted, rays contiguous; 0 off-lattice
    groups (a perfect match, as in K2339)."""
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

    target = ((0, 0), (0, 1), (1, 1), (1, 2), (2, 2), (2, 3),
              (2, 2), (2, 3))
    mem = [g for g in data["groups"]
           if tuple(p for p, _c in collapse(g["canon"])) == target]
    ok(len(mem) == 7,
       "R3: template groups != 7, got %d" % len(mem))
    CHECKS[0] += 1
    got = set()
    offlattice = []
    n_kinds = {}
    for g in mem:
        cnts = tuple(c for _p, c in collapse(g["canon"]))
        ok(cnts[0] == 1 and cnts[2] == 1 and cnts[4] == 1
           and cnts[6] == 1,
           "R3: unexpected fixed counts %s" % (cnts,))
        CHECKS[0] += 1
        b, c, d2, f = cnts[1], cnts[3], cnts[5], cnts[7]
        n_kinds[g["kind"]] = n_kinds.get(g["kind"], 0) + 1
        if not (c == d2 == f):
            offlattice.append((b, c, d2, f, g["mlo"], g["kind"]))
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
        if b + 3 * d <= 6:
            want_hi = MHI
        else:
            want_hi = min(_death_star(b, d), MHI)
        ok(g["mhi"] == want_hi,
           "R3: mhi != predicted at (b,d)=(%d,%d): %d vs %d"
           % (b, d, g["mhi"], want_hi))
        CHECKS[0] += 1
        # inc == closed form (rays carry [slope, intercept])
        want_inc = [2 * b + 6 * d + 8,
                    -(6 * b * d + 6 * b + 6 * d * d
                      + 30 * d + 24)]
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
    ok(len(offlattice) == 0,
       "R3: off-lattice groups != 0: %s" % (offlattice,))
    CHECKS[0] += 1
    n_imm = sum(1 for (b, d) in got if b + 3 * d <= 6)
    n_win = len(got) - n_imm
    note("R3: tie-in with the published b4-log verified: the "
         "template's 7 canon groups are ALL on-lattice rays "
         "(c = d = f, wedge; immortal %d + windowed %d), 0 "
         "off-lattice groups (a perfect match, as in K2339; "
         "contrast K2338's 4 off-lattice singletons); every "
         "ray's mlo == b+3d+9 (census edge law, now "
         "structural, 7/7), inc == closed form, mhi == "
         "predicted, rays contiguous, visible set == R2's "
         "pairs" % (n_imm, n_win))
    return {"groups": len(mem), "kinds": n_kinds,
            "immortal": n_imm, "windowed": n_win,
            "offlattice_singletons": len(offlattice)}


def part_R4():
    """R4: off-lattice disclosure probe (FINITE, disclosed as
    computation, no universal claim).  For (b,c,d,f) in a
    small box with NOT(c = d = f AND b >= d+1) the grammar
    leaves the lemma chain: c > b-1 fires the (1,2)-loop
    merge at t = b-1 mid-loop (a different regime); c = d = f
    but b <= d is off-wedge (G invalid there by W2); d > c
    or f > c fire the (2,3) merges at t = c-1 (first loop) or
    t = d-1 (second loop) mid-loop; f < d or c < d stops a
    (2,3) loop before its merge point (a 5-block state, or a
    degenerate state at small m).  Recorded, out of scope."""
    def replay4(b, c, d, f, m):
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
        for _t in range(d):
            st = push(st, 2, 3)
        st = push(st, 2, 2)
        for _t in range(f):
            st = push(st, 2, 3)
        return st, total

    n_probed = 0
    n_stall = 0
    n_other = 0
    n_family = 0
    for b in range(1, 4):
        for c in range(1, 4):
            for d in range(1, 4):
                for f in range(1, 4):
                    if c == d == f and b >= d + 1:
                        continue          # the family itself
                    m = max(b + 3 * c + 9, b + 3 * d + 9,
                             b + 3 * f + 9, 40)
                    st, _tot = replay4(b, c, d, f, m)
                    n_probed += 1
                    if st is None:
                        n_stall += 1
                    elif st == _G(b, d, m):
                        n_family += 1
                    else:
                        n_other += 1
    ok(n_family == 0,
       "R4: off-lattice grammar reached the family state G")
    CHECKS[0] += 1
    note("R4: off-lattice probe (FINITE, disclosed): %d "
         "grammars (b,c,d,f) in [1,3]^4 with NOT(c=d=f and "
         "b>=d+1) probed at large m: %d stalled, %d completed "
         "to a state OUTSIDE the family regime, 0 reached the "
         "family state G (the (1,2) merge fires at t=b-1 "
         "regardless of c; the (2,3) merges need d = c and "
         "f = d; out of scope, as in B4T15/B4T30/K2338)"
         % (n_probed, n_stall, n_other))
    return {"probed": n_probed, "stalled": n_stall,
            "other_regime": n_other, "family": n_family}


def main():
    print("=== L3 B4T7: 7-ray template universal proof ===")
    lemma_L1()
    lemma_L2()
    lemma_L3()
    lemma_L4()
    lemma_L5()
    lemma_L6()
    lemma_L7()
    lemma_L8()
    lemma_L9()
    lemma_L10()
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
        "theorem": ("B4T7 universal: T(b,d)=(0,0),(0,1)^b,"
                    "(1,1),(1,2)^d,(2,2),(2,3)^d,(2,2),"
                    "(2,3)^d completes on m>=b+3d+9 (wedge "
                    "b>=d+1) reaching G(b,d,m); inc closed "
                    "form (2b+6d+8)m-6bd-6b-6d^2-30d-24; "
                    "immortal iff b+3d<=6 (2 pairs (2,1),"
                    "(3,1)); windowed death floor(Q/D)+1 with "
                    "Q=3(d+1)(b+d+4), D=b+3d-6; exactly 5 "
                    "windowed pairs and NO one-point window "
                    "(closest (4,2): G=14=3.5*D); census "
                    "footprint = the 7 published rays (2 "
                    "immortal + 5 windowed), 0 singletons, 0 "
                    "off-lattice groups"),
        "checks": CHECKS[0],
        "lemmas": LEMMA_LOG,
        "immortal_pairs": 2,
        "r1": r1,
        "r2": r2,
        "r3": r3,
        "r4": r4,
        "epistemic": (
            "Universal: L1-L10/W1/W2/E1/E1b/E2 single-step "
            "lemmas (MP ring, corner oracle; the (1,2)-loop "
            "no-merge via the Dom r_minus_s link, BOTH (2,3)"
            "-loop no-merges via the d_minus_s link (DomWD) "
            "-- the first template with the loop-relative "
            "no-merge link guarding TWO loops; both final "
            "merges are tight identities), D1-D4 exact "
            "polynomial identities, D3b integer algebra, "
            "per-pair oracle immortality proofs (2 pairs, "
            "each universal in m) plus the one-line universal "
            "positive-monomial intercept argument, composition "
            "argument in README.  Finite (disclosed): death "
            "sweep over all wedge (b,d) with m0 <= 110, R1 "
            "replay grid, R1b edge/exit points, R2 census "
            "biconditional m in [1,110] (the '<=' direction "
            "uses the bfs budget-completeness semantics), R3 "
            "tie-in with the published census (7 on-lattice "
            "rays, 0 off-lattice groups), R4 off-lattice "
            "probe.  Scope: the c = d = f wedge family (the "
            "census lattice relation as the family "
            "definition, K2335/K2338/K2339 precedent); "
            "off-lattice grammars degenerate (R4 finite "
            "probe, disclosed, out of scope).  11x11 empty "
            "board: UNKNOWN; verdicts not consumed; check.py/"
            "build.py not run (no repo checkout, fast-lane "
            "convention)."),
    }
    outpath = os.path.normpath(os.path.join(
        KIT, "../output/b4t7_output.json"))
    with open(outpath, "w") as f:
        json.dump(out, f, indent=1, sort_keys=True)
    print("checks:", CHECKS[0])
    print("B4T7PROOF_OK")


if __name__ == "__main__":
    main()
