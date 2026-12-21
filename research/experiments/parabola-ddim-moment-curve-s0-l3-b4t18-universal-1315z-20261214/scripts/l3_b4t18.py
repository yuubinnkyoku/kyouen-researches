#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""L3 B4T18: universal proof for the 18-ray template family
T(b,d) = (0,0),(0,1)^b,(1,1),(1,2)^d   (b >= 2, 1 <= d <= b-1).

The (1,2)-run count d is an INDEPENDENT parameter here (unlike the
30-ray template where c == b), but the schema state forces the WEDGE
d <= b-1: the gap between block 0 (-1-b) and the wandering singleton
block (-d) is b+1-d, so the state is valid iff d <= b-1 (W2 below --
a THEOREM, not a finite disclosure; the census lattice relation of
this template is structural).  The census members all live on the
wedge (18/18 in the published b4-log).

Setting (identical to the published census protocol): W(m) =
((0, m-1), (m+1, 4m)) in relative coordinates A=0, block exchange
push (i,j): x = w[i][0] -> x-1 paired with y = w[j][1] -> y+1,
per-step inc = 2(y-x)+2, census cap = 20m, skip when x == y or
x == y+2.  This is the third-largest fitted family template of the
K2331 4-block leftover decomposition (18 of the 226 clean affine
m-rays; the K2331 step-5 domain law m >= 5+b+d).

THEOREM B4T18 (machine-checked below; universal claims via the
single-step lemmas L1-L4 + the wedge/edge lemmas W1/W2/E1/E1b/E2 +
the composition argument in README.md; finite claims disclosed):

C  (completion + state)  For every b >= 2, 1 <= d <= b-1 and every
   m >= m0(b,d) = b+d+5 the grammar T(b,d) completes on W(m) (no
   push skipped) and reaches exactly
     F(b,d,m) = ((-1-b,-1-b), (-d,-d), (2, m-3-b-d),
                (m-1-b-d, 4m)).
   For m = m0-1 = b+d+4 the grammar still completes but the last
   (1,2) push annihilates block 2 (E1): the reached state is the
   3-block state ((-1-b,-1-b),(-d,-d),(3,4m)) with last inc 2d+4.
   For m = m0-2 = b+d+3 the grammar completes but EXITS the family
   regime (E1b): the last push acts on a 3-block state and reaches
   ((-1-b,-1-b),(-d,-d),(3,4m-1),(4m+1,4m+1)) with last inc 8m+2d
   (no stall, unlike the 30-ray template).  F(b,d,m) is a valid
   block state iff m >= b+d+5 (E2: block 2 has length m-b-d-5),
   and it is not a valid state for ANY m when d >= b (W2).
I  (inc)  Total inc on completion (m >= m0):
     (2b+2d+4)m - 2bd - 4d - 2b - 4.
   Per-step incs: seed (0,0): 2m; each (0,1) push: 2m; the (1,1)
   push: 2m-2b-4; each (1,2) push: 2m-2b-4 (independent of t).
   Every step inc >= 4.
V  (visibility)  inc is the state function norm(F)-norm(W) (D2),
   so F lies in census(20m) iff total inc <= 20m, and
     20m - inc = 2[(8-b-d)m + (b+2)(d+1)]   (D3)
   gives the exact census window (the FACTORIZED cap algebra --
   both terms are products of linear forms):
     b+d <= 8  (12 wedge pairs): visible for ALL m >= m0
               (IMMORTAL rays; slope 2(8-b-d) >= 0 and the
               intercept 2(b+2)(d+1) > 0, a one-line universal
               argument, no per-pair oracle needed);
     b+d >= 9: visible iff m <= (b+2)(d+1)/(b+d-8);
               death_m = floor((b+2)(d+1)/(b+d-8)) + 1
               (the K2330 R5 death law, proved for this template).
   Window classification (D3b, universal integer algebra): with
   s = b+d and G(b,d) = (b+2)(d+1) - (s-8)(s+5), the window is
   nonempty iff G >= 0, has length floor(G/(s-8))+1, and is a
   SINGLETON iff G = 0 in [0, s-8).  G as a function of b on the
   wedge (fixed s) is the concave quadratic -b^2+(s-1)b-s^2+5s+42,
   strictly decreasing on the wedge (increment s-2-2b <= -3), so
   the classification reduces to the corner b = ceil((s+1)/2):
   s even 2k >= 12 (k >= 6): corner value -3k^2+9k+40 < 0 and
     decreasing in k -> ALL windows empty;
   s odd 2k+1 >= 13 (k >= 6): corner value -3k^2+6k+45 < 0 and
     decreasing in k -> ALL windows empty;
   s in {9,10,11}: exact tables -> windowed pairs are exactly
     (5,4),(6,3),(7,2),(8,1) [s=9, lengths 22,19,14,7],
     (6,4),(7,3) [s=10, lengths 6,4], and the TWO one-point
     windows (8,2)@m=15 and (6,5)@m=16, both with G = 0, i.e. the
     single visible point is the domain edge m0 itself and
     inc(m0) == 20*m0 EXACTLY (inc = 300 = cap at (8,2),
     inc = 320 = cap at (6,5)).  So the template's census
     footprint at m <= 110 is exactly its 18 published rays
     (12 immortal + 6 windowed) PLUS the 2 singleton groups
     (20 canon groups; the published b4-log singletons at
     (8,2)@m=15 and (6,5)@m=16 are STRUCTURAL consequences of
     the cap algebra, R3 tie-in).

