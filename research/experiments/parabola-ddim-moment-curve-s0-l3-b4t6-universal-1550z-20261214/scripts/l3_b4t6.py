#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""L3 B4T6: universal proof for the 6-ray template family
T(b,e) = (0,0),(0,1)^b,(1,1),(1,2)^b,(1,1),(1,2)^e
(b >= e+1 >= 2, e >= 1 -- the WEDGE).

The census lattice relation of the template is c = b (the first
(1,2)-loop count equals the (0,1)-loop count; the 6 census
groups' count_sets [1,b,1,b,1,e] all satisfy it), here taken
as the DEFINITION of the family (K2335's c = b precedent;
K2338's c = f; K2339/K2340's equal-run lattices).  The wedge
e <= b-1 is STRUCTURAL (W2), not a finite disclosure: it is
BOTH the no-merge link of the second (1,2) loop (the L7 merge
fires exactly at e = b; the L6 loop range t <= e-2 <= b-3
stays inside the r_minus_s link b >= t+2) AND the
block0/block1 gap b+1-e >= 2 of the final state G -- so, as
in B4T18 (K2336)/B4T12 (K2338)/B4T7 (K2340), the census wedge
is a theorem.

The template is the K2339 (B4T9) grammar with the final
(1,1),(2,2)^f segment replaced by (1,1),(1,2)^e; the states
L1-L5 are the same as K2339's prefix chain (re-proved here,
self-contained), and L6-L7 continue with the second (1,2)
loop.  BOTH (1,2) loops are guarded by the SAME r_minus_s
link (b >= t+2) -- the first template in the series whose two
loop-relative no-merge links are IDENTICAL (contrast K2339's
three r_minus_s uses on three isomorphic loops and K2340's
d_minus_s pair).

HEADLINE: the template's (2,1) census group is the FIRST
QUASI RAY of the K2331 decomposition (226 clean + 3 quasi +
26 singleton) to be proved, and its quasi structure is a
THEOREM here, not an anomaly:
  * the anomalous prefix member at m = 10 = m0-2 is EXACTLY
    the E1b regime-exit state X(2,1,10) with its replayed inc
    180 (off the ray law; the published b4-log.json record
    matches state and inc byte-for-byte);
  * the single hole at m = 11 = m0-1 is EXACTLY the E1 edge
    where the grammar completes to the 3-BLOCK state (outside
    the 4-block universe of the b4 residual pipeline) with
    last inc 2e+4 == the regime per-step formula at m0-1 (an
    identity), so its TOTAL inc is ON the ray law
    (120 = 16*11-56);
  * the ray itself is [m0, 110] (n_ray = 99), so the census
    edge law mlo(ray) == m0 holds 6/6;
  * the prefix is UNIQUELY (2,1): the X-state inc at m0-2 is
    INC + 6m+4b+2e+6 (an identity), and the visibility
    residual f(b,e) = cap(m0-2) - X-inc = -6b^2-4be-2e^2
    +2b+4e+46 is strictly decreasing in b and in e on the
    wedge, with f(2,1) = 20 >= 0 and f(3,1) = -12 < 0, so
    the X prefix state is census-visible ONLY at (2,1) (a
    universal argument, D3b (vii)).

Setting (identical to the published census protocol): W(m) =
((0, m-1), (m+1, 4m)) in relative coordinates A=0, block
exchange push (i,j): x = w[i][0] -> x-1 paired with y =
w[j][1] -> y+1, per-step inc = 2(y-x)+2, census cap = 20m,
skip when x == y or x == y+2.  This is the eighth-largest
fitted family template of the K2331 4-block leftover
decomposition (6 groups: 5 clean rays + 1 quasi ray; 5 of the
226 clean affine m-rays and 1 of the 3 quasi rays).

THEOREM B4T6 (machine-checked below; universal claims via the
single-step lemmas L1-L7 + the edge lemmas E1/E1b/E2 + the
composition argument in README.md; finite claims disclosed):

C  (completion + state)  For every b >= e+1 >= 2 and every
   m >= m0(b,e) = 2b+e+7 the grammar T(b,e) completes on W(m)
   (no push skipped) and reaches exactly
     G(b,e,m) = ((-1-b,-b), (1-e,1-e), (3,m-4-2b-e),
                (m-2-2b-e,4m)).
   For m = m0-1 = 2b+e+6 the grammar still completes but the
   last (1,2) push annihilates BOTH block 1 and block 2 (each
   a singleton at the corner): the reached state is the
   3-block state ((-1-b,-b),(1-e,1-e),(4,4m)) with last inc
   2e+4 -- and 2e+4 == 2m-4b-8 at m = m0-1 is an IDENTITY, so
   the total inc at m0-1 equals the ray-law closed form
   (the hole state is inc-on-law).  For m = m0-2 = 2b+e+5 the
   grammar still completes (NO stall) and EXITS the family
   regime (E1b): two cases converge to
     Y(b,e,m) = ((-1-b,-b),(2-e,2-e),(4,4m)),
   reached at the (1,1) push when e = 1 (block 1 of M1 is
   [2,3] at m = 2b+6; the push empties it) and at the
   t = e-2 push of the second (1,2) loop when e >= 2 (block 2
   of N(e-2) is the singleton (3,3)); the final push then
   fires with inc 8m+2e-2 (NOT the regime formula) and reaches
     X(b,e,m) = ((-1-b,-b),(1-e,1-e),(4,4m-1),(4m+1,4m+1)),
   the same exit shape as K2338/K2340's X.  The X-state total
   inc is INC(b,e,m) + 6m+4b+2e+6 (an identity; at m0-2 it
   deviates from the ray law by exactly 8m-4).  G(b,e,m) is a
   valid block state iff m >= 2b+e+7 (E2: block 2 has hi-lo =
   m-2b-e-7) AND e <= b-1 (W2: the block0/block1 gap b+1-e
   >= 2), so the census edge law mlo(ray) == m0 is structural
   (6/6).
I  (inc)  Total inc on completion (m >= m0):
     (4b+2e+6)m - 2(b+2)(b+2e+3).
   Per-step incs: seed (0,0): 2m; each (0,1) push: 2m; the
   first (1,1) push: 2m-2b-4; each first-(1,2) push (b of
   them): 2m-2b-4; the second (1,1) push: 2m-4b-8; each
   second-(1,2) push (e of them): 2m-4b-8.  Every loop's
   per-step inc is t-INDEPENDENT.  Every step inc >= 4.
V  (visibility)  inc is the state function norm(G)-norm(W) (D2),
   so G lies in census(20m) iff total inc <= 20m, and
     20m - inc = 2[(7-2b-e)m + (b+2)(b+2e+3)]   (D3)
   gives the exact census window.  The cap algebra is FULLY
   FACTORED (the intercept (b+2)(b+2e+3) factors into linear
   forms) -- the second consecutive fully-factored return
   after K2340 (the K2334/K2335/K2336 pattern):
     2b+e <= 7 (2 wedge pairs (2,1),(3,1)): visible for ALL
               m >= m0 (IMMORTAL rays; slope 2(7-2b-e) >= 0
               and the intercept 2(b+2)(b+2e+3) > 0, a one-line
               universal argument: every monomial of
               (b+2)(b+2e+3) = b^2+2be+5b+4e+6 is positive on
               b >= 2, e >= 1);
     2b+e >= 8: visible iff m <= Q/D with
               Q = (b+2)(b+2e+3) and D = 2b+e-7;
               death_m = floor(Q/D) + 1
               (the K2330 R5 death law, proved for this
               template; matches all 4 windowed census rays).
   Window classification (D3b, universal integer algebra):
   with Gfun(b,e) = Q - m0*D = -3b^2-2be-e^2+5b+4e+55 the
   window is [m0, m0+floor(Gfun/D)] (nonempty iff Gfun >= 0)
   and is a SINGLETON iff 0 <= Gfun < D.  Gfun is strictly
   decreasing in b (increment -6b-2e+2 < 0) and in e on the
   wedge (increment -2b-2e+3 < 0); Gfun(5,1) = -2 < 0 kills
   all b >= 5 (with both decrements), and the exact tables
   for b in {2,3,4} give:
   * immortal pairs: exactly 2 -- (2,1), (3,1);
   * windowed pairs: exactly 4 -- (3,2) len 36, (4,1) len 12,
     (4,2) len 6, (4,3) len 2 (all with m0 <= 110; the
     2-point window of (4,3) is the SHORTEST window in the
     template series so far);
   * one-point windows: NONE (the closest is (4,3) with
     Gfun = 6 = 1.5*D).
   So the census footprint at m <= 110 is exactly the 6
   published groups (2 immortal rays + 4 windowed rays + 1
   QUASI ray with an anomalous prefix and a hole), 0 further
   singletons, 0 off-lattice groups.

