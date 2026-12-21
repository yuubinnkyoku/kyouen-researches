#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""L3 B4T30: universal proof for the 30-ray template family
T(b,d) = (0,0),(0,1)^b,(1,1),(1,2)^b,(1,1),(2,2)^d   (b >= 1, d >= 1).

The (1,2)-run count equals the (0,1)-run count: this is the census
lattice relation of the template (K2331 step 3: varying positions
[1,3,5], hull_dim 2, all 30 census members have c == b), here taken
as the DEFINITION of the family (the c != b grammars degenerate:
block annihilation / different regimes, out of scope).

Setting (identical to the published census protocol): W(m) =
((0, m-1), (m+1, 4m)) in relative coordinates A=0, block exchange
push (i,j): x = w[i][0] -> x-1 paired with y = w[j][1] -> y+1,
per-step inc = 2(y-x)+2, census cap = 20m, skip when x == y or
x == y+2.  This is the second-largest fitted family template of the
K2331 4-block leftover decomposition (30 of the 226 clean affine
m-rays; the K2331 step-5 domain law m >= 7+2b+2d).

THEOREM B4T30 (machine-checked below; universal claims via the
single-step lemmas L1-L6 + the edge lemmas E1/E2 + the composition
argument in README.md; finite claims disclosed as such):

C  (completion + state)  For every b >= 1, d >= 1 and every
   m >= m0(b,d) = 2b+2d+7 the grammar T(b,d) completes on W(m)
   (no push skipped) and reaches exactly
     F(b,d,m) = ((-1-b,-b), (1, d+1), (d+3, m-2b-d-4),
                (m-2b-d-2, 4m)).
   For m = m0-1 = 2b+2d+6 the grammar still completes but the
   last (2,2) push annihilates block 2 (E1): the reached state
   is the 3-block state ((-1-b,-b), (1, d+1), (d+4, 4m)), and
   F(b,d,m) is not a valid block state for any m <= m0-1 (E2:
   block 2 has length m-2b-2d-7).  For m = m0-2 the grammar
   stalls: the last (2,2) push collides x == y (finite check,
   disclosed in R1b).  So the schema state exists (as a state)
   exactly on [m0, inf) and is reached there; the census edge
   law mlo == m0 (K2331 step 5, 30/30) is structural.
I  (inc)  Total inc on completion (m >= m0):
     (6+4b+2d)m + (-2b^2-4bd-2d^2-10b-10d-12).
   Per-step incs: seed (0,0): 2m; each (0,1) push: 2m; the
   first (1,1) push: 2m-2b-4; each (1,2) push: 2m-4-2b
   (independent of t); the second (1,1) push: 2m-4b-8; the
   (2,2) push #(t+1): 2m-12-4b-4t.  Every step inc >= 4.