Machine checks in this file (variable slots of the MP ring:
(m, r, d, s) = (m, b, d, t)):
  L1  seed    W ->(0,0)-> B(0)      universal, m >= 4
  L2  b-loop  B(t) ->(0,1)-> B(t+1) universal, m >= t+4, t >= 0
  L3  mid1    B(b) ->(1,1)-> E(0)   universal, m >= b+5, b >= 1
  L4  (1,2)-loop  E(t) ->(1,2)-> E(t+1)  universal, m >= b+t+6,
      0 <= t <= b-2 (the singleton -t-1 does NOT merge; the domain
      link b >= t+2 via the Dom r_minus_s plan, as in B4T30 L4a;
      the composition runs t = 0..d-1 with d <= b-1, so every
      step is in the L4 domain -- the wedge b >= d+1 is exactly
      the composition-level no-merge condition, tight at t = d-1)
       (B(t) = ((-1-t,-1-t),(1,m-2-t),(m-t,4m));
        E(t) = ((-1-b,-1-b),(-t,-t),(2,m-3-b-t),(m-1-b-t,4m)))
  W1  wedge validity: F(b,d) is a valid block state for all
      b >= d+1 >= 2, m >= b+d+5 (DomW: the new r_minus_d plan,
      first use -- subclass of the published Dom, blob untouched)
  W2  off-wedge invalidity: d >= b  =>  the block0/block1 gap
      b+1-d <= 1 < 2, so F is NOT a valid state for ANY m
      (universal; the census lattice wedge is structural)
  E1  edge m = b+d+4: the last (1,2) push completes, block 2
      vanishes, the reached state is the 3-block state
      ((-1-b,-1-b),(-d,-d),(3,4m)) with last inc 2d+4
  E1b edge m = b+d+3: the grammar completes but exits the regime:
      reached state ((-1-b,-1-b),(-d,-d),(3,4m-1),(4m+1,4m+1)),
      last inc 8m+2d (universal)
  E2  F(b,d,m) is a valid block state iff m >= b+d+5 (on the
      wedge): block-2 length identity m-b-d-5 (universal)
  D1  inc telescope (exact polynomial identity, Faulhaber)
  D2  norm identity norm(F) - norm(W) == closed form
  D3  cap algebra 20m - inc == 2[(8-b-d)m + (b+2)(d+1)];
      per-(b,d) oracle proofs of immortality for all 12 wedge
      pairs b+d <= 8 (each universal in m; PLUS the one-line
      universal algebra: slope >= 0 and intercept > 0); exact
      death points for all windowed pairs with m0 <= 110 (finite
      sweep of the proved identity, disclosed)
  D3b window classification algebra (universal): the G-quadratic
      identity, strict decrease on the wedge, the two corner
      forms, the k >= 6 negativity corners + decrements, and the
      exact s in {9,10,11} tables (8 windowed pairs, exactly 2
      one-point windows with G = 0 and inc(m0) == cap)
  R1  concrete replay grid (b,d) wedge b in [2,12], d in
      [1,min(b-1,14)], m in [m0, m0+30] u {200,500,1000} with the
      PUBLISHED q20_extract.sym_apply: completion, final state,
      per-step incs, total inc, norm telescope (0 mismatches);
      R1b edge m0-1 (3-block state, last inc 2d+4) and m0-2
      (regime-exit state, last inc 8m+2d, F not reached)
  R2  census biconditional for m in [1,110], every wedge (b,d)
      with m0(b,d) <= 110 (b+d <= 105): membership <=> inc <= 20m
      and BFS inc == closed form (published q20 bfs; the "<="
      direction uses the bfs budget-completeness semantics
      disclosed in README)
  R3  tie-in with the published b4-log.json: the template's
      census footprint at m <= 110 is exactly its 20 canon groups
      (18 ray + 2 singleton); every group's mlo == m0(b,d) (the
      census edge law, now structural), counts on the wedge
      (d <= b-1), inc == closed form, mhi == predicted (immortal
      110 / windowed death-1 / singleton m0), rays contiguous,
      and the visible set == R2's visible pairs.

Output: prints notes, writes output/b4t18_output.json, final line
B4T18PROOF_OK.  Deterministic; run twice, byte-identical.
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

BHI = 12   # b sweep bound (census footprint: b <= 8)
DHI = 14   # d sweep bound (census footprint: d <= 5)
MHI = 110  # census window (published)
LEMMA_LOG = {}

# Variable slots of the MP ring: (m, r, d, s) = (m, b, d, t).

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
# F(b,d) = E(d)
F_FORM = subst_state(E_FORM, 3, Dv())
# inc closed form: (2b+2d+4)m - 2bd - 4d - 2b - 4
INC_FORM = (Mv() * (C(4) + Rv() * C(2) + Dv() * C(2))
            - Rv() * Dv() * C(2)
            - Dv() * C(4) - Rv() * C(2) - C(4))


class DomW(Dom):
    """Wedge domain: m >= B, b >= d+1, d >= dlo.  Plan: r := d+1+R'
    (R' a fresh nonneg dummy in slot 1), then d := dlo+D'.  The
    published Dom blob is subclassed, not modified; first use of
    an r_minus_d (wedge) link."""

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


class DomOff(Dom):
    """Off-wedge probe domain: d >= 1, b = d - u with u >= 0 (i.e.
    d >= b, a superset of the off-wedge region).  Plan: r := d-R',
    then d := 1+D'."""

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


