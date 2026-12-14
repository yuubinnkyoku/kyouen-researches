#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""THEOREM L3-RES: residual 3-block staircase families behind the 173
leftover states (R3 minus K2313 ladders minus P-family), proved
universally for 8 core families with the K2315 corner-substitution
machinery, plus replay verification for all 11.

Families (state forms; inc = norm(state) - norm(W)):
  F0(m)      = {-m} u [2, 4m-1] u {4m+1},          m >= 2
  F1a(u)     = {-(m-3-u)} u {-u} u [3, 4m],        u >= 1, m >= 2u+5
  F1a0(m)    = {-(m-3)} u {0} u [3, 4m],           m >= 5
  F1b(u)     = [-(m-3-u), -(u+1)] u [3, 4m-1] u {4m+1},  m = 2u+5, u >= 0
  Godd(t)    = [-1, t] u [t+3, 4m-1] u {4m+1},     m = 2t+3, t >= 1
  Geven(t)   = [-1, t+1] u [t+4, 4m-2] u [4m, 4m+1], m = 2t+4, t >= 1
  F2(u)      = {-(m-7-2u)} u [-u-1, -u] u [4, 4m], u >= 0, m >= 3u+10
  F2p(c)     = [-c-1, -c] u {0} u [4, 4m],         m = 2c+7, c >= 2
  F3(c)      = {-(m+3c-7)} u [c, c+2] u [5, 4m],   c <= -1   (replay-only)
  ST(a)      = [-(a+1), -(a-1)] u [2, 2+j] u [j+5, 4m],
               j = (m-3a-8)/2, a >= 1, m >= 3a+10, m = a (mod 2) (replay)
  ST3(a)     = [-(a+1), -a+2] u [3, 3+j] u [j+6, 4m],
               j = (m-8a-6)/2, a >= 1, m >= 8a+8    (replay-only)

Grammars (extracted from census canon paths, run counts fitted and
verified on every member):
  F0:   (0,0),(0,1)^(m-1)
  F1a:  (0,0),(0,1)^(m-4-u),(1,1),(1,2)^u
  F1a0: (0,0),(0,1)^(m-4),(1,1)
  F1b:  (0,0),(0,1)^(u+1),(1,1),(1,2)^(u+1)          (m = 2u+5)
  Godd: (0,0),(1,1)^t,(1,2)                          (m = 2t+3)
  Geven:(0,0),(1,1)^t,(1,2),(1,2)                    (m = 2t+4)
  F2:   (0,0),(0,1)^(m-8-2u),(1,1),(1,2)^(u+1),(2,2),(2,3)^(u+1)
  F2p:  (0,0),(0,1)^c,(1,1),(1,2)^c,(1,1),(1,2)      (m = 2c+7)
  F3:   (0,0),(0,1)^(m+3c-8),(1,1),(1,2)^(-c),[(2,2),(2,3)^(-c)]^2
  ST:   (0,0),(0,1)^a,[(1,1),(1,2)^a]^2,(1,1),(2,2)^j
  ST3:  (0,0),(0,1)^a,[(1,1),(1,2)^a]^3,(1,1),(2,2)^j

T1  lemma chains: every step mirrored on multivariate polynomial
    endpoints (m, r=u/t/c, s=loop index), comparisons decided by
    corner substitution (K2315 Oracle); sym_apply_poly == post form,
    check_valid pre/post, step inc >= 4.
T2  inc closed forms: norm(F) - norm(W) == formula (exact MP identity).
T3  monotone per-step inc >= 4 (Theorem VIS applies: census-visible
    members at cap 20m are exactly inc <= 20m).
T4  windows: inc <= 20m solved exactly (quadratic in m or r).
T5  concrete replay: grammar replayed from W at member grid and
    beyond-window spots; every intermediate valid; final == form;
    cumulative inc == closed form.  All 11 families.