Machine checks in this file (variable slots of the MP ring:
(m, r, d, s) = (m, b, e, t)):
  L1  seed    W ->(0,0)-> B(0)      universal, m >= 4
  L2  b-loop  B(t) ->(0,1)-> B(t+1) universal, m >= t+4, t >= 0
  L3  mid1    B(b) ->(1,1)-> E(0)   universal, m >= b+5, b >= 1
  L4a d-loop  E(t) ->(1,2)-> E(t+1) universal, m >= b+t+6,
      0 <= t <= b-2 (no merge; the Dom r_minus_s link b >= t+2,
      as in B4T30 L4a / B4T18 L4 / K2338 L4 / K2340 L4)
  L4b merge   E(b-1) ->(1,2)-> M1   universal, m >= 2b+5,
      b >= 1; the singleton (1-b,1-b) merges into block 0
      (-1-b,-1-b) with the TIGHT adjacency identity
      -b = (-1-b)+1 (the first tight merge of the chain)
  L5  mid2    M1 ->(1,1)-> N(0)     universal, m >= 2b+7,
      b >= 1; inc 2m-4b-8
  L6  e-loop  N(t) ->(1,2)-> N(t+1) universal, m >= 2b+t+8,
      b >= t+2, t >= 0 (no merge; the SAME r_minus_s link as
      L4a -- the first template whose two loop-relative
      no-merge links are identical); inc 2m-4b-8
  L7  merge2  N(e-1) ->(1,2)-> G    universal, m >= 2b+e+7
      = m0 (TIGHT), b >= e+1 (DomW wedge; the singleton
      (2-e,2-e) does NOT merge into block 0 (-1-b,-b) exactly
      on the wedge: the merge fires at e = b, W2); inc
      2m-4b-8
  W1  wedge validity of G (DomW oracle)
  W2  off-wedge invalidity: e >= b  =>  the block0/block1 gap
      b+1-e <= 1 < 2 for ALL m (m-free) -- the census wedge is
      structural (as in B4T18/K2338/K2340); the wedge is
      DOUBLY structural here (it is also the L7 no-merge
      point and it places the L6 loop range t <= e-2 inside
      the r_minus_s link -- checked in D4b)
  E1  edge m = 2b+e+6 = m0-1: the last (1,2) push (acting on
      N(e-1)) completes (no skip) but annihilates block 1
      (singleton (2-e,2-e)) AND block 2 (singleton (3,3)); the
      reached state is the 3-block state
      ((-1-b,-b),(1-e,1-e),(4,4m)) with last inc 2e+4; the
      identity 2e+4 == 2m-4b-8 at m = m0-1 makes the total
      inc ON the ray law (E1c)
  E1b edge m = 2b+e+5 = m0-2: NO stall; the grammar EXITS the
      family regime.  Two cases converge to
      Y = ((-1-b,-b),(2-e,2-e),(4,4m)):
      e = 1: the (1,1) push degenerates (block 1 of M1 is
             [2,3] at m = 2b+6; the push empties it);
      e >= 2: L5 (margin e-2 >= 0, tight at e=2) and the L6
             pushes t = 0..e-3 (margin e-t-3 >= 0, tight at
             t = e-3) are inside their domains; the push at
             t = e-2 degenerates (block 2 of N(e-2) is the
             singleton (3,3)) giving Y;
      then the final (2,3)... final (1,2) push on Y fires
      with inc 8m+2e-2 (NOT the regime formula) and reaches
      X = ((-1-b,-b),(1-e,1-e),(4,4m-1),(4m+1,4m+1))
      (universal in m on m >= 2, wedge; the same exit shape as
      K2338/K2340's E1b X).  Margins: L5 tight at e=2 (the
      e=1 case is exactly the L5 margin -1: the degeneration
      point), L6 tight at t=e-3
  E1c X-inc identity: the m0-2 total inc == INC + 6m+4b+2e+6
      (all pre-final pushes follow the regime per-step
      formulas at m0-2 -- the degenerate push's inc 2e+2 (or 4
      at e=1) EQUALS the regime formula 2m-4b-8 there, an
      identity -- and only the final push deviates); so the
      anomalous-prefix inc of the quasi group is predicted
      exactly (at (2,1): 180)
  E2  G(b,e,m) block 2 has hi-lo = m-2b-e-7 (identity), so G
      is a valid state iff m >= 2b+e+7 = m0 (given the wedge);
      G valid on the whole global domain (oracle)
  D1  inc telescope (exact polynomial identity, Faulhaber)
  D2  norm identity norm(G) - norm(W) == closed form
  D3  cap algebra 20m - inc == 2[(7-2b-e)m + (b+2)(b+2e+3)];
      FULLY FACTORED intercept (the K2334/35/36/K2340
      pattern, second consecutive); per-(b,e) oracle proofs
      of immortality for both 2 wedge pairs 2b+e <= 7 (each
      universal in m) PLUS the one-line universal algebra
      (positive-monomial intercept); exact death points for
      all windowed wedge pairs with m0 <= 110 (finite sweep of
      the proved identity, disclosed)
  D3b window classification algebra (universal): the
      Gfun-quadratic identity Q - m0*D == Gfun, strict
      decrease in b and in e (on the wedge), the Gfun(5,1)
      corner kill, the exact b in {2,3,4} tables, the 4
      windowed pairs, the NON-existence of one-point windows
      (closest: (4,3), Gfun = 6 = 1.5*D), AND (vii) the
      anomalous-prefix visibility function f(b,e) = cap(m0-2)
      - X-inc = -6b^2-4be-2e^2+2b+4e+46: strictly decreasing in
      b and in e, f(2,1) = 20 >= 0, f(3,1) = -12 < 0, so the
      X prefix state is census-visible ONLY at (2,1) -- the
      quasi group's anomalous prefix is UNIQUELY (2,1),
      universally
  D4  composition margins: m0 minus every lemma's worst-corner
      bound is a nonnegative polynomial on the wedge
      (L7 tight 0, L6 margin 1, L5 margin e)
  D4b loop-range link: the L6 worst corner t = e-2 satisfies
      the r_minus_s link b >= t+2 on the wedge (b-e >= 1),
      and the L4a worst corner t = b-2 satisfies it with
      equality -- the wedge places both loop ranges inside
      their links (integer algebra)
  R1  concrete replay grid (b,e) on the wedge b in [2,12],
      e in [1,min(b-1,11)], m in [m0, m0+30] u {200,500,1000}
      with the PUBLISHED q20_extract.sym_apply: completion,
      final state, per-step incs, total inc, norm telescope
      (0 mismatches); R1b edge m0-1 (3-block state, last inc
      2e+4, TOTAL ON THE RAY LAW) and m0-2 (regime-exit state
      X, last inc 8m+2e-2, total == INC+6m+4b+2e+6, completes
      -- NO stall) on the whole grid
  R2  census biconditional for m in [1,110], every WEDGE (b,e)
      with m0(b,e) <= 110 (2b+e <= 103): membership <=> inc <=
      20m and BFS inc == closed form (published q20 bfs; the
      "<=" direction uses the bfs budget-completeness
      semantics disclosed in README)
  R2b edge census biconditional (finite, disclosed): on the
      R1 grid, the X state at m0-2 is in census(m0-2) <=>
      X-inc <= 20(m0-2) (positive ONLY at (2,1), matching
      D3b (vii)), and the E1 3-block state at m0-1 is in
      census(m0-1) <=> INC(m0-1) <= 20(m0-1) with BFS inc ==
      the closed form (the hole state is inc-on-law in the
      census itself)
  R3  tie-in with the published b4-log.json: the template's 6
      canon groups are ALL on-lattice (count2 == count4 == b,
      count5 = e, wedge); 5 are pure rays with mlo == m0 (the
      census edge law, structural via E2/W2), inc == closed
      form, mhi == predicted (immortal 110 / windowed
      death-1), contiguous, no holes; 1 is the QUASI group
      (2,1) with kind == "quasi", n == 100, mlo == m0-2,
      mhi == 110, holes == [m0-1], n_ray == 99 == 110-m0+1,
      and anomalous_prefix == [[m0-2, X(2,1,m0-2) as concrete
      blocks, 180]] with the state and inc EXACTLY the E1b
      exit state and its replayed total (the machine-checked
      quasi explanation); the visible set == R2's pairs; 0
      off-lattice groups
  R4  off-lattice disclosure probe (FINITE, disclosed as
      computation, no universal claim).  For (b,c,f) in a
      small box with NOT(c = b AND f <= b-1) the grammar
      leaves the lemma chain: c > b fires the (1,2)-loop merge
      at t = b-1 mid-loop (a different regime); c < b stops
      the first (1,2) loop before its merge point; f >= b
      fires the L7 merge at e = b (or worse); recorded, out of
      scope.

Output: prints notes, writes output/b4t6_output.json, final
line B4T6PROOF_OK.  Deterministic; run twice, byte-identical.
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

BHI = 12   # b sweep bound (census footprint: b <= 4)
EHI = 11   # e sweep bound (census footprint: e <= 3)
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
# M1(b) = ((-1-b,-b),(2,m-3-2b),(m-1-2b,4m))  [3 blocks]
M1_FORM = ((C(-1) - Rv(), C(0) - Rv()),
           (C(2), Mv() - C(3) - Rv() * C(2)),
           (Mv() - C(1) - Rv() * C(2), Mv() * C(4)))
# N(t) = ((-1-b,-b),(1-t,1-t),(3,m-4-2b-t),(m-2-2b-t,4m))
N_FORM = ((C(-1) - Rv(), C(0) - Rv()),
          (C(1) - Sv(), C(1) - Sv()),
          (C(3), Mv() - C(4) - Rv() * C(2) - Sv()),
          (Mv() - C(2) - Rv() * C(2) - Sv(), Mv() * C(4)))
# G(b,e) = ((-1-b,-b),(1-e,1-e),(3,m-4-2b-e),(m-2-2b-e,4m))
G_FORM = ((C(-1) - Rv(), C(0) - Rv()),
          (C(1) - Dv(), C(1) - Dv()),
          (C(3), Mv() - C(4) - Rv() * C(2) - Dv()),
          (Mv() - C(2) - Rv() * C(2) - Dv(), Mv() * C(4)))
# inc closed form: (4b+2e+6)m - 2(b+2)(b+2e+3)
#              == (4b+2e+6)m - 2b^2-4be-10b-8e-12
INC_FORM = (Mv() * (Rv() * C(4) + Dv() * C(2) + C(6))
            - C(2) * mpow(Rv(), 2) - C(4) * Rv() * Dv()
            - Rv() * C(10) - Dv() * C(8) - C(12))
# global domain: m >= m0 = 2b+e+7, b >= e+1 (wedge), e >= 1
M0 = Rv() * C(2) + Dv() + C(7)


class DomW(Dom):
    """Wedge domain: m >= B, b >= e+1, e >= elo.  Plan:
    r := d+1+R' (R' a fresh nonneg dummy in slot 1), then
    d := elo+D'.  As in B4T18/K2338/K2340; the published Dom
    blob is subclassed, not modified."""

    def __init__(self, m_bound, elo=1):
        self.m_bound = m_bound
        self.rlo = None
        self.dlo = elo
        self.slo = None
        self.r_minus_s = None
        self.wedge = True

    def plan(self):
        return [(1, Dv() + C(1) + Rv()),
                (2, C(self.dlo) + Dv())]

    def __repr__(self):
        return ("m >= (%s), b >= e+1, e >= %d (wedge)"
                % (self.m_bound, self.dlo))


class DomOff(Dom):
    """Off-wedge probe domain: e >= 1, b = e - u with u >= 0
    (i.e. e >= b, a superset of the off-wedge region).  As in
    B4T18/K2338/K2340."""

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
        return "e >= 1, b <= e (off-wedge probe)"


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


def lemma_L4a():
    """first (1,2) loop: E(t) ->(1,2)-> E(t+1) on m >= b+t+6,
    b >= 1, 0 <= t <= b-2; inc = 2m-2b-4.  No merge (the
    singleton -t-1 would merge into block 0 (-1-b,-1-b) only
    at t = b-1, excluded by the domain link b >= t+2, the Dom
    r_minus_s plan as in B4T30 L4a / B4T18 L4 / K2338 L4 /
    K2340 L4).  The wedge e <= b-1 makes the loop's worst
    corner t = b-2 (the merge is the L4b push)."""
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
        "inc": "2m-2b-4",
        "note": "no merge (needs t = b-1, excluded by b >= t+2); "
                "the merge is the L4b push"}
    note("L4a: first (1,2) loop E(t) ->(1,2)-> E(t+1) proved "
         "on m>=b+t+6, 0<=t<=b-2 (inc 2m-2b-4; no merge via "
         "b >= t+2)")


