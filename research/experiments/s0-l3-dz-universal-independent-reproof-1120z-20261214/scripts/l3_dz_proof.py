#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""INDEPENDENT REPROOF (verification kit): the DZ family of
K2319/K2320, both q slices, re-proved symbolically from scratch on
a 4-variable polynomial ring (m, r, d, s) -- an implementation
independent of the published MP7-ring proofs K2327 (DZ q=1, kit
parabola-ddim-moment-curve-s0-l3-dz1-universal-1230z-20261214)
and K2328 (DZ q=0, kit
parabola-ddim-moment-curve-s0-l3-dz0-universal-1330z-20261214).

Role: INDEPENDENT VERIFICATION of K2327 + K2328.  No new
mathematical claim beyond the same propositions (already PROVED
on main); the value of this kit is that the identical statements
(diagonals, terminal states, inc closed forms, census biconditional
member counts) are derived here by a different ring, a different
variable map, and a different tail decomposition (TB1* lemma reuse
via the shared last-cycle diagonal relation m = c(p+2)+p+1,
instead of the C11V/C12midV/C12endV converging-tail route), and
the results agree exactly.

    DZ(w,p) = (0,0),(0,1)^p,[(1,1),(1,2)^p]^(w-1),(1,1)

    q = 1:  m* = w(p+2)+2,  3-block state
            [-(p+1), w-p-2] u {w-1} u [w+2, 4m]
            inc = m^2 + G3(w-p-2) - G3(-p-2) + (w-1)^2
                - G3(w+1)              (== K2327 form, T10)
    q = 0:  m* = w(p+2)-1,   4-block state
            [-(p+1), w-p-2] u {w} u [w+2, 4m-2] u [4m, 4m+1]
            inc = G3(w-p-2) - G3(-p-2) + w^2 - G3(w+1)
                + 16m + m^2           (== K2328 form, T10)

    domain: w >= 1, p >= 1, q in {0, 1};  cap 20m; census to 110.

Phase decomposition (all forms machine-checked; grammar q-free,
q selects the diagonal and hence the tail behavior):

  seed   S0 --(0,0)--> (-1,-1)|(1,m-2)|(m,4m)  (m >= 3)
         S0deg (m = 2 constants; the w=1,p=1,q=0 slice)
         Smid: S(s) --(0,1)--> S(s+1)
         Seed(p) == B_1 == C11 pre at d=1.
  cycle  (r >= 1 forms, same as DX/MASTER/TB1*):
         C11:  B_d --(1,1)--> C_d
         C12mid: mid(s) --(1,2)--> mid(s+1), s in [1,p-1]
         C12end: mid(p) --(1,2)--> B_{d+1}
  q=1    (w-1) regular cycles, d in [1, w-1]; DZfin: B_w
         --(1,1)--> the 3-block state (block1 = the exact
         2-point block [w,w+1]); no death lemma.  w=1: zero
         cycles, seed == DZfin pre (seam-checked).
  q=0    w=1: the seed-only slice (m = p+1): Smid s in [0,p-3]
         (tight) + S2death + S2fin (the TB1* w=2 slice lemmas,
         K2326) + DZ0fin at d=0.
         w>=2: regular cycles d in [1, w-2] (full mid range),
         then the last cycle d = w-1 on the diagonal relation
         m = d(p+2)+p+1 -- the SAME relation the TB1* final
         cycle satisfies (K2326), so the same lemmas apply:
           p >= 2: C11 + C12mid(s in [1,p-2], tight) +
                   TB1middeath (s = p-1: middle singleton dies)
                   + TB1fin (last (1,2): {d-p} dies, {d-p-1}
                   merges into block0)
           p = 1:  C11d (m = 3d+2) + TB1fin
         then DZ0fin: the trailing (1,1) turns the 3-block
         TB1fin output into the 4-block state.

Machine checks (exact Fraction arithmetic):
  T1 seed lemmas + 3 seams.  T2 cycle lemmas + 4 seams.
  T3 q=1 tail + 3 seams (incl. the w=1 seed seam).
  T4 q=0 tail (C11d/TB1middeath/TB1fin/DZ0fin) + 6 seams.
  T5 w=1 slice (S2death/S2fin) + 5 seams (incl. p=1, p=2
     constant slices).
  T6 domain implications: 23 corner-substitution nonneg checks
     (q=1: 6, q=0 w>=2: 11, w=1: 6).
  T7 inc identities (q=1, q=0, q=0 w=1 slice) + the w=1 slice
     identity of the q=0 form.
  T10 agreement with the PUBLISHED closed forms (K2327, K2328)
     as polynomial identities.
  T8 concrete replay: 599 points (w in [1,20], p in [1,15],
     m* <= 300, both q, + 10 large points m up to 522); every
     intermediate valid; final == l3_master.dz_state;
     cumulative inc == closed form == norm difference.  0 bad.
  T9 census biconditional: 742 DZ members m* <= 110 (both q),
     visible 25, 0 failures -- member counts agree exactly with
     the published kits (366 q=1 visible 23 + 376 q=0 visible 2).

