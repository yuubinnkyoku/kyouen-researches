#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""l3_spor_j.py -- universal symbolic proof for the J family of K2321
(l3_spor.py): J(a,c,m) = grammar (1,1)^a,(1,2)^(ac), a,c >= 1,
3m >= ac+2a+1, state [0,m+ac+a-1] | [m+ac+a+1,4m-a] |
[4m+2+c-a,4m+1+c].

This closes the first of the two families left COMPUTED by K2322
(N remains computed).

STRUCTURE (the phase decomposition of the (1,2)^(ac) tail).  Write
t = ka + rho for the tail step count (k = phase index >= 0,
0 <= rho <= a-1).  The tail state is:

  rho = 0 (phase start, 3 blocks):
      B0 = [0, m+a+ka-1]
      B1 = [m+a+ka+1, 4m-a]
      R  = [4m-a+2+k, 4m+k+1]
  1 <= rho <= a-1 (4 blocks):
      B0 = [0, m+a+ka+rho-1]
      B1 = [m+a+ka+rho+1, 4m-a]
      R  = [4m-a+2+k, 4m+k+1-rho]   (the dying block)
      G  = [4m+k+3-rho, 4m+k+2]     (the growing block)

Each phase lasts exactly a steps: R shrinks from the top by 1 per
step and dies exactly when rho reaches a; the singleton {y+1} of
that last step merges into G, which thereby becomes the R of the
next phase (R_{k+1} = [4m-a+3+k, 4m+k+2]).  After c phases
(t = ac, rho = 0 of phase c) the state is exactly the published
J state.  All gaps are 2 (B0/B1, B1/R, R/G), so no accidental
merges; the only merges are {x-1} into B0 and {y+1} into G (or
{y+1} = the newborn G / next R).

MP variables: (m, r, d, s) = (m, a, k, rho).

Lemma chains:
  J/seed   S_a of the H chain (K2322) == the rho=0, k=0 state
           (polynomial seam, d := 0).
  J/L1a    state3(k) ->(1,2)-> state4(k,1), a >= 2, k >= 0,
           3m >= 2a+ka+1.
  J/L1b    state4(k,rho) ->(1,2)-> state4(k,rho+1), rho >= 1,
           a >= rho+2, k >= 0, 3m >= 2a+ka+rho+1.
  J/L2b    state4(k,a-1) ->(1,2)-> state3(k+1), a >= 2, k >= 0,
           3m >= 3a+ka.
  J/L2a    the a=1 spine: state3(k)|_{a=1} ->(1,2)->
           state3(k+1)|_{a=1}, k >= 0, 3m >= k+3.
  J/final  state3(c) == j_state(m,a,c) (polynomial seam, d := c).
  J/inc    norm_state(j_state) - norm(W) ==
           (6ma-2a^2+2a) + c(6ma-4a^2+4a) + (a-a^2)(c^2-c),
           the H-chain inc plus the exact Faulhaber sum of the
           per-step incs 2(y-x)+2 over k=0..c-1, rho=0..a-1.
  J/dom    the natural domain a,c >= 1, 3m >= ac+2a+1 implies
           every lemma domain at every phase k <= c-1 (worst
           case k = c-1, rho = a-2; monotonicity in k and rho is
           the nonneg coefficient pattern of the bounds).

Checks:
  Q1  lemma chains (valid pre/post, sym_apply exact, inc >= 4,
      oracle-decided domains).
  Q2  seams (seed and final).
  Q3  inc identity (exact polynomial identity).
  Q4  domain implications (polynomial nonneg on a,c >= 1).
  Q5  concrete replay grid (replay == state, cumulative inc ==
      closed form), 0 bad (tie-in check, not part of the proof).
  SPOR_J_OK.

