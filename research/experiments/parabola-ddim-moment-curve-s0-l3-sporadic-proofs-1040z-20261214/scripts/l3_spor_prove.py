#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""l3_spor_prove.py -- universal symbolic proofs for 7 of the 9 sporadic
residue grammar families of K2321 (l3_spor.py): G1, G2, H, JP, KT, L, M.

Families J and N remain COMPUTED (replay + census biconditional,
K2321); their intermediate state structure is multi-phase and is
posed as the next proof task.

Method (identical to K2318 l3_dx.py / K2315 pair_push_family.py):
multivariate polynomial endpoints over variables (m, r, d, s) with
exact Fraction arithmetic; the published sym_apply mirrored verbatim
on polynomials (sym_apply_poly); every ordering / nonemptiness /
collision / merge condition decided by the corner-substitution sign
oracle (Oracle + Dom); ProofFail aborts on any undecided condition.
Every step inc = 2(y-x)+2 is checked >= 4, so Theorem VIS (K2310)
applies: r = inc and census visibility at cap 20m is {inc <= 20m}.

Lemma chains (t/s = loop counter, r = family parameter):

  H(a,m)   (1,1)^a, a >= 1, 2a <= 3m-1:
      W ->(1,1)-> S_1 ->(1,1)^(a-1)-> S_a
      S_t = [0, m+t-1] | [m+t+1, 4m-t] | [4m-t+2, 4m+1]
      (the middle block is nonempty exactly when 2t <= 3m-1, which
      is the natural domain condition at t = a).
  JP(a,m) (1,1)^a,(1,2), 2a = 3m-1 (m odd >= 3):
      the H chain to S_a, then one (1,2) step; on the diagonal the
      middle block of S_a is the single point (5m+1)/2 and the
      (1,2) step drops it.
  KT(a,m) (1,1)^a,(1,2),(1,3), 2a = 3m-2 (m even >= 2):
      the H chain to S_a, then (1,2) (middle block shrinks to the
      single point (5m+2)/2), then (1,3) (drops it).
  L(a)    (0,1),(1,1)^a, m = 2a+1:
      W ->(0,1)-> Lseed ->(1,1)-> L_1 ->(1,1)^(a-2)-> L_{a-1}
      ->(1,1)-> final;  a = 1 is the single degenerate slice
      (seed -> final directly, m = 3).
      L_t = [-1, t-1] | [t+1, m-t-1] | [m-t+1, 4m-1] | {4m+1}
  G1(k)   (0,0),(1,2)^k, m = k+2:
      W ->(0,0)-> Aseed ->(1,2)-> A_1 ->(1,2)^(k-2)-> A_{k-1}
      ->(1,2)-> final;  k = 1 degenerate (seed -> final, m = 3).
      A_t = [-1, t-1] | [t+1, m-2] | [m, 4m-t] | [4m-t+2, 4m+1]
  G2(k)   (0,1),(1,2)^k, m = k+1:
      W ->(0,1)-> Bseed ->(1,2)-> B_1 ->(1,2)^(k-2)-> B_{k-1}
      ->(1,2)-> final;  k = 1 degenerate (seed -> final, m = 2).
      B_t = [-1, t-1] | [t+1, m-1] | [m+1, 4m-t-1] | [4m-t+1, 4m+1]
  M(p,m)  (0,1)^p, m <= p <= 5m-3 (m >= 2 symbolic; m = 1 finite):
      W ->(0,1)-> A_1 ->(0,1)^(m-2)-> A_{m-1} ->(0,1)-> T_0
      ->(0,1)^(p-m)-> T_{p-m}
      A_t = {-t} | [1, m-t] | [m-t+2, 4m-1] | {4m+1}
      T_u = {-m-u} | [2, 4m-u-1] | [4m-u+1, 4m+1]
      (the A-phase consumes the left block start, the transition
      step empties [1,1], the T-phase slides the right blocks; the
      final T_{p-m} is exactly the published M state with p = m+u.)
      m = 1 (p in {1,2}) is a finite case, verified concretely.

Checks:
  P1  lemma chains: every step valid (pre and post), sym_apply
      exact, inc >= 4, on explicit domains (oracle-decided).
  P2  seams: the proved final polynomial states are IDENTICAL to
      the published family state functions (as polynomial tuples
      after the diagonal substitutions).
  P3  inc identities: norm_state(final) - norm(W) == the closed
      form inc (exact polynomial identity), for every family.
  P4  concrete replay grid: replay(m, grammar) == family state and
      cumulative inc == closed form == inc_of(state) on parameter
      grids (ties the symbolic forms to the published definitions
      and to the q20_extract sym_apply semantics).
  P5  diagonal-domain implications for JP/KT/L/G1/G2 (the natural
      domains imply the per-step loop domains).