Output: prints DZREPROOF_OK checks=<n>; writes dzproof-log.json.
Deterministic; run twice, byte-identical.
"""
import json
import os
import sys
from fractions import Fraction

KIT = os.path.dirname(os.path.abspath(__file__))
SIB = os.path.join(KIT, "..", "..",
                   "parabola-ddim-moment-curve-s0-l3-dx-ds-universal-0930z-20261214",
                   "scripts")
SIB2 = os.path.join(KIT, "..", "..",
                    "parabola-ddim-moment-curve-s0-l3-master-family-1000z-20261214",
                    "scripts")
sys.path.insert(0, SIB)
sys.path.insert(0, SIB2)
sys.path.insert(0, KIT)

from q20_extract import sym_apply, W_blocks                      # noqa: E402
from pair_push_family import (                                   # noqa: E402
    MP, Mv, Rv, Dv, Sv, C, mpow, subst, subst_state, Dom, Oracle,
    ProofFail, sym_apply_poly, check_valid, step_inc)
from l3_cover import MHI, valid_state, census                     # noqa: E402
from l3_master import dz_grammar, dz_m, dz_state                # noqa: E402

CAPMUL = 20
CHECKS = [0]
LOG = []


def ok(msg):
    CHECKS[0] += 1
    LOG.append("ok: " + msg)
    print("ok:", msg)


def note(msg):
    LOG.append("note: " + msg)
    print("note:", msg)


def log(msg):
    LOG.append(msg)
    print(msg)


def G3(n):
    return (mpow(n, 3) * C(2) + mpow(n, 2) * C(3) + n) * C(Fraction(1, 6))


def lemma(name, pre, step, post, dom, note_=""):
    orc = Oracle(dom)
    check_valid(pre, orc, name + "/pre")
    nw = sym_apply_poly(pre, step[0], step[1], orc)
    if not (nw == post):
        raise AssertionError("FAIL %s: sym_apply != post\n  got %s\n  want %s"
                             % (name, nw, post))
    check_valid(post, orc, name + "/post")
    x = pre[step[0]][0]
    y = pre[step[1]][1]
    inc = step_inc(x, y)
    if not orc.ge(inc, C(4)):
        raise AssertionError("FAIL %s: step inc %s < 4" % (name, inc))
    ok("%s: valid, apply exact, inc=%s >= 4 %s" % (name, inc, note_))


def seam(name, a, b):
    if not (a == b):
        raise AssertionError("FAIL %s:\n  a=%s\n  b=%s" % (name, a, b))
    ok("%s (polynomial equality)" % name)


def nn(name, h, shifts):
    """h (an MP in slots (0,1,2,3)) must be nonnegative whenever
    slot i >= shifts[i] for each listed i.  Certified by
    substituting slot i := shifts[i] + fresh and checking that
    every coefficient is >= 0."""
    for idx in sorted(shifts):
        h = subst(h, idx, C(shifts[idx]) + (Mv(), Rv(), Dv(), Sv())[idx])
    bad = {e: v for e, v in h.c.items() if v < 0}
    if bad:
        raise AssertionError("FAIL %s: negative coefficients %s" % (name, bad))
    ok("%s: nonnegative on shifted orthant (shifts %s)" % (name, shifts))


def ev(p, vals):
    t = Fraction(0)
    for e, v in p.c.items():
        u = Fraction(1)
        for idx, ex in enumerate(e):
            u *= vals[idx] ** ex
        t += v * u
    assert t.denominator == 1, (p, vals, t)
    return int(t)


# ======================================================================
# concrete family (published K2320-corrected forms, re-stated; T8/T9
# also assert equality against l3_master.dz_m / dz_state)
# ======================================================================

def dz_m2(w, p, q):
    return 3 * q + w * (p + 2) - 1


def dz_state2(m, w, p, q):
    if q == 1:
        return ((-(p + 1), w - p - 2), (w - 1, w - 1), (w + 2, 4 * m))
    return ((-(p + 1), w - p - 2), (w, w), (w + 2, 4 * m - 2),
            (4 * m, 4 * m + 1))


def norm_int(blocks):
    t = 0
    for (s, e) in blocks:
        for q in range(s, e + 1):
            t += q * q
    return t


def norm_W_int(m):
    return sum(q * q for q in range(0, m)) + \
        sum(q * q for q in range(m + 1, 4 * m + 1))


def inc_of(state, m):
    return norm_int(state) - norm_W_int(m)


# ======================================================================
# slots: (m, r, d, s);  family maps: r = p, d = cycle counter c,
# s = mid counter;  seams re-substitute d := w / s := w explicitly.
# ======================================================================

M = Mv()
R = Rv()
D = Dv()
S = Sv()


# ======================================================================
# T1: seed
# ======================================================================

def t1_seed():
    log("T1 seed lemmas (S0 / S0deg / Smid) + 3 seams")
    s0_pre = ((C(0), M - C(1)), (M + C(1), M * C(4)))
    s0_post = ((C(-1), C(-1)), (C(1), M - C(2)), (M, M * C(4)))
    lemma("DZ/S0", s0_pre, (0, 0), s0_post,
          Dom(m_bound=C(3)), "seed (0,0), m >= 3")
    s0deg_post = ((C(-1), C(-1)), (C(2), C(8)))
    lemma("DZ/S0deg", ((C(0), C(1)), (C(3), C(8))), (0, 0), s0deg_post,
          Dom(m_bound=C(0)), "m=2 degenerate seed (constants)")
    smid_pre = ((-S - C(1), -S - C(1)), (C(1), M - C(2) - S),
                (M - S, M * C(4)))
    smid_post = ((-S - C(2), -S - C(2)), (C(1), M - C(3) - S),
                 (M - S - C(1), M * C(4)))
    lemma("DZ/Smid", smid_pre, (0, 1), smid_post,
          Dom(m_bound=S + C(4), slo=0), "seed loop s -> s+1")
    seam("DZ/seam-S0-Smid", subst_state(smid_pre, 3, C(0)), s0_post)
    seam("DZ/seam-Smid-loop", smid_post,
         subst_state(smid_pre, 3, S + C(1)))
    # Seed(p) == B_1
    seed_p = subst_state(smid_post, 3, R - C(1))
    b1 = ((-R - C(1), C(1) - R - C(2)),
          (C(1), M - C(1) - (R + C(1))),
          (M + C(1) - (R + C(1)), M * C(4)))
    seam("DZ/seam-Seed-B1", seed_p, b1)
    return s0_post, smid_pre, smid_post, seed_p


# ======================================================================
# T2: cycle lemmas at r >= 1
# ======================================================================

def t2_cycle():
    log("T2 cycle lemmas at r >= 1 (DX forms) + 4 seams")
    c11_pre = ((-R - C(1), D - R - C(2)),
               (D, M - C(2) - R - (D - C(1)) * (R + C(1))),
               (M - R - (D - C(1)) * (R + C(1)), M * C(4)))
    c11_post = ((-R - C(1), D - R - C(2)), (D - C(1), D - C(1)),
                (D + C(1), M - C(3) - R - (D - C(1)) * (R + C(1))),
                (M - C(1) - R - (D - C(1)) * (R + C(1)), M * C(4)))
    lemma("DZ/C11", c11_pre, (1, 1), c11_post,
          Dom(m_bound=(R + C(1)) * (D - C(1)) + R + D + C(4),
              rlo=1, dlo=1),
          "cycle (1,1); DX form at r >= 1")
    mid_pre = ((-R - C(1), D - R - C(2)), (D - S, D - S),
               (D + C(1), M - C(2) - R - (D - C(1)) * (R + C(1)) - S),
               (M - R - (D - C(1)) * (R + C(1)) - S, M * C(4)))
    mid_post = ((-R - C(1), D - R - C(2)), (D - S - C(1), D - S - C(1)),
                (D + C(1), M - C(3) - R - (D - C(1)) * (R + C(1)) - S),
                (M - C(1) - R - (D - C(1)) * (R + C(1)) - S, M * C(4)))
    lemma("DZ/C12mid", mid_pre, (1, 2), mid_post,
          Dom(m_bound=(R + C(1)) * (D - C(1)) + R + S + D + C(4),
              rlo=1, dlo=1, slo=1, r_minus_s=1),
          "cycle (1,2) s in [1,p-1]; DX form at r >= 1")
    c12e_pre = ((-R - C(1), D - R - C(2)), (D - R, D - R),
                (D + C(1), M - C(2) - R - (D - C(1)) * (R + C(1)) - R),
                (M - R - (D - C(1)) * (R + C(1)) - R, M * C(4)))
    c12e_post = ((-R - C(1), D - R - C(1)),
                 (D + C(1), M - C(2) - R - D * (R + C(1))),
                 (M - R - D * (R + C(1)), M * C(4)))
    lemma("DZ/C12end", c12e_pre, (1, 2), c12e_post,
          Dom(m_bound=D * (R + C(1)) + R + D + C(3), rlo=1, dlo=1),
          "cycle last (1,2); DX form at r >= 1")
    seam("DZ/seam-C11-mid1", subst_state(mid_pre, 3, C(1)), c11_post)
    seam("DZ/seam-mid-loop", mid_post,
         subst_state(mid_pre, 3, S + C(1)))
    seam("DZ/seam-mid-end", subst_state(mid_pre, 3, R), c12e_pre)
    seam("DZ/seam-end-Bnext", c12e_post,
         subst_state(c11_pre, 2, D + C(1)))
    return c11_pre, c11_post, mid_pre, mid_post, c12e_post


# ======================================================================
# T3: q=1 tail (DZfin)
# ======================================================================

def t3_q1(c11_pre, seed_p):
    log("T3 q=1 tail: DZfin (diag m := d(r+2)+2) + 3 seams")
    MSDZ = D * (R + C(2)) + C(2)
    dzfin_pre = ((-R - C(1), D - R - C(2)), (D, D + C(1)),
                 (D + C(3), MSDZ * C(4)))
    dzfin_post = ((-R - C(1), D - R - C(2)), (D - C(1), D - C(1)),
                  (D + C(2), MSDZ * C(4)))
    lemma("DZ/DZfin", dzfin_pre, (1, 1), dzfin_post,
          Dom(m_bound=C(0), rlo=1, dlo=1),
          "q=1 final (1,1): [w,w+1] dies, {w-1} born, {w+2} "
          "merges right")
    # B_w on the diagonal == DZfin pre
    seam("DZ/seam-q1-Bw-diag", subst_state(c11_pre, 0, MSDZ), dzfin_pre)
    # w=1: zero cycles; seed(p) at m := m*(1,p) IS the DZfin pre
    MS1 = Mv() * (Rv() + C(2)) + C(2)          # slots (0)=w, (1)=p
    seam("DZ/seam-q1-w1-seed",
         subst_state(subst_state(seed_p, 0, MS1), 0, C(1)),
         subst_state(dzfin_pre, 2, C(1)))
    # DZfin post (d := w) == dz q=1 terminal
    tgt1 = ((-R - C(1), S - R - C(2)), (S - C(1), S - C(1)),
            (S + C(2), (S * (R + C(2)) + C(2)) * C(4)))
    seam("DZ/seam-q1-terminal", subst_state(dzfin_post, 2, S), tgt1)
    return tgt1


# ======================================================================
# T4: q=0 tail (C11d, TB1middeath, TB1fin, DZ0fin)
# ======================================================================

def t4_q0(c11_post, mid_post):
    log("T4 q=0 tail: C11d / TB1middeath / TB1fin / DZ0fin + 6 seams")
    # C11d: p=1 slice of the last cycle; diag m = 3d+2
    MS3 = C(3) * D + C(2)
    c11d_pre = ((C(-2), D - C(3)), (D, D + C(1)), (D + C(3), MS3 * C(4)))
    c11d_post = ((C(-2), D - C(3)), (D - C(1), D - C(1)),
                 (D + C(2), MS3 * C(4)))
    lemma("DZ/C11d", c11d_pre, (1, 1), c11d_post,
          Dom(m_bound=C(0), dlo=1),
          "p=1 last cycle: the (1,1) kills [d,d+1], {d-1} born, "
          "{d+2} merges right (== MD at r=1)")
    # TB1middeath: diag m = d*r+2d+r+1 (the TB1* K2326 form)
    MSMD = D * R + C(2) * D + R + C(1)
    md_pre = ((-R - C(1), D - R - C(2)), (D - R + C(1), D - R + C(1)),
              (D + C(1), D + C(1)), (D + C(3), MSMD * C(4)))
    md_post = ((-R - C(1), D - R - C(2)), (D - R, D - R),
               (D + C(2), MSMD * C(4)))
    lemma("DZ/TB1middeath", md_pre, (1, 2), md_post,
          Dom(m_bound=C(0), rlo=2, dlo=1),
          "s = p-1: the middle singleton dies, {y+1} merges "
          "right; the TB1* final-cycle lemma")
    # TB1fin: general m
    t1f_pre = ((-R - C(1), D - R - C(2)), (D - R, D - R),
               (D + C(2), M * C(4)))
    t1f_post = ((-R - C(1), D - R - C(1)), (D + C(2), M * C(4) - C(1)),
                (M * C(4) + C(1), M * C(4) + C(1)))
    lemma("DZ/TB1fin", t1f_pre, (1, 2), t1f_post,
          Dom(m_bound=D + C(1), rlo=1, dlo=1),
          "last (1,2): {d-p} dies, {d-p-1} merges into block0; "
          "the TB1* terminal step")
    # DZ0fin: the trailing (1,1)
    dz0_pre = ((-R - C(1), D - R - C(1)), (D + C(2), M * C(4) - C(1)),
               (M * C(4) + C(1), M * C(4) + C(1)))
    dz0_post = ((-R - C(1), D - R - C(1)), (D + C(1), D + C(1)),
                (D + C(3), M * C(4) - C(2)),
                (M * C(4), M * C(4) + C(1)))
    lemma("DZ/DZ0fin", dz0_pre, (1, 1), dz0_post,
          Dom(m_bound=D + C(2), rlo=1, dlo=0),
          "q=0 final (1,1): [w+1,4m-1] -> [w+2,4m-2], {w} born, "
          "{4m} merges {4m+1}")
    # seams
    # (a) p=2: C11 post on the diagonal == TB1middeath pre at r=2
    seam("DZ/seam-q0-C11-md-r2",
         subst_state(subst_state(c11_post, 1, C(2)), 0,
                     C(4) * D + C(3)),
         subst_state(md_pre, 1, C(2)))
    # (b) p>=3: C12mid post at s=r-2 on the diagonal == md pre
    seam("DZ/seam-q0-mid-md",
         subst_state(subst_state(mid_post, 3, R - C(2)), 0, MSMD),
         md_pre)
    # (c) TB1middeath post == TB1fin pre (m := diag)
    seam("DZ/seam-q0-md-TB1fin",
         subst_state(t1f_pre, 0, MSMD), md_post)
    # (d) p=1: C11d post == TB1fin pre at r=1, m := 3d+2
    seam("DZ/seam-q0-C11d-TB1fin",
         subst_state(subst_state(t1f_pre, 1, C(1)), 0, MS3),
         c11d_post)
    # (e) TB1fin post == DZ0fin pre (identical polynomial forms)
    seam("DZ/seam-q0-TB1fin-DZ0fin", t1f_post, dz0_pre)
    # (f) DZ0fin post == dz q=0 terminal on the diagonal
    MS0 = S * (R + C(2)) - C(1)
    tgt0 = ((-R - C(1), S - R - C(2)), (S, S),
            (S + C(2), MS0 * C(4) - C(2)),
            (MS0 * C(4), MS0 * C(4) + C(1)))
    seam("DZ/seam-q0-terminal",
         subst_state(subst_state(dz0_post, 2, S - C(1)), 0, MS0), tgt0)
    return dz0_pre, dz0_post, tgt0


# ======================================================================
# T5: w=1 slice of q=0 (S2death, S2fin)
# ======================================================================

def t5_w1(s0_post, smid_post, dz0_pre, dz0_post):
    log("T5 w=1 q=0 slice: S2death / S2fin (TB1* w=2 lemmas) + 5 seams")
    s2d_pre = ((-(M - C(2)), -(M - C(2))), (C(1), C(1)),
               (C(3), M * C(4)))
    s2d_post = ((-(M - C(1)), -(M - C(1))), (C(2), M * C(4)))
    lemma("DZ/S2death", s2d_pre, (0, 1), s2d_post,
          Dom(m_bound=C(3)),
          "w=1 seed step s=p-2: both left blocks die, {2} "
          "merges right (m = p+1 >= 3)")
    s2f_pre = ((-R, -R), (C(2), M * C(4)))
    s2f_post = ((-R - C(1), -R - C(1)), (C(2), M * C(4) - C(1)),
                (M * C(4) + C(1), M * C(4) + C(1)))
    lemma("DZ/S2fin", s2f_pre, (0, 1), s2f_post,
          Dom(m_bound=C(1), rlo=1),
          "w=1 last seed step s=p-1: block0 dies, top trimmed, "
          "{4m+1} born")
    # (a) Smid post at s := m-4 == S2death pre (p >= 3 chain)
    seam("DZ/seam-w1-Smid-S2d",
         subst_state(smid_post, 3, M - C(4)), s2d_pre)
    # (b) p=2 constant slice: S0 post at m=3 == S2death pre at m=3
    seam("DZ/seam-w1-p2-S0-S2d",
         subst_state(s2d_pre, 0, C(3)), subst_state(s0_post, 0, C(3)))
    # (c) S2death post == S2fin pre at r := m-1 (p = m-1)
    seam("DZ/seam-w1-S2d-S2f",
         subst_state(s2f_pre, 1, M - C(1)), s2d_post)
    # (d) p=1 constant slice: S0deg post == S2fin pre at r=1, m=2
    seam("DZ/seam-w1-p1-seed",
         subst_state(subst_state(s2f_pre, 1, C(1)), 0, C(2)),
         ((C(-1), C(-1)), (C(2), C(8))))
    # (e) S2fin post == DZ0fin pre at d=0
    seam("DZ/seam-w1-S2f-DZ0fin",
         subst_state(dz0_pre, 2, C(0)), s2f_post)
    # (f) DZ0fin post at d=0, m := r+1 == dz q=0 state at w=1
    tgt0w1 = ((-R - C(1), -R - C(1)), (C(1), C(1)),
              (C(3), (R + C(1)) * C(4) - C(2)),
              ((R + C(1)) * C(4), (R + C(1)) * C(4) + C(1)))
    seam("DZ/seam-w1-terminal",
         subst_state(subst_state(dz0_post, 2, C(0)), 0, R + C(1)),
         tgt0w1)
    return tgt0w1


# ======================================================================
# T6: global implications (diagonal => per-step domains)
# ======================================================================

def t6_domains():
    log("T6 domain implications: corner-substitution nonneg checks")
    # ---- slots for the q-diagonals: (0)=w, (1)=p ----
    W, P = Mv(), Rv()
    MS1 = W * (P + C(2)) + C(2)          # q=1 diagonal
    MS0 = W * (P + C(2)) - C(1)          # q=0 diagonal
    # --- q=1 (w >= 1, p >= 1) ---
    nn("DZ/T6/q1/S0", MS1 - C(3), {0: 1, 1: 1})
    nn("DZ/T6/q1/Smid", MS1 - (P - C(1)) - C(4), {0: 1, 1: 1})
    nn("DZ/T6/q1/C11",
       MS1 - ((P + C(1)) * (W - C(2)) + P + (W - C(1)) + C(4)),
       {0: 1, 1: 1})
    nn("DZ/T6/q1/C12mid",
       MS1 - ((P + C(1)) * (W - C(2)) + P + (P - C(1))
              + (W - C(1)) + C(4)),
       {0: 1, 1: 1})
    nn("DZ/T6/q1/C12end",
       MS1 - ((W - C(1)) * (P + C(1)) + P + (W - C(1)) + C(3)),
       {0: 1, 1: 1})
    # DZfin diag identity: MS1 == w(p+2)+2 (exact)
    nn("DZ/T6/q1/DZfin-diag",
       MS1 - (W * (P + C(2)) + C(2)), {0: 1, 1: 1})
    # --- q=0, w >= 2 ---
    nn("DZ/T6/q0/S0", MS0 - C(3), {0: 2, 1: 1})
    nn("DZ/T6/q0/Smid", MS0 - (P - C(1)) - C(4), {0: 2, 1: 1})
    # regular cycles worst d = w-2 (all p >= 1)
    nn("DZ/T6/q0/C11-reg",
       MS0 - ((P + C(1)) * (W - C(3)) + P + (W - C(2)) + C(4)),
       {0: 2, 1: 1})
    nn("DZ/T6/q0/C12mid-reg",
       MS0 - ((P + C(1)) * (W - C(3)) + P + (P - C(1))
              + (W - C(2)) + C(4)),
       {0: 2, 1: 1})
    nn("DZ/T6/q0/C12end-reg",
       MS0 - ((W - C(2)) * (P + C(1)) + P + (W - C(2)) + C(3)),
       {0: 2, 1: 1})
    # last cycle d = w-1 (p >= 2)
    nn("DZ/T6/q0/C11-last",
       MS0 - ((P + C(1)) * (W - C(2)) + P + (W - C(1)) + C(4)),
       {0: 2, 1: 2})
    nn("DZ/T6/q0/C12mid-last",
       MS0 - ((P + C(1)) * (W - C(2)) + P + (P - C(2))
              + (W - C(1)) + C(4)),
       {0: 2, 1: 3})
    # TB1middeath diag identity: MS0 == (w-1)p+2(w-1)+p+1
    nn("DZ/T6/q0/TB1middeath-diag",
       MS0 - ((W - C(1)) * P + C(2) * (W - C(1)) + P + C(1)),
       {0: 2, 1: 2})
    # C11d diag identity at p=1: 3w-1 == 3(w-1)+2
    nn("DZ/T6/q0/C11d-diag",
       (W * C(3) - C(1)) - (C(3) * (W - C(1)) + C(2)), {0: 2})
    # TB1fin dom m >= d+1 at d = w-1
    nn("DZ/T6/q0/TB1fin", MS0 - (W - C(1)) - C(1), {0: 2, 1: 1})
    # DZ0fin dom m >= d+2 at d = w-1
    nn("DZ/T6/q0/DZ0fin", MS0 - (W - C(1)) - C(2), {0: 2, 1: 1})
    # --- q=0, w=1 slice: m = p+1;  slot (1) = p ---
    Pm = Rv()
    nn("DZ/T6/w1/S0", Pm - C(2), {1: 2})            # p >= 2 => m >= 3
    nn("DZ/T6/w1/Smid",
       (Pm + C(1)) - (Pm - C(3)) - C(4), {1: 3})    # tight at s=p-3
    nn("DZ/T6/w1/S2death", Pm - C(2), {1: 2})       # p >= 2 => m >= 3
    nn("DZ/T6/w1/S2fin-m", (Pm + C(1)) - C(1), {1: 1})
    nn("DZ/T6/w1/S2fin-r", Pm - C(1), {1: 1})       # r = m-1 = p >= 1
    nn("DZ/T6/w1/DZ0fin", (Pm + C(1)) - C(2), {1: 1})  # m >= 2 at d=0
    return None


# ======================================================================
# T7: inc identities
# ======================================================================

def t7_inc():
    log("T7 inc identities (closed form == norm(state) - norm(W))")
    res = {}
    # ---- q=1: slots (0)=w, (1)=p; m := w(p+2)+2 ----
    W, P = Mv(), Rv()
    m1 = W * (P + C(2)) + C(2)
    norm1 = (G3(W - P - C(2)) - G3(-P - C(2))) \
        + mpow(W - C(1), 2) \
        + (G3(m1 * C(4)) - G3(W + C(1)))
    normW1 = G3(m1 - C(1)) + G3(m1 * C(4)) - G3(m1)
    inc1 = norm1 - normW1
    closed1 = (G3(W - P - C(2)) - G3(-P - C(2))
               + mpow(W - C(1), 2) - G3(W + C(1))
               - G3(m1 - C(1)) + G3(m1))
    if not (inc1 == closed1):
        raise AssertionError("FAIL DZ/T7/q1: inc != closed form")
    ok("DZ/T7/q1: inc identity (G3 form)")
    res["q1"] = inc1
    # ---- q=0, w >= 2: m := w(p+2)-1 ----
    m0 = W * (P + C(2)) - C(1)
    norm0 = (G3(W - P - C(2)) - G3(-P - C(2))) \
        + mpow(W, 2) \
        + (G3(m0 * C(4) - C(2)) - G3(W + C(1))) \
        + (G3(m0 * C(4) + C(1)) - G3(m0 * C(4) - C(1)))
    normW0 = G3(m0 - C(1)) + G3(m0 * C(4)) - G3(m0)
    inc0 = norm0 - normW0
    closed0 = (G3(W - P - C(2)) - G3(-P - C(2)) + mpow(W, 2)
               - G3(W + C(1)) + G3(m0 * C(4) - C(2))
               + G3(m0 * C(4) + C(1)) - G3(m0 * C(4) - C(1))
               - G3(m0 - C(1)) - G3(m0 * C(4)) + G3(m0))
    if not (inc0 == closed0):
        raise AssertionError("FAIL DZ/T7/q0: inc != closed form")
    ok("DZ/T7/q0: inc identity (G3 form)")
    res["q0"] = inc0
    # ---- q=0, w=1: m := p+1;  slots (0)=m, (1)=p ----
    Mm, Pm = Mv(), Rv()
    norm0w1 = (G3(-Pm - C(1)) - G3(-Pm - C(2))) \
        + C(1) \
        + (G3(Mm * C(4) - C(2)) - G3(C(2))) \
        + (G3(Mm * C(4) + C(1)) - G3(Mm * C(4) - C(1)))
    normWw1 = G3(Mm - C(1)) + G3(Mm * C(4)) - G3(Mm)
    inc0w1 = norm0w1 - normWw1
    # w=1 slice of the q=0 closed form: w := 1 (then m = p+1)
    slice01 = subst(inc0, 0, C(1))            # w := 1; pure in p
    w1diag = subst(inc0w1, 0, Pm + C(1))      # m := p+1; pure in p
    if not (slice01 == w1diag):
        raise AssertionError("FAIL DZ/T7/q0w1: slice identity")
    ok("DZ/T7/q0w1: w=1 form == w>=2 closed form at m=p+1")
    res["q0w1"] = inc0w1
    # expanded coefficient dumps (deterministic)
    for key in ("q1", "q0", "q0w1"):
        terms = sorted(res[key].c.items())
        note("DZ/T7/%s expanded: %s" % (key, terms))
    # T10: agreement with the PUBLISHED closed forms (K2327 q=1,
    # K2328 q=0), as polynomial identities on the diagonals:
    #   q=1:  inc = m^2 + G3(w-p-2) - G3(-p-2) + (w-1)^2
    #             - G3(w+1)
    #   q=0:  inc = G3(w-p-2) - G3(-p-2) + w^2 - G3(w+1)
    #             + 16m + m^2
    pub1 = (mpow(m1, 2) + G3(W - P - C(2)) - G3(-P - C(2))
            + mpow(W - C(1), 2) - G3(W + C(1)))
    if not (inc1 == pub1):
        raise AssertionError("FAIL DZ/T10/q1: != K2327 published form")
    ok("DZ/T10/q1: inc == K2327 (DZ1) published closed form")
    pub0 = (G3(W - P - C(2)) - G3(-P - C(2)) + mpow(W, 2)
            - G3(W + C(1)) + m0 * C(16) + mpow(m0, 2))
    if not (inc0 == pub0):
        raise AssertionError("FAIL DZ/T10/q0: != K2328 published form")
    ok("DZ/T10/q0: inc == K2328 (DZ0) published closed form")
    return res


# ======================================================================
# T8: concrete replay + inc cross-check
# ======================================================================

def replay(m, path):
    st = W_blocks(m)
    inc = 0
    for (i, j) in path:
        if i >= len(st) or j >= len(st):
            return None, None
        x, y = st[i][0], st[j][1]
        st = sym_apply(st, i, j)
        if st is None or not valid_state(st):
            return None, None
        inc += 2 * (y - x) + 2
    return st, inc


def t8_replay(res):
    log("T8 concrete replay: wide grid + large points, both q")
    bad = 0
    n = 0
    inc1, inc0, inc0w1 = res["q1"], res["q0"], res["q0w1"]
    pts = []
    for w in range(1, 21):
        for p in range(1, 16):
            for q in (0, 1):
                if dz_m2(w, p, q) <= 300:
                    pts.append((w, p, q))
    for (w, p, q) in [(30, 10, 0), (30, 10, 1), (40, 8, 0), (40, 8, 1),
                      (50, 6, 0), (50, 6, 1), (25, 20, 0), (25, 20, 1),
                      (10, 50, 0), (10, 50, 1)]:
        pts.append((w, p, q))
    for (w, p, q) in pts:
        m = dz_m2(w, p, q)
        n += 1
        if m != dz_m(w, p, q):
            raise AssertionError("FAIL T8: dz_m mismatch at %s"
                                 % ((w, p, q),))
        tgt = dz_state2(m, w, p, q)
        if tgt != dz_state(m, w, p, q):
            raise AssertionError("FAIL T8: dz_state mismatch at %s"
                                 % ((w, p, q),))
        st, inc = replay(m, dz_grammar(w, p))
        if st is None or st != tgt:
            bad += 1
            log("  BAD replay (%d,%d,%d) m=%d" % (w, p, q, m))
            continue
        if q == 1:
            cf = ev(inc1, (w, p, 0, 0))
        elif w == 1:
            cf = ev(inc0w1, (m, p, 0, 0))
        else:
            cf = ev(inc0, (w, p, 0, 0))
        if inc != cf or inc != inc_of(tgt, m):
            bad += 1
            log("  BAD inc (%d,%d,%d): got %d cf %d normdiff %d"
                % (w, p, q, inc, cf, inc_of(tgt, m)))
    log("  points=%d bad=%d" % (n, bad))
    if bad:
        raise AssertionError("FAIL T8: %d bad" % bad)
    ok("DZ/T8: replay grid (%d points, 0 bad)" % n)
    return n


# ======================================================================
# T9: census biconditional (m <= 110)
# ======================================================================

def t9_census(res):
    log("T9 census biconditional, m <= 110, cap 20m, both q")
    fails = 0
    n = 0
    vis = 0
    inc1, inc0, inc0w1 = res["q1"], res["q0"], res["q0w1"]
    for w in range(1, 111):
        for p in range(1, 111):
            for q in (0, 1):
                m = dz_m2(w, p, q)
                if m > MHI:
                    continue
                st = dz_state2(m, w, p, q)
                if not valid_state(st):
                    continue
                n += 1
                inc = inc_of(st, m)
                incens = st in census(m)
                if incens:
                    vis += 1
                if incens != (inc <= CAPMUL * m):
                    fails += 1
                    log("  FAIL bic (%d,%d,%d) m=%d inc=%d in=%s"
                        % (w, p, q, m, inc, incens))
                if q == 1:
                    cf = ev(inc1, (w, p, 0, 0))
                elif w == 1:
                    cf = ev(inc0w1, (m, p, 0, 0))
                else:
                    cf = ev(inc0, (w, p, 0, 0))
                if cf != inc:
                    fails += 1
                    log("  FAIL cf (%d,%d,%d): inc=%d cf=%d"
                        % (w, p, q, inc, cf))
    log("  members=%d visible=%d failures=%d" % (n, vis, fails))
    if fails:
        raise AssertionError("FAIL T9: %d failures" % fails)
    ok("DZ/T9: census biconditional (%d members, visible %d, "
       "0 failures)" % (n, vis))
    return n, vis


# ======================================================================
# main
# ======================================================================

def main():
    s0_post, smid_pre, smid_post, seed_p = t1_seed()
    c11_pre, c11_post, mid_pre, mid_post, c12e_post = t2_cycle()
    t3_q1(c11_pre, seed_p)
    dz0_pre, dz0_post, tgt0 = t4_q0(c11_post, mid_post)
    t5_w1(s0_post, smid_post, dz0_pre, dz0_post)
    t6_domains()
    res = t7_inc()
    n8 = t8_replay(res)
    n9, vis9 = t9_census(res)
    print("DZREPROOF_OK checks=%d" % CHECKS[0])
    out = {
        "kit": "s0-l3-dz-universal-independent-reproof-1120z-20261214",
        "checks": CHECKS[0],
        "log": LOG,
        "replay_points": n8,
        "census_members": n9,
        "census_visible": vis9,
    }
    with open(os.path.join(KIT, "..", "output", "dzproof-log.json"),
              "w") as f:
        json.dump(out, f, indent=1, sort_keys=True)
        f.write("\n")


if __name__ == "__main__":
    main()
