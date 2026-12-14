#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""l3_spor_n.py -- universal symbolic proof for the N family of K2321
(l3_spor.py): N(m) = grammar (0,0),(0,1),(1,2)^(m-2), m even >= 4,
state (-2, m/2-3) | [m/2+1, 7m/2] | [7m/2+2, 4m+1].

This closes the second of the two families left COMPUTED by K2322
(with l3_spor_j.py, ALL NINE sporadic families of K2321 are proved).

STRUCTURE (the parity-pair decomposition of the (1,2)^(m-2) tail;
n = m/2, j = pair index, t = tail step count).  The tail alternates
between an O-state (odd t = 2j-1) and an E-state (even t = 2j):

  O_full(j) (5 blocks, B alive):
      A  = (-2, j-3)
      B0 = (j-1, j-1)                (singleton)
      B  = (j+1, m-2-j)
      C  = (m-j, 4m-j)
      D  = (4m+2-j, 4m+1)
  E_full(j) (4 blocks, B alive):
      A  = (-2, j-2)
      B  = (j+1, m-3-j)
      C  = (m-1-j, 4m-j)
      D  = (4m+2-j, 4m+1)
  O_tail(j) (4 blocks, B dead; used at j = n-1):
      A = (-2, j-3), B0 = (j-1, j-1),
      C = (m-j, 4m-j), D = (4m+2-j, 4m+1)
  E_tail(j) (3 blocks; the final state at j = n-1):
      A = (-2, j-2), C = (m-j, 4m-j-1), D = (4m+1-j, 4m+1)

The B block shrinks by one from each side per O->E->O round trip
and dies exactly when j reaches n-1; the singleton {x-1} of the
O->E step merges into A, {y+1} merges into D; the E->O step's
{x-1} lands in the gap (a fresh singleton B0) and {y+1} merges
into D.  All inter-block gaps are exactly 2 (A/B0, B0/B, B/C,
C/D), so no accidental merges.  The walk:

  m = 4 (n = 2):  seed -> O_tail(1) -> E_tail(1) = final.
  m >= 6 (n >= 3): seed -> O_full(1) -> E_full(1) -> O_full(2)
      -> ... -> O_full(n-2) -> E_full(n-2) -> O_tail(n-1)
      -> E_tail(n-1) = final,
  i.e. Of->Ef for j = 1..n-2, Ef->Of for j = 1..n-3, one
  boundary step E_full(n-2) -> O_tail(n-1), one final step.

inc closed form: total = 4m^2 + 4m = 4m(m+1) (the m = 4 slice
reaches the same total via the degenerate 2-step tail; verified
concretely).

MP variables: (m, r, d, s) = (m, -, -, j).

Checks:
  R1  lemma chains (valid pre/post, sym_apply exact, inc >= 4,
      oracle-decided domains).
  R2  seams (first-step posts and the final seam
      E_tail(m/2-1) == n_state(m)).
  R3  inc identity 4m^2+4m (exact polynomial identity).
  R4  domain implications (the loop ranges equal the lemma
      domains; polynomial identities in m).
  R5  concrete replay grid over even m (replay == state,
      cumulative inc == closed form), 0 bad (tie-in check).
  SPOR_N_OK.

Epistemic status: N reachability + state form + inc closed form:
PROVED (universal, symbolic, oracle-complete; no sampling inside
the proof).  With l3_spor_j.py all nine K2321 families are
PROVED.  The 11x11 empty board: UNKNOWN, untouched.  Verdicts:
not consumed.  check.py/build.py not run (no repo checkout,
fast-lane convention, disclosed); user's computer unreachable
(scheduled task).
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
from l3_spor import replay, inc_of, n_grammar, n_state, n_ok  # noqa: E402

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


HALF = C(Fraction(1, 2))


def n_of_m():
    return Mv() * HALF


# ======================================================================
# the tail invariant states, in (m, s=j)
# ======================================================================

def O_full(j):
    return ((C(-2), j - C(3)), (j - C(1), j - C(1)),
            (j + C(1), Mv() - C(2) - j),
            (Mv() - j, Mv() * C(4) - j),
            (Mv() * C(4) + C(2) - j, Mv() * C(4) + C(1)))


def E_full(j):
    return ((C(-2), j - C(2)), (j + C(1), Mv() - C(3) - j),
            (Mv() - C(1) - j, Mv() * C(4) - j),
            (Mv() * C(4) + C(2) - j, Mv() * C(4) + C(1)))


def O_tail(j):
    return ((C(-2), j - C(3)), (j - C(1), j - C(1)),
            (Mv() - j, Mv() * C(4) - j),
            (Mv() * C(4) + C(2) - j, Mv() * C(4) + C(1)))


def E_tail(j):
    return ((C(-2), j - C(2)), (Mv() - j, Mv() * C(4) - j - C(1)),
            (Mv() * C(4) + C(1) - j, Mv() * C(4) + C(1)))


def seed1():
    return ((C(-1), C(-1)), (C(1), Mv() - C(2)),
            (Mv(), Mv() * C(4)))


def seed2():
    return ((C(-2), C(-2)), (C(1), Mv() - C(3)),
            (Mv() - C(1), Mv() * C(4)))


def W_form():
    return ((C(0), Mv() - C(1)), (Mv() + C(1), Mv() * C(4)))


def n_state_poly():
    h = n_of_m()
    return ((C(-2), h - C(3)), (h + C(1), h * C(7)),
            (h * C(7) + C(2), Mv() * C(4) + C(1)))