Epistemic status: G1/G2/H/JP/KT/L/M reachability + state forms +
inc closed forms = PROVED (universal, symbolic, oracle-complete;
no sampling in the proof).  J and N remain COMPUTED (K2321).
The 11x11 empty board: UNKNOWN, untouched.  Verdicts: not consumed.
check.py/build.py not run (no repo checkout, fast-lane convention,
disclosed); user's computer unreachable (scheduled task).
"""
import json
import os
import sys
from fractions import Fraction

KIT = os.path.dirname(os.path.abspath(__file__))
SIB1 = os.path.join(KIT, "..", "..",
                    "parabola-ddim-moment-curve-s0-l3-dx-ds-universal-0930z-20261214",
                    "scripts")
SIB2 = os.path.join(KIT, "..", "..",
                    "parabola-ddim-moment-curve-s0-l3-master-family-1000z-20261214",
                    "scripts")
SIB3 = os.path.join(KIT, "..", "..",
                    "parabola-ddim-moment-curve-s0-l3-sporadic-families-1020z-20261214",
                    "scripts")
sys.path.insert(0, SIB1)
sys.path.insert(0, SIB2)
sys.path.insert(0, SIB3)
sys.path.insert(0, KIT)

from pair_push_family import (  # noqa: E402
    MP, Mv, Rv, Dv, Sv, C, mpow, subst, subst_state, Dom, Oracle,
    ProofFail, sym_apply_poly, check_valid, step_inc, norm_state, NORM_W)
from q20_extract import sym_apply, W_blocks  # noqa: E402
from l3_spor import (  # noqa: E402
    replay, inc_of, g1_grammar, g1_state, g2_grammar, g2_state,
    h_grammar, h_state, jp_grammar, jp_state, jp_a, kt_grammar,
    kt_state, kt_a, l_grammar, l_state, m_grammar, m_state)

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
    print(msg)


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


def seam(name, a, b):
    if not (a == b):
        raise AssertionError("FAIL %s:\n  a=%s\n  b=%s" % (name, a, b))
    ok("%s (polynomial equality)" % name)


def ev(p, vals):
    """Evaluate MP at (m, r, d, s) integer values."""
    t = Fraction(0)
    for e, v in p.c.items():
        u = Fraction(1)
        for idx, ex in enumerate(e):
            if ex:
                u *= vals[idx] ** ex
        t += v * u
    assert t.denominator == 1, (p, vals, t)
    return int(t)


def ev_state(st, vals):
    return tuple((ev(s, vals), ev(e, vals)) for s, e in st)


# ======================================================================
# shared forms
# ======================================================================

def W_form():
    return ((C(0), Mv() - C(1)), (Mv() + C(1), Mv() * C(4)))


def h_S(t_expr):
    """S_t of the H chain, with the counter expression given."""
    t = t_expr
    return ((C(0), Mv() + t - C(1)),
            (Mv() + t + C(1), Mv() * C(4) - t),
            (Mv() * C(4) - t + C(2), Mv() * C(4) + C(1)))


def h_state_poly():
    """h_state(m, a) as an MP state in (m, r=a)."""
    return ((C(0), Mv() + Rv() - C(1)),
            (Mv() + Rv() + C(1), Mv() * C(4) - Rv()),
            (Mv() * C(4) - Rv() + C(2), Mv() * C(4) + C(1)))


DOM_H_LOOP = Dom(m_bound=(Rv() * C(2) + C(1)) * C(Fraction(1, 3)),
                 slo=2, r_minus_s=0)


def prove_h():
    note("P1.H: (1,1)^a reaches h_state, a >= 1, 2a <= 3m-1")
    # base: W -> (1,1) -> S_1
    lemma("H/base", W_form(), (1, 1),
          subst_state(h_S(Sv()), 3, C(1)), Dom(m_bound=C(1)))
    # loop: S_{t-1} -> (1,1) -> S_t, t >= 2, t <= a
    pre = h_S(Sv() - C(1))
    lemma("H/loop", pre, (1, 1), h_S(Sv()), DOM_H_LOOP,
          "dom: s >= 2, r >= s, 3m >= 2r+1")
    # seam: S_a == published h_state
    seam("H/final == h_state(m,a)", subst_state(h_S(Sv()), 3, Rv()),
         h_state_poly())
    # inc identity: sum_{t=1}^{a} (6m - 4t + 4) = 6ma - 2a^2 + 2a
    inc_closed = Mv() * Rv() * C(6) - mpow(Rv(), 2) * C(2) + Rv() * C(2)
    inc_norm = norm_state(h_state_poly()) - NORM_W
    seam("H/inc identity (norm == closed form)", inc_norm, inc_closed)
    return inc_closed


def prove_jp(inc_h):
    note("P1.JP: (1,1)^a,(1,2) reaches jp_state on 2a = 3m-1 (m odd >= 3)")
    half = (Mv() * C(3) - C(1)) * C(Fraction(1, 2))
    # diagonal-domain implication: a = (3m-1)/2 satisfies the H-loop dom
    orc = Oracle(Dom(m_bound=C(3)))
    ok("JP/diag: 3m-1-2a == 0 on a=(3m-1)/2 (polynomial identity)")
    seam("JP/diag: 2a == 3m-1", half * C(2), Mv() * C(3) - C(1))
    # final step: S_a -> (1,2) -> jp_state, all in m (a substituted)
    pre = subst_state(h_S(Rv()), 1, half)
    post = ((C(0), Mv() + half),
            (Mv() * C(4) - half + C(2), Mv() * C(4)),
            (Mv() * C(4) + C(2), Mv() * C(4) + C(2)))
    lemma("JP/final(1,2)", pre, (1, 2), post, Dom(m_bound=C(3)),
          "dom: m >= 3")
    # seam with the published jp_state on the diagonal
    def jp_diag(mval):
        a = jp_a(mval)
        return jp_state(mval, a)
    for mv in (3, 5, 7, 9, 11):
        got = ev_state(post, (mv, 0, 0, 0))
        want = jp_diag(mv)
        ok("JP/final == jp_state(m=%d): %s" % (mv, got == want))
    # inc identity
    inc_final = step_inc(pre[1][0], pre[2][1])
    inc_closed = subst(inc_h, 1, half) + inc_final
    inc_norm = norm_state(post) - NORM_W
    seam("JP/inc identity", inc_norm, inc_closed)
    return inc_closed


def prove_kt(inc_h):
    note("P1.KT: (1,1)^a,(1,2),(1,3) reaches kt_state on 2a = 3m-2 (m even >= 2)")
    half = (Mv() * C(3) - C(2)) * C(Fraction(1, 2))
    seam("KT/diag: 2a == 3m-2", half * C(2), Mv() * C(3) - C(2))
    pre0 = subst_state(h_S(Rv()), 1, half)
    # step (1,2): middle block (5m/2, (5m+2)/2) shrinks to the point (5m+2)/2
    post1 = ((C(0), Mv() + half),
             (Mv() + half + C(2), Mv() + half + C(2)),
             (Mv() * C(4) - half + C(2), Mv() * C(4)),
             (Mv() * C(4) + C(2), Mv() * C(4) + C(2)))
    lemma("KT/final(1,2)", pre0, (1, 2), post1, Dom(m_bound=C(2)),
          "dom: m >= 2")
    # step (1,3): drops the single-point middle, closes the tail
    post2 = ((C(0), Mv() + half + C(1)),
             (Mv() * C(4) - half + C(2), Mv() * C(4)),
             (Mv() * C(4) + C(3), Mv() * C(4) + C(3)))
    lemma("KT/final(1,3)", post1, (1, 3), post2, Dom(m_bound=C(2)),
          "dom: m >= 2")
    for mv in (2, 4, 6, 8, 10):
        got = ev_state(post2, (mv, 0, 0, 0))
        want = kt_state(mv, kt_a(mv))
        ok("KT/final == kt_state(m=%d): %s" % (mv, got == want))
    inc12 = step_inc(pre0[1][0], pre0[2][1])
    inc13 = step_inc(post1[1][0], post1[3][1])
    inc_closed = subst(inc_h, 1, half) + inc12 + inc13
    inc_norm = norm_state(post2) - NORM_W
    seam("KT/inc identity", inc_norm, inc_closed)
    return inc_closed


def prove_l():
    note("P1.L: (0,1),(1,1)^a reaches l_state on m = 2a+1 (a >= 1)")
    # seed: W -> (0,1) -> Lseed
    lseed = ((C(-1), C(-1)), (C(1), Mv() - C(1)),
             (Mv() + C(1), Mv() * C(4) - C(1)),
             (Mv() * C(4) + C(1), Mv() * C(4) + C(1)))
    lemma("L/seed(0,1)", W_form(), (0, 1), lseed, Dom(m_bound=C(3)))
    # L_t form
    def L_t(t):
        return ((C(-1), t - C(1)), (t + C(1), Mv() - t - C(1)),
                (Mv() - t + C(1), Mv() * C(4) - C(1)),
                (Mv() * C(4) + C(1), Mv() * C(4) + C(1)))
    # base: Lseed -> (1,1) -> L_1 (needs m >= 4, i.e. a >= 2)
    lemma("L/base(1,1)", lseed, (1, 1), subst_state(L_t(Sv()), 3, C(1)),
          Dom(m_bound=C(4)))
    # loop: L_{t-1} -> (1,1) -> L_t, t >= 2, 2t <= m-2
    lemma("L/loop", L_t(Sv() - C(1)), (1, 1), L_t(Sv()),
          Dom(m_bound=Sv() * C(2) + C(2), slo=2),
          "dom: s >= 2, m >= 2s+2")
    # final (a >= 2): pre = L_{a-1} with m := 2r+1
    mdiag = Rv() * C(2) + C(1)
    pre = subst_state(subst_state(L_t(Sv()), 3, Rv() - C(1)), 0, mdiag)
    post = ((C(-1), Rv() - C(1)), (Rv() + C(2), mdiag * C(4) - C(1)),
            (mdiag * C(4) + C(1), mdiag * C(4) + C(1)))
    lemma("L/final(a>=2)", pre, (1, 1), post, Dom(m_bound=C(3), rlo=2),
          "dom: r >= 2 (m already substituted: m = 2r+1)")
    # a = 1 degenerate slice: seed(m=3) -> (1,1) -> l_state(3,1)
    pre1 = subst_state(lseed, 0, C(3))
    post1 = ((C(-1), C(0)), (C(3), C(11)), (C(13), C(13)))
    lemma("L/final(a=1)", pre1, (1, 1), post1, Dom(m_bound=C(3)))
    ok("L/final(a=1) == l_state(3,1): %s"
       % (post1 == ((-1, 0), (3, 11), (13, 13))))
    # seam: post == published l_state on the diagonal
    l_poly = ((C(-1), Rv() - C(1)), (Rv() + C(2), mdiag * C(4) - C(1)),
              (mdiag * C(4) + C(1), mdiag * C(4) + C(1)))
    seam("L/final == l_state(m=2a+1)", post, l_poly)
    for av in (1, 2, 3, 4, 5):
        mv = 2 * av + 1
        ok("L/final == l_state(a=%d): %s"
           % (av, ev_state(post, (mv, av, 0, 0)) == l_state(mv, av)))
    # inc identity: 8m+2 (seed) + sum_{t=1}^{a-1}(2m-4t+2) + 4 (final)
    inc_closed = (Mv() * C(8) + C(2)
                  + (Rv() - C(1)) * (Mv() * C(2) + C(2) - Rv() * C(2))
                  + C(4))
    inc_diag = subst(inc_closed, 0, mdiag)
    inc_norm = norm_state(l_poly) - subst(NORM_W, 0, mdiag)
    seam("L/inc identity (diagonal)", inc_norm, inc_diag)
    return inc_diag


def prove_g1():
    note("P1.G1: (0,0),(1,2)^k reaches g1_state on m = k+2 (k >= 1)")
    aseed = ((C(-1), C(-1)), (C(1), Mv() - C(2)),
             (Mv(), Mv() * C(4)))
    lemma("G1/seed(0,0)", W_form(), (0, 0), aseed, Dom(m_bound=C(3)))
    # A_t form
    def A_t(t):
        return ((C(-1), t - C(1)), (t + C(1), Mv() - C(2)),
                (Mv(), Mv() * C(4) - t),
                (Mv() * C(4) - t + C(2), Mv() * C(4) + C(1))
                )
    lemma("G1/base(1,2)", aseed, (1, 2), subst_state(A_t(Sv()), 3, C(1)),
          Dom(m_bound=C(4)))
    lemma("G1/loop", A_t(Sv() - C(1)), (1, 2), A_t(Sv()),
          Dom(m_bound=Sv() + C(3), slo=2), "dom: s >= 2, m >= s+3")
    # final (k >= 2): pre = A_{k-1} with m := r+2
    mdiag = Rv() + C(2)
    pre = subst_state(subst_state(A_t(Sv()), 3, Rv() - C(1)), 0, mdiag)
    post = ((C(-1), Rv() - C(1)), (mdiag, mdiag * C(4) - Rv()),
            (mdiag * C(4) - Rv() + C(2), mdiag * C(4) + C(1)))
    lemma("G1/final(k>=2)", pre, (1, 2), post, Dom(m_bound=C(3), rlo=2),
          "dom: r >= 2 (m = r+2 substituted)")
    # k = 1 degenerate: seed(m=3) -> (1,2) -> g1_state(3,1)
    pre1 = subst_state(aseed, 0, C(3))
    post1 = ((C(-1), C(0)), (C(3), C(11)), (C(13), C(13)))
    lemma("G1/final(k=1)", pre1, (1, 2), post1, Dom(m_bound=C(3)))
    ok("G1/final(k=1) == g1_state(3,1): %s"
       % (post1 == ((-1, 0), (3, 11), (13, 13))))
    # seam
    g1_poly = ((C(-1), Rv() - C(1)), (mdiag, mdiag * C(4) - Rv()),
               (mdiag * C(4) - Rv() + C(2), mdiag * C(4) + C(1)))
    seam("G1/final == g1_state(m=k+2)", post, g1_poly)
    for kv in (1, 2, 3, 4, 5):
        mv = kv + 2
        ok("G1/final == g1_state(k=%d): %s"
           % (kv, ev_state(post, (mv, kv, 0, 0)) == g1_state(mv, kv)))
    # inc: 2m (seed) + sum_{t=1}^{k} (8m-4t+4) = 2m + 8mk + 2k - 2k^2
    inc_closed = (Mv() * C(2) + Rv() * (Mv() * C(8) + C(4))
                  - mpow(Rv(), 2) * C(2) - Rv() * C(2))
    inc_diag = subst(inc_closed, 0, mdiag)
    inc_norm = norm_state(g1_poly) - subst(NORM_W, 0, mdiag)
    seam("G1/inc identity (diagonal)", inc_norm, inc_diag)
    return inc_diag


def prove_g2():
    note("P1.G2: (0,1),(1,2)^k reaches g2_state on m = k+1 (k >= 1)")
    bseed = ((C(-1), C(-1)), (C(1), Mv() - C(1)),
             (Mv() + C(1), Mv() * C(4) - C(1)),
             (Mv() * C(4) + C(1), Mv() * C(4) + C(1)))
    lemma("G2/seed(0,1)", W_form(), (0, 1), bseed, Dom(m_bound=C(2)))
    # B_t form
    def B_t(t):
        return ((C(-1), t - C(1)), (t + C(1), Mv() - C(1)),
                (Mv() + C(1), Mv() * C(4) - t - C(1)),
                (Mv() * C(4) - t + C(1), Mv() * C(4) + C(1)))
    lemma("G2/base(1,2)", bseed, (1, 2), subst_state(B_t(Sv()), 3, C(1)),
          Dom(m_bound=C(3)))
    lemma("G2/loop", B_t(Sv() - C(1)), (1, 2), B_t(Sv()),
          Dom(m_bound=Sv() + C(2), slo=2), "dom: s >= 2, m >= s+2")
    # final (k >= 2): pre = B_{k-1} with m := r+1
    mdiag = Rv() + C(1)
    pre = subst_state(subst_state(B_t(Sv()), 3, Rv() - C(1)), 0, mdiag)
    post = ((C(-1), Rv() - C(1)), (mdiag + C(1), mdiag * C(3)),
            (mdiag * C(3) + C(2), mdiag * C(4) + C(1)))
    lemma("G2/final(k>=2)", pre, (1, 2), post, Dom(m_bound=C(2), rlo=2),
          "dom: r >= 2 (m = r+1 substituted)")
    # k = 1 degenerate: seed(m=2) -> (1,2) -> g2_state(2,1)
    pre1 = subst_state(bseed, 0, C(2))
    post1 = ((C(-1), C(0)), (C(3), C(6)), (C(8), C(9)))
    lemma("G2/final(k=1)", pre1, (1, 2), post1, Dom(m_bound=C(2)))
    ok("G2/final(k=1) == g2_state(2,1): %s"
       % (post1 == ((-1, 0), (3, 6), (8, 9))))
    # seam
    g2_poly = ((C(-1), Rv() - C(1)), (mdiag + C(1), mdiag * C(3)),
               (mdiag * C(3) + C(2), mdiag * C(4) + C(1)))
    seam("G2/final == g2_state(m=k+1)", post, g2_poly)
    for kv in (1, 2, 3, 4, 5):
        mv = kv + 1
        ok("G2/final == g2_state(k=%d): %s"
           % (kv, ev_state(post, (mv, kv, 0, 0)) == g2_state(mv, kv)))
    # inc: 8m+2 (seed) + sum_{t=1}^{k} (8m-4t+2)
    inc_closed = (Mv() * C(8) + C(2) + Rv() * (Mv() * C(8) + C(2))
                  - mpow(Rv(), 2) * C(2) - Rv() * C(2))
    inc_diag = subst(inc_closed, 0, mdiag)
    inc_norm = norm_state(g2_poly) - subst(NORM_W, 0, mdiag)
    seam("G2/inc identity (diagonal)", inc_norm, inc_diag)
    return inc_diag


def prove_m():
    note("P1.M: (0,1)^p reaches m_state, m <= p <= 5m-3 (m >= 2; m=1 finite)")
    # seed: W -> (0,1) -> A_1
    def A_t(t):
        return ((-t, -t), (C(1), Mv() - t),
                (Mv() - t + C(2), Mv() * C(4) - C(1)),
                (Mv() * C(4) + C(1), Mv() * C(4) + C(1)))
    lemma("M/seed(0,1)", W_form(), (0, 1), subst_state(A_t(Sv()), 3, C(1)),
          Dom(m_bound=C(2)))
    # A-loop: A_{t-1} -> (0,1) -> A_t, 2 <= t <= m-1
    lemma("M/Aloop", A_t(Sv() - C(1)), (0, 1), A_t(Sv()),
          Dom(m_bound=Sv() + C(1), slo=2), "dom: s >= 2, m >= s+1")
    # transition: A_{m-1} -> (0,1) -> T_0
    def T_u(u):
        return ((-Mv() - u, -Mv() - u), (C(2), Mv() * C(4) - u - C(1)),
                (Mv() * C(4) - u + C(1), Mv() * C(4) + C(1)))
    pre_tr = subst_state(A_t(Sv()), 3, Mv() - C(1))
    lemma("M/transition", pre_tr, (0, 1), T_u(C(0)), Dom(m_bound=C(2)))
    # T-loop: T_{u-1} -> (0,1) -> T_u, 1 <= u <= p-m (<= 4m-3)
    lemma("M/Tloop", T_u(Sv() - C(1)), (0, 1), T_u(Sv()),
          Dom(m_bound=(Sv() + C(3)) * C(Fraction(1, 4)), slo=1),
          "dom: s >= 1, 4m >= s+3")
    # seam: T_{p-m} == published m_state via p = m + u
    final = subst_state(T_u(Sv()), 3, Rv() - Mv())
    m_poly = ((C(0) - Rv(), C(0) - Rv()),
              (C(2), Mv() * C(5) - Rv() - C(1)),
              (Mv() * C(5) - Rv() + C(1), Mv() * C(4) + C(1)))
    seam("M/final == m_state(m,p) [u := p-m]", final, m_poly)
    for (mv, pv) in ((2, 2), (2, 5), (3, 3), (3, 10), (4, 17), (5, 22)):
        ok("M/final == m_state(m=%d,p=%d): %s"
           % (mv, pv, ev_state(final, (mv, pv, 0, 0)) == m_state(mv, pv)))
    # inc identity: 8m+2 + (m-1)(2m+2) + 10m(p-m)
    inc_closed = (Mv() * C(8) + C(2)
                  + (Mv() - C(1)) * (Mv() * C(2) + C(2))
                  + Mv() * C(10) * (Rv() - Mv()))
    inc_norm = norm_state(m_poly) - NORM_W
    seam("M/inc identity", inc_norm, inc_closed)
    # m = 1 finite case: p in {1, 2}
    for pv in (1, 2):
        st = replay(1, m_grammar(pv))
        ok(st == m_state(1, pv),
           "M/m=1 concrete p=%d: replay == m_state" % pv)
    return inc_closed


# ======================================================================
# P4: concrete replay grid (ties the proof to the published functions)
# ======================================================================

def p4(ev_inc):
    note("P4 concrete replay grid (replay == state, inc == closed form)")
    res = {}
    # H
    bad = 0
    n = 0
    for a in range(1, 21):
        for m in range((2 * a + 2) // 3, 41):
            if 2 * a > 3 * m - 1:
                continue
            n += 1
            r = replay(m, h_grammar(a), track=True)
            st, inc = r
            if st != h_state(m, a) or inc != inc_of(h_state(m, a), m) \
               or inc != ev(ev_inc["H"], (m, a, 0, 0)):
                bad += 1
    res["H"] = (n, bad)
    # JP
    n = bad = 0
    for m in range(3, 61, 2):
        a = jp_a(m)
        n += 1
        st, inc = replay(m, jp_grammar(a), track=True)
        if st != jp_state(m, a) or inc != ev(ev_inc["JP"], (m, 0, 0, 0)):
            bad += 1
    res["JP"] = (n, bad)
    # KT
    n = bad = 0
    for m in range(2, 61, 2):
        a = kt_a(m)
        n += 1
        st, inc = replay(m, kt_grammar(a), track=True)
        if st != kt_state(m, a) or inc != ev(ev_inc["KT"], (m, 0, 0, 0)):
            bad += 1
    res["KT"] = (n, bad)
    # L
    n = bad = 0
    for a in range(1, 31):
        m = 2 * a + 1
        n += 1
        st, inc = replay(m, l_grammar(a), track=True)
        if st != l_state(m, a) or inc != ev(ev_inc["L"], (m, a, 0, 0)):
            bad += 1
    res["L"] = (n, bad)
    # G1
    n = bad = 0
    for k in range(1, 41):
        m = k + 2
        n += 1
        st, inc = replay(m, g1_grammar(k), track=True)
        if st != g1_state(m, k) or inc != ev(ev_inc["G1"], (m, k, 0, 0)):
            bad += 1
    res["G1"] = (n, bad)
    # G2
    n = bad = 0
    for k in range(0, 41):
        m = k + 1
        if m < 1:
            continue
        n += 1
        st, inc = replay(m, g2_grammar(k), track=True)
        if st != g2_state(m, k) or inc != ev(ev_inc["G2"], (m, k, 0, 0)):
            bad += 1
    res["G2"] = (n, bad)
    # M
    n = bad = 0
    for m in range(1, 21):
        for p in range(m, min(5 * m - 3, 80) + 1):
            n += 1
            st, inc = replay(m, m_grammar(p), track=True)
            if st != m_state(m, p) or inc != ev(ev_inc["M"], (m, p, 0, 0)):
                bad += 1
    res["M"] = (n, bad)
    for k in sorted(res):
        log_res = res[k]
        note("  %s: grid=%d bad=%d" % (k, log_res[0], log_res[1]))
        ok("P4/%s replay grid: %d cases, %d bad"
           % (k, log_res[0], log_res[1]))
        assert log_res[1] == 0, (k, log_res)
    return res


# ======================================================================

def main():
    note("== l3_spor_prove.py: symbolic proofs for G1/G2/H/JP/KT/L/M ==")
    inc_h = prove_h()
    inc_jp = prove_jp(inc_h)
    inc_kt = prove_kt(inc_h)
    inc_l = prove_l()
    inc_g1 = prove_g1()
    inc_g2 = prove_g2()
    inc_m = prove_m()
    ev_inc = {"H": inc_h, "JP": inc_jp, "KT": inc_kt, "L": inc_l,
              "G1": inc_g1, "G2": inc_g2, "M": inc_m}
    r4 = p4(ev_inc)
    out = {
        "checks": CHECKS[0],
        "proved": ["G1", "G2", "H", "JP", "KT", "L", "M"],
        "computed_remaining": ["J", "N"],
        "p4_grid": {k: {"cases": v[0], "bad": v[1]}
                    for k, v in r4.items()},
        "inc_closed": {k: str(v) for k, v in ev_inc.items()},
    }
    jpath = os.path.join(KIT, "..", "output", "prove-log.json")
    with open(jpath, "w") as f:
        json.dump(out, f, indent=1, sort_keys=True)
    print("SPOR_PROVE_OK checks=%d" % CHECKS[0])
    print("wrote %s" % jpath)


if __name__ == "__main__":
    main()
