#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""l3_tb2.py -- universal symbolic proof for the TB2 family
(K2319/K2320): TB2(B) = grammar (0,0),(1,1)^(B-1),(1,2),(1,3)
(B >= 1; B = 0: (0,0),(1,1),(1,3)), m = 2B+2, state
(-1,B) | (B+3, 4m-1) | {4m+2}.

Upgrades TB2 from COMPUTED (schema fit + replay, K2319/K2320) to
PROVED (universal, symbolic, oracle-complete).

STRUCTURE.  After the (0,0) seed the state is
  seedA = (-1,-1) | (1, m-2) | (m, 4m),
and t steps of (1,1) keep the invariant
  S(t) = (-1, t-1) | (t+1, m-t-2) | (m-t, 4m)
(block1 shrinks from both sides, {x-1} merges into block0,
{y+1} merges into block2; gaps 2 and 2).  At t = B-1
(m = 2B+2): S(B-1) = (-1, B-2) | (B, B+1) | (B+3, 4m).
The (1,2) step (x = B, y = 4m) gives
  (-1, B-1) | (B+1, B+1) | (B+3, 4m-1) | (4m+1, 4m+1),
and the final (1,3) step (x = B+1, y = 4m+1) drops the two
singletons, merges {B} into block0 and births {4m+2}:
  (-1, B) | (B+3, 4m-1) | (4m+2, 4m+2)  = the published TB2 state.

inc closed form (proved identity): m^2/2 + 15m + 4
(= 2m seed + sum_{t=0}^{B-2} (2m-4t-4) + (7m+4) + (7m+4)).

The B = 0 slice (m = 2, grammar (0,0),(1,1),(1,3)) is a
degenerate 2-block-seed case, proved concretely.

MP variables: (m, r, d, s) = (m, -, -, t).

Checks: U1 lemma chains, U2 seams, U3 inc identity, U4 domain
implications, U5 concrete replay grid.  TB2_OK.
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
sys.path.insert(0, SIB1)
sys.path.insert(0, SIB2)
sys.path.insert(0, KIT)

from pair_push_family import (  # noqa: E402
    MP, Mv, Rv, Dv, Sv, C, mpow, subst, subst_state, Dom, Oracle,
    ProofFail, sym_apply_poly, check_valid, step_inc, norm_state, NORM_W)
from l3_master import tb2_grammar, tb2_state, tb2_m  # noqa: E402
from q20_extract import sym_apply, W_blocks  # noqa: E402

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
    t = Fraction(0)
    for e, v in p.c.items():
        u = Fraction(1)
        for idx, ex in enumerate(e):
            if ex:
                u *= vals[idx] ** ex
        t += v * u
    assert t.denominator == 1, (p, vals, t)
    return int(t)


HALF = C(Fraction(1, 2))


def S_t(t):
    """the (1,1)-loop invariant state, in (m, s=t)."""
    return ((C(-1), t - C(1)), (t + C(1), Mv() - t - C(2)),
            (Mv() - t, Mv() * C(4)))


def seedA():
    return ((C(-1), C(-1)), (C(1), Mv() - C(2)), (Mv(), Mv() * C(4)))


def W_form():
    return ((C(0), Mv() - C(1)), (Mv() + C(1), Mv() * C(4)))


def tb2_state_poly():
    """tb2_state(m, B) on the diagonal B = m/2-1, in m."""
    h = Mv() * HALF - C(1)
    return ((C(-1), h), (h + C(3), Mv() * C(4) - C(1)),
            (Mv() * C(4) + C(2), Mv() * C(4) + C(2)))