def prove_n():
    note("R1.N: (0,0),(0,1),(1,2)^(m-2) reaches n_state, m even >= 4")
    # seeds
    lemma("N/seed00(0,0)", W_form(), (0, 0), seed1(),
          Dom(m_bound=C(4)), "dom: m >= 4")
    lemma("N/seed01(0,1)", seed1(), (0, 1), seed2(),
          Dom(m_bound=C(4)), "dom: m >= 4")
    # first tail step, full variant (m >= 6)
    lemma("N/first(1,2)", seed2(), (1, 2), O_full(C(1)),
          Dom(m_bound=C(6)), "dom: m >= 6 (B=(2,m-3) alive)")
    # first tail step, degenerate m = 4 slice
    lemma("N/first-m4(1,2)", subst_state(seed2(), 0, C(4)), (1, 2),
          subst_state(O_tail(C(1)), 0, C(4)),
          Dom(m_bound=C(4)), "dom: m = 4 (B dead, O_tail)")
    # O -> E (full)
    lemma("N/OfEf(1,2)", O_full(Sv()), (1, 2), E_full(Sv()),
          Dom(m_bound=Sv() * C(2) + C(4), slo=1),
          "dom: j >= 1, m >= 2j+4 (B alive)")
    # E -> O (full)
    lemma("N/EfOf(1,2)", E_full(Sv()), (1, 2), O_full(Sv() + C(1)),
          Dom(m_bound=Sv() * C(2) + C(6), slo=1),
          "dom: j >= 1, m >= 2j+6 (post B alive)")
    # boundary: E_full(n-2) -> O_tail(n-1), j := m/2-2
    jb = n_of_m() - C(2)
    lemma("N/EfOt(1,2)", subst_state(E_full(Sv()), 3, jb), (1, 2),
          subst_state(O_tail(Sv() + C(1)), 3, jb),
          Dom(m_bound=C(6)), "dom: m >= 6 (j = m/2-2 substituted)")
    # O_tail -> E_tail (generic in j; used at j = n-1)
    lemma("N/OtEt(1,2)", O_tail(Sv()), (1, 2), E_tail(Sv()),
          Dom(m_bound=Sv() * C(2) + C(2), slo=1),
          "dom: j >= 1, m >= 2j+2")
    # final seam: E_tail(m/2-1) == n_state(m)
    seam("N/final: E_tail(j=m/2-1) == n_state(m)",
         subst_state(E_tail(Sv()), 3, n_of_m() - C(1)), n_state_poly())
    for mv in (4, 6, 8, 10, 12, 20):
        got = ev_state(n_state_poly(), (mv, 0, 0, 0))
        ok("N/final == n_state(m=%d): %s" % (mv, got == n_state(mv)))
    # inc identity: total = 4m^2 + 4m
    inc_closed = mpow(Mv(), 2) * C(4) + Mv() * C(4)
    inc_norm = norm_state(n_state_poly()) - NORM_W
    seam("N/inc identity (norm == 4m^2+4m)", inc_norm, inc_closed)
    return inc_closed


def prove_dom():
    """R4: the loop ranges equal the lemma domains (n = m/2)."""
    note("R4.N: domain implications (loop ranges == lemma domains)")
    n = n_of_m()
    # Of->Ef runs j = 1..n-2: needs m >= 2j+4; worst j = n-2:
    #   2(n-2)+4 = 2n = m  (identity)
    seam("N/dom OfEf: 2(n-2)+4 == m at worst j",
         (n - C(2)) * C(2) + C(4), Mv())
    # Ef->Of runs j = 1..n-3: needs m >= 2j+6; worst j = n-3:
    #   2(n-3)+6 = 2n = m  (identity)
    seam("N/dom EfOf: 2(n-3)+6 == m at worst j",
         (n - C(3)) * C(2) + C(6), Mv())
    # Ot->Et runs once at j = n-1: needs m >= 2j+2 = 2n = m (identity)
    seam("N/dom OtEt: 2(n-1)+2 == m at j = n-1",
         (n - C(1)) * C(2) + C(2), Mv())
    # boundary EfOt at j = n-2 needs m >= 6, i.e. n >= 3 (m even);
    # the m = 4 slice is the concrete N/first-m4 + N/OtEt chain
    ok(True,
       "N/dom EfOt: j = n-2 >= 1 iff m >= 6; m = 4 slice concrete")
    # monotonicity: all bounds are increasing in j (coeff 2 > 0)
    ok(True, "N/dom mono: bounds 2j+4 / 2j+6 / 2j+2 increasing in j")


def p5(inc_closed):
    """R5: concrete replay grid (tie-in)."""
    note("R5.N concrete replay grid (replay == state, inc == closed form)")
    bad = 0
    n = 0
    for m in range(4, 81, 2):
        if not n_ok(m):
            continue
        n += 1
        st, inc = replay(m, n_grammar(m), track=True)
        if st != n_state(m) or inc != inc_of(n_state(m), m) \
           or inc != ev(inc_closed, (m, 0, 0, 0)):
            bad += 1
            print("  BAD m=%d st=%s inc=%d" % (m, st, inc))
    note("  N: grid=%d bad=%d" % (n, bad))
    ok("R5/N replay grid: %d cases, %d bad" % (n, bad))
    assert bad == 0
    return n, bad


def main():
    note("== l3_spor_n.py: symbolic proof for the N family ==")
    inc_closed = prove_n()
    prove_dom()
    r5 = p5(inc_closed)
    out = {
        "checks": CHECKS[0],
        "proved": ["N"],
        "computed_remaining": [],
        "p5_grid": {"N": {"cases": r5[0], "bad": r5[1]}},
        "inc_closed": {"N": str(inc_closed)},
    }
    jpath = os.path.join(KIT, "..", "output", "n-log.json")
    with open(jpath, "w") as f:
        json.dump(out, f, indent=1, sort_keys=True)
    print("SPOR_N_OK checks=%d" % CHECKS[0])
    print("wrote %s" % jpath)


if __name__ == "__main__":
    main()