def lemma_L4b():
    """merge1: E(b-1) ->(1,2)-> M1 on m >= 2b+5, b >= 1;
    inc = 2m-2b-4.  The singleton (1-b,1-b) merges into block
    0 (-1-b,-1-b) with the TIGHT adjacency identity
    -b = (-1-b)+1 (always, an identity)."""
    dom = Dom(m_bound=Rv() * C(2) + C(5), rlo=1)
    orc = Oracle(dom)
    src = subst_state(E_FORM, 3, Rv() - C(1))      # t := b-1
    check_valid(src, orc, "L4b/src")
    inc, st = _push_ok(src, 1, 2, orc, "L4b")
    ok(inc == Mv() * C(2) - Rv() * C(2) - C(4),
       "L4b: merge push inc != 2m-2b-4")
    ok(st == M1_FORM, "L4b: reached %s want %s" % (st, M1_FORM))
    LEMMA_LOG["L4b"] = {
        "domain": "m >= 2b+5, b >= 1", "step": "(1,2)",
        "maps": "E(b-1) -> M1", "inc": "2m-2b-4",
        "note": "the singleton (1-b,1-b) merges into block 0 "
                "(-1-b,-1-b) with the TIGHT identity "
                "-b = (-1-b)+1"}
    note("L4b: merge1 E(b-1) ->(1,2)-> M1 proved on m>=2b+5 "
         "(inc 2m-2b-4; tight merge into block 0)")


def lemma_L5():
    """mid2: M1 ->(1,1)-> N(0) on m >= 2b+7, b >= 1;
    inc = 2m-4b-8.  The second (1,1) push: x = 2 -> 1 (the new
    singleton (1,1), separated from block 0 hi -b by the gap
    b+1 >= 2), y = m-3-2b -> m-2-2b (extends block 2 down
    TIGHTLY: m-2-2b = (m-1-2b)-1, an identity); block 1
    shrinks to [3, m-4-2b]."""
    dom = Dom(m_bound=Rv() * C(2) + C(7), rlo=1)
    orc = Oracle(dom)
    check_valid(M1_FORM, orc, "L5/src")
    inc, st = _push_ok(M1_FORM, 1, 1, orc, "L5")
    ok(inc == Mv() * C(2) - Rv() * C(4) - C(8),
       "L5: (1,1) push inc != 2m-4b-8")
    tgt = subst_state(N_FORM, 3, C(0))
    ok(st == tgt, "L5: reached %s want %s" % (st, tgt))
    LEMMA_LOG["L5"] = {
        "domain": "m >= 2b+7, b >= 1", "step": "(1,1)",
        "maps": "M1 -> N(0)", "inc": "2m-4b-8",
        "note": "the SECOND (1,1) push; block2/3 adjacency is "
                "a tight identity"}
    note("L5: mid2 M1 ->(1,1)-> N(0) proved on m>=2b+7 (inc "
         "2m-4b-8; the second (1,1) push)")


def lemma_L6():
    """second (1,2) loop: N(t) ->(1,2)-> N(t+1) on
    m >= 2b+t+8, b >= t+2, t >= 0; inc = 2m-4b-8 (independent
    of t).  The wandering singleton (1-t,1-t) does NOT merge
    into block 0 (-1-b,-b) on this domain (merge would need
    t = b-1 or t = b+2, both excluded by b >= t+2); the SAME
    r_minus_s link as L4a -- the first template in the series
    whose two loop-relative no-merge links are IDENTICAL
    (contrast K2339's three isomorphic r_minus_s loops and
    K2340's d_minus_s pair)."""
    dom = Dom(m_bound=Rv() * C(2) + Sv() + C(8),
              r_minus_s=2, slo=0)
    orc = Oracle(dom)
    check_valid(N_FORM, orc, "L6/src")
    inc, st = _push_ok(N_FORM, 1, 2, orc, "L6")
    ok(inc == Mv() * C(2) - Rv() * C(4) - C(8),
       "L6: (1,2) push inc != 2m-4b-8")
    tgt = subst_state(N_FORM, 3, Sv() + C(1))
    ok(st == tgt, "L6: reached %s want %s" % (st, tgt))
    LEMMA_LOG["L6"] = {
        "domain": "m >= 2b+t+8, b >= t+2, t >= 0",
        "step": "(1,2)", "maps": "N(t) -> N(t+1)",
        "inc": "2m-4b-8",
        "note": "no merge (needs t = b-1 or b+2, excluded by "
                "b >= t+2); the SAME r_minus_s link as L4a -- "
                "the first pair of IDENTICAL loop-relative "
                "no-merge links in the series"}
    note("L6: second (1,2) loop N(t) ->(1,2)-> N(t+1) proved "
         "on m>=2b+t+8, b>=t+2 (inc 2m-4b-8; no merge via the "
         "SAME r_minus_s link as L4a)")


def lemma_L7():
    """merge2: N(e-1) ->(1,2)-> G on m >= 2b+e+7 = m0
    (TIGHT), b >= e+1 (DomW); inc = 2m-4b-8.  The singleton
    (2-e,2-e) does NOT merge into block 0 (-1-b,-b) exactly
    on the wedge: the merge fires at e = b (the adjacency
    1-e = -b+1), which the wedge excludes; the output block 2
    [3, m-4-2b-e] has hi-lo = m-2b-e-7 >= 0 exactly on the
    global domain -- the domain corner IS the global m0."""
    dom = DomW(m_bound=M0, elo=1)
    orc = Oracle(dom)
    src = subst_state(N_FORM, 3, Dv() - C(1))      # t := e-1
    check_valid(src, orc, "L7/src")
    inc, st = _push_ok(src, 1, 2, orc, "L7")
    ok(inc == Mv() * C(2) - Rv() * C(4) - C(8),
       "L7: merge push inc != 2m-4b-8")
    ok(st == G_FORM, "L7: reached %s want %s" % (st, G_FORM))
    LEMMA_LOG["L7"] = {
        "domain": "m >= 2b+e+7 = m0 (tight), b >= e+1, e >= 1",
        "step": "(1,2)", "maps": "N(e-1) -> G",
        "inc": "2m-4b-8",
        "note": "NO merge into block 0 exactly on the wedge "
                "(the merge fires at e = b, W2); the domain "
                "corner is exactly the global m0"}
    note("L7: merge2 N(e-1) ->(1,2)-> G proved on "
         "m>=2b+e+7=m0 (TIGHT), wedge (inc 2m-4b-8; no merge "
         "exactly on the wedge)")


def lemma_W1():
    """Wedge validity: G(b,e) is a valid block state for all
    b >= e+1 >= 2 and m >= 2b+e+7 (DomW)."""
    orc = Oracle(DomW(m_bound=M0, elo=1))
    check_valid(G_FORM, orc, "W1/G")
    LEMMA_LOG["W1"] = {
        "domain": "b >= e+1, e >= 1, m >= 2b+e+7",
        "claim": "G(b,e,m) is a valid block state on the whole "
                 "wedge domain (oracle via the DomW plan, as "
                 "in B4T18/K2338/K2340)"}
    note("W1: G(b,e,m) valid on the wedge b>=e+1, e>=1, "
         "m>=2b+e+7 (DomW wedge plan)")


def lemma_W2():
    """Off-wedge invalidity: e >= b  =>  the block0/block1 gap
    b+1-e <= 1 < 2, so G is NOT a valid block state for ANY m
    (the gap is m-free; at e = b the would-be blocks 0/1 are
    adjacent -- the L7 merge fires -- and at e >= b+1 the
    ordering is violated).  The census wedge of this template
    is STRUCTURAL (a theorem), and DOUBLY so: it is also the
    L7 no-merge point and it places the L6 loop range
    t <= e-2 <= b-3 inside the r_minus_s link (checked in
    D4b)."""
    orc = Oracle(DomOff())
    gap = G_FORM[1][0] - G_FORM[0][1]      # (1-e)-(-b) = b+1-e
    ok(gap == Rv() - Dv() + C(1),
       "W2: gap polynomial != b+1-e")
    ok(orc.le(gap, C(1)),
       "W2: gap b+1-e > 1 somewhere on e >= b")
    ok(all(e[0] == 0 for e in gap.c),
       "W2: gap is not m-free")
    LEMMA_LOG["W2"] = {
        "domain": "e >= 1, b <= e (off-wedge probe, m-free)",
        "claim": "gap b+1-e <= 1 < 2, so G is not a valid "
                 "block state for ANY m when e >= b; the "
                 "census lattice wedge e <= b-1 is structural, "
                 "and DOUBLY structural (also the L7 no-merge "
                 "point and the L6 range link, D4b)"}
    note("W2: off-wedge e>=b => gap b+1-e <= 1 < 2 => G "
         "invalid for all m (universal; the census wedge is a "
         "theorem, doubly structural)")


def lemma_E1():
    """Edge m = 2b+e+6 = m0-1: the last (1,2) push (acting on
    N(e-1)) completes (no skip) but annihilates BOTH block 1
    (the singleton (2-e,2-e)) AND block 2 (the singleton
    (3,3)); the reached state is the 3-block state
    ((-1-b,-b),(1-e,1-e),(4,4m)) with last inc 2e+4.  All
    earlier pushes are inside their lemma domains (the L6
    margin at the corner t = e-2 is exactly 0, TIGHT; the L5
    margin is e-1, tight at e = 1)."""
    orc = Oracle(DomW(m_bound=C(0), elo=1))
    src = subst_state(N_FORM, 3, Dv() - C(1))      # t := e-1
    src = subst_state(src, 0, Rv() * C(2) + Dv() + C(6))  # m0-1
    check_valid(src, orc, "E1/src")
    x = src[1][0]
    y = src[2][1]
    ok(x == C(2) - Dv() and y == C(3),
       "E1: block1/block2 of N(e-1) at m=m0-1 are not the "
       "singletons (2-e,2-e)/(3,3)")
    inc, st = _push_ok(src, 1, 2, orc, "E1")
    ok(inc == Dv() * C(2) + C(4), "E1: edge push inc != 2e+4")
    tgt = ((C(-1) - Rv(), C(0) - Rv()),
           (C(1) - Dv(), C(1) - Dv()),
           (C(4), (Rv() * C(2) + Dv() + C(6)) * C(4)))
    ok(st == tgt, "E1: reached %s want %s" % (st, tgt))
    ok(len(st) == 3, "E1: edge final state is not 3-block")
    LEMMA_LOG["E1"] = {
        "domain": "m = 2b+e+6, b >= e+1, e >= 1",
        "step": "(1,2)", "maps":
        "N(e-1) -> ((-1-b,-b),(1-e,1-e),(4,4m))",
        "inc": "2e+4",
        "note": "completes (no skip); block1 AND block2 "
                "vanish (both singletons at the corner); the "
                "3-block state is the census HOLE of the "
                "quasi group (outside the 4-block universe)"}
    note("E1: edge m=2b+e+6 proved: the grammar completes but "
         "block1 and block2 annihilate; reached state is the "
         "3-block ((-1-b,-b),(1-e,1-e),(4,4m)), last inc "
         "2e+4")