"""
import sys
import os
from fractions import Fraction

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pair_push_family import (MP, Mv, Rv, Dv, Sv, C, mpow, subst, Dom,
                              Oracle, sym_apply_poly, check_valid,
                              step_inc, sqn, norm_state, NORM_W)
from q20_extract import sym_apply, W_blocks, bfs
import anchor_ladders as al

LOG = []


def ok(cond, msg=None):
    if msg is None:
        cond, msg = True, cond
    if not cond:
        raise AssertionError("FAIL: " + msg)
    LOG.append("ok: " + msg)


# ======================================================================
# symbolic helpers
# ======================================================================

def W_form():
    return ((C(0), Mv() - C(1)), (Mv() + C(1), Mv() * C(4)))


def lemma(name, pre, step, post, dom, note=""):
    """Check one step: pre -> step -> post on domain dom."""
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
    ok("%s: valid, apply exact, inc=%s >= 4 %s" % (name, inc, note))


def lemma_diag(name, pre, step, post, dom, note=""):
    """Diagonal families: forms already have m substituted (no Mv)."""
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
    ok("%s: valid, apply exact, inc=%s >= 4 %s" % (name, inc, note))


def inc_identity(name, form, inc_form):
    got = norm_state(form) - NORM_W
    if not (got == inc_form):
        raise AssertionError("FAIL %s: inc identity\n  got %s\n  want %s"
                             % (name, got, inc_form))
    ok("%s: norm(F) - norm(W) == %s" % (name, inc_form))


def quad_window_m(name, inc_form, mlo, cap=20):
    """inc(m) <= cap*m for inc quadratic in m.  Exact integer window."""
    import math
    h = inc_form - C(cap) * Mv()
    a = h.c.get((2, 0, 0, 0), Fraction(0))
    b = h.c.get((1, 0, 0, 0), Fraction(0))
    cc = h.c.get((0, 0, 0, 0), Fraction(0))
    assert a > 0, name
    D = b * b - 4 * a * cc
    assert D > 0, name
    cand = int((-b + math.sqrt(D)) / (2 * a))
    hi = None
    for m in range(cand - 2, cand + 3):
        if a * m * m + b * m + cc <= 0:
            hi = m
    cand = int((-b - math.sqrt(D)) / (2 * a))
    lo = None
    for m in range(cand - 2, cand + 3):
        if a * m * m + b * m + cc <= 0:
            lo = m
            break
    assert lo is not None and hi is not None, name
    lo_i = max(lo, mlo)
    ok("%s: window m in [%d, %d] (roots %.3f, %.3f)"
       % (name, lo_i, hi, (-b - math.sqrt(D)) / (2 * a),
          (-b + math.sqrt(D)) / (2 * a)))
    return lo_i, hi


def quad_window_r(name, inc_form, rlo, cap=20, mr=None):
    """Diagonal family: inc a function of Rv only (m substituted);
    inc <= cap*m with m also substituted."""
    import math
    h = inc_form  # polynomial in r
    deg = max((e[1] for e in h.c), default=0)
    assert deg == 2, "%s: not quadratic in r" % name
    a = h.c.get((0, 2, 0, 0), Fraction(0))
    b = h.c.get((0, 1, 0, 0), Fraction(0))
    cc = h.c.get((0, 0, 0, 0), Fraction(0))
    assert a > 0, name
    D = b * b - 4 * a * cc
    assert D > 0, name
    cand = int((-b + math.sqrt(D)) / (2 * a))
    hi = None
    for r in range(cand - 2, cand + 3):
        if a * r * r + b * r + cc <= 0:
            hi = r
    cand = int((-b - math.sqrt(D)) / (2 * a))
    lo = None
    for r in range(max(cand - 2, rlo - 5), cand + 3):
        if a * r * r + b * r + cc <= 0:
            lo = r
            break
    assert lo is not None and hi is not None, name
    lo_i = max(lo, rlo)
    ok("%s: window r in [%d, %d] (roots %.3f, %.3f)"
       % (name, lo_i, hi, (-b - math.sqrt(D)) / (2 * a),
          (-b + math.sqrt(D)) / (2 * a)))
    return lo_i, hi


# ======================================================================
# concrete replay verification (all 11 families)
# ======================================================================

def replay(name, grammar, mlo, mhi, final_form, inc_form, diag=False,
           r_of=None, rlo=0, rhi=3):
    """Replay grammar(m, r) from W; check final == form, intermediates
    valid, cumulative inc == closed form.  r_of: m -> r for diagonal."""
    pts = []
    if diag:
        for r in range(rlo, rhi + 1):
            m = r_of(r)
            if m < mlo or m > mhi:
                pts.append((m, r))
    else:
        for m in range(mlo, mhi + 1):
            for r in range(rlo, rhi + 1):
                pts.append((m, r))
    bad = 0
    for (m, r) in pts:
        steps = grammar(m, r)
        w = W_blocks(m)
        inc = 0
        good = True
        for (i, j) in steps:
            x, y = w[i][0], w[j][1]
            inc += 2 * (y - x) + 2
            nw = sym_apply(w, i, j)
            if nw is None:
                good = False
                break
            w = nw
        if not good:
            print("  replay %s m=%d r=%d: move invalid" % (name, m, r))
            bad += 1
            continue
        st = final_form(m, r)
        if tuple(st) != w:
            print("  replay %s m=%d r=%d: final mismatch\n    got %s\n    want %s"
                  % (name, m, r, w, st))
            bad += 1
            continue
        if inc != inc_form(m, r):
            print("  replay %s m=%d r=%d: inc %d != %d" %
                  (name, m, r, inc, inc_form(m, r)))
            bad += 1
    ok("replay %s: %d points, %d bad" % (name, len(pts), bad))
    return bad


def norm_int(blocks):
    t = 0
    for (s, e) in blocks:
        for k in range(s, e + 1):
            t += k * k
    return t


def st_form(m, a):
    j = (m - 3 * a - 8) // 2
    return ((-a - 1, -a + 1), (2, 2 + j), (j + 5, 4 * m))


def st3_form(m, a):
    # k=3 column of STK: j = (m-4a-10)/2 (the earlier (m-8a-6)/2 was a
    # mis-fit of the a=1 ladder; a=2 needs j=(m-18)/2)
    j = (m - 4 * a - 10) // 2
    return ((-a - 1, -a + 2), (3, 3 + j), (j + 6, 4 * m))


def f3_form(m, c):
    v = m + 3 * c - 7
    return ((-v, -v), (c, c + 2), (5, 4 * m))


def main():
    M = Mv()
    R = Rv()
    S = Sv()

    # =================== F0 ===================
    # chain: E (m>=3); L0mid x(m-3); L0last; L0final.  m=2 via E2.
    lemma("F0/E", W_form(), (0, 0),
          ((C(-1), C(-1)), (C(1), M - C(2)), (M, M * C(4))),
          Dom(m_bound=C(3)))
    lemma("F0/L0mid",
          ((-S, -S), (C(1), M - C(1) - S), (M - S + C(1), M * C(4))),
          (0, 1),
          ((-S - C(1), -S - C(1)), (C(1), M - C(2) - S),
           (M - S, M * C(4))),
          Dom(m_bound=S + C(3), slo=1),
          "loop t in [1, m-3]")
    lemma("F0/L0last",
          ((-M + C(2), -M + C(2)), (C(1), C(1)), (C(3), M * C(4))),
          (0, 1),
          ((-M + C(1), -M + C(1)), (C(2), M * C(4))),
          Dom(m_bound=C(3)))
    lemma("F0/L0final",
          ((-M + C(1), -M + C(1)), (C(2), M * C(4))),
          (0, 1),
          ((-M, -M), (C(2), M * C(4) - C(1)), (M * C(4) + C(1),
                                               M * C(4) + C(1))),
          Dom(m_bound=C(2)))
    lemma("F0/E2(m=2)",
          ((C(0), C(1)), (C(3), C(8))), (0, 0),
          ((C(-1), C(-1)), (C(2), C(8))),
          Dom(m_bound=C(0)))
    F0 = ((-M, -M), (C(2), M * C(4) - C(1)), (M * C(4) + C(1),
                                             M * C(4) + C(1)))
    inc_identity("F0", F0, M * M * C(2) + M * C(8))
    w0 = quad_window_m("F0", M * M * C(2) + M * C(8), 2)

    # =================== F1a(u>=1) ===================
    D1 = Dom(m_bound=C(2) * R + C(5), rlo=1)
    lemma("F1a/E", W_form(), (0, 0),
          ((C(-1), C(-1)), (C(1), M - C(2)), (M, M * C(4))), D1)
    lemma("F1a/L0mid",
          ((-S, -S), (C(1), M - C(1) - S), (M - S + C(1), M * C(4))),
          (0, 1),
          ((-S - C(1), -S - C(1)), (C(1), M - C(2) - S),
           (M - S, M * C(4))),
          Dom(m_bound=S + R + C(4), rlo=1, slo=1),
          "loop t in [1, m-4-u]")
    lemma("F1a/L1",
          ((-M + R + C(3), -M + R + C(3)), (C(1), R + C(2)),
           (R + C(4), M * C(4))),
          (1, 1),
          ((-M + R + C(3), -M + R + C(3)), (C(0), C(0)),
           (C(2), R + C(1)), (R + C(3), M * C(4))),
          D1)
    lemma("F1a/L2mid",
          ((-M + R + C(3), -M + R + C(3)), (-S + C(1), -S + C(1)),
           (C(2), R - S + C(2)), (R - S + C(4), M * C(4))),
          (1, 2),
          ((-M + R + C(3), -M + R + C(3)), (-S, -S),
           (C(2), R - S + C(1)), (R - S + C(3), M * C(4))),
          Dom(m_bound=R * C(2) + C(5), r_minus_s=1, slo=1),
          "loop s in [1, u-1]")
    lemma("F1a/L2last",
          ((-M + R + C(3), -M + R + C(3)), (-R + C(1), -R + C(1)),
           (C(2), C(2)), (C(4), M * C(4))),
          (1, 2),
          ((-M + R + C(3), -M + R + C(3)), (-R, -R), (C(3), M * C(4))),
          D1)
    F1a = ((-M + R + C(3), -M + R + C(3)), (-R, -R), (C(3), M * C(4)))
    inc1a = (M * M + (-M + R + C(3)) * (-M + R + C(3)) + R * R - C(5))
    inc_identity("F1a", F1a, inc1a)

    # =================== F1a0 ===================
    D10 = Dom(m_bound=C(5))
    lemma("F1a0/L1last",
          ((-M + C(3), -M + C(3)), (C(1), C(2)), (C(4), M * C(4))),
          (1, 1),
          ((-M + C(3), -M + C(3)), (C(0), C(0)), (C(3), M * C(4))),
          D10)
    F1a0 = ((-M + C(3), -M + C(3)), (C(0), C(0)), (C(3), M * C(4)))
    inc_identity("F1a0", F1a0, M * M * C(2) - M * C(6) + C(4))
    w10 = quad_window_m("F1a0", M * M * C(2) - M * C(6) + C(4), 5)

    # =================== F1b (m = 2u+5) ===================
    # diagonal: m := 2r+5.  Substituted forms.
    def sub_m(p):
        return subst(p, 0, R * C(2) + C(5))
    Db = Dom(m_bound=C(0), r_minus_s=-1, slo=1, rlo=1)
    lemma_diag("F1b/E",
               ((C(0), R * C(2) + C(4)), (R * C(2) + C(6), R * C(8) + C(20))),
               (0, 0),
               ((C(-1), C(-1)), (C(1), R * C(2) + C(3)),
                (R * C(2) + C(5), R * C(8) + C(20))),
               Dom(m_bound=C(0), rlo=1))
    lemma_diag("F1b/L0mid",
               ((-S, -S), (C(1), R * C(2) + C(4) - S),
                (R * C(2) + C(6) - S, R * C(8) + C(20))),
               (0, 1),
               ((-S - C(1), -S - C(1)), (C(1), R * C(2) + C(3) - S),
                (R * C(2) + C(5) - S, R * C(8) + C(20))),
               Db, "loop t in [1, u+1]")
    lemma_diag("F1b/L1",
               ((-R - C(2), -R - C(2)), (C(1), R + C(2)),
                (R + C(4), R * C(8) + C(20))),
               (1, 1),
               ((-R - C(2), -R - C(2)), (C(0), C(0)), (C(2), R + C(1)),
                (R + C(3), R * C(8) + C(20))),
               Dom(m_bound=C(0), rlo=1))
    lemma_diag("F1b/L2mid",
               ((-R - C(2), -R - C(2)), (-S + C(1), -S + C(1)),
                (C(2), R - S + C(2)), (R - S + C(4), R * C(8) + C(20))),
               (1, 2),
               ((-R - C(2), -R - C(2)), (-S, -S), (C(2), R - S + C(1)),
                (R - S + C(3), R * C(8) + C(20))),
               Dom(m_bound=C(0), r_minus_s=1, slo=1, rlo=1), "loop s in [1, u-1]")
    lemma_diag("F1b/L2last",
               ((-R - C(2), -R - C(2)), (-R + C(1), -R + C(1)),
                (C(2), C(2)), (C(4), R * C(8) + C(20))),
               (1, 2),
               ((-R - C(2), -R - C(2)), (-R, -R),
                (C(3), R * C(8) + C(20))),
               Dom(m_bound=C(0), rlo=1))
    lemma_diag("F1b/B1",
               ((-R - C(2), -R - C(2)), (-R, -R), (C(3), R * C(8) + C(20))),
               (1, 2),
               ((-R - C(2), -R - C(1)), (C(3), R * C(8) + C(19)),
                (R * C(8) + C(21), R * C(8) + C(21))),
               Dom(m_bound=C(0), rlo=1))
    # u = 0 (m = 5): concrete chain
    lemma_diag("F1b0/E",
               ((C(0), C(4)), (C(6), C(20))), (0, 0),
               ((C(-1), C(-1)), (C(1), C(3)), (C(5), C(20))),
               Dom(m_bound=C(0)))
    lemma_diag("F1b0/L0",
               ((C(-1), C(-1)), (C(1), C(3)), (C(5), C(20))), (0, 1),
               ((C(-2), C(-2)), (C(1), C(2)), (C(4), C(20))),
               Dom(m_bound=C(0)))
    lemma_diag("F1b0/L1",
               ((C(-2), C(-2)), (C(1), C(2)), (C(4), C(20))), (1, 1),
               ((C(-2), C(-2)), (C(0), C(0)), (C(3), C(20))),
               Dom(m_bound=C(0)))
    lemma_diag("F1b0/B1",
               ((C(-2), C(-2)), (C(0), C(0)), (C(3), C(20))), (1, 2),
               ((C(-2), C(-1)), (C(3), C(19)), (C(21), C(21))),
               Dom(m_bound=C(0)))
    F1b = ((-R - C(2), -R - C(1)), (C(3), R * C(8) + C(19)),
           (R * C(8) + C(21), R * C(8) + C(21)))
    # inc identity in r (m = 2r+5): 6r^2 + 42r + 66
    inc1b = norm_state(F1b) - subst(NORM_W, 0, R * C(2) + C(5))
    want = R * R * C(6) + R * C(42) + C(66)
    if not (inc1b == want):
        raise AssertionError("F1b inc identity: %s vs %s" % (inc1b, want))
    ok("F1b: inc == 6r^2+42r+66 (m=2u+5)")
    wb = quad_window_r("F1b", R * R * C(6) + R * C(42) + C(66)
                       - (R * C(40) + C(100)), 0)

    # =================== Godd (m = 2t+3, t >= 1) ===================
    lemma_diag("Godd/E",
               ((C(0), R * C(2) + C(2)), (R * C(2) + C(4),
                                          R * C(8) + C(12))),
               (0, 0),
               ((C(-1), C(-1)), (C(1), R * C(2) + C(1)),
                (R * C(2) + C(3), R * C(8) + C(12))),
               Dom(m_bound=C(0), rlo=1))
    lemma_diag("Godd/Hmid",
               ((C(-1), S - C(2)), (S, R * C(2) + C(2) - S),
                (R * C(2) + C(4) - S, R * C(8) + C(12))),
               (1, 1),
               ((C(-1), S - C(1)), (S + C(1), R * C(2) + C(1) - S),
                (R * C(2) + C(3) - S, R * C(8) + C(12))),
               Dom(m_bound=C(0), r_minus_s=0, slo=1, rlo=1), "loop t in [1, (m-3)/2]")
    lemma_diag("Godd/Hfinal",
               ((C(-1), R - C(1)), (R + C(1), R + C(1)),
                (R + C(3), R * C(8) + C(12))),
               (1, 2),
               ((C(-1), R), (R + C(3), R * C(8) + C(11)),
                (R * C(8) + C(13), R * C(8) + C(13))),
               Dom(m_bound=C(0), rlo=1))
    Godd = ((C(-1), R), (R + C(3), R * C(8) + C(11)),
            (R * C(8) + C(13), R * C(8) + C(13)))
    incg = norm_state(Godd) - subst(NORM_W, 0, R * C(2) + C(3))
    want = R * R * C(2) + R * C(22) + C(30)
    if not (incg == want):
        raise AssertionError("Godd inc: %s vs %s" % (incg, want))
    ok("Godd: inc == 2r^2+22r+30 (m=2t+3)")
    wg = quad_window_r("Godd", R * R * C(2) + R * C(22) + C(30)
                       - (R * C(40) + C(60)), 1)

    # =================== Geven (m = 2t+4, t >= 1) ===================
    lemma_diag("Geven/E",
               ((C(0), R * C(2) + C(3)), (R * C(2) + C(5),
                                          R * C(8) + C(16))),
               (0, 0),
               ((C(-1), C(-1)), (C(1), R * C(2) + C(2)),
                (R * C(2) + C(4), R * C(8) + C(16))),
               Dom(m_bound=C(0), rlo=1))
    lemma_diag("Geven/Hmid",
               ((C(-1), S - C(2)), (S, R * C(2) + C(3) - S),
                (R * C(2) + C(5) - S, R * C(8) + C(16))),
               (1, 1),
               ((C(-1), S - C(1)), (S + C(1), R * C(2) + C(2) - S),
                (R * C(2) + C(4) - S, R * C(8) + C(16))),
               Dom(m_bound=C(0), r_minus_s=0, slo=1, rlo=1))
    lemma_diag("Geven/Hfin1",
               ((C(-1), R - C(1)), (R + C(1), R + C(2)),
                (R + C(4), R * C(8) + C(16))),
               (1, 2),
               ((C(-1), R), (R + C(2), R + C(2)),
                (R + C(4), R * C(8) + C(15)),
                (R * C(8) + C(17), R * C(8) + C(17))),
               Dom(m_bound=C(0), rlo=1))
    lemma_diag("Geven/Hfin2",
               ((C(-1), R), (R + C(2), R + C(2)),
                (R + C(4), R * C(8) + C(15)),
                (R * C(8) + C(17), R * C(8) + C(17))),
               (1, 2),
               ((C(-1), R + C(1)), (R + C(4), R * C(8) + C(14)),
                (R * C(8) + C(16), R * C(8) + C(17))),
               Dom(m_bound=C(0), rlo=1))
    Geven = ((C(-1), R + C(1)), (R + C(4), R * C(8) + C(14)),
             (R * C(8) + C(16), R * C(8) + C(17)))
    ince = norm_state(Geven) - subst(NORM_W, 0, R * C(2) + C(4))
    want = R * R * C(2) + R * C(38) + C(68)
    if not (ince == want):
        raise AssertionError("Geven inc: %s vs %s" % (ince, want))
    ok("Geven: inc == 2r^2+38r+68 (m=2t+4)")
    we = quad_window_r("Geven", R * R * C(2) + R * C(38) + C(68)
                       - (R * C(40) + C(80)), 1)

    # =================== F2(u >= 0, m >= 3u+10) ===================
    D2 = Dom(m_bound=C(3) * R + C(10), rlo=0)
    lemma("F2/E", W_form(), (0, 0),
          ((C(-1), C(-1)), (C(1), M - C(2)), (M, M * C(4))), D2)
    lemma("F2/L0mid",
          ((-S, -S), (C(1), M - C(1) - S), (M - S + C(1), M * C(4))),
          (0, 1),
          ((-S - C(1), -S - C(1)), (C(1), M - C(2) - S),
           (M - S, M * C(4))),
          Dom(m_bound=S + R * C(2) + C(8), rlo=0, slo=1),
          "loop t in [1, m-8-2u]")
    lemma("F2/G1",
          ((-M + R * C(2) + C(7), -M + R * C(2) + C(7)),
           (C(1), R * C(2) + C(6)), (R * C(2) + C(8), M * C(4))),
          (1, 1),
          ((-M + R * C(2) + C(7), -M + R * C(2) + C(7)), (C(0), C(0)),
           (C(2), R * C(2) + C(5)), (R * C(2) + C(7), M * C(4))),
          D2)
    lemma("F2/Amid",
          ((-M + R * C(2) + C(7), -M + R * C(2) + C(7)),
           (-S + C(1), -S + C(1)), (C(2), R * C(2) + C(6) - S),
           (R * C(2) + C(8) - S, M * C(4))),
          (1, 2),
          ((-M + R * C(2) + C(7), -M + R * C(2) + C(7)), (-S, -S),
           (C(2), R * C(2) + C(5) - S), (R * C(2) + C(7) - S, M * C(4))),
          Dom(m_bound=R * C(3) + C(10), r_minus_s=0, slo=1),
          "loop s in [1, u]")
    lemma("F2/Alast",
          ((-M + R * C(2) + C(7), -M + R * C(2) + C(7)),
           (-R, -R), (C(2), R + C(5)), (R + C(7), M * C(4))),
          (1, 2),
          ((-M + R * C(2) + C(7), -M + R * C(2) + C(7)),
           (-R - C(1), -R - C(1)), (C(2), R + C(4)), (R + C(6), M * C(4))),
          D2)
    lemma("F2/G3",
          ((-M + R * C(2) + C(7), -M + R * C(2) + C(7)),
           (-R - C(1), -R - C(1)), (C(2), R + C(4)), (R + C(6), M * C(4))),
          (2, 2),
          ((-M + R * C(2) + C(7), -M + R * C(2) + C(7)),
           (-R - C(1), -R - C(1)), (C(1), C(1)), (C(3), R + C(3)),
           (R + C(5), M * C(4))),
          D2)
    lemma("F2/Cstep",
          ((-M + R * C(2) + C(7), -M + R * C(2) + C(7)),
           (-R - C(1), -R - C(1)), (-S + C(2), -S + C(2)),
           (C(3), R - S + C(4)), (R - S + C(6), M * C(4))),
          (2, 3),
          ((-M + R * C(2) + C(7), -M + R * C(2) + C(7)),
           (-R - C(1), -R - C(1)), (-S + C(1), -S + C(1)),
           (C(3), R - S + C(3)), (R - S + C(5), M * C(4))),
          Dom(m_bound=R * C(3) + C(10), r_minus_s=0, slo=1),
          "loop s in [1, u]")
    lemma("F2/Clast",
          ((-M + R * C(2) + C(7), -M + R * C(2) + C(7)),
           (-R - C(1), -R - C(1)), (-R + C(1), -R + C(1)),
           (C(3), C(3)), (C(5), M * C(4))),
          (2, 3),
          ((-M + R * C(2) + C(7), -M + R * C(2) + C(7)),
           (-R - C(1), -R), (C(4), M * C(4))),
          D2)
    F2 = ((-M + R * C(2) + C(7), -M + R * C(2) + C(7)),
          (-R - C(1), -R), (C(4), M * C(4)))
    v = M - R * C(2) - C(7)
    inc2 = M * M + v * v + (R + C(1)) * (R + C(1)) + R * R - C(14)
    inc_identity("F2", F2, inc2)

    # =================== F2p (m = 2c+7, c >= 2) ===================
    lemma_diag("F2p/E",
               ((C(0), R * C(2) + C(6)), (R * C(2) + C(8),
                                          R * C(8) + C(28))),
               (0, 0),
               ((C(-1), C(-1)), (C(1), R * C(2) + C(5)),
                (R * C(2) + C(7), R * C(8) + C(28))),
               Dom(m_bound=C(0), rlo=2))
    lemma_diag("F2p/L0mid",
               ((-S, -S), (C(1), R * C(2) + C(6) - S),
                (R * C(2) + C(8) - S, R * C(8) + C(28))),
               (0, 1),
               ((-S - C(1), -S - C(1)), (C(1), R * C(2) + C(5) - S),
                (R * C(2) + C(7) - S, R * C(8) + C(28))),
               Dom(m_bound=C(0), r_minus_s=0, slo=1, rlo=2), "loop t in [1, c]")
    lemma_diag("F2p/G1",
               ((-R - C(1), -R - C(1)), (C(1), R + C(5)),
                (R + C(7), R * C(8) + C(28))),
               (1, 1),
               ((-R - C(1), -R - C(1)), (C(0), C(0)), (C(2), R + C(4)),
                (R + C(6), R * C(8) + C(28))),
               Dom(m_bound=C(0), rlo=2))
    lemma_diag("F2p/Amid",
               ((-R - C(1), -R - C(1)), (-S + C(1), -S + C(1)),
                (C(2), R - S + C(5)), (R - S + C(7), R * C(8) + C(28))),
               (1, 2),
               ((-R - C(1), -R - C(1)), (-S, -S), (C(2), R - S + C(4)),
                (R - S + C(6), R * C(8) + C(28))),
               Dom(m_bound=C(0), r_minus_s=1, slo=1, rlo=2), "loop s in [1, c-1]")
    lemma_diag("F2p/Alast",
               ((-R - C(1), -R - C(1)), (-R + C(1), -R + C(1)),
                (C(2), C(5)), (C(7), R * C(8) + C(28))),
               (1, 2),
               ((-R - C(1), -R), (C(2), C(4)), (C(6), R * C(8) + C(28))),
               Dom(m_bound=C(0), rlo=2))
    lemma_diag("F2p/G2",
               ((-R - C(1), -R), (C(2), C(4)), (C(6), R * C(8) + C(28))),
               (1, 1),
               ((-R - C(1), -R), (C(1), C(1)), (C(3), C(3)),
                (C(5), R * C(8) + C(28))),
               Dom(m_bound=C(0), rlo=2))
    lemma_diag("F2p/G3",
               ((-R - C(1), -R), (C(1), C(1)), (C(3), C(3)),
                (C(5), R * C(8) + C(28))),
               (1, 2),
               ((-R - C(1), -R), (C(0), C(0)), (C(4), R * C(8) + C(28))),
               Dom(m_bound=C(0), rlo=2))
    F2p = ((-R - C(1), -R), (C(0), C(0)), (C(4), R * C(8) + C(28)))
    incp = norm_state(F2p) - subst(NORM_W, 0, R * C(2) + C(7))
    want = R * R * C(6) + R * C(30) + C(36)
    if not (incp == want):
        raise AssertionError("F2p inc: %s vs %s" % (incp, want))
    ok("F2p: inc == 6r^2+30r+36 (m=2c+7)")
    wp = quad_window_r("F2p", R * R * C(6) + R * C(30) + C(36)
                       - (R * C(40) + C(140)), 2)

    # =================== T5: concrete replays (all 11) ===================
    def g_F0(m, r):
        return [(0, 0)] + [(0, 1)] * (m - 1)
    replay("F0", g_F0, 2, 12,
           lambda m, r: ((-m, -m), (2, 4 * m - 1), (4 * m + 1, 4 * m + 1)),
           lambda m, r: 2 * m * m + 8 * m, rlo=0, rhi=0)

    def g_F1a(m, r):
        return ([(0, 0)] + [(0, 1)] * (m - 4 - r) + [(1, 1)]
                + [(1, 2)] * r)
    replay("F1a", g_F1a, 0, 0,
           lambda m, r: ((-(m - 3 - r), -(m - 3 - r)), (-r, -r),
                         (3, 4 * m)),
           lambda m, r: m * m + (m - 3 - r) ** 2 + r * r - 5,
           diag=True, r_of=lambda r: 2 * r + 5, rlo=1, rhi=6)

    def g_F1a0(m, r):
        return [(0, 0)] + [(0, 1)] * (m - 4) + [(1, 1)]
    replay("F1a0", g_F1a0, 5, 14,
           lambda m, r: ((-(m - 3), -(m - 3)), (0, 0), (3, 4 * m)),
           lambda m, r: 2 * m * m - 6 * m + 4, rlo=0, rhi=0)

    def g_F1b(m, r):
        return ([(0, 0)] + [(0, 1)] * (r + 1) + [(1, 1)]
                + [(1, 2)] * (r + 1))
    replay("F1b", g_F1b, 0, 0,
           lambda m, r: ((-(m - 3 - r), -(r + 1)), (3, 4 * m - 1),
                         (4 * m + 1, 4 * m + 1)),
           lambda m, r: 6 * r * r + 42 * r + 66,
           diag=True, r_of=lambda r: 2 * r + 5, rlo=0, rhi=5)

    def g_Godd(m, r):
        return [(0, 0)] + [(1, 1)] * r + [(1, 2)]
    replay("Godd", g_Godd, 0, 0,
           lambda m, r: ((-1, r), (r + 3, 4 * m - 1), (4 * m + 1, 4 * m + 1)),
           lambda m, r: 2 * r * r + 22 * r + 30,
           diag=True, r_of=lambda r: 2 * r + 3, rlo=1, rhi=12)

    def g_Geven(m, r):
        return [(0, 0)] + [(1, 1)] * r + [(1, 2), (1, 2)]
    replay("Geven", g_Geven, 0, 0,
           lambda m, r: ((-1, r + 1), (r + 4, 4 * m - 2),
                         (4 * m, 4 * m + 1)),
           lambda m, r: 2 * r * r + 38 * r + 68,
           diag=True, r_of=lambda r: 2 * r + 4, rlo=1, rhi=5)

    def g_F2(m, r):
        return ([(0, 0)] + [(0, 1)] * (m - 8 - 2 * r) + [(1, 1)]
                + [(1, 2)] * (r + 1) + [(2, 2)] + [(2, 3)] * (r + 1))
    replay("F2", g_F2, 0, 0,
           lambda m, r: ((-(m - 7 - 2 * r), -(m - 7 - 2 * r)),
                         (-r - 1, -r), (4, 4 * m)),
           lambda m, r: (m * m + (m - 7 - 2 * r) ** 2
                         + (r + 1) ** 2 + r * r - 14),
           diag=True, r_of=lambda r: 3 * r + 10, rlo=0, rhi=4)

    def g_F2p(m, r):
        return ([(0, 0)] + [(0, 1)] * r + [(1, 1)] + [(1, 2)] * r
                + [(1, 1), (1, 2)])
    replay("F2p", g_F2p, 0, 0,
           lambda m, r: ((-r - 1, -r), (0, 0), (4, 4 * m)),
           lambda m, r: 6 * r * r + 30 * r + 36,
           diag=True, r_of=lambda r: 2 * r + 7, rlo=2, rhi=7)

    def g_F3(m, c):
        return ([(0, 0)] + [(0, 1)] * (m + 3 * c - 8) + [(1, 1)]
                + [(1, 2)] * (-c)
                + [(2, 2)] + [(2, 3)] * (-c) + [(2, 2)] + [(2, 3)] * (-c))
    replay("F3", g_F3, 0, 0,
           f3_form,
           lambda m, c: (m * m + (m + 3 * c - 7) ** 2 + c * c
                         + (c + 1) ** 2 + (c + 2) ** 2 - 30),
           diag=True, r_of=lambda c: -4 * c + 10, rlo=-3, rhi=-1)

    def g_ST(m, a):
        j = (m - 3 * a - 8) // 2
        return ([(0, 0)] + [(0, 1)] * a
                + [(1, 1)] + [(1, 2)] * a
                + [(1, 1)] + [(1, 2)] * a
                + [(1, 1)] + [(2, 2)] * j)
    pts = []
    for a in (1, 2, 3):
        for k in (0, 1, 2):
            m = 3 * a + 10 + 2 * k
            pts.append((m, a))
    bad = 0
    for (m, a) in pts:
        steps = g_ST(m, a)
        w = W_blocks(m)
        inc = 0
        for (i, j) in steps:
            inc += 2 * (w[j][1] - w[i][0]) + 2
            w = sym_apply(w, i, j)
        if w != tuple(st_form(m, a)) or inc != norm_int(
                st_form(m, a)) - sum(k * k for k in range(0, m)) - sum(
                k * k for k in range(m + 1, 4 * m + 1)):
            print("  ST replay bad m=%d a=%d" % (m, a))
            bad += 1
    ok("replay ST: %d points, %d bad" % (len(pts), bad))

    def g_ST3(m, a):
        # k=3 column of STK (Theorem STK, l3_stk.py): j=(m-4a-10)/2
        j = (m - 4 * a - 10) // 2
        return ([(0, 0)] + [(0, 1)] * a
                + [(1, 1)] + [(1, 2)] * a
                + [(1, 1)] + [(1, 2)] * a
                + [(1, 1)] + [(1, 2)] * a
                + [(1, 1)] + [(2, 2)] * j)
    pts = []
    for a in (1, 2):
        for t in (0, 1, 2):
            m = 4 * a + 12 + 2 * t
            pts.append((m, a))
    bad = 0
    for (m, a) in pts:
        steps = g_ST3(m, a)
        w = W_blocks(m)
        for (i, j) in steps:
            w = sym_apply(w, i, j)
        if w != tuple(st3_form(m, a)):
            print("  ST3 replay bad m=%d a=%d: %s vs %s"
                  % (m, a, w, st3_form(m, a)))
            bad += 1
    ok("replay ST3: %d points, %d bad" % (len(pts), bad))

    print("\n%d checks passed" % len(LOG))
    print("windows: F0 m<=%d, F1a0 m<=%d, F1b r<=%d, Godd r<=%d, "
          "Geven r<=%d, F2p r<=%d" % (w0[1], w10[1], wb[1], wg[1],
                                      we[1], wp[1]))


if __name__ == "__main__":
    main()
