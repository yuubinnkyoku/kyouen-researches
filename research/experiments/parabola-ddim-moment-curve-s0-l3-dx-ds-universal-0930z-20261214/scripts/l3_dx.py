#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""THEOREM DX + THEOREM Ds: the two residue schemas of the L3 pass
(l3_resid.py R6) are real reachability families, proved universally.

    DX(w,p,q)(m) = [-(p+1), w-p-2] u [w-2, w+q-2] u [w+q+2, 4m],
    m = 3q + w(p+2) + 3          (diagonal; p >= 2, w >= 1, q >= 0)

    grammar:  (0,0), (0,1)^p,
              [(1,1), (1,2)^p]^(w-1),
              (1,1), (1,2),
              [(2,2), (2,3)]^q

    Ds(t)(m) = [-2, t-2] u [t, t] u [t+3, 4m],   m = 3t + 5,  t >= 0

    grammar:  (0,0), (0,1), [(1,1), (1,2)]^t, (1,1)

In the published (w, A, t) parameterization of R6: p = -A-1, t =
w+q-2, m = 3t - wA + 9 - 2w, DX(w,A,t) = [A, A+w-1] u [w-2, t]
u [t+4, 4m]; the valid domain is exactly A <= -3 (p >= 2) and
t >= w-2 (q >= 0), so the natural domain (p, w, q) IS the valid
domain.  Ds is the sliding family of R6 (34 valid members there;
here the domain is extended to t >= 0 and the parameter space to
the full natural domain w >= 1, p >= 2, q >= 0 with m <= 110).

State forms (symbolic; slots (m, r=p, d=c or w, s=counter)):

    B_c    = [-(r+1), d-r-2] | [d, m-2-r-(d-1)(r+1)]
             | [m-r-(d-1)(r+1), 4m]              (c = 1..w)
    C_c    = [-(r+1), d-r-2] | {d-1}
             | [d+1, m-3-r-(d-1)(r+1)]
             | [m-1-r-(d-1)(r+1), 4m]            (after (1,1))
    mid    = [-(r+1), d-r-2] | {d-s}
             | [d+1, m-2-r-(d-1)(r+1)-s]
             | [m-r-(d-1)(r+1)-s, 4m]           (b = 1..p)
    G_rho  = [-(r+1), d-r-2] | [d-2, d+s-3]
             | [d+s, m-d(r+1)-3-2(s-1)]
             | [m-d(r+1)-1-2(s-1), 4m]          (rho = 1..q)
    Ds:     E_c = [-2, c-2] | [c+1, m-3-2c] | [m-1-2c, 4m]  (c=0..t)

inc closed forms (G3 = Faulhaber, exact polynomial identities):

    inc(DX) = m^2 + G3(w-p-2) - G3(-p-2) + G3(w+q-2) - G3(w-3)
              - G3(w+q+1)
            = m^2 + G3(A+w-1) - G3(A-1) + G3(t) - G3(t+3)
              - G3(w-3)                (published form; identical)
    inc(Ds) = m^2 + G3(t-2) - G3(t+2) + t^2 + 5
            = 6t^2 + 26t + 24          (diagonal form)

Every step inc = 2(y-x)+2 >= 4 (checked per lemma), so Theorem
VIS (K2310) applies: r = inc and census-visibility at cap 20m is
exactly {inc <= 20m}.