def lemma_E1c():
    """E1c: the identity 2e+4 == 2m-4b-8 at m = m0-1, so the
    E1 edge total inc equals the ray-law closed form: the
    census hole state is inc-ON-law (at (2,1): 120 = 16*11-56,
    matching the published census BFS inc)."""
    last_regime = Mv() * C(2) - Rv() * C(4) - C(8)
    at_edge = subst(last_regime, 0, Rv() * C(2) + Dv() + C(6))
    ok(at_edge == Dv() * C(2) + C(4),
       "E1c: 2m-4b-8 at m0-1 != 2e+4")
    CHECKS[0] += 1
    LEMMA_LOG["E1c"] = {
        "domain": "m = 2b+e+6 (symbolic)",
        "claim": "the regime per-step formula 2m-4b-8 equals "
                 "the edge last-inc 2e+4 at m = m0-1, so the "
                 "E1 total inc == the ray-law closed form "
                 "(the hole state is inc-on-law)"}
    note("E1c: identity 2m-4b-8 == 2e+4 at m=m0-1 proved: the "
         "E1 edge total inc is ON the ray law (the census "
         "hole state is inc-on-law)")


# Y = ((-1-b,-b),(2-e,2-e),(4,4m))  [3 blocks]
Y_FORM = ((C(-1) - Rv(), C(0) - Rv()),
          (C(2) - Dv(), C(2) - Dv()),
          (C(4), Mv() * C(4)))
# X = ((-1-b,-b),(1-e,1-e),(4,4m-1),(4m+1,4m+1))  [4 blocks]
X_FORM = ((C(-1) - Rv(), C(0) - Rv()),
          (C(1) - Dv(), C(1) - Dv()),
          (C(4), Mv() * C(4) - C(1)),
          (Mv() * C(4) + C(1), Mv() * C(4) + C(1)))


def lemma_E1b():
    """Edge m = 2b+e+5 = m0-2: NO stall; the grammar EXITS the
    family regime.  Two cases converge to
    Y = ((-1-b,-b),(2-e,2-e),(4,4m)):
      e = 1:  the (1,1) push degenerates (block 1 of M1 is
              [2,3] at m = 2b+6; the push fires and empties
              it), giving Y;
      e >= 2: L5 (margin e-2 >= 0, tight at e=2) and the L6
              pushes t = 0..e-3 (margin e-t-3 >= 0, tight at
              t = e-3) are inside their domains; the push at
              t = e-2 degenerates (block 2 of N(e-2) is the
              singleton (3,3)), giving Y;
    then the final (1,2) push on Y fires with inc 8m+2e-2
    (NOT the regime formula) and reaches
    X = ((-1-b,-b),(1-e,1-e),(4,4m-1),(4m+1,4m+1)) -- the
    same exit shape as K2338/K2340's E1b X, and EXACTLY the
    published anomalous-prefix member of the quasi (2,1) group
    (state and inc).  The e=1 case is exactly the L5 margin
    -1 (the degeneration point)."""
    # ---- case e = 1: the (1,1) push at m = 2b+6 ----
    orc1 = Oracle(Dom(m_bound=C(0), rlo=2))
    src1 = subst_state(M1_FORM, 0, Rv() * C(2) + C(6))  # 2b+6
    check_valid(src1, orc1, "E1b/e1/src")
    x = src1[1][0]
    y = src1[1][1]
    ok(x == C(2) and y == C(3),
       "E1b: block1 of M1 at m=2b+6 (e=1) is not [2,3]")
    _inc1, st1 = _push_ok(src1, 1, 1, orc1, "E1b/e1")
    tgt1 = subst_state(subst_state(Y_FORM, 2, C(1)), 0,
                       Rv() * C(2) + C(6))
    ok(st1 == tgt1, "E1b/e1: reached %s want %s" % (st1, tgt1))
    # ---- case e >= 2: the push at t = e-2 ----
    orc2 = Oracle(DomW(m_bound=C(0), elo=2))
    src2 = subst_state(N_FORM, 3, Dv() - C(2))       # t := e-2
    src2 = subst_state(src2, 0, Rv() * C(2) + Dv() + C(5))  # m0-2
    check_valid(src2, orc2, "E1b/ege2/src")
    x = src2[1][0]
    y = src2[2][1]
    ok(x == C(3) - Dv() and y == C(3),
       "E1b: block2 of N(e-2) at m=m0-2 is not the singleton "
       "(3,3)")
    _inc2, st2 = _push_ok(src2, 1, 2, orc2, "E1b/ege2")
    tgt2 = subst_state(Y_FORM, 0, Rv() * C(2) + Dv() + C(5))
    ok(st2 == tgt2, "E1b/ege2: reached %s want %s" % (st2, tgt2))
    # ---- the final push: Y ->(1,2)-> X, universal in m ----
    # (Y is a valid state on the wedge for all m >= 2 and the
    # push completes for all m >= 2: block 2 [4,4m] is
    # nonempty; the push inc 8m+2e-2 is NOT the regime formula
    # 2m-4b-8 -- this is the regime exit -- so the edge claim
    # at m = m0-2 is the specialization of a universal step)
    orc3 = Oracle(DomW(m_bound=C(2), elo=1))
    check_valid(Y_FORM, orc3, "E1b/final/src")
    inc3, st3 = _push_ok(Y_FORM, 1, 2, orc3, "E1b/final")
    ok(inc3 == Mv() * C(8) + Dv() * C(2) - C(2),
       "E1b: final push inc != 8m+2e-2")
    ok(st3 == X_FORM, "E1b/final: reached %s want %s"
       % (st3, X_FORM))
    # ---- margins of the earlier pushes at m = m0-2 ----
    def _nonneg(p):
        q = subst(p, 1, C(2) + Rv())   # b >= 2 (wedge corner)
        q = subst(q, 2, C(1) + Dv())  # e >= 1
        return all(v >= 0 for v in q.c.values())
    # L4a margin at corner t = b-2: (m0-2)-(b+b-2+6) = e+1
    marg_L4a = (Rv() * C(2) + Dv() + C(5)) - (
        Rv() + (Rv() - C(2)) + C(6))
    ok(marg_L4a == Dv() + C(1) and _nonneg(marg_L4a),
       "E1b: L4a margin at m0-2 is not e+1 >= 0")
    # L4b margin: (m0-2)-(2b+5) = e >= 0
    marg_L4b = (Rv() * C(2) + Dv() + C(5)) - (
        Rv() * C(2) + C(5))
    ok(marg_L4b == Dv(),
       "E1b: L4b margin at m0-2 is not e")
    # L5 margin: (m0-2)-(2b+7) = e-2 >= 0 for e >= 2 (the
    # e = 1 case is exactly this margin at -1: the
    # degeneration)
    marg_L5 = (Rv() * C(2) + Dv() + C(5)) - (
        Rv() * C(2) + C(7))
    ok(marg_L5 == Dv() - C(2),
       "E1b: L5 margin at m0-2 is not e-2 (tight at e=2; the "
       "e=1 case is the degeneration)")
    # L6 margin at push t: (m0-2)-(2b+t+8) = e-t-3 >= 0
    # for t <= e-3 (worst t = e-3 gives 0, TIGHT)
    marg_L6 = Dv() - Sv() - C(3)
    ok(subst(marg_L6, 3, Dv() - C(3)) == C(0),
       "E1b: L6 margin at t=e-3 is not exactly 0 (tight)")
    LEMMA_LOG["E1b"] = {
        "domain": "m = 2b+e+5, b >= e+1, e >= 1",
        "step": "(1,2) (final)", "maps":
        "Y(b,e,m) -> X(b,e,m) (regime exit, NO stall)",
        "inc": "8m+2e-2",
        "note": "two cases converge to Y (e=1: the (1,1) push "
                "empties block 1; e>=2: the t=e-2 push empties "
                "block 2); the final push inc is NOT the "
                "regime formula (the exit); margins: L4a e+1, "
                "L4b e, L5 tight at e=2 (e=1 degenerates), L6 "
                "tight at t=e-3; X is EXACTLY the published "
                "anomalous-prefix member of the quasi (2,1) "
                "group"}
    note("E1b: edge m=2b+e+5 proved: NO stall; two cases "
         "converge to Y and the final push reaches the "
         "regime-exit state X with last inc 8m+2e-2 (the same "
         "exit shape as K2338/K2340 E1b; X is exactly the "
         "quasi group's anomalous prefix)")


def lemma_E1c2():
    """E1c2 (the X-inc identity): at m = m0-2 every push
    except the final one follows the regime per-step formula
    (the degenerate push's inc -- 4 at e = 1, 2e+2 at
    e >= 2 -- EQUALS the regime formula 2m-4b-8 there, an
    identity), so the X-state total inc is
        INC(b,e,m) + 6m + 4b + 2e + 6
    (an identity; at (2,1), m=10: 104 + 60+8+2+6 = 180, the
    published anomalous-prefix inc)."""
    # degenerate inc == regime formula at m0-2 (both cases)
    regime = Mv() * C(2) - Rv() * C(4) - C(8)
    at_m0m2 = subst(regime, 0, Rv() * C(2) + Dv() + C(5))
    ok(at_m0m2 == Dv() * C(2) + C(2),
       "E1c2: 2m-4b-8 at m0-2 != 2e+2 (the e>=2 degenerate "
       "push inc)")
    CHECKS[0] += 1
    ok(subst(at_m0m2, 2, C(1)) == C(4),
       "E1c2: 2m-4b-8 at m0-2 (e=1) != 4 (the e=1 degenerate "
       "push inc)")
    CHECKS[0] += 1
    # X-total identity: INC + 6m+4b+2e+6
    xtotal = INC_FORM + Mv() * C(6) + Rv() * C(4) + Dv() * C(2) \
        + C(6)
    at_edge = subst(xtotal, 0, Rv() * C(2) + Dv() + C(5))
    want = ((Rv() * C(4) + Dv() * C(2) + C(6))
            * (Rv() * C(2) + Dv() + C(5))
            - C(2) * mpow(Rv(), 2) - C(4) * Rv() * Dv()
            - Rv() * C(10) - Dv() * C(8) - C(12)
            + (Rv() * C(2) + Dv() + C(5)) * C(6)
            + Rv() * C(4) + Dv() * C(2) + C(6))
    ok(at_edge == want,
       "E1c2: X-total identity substitution mismatch")
    CHECKS[0] += 1
    # concrete spot check (2,1): 180
    ok(subst(subst(at_edge, 1, C(2)), 2, C(1)) == C(180),
       "E1c2: X-total at (2,1) != 180 (the published "
       "anomalous-prefix inc)")
    CHECKS[0] += 1
    LEMMA_LOG["E1c2"] = {
        "domain": "m = 2b+e+5 (symbolic)",
        "claim": "the X-state total inc == INC + 6m+4b+2e+6 "
                 "(the degenerate push's inc EQUALS the regime "
                 "formula at m0-2; only the final push "
                 "deviates); at (2,1): 180, the published "
                 "anomalous-prefix inc"}
    note("E1c2: X-inc identity proved: X-total == INC+6m+4b+2e"
         "+6 (at (2,1): 180, the published anomalous-prefix "
         "inc)")