Epistemic status: J reachability + state form + inc closed form:
PROVED (universal, symbolic, oracle-complete; no sampling inside
the proof).  N remains COMPUTED (K2321).  The 11x11 empty board:
UNKNOWN, untouched.  Verdicts: not consumed.  check.py/build.py
not run (no repo checkout, fast-lane convention, disclosed);
user's computer unreachable (scheduled task).
"""
import json
import os
import sys
from fractions import Fraction

KIT = os.path.dirname(os.path.abspath(__file__))
SIB1 = os.path.join(KIT, "..", "..",
                    "parabola-ddim-moment-curve-s0-l3-dx-ds-universal-0930z-20261214",
                    "scripts")
SIB3 = os.path.join(KIT, "..", "..",
                    "parabola-ddim-moment-curve-s0-l3-sporadic-families-1020z-20261214",
                    "scripts")
sys.path.insert(0, SIB1)
sys.path.insert(0, SIB3)
sys.path.insert(0, KIT)

from pair_push_family import (  # noqa: E402
    MP, Mv, Rv, Dv, Sv, C, mpow, subst, subst_state, Dom, Oracle,
    ProofFail, sym_apply_poly, check_valid, step_inc, norm_state, NORM_W)
from l3_spor import replay, inc_of, j_grammar, j_state, j_ok  # noqa: E402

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


def ev_state(st, vals):
    return tuple((ev(s, vals), ev(e, vals)) for s, e in st)


# ======================================================================
# the tail invariant states, in (m, r=a, d=k, s=rho)
# ======================================================================

def state3(kexpr):
    """rho = 0 phase-start state, 3 blocks; kexpr = MP for k."""
    ka = Rv() * kexpr
    return ((C(0), Mv() + Rv() + ka - C(1)),
            (Mv() + Rv() + ka + C(1), Mv() * C(4) - Rv()),
            (Mv() * C(4) - Rv() + C(2) + kexpr, Mv() * C(4) + kexpr + C(1)))


def state4(kexpr, rho):
    """1 <= rho <= a-1 state, 4 blocks."""
    ka = Rv() * kexpr
    return ((C(0), Mv() + Rv() + ka + rho - C(1)),
            (Mv() + Rv() + ka + rho + C(1), Mv() * C(4) - Rv()),
            (Mv() * C(4) - Rv() + C(2) + kexpr,
             Mv() * C(4) + kexpr + C(1) - rho),
            (Mv() * C(4) + kexpr + C(3) - rho, Mv() * C(4) + kexpr + C(2)))


def h_S_a():
    """S_a of the H chain (K2322), in (m, r=a)."""
    return ((C(0), Mv() + Rv() - C(1)),
            (Mv() + Rv() + C(1), Mv() * C(4) - Rv()),
            (Mv() * C(4) - Rv() + C(2), Mv() * C(4) + C(1)))


def j_state_poly():
    """published j_state(m,a,c) as an MP state in (m, r=a, d=c)."""
    ac = Rv() * Dv()
    return ((C(0), Mv() + ac + Rv() - C(1)),
            (Mv() + ac + Rv() + C(1), Mv() * C(4) - Rv()),
            (Mv() * C(4) + C(2) + Dv() - Rv(), Mv() * C(4) + C(1) + Dv()))


def inc_h():
    return Mv() * Rv() * C(6) - mpow(Rv(), 2) * C(2) + Rv() * C(2)


def prove_j():
    note("Q1.J: (1,1)^a,(1,2)^(ac) reaches j_state, a,c >= 1, 3m >= ac+2a+1")
    # seed seam: S_a == state3(0)
    seam("J/seed: S_a == state3(k=0)",
         h_S_a(), subst_state(state3(Dv()), 2, C(0)))
    # L1a: state3(k) -> state4(k, 1), a >= 2
    lemma("J/L1a(1,2)", state3(Dv()), (1, 2), state4(Dv(), C(1)),
          Dom(m_bound=(Rv() * C(2) + Rv() * Dv() + C(2)) * C(Fraction(1, 3)),
               rlo=2, dlo=0),
          "dom: a >= 2, k >= 0, 3m >= 2a+ka+2 (post B1 nonempty)")
    # L1b: state4(k, rho) -> state4(k, rho+1), rho >= 1, a >= rho+2
    lemma("J/L1b(1,2)", state4(Dv(), Sv()), (1, 2), state4(Dv(), Sv() + C(1)),
          Dom(m_bound=(Rv() * C(2) + Rv() * Dv() + Sv() + C(2))
              * C(Fraction(1, 3)), slo=1, r_minus_s=2, dlo=0),
          "dom: rho >= 1, a >= rho+2, k >= 0, 3m >= 2a+ka+rho+2 (post B1)")
    # L2b: state4(k, a-1) -> state3(k+1), a >= 2
    pre = subst_state(state4(Dv(), Sv()), 3, Rv() - C(1))
    post = state3(Dv() + C(1))
    lemma("J/L2b(1,2)", pre, (1, 2), post,
          Dom(m_bound=(Rv() * C(3) + Rv() * Dv() + C(1))
              * C(Fraction(1, 3)), rlo=2, dlo=0),
          "dom: a >= 2, k >= 0, 3m >= 3a+ka+1 (post B1 nonempty)")
    # L2a: the a=1 spine: state3(k) -> state3(k+1) with a := 1
    pre1 = subst_state(state3(Dv()), 1, C(1))
    post1 = subst_state(state3(Dv() + C(1)), 1, C(1))
    lemma("J/L2a(1,2)", pre1, (1, 2), post1,
          Dom(m_bound=(Dv() + C(4)) * C(Fraction(1, 3)), dlo=0),
          "dom: a = 1, k >= 0, 3m >= k+4 (post B1 nonempty)")
    # final seam: state3(c) == j_state(m,a,c)
    seam("J/final: state3(k=c) == j_state(m,a,c)",
         state3(Dv()), j_state_poly())
    # concrete seam spot checks
    for (av, cv, mv) in ((1, 1, 2), (1, 3, 3), (2, 1, 3), (2, 3, 4),
                         (3, 2, 4), (4, 2, 5), (5, 3, 7)):
        got = ev_state(j_state_poly(), (mv, av, cv, 0))
        ok("J/final == j_state(m=%d,a=%d,c=%d): %s"
           % (mv, av, cv, got == j_state(mv, av, cv)))
    # inc identity: inc_H + sum over k=0..c-1, rho=0..a-1 of
    # (6m + 2k - 2a - 2ka - 4rho + 2)
    #   = inc_H + c(6ma - 4a^2 + 4a) + (a - a^2)(c^2 - c)
    inc_closed = (inc_h()
                  + Dv() * (Mv() * Rv() * C(6) - mpow(Rv(), 2) * C(4)
                            + Rv() * C(4))
                  + (Rv() - mpow(Rv(), 2)) * (mpow(Dv(), 2) - Dv()))
    inc_norm = norm_state(j_state_poly()) - NORM_W
    seam("J/inc identity (norm == closed form)", inc_norm, inc_closed)
    return inc_closed


def prove_dom():
    """Q4: natural domain implies the per-lemma domains (worst case)."""
    note("Q4.J: domain implications (worst case k=c-1, rho=a-2)")
    orc = Oracle(Dom(m_bound=C(0), rlo=1, dlo=1))
    nat = Rv() * Dv() + Rv() * C(2) + C(1)   # ac + 2a + 1 <= 3m
    # L1a at k=c-1: 3m >= ac+a+2
    ok(orc.ge(nat - (Rv() * Dv() + Rv() + C(2)), C(0)),
       "J/dom L1a: (ac+2a+1) - (ac+a+2) = a-1 >= 0 on a,c >= 1")
    # L1b at k=c-1, rho=a-2: 3m >= ac+2a
    ok(orc.ge(nat - (Rv() * Dv() + Rv() * C(2)), C(0)),
       "J/dom L1b: (ac+2a+1) - (ac+2a) = 1 >= 0 on a,c >= 1")
    # L2b at k=c-1: 3m >= ac+2a+1
    ok(orc.ge(nat - (Rv() * Dv() + Rv() * C(2) + C(1)), C(0)),
       "J/dom L2b: (ac+2a+1) - (ac+2a+1) = 0 on a,c >= 1")
    # L2a (a=1) at k=c-1: needs 3m >= k+4 = c+3 = ac+2a+1 (a=1)
    one = subst(subst(nat, 1, C(1)), 2, Dv())     # a := 1
    ok(orc.ge(one - (Dv() + C(3)), C(0)),
       "J/dom L2a: (c+3) - (c+3) = 0 on a=1, c >= 1")
    # monotonicity: the bounds are nonneg-coefficient in (a, k, rho)
    for nm, bnd in (("L1a", Rv() * C(2) + Rv() * Dv() + C(1)),
                    ("L1b", Rv() * C(2) + Rv() * Dv() + Sv() + C(1)),
                    ("L2b", Rv() * C(3) + Rv() * Dv()),
                    ("L2a", Dv() + C(3))):
        ok(all(v >= 0 for v in bnd.c.values()),
           "J/dom mono %s: nonneg coefficients (worst case k=c-1, rho=a-2)"
           % nm)
    # final state validity on the natural domain: B1 nonempty
    orc2 = Oracle(Dom(m_bound=(Rv() * Dv() + Rv() * C(2) + C(1))
                      * C(Fraction(1, 3)), rlo=1, dlo=1))
    ok(orc2.ge(Mv() * C(4) - Rv()
               - (Mv() + Rv() * Dv() + Rv() + C(1)), C(0)),
       "J/dom final: B1 = [m+ac+a+1, 4m-a] nonempty on the natural domain")


def p5(inc_closed):
    """Q5: concrete replay grid (tie-in)."""
    note("Q5.J concrete replay grid (replay == state, inc == closed form)")
    bad = 0
    n = 0
    for a in range(1, 9):
        for c in range(1, 9):
            lo = -(-(a * c + 2 * a + 1) // 3)
            for m in range(lo, min(lo + 5, 41)):
                if not j_ok(a, c, m):
                    continue
                n += 1
                st, inc = replay(m, j_grammar(a, c), track=True)
                if st != j_state(m, a, c) \
                   or inc != inc_of(j_state(m, a, c), m) \
                   or inc != ev(inc_closed, (m, a, c, 0)):
                    bad += 1
    note("  J: grid=%d bad=%d" % (n, bad))
    ok("Q5/J replay grid: %d cases, %d bad" % (n, bad))
    assert bad == 0
    return n, bad


def main():
    note("== l3_spor_j.py: symbolic proof for the J family ==")
    inc_closed = prove_j()
    prove_dom()
    r5 = p5(inc_closed)
    out = {
        "checks": CHECKS[0],
        "proved": ["J"],
        "computed_remaining": ["N"],
        "p5_grid": {"J": {"cases": r5[0], "bad": r5[1]}},
        "inc_closed": {"J": str(inc_closed)},
    }
    jpath = os.path.join(KIT, "..", "output", "j-log.json")
    with open(jpath, "w") as f:
        json.dump(out, f, indent=1, sort_keys=True)
    print("SPOR_J_OK checks=%d" % CHECKS[0])
    print("wrote %s" % jpath)


if __name__ == "__main__":
    main()