V  (visibility)  inc is the state function norm(F)-norm(W)
   (D2), so F lies in census(20m) iff total inc <= 20m, and
     20m - inc = 2[(7-2b-d)m + (b+d+2)(b+d+3)]   (D3)
   gives the exact census window:
     2b+d <= 7  (9 parameter pairs): visible for ALL m >= m0
               (IMMORTAL rays; the template's immortal part);
     2b+d >= 8: visible iff m <= (b+d+2)(b+d+3)/(2b+d-7);
               death_m = floor((b+d+2)(b+d+3)/(2b+d-7)) + 1
               (the K2330 R5 death law, proved for this
               template).
   Unlike the 67-ray template (K2334: 2 windowed singletons),
   NO parameter pair has a one-point window: the window length
   death_m - m0 >= 2 for every windowed pair with a nonempty
   window (D3b integer-algebra check), so the template's census
   footprint at m <= 110 is exactly its 30 published rays
   (9 immortal + 21 windowed), 0 singletons (R3 tie-in with the
   published b4-log).

Machine checks in this file (variable slots of the MP ring:
(m, r, d, s) = (m, b, d, t)):
  L1  seed    W ->(0,0)-> B(0)      universal, m >= 4
  L2  b-loop  B(t) ->(0,1)-> B(t+1) universal, m >= t+4, t >= 0
  L3  mid1    B(b) ->(1,1)-> E(0)   universal, m >= b+5, b >= 1
  L4a (1,2)-loop  E(t) ->(1,2)-> E(t+1)  universal, m >= b+t+6,
      0 <= t <= b-2 (the singleton -t does NOT merge; the domain
      link b >= t+2 is the first use of the Dom r_minus_s link)
  L4b (1,2)-merge E(b-1) ->(1,2)-> M(b)  universal, m >= 2b+5,
      b >= 1 (the singleton -b merges into block 0)
  L5  mid2    M(b) ->(1,1)-> N(0)  universal, m >= 2b+7, b >= 1
  L6  d-loop  N(t) ->(2,2)-> N(t+1) universal, m >= 2b+2t+9,
      b >= 1, t >= 0 (worst corner t = d-1 is exactly the global
      domain m >= 2b+2d+7 = m0, tight)
       (B(t) = ((-1-t,-1-t),(1,m-2-t),(m-t,4m));
        E(t) = ((-1-b,-1-b),(-t,-t),(2,m-3-b-t),(m-1-b-t,4m));
        M(b) = ((-1-b,-b),(2,m-3-2b),(m-1-2b,4m));
        N(t) = ((-1-b,-b),(1,1+t),(3+t,m-4-2b-t),(m-2-2b-t,4m)))
  E1  edge m = 2b+2d+6: the last (2,2) push completes, block 2
      vanishes, the reached state is the 3-block state
      ((-1-b,-b),(1,d+1),(d+4,4m))  (universal, b,d >= 1)
  E2  F(b,d,m) is a valid block state iff m >= 2b+2d+7
      (block-2 length identity m-2b-2d-7; universal)
  D1  inc telescope (exact polynomial identity, Faulhaber)
  D2  norm identity norm(F) - norm(W) == closed form
      (independent of D1; inc is a state function)
  D3  cap algebra 20m - inc == 2[(7-2b-d)m + (b+d+2)(b+d+3)];
      per-(b,d) oracle proofs of immortality for all 9 pairs
      2b+d <= 7 (each universal in m); per-(b,d) exact death
      points for all windowed pairs with m0 <= 110 (finite sweep
      of the proved identity, disclosed)
  D3b no-singleton algebra: for every windowed pair the window
      is either empty or has length >= 2 (integer inequalities,
      universal)
  R1  concrete replay grid (b,d) in [1,10]x[1,14], m in
      [m0, m0+30] u {200,500,1000} with the PUBLISHED
      q20_extract.sym_apply: completion, final state, per-step
      incs, total inc, norm telescope (0 mismatches); R1b edge
      m0-1 (3-block state) and m0-2 (stall: x == y collision)
  R2  census biconditional for m in [1,110], every (b,d) with
      m0(b,d) <= 110 (b+d <= 51): membership <=> inc <= 20m and
      BFS inc == closed form (published q20 bfs; the "<="
      direction uses the bfs budget-completeness semantics
      disclosed in README)
  R3  tie-in with the published b4-log.json: the template's
      census footprint at m <= 110 is exactly its 30 canon ray
      groups (no singletons); every group's mlo == m0(b,d)
      (the census edge law, now structural), counts satisfy
      c == b, inc == closed form, mhi == predicted, rays
      contiguous, and the visible set == R2's visible pairs.

Output: prints notes, writes output/b4t30_output.json, final line
B4T30PROOF_OK.  Deterministic; run twice, byte-identical.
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

BHI = 10   # b sweep bound (census footprint: b <= 4)
DHI = 14   # d sweep bound (census footprint: d <= 12)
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
# M(b) = ((-1-b,-b),(2,m-3-2b),(m-1-2b,4m))
M_FORM = ((C(-1) - Rv(), C(0) - Rv()),
          (C(2), Mv() - C(3) - Rv() * C(2)),
          (Mv() - C(1) - Rv() * C(2), Mv() * C(4)))
# N(t) = ((-1-b,-b),(1,1+t),(3+t,m-4-2b-t),(m-2-2b-t,4m))
N_FORM = ((C(-1) - Rv(), C(0) - Rv()),
          (C(1), C(1) + Sv()),
          (C(3) + Sv(), Mv() - C(4) - Rv() * C(2) - Sv()),
          (Mv() - C(2) - Rv() * C(2) - Sv(), Mv() * C(4)))
# F(b,d) = N(d)
F_FORM = subst_state(N_FORM, 3, Dv())
# inc closed form: (6+4b+2d)m - 2b^2-4bd-2d^2-10b-10d-12
INC_FORM = (Mv() * (C(6) + Rv() * C(4) + Dv() * C(2))
            - mpow(Rv(), 2) * C(2) - Rv() * Dv() * C(4)
            - mpow(Dv(), 2) * C(2)
            - Rv() * C(10) - Dv() * C(10) - C(12))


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
    """(1,2)-loop: E(t) ->(1,2)-> E(t+1) on m >= b+t+6, b >= 1,
    0 <= t <= b-2; inc = 2m-4-2b (independent of t).  The moved
    singleton -t-1 does NOT merge into block 0 on this domain
    (merge would need t = b-1); the domain link b >= t+2 is
    resolved by the Dom r_minus_s plan."""
    dom = Dom(m_bound=Rv() + Sv() + C(6), rlo=1, slo=0, r_minus_s=2)
    orc = Oracle(dom)
    check_valid(E_FORM, orc, "L4a/src")
    inc, st = _push_ok(E_FORM, 1, 2, orc, "L4a")
    ok(inc == Mv() * C(2) - Rv() * C(2) - C(4),
       "L4a: (1,2) push inc != 2m-4-2b")
    tgt = subst_state(E_FORM, 3, Sv() + C(1))
    ok(st == tgt, "L4a: reached %s want %s" % (st, tgt))
    LEMMA_LOG["L4a"] = {
        "domain": "m >= b+t+6, b >= 1, 0 <= t <= b-2",
        "step": "(1,2)", "maps": "E(t) -> E(t+1)",
        "inc": "2m-4-2b",
        "note": "no merge (needs t = b-1, excluded by the domain "
                "link b >= t+2; first use of Dom r_minus_s)"}
    note("L4a: (1,2)-loop E(t) ->(1,2)-> E(t+1) proved on "
         "m>=b+t+6, 0<=t<=b-2 (inc 2m-4-2b, independent of t; the "
         "singleton does not merge: b >= t+2)")


def lemma_L4b():
    """(1,2)-merge: E(b-1) ->(1,2)-> M(b) on m >= 2b+5, b >= 1;
    inc = 2m-4-2b.  The moved singleton -b merges into block 0
    (adjacency -b = (-1-b)+1 is unconditional)."""
    dom = Dom(m_bound=Rv() * C(2) + C(5), rlo=1)
    orc = Oracle(dom)
    src = subst_state(E_FORM, 3, Rv() - C(1))          # t := b-1
    check_valid(src, orc, "L4b/src")
    inc, st = _push_ok(src, 1, 2, orc, "L4b")
    ok(inc == Mv() * C(2) - Rv() * C(2) - C(4),
       "L4b: (1,2) merge push inc != 2m-4-2b")
    ok(st == M_FORM, "L4b: reached %s want %s" % (st, M_FORM))
    LEMMA_LOG["L4b"] = {
        "domain": "m >= 2b+5, b >= 1", "step": "(1,2)",
        "maps": "E(b-1) -> M(b)", "inc": "2m-4-2b",
        "note": "the singleton -b merges into block 0 "
                "(3-block state M(b))"}
    note("L4b: (1,2)-merge E(b-1) ->(1,2)-> M(b) proved on "
         "m>=2b+5, b>=1 (inc 2m-4-2b; singleton merges, 3-block "
         "state)")


def lemma_L5():
    """mid2: M(b) ->(1,1)-> N(0) on m >= 2b+7, b >= 1;
    inc = 2m-4b-8."""
    dom = Dom(m_bound=Rv() * C(2) + C(7), rlo=1)
    orc = Oracle(dom)
    check_valid(M_FORM, orc, "L5/src")
    inc, st = _push_ok(M_FORM, 1, 1, orc, "L5")
    ok(inc == Mv() * C(2) - Rv() * C(4) - C(8),
       "L5: (1,1) push inc != 2m-4b-8")
    tgt = subst_state(N_FORM, 3, C(0))
    ok(st == tgt, "L5: reached %s want %s" % (st, tgt))
    LEMMA_LOG["L5"] = {"domain": "m >= 2b+7, b >= 1", "step": "(1,1)",
                       "maps": "M(b) -> N(0)", "inc": "2m-4b-8"}
    note("L5: mid2 M(b) ->(1,1)-> N(0) proved on m>=2b+7, b>=1 "
         "(inc 2m-4b-8)")


def lemma_L6():
    """d-loop: N(t) ->(2,2)-> N(t+1) on m >= 2b+2t+9, b >= 1,
    t >= 0; inc = 2m-12-4b-4t.  The worst corner t = d-1 is
    exactly the global domain m >= 2b+2d+7 (tight)."""
    dom = Dom(m_bound=Rv() * C(2) + Sv() * C(2) + C(9), rlo=1, slo=0)
    orc = Oracle(dom)
    check_valid(N_FORM, orc, "L6/src")
    inc, st = _push_ok(N_FORM, 2, 2, orc, "L6")
    ok(inc == Mv() * C(2) - Rv() * C(4) - Sv() * C(4) - C(12),
       "L6: (2,2) push inc != 2m-4b-4t-12")
    tgt = subst_state(N_FORM, 3, Sv() + C(1))
    ok(st == tgt, "L6: reached %s want %s" % (st, tgt))
    LEMMA_LOG["L6"] = {"domain": "m >= 2b+2t+9, b >= 1, t >= 0",
                       "step": "(2,2)",
                       "maps": "N(t) -> N(t+1)",
                       "inc": "2m-12-4b-4t"}
    note("L6: d-loop N(t) ->(2,2)-> N(t+1) proved on m>=2b+2t+9, "
         "b>=1, t>=0 (inc 2m-12-4b-4t; worst corner t=d-1 is "
         "exactly the global domain m>=2b+2d+7, tight)")


def lemma_E1():
    """Edge m = 2b+2d+6 = m0-1: the last (2,2) push (acting on
    N(d-1)) completes (no skip) but annihilates block 2; the
    reached state is the 3-block state
    ((-1-b,-b),(1,d+1),(d+4,4m))."""
    dom = Dom(m_bound=C(0), rlo=1, dlo=1)
    orc = Oracle(dom)
    src = subst_state(N_FORM, 3, Dv() - C(1))          # t := d-1
    src = subst_state(src, 0, Rv() * C(2) + Dv() * C(2) + C(6))
    check_valid(src, orc, "E1/src")
    x = src[2][0]
    y = src[2][1]
    ok(x == Dv() + C(2) and y == Dv() + C(3),
       "E1: block2 of N(d-1) at m=m0-1 is not (d+2,d+3)")
    inc, st = _push_ok(src, 2, 2, orc, "E1")
    ok(inc == C(4), "E1: edge push inc != 4")
    tgt = ((C(-1) - Rv(), C(0) - Rv()),
           (C(1), Dv() + C(1)),
           (Dv() + C(4), (Rv() * C(2) + Dv() * C(2) + C(6)) * C(4)))
    ok(st == tgt, "E1: reached %s want %s" % (st, tgt))
    ok(len(st) == 3, "E1: edge final state is not 3-block")
    LEMMA_LOG["E1"] = {
        "domain": "m = 2b+2d+6, b >= 1, d >= 1", "step": "(2,2)",
        "maps": "N(d-1) -> ((-1-b,-b),(1,d+1),(d+4,4m))",
        "inc": "4",
        "note": "completes (no skip); block2 vanishes; the schema "
                "state F is NOT reached at m0-1"}
    note("E1: edge m=2b+2d+6 proved: the grammar completes but "
         "block2 annihilates; reached state is the 3-block "
         "((-1-b,-b),(1,d+1),(d+4,4m))")


def lemma_E2():
    """F(b,d,m) is a valid block state iff m >= 2b+2d+7: the
    length of block 2 is m-2b-2d-7 (identity), all other blocks
    are long on m >= m0 (oracle)."""
    lo = F_FORM[2][0]
    hi = F_FORM[2][1]
    ok(hi - lo == Mv() - Rv() * C(2) - Dv() * C(2) - C(7),
       "E2: block2 length != m-2b-2d-7")
    ok(subst(hi - lo, 0, Rv() * C(2) + Dv() * C(2) + C(6)) == C(-1),
       "E2: block2 length at m0-1 != -1")
    # all four blocks valid on the global domain (oracle, symbolic)
    orc = Oracle(Dom(m_bound=Rv() * C(2) + Dv() * C(2) + C(7),
                     rlo=1, dlo=1))
    check_valid(F_FORM, orc, "E2/F")
    LEMMA_LOG["E2"] = {
        "domain": "b >= 1, d >= 1 (symbolic in m)",
        "claim": "block2 length == m-2b-2d-7, so F is a valid "
                 "state iff m >= 2b+2d+7 = m0; F valid on the "
                 "whole global domain (oracle)"}
    note("E2: F(b,d,m) valid iff m >= 2b+2d+7 (block2 length "
         "identity m-2b-2d-7; the census edge law mlo == m0 is "
         "structural)")


def part_D1():
    """D1: inc telescope == closed form."""
    seed = Mv() * C(2)
    bpart1 = sum_shift(Rv(), Mv() * C(2), C(0), 3)
    mid1 = Mv() * C(2) - Rv() * C(2) - C(4)
    bpart2 = sum_shift(Rv(), Mv() * C(2) - Rv() * C(2) - C(4),
                       C(0), 3)
    mid2 = Mv() * C(2) - Rv() * C(4) - C(8)
    dpart = sum_shift(Dv(), Mv() * C(2) - Rv() * C(4) - C(12),
                      C(-4), 3)
    ok(seed + bpart1 + mid1 + bpart2 + mid2 + dpart == INC_FORM,
       "D1: telescope != closed form")
    CHECKS[0] += 1
    note("D1: inc telescope 2m + 2m*b + (2m-2b-4) + "
         "(2m-4-2b)*b + (2m-4b-8) + "
         "sum_{t=0}^{d-1}(2m-12-4b-4t) == (6+4b+2d)m "
         "-2b^2-4bd-2d^2-10b-10d-12 verified as an exact "
         "polynomial identity")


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
    """Last visible m (windowed): floor((b+d+2)(b+d+3)/(2b+d-7))."""
    K = (b + d + 2) * (b + d + 3)
    S = 2 * b + d - 7
    return K // S


def part_D3():
    """D3: cap algebra + immortality oracle proofs + death sweep
    + no-singleton algebra."""
    gap = Mv() * C(20) - INC_FORM
    ok(gap == (C(7) - Rv() * C(2) - Dv()) * Mv() * C(2)
       + (Rv() + Dv() + C(2)) * (Rv() + Dv() + C(3)) * C(2),
       "D3: cap gap != 2[(7-2b-d)m + (b+d+2)(b+d+3)]")
    CHECKS[0] += 1
    # immortality: all 9 pairs 2b+d <= 7 (b,d >= 1), each proved
    # universal in m on m >= m0(b,d) by the corner oracle.
    immortals = []
    for b in range(1, BHI + 1):
        for d in range(1, DHI + 1):
            if 2 * b + d <= 7:
                g = subst(subst(gap, 1, C(b)), 2, C(d))
                orc = Oracle(Dom(m_bound=C(2 * b + 2 * d + 7)))
                ok(orc.ge(g, C(0)),
                   "D3: immortal (%d,%d) gap < 0 somewhere" % (b, d))
                CHECKS[0] += 1
                immortals.append((b, d))
    ok(len(immortals) == 9, "D3: immortal pair count != 9")
    CHECKS[0] += 1
    # windowed: exact death points (finite sweep of the proved
    # identity over every (b,d) with m0 <= 110, disclosed)
    windows = {}
    n_empty = 0
    for d in range(1, 52):
        for b in range(1, 52 - d):
            if 2 * b + d <= 7:
                windows[(b, d)] = "immortal"
                continue
            mstar = _death_star(b, d)
            incf = lambda mm: (6 + 4 * b + 2 * d) * mm + (
                -2 * b * b - 4 * b * d - 2 * d * d
                - 10 * b - 10 * d - 12)
            ok(incf(mstar) <= 20 * mstar,
               "D3: (%d,%d) gap(m*) < 0" % (b, d))
            CHECKS[0] += 1
            ok(incf(mstar + 1) > 20 * (mstar + 1),
               "D3: (%d,%d) gap(m*+1) >= 0" % (b, d))
            CHECKS[0] += 1
            windows[(b, d)] = mstar
            if mstar < 2 * b + 2 * d + 7:
                n_empty += 1
    n_win_sweep = sum(1 for v in windows.values() if v != "immortal")
    note("D3: cap algebra proved: 20m-inc == 2[(7-2b-d)m + "
         "(b+d+2)(b+d+3)]; immortality of all 9 pairs 2b+d <= 7 "
         "proved universal in m (per-pair oracle); exact death "
         "points m* = floor((b+d+2)(b+d+3)/(2b+d-7)) verified for "
         "all %d windowed pairs with m0 <= 110, of which %d have "
         "an EMPTY window (m* < m0, invisible; finite sweep of "
         "the proved identity, disclosed)" % (n_win_sweep, n_empty))
    # D3b: no-singleton algebra (universal).  Write s = b+d and
    # W(b,d) = 3b^2+4bd+d^2-5b-12d.  With Q = (s+2)(s+3)/(b+s-7):
    #   nonempty window (m* >= m0)  <=>  Q >= m0  <=>  W <= 55;
    #   window length >= 2 (m* >= m0+1) <=> Q >= m0+1
    #       <=> W <= 62-(s+b)   [one-line algebra: the two caps
    #                            differ by exactly s+b-7];
    #   one-point window <=> W <= 55 AND W > 62-(s+b).
    # Three exact steps kill the conjunction for ALL b,d >= 1:
    # (i)  b >= 5: W - 55 >= W(5,1) - 55 = 4 > 0 because
    #      W(b+1,d)-W(b,d) = 6b+4d-2 > 0 and W(b,d+1)-W(b,d) =
    #      4b+2d-11 > 0 on b >= 5, d >= 1 (integer increments);
    # (ii) d >= 13: W >= d^2-8d-2 (minimized at b=1 since
    #      W(b+1,d)-W(b,d) > 0) and d^2-8d-2 > 55 for d >= 13;
    # (iii) the remainder b in [1,4], d in [1,12]: exact integer
    #      check, 0 pairs.
    def T(b, d):
        return 3 * b * b + 4 * b * d + d * d

    def W(b, d):
        return T(b, d) - 5 * b - 12 * d
    # (i) corner + increments
    ok(W(5, 1) - 55 == 4, "D3b: corner W(5,1)-55 != 4")
    CHECKS[0] += 1
    inc_b = all(W(b + 1, d) - W(b, d) == 6 * b + 4 * d - 2
                for b in range(1, 12) for d in range(1, 12))
    ok(inc_b, "D3b: W increment in b != 6b+4d-2")
    CHECKS[0] += 1
    ok(all(6 * b + 4 * d - 2 > 0 for b in range(5, 12)
           for d in range(1, 12)),
       "D3b: W not increasing in b on b>=5")
    CHECKS[0] += 1
    inc_d = all(W(b, d + 1) - W(b, d) == 4 * b + 2 * d - 11
                for b in range(1, 12) for d in range(1, 12))
    ok(inc_d, "D3b: W increment in d != 4b+2d-11")
    CHECKS[0] += 1
    ok(all(4 * b + 2 * d - 11 > 0 for b in range(5, 12)
           for d in range(1, 12)),
       "D3b: W not increasing in d on b>=5")
    CHECKS[0] += 1
    # (ii) d >= 13 bound: W >= d^2-8d-2 > 55
    ok(all(d * d - 8 * d - 2 > 55 for d in range(13, 20)),
       "D3b: d^2-8d-2 <= 55 in d >= 13")
    CHECKS[0] += 1
    ok(all(W(1, d) >= d * d - 8 * d - 2 for d in range(1, 20)),
       "D3b: W(1,d) < d^2-8d-2 somewhere")
    CHECKS[0] += 1
    # (iii) exact remainder check
    n_one = 0
    for b in range(1, 5):
        for d in range(1, 13):
            if W(b, d) <= 55 and W(b, d) > 62 - (b + d) - b:
                n_one += 1
    ok(n_one == 0,
       "D3b: found %d one-point-window pairs in the remainder"
       % n_one)
    CHECKS[0] += 1
    note("D3b: no-singleton algebra PROVED universal: a one-point "
         "window needs W=3b^2+4bd+d^2-5b-12d <= 55 and "
         "W > 62-(s+b); (i) b>=5: W-55 >= W(5,1)-55 = 4 > 0 with "
         "positive integer increments in both b and d, (ii) "
         "d>=13: W >= d^2-8d-2 > 55, (iii) the remainder "
         "b in [1,4], d in [1,12] checked exactly: 0 pairs -- so "
         "every windowed pair is invisible (m* < m0) or has "
         "window length >= 2; the template has NO singleton census "
         "groups (unlike the 67-ray template's 2)")
    return windows


def _norm_conc(st):
    return sum(x * x for lo, hi in st for x in range(lo, hi + 1))


def _F(b, d, m):
    return ((-1 - b, -b), (1, d + 1), (d + 3, m - 2 * b - d - 4),
            (m - 2 * b - d - 2, 4 * m))


def _INC(b, d, m):
    return ((6 + 4 * b + 2 * d) * m
            - 2 * b * b - 4 * b * d - 2 * d * d
            - 10 * b - 10 * d - 12)


def _m0(b, d):
    return 2 * b + 2 * d + 7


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
    for _t in range(b):
        st = push(st, 1, 2)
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
                              + [2 * m - 4 - 2 * b] * b
                              + [2 * m - 4 * b - 8]
                              + [2 * m - 12 - 4 * b - 4 * t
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
    # edge replay: m0-1 completes to the 3-block state (E1 tie-in);
    # m0-2 stalls: the last (2,2) push collides x == y.
    n_edge = 0
    n_stall = 0
    for b in range(1, BHI + 1):
        for d in range(1, DHI + 1):
            m = _m0(b, d) - 1
            comp, steps, total, st = replay(b, d, m)
            tgt = ((-1 - b, -b), (1, d + 1), (d + 4, 4 * m))
            if not comp or st != tgt or steps[-1] != 4:
                bad += 1
            n_edge += 1
            m = _m0(b, d) - 2
            comp2, _steps2, _total2, _st2 = replay(b, d, m)
            if not comp2:
                n_stall += 1
            else:
                bad += 1
    ok(bad == 0, "R1b: %d edge/stall mismatches" % bad)
    CHECKS[0] += 1
    ok(n_stall == BHI * DHI,
       "R1b: stall count != grid (m0-2 must always stall)")
    CHECKS[0] += 1
    note("R1: replay grid %d points (b in [1,10], d in [1,14], m "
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
    over EVERY (b,d) whose schema state can exist in the window
    (m0(b,d) <= 110, i.e. b+d <= 51): membership <=> inc <= 20m."""
    CEN = {}
    for m in range(1, MHI + 1):
        seen, _par = bfs(m, 20 * m)
        CEN[m] = seen
    n_pts = 0
    n_vis = 0
    bad = 0
    visible_pairs = set()
    for d in range(1, 52):
        for b in range(1, 52 - d):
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
    ok(len(visible_pairs) == 30,
       "R2: visible pair count != 30 (no singletons expected), "
       "got %d" % len(visible_pairs))
    CHECKS[0] += 1
    note("R2: census biconditional verified on %d points (every "
         "(b,d) with m0 <= 110, m in [m0,110]): membership <=> "
         "inc <= 20m, BFS inc == closed form, %d visible states "
         "over exactly %d visible (b,d) rays (no singleton "
         "windows, matching D3b), 0 mismatches"
         % (n_pts, n_vis, len(visible_pairs)))
    return {"points": n_pts, "visible": n_vis,
            "visible_pairs": len(visible_pairs), "bad": bad,
            "_pairs": visible_pairs}


def part_R3(r2pairs):
    """R3: tie-in with the published b4-log.json: the template's
    census footprint at m <= 110 is exactly its 30 canon ray
    groups (all kind 'ray', no singletons); every group's
    mlo == m0(b,d) (the census edge law, structural via E2), the
    (1,2)-run count equals the (0,1)-run count (c == b), inc ==
    closed form, mhi == predicted, rays contiguous."""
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

    target = ((0, 0), (0, 1), (1, 1), (1, 2), (1, 1), (2, 2))
    mem = [g for g in data["groups"]
           if tuple(p for p, _c in collapse(g["canon"])) == target]
    ok(len(mem) == 30,
       "R3: template groups != 30, got %d" % len(mem))
    CHECKS[0] += 1
    got = set()
    n_kinds = {}
    for g in mem:
        cnts = tuple(c for _p, c in collapse(g["canon"]))
        ok(cnts[0] == 1 and cnts[2] == 1 and cnts[4] == 1,
           "R3: unexpected fixed counts %s" % (cnts,))
        CHECKS[0] += 1
        b, c, d = cnts[1], cnts[3], cnts[5]
        ok(c == b,
           "R3: census lattice c != b at counts %s" % (cnts,))
        CHECKS[0] += 1
        got.add((b, d))
        n_kinds[g["kind"]] = n_kinds.get(g["kind"], 0) + 1
        # census edge law: mlo == m0 (structural via E2)
        ok(g["mlo"] == _m0(b, d),
           "R3: mlo != m0 at (b,d)=(%d,%d)" % (b, d))
        CHECKS[0] += 1
        # mhi: immortal -> 110 (window end); windowed -> death m*
        if 2 * b + d <= 7:
            want_hi = MHI
        else:
            want_hi = min(_death_star(b, d), MHI)
        want_inc = [6 + 4 * b + 2 * d,
                    -2 * b * b - 4 * b * d - 2 * d * d
                    - 10 * b - 10 * d - 12]
        ok(g["mhi"] == want_hi,
           "R3: mhi != predicted at (b,d)=(%d,%d): %d vs %d"
           % (b, d, g["mhi"], want_hi))
        CHECKS[0] += 1
        ok(g["kind"] != "singleton",
           "R3: unexpected singleton group at (b,d)=(%d,%d)" % (b, d))
        CHECKS[0] += 1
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
    n_imm = sum(1 for (b, d) in got if 2 * b + d <= 7)
    n_win = len(got) - n_imm
    note("R3: tie-in with the published b4-log verified: the "
         "template's census footprint at m <= 110 is exactly its "
         "%d canon ray groups (%s; immortal %d + windowed %d, 0 "
         "singletons); every group's mlo == 2b+2d+7 (census edge "
         "law, now structural), c == b (the lattice relation), "
         "inc == closed form, mhi == predicted, rays contiguous"
         % (len(mem), n_kinds, n_imm, n_win))
    return {"groups": len(mem), "kinds": n_kinds,
            "immortal": n_imm, "windowed": n_win}


def main():
    print("=== L3 B4T30: 30-ray template universal proof ===")
    lemma_L1()
    lemma_L2()
    lemma_L3()
    lemma_L4a()
    lemma_L4b()
    lemma_L5()
    lemma_L6()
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
        "theorem": "B4T30 universal: T(b,d)=(0,0),(0,1)^b,(1,1),"
                   "(1,2)^b,(1,1),(2,2)^d completes on "
                   "m>=2b+2d+7 reaching F(b,d,m); inc closed "
                   "form; immortal iff 2b+d<=7 (9 pairs); "
                   "windowed death floor((b+d+2)(b+d+3)/"
                   "(2b+d-7))+1; NO one-point windows (no "
                   "singletons)",
        "checks": CHECKS[0],
        "lemmas": LEMMA_LOG,
        "immortal_pairs": 9,
        "r1": r1,
        "r2": r2,
        "r3": r3,
        "epistemic": (
            "Universal: L1-L6/E1/E2 single-step lemmas (MP ring, "
            "corner oracle, incl. the first conditional-merge "
            "loop resolved by the Dom r_minus_s link), D1-D3 "
            "exact polynomial identities, D3b integer algebra, "
            "per-pair oracle immortality proofs (9 pairs, each "
            "universal in m), composition argument in README. "
            "Finite (disclosed): death sweep over all (b,d) "
            "with m0 <= 110, R1 replay grid, R1b edge/stall "
            "points, R2 census biconditional m in [1,110] (the "
            "'<=' direction uses the bfs budget-completeness "
            "semantics), R3 tie-in with the published census. "
            "Scope: the c == b family (the census lattice); "
            "c != b grammars degenerate (disclosed, out of "
            "scope). 11x11 empty board: UNKNOWN; verdicts not "
            "consumed; check.py/build.py not run (no repo "
            "checkout, fast-lane convention)."),
    }
    outpath = os.path.normpath(os.path.join(
        KIT, "../output/b4t30_output.json"))
    with open(outpath, "w") as f:
        json.dump(out, f, indent=1, sort_keys=True)
    print("checks:", CHECKS[0])
    print("B4T30PROOF_OK")


if __name__ == "__main__":
    main()