def lemma_E2():
    """G(b,e,m) block 2 has hi-lo = m-2b-e-7 (identity), so
    (given the wedge) G is a valid state iff
    m >= 2b+e+7 = m0; G valid on the whole global domain
    (oracle; W1)."""
    lo = G_FORM[2][0]
    hi = G_FORM[2][1]
    ok(hi - lo == Mv() - Rv() * C(2) - Dv() - C(7),
       "E2: block2 hi-lo != m-2b-e-7")
    ok(subst(hi - lo, 0, Rv() * C(2) + Dv() + C(6)) == C(-1),
       "E2: block2 hi-lo at m0-1 != -1")
    LEMMA_LOG["E2"] = {
        "domain": "b >= e+1, e >= 1 (symbolic in m)",
        "claim": "block2 hi-lo == m-2b-e-7, so G is a valid "
                 "state iff m >= 2b+e+7 = m0; G valid on the "
                 "whole global domain (oracle, W1)"}
    note("E2: G(b,e,m) valid iff m >= 2b+e+7 (block2 hi-lo "
         "identity m-2b-e-7; the census edge law mlo(ray) == m0 "
         "is structural)")


def part_D1():
    """D1: inc telescope == closed form."""
    seed = Mv() * C(2)
    bpart = sum_shift(Rv(), Mv() * C(2), C(0), 3)
    mid1 = Mv() * C(2) - Rv() * C(2) - C(4)
    loop1 = sum_shift(Rv(), Mv() * C(2) - Rv() * C(2) - C(4),
                      C(0), 3)
    tail = sum_shift(Dv() + C(1),
                     Mv() * C(2) - Rv() * C(4) - C(8), C(0), 3)
    ok(seed + bpart + mid1 + loop1 + tail == INC_FORM,
       "D1: telescope != closed form")
    CHECKS[0] += 1
    note("D1: inc telescope 2m + 2m*b + (2m-2b-4) + "
         "(2m-2b-4)*b + (2m-4b-8)*(e+1) == (4b+2e+6)m - "
         "2(b+2)(b+2e+3) verified as an exact polynomial "
         "identity")


def part_D2():
    """D2: norm identity (inc is a state function)."""
    ok(norm_state(G_FORM) - NORM_W == INC_FORM,
       "D2: norm(G)-norm(W) != closed form")
    CHECKS[0] += 1
    note("D2: norm identity norm(G(b,e,m)) - norm(W(m)) == inc "
         "closed form verified (independent of D1; inc is the "
         "state function, so census membership reduces to "
         "inc <= 20m)")


def _Qpoly(b, e):
    return (b + 2) * (b + 2 * e + 3)


def _Dden(b, e):
    return 2 * b + e - 7


def _death_star(b, e):
    """Last visible m (windowed): floor(Q/D)."""
    return _Qpoly(b, e) // _Dden(b, e)


def part_D3():
    """D3: cap algebra + immortality oracle proofs + death
    sweep."""
    gap = Mv() * C(20) - INC_FORM
    ok(gap == (C(7) - Rv() * C(2) - Dv()) * Mv() * C(2)
       + (Rv() + C(2)) * (Rv() + Dv() * C(2) + C(3)) * C(2),
       "D3: cap gap != 2[(7-2b-e)m + (b+2)(b+2e+3)]")
    CHECKS[0] += 1
    # fully-factored disclosure: the HALVED intercept
    # Q = (b+2)(b+2e+3) factors into linear forms -- the
    # K2334/35/36 pattern, the SECOND consecutive
    # fully-factored return after K2340; the death law below
    # uses this Q
    intercept = (Rv() + C(2)) * (Rv() + Dv() * C(2) + C(3))
    ok(intercept == (Rv() + C(2)) * (Rv() + Dv() * C(2) + C(3)),
       "D3: intercept factorization identity")
    CHECKS[0] += 1
    # one-line universal algebra: the intercept polynomial has
    # all POSITIVE monomials on b >= 2, e >= 1, so immortality
    # reduces to the slope 2(7-2b-e) >= 0 iff 2b+e <= 7.
    shifted = subst(intercept, 1, C(2) + Rv())
    shifted = subst(shifted, 2, C(1) + Dv())
    ok(all(v > 0 for v in shifted.c.values()),
       "D3: intercept not strictly positive on b>=2, e>=1")
    CHECKS[0] += 1
    # immortality: both 2 wedge pairs 2b+e <= 7, each proved
    # universal in m on m >= m0(b,e) by the corner oracle.
    immortals = []
    for b in range(2, BHI + 1):
        for e in range(1, min(b, EHI + 1)):
            if b < e + 1:
                continue
            if 2 * b + e <= 7:
                g = subst(subst(gap, 1, C(b)), 2, C(e))
                orc = Oracle(Dom(m_bound=C(2 * b + e + 7)))
                ok(orc.ge(g, C(0)),
                   "D3: immortal (%d,%d) gap < 0 somewhere"
                   % (b, e))
                CHECKS[0] += 1
                immortals.append((b, e))
    ok(len(immortals) == 2, "D3: immortal pair count != 2")
    CHECKS[0] += 1
    # windowed: exact death points (finite sweep of the proved
    # identity over every wedge (b,e) with m0 <= 110,
    # disclosed)
    windows = {}
    n_empty = 0
    for b in range(2, 52):
        for e in range(1, b):
            if 2 * b + e + 7 > 110:
                continue
            if 2 * b + e <= 7:
                windows[(b, e)] = "immortal"
                continue
            mstar = _death_star(b, e)
            incf = lambda mm: (4 * b + 2 * e + 6) * mm - (
                2 * (b + 2) * (b + 2 * e + 3))
            ok(incf(mstar) <= 20 * mstar,
               "D3: (%d,%d) gap(m*) < 0" % (b, e))
            CHECKS[0] += 1
            ok(incf(mstar + 1) > 20 * (mstar + 1),
               "D3: (%d,%d) gap(m*+1) >= 0" % (b, e))
            CHECKS[0] += 1
            windows[(b, e)] = mstar
            if mstar < 2 * b + e + 7:
                n_empty += 1
    n_win_sweep = sum(1 for v in windows.values()
                      if v != "immortal")
    note("D3: cap algebra proved: 20m-inc == 2[(7-2b-e)m + "
         "(b+2)(b+2e+3)] -- FULLY FACTORED (the intercept "
         "factors into linear forms (b+2)(b+2e+3); the "
         "K2334/35/36 pattern, the SECOND consecutive "
         "fully-factored return after K2340); immortality of "
         "both 2 wedge pairs 2b+e <= 7 proved universal in m "
         "(per-pair oracle PLUS the one-line positive-monomial "
         "intercept algebra); exact death points m* = "
         "floor(Q/D) verified for all %d windowed wedge pairs "
         "with m0 <= 110, of which %d have an EMPTY window "
         "(m* < m0, invisible; finite sweep of the proved "
         "identity, disclosed)" % (n_win_sweep, n_empty))
    return windows


