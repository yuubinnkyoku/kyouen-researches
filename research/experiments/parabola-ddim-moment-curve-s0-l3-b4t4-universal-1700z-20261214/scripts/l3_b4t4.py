#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
=== L3 B4T4: 4-ray template universal proof (with the FIRST
off-lattice singleton theorem of the series) ===

Template (the 9th-ranked canon of the q=20 extract census,
b4-log.json; 6 groups = 3 clean rays + 1 quasi ray + 2
off-lattice singletons):

    T(b,e) = (0,0) (0,1)^b (1,1) (1,2)^b (1,1) (1,2)^e
             (2,2) (2,3)^e ,   wedge b >= e+1 >= 2.

THEOREM (universal, MP ring + corner oracle):

  (A) Completion.  On the wedge the grammar completes for
      every m >= m0 = 2b+2e+9 to the 5-block state
        G'(b,e,m) = ((-1-b,-b),(1-e,2-e),
                     (4,m-5-2b-2e),(m-3-2b-2e,4m)),
      inc closed form
        INC'(b,e,m) = (4b+4e+8)m
                      - (2b^2+8be+2e^2+14b+22e+24).
      Tail chain: L8 (push (2,2), inc 2m-12-4b-2e) and L9
      (push (2,3), t = 0..e-2, inc 2m-12-4b-2e, t-indepen-
      dent) guarded by the NEW link type e_minus_t (dual of
      K2338's d_minus_s): the created singleton (1-t,1-t) is
      adjacent to block 1's hi 1-e exactly at t = e-1, where
      the L10 merge fires.  L10 (push (2,3) at t = e-1) lands
      TIGHT on the global domain m >= m0.

  (B) The wedge b >= e+1 is QUADRUPLY structural: the L7
      prefix no-merge (fires at e = b), the L9 loop-range
      link (b >= t+2 at t = e-2, margin b-e+2 >= 3), the
      L10 block-0 no-merge (fires at b = e-1) and the G'
      validity gap (W2, block0/1 gap b+1-e >= 2, m-free).

  (C) Edge layers below m0, all universal:
      E1  (hole, m0-1): every push fires; the last push
          annihilates the 4-block singleton [4,4]; final
          3-block state ((-1-b,-b),(1-e,2-e),(5,4m));
          last inc 2e+4 == the regime value (E1c), so the
          hole total is ON the law.
      E1b (prefix, m0-2): two degenerate cases (e = 1: the
          L8 push degenerates, inc 4 == regime 2e+2;
          e >= 2: the push t = e-2 degenerates, inc 2e+2 ==
          regime) converge to
          S = ((-1-b,-b),(1-e,1-e),(3-e,3-e),
               (m-2b-2e-2,4m)),
          and the final push S ->(2,3)-> P lands universally:
          P = ((-1-b,-b),(1-e,2-e),(m-2b-2e-2,4m-1),
               (4m+1,4m+1)), inc 8m+2e-4 (regime EXIT);
          X-total = INC' + 6m+4b+4e+8 (E1c2).
      E3  (layer, m0-3): e = 1 STALLS (x == y skip; the
          identity m0(b,1)-3 = 2b+8 = K2341's m0(b,1));
          e >= 2 completes through TWO exit pushes (each inc
          8m+2e-6) to
          ((-1-b,-b),(1-e,2-e),(m-2b-2e-1,4m-2),(4m,4m+1)),
          total 6b^2+8be+6e^2+58b+50e+108, cap difference
          6b^2+8be+6e^2+18b+10e-12 > 0 universally (corner
          (3,2): 188): the m0-3 layer is universally
          census-invisible (E3e).

  (D) OFF-LATTICE CORNER THEOREM (OL1-OL3; the first
      promotion of an off-lattice singleton to a theorem in
      this series -- K2338 disclosed 4 as out-of-scope).
      For every wedge (b,e) with e >= 2 and every
      1 <= f <= e-1 the grammar
        (0,1)^b (1,2)^b (1,2)^e (2,2) (2,3)^f
      completes at the corner m = 2b+e+f+8 (all pushes
      fire; the final push t = f-1 annihilates the 4-block
      singleton [4,4], inc 2f+4 == regime, OL1c) to the
      4-block corner state
        ((-1-b,-b),(1-e,1-e),(2-f,2-f),(5,4m)),
      with total (OL2)
        6b^2+4be+4bf+2e^2+2ef+2f^2+34b+14e+12f+40.
      The visibility function (OL3)
        V(b,e,f) = -6b^2-4be-4bf-2e^2-2ef-2f^2
                   +6b+6e+8f+120
      is strictly decreasing in b, e and f; V(5,2,1) = -54
      kills b >= 5, V(4,3,1) = -16 kills b = 4 with e >= 3;
      the only visible corners are EXACTLY (3,2,1) (V = 54,
      inc 286) and (4,2,1) (V = 6, inc 374): the two
      published off-lattice singletons, byte-equal in inc.

  (E) Window classification (D3b): cap - INC' =
      2[(6-2b-2e)m + Q] with Q = b^2+4be+e^2+7b+11e+12;
      Q is NON-FACTORED over Q[b] (discriminant
      12e^2+12e+1, not a square: third non-factored cap
      difference of the series) but its e = 1 slice factors
      as (b+3)(b+8) (slice-dependent factorization,
      upgrading K2342's computed slice to universal).
      Immortal iff D = 2b+2e-6 <= 0: only (2,1) on the
      wedge (constant gap 100).  Windows: (3,1) len 17,
      (3,2) len 5, (4,1) len 3; NO one-point window
      (closest (4,1): Gfun = 2D).  The P prefix is
      census-visible ONLY at (2,1) (D3b (vii): f(2,1) = 2
      >= 0, f(3,1) = -42 < 0, strictly decreasing).

Finite, disclosed (epistemic status recorded in the JSON):
  R1   replay grid (wedge b in [2,12], e in [1,min(b-1,11)],
       m in [m0,m0+30] u {200,500,1000}): completion, state,
       per-step incs, total, norm telescope.
  R1b  edge replays: m0-1 (E1, total ON law), m0-2 (E1b exit,
       total INC'+6m+4b+4e+8), m0-3 (e = 1 stalls; e >= 2
       completes with the E3d total).
  R2   census biconditional m in [1,110] over every wedge
       (b,e) with m0 <= 110 (b+e <= 50), m in [m0,110]:
       membership <=> inc <= 20m, BFS inc == closed form.
       (Biconditional validity: every push has i <= j, hence
       y > x and inc >= 4, so all grammar paths are
       monotone and r(X) = inc(X).)
  R2b  edge census biconditional: P at m0-2 (visible ONLY at
       (2,1), matching D3b (vii)), the E1 3-block state at
       m0-1 (inc-on-law), the E3 final state at m0-3
       (visible NOWHERE, matching E3e).
  R2c  off-lattice finite sweep: wedge box b in [2,12],
       e in [2,11], f in [1,min(e-1,11)], m in
       [corner-8, corner+8] within [1,110]: every completed
       replay satisfies the biconditional; the corner states
       are byte-equal to OL1/OL2; the only VISIBLE 4-block
       completions in the box are exactly the two corner
       singletons (3,2,1)@17 and (4,2,1)@19.
  R3   tie-in with the published b4-log.json: the template's
       footprint is exactly 6 groups; the quasi (2,1)
       group's anomalous prefix is byte-equal to the E1b
       exit state P(2,1,13) with the E1c2 inc 258; the 3
       rays' incs/ranges byte-equal; the 2 singletons'
       incs byte-equal to OL2.
  R4   lattice-violation probe (c != b or g > e): stalls or
       non-family finals, disclosed, no universal claim.

Output: prints notes, writes ../output/b4t4_output.json,
final line B4T4PROOF_OK.  Deterministic; run twice,
byte-identical.  11x11 empty board: UNKNOWN; verdicts not
consumed; check.py/build.py not run (no repo checkout,
fast-lane convention).
"""
import json
import os
import sys

KIT = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(KIT)
EXPROOT = os.path.dirname(ROOT)
SIB = os.path.join(EXPROOT,
                   "parabola-ddim-moment-curve-s0-l3-dx-ds-"
                   "universal-0930z-20261214", "scripts")
sys.path.insert(0, SIB)
sys.path.insert(0, KIT)

from q20_extract import W_blocks, sym_apply, bfs  # noqa: E402
import pair_push_family as pf                     # noqa: E402
from pair_push_family import (                     # noqa: E402
    MP, Mv, Rv, Dv, Sv, C, mpow, subst, subst_state, Dom, Oracle,
    sym_apply_poly, check_valid, step_inc, norm_state, NORM_W,
    sum_shift, ok, note, CHECKS, ProofFail, valid_state)

BHI = 12   # b sweep bound (census footprint: b <= 4)
EHI = 11   # e sweep bound (census footprint: e <= 2)
MHI = 110  # census window (published)
LEMMA_LOG = {}

# Variable slots of the MP ring: (m, r, d, s) = (m, b, e, t).
# For the off-lattice corner analysis slot s is reused as f.

W_FORM = ((C(0), Mv() - C(1)), (Mv() + C(1), Mv() * C(4)))
# B(t) = ((-1-t,-1-t),(1,m-2-t),(m-t,4m))
B_FORM = ((C(-1) - Sv(), C(-1) - Sv()),
          (C(1), Mv() - C(2) - Sv()),
          (Mv() - Sv(), Mv() * C(4)))
# E(t) = ((-1-b,-b),(-t,-t),(2,m-3-b-t),(m-1-b-t,4m))
E_FORM = ((C(-1) - Rv(), C(-1) - Rv()),
          (C(0) - Sv(), C(0) - Sv()),
          (C(2), Mv() - C(3) - Rv() - Sv()),
          (Mv() - C(1) - Rv() - Sv(), Mv() * C(4)))
# M1(b) = ((-1-b,-b),(2,m-3-2b),(m-1-2b,4m))
M1_FORM = ((C(-1) - Rv(), C(0) - Rv()),
           (C(2), Mv() - C(3) - Rv() * C(2)),
           (Mv() - C(1) - Rv() * C(2), Mv() * C(4)))
# N(t) = ((-1-b,-b),(1-t,1-t),(3,m-4-2b-t),(m-2-2b-t,4m))
N_FORM = ((C(-1) - Rv(), C(0) - Rv()),
          (C(1) - Sv(), C(1) - Sv()),
          (C(3), Mv() - C(4) - Rv() * C(2) - Sv()),
          (Mv() - C(2) - Rv() * C(2) - Sv(), Mv() * C(4)))
# G(b,e) = ((-1-b,-b),(1-e,1-e),(3,m-4-2b-e),(m-2-2b-e,4m))
# (prefix end; same state as K2339/K2341's G)
G_FORM = ((C(-1) - Rv(), C(0) - Rv()),
          (C(1) - Dv(), C(1) - Dv()),
          (C(3), Mv() - C(4) - Rv() * C(2) - Dv()),
          (Mv() - C(2) - Rv() * C(2) - Dv(), Mv() * C(4)))
# H(t) = ((-1-b,-b),(1-e,1-e),(2-t,2-t),(4,m-5-2b-e-t),
#         (m-3-2b-e-t,4m))   [5 blocks, the tail chain]
H_FORM = ((C(-1) - Rv(), C(0) - Rv()),
          (C(1) - Dv(), C(1) - Dv()),
          (C(2) - Sv(), C(2) - Sv()),
          (C(4), Mv() - C(5) - Rv() * C(2) - Dv() - Sv()),
          (Mv() - C(3) - Rv() * C(2) - Dv() - Sv(),
           Mv() * C(4)))
# G'(b,e) = ((-1-b,-b),(1-e,2-e),(4,m-5-2b-2e),
#           (m-3-2b-2e,4m))   [the final 5-block state]
G2_FORM = ((C(-1) - Rv(), C(0) - Rv()),
           (C(1) - Dv(), C(2) - Dv()),
           (C(4), Mv() - C(5) - Rv() * C(2) - Dv() * C(2)),
           (Mv() - C(3) - Rv() * C(2) - Dv() * C(2),
            Mv() * C(4)))
# S = ((-1-b,-b),(1-e,1-e),(3-e,3-e),(m-2b-2e-2,4m))
S_FORM = ((C(-1) - Rv(), C(0) - Rv()),
          (C(1) - Dv(), C(1) - Dv()),
          (C(3) - Dv(), C(3) - Dv()),
          (Mv() - Rv() * C(2) - Dv() * C(2) - C(2),
           Mv() * C(4)))
# P = ((-1-b,-b),(1-e,2-e),(m-2b-2e-2,4m-1),(4m+1,4m+1))
P_FORM = ((C(-1) - Rv(), C(0) - Rv()),
          (C(1) - Dv(), C(2) - Dv()),
          (Mv() - Rv() * C(2) - Dv() * C(2) - C(2),
           Mv() * C(4) - C(1)),
          (Mv() * C(4) + C(1), Mv() * C(4) + C(1)))
# S' = ((-1-b,-b),(1-e,1-e),(4-e,4-e),(m-2b-2e-1,4m))
S2_FORM = ((C(-1) - Rv(), C(0) - Rv()),
           (C(1) - Dv(), C(1) - Dv()),
           (C(4) - Dv(), C(4) - Dv()),
           (Mv() - Rv() * C(2) - Dv() * C(2) - C(1),
            Mv() * C(4)))
# S'' = ((-1-b,-b),(1-e,1-e),(3-e,3-e),(m-2b-2e-1,4m-1),
#        (4m+1,4m+1))   [5 blocks]
S3_FORM = ((C(-1) - Rv(), C(0) - Rv()),
           (C(1) - Dv(), C(1) - Dv()),
           (C(3) - Dv(), C(3) - Dv()),
           (Mv() - Rv() * C(2) - Dv() * C(2) - C(1),
            Mv() * C(4) - C(1)),
           (Mv() * C(4) + C(1), Mv() * C(4) + C(1)))
# E3 final = ((-1-b,-b),(1-e,2-e),(m-2b-2e-1,4m-2),
#            (4m,4m+1))
E3F_FORM = ((C(-1) - Rv(), C(0) - Rv()),
            (C(1) - Dv(), C(2) - Dv()),
            (Mv() - Rv() * C(2) - Dv() * C(2) - C(1),
             Mv() * C(4) - C(2)),
            (Mv() * C(4), Mv() * C(4) + C(1)))
# E1 final (3 blocks) = ((-1-b,-b),(1-e,2-e),(5,4m))
E1T_FORM = ((C(-1) - Rv(), C(0) - Rv()),
            (C(1) - Dv(), C(2) - Dv()),
            (C(5), Mv() * C(4)))
# off-lattice corner state, slots (m, b, e, f) = (m, r, d, s):
# OLF = ((-1-b,-b),(1-e,1-e),(2-f,2-f),(5,4m))
OLF_FORM = ((C(-1) - Rv(), C(0) - Rv()),
            (C(1) - Dv(), C(1) - Dv()),
            (C(2) - Sv(), C(2) - Sv()),
            (C(5), Mv() * C(4)))

# INC' = (4b+4e+8)m - (2b^2+8be+2e^2+14b+22e+24)
INC_FORM = (Mv() * (Rv() * C(4) + Dv() * C(4) + C(8))
            - C(2) * mpow(Rv(), 2) - C(8) * Rv() * Dv()
            - C(2) * mpow(Dv(), 2) - Rv() * C(14)
            - Dv() * C(22) - C(24))
# the prefix INC (K2341's closed form):
#   (4b+2e+6)m - 2(b+2)(b+2e+3)
INCP_FORM = (Mv() * (Rv() * C(4) + Dv() * C(2) + C(6))
             - C(2) * (Rv() + C(2))
             * (Rv() + Dv() * C(2) + C(3)))
# global domain: m >= m0 = 2b+2e+9, wedge b >= e+1, e >= 1
M0 = Rv() * C(2) + Dv() * C(2) + C(9)
# prefix domain: m >= 2b+e+7 (K2341's m0; the L7 boundary)
M0P = Rv() * C(2) + Dv() + C(7)


class DomW(Dom):
    """Wedge domain: m >= B, b >= e+1, e >= elo (as in
    B4T18/K2338/K2340/K2341; the published Dom blob is
    subclassed, not modified)."""

    def __init__(self, m_bound, elo=1):
        self.m_bound = m_bound
        self.rlo = None
        self.dlo = elo
        self.slo = None
        self.r_minus_s = None

    def plan(self):
        return [(1, Dv() + C(1) + Rv()),
                (2, C(self.dlo) + Dv())]

    def __repr__(self):
        return ("m >= (%s), b >= e+1, e >= %d (wedge)"
                % (self.m_bound, self.dlo))


class DomOff(Dom):
    """Off-wedge probe domain: e >= 1, b = e - u with
    u >= 0 (i.e. e >= b, a superset of the off-wedge
    region).  As in B4T18/K2338/K2340/K2341."""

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


class DomWL(Dom):
    """Wedge + e_minus_t link (NEW link type, dual of
    K2338's d_minus_s): m >= B, b >= e+1, e >= t+2 >= 2.
    Plan: b := e+1+R', e := t+2+D'; slot 3 (t) stays
    nonnegative."""

    def __init__(self, m_bound):
        self.m_bound = m_bound
        self.rlo = None
        self.dlo = None
        self.slo = None
        self.r_minus_s = None

    def plan(self):
        return [(1, Dv() + C(1) + Rv()),
                (2, Sv() + C(2) + Dv())]

    def __repr__(self):
        return ("m >= (%s), b >= e+1, e >= t+2 >= 2 "
                "(wedge + e_minus_t link)" % self.m_bound)


class DomOL(Dom):
    """Off-lattice corner domain: m >= B, wedge
    b >= e+1 >= 3, e >= f+1 >= 2 (the d_minus_s link
    f <= e-1); slot 3 carries f-1 >= 0, i.e. f >= 1."""

    def __init__(self, m_bound, elo=2):
        self.m_bound = m_bound
        self.rlo = None
        self.dlo = elo
        self.slo = None
        self.r_minus_s = None

    def plan(self):
        return [(1, Dv() + C(1) + Rv()),
                (2, Sv() + C(1) + Dv()),
                (3, C(1) + Sv())]

    def __repr__(self):
        return ("m >= (%s), b >= e+1, e >= f+1 >= 2, "
                "f >= 1 (wedge + d_minus_s link)"
                % self.m_bound)


def _push_ok(src, i, j, orc, tag):
    inc = step_inc(src[i][0], src[j][1])
    ok(orc.ge(inc, C(4)), "%s: inc < 4" % tag)
    st = sym_apply_poly(src, i, j, orc)
    check_valid(st, orc, tag + "/out")
    return inc, st


# ======================================================================
# Prefix chain L1-L7 (identical states to K2339/K2341;
# re-proved here, self-contained).
# ======================================================================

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
    LEMMA_LOG["L2"] = {"domain": "m >= t+4, t >= 0",
                        "step": "(0,1)",
                        "maps": "B(t) -> B(t+1)", "inc": "2m"}
    note("L2: b-loop B(t) ->(0,1)-> B(t+1) proved on "
         "m>=t+4, t>=0 (inc 2m, independent of t)")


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
    LEMMA_LOG["L3"] = {"domain": "m >= b+5, b >= 1",
                        "step": "(1,1)",
                        "maps": "B(b) -> E(0)",
                        "inc": "2m-2b-4"}
    note("L3: mid1 B(b) ->(1,1)-> E(0) proved on m>=b+5, "
         "b>=1 (inc 2m-2b-4)")


def lemma_L4a():
    """first (1,2) loop: E(t) ->(1,2)-> E(t+1) on
    m >= b+t+6, b >= t+2, t >= 0; inc = 2m-2b-4.  No merge
    (the singleton -t-1 would merge into block 0 only at
    t = b-1, excluded by the r_minus_s link b >= t+2)."""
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
        "note": "no merge (needs t = b-1, excluded by "
                "b >= t+2); the merge is the L4b push"}
    note("L4a: first (1,2) loop E(t) ->(1,2)-> E(t+1) "
         "proved on m>=b+t+6, 0<=t<=b-2 (inc 2m-2b-4; no "
         "merge via b >= t+2)")


def lemma_L4b():
    """merge1: E(b-1) ->(1,2)-> M1 on m >= 2b+5, b >= 1;
    inc = 2m-2b-4.  The singleton (1-b,1-b) merges into
    block 0 with the TIGHT identity -b = (-1-b)+1."""
    dom = Dom(m_bound=Rv() * C(2) + C(5), rlo=1)
    orc = Oracle(dom)
    src = subst_state(E_FORM, 3, Rv() - C(1))      # t := b-1
    check_valid(src, orc, "L4b/src")
    inc, st = _push_ok(src, 1, 2, orc, "L4b")
    ok(inc == Mv() * C(2) - Rv() * C(2) - C(4),
       "L4b: merge push inc != 2m-2b-4")
    ok(st == M1_FORM,
       "L4b: reached %s want %s" % (st, M1_FORM))
    LEMMA_LOG["L4b"] = {
        "domain": "m >= 2b+5, b >= 1", "step": "(1,2)",
        "maps": "E(b-1) -> M1", "inc": "2m-2b-4",
        "note": "the singleton (1-b,1-b) merges into "
                "block 0 with the TIGHT identity "
                "-b = (-1-b)+1"}
    note("L4b: merge1 E(b-1) ->(1,2)-> M1 proved on "
         "m>=2b+5 (inc 2m-2b-4; tight merge into block 0)")


def lemma_L5():
    """mid2: M1 ->(1,1)-> N(0) on m >= 2b+7, b >= 1;
    inc = 2m-4b-8 (the second (1,1) push; block2/3
    adjacency is a tight identity)."""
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
        "note": "the SECOND (1,1) push; block2/3 adjacency "
                "is a tight identity"}
    note("L5: mid2 M1 ->(1,1)-> N(0) proved on m>=2b+7 "
         "(inc 2m-4b-8; the second (1,1) push)")


def lemma_L6():
    """second (1,2) loop: N(t) ->(1,2)-> N(t+1) on
    m >= 2b+t+8, b >= t+2, t >= 0; inc = 2m-4b-8.  The
    wandering singleton (1-t,1-t) does NOT merge into
    block 0 (-1-b,-b) on this domain (merge would need
    t = b-1 or t = b+2, both excluded by b >= t+2)."""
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
        "note": "no merge (needs t = b-1 or b+2, excluded "
                "by b >= t+2)"}
    note("L6: second (1,2) loop N(t) ->(1,2)-> N(t+1) "
         "proved on m>=2b+t+8, b>=t+2 (inc 2m-4b-8)")


def lemma_L7():
    """merge2: N(e-1) ->(1,2)-> G on m >= 2b+e+7 = the
    prefix m0 (TIGHT), wedge b >= e+1; inc = 2m-4b-8.
    The singleton (2-e,2-e) does NOT merge into block 0
    exactly on the wedge (the merge fires at e = b).  Note
    the domain is the PREFIX boundary 2b+e+7, NOT the
    global m0 = 2b+2e+9 (the tail lemmas need the slack)."""
    dom = DomW(m_bound=M0P, elo=1)
    orc = Oracle(dom)
    src = subst_state(N_FORM, 3, Dv() - C(1))      # t := e-1
    check_valid(src, orc, "L7/src")
    inc, st = _push_ok(src, 1, 2, orc, "L7")
    ok(inc == Mv() * C(2) - Rv() * C(4) - C(8),
       "L7: merge push inc != 2m-4b-8")
    ok(st == G_FORM, "L7: reached %s want %s" % (st, G_FORM))
    LEMMA_LOG["L7"] = {
        "domain": "m >= 2b+e+7 (prefix m0, tight), "
                  "b >= e+1, e >= 1",
        "step": "(1,2)", "maps": "N(e-1) -> G",
        "inc": "2m-4b-8",
        "note": "NO merge into block 0 exactly on the "
                "wedge (the merge fires at e = b, W2); the "
                "domain corner is the PREFIX m0 (the global "
                "m0 = 2b+2e+9 has tail slack)"}
    note("L7: merge2 N(e-1) ->(1,2)-> G proved on "
         "m>=2b+e+7 (prefix m0, TIGHT), wedge (inc "
         "2m-4b-8; no merge exactly on the wedge)")


# ======================================================================
# Tail chain L8/L9/L10 and the wedge W1/W2.
# ======================================================================

def lemma_L8():
    """Tail entry: G ->(2,2)-> H(0) on m >= 2b+e+9, wedge,
    e >= 1; inc = 2m-12-4b-2e.  The new singleton (2,2) is
    separated from block 1 [1-e,1-e] by the gap e >= 1 and
    from block 3 by the domain; block 3 of H(0) is
    [4, m-5-2b-e], nonempty exactly on the domain."""
    dom = DomW(m_bound=Rv() * C(2) + Dv() + C(9), elo=1)
    orc = Oracle(dom)
    check_valid(G_FORM, orc, "L8/src")
    inc, st = _push_ok(G_FORM, 2, 2, orc, "L8")
    ok(inc == Mv() * C(2) - Rv() * C(4) - Dv() * C(2)
       - C(12), "L8: (2,2) push inc != 2m-12-4b-2e")
    tgt = subst_state(H_FORM, 3, C(0))
    ok(st == tgt, "L8: reached %s want %s" % (st, tgt))
    LEMMA_LOG["L8"] = {
        "domain": "m >= 2b+e+9, b >= e+1, e >= 1",
        "step": "(2,2)", "maps": "G -> H(0)",
        "inc": "2m-12-4b-2e",
        "note": "the FIRST (2,2) push of the series' tail "
                "chains; block 3 of H(0) = [4, m-5-2b-e] "
                "nonempty exactly on the domain (tight)"}
    note("L8: tail entry G ->(2,2)-> H(0) proved on "
         "m>=2b+e+9, wedge (inc 2m-12-4b-2e)")


def lemma_L9():
    """Tail loop: H(t) ->(2,3)-> H(t+1) on
    m >= 2b+e+t+10, wedge, e >= t+2 (DomWL); inc =
    2m-12-4b-2e (t-independent).  NEW link type
    e_minus_t (dual of K2338's d_minus_s): the created
    singleton (1-t,1-t) is adjacent to block 1's hi 1-e
    exactly at t = e-1, where the L10 merge fires; the
    loop runs t = 0..e-2, inside the link with margin
    e-t-2 >= 1.  The output block 3 [4, m-6-2b-e-t] is
    nonempty exactly on the domain (tight)."""
    dom = DomWL(m_bound=Rv() * C(2) + Dv() + Sv() + C(10))
    orc = Oracle(dom)
    check_valid(H_FORM, orc, "L9/src")
    inc, st = _push_ok(H_FORM, 2, 3, orc, "L9")
    ok(inc == Mv() * C(2) - Rv() * C(4) - Dv() * C(2)
       - C(12), "L9: (2,3) push inc != 2m-12-4b-2e")
    tgt = subst_state(H_FORM, 3, Sv() + C(1))
    ok(st == tgt, "L9: reached %s want %s" % (st, tgt))
    LEMMA_LOG["L9"] = {
        "domain": "m >= 2b+e+t+10, b >= e+1, e >= t+2 >= 2",
        "step": "(2,3)", "maps": "H(t) -> H(t+1)",
        "inc": "2m-12-4b-2e",
        "note": "NEW link type e_minus_t (dual of K2338's "
                "d_minus_s): the singleton (1-t,1-t) merges "
                "into block 1 exactly at t = e-1 (the L10 "
                "merge); tight output block 3"}
    note("L9: tail loop H(t) ->(2,3)-> H(t+1) proved on "
         "m>=2b+e+t+10, wedge, e>=t+2 (inc 2m-12-4b-2e, "
         "t-independent; NEW e_minus_t link, dual of "
         "K2338's d_minus_s)")


def lemma_L10():
    """Tail merge: H(e-1) ->(2,3)-> G' on m >= m0 =
    2b+2e+9 (TIGHT), wedge; inc = 2m-12-4b-2e.  The
    singleton (2-e,2-e) merges into block 1 [1-e,1-e]
    with the TIGHT identity 2-e = (1-e)+1; it would merge
    into block 0 exactly at b = e-1 (excluded by the
    wedge, D4b); y+1 = m-3-2b-2e merges into block 4
    with a tight identity.  The output block 2
    [4, m-5-2b-2e] is nonempty exactly on the domain
    (E2)."""
    dom = DomW(m_bound=M0, elo=1)
    orc = Oracle(dom)
    src = subst_state(H_FORM, 3, Dv() - C(1))      # t := e-1
    check_valid(src, orc, "L10/src")
    inc, st = _push_ok(src, 2, 3, orc, "L10")
    ok(inc == Mv() * C(2) - Rv() * C(4) - Dv() * C(2)
       - C(12), "L10: merge push inc != 2m-12-4b-2e")
    ok(st == G2_FORM,
       "L10: reached %s want %s" % (st, G2_FORM))
    LEMMA_LOG["L10"] = {
        "domain": "m >= 2b+2e+9 = m0 (TIGHT), b >= e+1, "
                  "e >= 1",
        "step": "(2,3)", "maps": "H(e-1) -> G'",
        "inc": "2m-12-4b-2e",
        "note": "the singleton (2-e,2-e) merges into "
                "block 1 with the TIGHT identity 2-e = "
                "(1-e)+1; a block-0 merge would fire at "
                "b = e-1 (excluded by the wedge, D4b)"}
    note("L10: tail merge H(e-1) ->(2,3)-> G' proved on "
         "m>=m0=2b+2e+9 (TIGHT), wedge (inc 2m-12-4b-2e)")


def lemma_W1():
    """Wedge validity: G'(b,e) is a valid 5-block state for
    all b >= e+1 >= 2 and m >= m0 (DomW)."""
    orc = Oracle(DomW(m_bound=M0, elo=1))
    check_valid(G2_FORM, orc, "W1/G'")
    LEMMA_LOG["W1"] = {
        "domain": "b >= e+1, e >= 1, m >= 2b+2e+9",
        "claim": "G'(b,e,m) is a valid block state on the "
                 "whole wedge domain (oracle via the DomW "
                 "plan)"}
    note("W1: G'(b,e,m) valid on the wedge b>=e+1, e>=1, "
         "m>=m0 (DomW wedge plan)")


def lemma_W2():
    """Off-wedge invalidity: e >= b => the block0/block1
    gap b+1-e <= 1 < 2, so G' is NOT a valid block state
    for ANY m (the gap is m-free).  The census wedge of
    this template is QUADRUPLY structural: the L7 prefix
    no-merge (e = b), the L9 loop-range link (b >= t+2 at
    t = e-2, margin b-e+2 >= 3), the L10 block-0 no-merge
    (b = e-1) and this gap (D4b)."""
    orc = Oracle(DomOff())
    gap = G2_FORM[1][0] - G2_FORM[0][1]   # (1-e)-(-b) = b+1-e
    ok(gap == Rv() - Dv() + C(1),
       "W2: gap polynomial != b+1-e")
    ok(orc.le(gap, C(1)),
       "W2: gap b+1-e > 1 somewhere on e >= b")
    ok(all(e[0] == 0 for e in gap.c),
       "W2: gap is not m-free")
    LEMMA_LOG["W2"] = {
        "domain": "e >= 1, b <= e (off-wedge probe, m-free)",
        "claim": "gap b+1-e <= 1 < 2, so G' is not a valid "
                 "block state for ANY m when e >= b; the "
                 "census wedge is QUADRUPLY structural "
                 "(L7 no-merge, L9 range link, L10 block-0 "
                 "no-merge, W2 gap)"}
    note("W2: off-wedge e>=b => gap b+1-e <= 1 < 2 => G' "
         "invalid for all m (universal; the census wedge is "
         "a theorem, QUADRUPLY structural)")


# ======================================================================
# Edge layers E1/E1c/E1b/E1c2/E2 and the m0-3 layer E3.
# ======================================================================

def lemma_E1():
    """Edge m = m0-1: every push fires; the last (2,3)
    push (acting on H(e-1)) annihilates the 4-block
    singleton [4,4]; the reached state is the 3-block
    ((-1-b,-b),(1-e,2-e),(5,4m)) with last inc 2e+4.
    Margins at the corner: L8 e-1 (tight at e = 1), L9
    worst t = e-2 exactly 0 (TIGHT)."""
    orc = Oracle(DomW(m_bound=C(0), elo=1))
    src = subst_state(H_FORM, 3, Dv() - C(1))       # t := e-1
    src = subst_state(src, 0, M0 - C(1))            # m := m0-1
    check_valid(src, orc, "E1/src")
    x = src[2][0]
    y = src[3][1]
    ok(x == C(3) - Dv() and y == C(4),
       "E1: block2/block3 of H(e-1) at m=m0-1 are not "
       "(3-e,3-e)/[4,4]")
    inc, st = _push_ok(src, 2, 3, orc, "E1")
    ok(inc == Dv() * C(2) + C(4), "E1: edge push inc != 2e+4")
    tgt = subst_state(E1T_FORM, 0, M0 - C(1))
    ok(st == tgt, "E1: reached %s want %s" % (st, tgt))
    ok(len(st) == 3, "E1: edge final state is not 3-block")
    LEMMA_LOG["E1"] = {
        "domain": "m = 2b+2e+8 = m0-1, b >= e+1, e >= 1",
        "step": "(2,3) (final)", "maps":
        "H(e-1) -> ((-1-b,-b),(1-e,2-e),(5,4m))",
        "inc": "2e+4",
        "note": "completes; the 4-block singleton [4,4] "
                "vanishes; the 3-block state is the census "
                "HOLE of the quasi group (outside the "
                "4-block universe); margins: L8 e-1 (tight "
                "at e=1), L9 t=e-2 exactly 0 (tight)"}
    note("E1: edge m=m0-1 proved: the grammar completes, "
         "the 4-block singleton annihilates; reached state "
         "is the 3-block ((-1-b,-b),(1-e,2-e),(5,4m)), "
         "last inc 2e+4")


def lemma_E1c():
    """E1c: the identity 2e+4 == 2m-12-4b-2e at m = m0-1,
    so the E1 edge total inc equals the law closed form:
    the census hole state is inc-ON-law."""
    last_regime = Mv() * C(2) - Rv() * C(4) - Dv() * C(2) \
        - C(12)
    at_edge = subst(last_regime, 0, M0 - C(1))
    ok(at_edge == Dv() * C(2) + C(4),
       "E1c: 2m-12-4b-2e at m0-1 != 2e+4")
    LEMMA_LOG["E1c"] = {
        "domain": "m = m0-1 (symbolic)",
        "claim": "the regime per-step formula equals the "
                 "edge last-inc 2e+4 at m = m0-1, so the "
                 "E1 total inc == the law closed form (the "
                 "hole state is inc-on-law)"}
    note("E1c: identity 2m-12-4b-2e == 2e+4 at m=m0-1 "
         "proved: the E1 edge total inc is ON the law "
         "(the census hole state is inc-on-law)")


def lemma_E1b():
    """Edge m = m0-2: NO stall; the grammar EXITS the
    regime.  Two degenerate cases converge to
    S = ((-1-b,-b),(1-e,1-e),(3-e,3-e),(m-2b-2e-2,4m)):
      e = 1:  the L8 push degenerates (block 2 of G is
              [3,4] at m = 2b+9; the push fires and
              empties it), inc 4 == regime 2e+2;
      e >= 2: L8 (margin e-2 >= 0, tight at e=2) and the
              L9 pushes t = 0..e-3 (margin e-t-3 >= 0,
              tight at t = e-3) are inside their domains;
              the push at t = e-2 degenerates (block 3 of
              H(e-2) is the singleton [4,4]), inc 2e+2 ==
              regime (identity);
    then the final (2,3) push on S fires with inc
    8m+2e-4 (NOT the regime formula -- the regime exit)
    and reaches
    P = ((-1-b,-b),(1-e,2-e),(m-2b-2e-2,4m-1),
         (4m+1,4m+1)),
    universal in m >= m0-2 on the wedge -- the published
    anomalous-prefix member of the quasi (2,1) group
    (state and inc)."""
    # ---- case e = 1: the L8 push at m = 2b+9 ----
    orc1 = Oracle(Dom(m_bound=C(0), rlo=2))
    src1 = subst_state(G_FORM, 2, C(1))             # e := 1
    src1 = subst_state(src1, 0, Rv() * C(2) + C(9))  # 2b+9
    check_valid(src1, orc1, "E1b/e1/src")
    x = src1[2][0]
    y = src1[2][1]
    ok(x == C(3) and y == C(4),
       "E1b: block2 of G at m=2b+9 (e=1) is not [3,4]")
    inc1, st1 = _push_ok(src1, 2, 2, orc1, "E1b/e1")
    ok(inc1 == C(4), "E1b/e1: degenerate push inc != 4")
    tgt1 = subst_state(subst_state(S_FORM, 2, C(1)), 0,
                       Rv() * C(2) + C(9))
    ok(st1 == tgt1, "E1b/e1: reached %s want %s"
       % (st1, tgt1))
    # ---- case e >= 2: the push at t = e-2 ----
    orc2 = Oracle(DomW(m_bound=C(0), elo=2))
    src2 = subst_state(H_FORM, 3, Dv() - C(2))       # t := e-2
    src2 = subst_state(src2, 0, M0 - C(2))           # m0-2
    check_valid(src2, orc2, "E1b/ege2/src")
    x = src2[2][0]
    y = src2[3][1]
    ok(x == C(4) - Dv() and y == C(4),
       "E1b: block3 of H(e-2) at m=m0-2 is not the "
       "singleton [4,4]")
    inc2, st2 = _push_ok(src2, 2, 3, orc2, "E1b/ege2")
    tgt2 = subst_state(S_FORM, 0, M0 - C(2))
    ok(st2 == tgt2, "E1b/ege2: reached %s want %s"
       % (st2, tgt2))
    # ---- the final push: S ->(2,3)-> P, universal in m ----
    orc3 = Oracle(DomW(m_bound=M0 - C(2), elo=1))
    check_valid(S_FORM, orc3, "E1b/final/src")
    inc3, st3 = _push_ok(S_FORM, 2, 3, orc3, "E1b/final")
    ok(inc3 == Mv() * C(8) + Dv() * C(2) - C(4),
       "E1b: final push inc != 8m+2e-4")
    ok(st3 == P_FORM, "E1b/final: reached %s want %s"
       % (st3, P_FORM))
    LEMMA_LOG["E1b"] = {
        "domain": "m >= m0-2 = 2b+2e+7, b >= e+1, e >= 1",
        "step": "(2,3) (final)", "maps":
        "S(b,e,m) -> P(b,e,m) (regime exit, NO stall)",
        "inc": "8m+2e-4",
        "note": "two cases converge to S (e=1: the L8 push "
                "empties block 2; e>=2: the t=e-2 push "
                "empties block 3; both degenerate incs == "
                "the regime value 2e+2 by identity); the "
                "final push inc is NOT the regime formula "
                "(the exit); P is EXACTLY the published "
                "anomalous-prefix member of the quasi (2,1) "
                "group"}
    note("E1b: edge m=m0-2 proved: NO stall; two cases "
         "converge to S and the final push reaches the "
         "regime-exit state P with last inc 8m+2e-4 (P is "
         "exactly the quasi group's anomalous prefix)")


def lemma_E1c2():
    """E1c2 (the P-inc identity): at m = m0-2 every push
    except the final one follows the regime per-step
    formula (the degenerate push's inc -- 4 at e = 1,
    2e+2 at e >= 2 -- EQUALS the regime formula
    2m-12-4b-2e there, an identity), so the P-state total
    inc is
        INC'(b,e,m) + 6m + 4b + 4e + 8
    (an identity; at (2,1), m=13: 160+78+8+4+8 = 258, the
    published anomalous-prefix inc)."""
    regime = Mv() * C(2) - Rv() * C(4) - Dv() * C(2) - C(12)
    at_m0m2 = subst(regime, 0, M0 - C(2))
    ok(at_m0m2 == Dv() * C(2) + C(2),
       "E1c2: 2m-12-4b-2e at m0-2 != 2e+2 (the e>=2 "
       "degenerate push inc)")
    ok(subst(at_m0m2, 2, C(1)) == C(4),
       "E1c2: 2m-12-4b-2e at m0-2 (e=1) != 4 (the e=1 "
       "degenerate push inc)")
    xtotal = INC_FORM + Mv() * C(6) + Rv() * C(4) \
        + Dv() * C(4) + C(8)
    at_edge = subst(xtotal, 0, M0 - C(2))
    want = (subst(INC_FORM, 0, M0 - C(2))
            + (M0 - C(2)) * C(6) + Rv() * C(4)
            + Dv() * C(4) + C(8))
    ok(at_edge == want,
       "E1c2: P-total identity substitution mismatch")
    ok(subst(subst(at_edge, 1, C(2)), 2, C(1)) == C(258),
       "E1c2: P-total at (2,1) != 258 (the published "
       "anomalous-prefix inc)")
    LEMMA_LOG["E1c2"] = {
        "domain": "m = m0-2 (symbolic)",
        "claim": "the P-state total inc == INC' + "
                 "6m+4b+4e+8 (the degenerate push's inc "
                 "EQUALS the regime formula at m0-2; only "
                 "the final push deviates); at (2,1): 258, "
                 "the published anomalous-prefix inc"}
    note("E1c2: P-inc identity proved: P-total == "
         "INC'+6m+4b+4e+8 (at (2,1): 258, the published "
         "anomalous-prefix inc)")


def lemma_E2():
    """G' block 2 has hi-lo = m-2b-2e-9 (identity), so
    (given the wedge) G' is a valid state iff
    m >= 2b+2e+9 = m0: the ray starts EXACTLY at m0 (the
    structural edge law)."""
    lo = G2_FORM[2][0]
    hi = G2_FORM[2][1]
    ok(hi - lo == Mv() - Rv() * C(2) - Dv() * C(2) - C(9),
       "E2: block 2 length != m-2b-2e-9")
    LEMMA_LOG["E2"] = {
        "domain": "wedge (symbolic identity)",
        "claim": "G' block 2 length m-2b-2e-9: valid iff "
                 "m >= m0 (tight) -- the ray starts exactly "
                 "at m0"}
    note("E2: block 2 length identity proved: G' valid iff "
         "m >= m0 (the ray starts EXACTLY at m0)")


def lemma_E3():
    """The m0-3 layer, universal:
    E3a: e = 1 STALLS: G(b,1,2b+8) block 2 = [3,3]
         singleton, the (2,2) push has x == y (skip);
         the identity m0(b,1)-3 = 2b+8 = K2341's m0(b,1).
    E3b: e >= 2 completes to
         S' = ((-1-b,-b),(1-e,1-e),(4-e,4-e),
               (m-2b-2e-1,4m));
         e = 2: the L8 push degenerates (block 2 of G is
         [3,4], inc 4 == regime 2e);
         e >= 3: L8 normal (block 2 -> [4, e+1], tight at
         e = 3), the L9 pushes t = 0..e-4 normal, the push
         t = e-3 degenerates (block 3 of H(e-3) is [4,4],
         inc 2e == regime).
    E3c: TWO exit pushes (each inc 8m+2e-6, universal in
         m >= m0-3 on the wedge, e >= 2):
         S' -> S'' -> the E3 final state
         ((-1-b,-b),(1-e,2-e),(m-2b-2e-1,4m-2),(4m,4m+1)).
    E3d: composition identity at m0-3: total =
         INCP(m0-3) + (e-1)*2e + 2*(8m+2e-6)|m0-3
         = 6b^2+8be+6e^2+58b+50e+108.
    E3e: cap difference = 6b^2+8be+6e^2+18b+10e-12,
         strictly increasing in b and e, corner (3,2) =
         188 > 0: the m0-3 layer is UNIVERSALLY
         census-invisible."""
    # ---- E3a: e = 1 stalls ----
    src = subst_state(G_FORM, 2, C(1))               # e := 1
    src = subst_state(src, 0, Rv() * C(2) + C(8))     # 2b+8
    ok(src[2] == (C(3), C(3)),
       "E3a: block 2 of G(b,1,2b+8) is not the singleton "
       "[3,3]")
    x = src[2][0]
    y = src[2][1]
    ok(x == y, "E3a: x != y at the stall point")
    ok(Rv() * C(2) + C(8) == subst(
        Rv() * C(2) + Dv() * C(2) + C(9) - C(3), 2, C(1)),
       "E3a: m0(b,1)-3 != 2b+8 (== K2341's m0(b,1))")
    LEMMA_LOG["E3a"] = {
        "domain": "m = m0(b,1)-3 = 2b+8, e = 1",
        "claim": "the (2,2) push has x == y == 3: the "
                 "grammar STALLS; the m0-3 layer is empty "
                 "for e = 1 (and m0(b,1)-3 = 2b+8 equals "
                 "K2341's m0(b,1), an identity)"}
    note("E3a: e=1 stalls at m0-3 = 2b+8 (x == y == 3; "
         "m0(b,1)-3 == K2341's m0(b,1))")
    # ---- E3b: e >= 2 completes to S' ----
    orc1 = Oracle(Dom(m_bound=C(0), rlo=3))
    src1 = subst_state(G_FORM, 2, C(2))               # e := 2
    src1 = subst_state(src1, 0, Rv() * C(2) + C(10))  # 2b+10
    check_valid(src1, orc1, "E3b/e2/src")
    x = src1[2][0]
    y = src1[2][1]
    ok(x == C(3) and y == C(4),
       "E3b: block2 of G at m=2b+10 (e=2) is not [3,4]")
    inc1, st1 = _push_ok(src1, 2, 2, orc1, "E3b/e2")
    ok(inc1 == C(4), "E3b/e2: degenerate push inc != 4")
    tgt1 = subst_state(subst_state(S2_FORM, 2, C(2)), 0,
                       Rv() * C(2) + C(10))
    ok(st1 == tgt1, "E3b/e2: reached %s want %s"
       % (st1, tgt1))
    orc2 = Oracle(DomW(m_bound=C(0), elo=3))
    src2 = subst_state(H_FORM, 3, Dv() - C(3))        # t := e-3
    src2 = subst_state(src2, 0, M0 - C(3))           # m0-3
    check_valid(src2, orc2, "E3b/ege3/src")
    x = src2[2][0]
    y = src2[3][1]
    ok(x == C(5) - Dv() and y == C(4),
       "E3b: block3 of H(e-3) at m=m0-3 is not the "
       "singleton [4,4]")
    inc2, st2 = _push_ok(src2, 2, 3, orc2, "E3b/ege3")
    tgt2 = subst_state(S2_FORM, 0, M0 - C(3))
    ok(st2 == tgt2, "E3b/ege3: reached %s want %s"
       % (st2, tgt2))
    LEMMA_LOG["E3b"] = {
        "domain": "m = m0-3, b >= e+1, e >= 2",
        "step": "(2,2)/(2,3) (degenerate)",
        "maps": "G/H(e-3) -> S'",
        "inc": "4 (e=2) / 2e (e>=3) == regime 2e",
        "note": "both degenerate incs EQUAL the regime "
                "value 2e at m0-3 (identity); margins: L8 "
                "e-3 (tight at e=3; e=2 degenerates), L9 "
                "t=e-4 exactly 0 (tight)"}
    note("E3b: m0-3 layer: e>=2 completes to S' (e=2: the "
         "L8 push degenerates; e>=3: the t=e-3 push "
         "degenerates; both incs == regime 2e)")
    # ---- E3c: the two exit pushes ----
    orc3 = Oracle(DomW(m_bound=M0 - C(3), elo=2))
    check_valid(S2_FORM, orc3, "E3c1/src")
    inc3, st3 = _push_ok(S2_FORM, 2, 3, orc3, "E3c1")
    ok(inc3 == Mv() * C(8) + Dv() * C(2) - C(6),
       "E3c1: exit push inc != 8m+2e-6")
    ok(st3 == S3_FORM, "E3c1: reached %s want %s"
       % (st3, S3_FORM))
    check_valid(S3_FORM, orc3, "E3c2/src")
    inc4, st4 = _push_ok(S3_FORM, 2, 3, orc3, "E3c2")
    ok(inc4 == Mv() * C(8) + Dv() * C(2) - C(6),
       "E3c2: exit push inc != 8m+2e-6")
    ok(st4 == E3F_FORM, "E3c2: reached %s want %s"
       % (st4, E3F_FORM))
    LEMMA_LOG["E3c"] = {
        "domain": "m >= m0-3, b >= e+1, e >= 2",
        "step": "(2,3) x2 (exits)", "maps":
        "S' -> S'' -> E3 final",
        "inc": "8m+2e-6 each (NOT the regime; two exits)"}
    note("E3c: two exit pushes proved (each inc 8m+2e-6, "
         "universal in m >= m0-3): S' -> S'' -> the E3 "
         "final state")
    # ---- E3d: composition identity at m0-3 ----
    regime = Mv() * C(2) - Rv() * C(4) - Dv() * C(2) - C(12)
    at_m0m3 = subst(regime, 0, M0 - C(3))
    ok(at_m0m3 == Dv() * C(2),
       "E3d: regime at m0-3 != 2e")
    exit_inc = Mv() * C(8) + Dv() * C(2) - C(6)
    at_m0m3x = subst(exit_inc, 0, M0 - C(3))
    ok(at_m0m3x == Rv() * C(16) + Dv() * C(18) + C(42),
       "E3d: exit inc at m0-3 != 16b+18e+42")
    total = (subst(INCP_FORM, 0, M0 - C(3))
             + (Dv() - C(1)) * (Dv() * C(2))
             + at_m0m3x * C(2))
    tgt_total = (Rv() * Rv() * C(6) + Rv() * Dv() * C(8)
                 + Dv() * Dv() * C(6) + Rv() * C(58)
                 + Dv() * C(50) + C(108))
    ok(total == tgt_total,
       "E3d: m0-3 total != 6b^2+8be+6e^2+58b+50e+108")
    ok(subst(subst(tgt_total, 1, C(3)), 2, C(2)) == C(508),
       "E3d: total at (3,2) != 508 (replay-verified)")
    LEMMA_LOG["E3d"] = {
        "domain": "m = m0-3, e >= 2 (symbolic)",
        "claim": "total = INCP(m0-3) + (e-1)*2e + "
                 "2*(8m+2e-6)|m0-3 = "
                 "6b^2+8be+6e^2+58b+50e+108 "
                 "(all tail pushes except the two exits "
                 "carry the regime value 2e at m0-3, by "
                 "identity)"}
    note("E3d: composition identity proved: the m0-3 total "
         "is 6b^2+8be+6e^2+58b+50e+108 (at (3,2): 508, "
         "replay-verified)")
    # ---- E3e: universal invisibility ----
    diff = total - (M0 - C(3)) * C(20)
    tgt_diff = (Rv() * Rv() * C(6) + Rv() * Dv() * C(8)
                + Dv() * Dv() * C(6) + Rv() * C(18)
                + Dv() * C(10) - C(12))
    ok(diff == tgt_diff,
       "E3e: cap difference != "
       "6b^2+8be+6e^2+18b+10e-12")
    d_b = subst(tgt_diff, 1, Rv() + C(1)) - tgt_diff
    d_e = subst(tgt_diff, 2, Dv() + C(1)) - tgt_diff
    ok(d_b == Rv() * C(12) + Dv() * C(8) + C(24),
       "E3e: b-increment != 12b+8e+24")
    ok(d_e == Rv() * C(8) + Dv() * C(12) + C(16),
       "E3e: e-increment != 8b+12e+16")
    sh_b = subst(subst(d_b, 1, C(3) + Rv()), 2, C(2) + Dv())
    sh_e = subst(subst(d_e, 1, C(3) + Rv()), 2, C(2) + Dv())
    ok(all(v > 0 for v in sh_b.c.values()),
       "E3e: b-increment not positive on b>=3, e>=2")
    ok(all(v > 0 for v in sh_e.c.values()),
       "E3e: e-increment not positive on b>=3, e>=2")
    ok(subst(subst(tgt_diff, 1, C(3)), 2, C(2)) == C(188),
       "E3e: corner (3,2) cap difference != 188")
    LEMMA_LOG["E3e"] = {
        "domain": "wedge, e >= 2 (universal)",
        "claim": "cap difference 6b^2+8be+6e^2+18b+10e-12 "
                 "is strictly increasing in b (12b+8e+24) and "
                 "e (8b+12e+16) with corner (3,2) = 188 > 0: the m0-3 layer "
                 "is UNIVERSALLY census-invisible"}
    note("E3e: the m0-3 layer is universally invisible "
         "(cap difference strictly increasing, corner "
         "(3,2) = 188 > 0)")


# ======================================================================
# The off-lattice corner theorem OL1/OL1c/OL2/OL3.
# ======================================================================

def lemma_OL():
    """OL1: the off-lattice corner push.  For every wedge
    (b,e), e >= 2, and 1 <= f <= e-1, at the corner
    m = 2b+e+f+8: H(f-1) has block 3 = [4,4] (singleton);
    the push (2,3) annihilates it and lands the 4-block
    corner state OLF = ((-1-b,-b),(1-e,1-e),(2-f,2-f),
    (5,4m)); inc 2f+4 == regime (OL1c).  The singleton
    (2-f,2-f) does NOT merge into block 1 exactly on the
    d_minus_s link f <= e-1 (the merge fires at f = e --
    the on-lattice L10).  OL2: the corner total.
    OL3: the visibility classification (exactly two
    visible corners)."""
    mcorner = Rv() * C(2) + Dv() + Sv() + C(8)
    # ---- OL1: the corner push ----
    orc = Oracle(DomOL(m_bound=C(0)))
    src = subst_state(H_FORM, 3, Sv() - C(1))         # t := f-1
    src = subst_state(src, 0, mcorner)
    check_valid(src, orc, "OL1/src")
    ok(src[3] == (C(4), C(4)),
       "OL1: block 3 of H(f-1) at the corner != [4,4]")
    inc, st = _push_ok(src, 2, 3, orc, "OL1")
    ok(inc == Sv() * C(2) + C(4),
       "OL1: corner push inc != 2f+4")
    tgt = subst_state(OLF_FORM, 0, mcorner)
    ok(st == tgt, "OL1: reached %s want %s" % (st, tgt))
    ok(len(st) == 4, "OL1: corner state is not 4-block")
    LEMMA_LOG["OL1"] = {
        "domain": "m = 2b+e+f+8, b >= e+1, e >= f+1 >= 2, "
                  "f >= 1",
        "step": "(2,3) (corner)", "maps":
        "H(f-1) -> ((-1-b,-b),(1-e,1-e),(2-f,2-f),(5,4m))",
        "inc": "2f+4",
        "note": "the 4-block singleton [4,4] vanishes; the "
                "created singleton (2-f,2-f) does NOT "
                "merge into block 1 exactly on f <= e-1 "
                "(d_minus_s link; the merge at f = e is "
                "the on-lattice L10)"}
    note("OL1: off-lattice corner push proved: at "
         "m = 2b+e+f+8 the grammar lands the 4-block "
         "corner state, inc 2f+4")
    # ---- OL1c: regime identity at the corner ----
    regime = Mv() * C(2) - Rv() * C(4) - Dv() * C(2) - C(12)
    at_corner = subst(regime, 0, mcorner)
    ok(at_corner == Sv() * C(2) + C(4),
       "OL1c: regime at the corner != 2f+4")
    LEMMA_LOG["OL1c"] = {
        "domain": "m = 2b+e+f+8 (symbolic)",
        "claim": "the regime per-step formula equals the "
                 "corner push inc 2f+4 (inc-on-law)"}
    note("OL1c: identity 2m-12-4b-2e == 2f+4 at the "
         "corner proved (inc-on-law)")
    # ---- OL2: the corner total ----
    total = (subst(INCP_FORM, 0, mcorner)
             + (Sv() + C(1)) * (Sv() * C(2) + C(4)))
    tgt = (Rv() * Rv() * C(6) + Rv() * Dv() * C(4)
           + Rv() * Sv() * C(4) + Dv() * Dv() * C(2)
           + Dv() * Sv() * C(2) + Sv() * Sv() * C(2)
           + Rv() * C(34) + Dv() * C(14) + Sv() * C(12)
           + C(40))
    ok(total == tgt,
       "OL2: corner total != "
       "6b^2+4be+4bf+2e^2+2ef+2f^2+34b+14e+12f+40")
    ok(subst(subst(subst(total, 1, C(3)), 2, C(2)),
            3, C(1)) == C(286),
       "OL2: corner total at (3,2,1) != 286")
    ok(subst(subst(subst(total, 1, C(4)), 2, C(2)),
            3, C(1)) == C(374),
       "OL2: corner total at (4,2,1) != 374")
    LEMMA_LOG["OL2"] = {
        "domain": "wedge, e >= f+1 >= 2, f >= 1 (symbolic)",
        "claim": "corner total = INCP(corner) + (f+1)*"
                 "regime|corner = 6b^2+4be+4bf+2e^2+2ef+"
                 "2f^2+34b+14e+12f+40; (3,2,1): 286, "
                 "(4,2,1): 374 (the published singleton "
                 "incs)"}
    note("OL2: corner total closed form proved (at "
         "(3,2,1): 286, (4,2,1): 374 -- the published "
         "singleton incs)")
    # ---- OL3: the visibility classification ----
    V = mcorner * C(20) - total
    tgtV = (C(-6) * mpow(Rv(), 2) - C(4) * Rv() * Dv()
            - C(4) * Rv() * Sv() - C(2) * mpow(Dv(), 2)
            - C(2) * Dv() * Sv() - C(2) * mpow(Sv(), 2)
            + Rv() * C(6) + Dv() * C(6) + Sv() * C(8)
            + C(120))
    ok(V == tgtV,
       "OL3: V != -6b^2-4be-4bf-2e^2-2ef-2f^2"
       "+6b+6e+8f+120")
    d_b = V - subst(V, 1, Rv() + C(1))
    d_e = V - subst(V, 2, Dv() + C(1))
    d_f = V - subst(V, 3, Sv() + C(1))
    ok(d_b == Rv() * C(12) + Dv() * C(4) + Sv() * C(4),
       "OL3: b-decrement != 12b+4e+4f")
    ok(d_e == Rv() * C(4) + Dv() * C(4) + Sv() * C(2)
       - C(4),
       "OL3: e-decrement != 4b+4e+2f-4")
    ok(d_f == Rv() * C(4) + Dv() * C(2) + Sv() * C(4)
       - C(6),
       "OL3: f-decrement != 4b+2e+4f-6")
    # positivity on the OL domain b >= 3, e >= 2, f >= 1
    sh_b = subst(subst(subst(d_b, 1, C(3) + Rv()),
                       2, C(2) + Dv()), 3, C(1) + Sv())
    sh_e = subst(subst(subst(d_e, 1, C(3) + Rv()),
                       2, C(2) + Dv()), 3, C(1) + Sv())
    sh_f = subst(subst(subst(d_f, 1, C(3) + Rv()),
                       2, C(2) + Dv()), 3, C(1) + Sv())
    ok(all(v > 0 for v in sh_b.c.values()),
       "OL3: b-decrement not positive on the OL domain")
    ok(all(v > 0 for v in sh_e.c.values()),
       "OL3: e-decrement not positive on the OL domain")
    ok(all(v > 0 for v in sh_f.c.values()),
       "OL3: f-decrement not positive on the OL domain")
    v521 = subst(subst(subst(tgtV, 1, C(5)), 2, C(2)),
                 3, C(1))
    v431 = subst(subst(subst(tgtV, 1, C(4)), 2, C(3)),
                 3, C(1))
    v321 = subst(subst(subst(tgtV, 1, C(3)), 2, C(2)),
                 3, C(1))
    v421 = subst(subst(subst(tgtV, 1, C(4)), 2, C(2)),
                 3, C(1))
    ok(v521 == C(-54),
       "OL3: V(5,2,1) != -54 (kills b >= 5)")
    ok(v431 == C(-16),
       "OL3: V(4,3,1) != -16 (kills b = 4, e >= 3)")
    ok(v321 == C(54), "OL3: V(3,2,1) != 54")
    ok(v421 == C(6), "OL3: V(4,2,1) != 6")
    LEMMA_LOG["OL3"] = {
        "domain": "wedge b >= e+1 >= 3, e >= f+1 >= 2, "
                  "f >= 1 (universal)",
        "claim": "V strictly decreasing in b, e, f; "
                 "V(5,2,1) = -54 kills b >= 5, V(4,3,1) = "
                 "-16 kills b = 4 with e >= 3; the only "
                 "visible corners are EXACTLY (3,2,1) "
                 "(V = 54) and (4,2,1) (V = 6) -- the two "
                 "published off-lattice singletons, the "
                 "FIRST off-lattice singleton theorem of "
                 "the series"}
    note("OL3: visibility classification proved universal: "
         "V strictly decreasing in b, e, f; V(5,2,1) = -54 "
         "and V(4,3,1) = -16 kill everything except "
         "(3,2,1) (V = 54) and (4,2,1) (V = 6) -- the two "
         "published off-lattice singletons (first "
         "off-lattice singleton theorem of the series)")


# ======================================================================
# Algebra D1-D4b.
# ======================================================================

def _Qpoly(b, e):
    return (b * b + 4 * b * e + e * e + 7 * b + 11 * e
            + 12)


def _Dden(b, e):
    return 2 * b + 2 * e - 6


def _death_star(b, e):
    """Last visible m (windowed): floor(Q/D)."""
    return _Qpoly(b, e) // _Dden(b, e)


def part_D1():
    """D1: the telescope over all pushes == INC'."""
    t = Mv() * C(2)
    t = t + sum_shift(Rv(), Mv() * C(2), C(0), 1)     # L2 x b
    t = t + (Mv() * C(2) - Rv() * C(2) - C(4))        # L3
    t = t + sum_shift(Rv(), Mv() * C(2) - Rv() * C(2)
                      - C(4), C(0), 1)                # L4a x b
    t = t + sum_shift(Dv() + C(1), Mv() * C(2)
                      - Rv() * C(4) - C(8), C(0), 2)  # L5,L6,L7
    t = t + sum_shift(Dv() + C(1), Mv() * C(2)
                      - Rv() * C(4) - Dv() * C(2)
                      - C(12), C(0), 2)               # L8,L9,L10
    ok(t == INC_FORM, "D1: telescope != INC'")
    LEMMA_LOG["D1"] = {
        "domain": "symbolic identity",
        "claim": "2m + sum(L2) + L3 + sum(L4a) + "
                 "sum(L5,L6,L7) + sum(L8,L9,L10) == "
                 "INC' = (4b+4e+8)m - (2b^2+8be+2e^2+14b"
                 "+22e+24)"}
    note("D1: telescope identity proved (sum_shift over "
         "both loops and the tail)")


def part_D2():
    """D2: norm(G') - norm(W) == INC' (the Faulhaber norm
    algebra)."""
    ndiff = norm_state(G2_FORM) - NORM_W
    ok(ndiff == INC_FORM, "D2: norm(G') - norm(W) != INC'")
    LEMMA_LOG["D2"] = {
        "domain": "symbolic identity",
        "claim": "norm(G') - norm(W) == INC' (Faulhaber)"}
    note("D2: norm identity proved: norm(G') - norm(W) == "
         "INC'")


def part_D3():
    """D3: cap algebra + immortality + death sweep.
    cap - INC' = 2[(6-2b-2e)m + Q], Q = b^2+4be+e^2+7b
    +11e+12.  Q is NON-FACTORED over Q[b] (discriminant
    12e^2+12e+1, not a square in Q[e]: a square h = ae+c
    would need a^2 = 12) -- the THIRD non-factored cap
    difference of the series; but the e = 1 slice factors
    as (b+3)(b+8) (slice-dependent factorization,
    upgrading K2342's computed slice to universal).
    Immortal iff D = 2b+2e-6 <= 0: on the wedge only
    (2,1) (constant gap 100)."""
    gap = Mv() * C(20) - INC_FORM
    Q = (mpow(Rv(), 2) + Rv() * Dv() * C(4)
         + mpow(Dv(), 2) + Rv() * C(7) + Dv() * C(11)
         + C(12))
    ok(gap == (C(6) - Rv() * C(2) - Dv() * C(2)) * Mv()
       * C(2) + Q * C(2),
       "D3: cap - INC' != 2[(6-2b-2e)m + Q]")
    # the e = 1 slice factors
    Qe1 = subst(Q, 2, C(1))
    ok(Qe1 == (Rv() + C(3)) * (Rv() + C(8)),
       "D3: Q(b,1) != (b+3)(b+8) (slice-dependent "
       "factorization; K2342's computed slice upgraded to "
       "universal)")
    # the discriminant identity (for the non-factored note)
    disc = (Dv() * C(4) + C(7)) * (Dv() * C(4) + C(7)) \
        - C(4) * (mpow(Dv(), 2) + Dv() * C(11) + C(12))
    ok(disc == Dv() * Dv() * C(12) + Dv() * C(12) + C(1),
       "D3: discriminant != 12e^2+12e+1")
    LEMMA_LOG["D3"] = {
        "domain": "symbolic",
        "claim": "cap - INC' = 2[(6-2b-2e)m + Q]; Q "
                 "irreducible over Q[b] (discriminant "
                 "12e^2+12e+1 not a square: h = ae+c "
                 "would need a^2 = 12) -- third "
                 "non-factored cap difference of the "
                 "series; Q(b,1) = (b+3)(b+8) "
                 "(slice-dependent factorization)"}
    note("D3: cap algebra proved: cap - INC' = 2[(6-2b-2e)"
         "m + Q] with Q NON-FACTORED over Q[b] "
         "(discriminant 12e^2+12e+1, third of the series) "
         "but Q(b,1) = (b+3)(b+8) (K2342's computed slice "
         "upgraded to universal)")
    # immortality: D = 0 only at (2,1) on the wedge
    D = Rv() * C(2) + Dv() * C(2) - C(6)
    ok(subst(subst(D, 1, C(2)), 2, C(1)) == C(0),
       "D3: D(2,1) != 0")
    gap21 = subst(subst(Mv() * C(20) - INC_FORM, 1, C(2)),
                  2, C(1))
    ok(gap21 == C(100),
       "D3: cap - INC' at (2,1) != 100 (constant: "
       "immortal)")
    ok(all(e[0] == 0 for e in gap21.c),
       "D3: the (2,1) gap is not m-free")
    # on the wedge b >= e+1 >= 2: b+e >= 3, D = 0 iff
    # b+e = 3 iff (2,1) (integer argument, disclosed)
    LEMMA_LOG["D3-immortal"] = {
        "domain": "wedge",
        "claim": "D = 2(b+e-3) <= 0 iff b+e <= 3; on the "
                 "wedge b >= e+1 >= 2 the only such pair "
                 "is (2,1), with the CONSTANT gap 100: "
                 "the unique immortal pair"}
    note("D3: immortality proved: (2,1) is the unique "
         "immortal pair (D = 0, constant gap 100)")
    # death sweep for the windowed pairs (finite, concrete)
    for (bb, ee) in [(3, 1), (3, 2), (4, 1)]:
        Qv = _Qpoly(bb, ee)
        Dv_ = _Dden(bb, ee)
        mstar = Qv // Dv_
        inc_lo = ((4 * bb + 4 * ee + 8) * mstar
                  - (2 * bb * bb + 8 * bb * ee + 2 * ee * ee
                     + 14 * bb + 22 * ee + 24))
        inc_hi = ((4 * bb + 4 * ee + 8) * (mstar + 1)
                  - (2 * bb * bb + 8 * bb * ee + 2 * ee * ee
                     + 14 * bb + 22 * ee + 24))
        ok(inc_lo <= 20 * mstar and inc_hi > 20 * (mstar + 1),
           "D3: death sweep mismatch at (%d,%d)"
           % (bb, ee))
    note("D3: death sweep verified for the 3 windowed "
         "pairs: m* = floor(Q/D) is the last visible m "
         "(inc(m*) <= cap, inc(m*+1) > cap)")


def part_D3b():
    """D3b: window classification algebra (universal) +
    (vii) the anomalous-prefix visibility function.

    With D = 2b+2e-6 > 0, Q = b^2+4be+e^2+7b+11e+12,
    m0 = 2b+2e+9: visible iff m <= Q/D = m0 + Gfun/D
    with Gfun = Q - m0*D = -3b^2-4be-3e^2+b+5e+66, so
    the window is [m0, m0+floor(Gfun/D)] (nonempty iff
    Gfun >= 0, a single point iff 0 <= Gfun < D).
    (i)    Gfun strictly decreasing in b;
    (ii)   Gfun strictly decreasing in e on the wedge;
    (iii)  Gfun(5,1) = -22 kills b >= 5;
    (iv)   the exact tables for b in {2,3,4}: 1 immortal
           + 3 windowed pairs, 2 dead;
    (v)    NO one-point window (closest (4,1): Gfun = 8
           = 2D);
    (vi)   the 3-point window of (4,1) is this template's
           shortest (K2341's (4,3) 2-point window remains
           the series' shortest);
    (vii)  the anomalous-prefix visibility function
           f(b,e) = cap(m0-2) - P-inc
           = -6b^2-8be-6e^2-6b+2e+58 is strictly
           decreasing in b and e; f(2,1) = 2 >= 0 and
           f(3,1) = -42 < 0, so the P prefix state is
           census-visible ONLY at (2,1) -- the quasi
           group's anomalous prefix is UNIQUELY (2,1),
           universally."""
    # identity Q - m0*D == Gfun (symbolic)
    Qf = (mpow(Rv(), 2) + Rv() * Dv() * C(4)
          + mpow(Dv(), 2) + Rv() * C(7) + Dv() * C(11)
          + C(12))
    Gf = (C(-3) * mpow(Rv(), 2) - C(4) * Rv() * Dv()
          - C(3) * mpow(Dv(), 2) + Rv() + Dv() * C(5)
          + C(66))
    ok(Qf - M0 * (Rv() * C(2) + Dv() * C(2) - C(6)) == Gf,
       "D3b: Q - m0*D != Gfun")
    # (i) strict decrease in b (universal on b,e >= 1)
    diff_b = subst(Gf, 1, Rv() + C(1)) - Gf
    ok(diff_b == C(-6) * Rv() - Dv() * C(4) - C(2),
       "D3b: Gfun(b+1,e)-Gfun(b,e) != -6b-4e-2")
    sh = subst(subst(diff_b * C(-1), 1, C(1) + Rv()),
               2, C(1) + Dv())
    ok(all(v > 0 for v in sh.c.values()),
       "D3b: Gfun not strictly decreasing in b on b,e>=1")
    # (ii) strict decrease in e ON THE WEDGE
    diff_e = subst(Gf, 2, Dv() + C(1)) - Gf
    ok(diff_e == C(-4) * Rv() - Dv() * C(6) + C(2),
       "D3b: Gfun(b,e+1)-Gfun(b,e) != -4b-6e+2")
    sh2 = subst(subst(diff_e * C(-1), 1, Dv() + C(1)
                      + Rv()), 2, C(1) + Dv())
    ok(all(v > 0 for v in sh2.c.values()),
       "D3b: Gfun not strictly decreasing in e on the "
       "wedge")
    # (iii) the b >= 5 corner: Gfun(5,1) = -22 < 0
    g51 = subst(subst(Gf, 1, C(5)), 2, C(1))
    ok(g51 == C(-22), "D3b: Gfun(5,1) != -22")
    # (iv) exact tables for b in {2,3,4} (the wedge)
    immortal = []
    windowed = []
    dead = []
    for b in (2, 3, 4):
        for e in range(1, b):
            Gv = _Qpoly(b, e) - (2 * b + 2 * e + 9) \
                * _Dden(b, e)
            ok(Gv == (-3 * b * b - 4 * b * e - 3 * e * e
                     + b + 5 * e + 66),
               "D3b: table Gfun mismatch at (%d,%d)"
               % (b, e))
            if _Dden(b, e) <= 0:
                immortal.append((b, e))
            elif Gv >= 0:
                windowed.append((b, e, Gv, _Dden(b, e)))
            else:
                dead.append((b, e, Gv))
    ok(immortal == [(2, 1)],
       "D3b: immortal table != [(2,1)]: %s" % (immortal,))
    ok(windowed == [(3, 1, 32, 2), (3, 2, 16, 4),
                    (4, 1, 8, 4)],
       "D3b: windowed table != the exact 3 pairs: %s"
       % (windowed,))
    ok(dead == [(4, 2, -12), (4, 3, -38)],
       "D3b: dead table != [(4,2),(4,3)]: %s" % (dead,))
    # (v) no one-point window
    for (b, e, Gv, Dv_) in windowed:
        ok(not (0 <= Gv < Dv_),
           "D3b: one-point window at (%d,%d)" % (b, e))
    # the closest: (4,1) with Gfun = 8 = 2D
    ok(windowed[-1] == (4, 1, 8, 4) and 8 == 2 * 4,
       "D3b: (4,1) is not the closest (Gfun = 2D)")
    # window lengths: (3,1) 17, (3,2) 5, (4,1) 3
    ok(32 // 2 + 1 == 17 and 16 // 4 + 1 == 5
       and 8 // 4 + 1 == 3,
       "D3b: window lengths != 17/5/3")
    # (vii) the anomalous-prefix visibility function f
    Xtot = INC_FORM + Mv() * C(6) + Rv() * C(4) \
        + Dv() * C(4) + C(8)
    m0m2 = M0 - C(2)
    f_id = (m0m2 * C(20)) - subst(Xtot, 0, m0m2)
    fpoly = (C(-6) * mpow(Rv(), 2) - C(8) * Rv() * Dv()
             - C(6) * mpow(Dv(), 2) - Rv() * C(6)
             + Dv() * C(2) + C(58))
    ok(f_id == fpoly,
       "D3b: cap(m0-2) - P-inc != f(b,e) = "
       "-6b^2-8be-6e^2-6b+2e+58")
    fdiff_b = subst(fpoly, 1, Rv() + C(1)) - fpoly
    ok(fdiff_b == C(-12) * Rv() - Dv() * C(8) - C(12),
       "D3b: f(b+1,e)-f(b,e) != -12b-8e-12")
    shf = subst(subst(fdiff_b * C(-1), 1, C(1) + Rv()),
                2, C(1) + Dv())
    ok(all(v > 0 for v in shf.c.values()),
       "D3b: f not strictly decreasing in b on b,e >= 1")
    fdiff_e = subst(fpoly, 2, Dv() + C(1)) - fpoly
    ok(fdiff_e == C(-8) * Rv() - Dv() * C(12) - C(4),
       "D3b: f(b,e+1)-f(b,e) != -8b-12e-4")
    shf2 = subst(subst(fdiff_e * C(-1), 1, C(2) + Rv()),
                 2, C(1) + Dv())
    ok(all(v > 0 for v in shf2.c.values()),
       "D3b: f not strictly decreasing in e on b>=2,e>=1")
    f21 = subst(subst(fpoly, 1, C(2)), 2, C(1))
    f31 = subst(subst(fpoly, 1, C(3)), 2, C(1))
    ok(f21 == C(2), "D3b: f(2,1) != 2")
    ok(f31 == C(-42), "D3b: f(3,1) != -42")
    LEMMA_LOG["D3b"] = {
        "domain": "wedge (universal)",
        "claim": "window = [m0, m0+floor(Gfun/D)], Gfun "
                 "= -3b^2-4be-3e^2+b+5e+66 strictly "
                 "decreasing in b and (on the wedge) e; "
                 "Gfun(5,1) = -22 kills b >= 5; tables: "
                 "1 immortal (2,1) + 3 windowed ((3,1) "
                 "len 17, (3,2) len 5, (4,1) len 3) + 2 "
                 "dead; NO one-point window (closest "
                 "(4,1): Gfun = 2D); (vii) f = "
                 "-6b^2-8be-6e^2-6b+2e+58 strictly "
                 "decreasing with f(2,1) = 2 >= 0, "
                 "f(3,1) = -42 < 0: the P prefix is "
                 "census-visible ONLY at (2,1)"}
    note("D3b: window classification PROVED universal: "
         "exactly 1 immortal (2,1) + 3 windowed pairs "
         "((3,1) len 17, (3,2) len 5, (4,1) len 3) + 2 "
         "dead; NO one-point window (closest (4,1): "
         "Gfun = 2D); AND (vii) the P prefix is "
         "census-visible ONLY at (2,1) (f strictly "
         "decreasing, f(2,1) = 2, f(3,1) = -42)")


def part_D4():
    """D4: composition margins: m0 minus every lemma's
    worst-corner bound is a nonnegative polynomial on the
    wedge (L10 tight 0, L9 margin 1, L8 margin e)."""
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
        "L7": M0 - M0P,
        "L8": M0 - (Rv() * C(2) + Dv() + C(9)),
        "L9@t=e-2": M0 - (Rv() * C(2) + Dv() * C(2)
                          + C(8)),
        "L10": M0 - M0,
    }
    for k, v in margins.items():
        ok(_nonneg(v), "D4: margin %s negative on the wedge"
           % k)
    ok(margins["L10"] == C(0), "D4: L10 margin != 0 (tight)")
    ok(margins["L9@t=e-2"] == C(1),
       "D4: L9 margin != 1")
    ok(margins["L8"] == Dv(),
       "D4: L8 margin != e (tight at e=1)")
    ok(margins["L7"] == Dv() + C(2),
       "D4: L7 margin != e+2")
    LEMMA_LOG["D4"] = {
        "domain": "wedge",
        "claim": "m0 = 2b+2e+9 covers every lemma's "
                 "worst-corner domain (L10 exactly tight, "
                 "L9 margin 1, L8 margin e tight at e=1, "
                 "L7 margin e+2); the composition argument "
                 "is in README"}
    note("D4: composition margins proved: m0 = 2b+2e+9 "
         "covers every lemma's worst-corner domain (L10 "
         "exactly tight, L9 margin 1, L8 margin e)")


def part_D4b():
    """D4b: the loop-range links (integer algebra,
    universal).  The wedge is QUADRUPLY structural:
      (1) L4a worst corner t = b-2: b >= t+2 with
          EQUALITY (the link is tight exactly at the
          loop's merge corner -- the L4b push);
      (2) L6 worst corner t = e-2: b >= t+2 with margin
          b-e-1 >= 0 on the wedge;
      (3) L9 worst corner t = e-2: the e_minus_t link
          e >= t+2 with EQUALITY at t = e-2... no: the
          link is e >= t+2, tight at t = e-2 EXACTLY
          where the L10 merge fires (the NEW link's
          tightness IS the merge);
      (4) the L10 block-0 no-merge fires at b = e-1:
          wedge margin b-e-1 >= 0;
      (5) W2: the G' block0/1 gap b+1-e >= 2 (m-free)."""
    def _nonneg_wedge(p):
        q = subst(p, 1, Dv() + C(1) + Rv())   # b := e+1+R'
        q = subst(q, 2, C(1) + Dv())          # e >= 1
        return all(v >= 0 for v in q.c.values())
    # (1) L4a corner: b - (b-2) - 2 == 0 (tight equality)
    link_L4a = Rv() - (Rv() - C(2)) - C(2)
    ok(link_L4a == C(0),
       "D4b: L4a corner link b >= t+2 not tight at t=b-2")
    # (2) L6 corner: b - (e-2) - 2 = b-e >= 1 on the wedge
    link_L6 = Rv() - (Dv() - C(2)) - C(2)
    ok(link_L6 == Rv() - Dv(),
       "D4b: L6 corner link != b-e")
    ok(_nonneg_wedge(link_L6 - C(1)),
       "D4b: L6 corner link b-e-1 < 0 somewhere on the "
       "wedge")
    # (3) L9 corner: e - (e-2) - 2 == 0 (tight equality:
    #     the e_minus_t link is tight exactly at the L10
    #     merge corner)
    link_L9 = Dv() - (Dv() - C(2)) - C(2)
    ok(link_L9 == C(0),
       "D4b: L9 corner e_minus_t link not tight at "
       "t=e-2")
    # (4) L10 block-0 no-merge: fires at b = e-1
    link_L10 = Rv() - Dv() - C(1)
    ok(_nonneg_wedge(link_L10),
       "D4b: L10 block-0 no-merge margin b-e-1 < 0 "
       "somewhere on the wedge")
    # (5) W2 gap: b+1-e >= 2 on the wedge
    gap = Rv() - Dv() + C(1)
    ok(_nonneg_wedge(gap - C(1)),
       "D4b: G' gap b+1-e < 2 somewhere on the wedge")
    LEMMA_LOG["D4b"] = {
        "domain": "b >= e+1, e >= 1 (wedge)",
        "claim": "the census wedge is QUADRUPLY "
                 "structural: the L4a loop-range link "
                 "(tight at t=b-2), the L6 loop-range link "
                 "(margin b-e-1), the L9 e_minus_t link "
                 "(tight at t=e-2 exactly where L10 fires) "
                 "+ the L10 block-0 no-merge (fires at "
                 "b=e-1) + the W2 G' gap (b+1-e >= 2)"}
    note("D4b: loop-range links proved: the wedge is "
         "QUADRUPLY structural (L4a tight, L6 margin "
         "b-e-1, the NEW e_minus_t link tight exactly at "
         "the L10 merge, the L10 block-0 no-merge at "
         "b=e-1, and the W2 gap)")


# ======================================================================
# Concrete replay + finite checks R1-R4.
# ======================================================================

def _norm_conc(st):
    return sum(x * x for lo, hi in st for x in range(lo, hi + 1))


def _G2(b, e, m):
    return ((-1 - b, -b), (1 - e, 2 - e),
            (4, m - 5 - 2 * b - 2 * e),
            (m - 3 - 2 * b - 2 * e, 4 * m))


def _INC(b, e, m):
    return ((4 * b + 4 * e + 8) * m
            - (2 * b * b + 8 * b * e + 2 * e * e
               + 14 * b + 22 * e + 24))


def _m0(b, e):
    return 2 * b + 2 * e + 9


def replay(b, e, m, tail=None):
    """Run T(b,e) (tail (2,3) pushes: tail, default e)
    with the published concrete sym_apply.
    Returns (completed, steps, total, state)."""
    if tail is None:
        tail = e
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
    st = push(st, 2, 2)
    if st is None:
        return False, steps, total, st
    for _t in range(tail):
        st = push(st, 2, 3)
        if st is None:
            return False, steps, total, st
    return True, steps, total, st


def part_R1():
    """R1: concrete replay grid with the published
    sym_apply (wedge pairs only)."""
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
                              + [2 * m - 4 * b - 8] * (e + 1)
                              + [2 * m - 12 - 4 * b - 2 * e]
                              * (e + 1))
                if (not comp or st != _G2(b, e, m)
                        or total != _INC(b, e, m)
                        or steps != pred_steps
                        or not valid_state(st)
                        or _norm_conc(st)
                        - _norm_conc(W_blocks(m)) != total):
                    bad += 1
    ok(bad == 0, "R1: %d replay mismatches" % bad)
    # ---- R1b: edge replays ----
    n_edge = 0
    n_exit = 0
    n_m3 = 0
    n_stall = 0
    for b in range(2, BHI + 1):
        for e in range(1, min(b, EHI + 1)):
            if b < e + 1:
                continue
            # m0-1: the E1 3-block state, total ON the law
            m = _m0(b, e) - 1
            comp, steps, total, st = replay(b, e, m)
            tgt = ((-1 - b, -b), (1 - e, 2 - e), (5, 4 * m))
            if (not comp or st != tgt
                    or steps[-1] != 2 * e + 4
                    or total != _INC(b, e, m)):
                bad += 1
            n_edge += 1
            # m0-2: the E1b exit state P, total INC'+6m+...
            m = _m0(b, e) - 2
            comp2, steps2, total2, st2 = replay(b, e, m)
            tgt2 = ((-1 - b, -b), (1 - e, 2 - e),
                    (m - 2 * b - 2 * e - 2, 4 * m - 1),
                    (4 * m + 1, 4 * m + 1))
            if (not comp2 or st2 != tgt2
                    or steps2[-1] != 8 * m + 2 * e - 4
                    or total2 != _INC(b, e, m) + 6 * m
                    + 4 * b + 4 * e + 8):
                bad += 1
            n_exit += 1
            # m0-3: e = 1 stalls; e >= 2 completes (E3)
            m = _m0(b, e) - 3
            comp3, steps3, total3, st3 = replay(b, e, m)
            if e == 1:
                if comp3:
                    bad += 1
                n_stall += 1
            else:
                tgt3 = ((-1 - b, -b), (1 - e, 2 - e),
                        (m - 2 * b - 2 * e - 1, 4 * m - 2),
                        (4 * m, 4 * m + 1))
                if (not comp3 or st3 != tgt3
                        or steps3[-2:] != [8 * m + 2 * e - 6]
                        * 2
                        or total3 != 6 * b * b + 8 * b * e
                        + 6 * e * e + 58 * b + 50 * e + 108):
                    bad += 1
                n_m3 += 1
    ok(bad == 0, "R1b: %d edge/exit/layer mismatches" % bad)
    ok(n_exit == n_edge,
       "R1b: exit count != edge count (m0-2 must always "
       "complete)")
    note("R1: replay grid %d points (wedge b in [2,12], e "
         "in [1,min(b-1,11)], m in [m0,m0+30] u "
         "{200,500,1000}): 0 mismatches (completion, "
         "state, per-step incs, total, norm telescope); "
         "R1b: %d edge points (m0-1: the 3-block E1 state, "
         "last inc 2e+4, total ON the law), %d exit points "
         "(m0-2: the P state, last inc 8m+2e-4, total == "
         "INC'+6m+4b+4e+8), %d m0-3 points (e>=2: the E3 "
         "final state with the two 8m+2e-6 exits and the "
         "E3d total) and %d stalls (e=1: x==y, E3a)"
         % (n_pts, n_edge, n_exit, n_m3, n_stall))
    return {"points": n_pts, "edge_points": n_edge,
            "exit_points": n_exit, "m0m3_points": n_m3,
            "m0m3_stalls": n_stall, "bad": bad}


def part_R2():
    """R2: census biconditional for m in [1,110]
    (published bfs), over EVERY wedge (b,e) with
    m0(b,e) <= 110 (b+e <= 50): membership <=> inc <= 20m,
    BFS inc == closed form."""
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
            if 2 * b + 2 * e + 9 > 110:
                continue
            m0v = _m0(b, e)
            ray_vis = False
            for m in range(m0v, MHI + 1):
                st = _G2(b, e, m)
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
    ok(bad == 0, "R2: %d census biconditional mismatches"
       % bad)
    ok(visible_pairs == {(2, 1), (3, 1), (3, 2), (4, 1)},
       "R2: visible pairs != {(2,1),(3,1),(3,2),(4,1)}: "
       "%s" % (sorted(visible_pairs),))
    note("R2: census biconditional verified on %d points "
         "(every wedge (b,e) with m0 <= 110, m in "
         "[m0,110]): membership <=> inc <= 20m, BFS inc == "
         "closed form, %d visible states over exactly the "
         "4 visible pairs (2,1) immortal + (3,1),(3,2),"
         "(4,1) windowed, matching D3b), 0 mismatches "
         "(biconditional validity: every push has i <= j "
         "hence y > x and inc >= 4, so all grammar paths "
         "are monotone and r(X) = inc(X))"
         % (n_pts, n_vis))
    return {"points": n_pts, "visible": n_vis,
            "visible_pairs": len(visible_pairs), "bad": bad,
            "_pairs": visible_pairs, "_cen": CEN}


def part_R2b(cen):
    """R2b: edge census biconditional (finite, disclosed):
    the P state at m0-2 (visible ONLY at (2,1), matching
    D3b (vii)), the E1 3-block state at m0-1 (inc-on-law),
    and the E3 final state at m0-3 (visible NOWHERE,
    matching E3e)."""
    bad = 0
    n_x = 0
    n_x_vis = 0
    n_e1 = 0
    n_e1_vis = 0
    n_e3 = 0
    x_vis_pairs = []
    e1_vis_pairs = []
    e3_vis_pairs = []
    for b in range(2, BHI + 1):
        for e in range(1, min(b, EHI + 1)):
            if b < e + 1:
                continue
            # P state at m0-2
            m = _m0(b, e) - 2
            st = ((-1 - b, -b), (1 - e, 2 - e),
                  (m - 2 * b - 2 * e - 2, 4 * m - 1),
                  (4 * m + 1, 4 * m + 1))
            xinc = _INC(b, e, m) + 6 * m + 4 * b + 4 * e + 8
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
            st2 = ((-1 - b, -b), (1 - e, 2 - e),
                   (5, 4 * m))
            incv = _INC(b, e, m)
            vis2 = incv <= 20 * m
            in_cen2 = st2 in cen[m]
            n_e1 += 1
            if in_cen2 != vis2:
                bad += 1
            elif in_cen2:
                n_e1_vis += 1
                e1_vis_pairs.append((b, e))
                if cen[m][st2] != incv:
                    bad += 1
            # E3 final state at m0-3 (e >= 2)
            if e >= 2:
                m = _m0(b, e) - 3
                st3 = ((-1 - b, -b), (1 - e, 2 - e),
                       (m - 2 * b - 2 * e - 1, 4 * m - 2),
                       (4 * m, 4 * m + 1))
                inc3 = (6 * b * b + 8 * b * e + 6 * e * e
                        + 58 * b + 50 * e + 108)
                vis3 = inc3 <= 20 * m
                in_cen3 = st3 in cen[m]
                n_e3 += 1
                if in_cen3 != vis3:
                    bad += 1
                elif in_cen3:
                    e3_vis_pairs.append((b, e))
    ok(bad == 0, "R2b: %d edge census mismatches" % bad)
    ok(x_vis_pairs == [(2, 1)],
       "R2b: P-prefix visible pairs != [(2,1)] (D3b "
       "(vii)): %s" % (x_vis_pairs,))
    ok(e1_vis_pairs == [(2, 1), (3, 1), (3, 2), (4, 1)],
       "R2b: E1 hole visible pairs != the 4 ray-visible "
       "pairs: %s" % (e1_vis_pairs,))
    ok(e3_vis_pairs == [],
       "R2b: E3 layer visible pairs != [] (E3e): %s"
       % (e3_vis_pairs,))
    note("R2b: edge census biconditional verified on the "
         "grid: the P state at m0-2 is in the census for "
         "exactly %d of %d pairs -- ONLY (2,1), matching "
         "D3b (vii) -- with BFS inc == the E1c2 identity "
         "value; the E1 3-block hole state at m0-1 is in "
         "the census for %d of %d pairs (exactly the 4 "
         "ray-visible pairs, inc-on-law); the E3 final "
         "state at m0-3 is in the census for 0 of %d "
         "pairs, matching the universal E3e; 0 mismatches"
         % (n_x_vis, n_x, n_e1_vis, n_e1, n_e3))
    return {"x_points": n_x, "x_visible": n_x_vis,
            "e1_points": n_e1, "e1_visible": n_e1_vis,
            "e3_points": n_e3, "e3_visible": 0, "bad": bad}


def part_R2c(cen):
    """R2c: off-lattice finite sweep (disclosed).  Wedge
    box b in [2,12], e in [2,11], f in [1,min(e-1,11)],
    m in [corner-8, corner+8] within [1,110]: every
    completed replay satisfies the biconditional; the
    corner states are byte-equal to OL1/OL2; the only
    VISIBLE 4-block completions in the box are exactly
    the two corner singletons."""
    bad = 0
    n = 0
    stalls = 0
    corner_ok = 0
    vis4 = set()
    vis_other = []
    for b in range(2, BHI + 1):
        for e in range(2, min(b, EHI + 1)):
            if b < e + 1:
                continue
            for f in range(1, min(e, EHI + 1)):
                if f > e - 1:
                    continue
                corner = 2 * b + e + f + 8
                if corner > MHI:
                    continue
                for m in range(max(corner - 8, 2 * b + e + 7,
                                   1),
                               min(corner + 8, MHI) + 1):
                    comp, steps, total, st = replay(b, e, m,
                                                   tail=f)
                    if not comp:
                        stalls += 1
                        continue
                    stt = tuple(tuple(x) for x in st)
                    n += 1
                    in_cen = stt in cen[m]
                    if in_cen != (total <= 20 * m):
                        bad += 1
                    if in_cen:
                        if len(st) == 4:
                            vis4.add((b, e, f, m))
                        else:
                            vis_other.append(
                                (b, e, f, m, len(st)))
                    if m == corner:
                        tgt = ((-1 - b, -b), (1 - e, 1 - e),
                               (2 - f, 2 - f), (5, 4 * m))
                        inc_c = (6 * b * b + 4 * b * e
                                 + 4 * b * f + 2 * e * e
                                 + 2 * e * f + 2 * f * f
                                 + 34 * b + 14 * e
                                 + 12 * f + 40)
                        if stt == tgt and total == inc_c:
                            corner_ok += 1
                        else:
                            bad += 1
    ok(bad == 0, "R2c: %d off-lattice sweep mismatches"
       % bad)
    ok(vis4 == {(3, 2, 1, 17), (4, 2, 1, 19)},
       "R2c: visible 4-block off-lattice completions != "
       "{(3,2,1)@17, (4,2,1)@19}: %s" % (sorted(vis4),))
    note("R2c: off-lattice finite sweep verified: %d "
         "completed replays (%d stalls), 0 biconditional "
         "mismatches; %d corner states byte-equal to "
         "OL1/OL2; the only VISIBLE 4-block completions in "
         "the box are exactly (3,2,1)@17 and (4,2,1)@19 "
         "(the two published singletons); observation: "
         "the (3,2,1) grammar's 5-block states at m in "
         "[18,25] are also census-visible (%d points) but "
         "carry other canons in the published extraction "
         "(outside the 4-block universe; disclosed)"
         % (n, stalls, corner_ok, len(vis_other)))
    return {"completed": n, "stalls": stalls, "bad": bad,
            "corner_byte_equal": corner_ok,
            "visible_4block": sorted(vis4),
            "visible_other_blocks": len(vis_other)}


def part_R3(r2pairs):
    """R3: tie-in with the published b4-log.json: the
    template's footprint is exactly 6 groups (3 clean
    rays + 1 quasi ray + 2 off-lattice singletons); all
    incs and ranges byte-equal to the universal
    predictions."""
    logpath = os.path.join(
        EXPROOT, "parabola-ddim-moment-curve-s0-b4-residual-"
        "1145z-20261214", "output", "b4-log.json")
    with open(logpath) as f:
        data = json.load(f)
    ok(data["checks"] == 273, "R3: input log checks != 273")

    def collapse(grammar):
        out = []
        for p in (tuple(x) for x in grammar):
            if out and out[-1][0] == p:
                out[-1][1] += 1
            else:
                out.append([p, 1])
        return out

    target = ((0, 0), (0, 1), (1, 1), (1, 2), (1, 1),
              (1, 2), (2, 2), (2, 3))
    mem = [g for g in data["groups"]
           if tuple(p for p, _c in collapse(g["canon"]))
           == target]
    ok(len(mem) == 6,
       "R3: template groups != 6, got %d" % len(mem))
    got = set()
    quasi = []
    offlattice = []
    n_kinds = {}
    for g in mem:
        cnts = tuple(c for _p, c in collapse(g["canon"]))
        ok(cnts[0] == 1 and cnts[2] == 1 and cnts[4] == 1
           and cnts[6] == 1,
           "R3: unexpected fixed counts %s" % (cnts,))
        b, c, e, gg = cnts[1], cnts[3], cnts[5], cnts[7]
        n_kinds[g["kind"]] = n_kinds.get(g["kind"], 0) + 1
        if c != b:
            # first-relation lattice violation: disclosed,
            # out of scope (R4)
            offlattice.append((b, c, e, g["mlo"], g["kind"]))
            continue
        ok(b >= e + 1,
           "R3: census wedge b >= e+1 violated at (%d,%d)"
           % (b, e))
        if gg == e:
            # on-lattice (tail == second loop count)
            got.add((b, e))
            want_inc = [4 * b + 4 * e + 8,
                        -(2 * b * b + 8 * b * e + 2 * e * e
                          + 14 * b + 22 * e + 24)]
            ok(g["inc"] == want_inc,
               "R3: inc coefficients mismatch at (b,e)="
               "(%d,%d)" % (b, e))
            if b == 2 and e == 1:
                # ---- the QUASI group: full tie-in ----
                quasi.append(g)
                ok(g["kind"] == "quasi",
                   "R3: (2,1) group kind != quasi")
                ok(g["mlo"] == _m0(b, e) - 2,
                   "R3: quasi mlo != m0-2")
                ok(g["mhi"] == MHI,
                   "R3: quasi mhi != 110 (immortal)")
                ok(g["holes"] == [_m0(b, e) - 1],
                   "R3: quasi holes != [m0-1] (the E1 edge)")
                ok(g["n_ray"] == MHI - _m0(b, e) + 1,
                   "R3: quasi n_ray != 110-m0+1 (the ray "
                   "starts EXACTLY at m0, the structural "
                   "edge law)")
                ok(g["n"] == 1 + g["n_ray"],
                   "R3: quasi n != 1 (prefix) + n_ray")
                mp = _m0(b, e) - 2
                want_state = [[-1 - b, -b], [1 - e, 2 - e],
                              [mp - 2 * b - 2 * e - 2,
                               4 * mp - 1],
                              [4 * mp + 1, 4 * mp + 1]]
                want_inc_v = (_INC(b, e, mp) + 6 * mp
                              + 4 * b + 4 * e + 8)
                ok(g["anomalous_prefix"]
                   == [[mp, want_state, want_inc_v]],
                   "R3: anomalous prefix != the E1b exit "
                   "state with the E1c2 inc (got %s, want "
                   "%s)" % (g["anomalous_prefix"],
                            [[mp, want_state, want_inc_v]]))
                comp, _steps, total, st = replay(b, e, mp)
                ok(comp and st == tuple(tuple(x)
                                        for x in want_state)
                   and total == want_inc_v,
                   "R3: replay of the prefix point mismatch")
            else:
                # ---- pure ray ----
                ok(g["kind"] == "ray",
                   "R3: (%d,%d) group kind != ray"
                   % (b, e))
                ok(g["mlo"] == _m0(b, e),
                   "R3: mlo != m0 at (b,e)=(%d,%d)"
                   % (b, e))
                if _Dden(b, e) <= 0:
                    want_hi = MHI
                else:
                    want_hi = min(_death_star(b, e), MHI)
                ok(g["mhi"] == want_hi,
                   "R3: mhi != predicted at (b,e)=(%d,%d): "
                   "%d vs %d" % (b, e, g["mhi"], want_hi))
                ok(g["n"] == g["mhi"] - g["mlo"] + 1,
                   "R3: ray not contiguous at (b,e)=(%d,%d)"
                   % (b, e))
                ok(g["holes"] == [],
                   "R3: pure ray has holes at (b,e)=(%d,%d)"
                   % (b, e))
        else:
            # off-lattice singleton: tail f = gg < e
            f = gg
            ok(1 <= f <= e - 1,
               "R3: off-lattice singleton with f outside "
               "[1, e-1] at (%d,%d,%d)" % (b, e, f))
            corner = 2 * b + e + f + 8
            pred = (6 * b * b + 4 * b * e + 4 * b * f
                    + 2 * e * e + 2 * e * f + 2 * f * f
                    + 34 * b + 14 * e + 12 * f + 40)
            ok(g["kind"] == "singleton",
               "R3: (%d,%d,%d) group kind != singleton"
               % (b, e, f))
            ok(g["mlo"] == corner and g["mhi"] == corner,
               "R3: singleton range != the corner "
               "2b+e+f+8 at (%d,%d,%d)" % (b, e, f))
            ok(g["inc"] == pred,
               "R3: singleton inc != the OL2 closed form at "
               "(%d,%d,%d): %d vs %d"
               % (b, e, f, g["inc"], pred))
            comp, _steps, total, st = replay(b, e, corner,
                                             tail=f)
            tgt = ((-1 - b, -b), (1 - e, 1 - e),
                   (2 - f, 2 - f), (5, 4 * corner))
            ok(comp and st == tgt and total == pred,
               "R3: singleton replay mismatch at "
               "(%d,%d,%d)" % (b, e, f))
    ok(got == r2pairs,
       "R3: visible-pair set mismatch: log-only %s "
       "census-only %s" % (sorted(got - r2pairs),
                           sorted(r2pairs - got)))
    ok(len(offlattice) == 0,
       "R3: first-relation lattice violations != 0: %s"
       % (offlattice,))
    ok(len(quasi) == 1, "R3: quasi group count != 1")
    n_imm = sum(1 for (b, e) in got if _Dden(b, e) <= 0)
    n_win = len(got) - n_imm
    note("R3: tie-in with the published b4-log verified: "
         "the template's footprint is exactly 6 groups: 3 "
         "clean rays (all windowed, mlo == m0 3/3 "
         "(structural edge law), inc == closed form, "
         "mhi == predicted, contiguous, no holes) + the "
         "QUASI group (2,1) (IMMORTAL, mlo == m0-2, "
         "holes == [m0-1], "
         "n_ray == 96 == 110-m0+1, anomalous prefix "
         "byte-equal to the E1b exit state P(2,1,13) with "
         "the E1c2 inc 258, replay-verified) + 2 "
         "OFF-LATTICE singletons (3,2,1)@17 inc 286 and "
         "(4,2,1)@19 inc 374, byte-equal to the OL1/OL2/OL3 "
         "universal predictions, replay-verified -- the "
         "first off-lattice singletons promoted to a "
         "theorem in this series); visible set == R2's "
         "pairs (1 immortal + 3 windowed); 0 "
         "first-relation violations")
    return {"groups": len(mem), "kinds": n_kinds,
            "immortal": n_imm, "windowed": n_win,
            "quasi": 1,
            "offlattice_singletons": 2}


def part_R4():
    """R4: lattice-violation disclosure probe (FINITE,
    disclosed as computation, no universal claim).  For
    (b,c,e,g) in a small box with NOT(c == b AND g == e)
    the grammar leaves the lemma chain: c > b fires the
    (1,2)-loop merge at t = b-1 mid-loop; c < b stops the
    first (1,2) loop early; g > e runs the tail past the
    L10 merge (a different regime); recorded, out of
    scope."""
    stalls = 0
    nonfamily = 0
    n = 0
    for b in range(2, 5):
        for c in range(1, 6):
            for e in range(1, 5):
                for g in range(0, 6):
                    if c == b and g == e:
                        continue
                    w = ([(0, 0)] + [(0, 1)] * b
                         + [(1, 1)] + [(1, 2)] * c
                         + [(1, 1)] + [(1, 2)] * e
                         + [(2, 2)] + [(2, 3)] * g)
                    m = max(2 * b + e + 12, 2 * b + 2 * e
                            + 12, 30)
                    st = W_blocks(m)
                    total = 0
                    comp = True
                    for (i, j) in w:
                        x, y = st[i][0], st[j][1]
                        if x == y or x == y + 2:
                            comp = False
                            break
                        total += 2 * (y - x) + 2
                        st = sym_apply(st, i, j)
                    n += 1
                    if not comp:
                        stalls += 1
                        continue
                    fam = (((-1 - b, -b), (1 - e, 2 - e),
                            (4, m - 5 - 2 * b - 2 * e),
                            (m - 3 - 2 * b - 2 * e, 4 * m)),
                           ((-1 - b, -b), (1 - e, 1 - e),
                            (2 - g, 2 - g), (5, 4 * m)))
                    if tuple(tuple(x) for x in st) \
                            not in [tuple(map(tuple, f2))
                                    for f2 in fam]:
                        nonfamily += 1
    ok(True, "R4: probe recorded")
    note("R4: lattice-violation probe (disclosed, "
         "non-universal): %d grammars with c != b or "
         "g > e probed at large m: %d stalls, %d "
         "non-family finals (out of scope; the c = b, "
         "g in [1,e] family is fully classified: g = e "
         "on-lattice here, g < e by the OL theorem)"
         % (n, stalls, nonfamily))
    return {"probed": n, "stalls": stalls,
            "nonfamily": nonfamily}


def main():
    print("=== L3 B4T4: 4-ray template universal proof "
          "(first off-lattice singleton theorem) ===")
    lemma_L1()
    lemma_L2()
    lemma_L3()
    lemma_L4a()
    lemma_L4b()
    lemma_L5()
    lemma_L6()
    lemma_L7()
    lemma_L8()
    lemma_L9()
    lemma_L10()
    lemma_W1()
    lemma_W2()
    lemma_E1()
    lemma_E1c()
    lemma_E1b()
    lemma_E1c2()
    lemma_E2()
    lemma_E3()
    lemma_OL()
    part_D1()
    part_D2()
    part_D3()
    part_D3b()
    part_D4()
    part_D4b()
    r1 = part_R1()
    r2 = part_R2()
    r2b = part_R2b(r2["_cen"])
    r2c = part_R2c(r2["_cen"])
    r3 = part_R3(r2["_pairs"])
    del r2["_pairs"]
    del r2["_cen"]
    r4 = part_R4()
    out = {
        "theorem": (
            "B4T4 universal: T(b,e) = (0,0),(0,1)^b,(1,1),"
            "(1,2)^b,(1,1),(1,2)^e,(2,2),(2,3)^e completes "
            "on m >= m0 = 2b+2e+9 (wedge b >= e+1, "
            "QUADRUPLY structural) reaching G'(b,e,m); inc "
            "closed form (4b+4e+8)m-(2b^2+8be+2e^2+14b+22e"
            "+24); immortal iff 2b+2e <= 6 (the unique "
            "pair (2,1), constant gap 100); windowed death "
            "floor(Q/D) with Q = b^2+4be+e^2+7b+11e+12 "
            "(NON-FACTORED over Q[b], third of the series; "
            "the e=1 slice (b+3)(b+8) upgrades K2342's "
            "computed slice to universal), D = 2b+2e-6; "
            "exactly 3 windowed pairs ((3,1) len 17, "
            "(3,2) len 5, (4,1) len 3) and NO one-point "
            "window (closest (4,1): Gfun = 2D); edge "
            "layers: E1 hole inc-on-law (2e+4 == regime), "
            "E1b prefix P with the exit inc 8m+2e-4 "
            "(X-total INC'+6m+4b+4e+8, visible ONLY at "
            "(2,1) by D3b(vii)), E3 m0-3 layer universally "
            "invisible (cap diff 6b^2+8be+6e^2+18b+10e-12, "
            "corner (3,2) = 188) with the e=1 stall "
            "identity m0(b,1)-3 = 2b+8 = K2341's m0(b,1); "
            "OFF-LATTICE CORNER THEOREM: for 1 <= f <= "
            "e-1 the grammar completes at m = 2b+e+f+8 to "
            "the 4-block corner state with total "
            "6b^2+4be+4bf+2e^2+2ef+2f^2+34b+14e+12f+40 and "
            "visibility V = -6b^2-4be-4bf-2e^2-2ef-2f^2"
            "+6b+6e+8f+120 strictly decreasing in b, e, f; "
            "the only visible corners are EXACTLY (3,2,1) "
            "(inc 286) and (4,2,1) (inc 374) -- the two "
            "published off-lattice singletons, the FIRST "
            "off-lattice singleton theorem of the series; "
            "census footprint = the 6 published groups (3 "
            "rays + the quasi (2,1) with anomalous prefix "
            "== E1b P byte-equal, inc 258) + 2 off-lattice "
            "singletons"),
        "checks": CHECKS[0],
        "lemmas": LEMMA_LOG,
        "m0": "2b+2e+9",
        "inc": "(4b+4e+8)m-(2b^2+8be+2e^2+14b+22e+24)",
        "immortal_pairs": 1,
        "r1": r1,
        "r2": r2,
        "r2b": r2b,
        "r2c": r2c,
        "r3": r3,
        "r4": r4,
        "epistemic": (
            "Universal: L1-L7 (prefix, re-proved "
            "self-contained), L8, L9 (NEW e_minus_t link, "
            "dual of K2338's d_minus_s), L10 (tight), W1, "
            "W2 (m-free), E1, E1c, E1b, E1c2, E2, E3a-E3e "
            "(the m0-3 layer universal), OL1, OL1c, OL2, "
            "OL3 (the off-lattice corner theorem: the "
            "FIRST off-lattice singleton promotion of the "
            "series), D1-D4b exact polynomial identities, "
            "D3b integer algebra INCLUDING the "
            "anomalous-prefix visibility function f "
            "(strictly decreasing: the P prefix is "
            "census-visible ONLY at (2,1)) and the "
            "non-factored/slice-factored cap algebra "
            "(third non-factored of the series; K2342's "
            "e=1 slice upgraded to universal), per-pair "
            "oracle immortality proof (the unique pair "
            "(2,1), universal in m), composition argument "
            "in README.  Finite (disclosed): death sweep "
            "over the windowed pairs, R1 replay grid, R1b "
            "edge/exit/layer points (m0-1/m0-2/m0-3), R2 "
            "census biconditional m in [1,110] (the '<=' "
            "direction: every push has i <= j hence y > x "
            "and inc >= 4, so all grammar paths are "
            "monotone and r(X) = inc(X)), R2b edge census "
            "biconditional (P visible only at (2,1); the "
            "E1 hole inc-on-law, visible at exactly the 4 "
            "ray pairs on the grid; the E3 layer visible "
            "nowhere, matching E3e), R2c off-lattice "
            "finite sweep (every completed replay satisfies "
            "the biconditional; corner states byte-equal; "
            "the only visible 4-block completions are the "
            "two corner singletons; the (3,2,1) grammar's "
            "5-block states at m in [18,25] are also "
            "census-visible but carry other canons in the "
            "published extraction -- disclosed), R3 tie-in "
            "with the published census (6 groups: 3 rays + "
            "quasi with anomalous prefix byte-equal + 2 "
            "off-lattice singletons byte-equal), R4 "
            "lattice-violation probe.  Scope: the c = b "
            "lattice family with the structural wedge and "
            "tail g in [1,e] (g = e on-lattice, g < e by "
            "the OL theorem; g > e and c != b out of scope, "
            "R4 finite probe, disclosed).  11x11 empty "
            "board: UNKNOWN; verdicts not consumed; "
            "check.py/build.py not run (no repo checkout, "
            "fast-lane convention)."),
    }
    outpath = os.path.normpath(os.path.join(
        KIT, "../output/b4t4_output.json"))
    with open(outpath, "w") as f:
        json.dump(out, f, indent=1, sort_keys=True)
    print("checks:", CHECKS[0])
    print("B4T4PROOF_OK")


if __name__ == "__main__":
    main()