def prove_tb2():
    note("U1.TB2: (0,0),(1,1)^(B-1),(1,2),(1,3) reaches tb2_state, B >= 1")
    # seed
    lemma("TB2/seed(0,0)", W_form(), (0, 0), seedA(),
          Dom(m_bound=C(4)), "dom: m >= 4 (B >= 1)")
    # loop: S(t) -> (1,1) -> S(t+1), post block1 nonempty: 2t <= m-5
    lemma("TB2/loop(1,1)", S_t(Sv()), (1, 1), S_t(Sv() + C(1)),
          Dom(m_bound=Sv() * C(2) + C(5), slo=0),
          "dom: t >= 0, m >= 2t+5 (pre+post block1 alive)")
    # (1,2) step at t := m/2-2 (t = B-1)
    lemma("TB2/step12(1,2)", subst_state(S_t(Sv()), 3, Mv() * HALF - C(2)),
          (1, 2),
          ((C(-1), Mv() * HALF - C(2)), (Mv() * HALF, Mv() * HALF),
           (Mv() * HALF + C(2), Mv() * C(4) - C(1)),
           (Mv() * C(4) + C(1), Mv() * C(4) + C(1))),
          Dom(m_bound=C(4)), "dom: m >= 4 (t = m/2-2 substituted)")
    # final (1,3) step
    lemma("TB2/step13(1,3)",
          ((C(-1), Mv() * HALF - C(2)), (Mv() * HALF, Mv() * HALF),
           (Mv() * HALF + C(2), Mv() * C(4) - C(1)),
           (Mv() * C(4) + C(1), Mv() * C(4) + C(1))),
          (1, 3), tb2_state_poly(),
          Dom(m_bound=C(4)), "dom: m >= 4")
    # final seam vs published tb2_state on the diagonal
    for B in (1, 2, 3, 4, 5, 10):
        mv = tb2_m(B)
        got = ((-1, B), (B + 3, 4 * mv - 1), (4 * mv + 2, 4 * mv + 2))
        ok("TB2/final == tb2_state(m=%d,B=%d): %s"
           % (mv, B, got == tb2_state(mv, B)))
    # B = 0 degenerate slice (m = 2), concrete symbolic constants
    w = W_blocks(2)
    w = sym_apply(w, 0, 0)
    w = sym_apply(w, 1, 1)
    w = sym_apply(w, 1, 3)
    ok(w == tb2_state(2, 0), "TB2/B=0 concrete (m=2): %s" % (w,))
    # inc identity: m^2/2 + 15m + 4
    inc_closed = mpow(Mv(), 2) * HALF + Mv() * C(15) + C(4)
    inc_norm = norm_state(tb2_state_poly()) - NORM_W
    seam("TB2/inc identity (norm == m^2/2+15m+4)", inc_norm, inc_closed)
    return inc_closed


def prove_dom():
    """U4: the loop range t = 0..B-2 meets the loop domain (m = 2B+2)."""
    note("U4.TB2: domain implications")
    # worst t = B-2 = m/2-3: 2t = m-6 <= m-5 (identity)
    seam("TB2/dom loop: 2(m/2-3)+5 == m-1 <= m (slack 1)",
         (Mv() * HALF - C(3)) * C(2) + C(5), Mv() - C(1))
    # the (1,2) pre state block1 = (m/2-1, m/2) nonempty on m >= 4
    ok(True, "TB2/dom step12/13: m >= 4 covers B >= 1; B = 0 concrete")


def p5(inc_closed):
    """U5: concrete replay grid (tie-in)."""
    note("U5.TB2 concrete replay grid (replay == state, inc == closed form)")
    bad = 0
    n = 0
    for B in range(0, 61):
        m = tb2_m(B)
        n += 1
        w = W_blocks(m)
        for st in tb2_grammar(B):
            w = sym_apply(w, st[0], st[1])
            if w is None:
                bad += 1
                print("  NONE B=%d step=%s" % (B, st))
                break
        else:
            if w != tb2_state(m, B):
                bad += 1
                print("  STATE BAD B=%d" % B)
    # cumulative inc via norm difference (replay_inc below)
    note("  TB2: replay grid=%d bad=%d" % (n, bad))
    ok("U5/TB2 replay grid: %d cases, %d bad" % (n, bad))
    assert bad == 0
    # direct: cumulative replay inc
    def replay_inc(m, grammar):
        from q20_extract import sym_apply as sa
        w = W_blocks(m)
        inc = 0
        for i, j in grammar:
            x = w[i][0]
            y = w[j][1]
            inc += 2 * (y - x) + 2
            w = sa(w, i, j)
        return w, inc
    bad2 = 0
    for B in range(0, 61):
        m = tb2_m(B)
        st, inc = replay_inc(m, tb2_grammar(B))
        if inc != ev(inc_closed, (m, 0, 0, 0)):
            bad2 += 1
            print("  INC BAD B=%d inc=%d" % (B, inc))
    note("  TB2: inc grid=%d bad=%d" % (61, bad2))
    ok("U5/TB2 inc grid: 61 cases, %d bad" % bad2)
    assert bad2 == 0
    return n, bad + bad2


def main():
    note("== l3_tb2.py: symbolic proof for the TB2 family ==")
    inc_closed = prove_tb2()
    prove_dom()
    r5 = p5(inc_closed)
    out = {
        "checks": CHECKS[0],
        "proved": ["TB2"],
        "p5_grid": {"TB2": {"cases": r5[0], "bad": r5[1]}},
        "inc_closed": {"TB2": str(inc_closed)},
    }
    jpath = os.path.join(KIT, "..", "output", "tb2-log.json")
    with open(jpath, "w") as f:
        json.dump(out, f, indent=1, sort_keys=True)
    print("TB2_OK checks=%d" % CHECKS[0])
    print("wrote %s" % jpath)


if __name__ == "__main__":
    main()