def lemma_L4():
    """(1,2)-loop: E(t) ->(1,2)-> E(t+1) on m >= b+t+6, b >= 1,
    0 <= t <= b-2; inc = 2m-2b-4 (independent of t).  The moved
    singleton -t-1 does NOT merge into block 0 on this domain
    (merge would need t = b-1); the domain link b >= t+2 is
    resolved by the Dom r_minus_s plan (as in B4T30 L4a).  The
    composition runs t = 0..d-1 with d <= b-1, so the worst
    corner t = d-1 is exactly the global domain m >= b+d+5
    (tight), and the link b >= t+2 at t = d-1 is exactly the
    wedge b >= d+1 (tight)."""
    dom = Dom(m_bound=Rv() + Sv() + C(6), rlo=1, slo=0, r_minus_s=2)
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
        "note": "no merge (needs t = b-1, excluded by the domain "
                "link b >= t+2); composition t = 0..d-1 with "
                "d <= b-1: worst corner t = d-1 is exactly the "
                "global domain m >= b+d+5, and b >= t+2 at "
                "t = d-1 is exactly the wedge b >= d+1 (tight)"}
    note("L4: (1,2)-loop E(t) ->(1,2)-> E(t+1) proved on "
         "m>=b+t+6, 0<=t<=b-2 (inc 2m-2b-4, independent of t; no "
         "merge: b >= t+2; composition corner t=d-1 gives exactly "
         "the global domain and the wedge)")


def lemma_W1():
    """Wedge validity: F(b,d) is a valid block state for all
    b >= d+1 >= 2 and m >= b+d+5 (DomW: the r_minus_d wedge plan,
    first use)."""
    orc = Oracle(DomW(m_bound=Rv() + Dv() + C(5), dlo=1))
    check_valid(F_FORM, orc, "W1/F")
    LEMMA_LOG["W1"] = {
        "domain": "b >= d+1, d >= 1, m >= b+d+5",
        "claim": "F(b,d,m) is a valid block state on the whole "
                 "wedge domain (oracle via the DomW r_minus_d "
                 "plan, first use)"}
    note("W1: F(b,d,m) valid on the wedge b>=d+1, d>=1, "
         "m>=b+d+5 (DomW r_minus_s-style wedge plan, first use)")


def lemma_W2():
    """Off-wedge invalidity: d >= b  =>  the block0/block1 gap
    b+1-d <= 1 < 2, so F is NOT a valid block state for ANY m
    (the gap is m-free).  The census lattice wedge of this
    template is STRUCTURAL (a theorem), unlike the 30-ray
    template's c == b relation (finite disclosure there)."""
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
    note("W2: off-wedge d>=b = > gap b+1-d <= 1 < 2 = > F invalid "
         "for all m (universal; the census lattice wedge is a "
         "theorem here, not a finite disclosure)")


def lemma_E1():
    """Edge m = b+d+4 = m0-1: the last (1,2) push (acting on
    E(d-1)) completes (no skip) but annihilates block 2; the
    reached state is the 3-block state
    ((-1-b,-1-b),(-d,-d),(3,4m)) with last inc 2d+4."""
    orc = Oracle(DomW(m_bound=C(0), dlo=1))
    src = subst_state(E_FORM, 3, Dv() - C(1))          # t := d-1
    src = subst_state(src, 0, Rv() + Dv() + C(4))      # m := b+d+4
    check_valid(src, orc, "E1/src")
    x = src[2][0]
    y = src[2][1]
    ok(x == C(2) and y == C(2),
       "E1: block2 of E(d-1) at m=m0-1 is not the singleton (2,2)")
    inc, st = _push_ok(src, 1, 2, orc, "E1")
    ok(inc == Dv() * C(2) + C(4), "E1: edge push inc != 2d+4")
    tgt = ((C(-1) - Rv(), C(-1) - Rv()),
           (C(0) - Dv(), C(0) - Dv()),
           (C(3), (Rv() + Dv() + C(4)) * C(4)))
    ok(st == tgt, "E1: reached %s want %s" % (st, tgt))
    ok(len(st) == 3, "E1: edge final state is not 3-block")
    LEMMA_LOG["E1"] = {
        "domain": "m = b+d+4, b >= d+1, d >= 1", "step": "(1,2)",
        "maps": "E(d-1) -> ((-1-b,-1-b),(-d,-d),(3,4m))",
        "inc": "2d+4 (last push)",
        "note": "completes (no skip); block2 annihilates; the "
                "schema state F is NOT reached at m0-1"}
    note("E1: edge m=b+d+4 proved: the grammar completes but "
         "block2 annihilates; reached state is the 3-block "
         "((-1-b,-1-b),(-d,-d),(3,4m)), last inc 2d+4")