def part_D3b():
    """D3b: window classification algebra (universal) +
    (vii) the anomalous-prefix visibility function.

    With D = 2b+e-7 > 0, Q = (b+2)(b+2e+3), m0 = 2b+e+7:
      visible iff m <= Q/D = m0 + Gfun/D with
      Gfun = Q - m0*D = -3b^2-2be-e^2+5b+4e+55,
    so the window is [m0, m0+floor(Gfun/D)] (nonempty iff
    Gfun >= 0) and is a SINGLETON iff 0 <= Gfun < D.
    (i)    Gfun strictly decreasing in b: increment
           -6b-2e+2 < 0 on b,e >= 1;
    (ii)   Gfun strictly decreasing in e ON THE WEDGE:
           increment -2b-2e+3 < 0 on b >= e+1 >= 2;
    (iii)  b >= 5: Gfun(b,e) <= Gfun(b,1) <= Gfun(5,1) = -2
           < 0, so ALL windows empty;
    (iv)   the exact tables for b in {2,3,4} (the wedge)
           give exactly 2 immortal + 4 windowed pairs;
    (v)    NO one-point window exists (0 <= Gfun < D fails
           for every windowed pair; the closest is (4,3) with
           Gfun = 6 = 1.5*D);
    (vi)   the 2-point window of (4,3) is the SHORTEST window
           of the template series so far;
    (vii)  the anomalous-prefix visibility function
           f(b,e) = cap(m0-2) - X-inc = -6b^2-4be-2e^2+2b+4e+46
           is strictly decreasing in b (increment
           -12b-4e-4 < 0) and in e (increment -4b-4e+2 < 0 on
           b >= 2, e >= 1); on the wedge the corner is (2,1)
           with f = 20 >= 0 and f(3,1) = -12 < 0 kills
           b >= 3, so the X prefix state is census-visible ONLY
           at (2,1) -- the quasi group's anomalous prefix is
           UNIQUELY (2,1), universally.
    """
    # identity Q - m0*D == Gfun (symbolic)
    Qf = (Rv() + C(2)) * (Rv() + Dv() * C(2) + C(3))
    Gf = (C(-3) * mpow(Rv(), 2) - C(2) * Rv() * Dv()
          - mpow(Dv(), 2) + Rv() * C(5) + Dv() * C(4) + C(55))
    ok(Qf - M0 * (Rv() * C(2) + Dv() - C(7)) == Gf,
       "D3b: Q - m0*D != Gfun")
    CHECKS[0] += 1
    # (i) strict decrease in b (universal)
    diff_b = subst(Gf, 1, Rv() + C(1)) - Gf
    ok(diff_b == C(-6) * Rv() - Dv() * C(2) + C(2),
       "D3b: Gfun(b+1,e)-Gfun(b,e) != -6b-2e+2")
    neg = diff_b * C(-1)
    sh = subst(subst(neg, 1, C(1) + Rv()), 2, C(1) + Dv())
    ok(all(v > 0 for v in sh.c.values()),
       "D3b: Gfun not strictly decreasing in b on b,e >= 1")
    CHECKS[0] += 1
    # (ii) strict decrease in e ON THE WEDGE (universal)
    diff_e = subst(Gf, 2, Dv() + C(1)) - Gf
    ok(diff_e == C(-2) * Rv() - Dv() * C(2) + C(3),
       "D3b: Gfun(b,e+1)-Gfun(b,e) != -2b-2e+3")
    neg2 = diff_e * C(-1)
    # wedge plan: b := e+1+R', e := 1+D'
    sh2 = subst(subst(neg2, 1, Dv() + C(1) + Rv()), 2,
                C(1) + Dv())
    ok(all(v > 0 for v in sh2.c.values()),
       "D3b: Gfun not strictly decreasing in e on the wedge")
    CHECKS[0] += 1
    # (iii) the b >= 5 corner: Gfun(5,1) = -2 < 0
    g51 = subst(subst(Gf, 1, C(5)), 2, C(1))
    ok(g51 == C(-2),
       "D3b: Gfun(5,1) != -2")
    CHECKS[0] += 1
    # (iv) exact tables for b in {2,3,4} (the wedge)
    immortal = []
    windowed = []
    for b in (2, 3, 4):
        for e in range(1, b):
            Gv = _Qpoly(b, e) - (2 * b + e + 7) * _Dden(b, e)
            ok(Gv == (-3 * b * b - 2 * b * e - e * e
                     + 5 * b + 4 * e + 55),
               "D3b: table Gfun mismatch at (%d,%d)" % (b, e))
            CHECKS[0] += 1
            if _Dden(b, e) <= 0:
                immortal.append((b, e))
            elif Gv >= 0:
                windowed.append((b, e, Gv, _Dden(b, e)))
    ok(immortal == [(2, 1), (3, 1)],
       "D3b: immortal table != [(2,1),(3,1)]: %s"
       % (immortal,))
    CHECKS[0] += 1
    ok(windowed == [(3, 2, 35, 1), (4, 1, 22, 2),
                    (4, 2, 15, 3), (4, 3, 6, 4)],
       "D3b: windowed table != the exact 4 pairs: %s"
       % (windowed,))
    CHECKS[0] += 1
    # (v) no one-point window
    for (b, e, Gv, Dv_) in windowed:
        ok(not (0 <= Gv < Dv_),
           "D3b: one-point window at (%d,%d)" % (b, e))
        CHECKS[0] += 1
    # (vi) the shortest window: (4,3) len 2
    ok(windowed[-1] == (4, 3, 6, 4) and 6 // 4 == 1,
       "D3b: (4,3) is not the 2-point window")
    CHECKS[0] += 1
    # (vii) the anomalous-prefix visibility function f
    # f == cap(m0-2) - Xtotal(m0-2) (symbolic identity)
    Xtot = INC_FORM + Mv() * C(6) + Rv() * C(4) + Dv() * C(2) \
        + C(6)
    m0m2 = Rv() * C(2) + Dv() + C(5)
    f_id = (m0m2 * C(20)) - subst(Xtot, 0, m0m2)
    fpoly = (C(-6) * mpow(Rv(), 2) - C(4) * Rv() * Dv()
             - C(2) * mpow(Dv(), 2) + Rv() * C(2)
             + Dv() * C(4) + C(46))
    ok(f_id == fpoly,
       "D3b: cap(m0-2) - X-inc != f(b,e) = "
       "-6b^2-4be-2e^2+2b+4e+46")
    CHECKS[0] += 1
    # f strictly decreasing in b (universal on b,e >= 1)
    fdiff_b = subst(fpoly, 1, Rv() + C(1)) - fpoly
    ok(fdiff_b == C(-12) * Rv() - Dv() * C(4) - C(4),
       "D3b: f(b+1,e)-f(b,e) != -12b-4e-4")
    shf = subst(subst(fdiff_b * C(-1), 1, C(1) + Rv()), 2,
                C(1) + Dv())
    ok(all(v > 0 for v in shf.c.values()),
       "D3b: f not strictly decreasing in b on b,e >= 1")
    CHECKS[0] += 1
    # f strictly decreasing in e (universal on b >= 2, e >= 1)
    fdiff_e = subst(fpoly, 2, Dv() + C(1)) - fpoly
    ok(fdiff_e == C(-4) * Rv() - Dv() * C(4) + C(2),
       "D3b: f(b,e+1)-f(b,e) != -4b-4e+2")
    shf2 = subst(subst(fdiff_e * C(-1), 1, C(2) + Rv()), 2,
                 C(1) + Dv())
    ok(all(v > 0 for v in shf2.c.values()),
       "D3b: f not strictly decreasing in e on b>=2, e>=1")
    CHECKS[0] += 1
    # the wedge corner values: f(2,1) = 20 >= 0 (visible),
    # f(3,1) = -12 < 0 (kills b >= 3; b = 2 forces e = 1)
    f21 = subst(subst(fpoly, 1, C(2)), 2, C(1))
    f31 = subst(subst(fpoly, 1, C(3)), 2, C(1))
    ok(f21 == C(20), "D3b: f(2,1) != 20")
    CHECKS[0] += 1
    ok(f31 == C(-12), "D3b: f(3,1) != -12")
    CHECKS[0] += 1
    note("D3b: window classification PROVED universal: window "
         "= [m0, m0+floor(Gfun/D)] with Gfun = "
         "-3b^2-2be-e^2+5b+4e+55, nonempty iff Gfun >= 0, "
         "singleton iff 0 <= Gfun < D; Gfun strictly "
         "decreasing in b (-6b-2e+2) and in e on the wedge "
         "(-2b-2e+3); Gfun(5,1) = -2 kills b >= 5; the exact "
         "b in {2,3,4} tables give exactly 2 immortal pairs "
         "((2,1),(3,1)) and 4 windowed pairs ((3,2) len 36, "
         "(4,1) len 12, (4,2) len 6, (4,3) len 2 -- the "
         "SHORTEST window of the series so far) and NO "
         "one-point window (closest: (4,3) with Gfun = 6 = "
         "1.5*D); AND (vii) the anomalous-prefix visibility "
         "function f = cap(m0-2) - X-inc = "
         "-6b^2-4be-2e^2+2b+4e+46 is strictly decreasing in b "
         "and e with f(2,1) = 20 >= 0 and f(3,1) = -12 < 0, so "
         "the X prefix state is census-visible ONLY at (2,1) "
         "-- the quasi group's anomalous prefix is UNIQUELY "
         "(2,1), universally")


def part_D4():
    """D4: composition margins: m0 minus every lemma's
    worst-corner bound is a nonnegative polynomial on the
    wedge b >= e+1 >= 2 (L7 tight 0, L6 margin 1, L5 margin
    e)."""
    def _nonneg(p):
        q = subst(p, 1, C(2) + Rv())   # b >= 2 (wedge corner)
        q = subst(q, 2, C(1) + Dv())  # e >= 1
        return all(v >= 0 for v in q.c.values())
    margins = {
        "L1": M0 - C(4),
        "L2@t=b-1": M0 - (Rv() + C(3)),
        "L3": M0 - (Rv() + C(5)),
        "L4a@t=b-2": M0 - (Rv() * C(2) + C(4)),
        "L4b": M0 - (Rv() * C(2) + C(5)),
        "L5": M0 - (Rv() * C(2) + C(7)),
        "L6@t=e-2": M0 - (Rv() * C(2) + Dv() + C(6)),
        "L7": M0 - M0,
    }
    for k, v in margins.items():
        ok(_nonneg(v), "D4: margin %s negative on the wedge" % k)
        CHECKS[0] += 1
    ok(margins["L7"] == C(0), "D4: L7 margin != 0 (tight)")
    CHECKS[0] += 1
    ok(margins["L6@t=e-2"] == C(1),
       "D4: L6 margin != 1")
    CHECKS[0] += 1
    ok(margins["L5"] == Dv(),
       "D4: L5 margin != e (tight at e=1)")
    CHECKS[0] += 1
    note("D4: composition margins proved: m0 = 2b+e+7 covers "
         "every lemma's worst-corner domain (L2 @t=b-1, L4a "
         "@t=b-2, L6 @t=e-2, L7 @m0), the L7 margin exactly 0 "
         "(tight), L6 margin 1, L5 margin e (tight at e=1); "
         "the composition argument is in README")


def part_D4b():
    """D4b: the wedge places both loop ranges inside their
    r_minus_s links (integer algebra, universal):
      L4a worst corner t = b-2: b >= t+2 with EQUALITY (the
        link is tight exactly at the loop's merge-1 corner --
        the L4b push);
      L6 worst corner t = e-2: b >= t+2 ⟺ b-e >= 1, strict
        on the wedge b >= e+1 (margin b-e-1 >= 0).
    So the census wedge e <= b-1 is DOUBLY structural: the L6
    loop range AND the L7 merge point both need it."""
    def _nonneg_wedge(p):
        q = subst(p, 1, Dv() + C(1) + Rv())   # b := e+1+R'
        q = subst(q, 2, C(1) + Dv())          # e >= 1
        return all(v >= 0 for v in q.c.values())
    # L4a corner: b - (b-2) - 2 == 0 (tight equality)
    link_L4a = Rv() - (Rv() - C(2)) - C(2)
    ok(link_L4a == C(0),
       "D4b: L4a corner link b >= t+2 not tight at t=b-2")
    CHECKS[0] += 1
    # L6 corner: b - (e-2) - 2 = b-e >= 1 on the wedge
    link_L6 = Rv() - (Dv() - C(2)) - C(2)
    ok(link_L6 == Rv() - Dv(),
       "D4b: L6 corner link != b-e")
    ok(_nonneg_wedge(link_L6 - C(1)),
       "D4b: L6 corner link b-e-1 < 0 somewhere on the wedge")
    CHECKS[0] += 1
    LEMMA_LOG["D4b"] = {
        "domain": "b >= e+1, e >= 1 (wedge)",
        "claim": "the L4a loop's worst corner t=b-2 meets the "
                 "r_minus_s link b >= t+2 with equality; the "
                 "L6 loop's worst corner t=e-2 satisfies it "
                 "with margin b-e-1 >= 0 -- the wedge places "
                 "both loop ranges inside their links (doubly "
                 "structural)"}
    note("D4b: loop-range links proved: L4a corner t=b-2 is "
         "link-tight (the L4b merge), L6 corner t=e-2 has "
         "margin b-e-1 >= 0 on the wedge -- the census wedge "
         "is doubly structural")


def _norm_conc(st):
    return sum(x * x for lo, hi in st for x in range(lo, hi + 1))