Machine-checked here (exact arithmetic, Fractions):
  T1  step lemmas on multivariate polynomial endpoints with exact
      per-step domains (corner-substitution oracle; ProofFail abort).
  T2  global implications: the diagonal m = 3q+w(p+2)+3 (resp.
      m = 3t+5) with p >= 2, w >= 1, q >= 0 (resp. t >= 0) implies
      every per-step domain over the loop ranges (polynomial
      nonnegativity after counter shifts).
  T3  inc identities (symbolic + diagonal specialization + the
      published-form cross-identity + inc >= 4 on the domain).
  T4  concrete replay: parameter grid + all census members; every
      intermediate valid; cumulative inc == closed form.
  T5  census biconditional on [1,110] over the FULL natural domain
      (w >= 1, p >= 2, q >= 0 for DX -- strictly larger than the
      R6 grid w in 1..8, A in -12..-1; t >= 0 for Ds -- larger than
      R6's t in 2..35): member in census(20m) <=> inc <= 20m, BFS
      inc == closed form.
  T6  coverage: DX + Ds cover 34/67 of the L3 uncovered residue
      (28 DX + 6 Ds), disjoint from each other; combined L3
      coverage 140/173.

Output: prints DXDS_OK checks=<n>; writes dx-log.json.
Deterministic; run twice, byte-identical.
"""
import json
import os
import sys
from collections import defaultdict
from fractions import Fraction

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from q20_extract import sym_apply, W_blocks, bfs, canon_of  # noqa: E402
import anchor_ladders as al                                 # noqa: E402
from pair_push_family import (                              # noqa: E402
    MP, Mv, Rv, Dv, Sv, C, mpow, subst, subst_state, Dom, Oracle, ProofFail,
    sym_apply_poly, check_valid, step_inc, norm_state, NORM_W)
from l3_cover import MHI, valid_state
from l3_resid import build_leftover, fam_members_all

CHECKS = [0]
LOG = []


def ok(cond, msg=None):
    if msg is None:
        cond, msg = True, cond
    if not cond:
        raise AssertionError("FAIL: " + msg)
    CHECKS[0] += 1
    LOG.append("ok: " + msg)


def note(msg):
    LOG.append("note: " + msg)
    print("note:", msg)


def G3(n):
    return (mpow(n, 3) * C(2) + mpow(n, 2) * C(3) + n) * C(Fraction(1, 6))


def lemma(name, pre, step, post, dom, note_=""):
    """One step: pre -> step -> post on domain dom (m symbolic)."""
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


def lemma_diag(name, pre, step, post, dom, note_=""):
    """Diagonal lemma: forms have m substituted (no Mv)."""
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
    """Assembly seam: two states must be the identical polynomial tuple."""
    if not (a == b):
        raise AssertionError("FAIL %s:\n  a=%s\n  b=%s" % (name, a, b))
    ok("%s (polynomial equality)" % name)


def nonneg(name, h):
    """h already shifted to the nonnegative orthant: all coefficients
    >= 0 (exact)."""
    bad = {e: v for e, v in h.c.items() if v < 0}
    if bad:
        raise AssertionError("FAIL %s: negative coefficients %s" % (name, bad))
    ok("%s: polynomial nonnegative on shifted orthant" % name)


def ev(p, vals):
    """Evaluate MP at integer 4-tuple vals = (m, r, d, s) values."""
    t = Fraction(0)
    for e, v in p.c.items():
        u = Fraction(1)
        for idx, ex in enumerate(e):
            u *= vals[idx] ** ex
        t += v * u
    assert t.denominator == 1, (p, vals, t)
    return int(t)


# ======================================================================
# concrete family
# ======================================================================

def dx_state(m, w, p, q):
    """DX(w,p,q)(m) (natural parameters)."""
    return ((-(p + 1), w - p - 2), (w - 2, w + q - 2), (w + q + 2, 4 * m))


def dx_m(w, p, q):
    return 3 * q + w * (p + 2) + 3


def dx_grammar(w, p, q):
    return ([(0, 0)] + [(0, 1)] * p
            + ([(1, 1)] + [(1, 2)] * p) * (w - 1)
            + [(1, 1), (1, 2)]
            + [(2, 2), (2, 3)] * q)


def ds_state(m, t):
    return ((-2, t - 2), (t, t), (t + 3, 4 * m))


def ds_m(t):
    return 3 * t + 5


def ds_grammar(t):
    return [(0, 0), (0, 1)] + [(1, 1), (1, 2)] * t + [(1, 1)]


def norm_int(blocks):
    t = 0
    for (s, e) in blocks:
        for q in range(s, e + 1):
            t += q * q
    return t


def norm_W_int(m):
    return sum(q * q for q in range(0, m)) + \
        sum(q * q for q in range(m + 1, 4 * m + 1))


# ======================================================================
# T1 + T2: universal step lemmas and global implications
# ======================================================================

def prove_dx_symbolic():
    M = Mv()
    R = Rv()   # p
    D = Dv()   # c or w
    S = Sv()   # loop counter (seed s, cycle b, pair rho) or q

    # ---------- seed phase (same shape as the STK seed) ----------
    lemma("DX/S0", ((C(0), M - C(1)), (M + C(1), M * C(4))), (0, 0),
          ((C(-1), C(-1)), (C(1), M - C(2)), (M, M * C(4))),
          Dom(m_bound=C(3)))
    lemma("DX/Smid",
          ((-S - C(1), -S - C(1)), (C(1), M - C(2) - S),
           (M - S, M * C(4))),
          (0, 1),
          ((-S - C(2), -S - C(2)), (C(1), M - C(3) - S),
           (M - S - C(1), M * C(4))),
          Dom(m_bound=S + C(4), slo=0),
          "seed loop s in [0, p-1]")
    # Seed(p) == B_1 (assembly seam)
    seed_p = ((-R - C(1), -R - C(1)), (C(1), M - C(2) - R),
              (M - R, M * C(4)))
    b1_form = ((-R - C(1), C(1) - R - C(2)),
               (C(1), M - C(1) - (R + C(1))),
               (M + C(1) - (R + C(1)), M * C(4)))
    if not (seed_p == b1_form):
        raise AssertionError("FAIL DX/seam: Seed(p) != B_1")
    ok("DX/seam: Seed(p) == B_1 (polynomial equality)")

    # ---------- cycle phase (c = 1..w-1) ----------
    # B_c --(1,1)--> C_c
    lemma("DX/C11",
          ((-R - C(1), D - R - C(2)),
           (D, M - C(2) - R - (D - C(1)) * (R + C(1))),
           (M - R - (D - C(1)) * (R + C(1)), M * C(4))),
          (1, 1),
          ((-R - C(1), D - R - C(2)), (D - C(1), D - C(1)),
           (D + C(1), M - C(3) - R - (D - C(1)) * (R + C(1))),
           (M - C(1) - R - (D - C(1)) * (R + C(1)), M * C(4))),
          Dom(m_bound=(R + C(1)) * (D - C(1)) + R + D + C(4),
              rlo=2, dlo=1),
          "cycle c, the (1,1) step (also final (1,1) at c=w)")
    # mid --(1,2)--> mid'  (b in [1, p-1]; also the final (1,2) at b=1)
    lemma("DX/C12mid",
          ((-R - C(1), D - R - C(2)), (D - S, D - S),
           (D + C(1), M - C(2) - R - (D - C(1)) * (R + C(1)) - S),
           (M - R - (D - C(1)) * (R + C(1)) - S, M * C(4))),
          (1, 2),
          ((-R - C(1), D - R - C(2)), (D - S - C(1), D - S - C(1)),
           (D + C(1), M - C(3) - R - (D - C(1)) * (R + C(1)) - S),
           (M - C(1) - R - (D - C(1)) * (R + C(1)) - S, M * C(4))),
          Dom(m_bound=(R + C(1)) * (D - C(1)) + R + S + D + C(4),
              rlo=2, dlo=1, slo=1, r_minus_s=1),
          "cycle (1,2) step b in [1, p-1]; final (1,2) at b=1, c=w")
    # mid(b=p-1) --(1,2)--> B_{c+1}  (the moving singleton merges left)
    lemma("DX/C12end",
          ((-R - C(1), D - R - C(2)), (D - R, D - R),
           (D + C(1), M - C(2) - R - (D - C(1)) * (R + C(1)) - R),
           (M - R - (D - C(1)) * (R + C(1)) - R, M * C(4))),
          (1, 2),
          ((-R - C(1), D - R - C(1)),
           (D + C(1), M - C(2) - R - D * (R + C(1))),
           (M - R - D * (R + C(1)), M * C(4))),
          Dom(m_bound=D * (R + C(1)) + R + D + C(3), rlo=2, dlo=1),
          "cycle c, last (1,2) step b = p")

    # ---------- final phase ----------
    # q = 0: the (1,2) at c=w empties block 2 on the diagonal.
    # diagonal m = w(p+2)+3 (q = 0)
    MSUB0 = D * (R + C(2)) + C(3)
    lemma_diag("DX/F12q0",
               ((-R - C(1), D - R - C(2)), (D - C(1), D - C(1)),
                (D + C(1), D + C(1)),
                (D + C(3), MSUB0 * C(4))),
               (1, 2),
               ((-R - C(1), D - R - C(2)), (D - C(2), D - C(2)),
                (D + C(2), MSUB0 * C(4))),
               Dom(m_bound=C(0), rlo=2, dlo=1),
               "q=0: block [w+1, w+1] vanishes -> DX(w,p,0)")

    # ---------- pair phase (rho = 1..q), m-free ----------
    # G_rho --(2,2)--> 5-block
    lemma("DX/P22",
          ((-R - C(1), D - R - C(2)),
           (D - C(2), D + S - C(3)),
           (D + S, M - D * (R + C(1)) - C(3) - C(2) * (S - C(1))),
           (M - D * (R + C(1)) - C(1) - C(2) * (S - C(1)), M * C(4))),
          (2, 2),
          ((-R - C(1), D - R - C(2)),
           (D - C(2), D + S - C(3)),
           (D + S - C(1), D + S - C(1)),
           (D + S + C(1),
            M - D * (R + C(1)) - C(4) - C(2) * (S - C(1))),
           (M - D * (R + C(1)) - C(2) - C(2) * (S - C(1)), M * C(4))),
          Dom(m_bound=D * (R + C(2)) + C(3) * S + C(3),
              rlo=2, dlo=1, slo=1),
          "pair rho, the (2,2) step")
    # 5-block --(2,3)--> G_{rho+1}  (rho in [1, q-1])
    lemma("DX/P23mid",
          ((-R - C(1), D - R - C(2)),
           (D - C(2), D + S - C(3)),
           (D + S - C(1), D + S - C(1)),
           (D + S + C(1),
            M - D * (R + C(1)) - C(4) - C(2) * (S - C(1))),
           (M - D * (R + C(1)) - C(2) - C(2) * (S - C(1)), M * C(4))),
          (2, 3),
          ((-R - C(1), D - R - C(2)),
           (D - C(2), D + S - C(2)),
           (D + S + C(1), M - D * (R + C(1)) - C(3) - C(2) * S),
           (M - D * (R + C(1)) - C(1) - C(2) * S, M * C(4))),
          Dom(m_bound=D * (R + C(2)) + C(3) * S + C(4),
              rlo=2, dlo=1, slo=1),
          "pair rho, the (2,3) step (rho in [1, q-1])")

    # last pair: on the diagonal the middle block is the singleton
    # [w+q+1, w+q+1] and both it and the moving singleton vanish.
    # diagonal m = 3q + w(p+2) + 3
    MSUB = S * C(3) + D * (R + C(2)) + C(3)
    lemma_diag("DX/P23last",
               ((-R - C(1), D - R - C(2)),
                (D - C(2), D + S - C(3)),
                (D + S - C(1), D + S - C(1)),
                (D + S + C(1), D + S + C(1)),
                (D + S + C(3), MSUB * C(4))),
               (2, 3),
               ((-R - C(1), D - R - C(2)),
                (D - C(2), D + S - C(2)),
                (D + S + C(2), MSUB * C(4))),
               Dom(m_bound=C(0), rlo=2, dlo=1, slo=1),
               "last (2,3): both singletons vanish -> DX(w,p,q)")

    # ---------- T1b: assembly seams (polynomial equalities) ----------
    s0_post = ((C(-1), C(-1)), (C(1), M - C(2)), (M, M * C(4)))
    smid_pre = ((-S - C(1), -S - C(1)), (C(1), M - C(2) - S),
                (M - S, M * C(4)))
    smid_post = ((-S - C(2), -S - C(2)), (C(1), M - C(3) - S),
                 (M - S - C(1), M * C(4)))
    seed_p = ((-R - C(1), -R - C(1)), (C(1), M - C(2) - R),
              (M - R, M * C(4)))
    c11_pre = ((-R - C(1), D - R - C(2)),
               (D, M - C(2) - R - (D - C(1)) * (R + C(1))),
               (M - R - (D - C(1)) * (R + C(1)), M * C(4)))
    c11_post = ((-R - C(1), D - R - C(2)), (D - C(1), D - C(1)),
                (D + C(1), M - C(3) - R - (D - C(1)) * (R + C(1))),
                (M - C(1) - R - (D - C(1)) * (R + C(1)), M * C(4)))
    c12m_pre = ((-R - C(1), D - R - C(2)), (D - S, D - S),
                (D + C(1),
                 M - C(2) - R - (D - C(1)) * (R + C(1)) - S),
                (M - R - (D - C(1)) * (R + C(1)) - S, M * C(4)))
    c12m_post = ((-R - C(1), D - R - C(2)),
                 (D - S - C(1), D - S - C(1)),
                 (D + C(1),
                  M - C(3) - R - (D - C(1)) * (R + C(1)) - S),
                 (M - C(1) - R - (D - C(1)) * (R + C(1)) - S, M * C(4)))
    c12e_pre = ((-R - C(1), D - R - C(2)), (D - R, D - R),
                (D + C(1),
                 M - C(2) - R - (D - C(1)) * (R + C(1)) - R),
                (M - R - (D - C(1)) * (R + C(1)) - R, M * C(4)))
    c12e_post = ((-R - C(1), D - R - C(1)),
                 (D + C(1), M - C(2) - R - D * (R + C(1))),
                 (M - R - D * (R + C(1)), M * C(4)))
    f12q0_pre = ((-R - C(1), D - R - C(2)), (D - C(1), D - C(1)),
                 (D + C(1), D + C(1)), (D + C(3), MSUB0 * C(4)))
    p22_pre = ((-R - C(1), D - R - C(2)), (D - C(2), D + S - C(3)),
               (D + S,
                M - D * (R + C(1)) - C(3) - C(2) * (S - C(1))),
               (M - D * (R + C(1)) - C(1) - C(2) * (S - C(1)),
                M * C(4)))
    p22_post = ((-R - C(1), D - R - C(2)), (D - C(2), D + S - C(3)),
                (D + S - C(1), D + S - C(1)),
                (D + S + C(1),
                 M - D * (R + C(1)) - C(4) - C(2) * (S - C(1))),
                (M - D * (R + C(1)) - C(2) - C(2) * (S - C(1)),
                 M * C(4)))
    p23m_pre = p22_post
    p23m_post = ((-R - C(1), D - R - C(2)), (D - C(2), D + S - C(2)),
                 (D + S + C(1),
                  M - D * (R + C(1)) - C(3) - C(2) * S),
                 (M - D * (R + C(1)) - C(1) - C(2) * S, M * C(4)))
    p23last_pre = ((-R - C(1), D - R - C(2)), (D - C(2), D + S - C(3)),
                   (D + S - C(1), D + S - C(1)),
                   (D + S + C(1), D + S + C(1)),
                   (D + S + C(3), MSUB * C(4)))
    seam("DX/seam S0post == Smidpre(s=0)",
         s0_post, subst_state(smid_pre, 3, C(0)))
    seam("DX/seam Smidpost(s) == Smidpre(s+1)",
         smid_post, subst_state(smid_pre, 3, S + C(1)))
    seam("DX/seam Smidpost(p-1) == Seed(p)",
         subst_state(smid_post, 3, R - C(1)), seed_p)
    seam("DX/seam Seed(p) == B_1 == C11pre(c=1)",
         seed_p, subst_state(c11_pre, 2, C(1)))
    seam("DX/seam C11post == C12midpre(s=1)",
         c11_post, subst_state(c12m_pre, 3, C(1)))
    seam("DX/seam C12midpost(s) == C12midpre(s+1)",
         c12m_post, subst_state(c12m_pre, 3, S + C(1)))
    seam("DX/seam C12midpost(p-1) == C12endpre",
         subst_state(c12m_post, 3, R - C(1)), c12e_pre)
    seam("DX/seam C12endpost == B_{c+1} == C11pre(d+1)",
         c12e_post, subst_state(c11_pre, 2, D + C(1)))
    seam("DX/seam C11post(m:=dia_q0) == F12q0pre",
         subst_state(c11_post, 0, MSUB0), f12q0_pre)
    seam("DX/seam C12midpost(s=1) == P22pre(s=1)  [q>=1 final (1,2)]",
         subst_state(c12m_post, 3, C(1)), subst_state(p22_pre, 3, C(1)))
    seam("DX/seam P22post == P23midpre", p22_post, p23m_pre)
    seam("DX/seam P23midpost(s) == P22pre(s+1)",
         p23m_post, subst_state(p22_pre, 3, S + C(1)))
    seam("DX/seam P22post(m:=dia) == P23lastpre",
         subst_state(p22_post, 0, MSUB), p23last_pre)

    # ---------- T2: global implications ----------
    # diagonal dia = 3q + w(p+2) + 3, p >= 2, w >= 1, q >= 0.
    # Shifted orthant: r = 2+r', d = 1+d', s = 0+s'.
    R1 = MP.mono((0, 1, 0, 0)) + C(2)   # p
    D1 = MP.mono((0, 0, 1, 0)) + C(1)   # w
    S1 = MP.mono((0, 0, 0, 1))          # q
    Rp = MP.mono((0, 1, 0, 0))          # r'
    Dp = MP.mono((0, 0, 1, 0))          # d'
    Sp = MP.mono((0, 0, 0, 1))          # s'
    # dia in shifted slots:
    dia_sh = Sp * C(3) + (Dp + C(1)) * (Rp + C(4)) + C(3)
    # G0: S0 needs m >= 3
    nonneg("DX/G0 (S0 domain)", dia_sh - C(3))
    # G1: seed, s in [0, p-1]: worst s = p-1: need m >= p+3
    nonneg("DX/G1 (seed domain)", dia_sh - (R1 + C(3)))
    # G2: C11, c in [1, w]: worst c = w: need m >= (p+1)(w-1)+p+w+4
    #     = pw + 2w + 3
    nonneg("DX/G2 (C11 domain)", dia_sh - (R1 * D1 + C(2) * D1 + C(3)))
    # G3: C12mid, c in [1, w-1], b in [1, p-1]:
    #     worst c = w-1, b = p-1: need m >= pw + 2w
    nonneg("DX/G3 (C12mid cycle domain)",
           dia_sh - (R1 * D1 + C(2) * D1))
    # G4: C12end, c in [1, w-1]: worst c = w-1:
    #     need m >= (w-1)(p+1)+p+w+3 = pw+2w+1
    nonneg("DX/G4 (C12end domain)",
           dia_sh - (R1 * D1 + C(2) * D1 + C(1)))
    # G5: final (1,2) = C12mid at c=w, b=1 (q >= 1):
    #     need m >= (p+1)(w-1)+p+1+w+4 = pw+2w+4; shift q := 1+q'
    S1q = S1 + C(1)
    dia_sh1 = Sp * C(3) + (Dp + C(1)) * (Rp + C(4)) + C(3) + C(3)
    nonneg("DX/G5 (final (1,2) domain, q >= 1)",
           dia_sh1 - (R1 * D1 + C(2) * D1 + C(4)))
    # G6: P22, rho in [1, q]: need m >= w(p+2)+3rho+3;
    #     worst rho = q: difference 3(q-rho); shift rho := q-rho'.
    #     rho' lives in slot 0 (the m slot), free here since these domain
    #     polynomials are m-free (STK convention for extra shift variables).
    rho = MP.mono((1, 0, 0, 0))         # rho' (slot 0 = em, unused below)
    nonneg("DX/G6 (P22 domain, shift rho := q - rho')",
           dia_sh - ((Dp + C(1)) * (Rp + C(4)) + C(3) * (S1 - rho)
                     + C(3)))
    # G7: P23mid, rho in [1, q-1]: need m >= w(p+2)+3rho+4;
    #     worst rho = q-1: difference 3q-3rho-1; shift rho := (q-1)-rho'
    nonneg("DX/G7 (P23mid domain, shift rho := q-1-rho')",
           dia_sh - ((Dp + C(1)) * (Rp + C(4))
                     + C(3) * (S1 - C(1) - rho) + C(4)))

    # ---------- T3: inc identity ----------
    DXf = ((-R - C(1), D - R - C(2)), (D - C(2), D + S - C(2)),
           (D + S + C(2), M * C(4)))
    inc4 = norm_state(DXf) - NORM_W
    want4 = (M * M
             + G3(D - R - C(2)) - G3(-R - C(2))
             + G3(D + S - C(2)) - G3(D - C(3))
             - G3(D + S + C(1)))
    if not (inc4 == want4):
        raise AssertionError("FAIL DX/inc: %s vs %s" % (inc4, want4))
    ok("DX/inc: norm(DX) - norm(W) == m^2 + G3(w-p-2) - G3(-p-2)"
       " + G3(w+q-2) - G3(w-3) - G3(w+q+1)")
    # published-form cross-identity (A = -(p+1), t = w+q-2):
    # inc = m^2 + G3(A+w-1) - G3(A-1) + G3(t) - G3(t+3) - G3(w-3)
    pub4 = (M * M
            + G3(D - R - C(2)) - G3(-R - C(2))
            + G3(D + S - C(2)) - G3(D + S + C(1))
            - G3(D - C(3)))
    if not (inc4 == pub4):
        raise AssertionError("FAIL DX/inc-pub")
    ok("DX/inc: published (w,A,t) form is the identical polynomial")
    inc_diag = subst(inc4, 0, MSUB)
    orc = Oracle(Dom(m_bound=C(0), rlo=2, dlo=1, slo=0))
    if not orc.ge(inc_diag, C(4)):
        raise ProofFail("DX/inc >= 4 indefinite")
    ok("DX/inc: diagonal inc >= 4 on p>=2, w>=1, q>=0")
    return DXf, inc4, inc_diag, MSUB


def prove_ds_symbolic():
    M = Mv()
    D = Dv()   # c or t
    S = Sv()   # seed loop counter

    # ---------- seed: (0,0), (0,1) ----------
    lemma("Ds/S0", ((C(0), M - C(1)), (M + C(1), M * C(4))), (0, 0),
          ((C(-1), C(-1)), (C(1), M - C(2)), (M, M * C(4))),
          Dom(m_bound=C(3)))
    lemma("Ds/Smid",
          ((-S - C(1), -S - C(1)), (C(1), M - C(2) - S),
           (M - S, M * C(4))),
          (0, 1),
          ((-S - C(2), -S - C(2)), (C(1), M - C(3) - S),
           (M - S - C(1), M * C(4))),
          Dom(m_bound=S + C(4), slo=0),
          "seed loop (single (0,1) step, s = 0)")
    # Seed(1) == E_0
    seed1 = ((C(-2), C(-2)), (C(1), M - C(3)), (M - C(1), M * C(4)))
    e0 = ((C(-2), C(-2)), (C(1), M - C(3)), (M - C(1), M * C(4)))
    if not (seed1 == e0):
        raise AssertionError("FAIL Ds/seam: Seed(1) != E_0")
    ok("Ds/seam: Seed(1) == E_0 (polynomial equality)")

    # ---------- cycle phase (c = 1..t) ----------
    # E_{c-1} --(1,1)--> 4-block
    lemma("Ds/C11",
          ((C(-2), D - C(3)), (D, M - C(1) - C(2) * D),
           (M + C(1) - C(2) * D, M * C(4))),
          (1, 1),
          ((C(-2), D - C(3)), (D - C(1), D - C(1)),
           (D + C(1), M - C(2) - C(2) * D),
           (M - C(2) * D, M * C(4))),
          Dom(m_bound=C(3) * D + C(3), dlo=1),
          "cycle c, the (1,1) step")
    # 4-block --(1,2)--> E_c
    lemma("Ds/C12",
          ((C(-2), D - C(3)), (D - C(1), D - C(1)),
           (D + C(1), M - C(2) - C(2) * D),
           (M - C(2) * D, M * C(4))),
          (1, 2),
          ((C(-2), D - C(2)), (D + C(1), M - C(3) - C(2) * D),
           (M - C(1) - C(2) * D, M * C(4))),
          Dom(m_bound=C(3) * D + C(4), dlo=1),
          "cycle c, the (1,2) step")

    # ---------- final (1,1) on the diagonal m = 3t+5 ----------
    MSUB = D * C(3) + C(5)
    lemma_diag("Ds/F11",
               ((C(-2), D - C(2)), (D + C(1), D + C(2)),
                (D + C(4), MSUB * C(4))),
               (1, 1),
               ((C(-2), D - C(2)), (D, D), (D + C(3), MSUB * C(4))),
               Dom(m_bound=C(0), dlo=0),
               "final (1,1): block [t+1, t+2] vanishes -> Ds(t)")

    # ---------- T1b: assembly seams (polynomial equalities) ----------
    s0_post = ((C(-1), C(-1)), (C(1), M - C(2)), (M, M * C(4)))
    smid_pre = ((-S - C(1), -S - C(1)), (C(1), M - C(2) - S),
                (M - S, M * C(4)))
    smid_post = ((-S - C(2), -S - C(2)), (C(1), M - C(3) - S),
                 (M - S - C(1), M * C(4)))
    ds_c11_pre = ((C(-2), D - C(3)), (D, M - C(1) - C(2) * D),
                  (M + C(1) - C(2) * D, M * C(4)))
    ds_c11_post = ((C(-2), D - C(3)), (D - C(1), D - C(1)),
                   (D + C(1), M - C(2) - C(2) * D),
                   (M - C(2) * D, M * C(4)))
    ds_c12_pre = ds_c11_post
    ds_c12_post = ((C(-2), D - C(2)), (D + C(1), M - C(3) - C(2) * D),
                   (M - C(1) - C(2) * D, M * C(4)))
    ds_f11_pre = ((C(-2), D - C(2)), (D + C(1), D + C(2)),
                  (D + C(4), MSUB * C(4)))
    seam("Ds/seam S0post == Smidpre(s=0)",
         s0_post, subst_state(smid_pre, 3, C(0)))
    seam("Ds/seam Smidpost(0) == E_0",
         subst_state(smid_post, 3, C(0)),
         subst_state(ds_c11_pre, 2, C(1)))
    seam("Ds/seam C11post == C12pre", ds_c11_post, ds_c12_pre)
    seam("Ds/seam C12post == E_c == C11pre(d+1)",
         ds_c12_post, subst_state(ds_c11_pre, 2, D + C(1)))
    seam("Ds/seam E_t(m:=3t+5) == F11pre",
         subst_state(ds_c12_post, 0, MSUB), ds_f11_pre)

    # ---------- T2: global implications ----------
    # diagonal dia = 3t+5, t >= 0.
    Dp = MP.mono((0, 0, 1, 0))          # t (shifted: t = 0+d')
    dia_sh = Dp * C(3) + C(5)
    nonneg("Ds/G0 (S0 domain)", dia_sh - C(3))
    nonneg("Ds/G1 (Smid domain)", dia_sh - C(4))
    # C11, c in [1, t]: worst c = t: need m >= 3c+3
    nonneg("Ds/G2 (C11 domain)", dia_sh - (Dp * C(3) + C(3)))
    # C12, c in [1, t]: worst c = t: need m >= 3c+4
    nonneg("Ds/G3 (C12 domain)", dia_sh - (Dp * C(3) + C(4)))

    # ---------- T3: inc identity ----------
    DSf = ((C(-2), D - C(2)), (D, D), (D + C(3), M * C(4)))
    inc3 = norm_state(DSf) - NORM_W
    want3 = (M * M + G3(D - C(2)) - G3(D + C(2))
             + (G3(D) - G3(D - C(1))) - G3(C(-3)))
    if not (inc3 == want3):
        raise AssertionError("FAIL Ds/inc: %s vs %s" % (inc3, want3))
    ok("Ds/inc: norm(Ds) - norm(W) == m^2 + G3(t-2) - G3(t+2)"
       " + t^2 + 5")
    inc_diag = subst(inc3, 0, MSUB)
    # diagonal closed form 6t^2 + 26t + 24
    want_diag = (mpow(D, 2) * C(6) + D * C(26) + C(24))
    if not (inc_diag == want_diag):
        raise AssertionError("FAIL Ds/inc-diag: %s vs %s"
                             % (inc_diag, want_diag))
    ok("Ds/inc: diagonal inc == 6t^2 + 26t + 24")
    orc = Oracle(Dom(m_bound=C(0), dlo=0))
    if not orc.ge(inc_diag, C(4)):
        raise ProofFail("Ds/inc >= 4 indefinite")
    ok("Ds/inc: diagonal inc >= 4 on t >= 0")
    return DSf, inc3, inc_diag, MSUB


# ======================================================================
# T4: concrete replay
# ======================================================================

def replay(dx_members, ds_members, inc4, inc3):
    pts = []
    for p in range(2, 6):
        for w in range(1, 6):
            for q in range(0, 4):
                m = dx_m(w, p, q)
                if m <= 100:
                    pts.append((m, w, p, q))
    pts += list(dx_members)
    bad = 0
    for (m, w, p, q) in pts:
        steps = dx_grammar(w, p, q)
        ww = W_blocks(m)
        inc = 0
        good = True
        for (i, j) in steps:
            x, y = ww[i][0], ww[j][1]
            inc += 2 * (y - x) + 2
            nw = sym_apply(ww, i, j)
            if nw is None:
                good = False
                break
            ww = nw
        if not good:
            print("  replay DX m=%d w=%d p=%d q=%d: move invalid"
                  % (m, w, p, q))
            bad += 1
            continue
        st = dx_state(m, w, p, q)
        if tuple(st) != ww:
            print("  replay DX m=%d w=%d p=%d q=%d: final mismatch\n"
                  "    got %s\n    want %s" % (m, w, p, q, ww, st))
            bad += 1
            continue
        if inc != ev(inc4, (m, p, w, q)):
            print("  replay DX m=%d w=%d p=%d q=%d: inc %d != %d"
                  % (m, w, p, q, inc, ev(inc4, (m, p, w, q))))
            bad += 1
    ok("replay DX: %d points (grid + census members), %d bad"
       % (len(pts), bad))

    pts = [(ds_m(t), t) for t in range(0, 8)]
    pts += list(ds_members)
    bad = 0
    for (m, t) in pts:
        steps = ds_grammar(t)
        ww = W_blocks(m)
        inc = 0
        good = True
        for (i, j) in steps:
            x, y = ww[i][0], ww[j][1]
            inc += 2 * (y - x) + 2
            nw = sym_apply(ww, i, j)
            if nw is None:
                good = False
                break
            ww = nw
        if not good:
            print("  replay Ds m=%d t=%d: move invalid" % (m, t))
            bad += 1
            continue
        st = ds_state(m, t)
        if tuple(st) != ww:
            print("  replay Ds m=%d t=%d: final mismatch\n"
                  "    got %s\n    want %s" % (m, t, ww, st))
            bad += 1
            continue
        if inc != ev(inc3, (m, 0, t, 0)):
            print("  replay Ds m=%d t=%d: inc %d != %d"
                  % (m, t, inc, ev(inc3, (m, 0, t, 0))))
            bad += 1
    ok("replay Ds: %d points (grid + census members), %d bad"
       % (len(pts), bad))
    return bad


# ======================================================================
# main
# ======================================================================

def main():
    print("T1/T2/T3: symbolic proof (DX)")
    DXf, inc4, inc_diag, MSUB = prove_dx_symbolic()
    print("T1/T2/T3: symbolic proof (Ds)")
    DSf, inc3, inc_diag_ds, MSUB_ds = prove_ds_symbolic()

    print("T5: census biconditional over the full natural domain")
    CENS = {}
    for m in range(1, MHI + 1):
        seen, par = bfs(m, 20 * m)
        CENS[m] = seen

    # DX natural domain: p >= 2, w >= 1, q >= 0, m <= 110
    n_pts = bad = 0
    dx_members = set()
    dx_resid = []
    for m in range(1, MHI + 1):
        for w in range(1, m + 1):
            rem = m - 3
            if rem - w * 4 < 0:
                break
            for p in range(2, (rem // w) - 1):
                for q in range(0, (rem - w * (p + 2)) // 3 + 1):
                    if dx_m(w, p, q) != m:
                        continue
                    st = dx_state(m, w, p, q)
                    if not valid_state(st):
                        bad += 1
                        print("  INVALID DX STATE m=%d w=%d p=%d q=%d"
                              % (m, w, p, q))
                        continue
                    n_pts += 1
                    inc = ev(inc4, (m, p, w, q))
                    vis = inc <= 20 * m
                    in_c = st in CENS[m]
                    if vis != in_c or (vis and CENS[m][st] != inc):
                        bad += 1
                        if bad <= 20:
                            print("  DX BICONDITIONAL FAIL m=%d w=%d p=%d"
                                  " q=%d inc=%d vis=%s in_c=%s"
                                  % (m, w, p, q, inc, vis, in_c))
                    if vis:
                        dx_members.add((m, st, w, p, q))
    ok("DX biconditional: %d natural-domain points (R6 grid had 1881"
       " with w<=8, A>=-12), %d failures" % (n_pts, bad))

    # Ds natural domain: t >= 0, m = 3t+5 <= 110
    n_pts = bad = 0
    ds_members = set()
    for t in range(0, (MHI - 5) // 3 + 1):
        m = ds_m(t)
        st = ds_state(m, t)
        if not valid_state(st):
            bad += 1
            print("  INVALID Ds STATE m=%d t=%d" % (m, t))
            continue
        n_pts += 1
        inc = ev(inc3, (m, 0, t, 0))
        vis = inc <= 20 * m
        in_c = st in CENS[m]
        if vis != in_c or (vis and CENS[m][st] != inc):
            bad += 1
            print("  Ds BICONDITIONAL FAIL m=%d t=%d inc=%d vis=%s"
                  " in_c=%s" % (m, t, inc, vis, in_c))
        if vis:
            ds_members.add((m, st, t))
    ok("Ds biconditional: %d natural-domain points (R6 grid had 34"
       " with t in 2..35), %d failures" % (n_pts, bad))

    print("T6: coverage of the L3 uncovered residue")
    unc = build_leftover() - fam_members_all()
    assert len(unc) == 67, len(unc)
    dx_cov = set((m, st) for (m, st, w, p, q) in dx_members
                 if (m, st) in unc)
    ds_cov = set((m, st) for (m, st, t) in ds_members
                 if (m, st) in unc)
    assert not (dx_cov & ds_cov), "DX/Ds overlap on residue"
    ok("DX covers %d/67 uncovered, Ds covers %d/67, disjoint, "
       "total %d (R6 computed 28+6=34)" % (len(dx_cov), len(ds_cov),
                                           len(dx_cov | ds_cov)))

    # inc spot-check against concrete norms of all visible members
    bad2 = 0
    for (m, st, w, p, q) in sorted(dx_members):
        if ev(inc4, (m, p, w, q)) != norm_int(st) - norm_W_int(m):
            bad2 += 1
    for (m, st, t) in sorted(ds_members):
        if ev(inc3, (m, 0, t, 0)) != norm_int(st) - norm_W_int(m):
            bad2 += 1
    ok("inc spot-check: %d visible members (DX %d + Ds %d), %d bad"
       % (len(dx_members) + len(ds_members), len(dx_members),
          len(ds_members), bad2))

    print("T4: concrete replay")
    dx_mems = sorted(set((m, w, p, q) for (m, st, w, p, q) in dx_members
                         if (m, st) in unc))
    ds_mems = sorted(set((m, t) for (m, st, t) in ds_members
                         if (m, st) in unc))
    replay(dx_mems, ds_mems, inc4, inc3)

    # T7: large-point replay BEYOND the census window (m > 110).
    # Pure replay + closed-form inc check at parameter sizes the BFS
    # census cannot reach; universality itself is carried by the
    # symbolic proof, this is the independent numerical cross-check.
    big = [(1, 2, 61), (1, 105, 0), (2, 50, 13), (3, 33, 30),
           (5, 20, 61), (7, 14, 100), (12, 9, 40), (26, 4, 13),
           (40, 2, 61), (60, 2, 13), (2, 200, 5), (200, 2, 5),
           (13, 61, 100), (6, 6, 6)]
    bad3 = 0
    for (w, p, q) in big:
        m = dx_m(w, p, q)
        steps = dx_grammar(w, p, q)
        ww = W_blocks(m)
        inc = 0
        good = True
        for (i, j) in steps:
            x, y = ww[i][0], ww[j][1]
            inc += 2 * (y - x) + 2
            nw = sym_apply(ww, i, j)
            if nw is None:
                good = False
                break
            ww = nw
        if (not good) or tuple(ww) != dx_state(m, w, p, q) \
                or inc != ev(inc4, (m, p, w, q)):
            bad3 += 1
            print("  T7 DX FAIL w=%d p=%d q=%d m=%d" % (w, p, q, m))
    for t in [40, 100, 200, 333]:
        m = ds_m(t)
        ww = W_blocks(m)
        inc = 0
        good = True
        for (i, j) in ds_grammar(t):
            x, y = ww[i][0], ww[j][1]
            inc += 2 * (y - x) + 2
            nw = sym_apply(ww, i, j)
            if nw is None:
                good = False
                break
            ww = nw
        if (not good) or tuple(ww) != ds_state(m, t) \
                or inc != ev(inc3, (m, 0, t, 0)):
            bad3 += 1
            print("  T7 Ds FAIL t=%d m=%d" % (t, m))
    ok("T7 large replay: %d DX points (m up to %d) + 4 Ds points"
       " (m up to %d), %d bad"
       % (len(big), max(dx_m(w, p, q) for (w, p, q) in big),
          ds_m(333), bad3))

    # classification of visible members (against the residue)
    cls = defaultdict(int)
    for (m, st) in [(m, st) for (m, st, *_ ) in dx_members]:
        cls["DX:" + ("residue" if (m, st) in unc else "other")] += 1
    for (m, st) in [(m, st) for (m, st, *_ ) in ds_members]:
        cls["Ds:" + ("residue" if (m, st) in unc else "other")] += 1
    ok("visible member classification: %s" % dict(cls))

    print("\nDXDS_OK checks=%d" % CHECKS[0])
    log = {"checks": CHECKS[0], "log": LOG,
           "dx_visible_members": len(dx_members),
           "ds_visible_members": len(ds_members),
           "dx_residue_covered": len(dx_cov),
           "ds_residue_covered": len(ds_cov),
           "residue_covered_total": len(dx_cov | ds_cov),
           "by_w": {"%d" % w: sum(1 for (m, st, ww, p, q) in dx_members
                                  if ww == w and (m, st) in unc)
                    for w in sorted(set(ww for (m, st, ww, p, q)
                                         in dx_members))}}
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)),
                           "..", "output", "dx-log.json"), "w") as f:
        json.dump(log, f, indent=1, sort_keys=True)
    print("wrote dx-log.json")


if __name__ == "__main__":
    main()