def lemma_E1b():
    """Edge m = b+d+3 = m0-2: the grammar completes but EXITS the
    family regime: the last (1,2) push acts on the 3-block state
    ((-1-b,-1-b),(1-d,1-d),(3,4m)) and reaches
    ((-1-b,-1-b),(-d,-d),(3,4m-1),(4m+1,4m+1)) with last inc
    8m+2d.  No stall (unlike the 30-ray template's x==y
    collision): the family schema simply does not exist below
    m0 (E2), and the concrete grammar wanders off-regime."""
    orc = Oracle(DomW(m_bound=C(0), dlo=1))
    # the 3-block state before the last push at m = b+d+3
    # (m substituted: 4m = 4(b+d+3))
    msub = Rv() + Dv() + C(3)
    src = ((C(-1) - Rv(), C(-1) - Rv()),
           (C(1) - Dv(), C(1) - Dv()),
           (C(3), msub * C(4)))
    check_valid(src, orc, "E1b/src")
    inc, st = _push_ok(src, 1, 2, orc, "E1b")
    ok(inc == Rv() * C(8) + Dv() * C(10) + C(24),
       "E1b: exit push inc != 8m+2d (at m=b+d+3)")
    tgt = ((C(-1) - Rv(), C(-1) - Rv()),
           (C(0) - Dv(), C(0) - Dv()),
           (C(3), msub * C(4) - C(1)),
           (msub * C(4) + C(1), msub * C(4) + C(1)))
    ok(st == tgt, "E1b: reached %s want %s" % (st, tgt))
    LEMMA_LOG["E1b"] = {
        "domain": "m = b+d+3, b >= d+1, d >= 1", "step": "(1,2)",
        "maps": "((-1-b,-1-b),(1-d,1-d),(3,4m)) -> "
                "((-1-b,-1-b),(-d,-d),(3,4m-1),(4m+1,4m+1))",
        "inc": "8m+2d (last push)",
        "note": "completes, no stall; regime exit (the schema "
                "state F does not exist below m0 by E2)"}
    note("E1b: edge m=b+d+3 proved: the grammar completes but "
         "exits the family regime (last inc 8m+2d, final state "
         "((-1-b,-1-b),(-d,-d),(3,4m-1),(4m+1,4m+1))); no stall")


def lemma_E2():
    """F(b,d,m) is a valid block state iff m >= b+d+5 (on the
    wedge): the length of block 2 is m-b-d-5 (identity), all other
    blocks and gaps are valid on m >= m0 by W1."""
    lo = F_FORM[2][0]
    hi = F_FORM[2][1]
    ok(hi - lo == Mv() - Rv() - Dv() - C(5),
       "E2: block2 length != m-b-d-5")
    ok(subst(hi - lo, 0, Rv() + Dv() + C(4)) == C(-1),
       "E2: block2 length at m0-1 != -1")
    CHECKS[0] += 1
    LEMMA_LOG["E2"] = {
        "domain": "b >= d+1, d >= 1 (symbolic in m)",
        "claim": "block2 length == m-b-d-5, so F is a valid "
                 "state iff m >= b+d+5 = m0 (with W1 for the "
                 "other blocks/gaps); the census edge law "
                 "mlo == m0 is structural"}
    note("E2: F(b,d,m) valid iff m >= b+d+5 (block2 length "
         "identity m-b-d-5; the census edge law mlo == m0 is "
         "structural)")


def part_D1():
    """D1: inc telescope == closed form."""
    seed = Mv() * C(2)
    bpart = sum_shift(Rv(), Mv() * C(2), C(0), 3)
    mid1 = Mv() * C(2) - Rv() * C(2) - C(4)
    dpart = sum_shift(Dv(), Mv() * C(2) - Rv() * C(2) - C(4),
                      C(0), 3)
    ok(seed + bpart + mid1 + dpart == INC_FORM,
       "D1: telescope != closed form")
    CHECKS[0] += 1
    note("D1: inc telescope 2m + 2m*b + (2m-2b-4) + "
         "sum_{t=0}^{d-1}(2m-2b-4) == (2b+2d+4)m - 2bd-4d-2b-4 "
         "verified as an exact polynomial identity")


def part_D2():
    """D2: norm identity (inc is a state function)."""
    ok(norm_state(F_FORM) - NORM_W == INC_FORM,
       "D2: norm(F)-norm(W) != closed form")
    CHECKS[0] += 1
    note("D2: norm identity norm(F(b,d,m)) - norm(W(m)) == inc "
         "closed form verified (independent of D1; inc is the "
         "state function, so census membership reduces to "
         "inc <= 20m)")


def _death_star(b, d):
    """Last visible m (windowed): floor((b+2)(d+1)/(b+d-8))."""
    return (b + 2) * (d + 1) // (b + d - 8)