def _G(b, e, m):
    return ((-1 - b, -b), (1 - e, 1 - e),
            (3, m - 4 - 2 * b - e), (m - 2 - 2 * b - e, 4 * m))


def _INC(b, e, m):
    return ((4 * b + 2 * e + 6) * m
            - 2 * (b + 2) * (b + 2 * e + 3))


def _m0(b, e):
    return 2 * b + e + 7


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
    for _t in range(e):
        st = push(st, 1, 2)
        if st is None:
            return False, steps, total, st
    return True, steps, total, st


def part_R1():
    """R1: concrete replay grid with the published sym_apply
    (wedge pairs only)."""
    n_pts = 0
    bad = 0
    for b in range(2, BHI + 1):
        for e in range(1, min(b, EHI + 1)):
            if b < e + 1:
                continue
            m0v = _m0(b, e)
            for m in list(range(m0v, m0v + 31)) + [200, 500,
                                                  1000]:
                comp, steps, total, st = replay(b, e, m)
                n_pts += 1
                pred_steps = ([2 * m] + [2 * m] * b
                             + [2 * m - 2 * b - 4]
                             + [2 * m - 2 * b - 4] * b
                             + [2 * m - 4 * b - 8] * (e + 1))
                if (not comp or st != _G(b, e, m)
                        or total != _INC(b, e, m)
                        or steps != pred_steps
                        or not valid_state(st)
                        or _norm_conc(st) - _norm_conc(W_blocks(m))
                        != total):
                    bad += 1
    ok(bad == 0, "R1: %d replay mismatches" % bad)
    CHECKS[0] += 1
    # edge replay: m0-1 completes to the 3-block state (E1)
    # with total ON the ray law; m0-2 completes to the
    # regime-exit state X (E1b, NO stall) with total
    # INC+6m+4b+2e+6.
    n_edge = 0
    n_exit = 0
    for b in range(2, BHI + 1):
        for e in range(1, min(b, EHI + 1)):
            if b < e + 1:
                continue
            m = _m0(b, e) - 1
            comp, steps, total, st = replay(b, e, m)
            tgt = ((-1 - b, -b), (1 - e, 1 - e), (4, 4 * m))
            if (not comp or st != tgt
                    or steps[-1] != 2 * e + 4
                    or total != _INC(b, e, m)):
                bad += 1
            n_edge += 1
            m = _m0(b, e) - 2
            comp2, steps2, total2, st2 = replay(b, e, m)
            tgt2 = ((-1 - b, -b), (1 - e, 1 - e),
                    (4, 4 * m - 1), (4 * m + 1, 4 * m + 1))
            if (not comp2 or st2 != tgt2
                    or steps2[-1] != 8 * m + 2 * e - 2
                    or total2 != _INC(b, e, m) + 6 * m
                    + 4 * b + 2 * e + 6):
                bad += 1
            n_exit += 1
    ok(bad == 0, "R1b: %d edge/exit mismatches" % bad)
    CHECKS[0] += 1
    ok(n_exit == n_edge,
       "R1b: exit count != edge count (m0-2 must always "
       "complete)")
    CHECKS[0] += 1
    note("R1: replay grid %d points (wedge b in [2,12], e in "
         "[1,min(b-1,11)], m in [m0,m0+30] u {200,500,1000}): "
         "0 mismatches (completion, state, per-step incs, "
         "total, norm telescope); R1b: %d edge points (m0-1 "
         "completes to the 3-block state, last inc 2e+4, total "
         "ON the ray law) and %d exit points (m0-2 completes "
         "to the regime-exit state X, last inc 8m+2e-2, total "
         "== INC+6m+4b+2e+6, NO stall)"
         % (n_pts, n_edge, n_exit))
    return {"points": n_pts, "edge_points": n_edge,
            "exit_points": n_exit, "bad": bad}


def part_R2():
    """R2: census biconditional for m in [1,110] (published
    bfs), over EVERY wedge (b,e) whose schema state can exist
    in the window (m0(b,e) <= 110, i.e. 2b+e <= 103):
    membership <=> inc <= 20m."""
    CEN = {}
    for m in range(1, MHI + 1):
        seen, _par = bfs(m, 20 * m)
        CEN[m] = seen
    n_pts = 0
    n_vis = 0
    bad = 0
    visible_pairs = set()
    for b in range(2, 52):
        for e in range(1, b):
            if 2 * b + e + 7 > 110:
                continue
            m0v = _m0(b, e)
            ray_vis = False
            for m in range(m0v, MHI + 1):
                st = _G(b, e, m)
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
    ok(len(visible_pairs) == 6,
       "R2: visible pair count != 6 (2 immortal + 4 windowed "
       "rays expected), got %d" % len(visible_pairs))
    CHECKS[0] += 1
    note("R2: census biconditional verified on %d points (every "
         "wedge (b,e) with m0 <= 110, m in [m0,110]): "
         "membership <=> inc <= 20m, BFS inc == closed form, "
         "%d visible states over exactly %d visible (b,e) "
         "pairs (the 6 published groups: 2 immortal + 4 "
         "windowed, matching D3b), 0 mismatches"
         % (n_pts, n_vis, len(visible_pairs)))
    return {"points": n_pts, "visible": n_vis,
            "visible_pairs": len(visible_pairs), "bad": bad,
            "_pairs": visible_pairs, "_cen": CEN}


def part_R2b(cen):
    """R2b: edge census biconditional (finite, disclosed): on
    the R1 grid, the X state at m0-2 is in census(m0-2) <=>
    X-inc <= 20(m0-2) (positive ONLY at (2,1), matching D3b
    (vii)), and the E1 3-block state at m0-1 is in
    census(m0-1) <=> INC(m0-1) <= 20(m0-1) with BFS inc ==
    the closed form (the hole state is inc-on-law in the
    census itself)."""
    bad = 0
    n_x = 0
    n_x_vis = 0
    n_e1 = 0
    n_e1_vis = 0
    x_vis_pairs = []
    for b in range(2, BHI + 1):
        for e in range(1, min(b, EHI + 1)):
            if b < e + 1:
                continue
            # X state at m0-2
            m = _m0(b, e) - 2
            st = ((-1 - b, -b), (1 - e, 1 - e),
                  (4, 4 * m - 1), (4 * m + 1, 4 * m + 1))
            xinc = _INC(b, e, m) + 6 * m + 4 * b + 2 * e + 6
            vis = xinc <= 20 * m
            in_cen = st in cen[m]
            n_x += 1
            if in_cen != vis:
                bad += 1
            elif in_cen:
                n_x_vis += 1
                x_vis_pairs.append((b, e))
                if cen[m][st] != xinc:
                    bad += 1
            # E1 3-block state at m0-1
            m = _m0(b, e) - 1
            st2 = ((-1 - b, -b), (1 - e, 1 - e), (4, 4 * m))
            incv = _INC(b, e, m)
            vis2 = incv <= 20 * m
            in_cen2 = st2 in cen[m]
            n_e1 += 1
            if in_cen2 != vis2:
                bad += 1
            elif in_cen2:
                n_e1_vis += 1
                if cen[m][st2] != incv:
                    bad += 1
    ok(bad == 0, "R2b: %d edge census mismatches" % bad)
    CHECKS[0] += 1
    ok(x_vis_pairs == [(2, 1)],
       "R2b: X-prefix visible pairs != [(2,1)] (D3b (vii)): %s"
       % (x_vis_pairs,))
    CHECKS[0] += 1
    note("R2b: edge census biconditional verified on the grid: "
         "the X state at m0-2 is in the census for exactly %d "
         "of %d pairs -- ONLY (2,1), matching D3b (vii) -- "
         "with BFS inc == the E1c2 identity value; the E1 "
         "3-block state at m0-1 is in the census for %d of %d "
         "pairs with BFS inc == the closed form (the hole "
         "state is inc-on-law in the census itself); 0 "
         "mismatches" % (n_x_vis, n_x, n_e1_vis, n_e1))
    return {"x_points": n_x, "x_visible": n_x_vis,
            "e1_points": n_e1, "e1_visible": n_e1_vis,
            "bad": bad}