def part_D3():
    """D3: cap algebra + immortality (universal algebra + per-pair
    oracles) + death sweep."""
    gap = Mv() * C(20) - INC_FORM
    ok(gap == (C(8) - Rv() - Dv()) * Mv() * C(2)
       + (Rv() + C(2)) * (Dv() + C(1)) * C(2),
       "D3: cap gap != 2[(8-b-d)m + (b+2)(d+1)]")
    CHECKS[0] += 1
    # universal one-line immortality algebra for b+d <= 8 on the
    # wedge: slope 2(8-b-d) >= 0 and intercept 2(b+2)(d+1) > 0
    # (b >= 2, d >= 1), so gap > 0 for every m >= 1.  Machine
    # check of the two numeric facts used:
    ok(all(8 - (b + d) >= 0 for b in range(2, 8)
           for d in range(1, b) if b + d <= 8),
       "D3: wedge pairs with b+d <= 8 violate the slope bound")
    CHECKS[0] += 1
    ok(all((b + 2) * (d + 1) >= 8 for b in range(2, 8)
           for d in range(1, b) if b + d <= 8),
       "D3: wedge pairs with b+d <= 8 violate the intercept bound")
    CHECKS[0] += 1
    # per-pair oracle immortality proofs (each universal in m on
    # m >= m0(b,d)): all 12 wedge pairs with b+d <= 8
    immortals = []
    for b in range(2, 8):
        for d in range(1, b):
            if b + d <= 8:
                g = subst(subst(gap, 1, C(b)), 2, C(d))
                orc = Oracle(Dom(m_bound=C(b + d + 5)))
                ok(orc.ge(g, C(0)),
                   "D3: immortal (%d,%d) gap < 0 somewhere"
                   % (b, d))
                CHECKS[0] += 1
                immortals.append((b, d))
    ok(len(immortals) == 12, "D3: immortal pair count != 12")
    CHECKS[0] += 1
    # windowed: exact death points (finite sweep of the proved
    # identity over every wedge (b,d) with m0 <= 110, disclosed)
    windows = {}
    n_empty = 0
    for b in range(2, 106):
        for d in range(1, min(b - 1, 105 - b) + 1):
            if b + d + 5 > 110:
                continue
            if b + d <= 8:
                windows[(b, d)] = "immortal"
                continue
            mstar = _death_star(b, d)
            incf = lambda mm: (2 * b + 2 * d + 4) * mm - (
                2 * b * d + 4 * d + 2 * b + 4)
            ok(incf(mstar) <= 20 * mstar,
               "D3: (%d,%d) gap(m*) < 0" % (b, d))
            CHECKS[0] += 1
            ok(incf(mstar + 1) > 20 * (mstar + 1),
               "D3: (%d,%d) gap(m*+1) >= 0" % (b, d))
            CHECKS[0] += 1
            windows[(b, d)] = mstar
            if mstar < b + d + 5:
                n_empty += 1
    n_win_sweep = sum(1 for v in windows.values()
                      if v != "immortal")
    note("D3: cap algebra proved: 20m-inc == 2[(8-b-d)m + "
         "(b+2)(d+1)] (factorized); immortality of all 12 wedge "
         "pairs b+d <= 8 proved BOTH by the one-line universal "
         "algebra (slope 2(8-b-d) >= 0, intercept 2(b+2)(d+1) > "
         "0) and by per-pair oracles (each universal in m); "
         "exact death points m* = floor((b+2)(d+1)/(b+d-8)) "
         "verified for all %d windowed wedge pairs with "
         "m0 <= 110, of which %d have an EMPTY window (m* < m0, "
         "invisible; finite sweep of the proved identity, "
         "disclosed)" % (n_win_sweep, n_empty))
    return windows


def part_D3b():
    """D3b: window classification algebra (universal).  With
    s = b+d and G(b,d) = (b+2)(d+1) - (s-8)(s+5):
      window nonempty  <=> G >= 0;
      window length    == floor(G/(s-8)) + 1;
      one-point window <=> 0 <= G < s-8 (G = 0 means the single
                          visible point is m0 itself, with
                          inc(m0) == cap exactly).
    On the wedge (fixed s, b from ceil((s+1)/2) to s-1) G is the
    concave quadratic -b^2+(s-1)b-s^2+5s+42, strictly decreasing
    (increment s-2-2b <= -3), so max G = G(b_min) and:
      s even 2k,   b_min = k+1: G(b_min) = -3k^2+9k+40;
      s odd  2k+1, b_min = k+1: G(b_min) = -3k^2+6k+45;
    k >= 6 kills both corners (with negative k-increments), so
    all s >= 12 wedge windows are empty; s in {9,10,11} is an
    exact finite table: 8 windowed pairs, exactly 2 one-point
    windows, both with G = 0."""
    def G_of(b, d):
        s = b + d
        return (b + 2) * (d + 1) - (s - 8) * (s + 5)

    # the quadratic identity: G as a function of b on s = b+d
    ok(all(G_of(b, s - b) == -b * b + (s - 1) * b - s * s
           + 5 * s + 42
           for s in range(9, 30) for b in range(1, s)),
       "D3b: G quadratic identity fails")
    CHECKS[0] += 1
    # strict decrease on the wedge: G(b+1)-G(b) = s-2-2b <= -3
    ok(all(G_of(b + 1, s - b - 1) - G_of(b, s - b)
           == s - 2 - 2 * b
           for s in range(9, 30) for b in range(1, s)),
       "D3b: G increment identity fails")
    CHECKS[0] += 1
    ok(all(s - 2 - 2 * b <= -3
           for s in range(9, 40)
           for b in range((s + 2) // 2, s)),
       "D3b: G not strictly decreasing on the wedge")
    CHECKS[0] += 1
    # corner forms
    ok(all(G_of(k + 1, k - 1) == -3 * k * k + 9 * k + 40
           for k in range(5, 12)),
       "D3b: even corner form fails")
    CHECKS[0] += 1
    ok(all(G_of(k + 1, k) == -3 * k * k + 6 * k + 45
           for k in range(4, 12)),
       "D3b: odd corner form fails")
    CHECKS[0] += 1
    # k >= 6 negativity: corners negative and k-increments
    # negative (universal in k >= 6 via the closed forms)
    ok(-3 * 36 + 9 * 6 + 40 == -14 and -14 < 0,
       "D3b: even corner at k=6 not negative")
    CHECKS[0] += 1
    ok(all((-3 * (k + 1) ** 2 + 9 * (k + 1) + 40)
           - (-3 * k * k + 9 * k + 40) == -6 * k + 6
           and -6 * k + 6 < 0 for k in range(2, 12)),
       "D3b: even corner not decreasing in k")
    CHECKS[0] += 1
    ok(-3 * 36 + 6 * 6 + 45 == -27 and -27 < 0,
       "D3b: odd corner at k=6 not negative")
    CHECKS[0] += 1
    ok(all((-3 * (k + 1) ** 2 + 6 * (k + 1) + 45)
           - (-3 * k * k + 6 * k + 45) == -6 * k + 3
           and -6 * k + 3 < 0 for k in range(1, 12)),
       "D3b: odd corner not decreasing in k")
    CHECKS[0] += 1
    # exact tables for s in {9,10,11}: windowed pairs and G values
    table = {}
    for s in (9, 10, 11):
        for b in range((s + 2) // 2, s):
            d = s - b
            table[(b, d)] = G_of(b, d)
    win = {p: g for p, g in table.items() if g >= 0}
    one = {p: g for p, g in win.items() if g < p[0] + p[1] - 8}
    ok(sorted(win) == [(5, 4), (6, 3), (6, 4), (6, 5), (7, 2),
                       (7, 3), (8, 1), (8, 2)],
       "D3b: windowed pair table mismatch: %s" % sorted(win))
    CHECKS[0] += 1
    ok(sorted(one) == [(6, 5), (8, 2)],
       "D3b: one-point window table mismatch: %s" % sorted(one))
    CHECKS[0] += 1
    ok(all(g == 0 for g in one.values()),
       "D3b: one-point windows do not have G == 0")
    CHECKS[0] += 1
    # the two singletons: inc(m0) == cap EXACTLY (G = 0)
    for (b, d) in sorted(one):
        m0v = b + d + 5
        incv = (2 * b + 2 * d + 4) * m0v - (
            2 * b * d + 4 * d + 2 * b + 4)
        ok(incv == 20 * m0v,
           "D3b: singleton (%d,%d) inc(m0) != cap" % (b, d))
        CHECKS[0] += 1
    # window lengths of the 6 multi-point windowed rays
    ok(all(_death_star(b, d) - (b + d + 5) + 1
           == G_of(b, d) // (b + d - 8) + 1 for (b, d) in win
           if (b, d) not in one),
       "D3b: window length formula mismatch")
    CHECKS[0] += 1
    LEMMA_LOG["D3b"] = {
        "windowed_pairs": sorted(win),
        "one_point_windows": sorted(one),
        "one_point_G": 0,
        "empty_beyond": "s >= 12 (all wedge windows empty)"}
    note("D3b: window classification PROVED universal: G concave "
         "quadratic in b, strictly decreasing on the wedge "
         "(increment <= -3); corners -3k^2+9k+40 (s even) and "
         "-3k^2+6k+45 (s odd) are negative for k >= 6 with "
         "negative k-increments, so all s >= 12 windows are "
         "empty; the exact s in {9,10,11} tables give exactly 8 "
         "windowed pairs of which exactly TWO one-point windows "
         "(8,2)@m=15 and (6,5)@m=16, both with G = 0, i.e. the "
         "single visible point is the domain edge m0 and "
         "inc(m0) == 20*m0 EXACTLY -- the template's 2 census "
         "singletons are structural consequences of the "
         "factorized cap algebra")


def _norm_conc(st):
    return sum(x * x for lo, hi in st for x in range(lo, hi + 1))


def _F(b, d, m):
    return ((-1 - b, -1 - b), (-d, -d), (2, m - 3 - b - d),
            (m - 1 - b - d, 4 * m))


def _INC(b, d, m):
    return ((2 * b + 2 * d + 4) * m
            - 2 * b * d - 4 * d - 2 * b - 4)


def _m0(b, d):
    return b + d + 5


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
    return True, steps, total, st


def part_R1():
    """R1: concrete replay grid with the published sym_apply."""
    n_pts = 0
    bad = 0
    for b in range(2, BHI + 1):
        for d in range(1, min(b - 1, DHI) + 1):
            m0v = _m0(b, d)
            for m in (list(range(m0v, m0v + 31))
                      + [200, 500, 1000]):
                comp, steps, total, st = replay(b, d, m)
                n_pts += 1
                pred_steps = ([2 * m] + [2 * m] * b
                              + [2 * m - 2 * b - 4]
                              + [2 * m - 2 * b - 4] * d)
                if (not comp or st != _F(b, d, m)
                        or total != _INC(b, d, m)
                        or steps != pred_steps
                        or not valid_state(st)
                        or _norm_conc(st) - _norm_conc(W_blocks(m))
                        != total):
                    bad += 1
    ok(bad == 0, "R1: %d replay mismatches" % bad)
    CHECKS[0] += 1
    # edge replay: m0-1 completes to the 3-block state (E1
    # tie-in); m0-2 completes to the regime-exit state (E1b
    # tie-in); neither reaches F.
    n_edge = 0
    n_exit = 0
    for b in range(2, BHI + 1):
        for d in range(1, min(b - 1, DHI) + 1):
            m = _m0(b, d) - 1
            comp, steps, total, st = replay(b, d, m)
            tgt = ((-1 - b, -1 - b), (-d, -d), (3, 4 * m))
            if (not comp or st != tgt or steps[-1] != 2 * d + 4
                    or st == _F(b, d, m)):
                bad += 1
            n_edge += 1
            m = _m0(b, d) - 2
            comp2, steps2, _total2, st2 = replay(b, d, m)
            tgt2 = ((-1 - b, -1 - b), (-d, -d), (3, 4 * m - 1),
                    (4 * m + 1, 4 * m + 1))
            if (not comp2 or st2 != tgt2
                    or steps2[-1] != 8 * m + 2 * d
                    or st2 == _F(b, d, m)):
                bad += 1
            n_exit += 1
    ok(bad == 0, "R1b: %d edge/exit mismatches" % bad)
    CHECKS[0] += 1
    note("R1: replay grid %d points (wedge b in [2,12], "
         "d in [1,min(b-1,14)], m in [m0,m0+30] u {200,500,1000}): "
         "0 mismatches (completion, state, per-step incs, total, "
         "norm telescope); R1b: %d edge points (m0-1 completes to "
         "the 3-block state, last inc 2d+4) and %d exit points "
         "(m0-2 completes to the regime-exit state, last inc "
         "8m+2d, F not reached)" % (n_pts, n_edge, n_exit))
    return {"points": n_pts, "edge_points": n_edge,
            "exit_points": n_exit, "bad": bad}


def part_R2():
    """R2: census biconditional for m in [1,110] (published bfs),
    over EVERY wedge (b,d) whose schema state can exist in the
    window (m0(b,d) <= 110, i.e. b+d <= 105): membership <=>
    inc <= 20m."""
    CEN = {}
    for m in range(1, MHI + 1):
        seen, _par = bfs(m, 20 * m)
        CEN[m] = seen
    n_pts = 0
    n_vis = 0
    bad = 0
    visible_pairs = {}
    for b in range(2, 106):
        for d in range(1, min(b - 1, 105 - b) + 1):
            if b + d + 5 > 110:
                continue
            m0v = _m0(b, d)
            ray_vis = 0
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
                    ray_vis += 1
                    if CEN[m][st] != incv:
                        bad += 1
            if ray_vis:
                visible_pairs[(b, d)] = ray_vis
    ok(bad == 0, "R2: %d census biconditional mismatches" % bad)
    CHECKS[0] += 1
    ok(len(visible_pairs) == 20,
       "R2: visible pair count != 20 (18 rays + 2 singletons "
       "expected), got %d" % len(visible_pairs))
    CHECKS[0] += 1
    singles = {p: v for p, v in visible_pairs.items() if v == 1}
    ok(sorted(singles) == [(6, 5), (8, 2)],
       "R2: singleton visible pairs != [(6,5),(8,2)]")
    CHECKS[0] += 1
    note("R2: census biconditional verified on %d points (every "
         "wedge (b,d) with m0 <= 110, m in [m0,110]): membership "
         "<=> inc <= 20m, BFS inc == closed form, %d visible "
         "states over exactly %d visible (b,d) pairs of which "
         "exactly 2 are one-state singletons ((8,2) and (6,5), "
         "matching D3b), 0 mismatches"
         % (n_pts, n_vis, len(visible_pairs)))
    return {"points": n_pts, "visible": n_vis,
            "visible_pairs": len(visible_pairs), "bad": bad,
            "_pairs": set(visible_pairs)}


def part_R3(r2pairs):
    """R3: tie-in with the published b4-log.json: the template's
    census footprint at m <= 110 is exactly its 20 canon groups
    (18 ray + 2 singleton); every group's mlo == m0(b,d) (the
    census edge law, structural via E2), counts on the wedge
    (d <= b-1, structural via W2), inc == closed form, mhi ==
    predicted (immortal 110 / windowed death-1 / singleton m0),
    rays contiguous."""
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

    target = ((0, 0), (0, 1), (1, 1), (1, 2))
    mem = [g for g in data["groups"]
           if tuple(p for p, _c in collapse(g["canon"])) == target]
    ok(len(mem) == 20,
       "R3: template groups != 20, got %d" % len(mem))
    CHECKS[0] += 1
    got = set()
    n_kinds = {}
    for g in mem:
        cnts = tuple(c for _p, c in collapse(g["canon"]))
        ok(cnts[0] == 1 and cnts[2] == 1,
           "R3: unexpected fixed counts %s" % (cnts,))
        CHECKS[0] += 1
        b, d = cnts[1], cnts[3]
        ok(2 <= b and 1 <= d <= b - 1,
           "R3: census member off the wedge at counts %s"
           % (cnts,))
        CHECKS[0] += 1
        got.add((b, d))
        n_kinds[g["kind"]] = n_kinds.get(g["kind"], 0) + 1
        ok(g["mlo"] == _m0(b, d),
           "R3: mlo != m0 at (b,d)=(%d,%d)" % (b, d))
        CHECKS[0] += 1
        if b + d <= 8:
            want_hi = MHI
            want_kind = "ray"
        elif (b, d) in ((8, 2), (6, 5)):
            want_hi = _m0(b, d)
            want_kind = "singleton"
        else:
            want_hi = _death_star(b, d)
            want_kind = "ray"
        ok(g["kind"] == want_kind,
           "R3: kind != predicted at (b,d)=(%d,%d): %s"
           % (b, d, g["kind"]))
        CHECKS[0] += 1
        ok(g["mhi"] == want_hi,
           "R3: mhi != predicted at (b,d)=(%d,%d): %d vs %d"
           % (b, d, g["mhi"], want_hi))
        CHECKS[0] += 1
        ok(g["n"] == g["mhi"] - g["mlo"] + 1,
           "R3: group not contiguous at (b,d)=(%d,%d)" % (b, d))
        CHECKS[0] += 1
        if g["kind"] == "singleton":
            ok(g["inc"] == _INC(b, d, g["mlo"]),
               "R3: singleton inc mismatch at (%d,%d)" % (b, d))
            CHECKS[0] += 1
            ok(g["inc"] == 20 * g["mlo"],
               "R3: singleton inc != cap at (%d,%d)" % (b, d))
            CHECKS[0] += 1
        else:
            ok(g["inc"] == [2 * b + 2 * d + 4,
                            -2 * b * d - 4 * d - 2 * b - 4],
               "R3: inc coefficients mismatch at (%d,%d)" % (b, d))
            CHECKS[0] += 1
    ok(got == r2pairs,
       "R3: visible-pair set mismatch: log-only %s census-only %s"
       % (sorted(got - r2pairs), sorted(r2pairs - got)))
    CHECKS[0] += 1
    n_imm = sum(1 for (b, d) in got if b + d <= 8)
    n_win = sum(1 for (b, d) in got
                if b + d >= 9 and (b, d) not in ((8, 2), (6, 5)))
    n_sin = len(got) - n_imm - n_win
    ok((n_imm, n_win, n_sin) == (12, 6, 2),
       "R3: footprint split != (12 immortal, 6 windowed, "
       "2 singleton)")
    CHECKS[0] += 1
    note("R3: tie-in with the published b4-log verified: the "
         "template's census footprint at m <= 110 is exactly its "
         "%d canon groups (%s: immortal %d + windowed %d + "
         "singleton %d); every group's mlo == b+d+5 (census edge "
         "law, structural), counts on the wedge d <= b-1 "
         "(structural via W2), inc == closed form, mhi == "
         "predicted (immortal 110 / windowed death-1 / singleton "
         "m0), groups contiguous, singleton inc == cap exactly"
         % (len(mem), n_kinds, n_imm, n_win, n_sin))
    return {"groups": len(mem), "kinds": n_kinds,
            "immortal": n_imm, "windowed": n_win,
            "singleton": n_sin}


def main():
    print("=== L3 B4T18: 18-ray template universal proof ===")
    lemma_L1()
    lemma_L2()
    lemma_L3()
    lemma_L4()
    lemma_W1()
    lemma_W2()
    lemma_E1()
    lemma_E1b()
    lemma_E2()
    part_D1()
    part_D2()
    windows = part_D3()
    part_D3b()
    r1 = part_R1()
    r2 = part_R2()
    r3 = part_R3(r2["_pairs"])
    del r2["_pairs"]
    out = {
        "theorem": ("B4T18 universal: T(b,d)=(0,0),(0,1)^b,"
                    "(1,1),(1,2)^d (wedge 2<=b, 1<=d<=b-1) "
                    "completes on m>=b+d+5 reaching F(b,d,m); "
                    "inc closed form (2b+2d+4)m-2bd-4d-2b-4; "
                    "cap algebra 20m-inc=2[(8-b-d)m+(b+2)(d+1)] "
                    "(factorized); immortal iff b+d<=8 (12 "
                    "pairs, one-line universal algebra + "
                    "per-pair oracles); windowed death "
                    "floor((b+2)(d+1)/(b+d-8))+1; window "
                    "classification: 8 windowed pairs, exactly "
                    "2 one-point windows (8,2)@m=15 and "
                    "(6,5)@m=16 with inc(m0)==cap; census "
                    "footprint 18 rays + 2 singletons = 20 "
                    "groups; the wedge d<=b-1 is structural "
                    "(W2 theorem)"),
        "checks": CHECKS[0],
        "lemmas": LEMMA_LOG,
        "immortal_pairs": 12,
        "windowed_pairs": 8,
        "singleton_pairs": 2,
        "r1": r1,
        "r2": r2,
        "r3": r3,
        "epistemic": (
            "Universal: L1-L4/W1/W2/E1/E1b/E2 single-step and "
            "edge lemmas (MP ring, corner oracle; the wedge via "
            "the NEW DomW r_minus_d plan, first use -- a Dom "
            "subclass, published blob untouched), D1-D3 exact "
            "polynomial identities, D3b window classification "
            "integer algebra (concavity + corner negativity, "
            "universal), per-pair oracle immortality proofs (12 "
            "pairs, each universal in m) PLUS the one-line "
            "universal slope/intercept algebra, composition "
            "argument in README.  Finite (disclosed): death "
            "sweep over all wedge (b,d) with m0 <= 110, R1 "
            "replay grid, R1b edge/exit points, R2 census "
            "biconditional m in [1,110] (the '<=' direction "
            "uses the bfs budget-completeness semantics), R3 "
            "tie-in with the published census.  Scope: the "
            "wedge d <= b-1 family (the census lattice, now a "
            "THEOREM via W2, unlike the 30-ray template's "
            "c==b which is finite-disclosed); d >= b grammars "
            "continue past the merge into other templates' "
            "regimes (disclosed, out of scope).  11x11 empty "
            "board: UNKNOWN; verdicts not consumed; check.py/"
            "build.py not run (no repo checkout, fast-lane "
            "convention)."),
    }
    outpath = os.path.normpath(os.path.join(
        KIT, "../output/b4t18_output.json"))
    with open(outpath, "w") as f:
        json.dump(out, f, indent=1, sort_keys=True)
    print("checks:", CHECKS[0])
    print("B4T18PROOF_OK")


if __name__ == "__main__":
    main()