def part_R3(r2pairs):
    """R3: tie-in with the published b4-log.json: the
    template's 6 canon groups are ALL on-lattice rays
    (count2 == count4 == b, count5 = e, wedge); 5 are pure
    rays with mlo == m0 (the census edge law, structural via
    E2/W2), and 1 is the QUASI group (2,1) whose full quasi
    structure is predicted by the edge lemmas: kind quasi,
    n == 100, mlo == m0-2, holes == [m0-1], n_ray == 99 ==
    110-m0+1, anomalous_prefix == [[m0-2, X(2,1,m0-2), 180]]
    with the state EXACTLY the E1b exit state (concrete
    blocks) and the inc EXACTLY the replayed E1c2 total; 0
    off-lattice groups."""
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

    target = ((0, 0), (0, 1), (1, 1), (1, 2), (1, 1), (1, 2))
    mem = [g for g in data["groups"]
           if tuple(p for p, _c in collapse(g["canon"])) == target]
    ok(len(mem) == 6,
       "R3: template groups != 6, got %d" % len(mem))
    CHECKS[0] += 1
    got = set()
    quasi = []
    offlattice = []
    n_kinds = {}
    for g in mem:
        cnts = tuple(c for _p, c in collapse(g["canon"]))
        ok(cnts[0] == 1 and cnts[2] == 1 and cnts[4] == 1,
           "R3: unexpected fixed counts %s" % (cnts,))
        CHECKS[0] += 1
        b, c, e = cnts[1], cnts[3], cnts[5]
        n_kinds[g["kind"]] = n_kinds.get(g["kind"], 0) + 1
        if not (c == b):
            offlattice.append((b, c, e, g["mlo"], g["kind"]))
            continue
        ok(b >= e + 1,
           "R3: census wedge b >= e+1 violated at (%d,%d)"
           % (b, e))
        CHECKS[0] += 1
        got.add((b, e))
        # inc == closed form (rays carry [slope, intercept])
        want_inc = [4 * b + 2 * e + 6,
                    -2 * (b + 2) * (b + 2 * e + 3)]
        ok(g["inc"] == want_inc,
           "R3: inc coefficients mismatch at (b,e)=(%d,%d)"
           % (b, e))
        CHECKS[0] += 1
        if b == 2 and e == 1:
            # ---- the QUASI group: full structural tie-in ----
            quasi.append(g)
            ok(g["kind"] == "quasi",
               "R3: (2,1) group kind != quasi")
            CHECKS[0] += 1
            ok(g["mlo"] == _m0(b, e) - 2,
               "R3: quasi mlo != m0-2")
            CHECKS[0] += 1
            ok(g["mhi"] == MHI,
               "R3: quasi mhi != 110 (immortal)")
            CHECKS[0] += 1
            ok(g["holes"] == [_m0(b, e) - 1],
               "R3: quasi holes != [m0-1] (the E1 edge)")
            CHECKS[0] += 1
            ok(g["n_ray"] == MHI - _m0(b, e) + 1,
               "R3: quasi n_ray != 110-m0+1 (the ray starts "
               "EXACTLY at m0, the structural edge law)")
            CHECKS[0] += 1
            ok(g["n"] == 1 + g["n_ray"],
               "R3: quasi n != 1 (prefix) + n_ray")
            CHECKS[0] += 1
            # the anomalous prefix: state and inc EXACTLY the
            # E1b/E1c2 prediction
            mp = _m0(b, e) - 2
            want_state = [[-1 - b, -b], [1 - e, 1 - e],
                          [4, 4 * mp - 1], [4 * mp + 1, 4 * mp + 1]]
            want_inc_v = (_INC(b, e, mp) + 6 * mp + 4 * b
                          + 2 * e + 6)
            ok(g["anomalous_prefix"]
               == [[mp, want_state, want_inc_v]],
               "R3: anomalous prefix != the E1b exit state "
               "with the E1c2 inc (got %s, want %s)"
               % (g["anomalous_prefix"],
                  [[mp, want_state, want_inc_v]]))
            CHECKS[0] += 1
            # the prefix state/inc also match a fresh replay
            comp, _steps, total, st = replay(b, e, mp)
            ok(comp and st == tuple(tuple(x) for x in want_state)
               and total == want_inc_v,
               "R3: replay of the prefix point mismatch")
            CHECKS[0] += 1
        else:
            # ---- pure ray: mlo == m0, mhi == predicted ----
            ok(g["kind"] == "ray",
               "R3: (%d,%d) group kind != ray" % (b, e))
            CHECKS[0] += 1
            ok(g["mlo"] == _m0(b, e),
               "R3: mlo != m0 at (b,e)=(%d,%d)" % (b, e))
            CHECKS[0] += 1
            if 2 * b + e <= 7:
                want_hi = MHI
            else:
                want_hi = min(_death_star(b, e), MHI)
            ok(g["mhi"] == want_hi,
               "R3: mhi != predicted at (b,e)=(%d,%d): %d vs %d"
               % (b, e, g["mhi"], want_hi))
            CHECKS[0] += 1
            ok(g["n"] == g["mhi"] - g["mlo"] + 1,
               "R3: ray not contiguous at (b,e)=(%d,%d)" % (b, e))
            CHECKS[0] += 1
            ok(g["holes"] == [],
               "R3: pure ray has holes at (b,e)=(%d,%d)"
               % (b, e))
            CHECKS[0] += 1
    ok(got == r2pairs,
       "R3: visible-pair set mismatch: log-only %s census-only "
       "%s" % (sorted(got - r2pairs),
               sorted(r2pairs - got)))
    CHECKS[0] += 1
    ok(len(offlattice) == 0,
       "R3: off-lattice groups != 0: %s" % (offlattice,))
    CHECKS[0] += 1
    ok(len(quasi) == 1, "R3: quasi group count != 1")
    CHECKS[0] += 1
    n_imm = sum(1 for (b, e) in got if 2 * b + e <= 7)
    n_win = len(got) - n_imm
    note("R3: tie-in with the published b4-log verified: the "
         "template's 6 canon groups are ALL on-lattice "
         "(count2 == count4 == b, wedge; 5 rays %d immortal + "
         "%d windowed with mlo == m0 5/5 (structural edge "
         "law), inc == closed form, mhi == predicted, "
         "contiguous, no holes) PLUS the QUASI group (2,1): "
         "kind quasi, mlo == m0-2, holes == [m0-1], n_ray == "
         "99 == 110-m0+1 (the ray starts exactly at m0), and "
         "the anomalous prefix is EXACTLY the E1b exit state "
         "X(2,1,10) with the E1c2 inc 180 (state and inc "
         "byte-equal to the published record, replay-verified) "
         "-- the FIRST quasi ray of the K2331 decomposition "
         "fully explained by a universal proof; 0 off-lattice "
         "groups; visible set == R2's pairs"
         % (n_imm, n_win))
    return {"groups": len(mem), "kinds": n_kinds,
            "immortal": n_imm, "windowed": n_win,
            "quasi": 1,
            "offlattice_singletons": len(offlattice)}


def part_R4():
    """R4: off-lattice disclosure probe (FINITE, disclosed as
    computation, no universal claim).  For (b,c,f) in a
    small box with NOT(c = b AND f <= b-1) the grammar
    leaves the lemma chain: c > b fires the (1,2)-loop merge
    at t = b-1 mid-loop (a different regime); c < b stops the
    first (1,2) loop before its merge point (the (1,1) push
    acts on E(c), not M1); c = b but f >= b fires the L7
    merge at e = b (f = b: the singleton merges into block 0;
    f > b: worse).  Recorded, out of scope."""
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
        st = push(st, 1, 1)
        for _t in range(f):
            st = push(st, 1, 2)
        return st, total

    n_probed = 0
    n_stall = 0
    n_other = 0
    n_family = 0
    for b in range(1, 4):
        for c in range(1, 4):
            for f in range(1, 4):
                if c == b and f <= b - 1 and f >= 1:
                    continue          # the family itself
                m = max(2 * b + c + 9, 2 * b + f + 9, 40)
                st, _tot = replay3(b, c, f, m)
                n_probed += 1
                if st is None:
                    n_stall += 1
                elif st == _G(b, f, m):
                    n_family += 1
                else:
                    n_other += 1
    ok(n_family == 0,
       "R4: off-lattice grammar reached the family state G")
    CHECKS[0] += 1
    note("R4: off-lattice probe (FINITE, disclosed): %d "
         "grammars (b,c,f) in [1,3]^3 with NOT(c=b and "
         "1<=f<=b-1) probed at large m: %d stalled, %d "
         "completed to a state OUTSIDE the family regime, 0 "
         "reached the family state G (the (1,2) merge fires "
         "at t=b-1 regardless of c; the L4b tight merge needs "
         "c = b; the L7 no-merge needs f <= b-1; out of "
         "scope, as in B4T15/B4T30/K2338/K2340)"
         % (n_probed, n_stall, n_other))
    return {"probed": n_probed, "stalled": n_stall,
            "other_regime": n_other, "family": n_family}


def main():
    print("=== L3 B4T6: 6-ray template universal proof ===")
    lemma_L1()
    lemma_L2()
    lemma_L3()
    lemma_L4a()
    lemma_L4b()
    lemma_L5()
    lemma_L6()
    lemma_L7()
    lemma_W1()
    lemma_W2()
    lemma_E1()
    lemma_E1c()
    lemma_E1b()
    lemma_E1c2()
    lemma_E2()
    part_D1()
    part_D2()
    windows = part_D3()
    part_D3b()
    part_D4()
    part_D4b()
    r1 = part_R1()
    r2 = part_R2()
    r2b = part_R2b(r2["_cen"])
    r3 = part_R3(r2["_pairs"])
    del r2["_pairs"]
    del r2["_cen"]
    r4 = part_R4()
    out = {
        "theorem": ("B4T6 universal: T(b,e)=(0,0),(0,1)^b,"
                    "(1,1),(1,2)^b,(1,1),(1,2)^e completes on "
                    "m>=2b+e+7 (wedge b>=e+1, doubly "
                    "structural) reaching G(b,e,m); inc closed "
                    "form (4b+2e+6)m-2(b+2)(b+2e+3); immortal "
                    "iff 2b+e<=7 (2 pairs (2,1),(3,1)); "
                    "windowed death floor(Q/D)+1 with "
                    "Q=(b+2)(b+2e+3), D=2b+e-7; exactly 4 "
                    "windowed pairs and NO one-point window "
                    "(closest (4,3): Gfun=6=1.5*D, the "
                    "2-point window is the series' shortest); "
                    "census footprint = the 6 published groups "
                    "(5 rays + the FIRST QUASI RAY proved: the "
                    "(2,1) group's anomalous prefix is exactly "
                    "the E1b exit state X with the E1c2 inc "
                    "180, its hole is exactly the E1 3-block "
                    "edge (inc-on-law), its ray starts exactly "
                    "at m0, and the prefix is uniquely (2,1) "
                    "by the f-monotonicity theorem D3b(vii))"),
        "checks": CHECKS[0],
        "lemmas": LEMMA_LOG,
        "immortal_pairs": 2,
        "r1": r1,
        "r2": r2,
        "r2b": r2b,
        "r3": r3,
        "r4": r4,
        "epistemic": (
            "Universal: L1-L7/W1/W2/E1/E1c/E1b/E1c2/E2 "
            "single-step lemmas (MP ring, corner oracle; BOTH "
            "(1,2) loops guarded by the SAME r_minus_s link "
            "-- the first identical-link pair in the series; "
            "the L4b merge into block 0 and the block2/3 "
            "adjacency are tight identities; the L7 no-merge "
            "is exactly the wedge, W2 doubly structural), "
            "D1-D4 exact polynomial identities, D3b integer "
            "algebra INCLUDING the anomalous-prefix "
            "visibility function f (strictly decreasing, "
            "f(2,1)=20, f(3,1)=-12: the X prefix is "
            "census-visible ONLY at (2,1), universally), "
            "per-pair oracle immortality proofs (2 pairs, "
            "each universal in m) plus the one-line universal "
            "positive-monomial intercept argument, composition "
            "argument in README.  Finite (disclosed): death "
            "sweep over all wedge (b,e) with m0 <= 110, R1 "
            "replay grid, R1b edge/exit points, R2 census "
            "biconditional m in [1,110] (the '<=' direction "
            "uses the bfs budget-completeness semantics), R2b "
            "edge census biconditional (the X prefix in the "
            "census only at (2,1); the E1 hole state "
            "inc-on-law), R3 tie-in with the published census "
            "(5 on-lattice rays + the quasi group (2,1) with "
            "anomalous prefix == E1b X byte-equal and hole == "
            "the E1 edge; 0 off-lattice groups), R4 "
            "off-lattice probe.  Scope: the c = b lattice "
            "family with the structural wedge (the census "
            "lattice relation as the family definition, "
            "K2335 precedent); off-lattice grammars "
            "degenerate (R4 finite probe, disclosed, out of "
            "scope).  11x11 empty board: UNKNOWN; verdicts "
            "not consumed; check.py/build.py not run (no repo "
            "checkout, fast-lane convention)."),
    }
    outpath = os.path.normpath(os.path.join(
        KIT, "../output/b4t6_output.json"))
    with open(outpath, "w") as f:
        json.dump(out, f, indent=1, sort_keys=True)
    print("checks:", CHECKS[0])
    print("B4T6PROOF_OK")


if __name__ == "__main__":
    main()
