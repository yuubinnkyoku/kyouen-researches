#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
diag_hi_hp_check.py -- High-precision (decimal, 60-digit) re-solve of the P5
crossover roots for the big-t corpus rows (t = 31687, 64902), plus float64
cross-references at small t.

Motivation (K3046 part 2): the float64 P5 solve shows third-order residuals
resid3/phi^3 that match the delta_3 law on the phi >= 1e-3 rows, but deviate
wildly on the big-t rows (phi <= 3.2e-5).  The window forms are O(phi), so a
float64 evaluation carries absolute error ~ eps*phi; the bisection root then
carries absolute error ~ eps, and r3 = resid3/phi^3 inherits noise ~ eps/phi^3,
which is ~3e-3 at t=31687 and ~3e-2 at t=64902 -- the same size as the observed
deviations.  This script re-solves those roots in 60-digit decimal arithmetic
to decide: (a) delta_3 law failure, or (b) float64 evaluation floor.

It also extracts empirical delta_4 = (r3 - d3)/phi at big t, where the
delta_5*phi contamination is 30-60x smaller than at t ~ 500-1200, and
cross-checks against the small-t gap/phi values.

Exactness: mu(s) = min_m |frac_bar(A_m - (2m+1)s/4 + 1/2)| is replicated at
high precision with A_m exact rational (w = (kappa - n) mod 4); crossover
constants c_i are exact in Q(sqrt2); d1c/d2/d3 use the same closed forms as
diag_hi_verify (mu exact QE, mu' exact one-sided slope); sin/cos/atan/pi via
Taylor series at prec 60.  Bisection to width < 1e-45.

Usage:
  python3 diag_hi_hp_check.py            # big-t rows, all 8 crossovers
  python3 diag_hi_hp_check.py --small    # + small-t cross-reference rows
"""
import os
import sys
from decimal import Decimal, getcontext, ROUND_FLOOR
from fractions import Fraction

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import diag_hi_verify as DV  # noqa: E402

getcontext().prec = 60
D = Decimal
ZERO, ONE = D(0), D(1)


# ------------------------------------------------------ decimal constants --

def d_atan_inv(t):
    """atan(1/t) by Taylor: sum (-1)^n x^(2n+1)/(2n+1), x = 1/t."""
    x = ONE / D(t)
    x2 = x * x
    term = x
    s = x
    n = 0
    while True:
        n += 1
        term = -term * x2
        add = term / (2 * n + 1)
        s += add
        if abs(add) < D(10) ** (-72):
            return s


PI = D(16) * d_atan_inv(5) - D(4) * d_atan_inv(239)
SQ2 = D(2).sqrt()          # correctly rounded at prec 60
PI4 = PI / 4


def d_sin(x):
    """sin(x) by Taylor (|x| <= pi/4 + O(phi) here)."""
    term = x
    s = x
    k = 0
    while True:
        k += 2
        term = -term * x * x / (k * (k + 1))
        s += term
        if abs(term) < D(10) ** (-72):
            return s


def d_cos(x):
    term = ONE
    s = ONE
    k = 0
    while True:
        k += 2
        term = -term * x * x / (k * (k - 1))
        s += term
        if abs(term) < D(10) ** (-72):
            return s


def frac_bar_dec(x):
    """Representative in (-1/2, 1/2] for decimal x."""
    y = x - x.to_integral_value(rounding=ROUND_FLOOR)
    if y > D("0.5"):
        y -= 1
    return y


def qe_dec(qe):
    """Exact Q(sqrt2) element -> decimal (a + b*sqrt2)."""
    return D(qe.a.numerator) / D(qe.a.denominator) + \
        D(qe.b.numerator) / D(qe.b.denominator) * SQ2


# ------------------------------------------------------- hp model of mu ----

def mu_hp(kmod8, n, s):
    """mu = min_m dev_m at high precision (replicates theory_mu exactly)."""
    w = DV.w_of(kmod8, n)
    best = None
    for m in range(4):
        Am = Fraction(((2 * m + 1) * w) % 4, 4)   # frac((2m+1)w/4), exact
        dev = frac_bar_dec(D(Am.numerator) / D(Am.denominator)
                           - D(2 * m + 1) * s / 4 + D("0.5")).copy_abs()
        if best is None or dev < best:
            best = dev
    return best


# ------------------------------------------------- hp closed forms ----------

def axis_AB_dec(cx, n, c):
    """(A, B, a', b') of the axis form sin(A phi) cos(B phi) at s* = c, decimal."""
    if cx == "b0":
        return 4 * c, D(4 * n), D(4), D(0)
    if cx == "c1":
        return 1 - c, D(4 * n + 1) + c, D(-1), D(1)
    if cx == "c2":
        return 2 * c, D(4 * n + 2), D(2), D(0)
    if cx == "c3":
        return 2 - 3 * c, D(4 * n + 2) + c, D(-3), D(1)
    if cx == "c4":
        return 3 * c - 1, D(4 * n + 3) - c, D(3), D(-1)
    if cx == "c5":
        return 2 - 2 * c, D(4 * n + 2) + 2 * c, D(-2), D(2)
    if cx == "c6":
        return c, D(4 * n + 4) - c, D(1), D(-1)
    if cx == "c7":
        return 4 - 4 * c, D(4 * n + 4), D(-4), D(0)
    raise ValueError(cx)


def axis_form_dec(s, phi, n, cx, c):
    A, B, ap, bp = axis_AB_dec(cx, n, c)
    return d_sin((A + ap * (s - c)) * phi) * d_cos((B + bp * (s - c)) * phi)


def diag_form_dec(s, phi, kmod8, n):
    return d_sin(phi) * d_sin(PI4 + 2 * phi * mu_hp(kmod8, n, s))


def solve_crossover_dec(phi, kmod8, n, cx, c):
    """Bisection in 60-digit decimal; returns s_c or None."""
    lo, hi = c - D("0.02"), c + D("0.02")

    def f(s):
        return diag_form_dec(s, phi, kmod8, n) - axis_form_dec(s, phi, n, cx, c)

    flo, fhi = f(lo), f(hi)
    if flo * fhi > 0:
        return None
    for _ in range(200):
        mid = (lo + hi) / 2
        fm = f(mid)
        if flo * fm <= 0:
            hi = mid
        else:
            lo = mid
            flo = fm
        if hi - lo < D(10) ** (-48):
            break
    return (lo + hi) / 2


# --------------------------------------------- hp shift-law coefficients ----

def shift_coeffs_dec(kmod8, n, cx):
    """(d1c, d2, d3) at high precision, same closed forms as the verifier."""
    c = qe_dec(DV.C_EXACT[cx])
    A, B, ap, bp = axis_AB_dec(cx, n, c)
    mu = qe_dec(DV.mu_at_constant(cx, kmod8, n))
    d1c = SQ2 * mu / ap
    d1 = SQ2 / ap
    side = ONE if ap > 0 else -ONE
    h = D(10) ** (-20)
    mup = (mu_hp(kmod8, n, c + side * h) - mu_hp(kmod8, n, c)) / (side * h)
    d2 = (2 * d1 * mu * mup - 2 * mu * mu - D(1) / 6
          + A * A / 6 + B * B / 2) / (SQ2 * ap)
    inner = 2 * mup * d2 - 4 * mu * mup * d1c - (D(4) / 3) * mu ** 3 - mu / 3
    d3 = (inner / SQ2 + d1c * (ap * (B * B / 2 + D(1) / 4)
                               + B * bp / SQ2)) / ap
    return c, d1c, d2, d3


def fourth_order_shift_dec(kmod8, n, cx):
    """(d1c, d2, d3, d4) at high precision.

    Fourth-order coefficient from the phi^5 balance (mu piecewise linear):
      diag  phi^5 = A0*[2 mu' d3 - 4 mu mu' d2 - 2 mu'^2 d1^2 - 4 mu^2 mu' d1
                       + (2/3) mu^4 - mu' d1/3 + mu^2/3 + 1/120]
      axis  phi^5 = a' d4 - d2[a'(A0^2+B0^2)/2 + A0 B0 b']
                         - d1^2[A0(a'^2+b'^2)/2 + B0 a' b']
                         + (A0^5 + 10 A0^3 B0^2 + 5 A0 B0^4)/120
      balance axis = diag solves for d4 (A0 = 1/sqrt2, d1 = d1c = sqrt2 mu/a').
    For the b0 family (b'=0, a'=4, B0=4n) the B0^4 part of d4 is
      [d2*B0^2/2 - 5 B0^4/(240 sqrt2)]/4 = (5/96) B0^4/sqrt2 + O(B0^2),
    matching the empirical delta_4 ~ 0.0369*B0^4 scaling.
    """
    c, d1c, d2, d3 = shift_coeffs_dec(kmod8, n, cx)
    A, B, ap, bp = axis_AB_dec(cx, n, c)
    A0 = SQ2 / 2
    mu = qe_dec(DV.mu_at_constant(cx, kmod8, n))
    side = ONE if ap > 0 else -ONE
    h = D(10) ** (-20)
    mup = (mu_hp(kmod8, n, c + side * h) - mu_hp(kmod8, n, c)) / (side * h)
    inner4 = (2 * mup * d3 - 4 * mu * mup * d2 - 2 * mup * mup * d1c * d1c
              - 4 * mu * mu * mup * d1c + (D(2) / 3) * mu ** 4
              - mup * d1c / 3 + mu * mu / 3 + ONE / 120)
    d4 = (A0 * inner4
          + d2 * (ap * (A0 * A0 + B * B) / 2 + A0 * B * bp)
          + d1c * d1c * (A0 * (ap * ap + bp * bp) / 2 + B * ap * bp)
          - (A0 ** 5 + 10 * A0 ** 3 * B * B + 5 * A0 * B ** 4) / 120) / ap
    return c, d1c, d2, d3, d4


def fifth_order_shift_dec(kmod8, n, cx):
    """(d1c, d2, d3, d4, d5) at high precision.

    Fifth-order coefficient from the phi^6 balance (mu piecewise linear):
      diag  phi^6 = A0*[2 mu' d4 - 4 mu mu' d3 - 4 mu'^2 d1 d2 - 4 mu^2 mu' d2
                       - 8 mu mu'^2 d1^2 - (8/3) mu^3 mu' d1 + (4/15) mu^5
                       - mu' d2/3 + (2/3) mu mu' d1 + (2/9) mu^3 + mu/60]
      axis  phi^6 = a' d5 - d3[a'(A0^2+B0^2)/2 + A0 B0 b']
                         - d1 d2[A0(a'^2+b'^2) + 2 B0 a' b']
                         - d1^3(a'^3 + 3 a' b'^2)/6
                         + d1[a'(A0^4+6A0^2 B0^2+B0^4)
                               + 4 A0 B0 (A0^2+B0^2) b']/24
      balance axis = diag solves for d5 (the Theta^7/5040 term is phi^7).
    """
    c, d1c, d2, d3, d4 = fourth_order_shift_dec(kmod8, n, cx)
    A, B, ap, bp = axis_AB_dec(cx, n, c)
    A0 = SQ2 / 2
    mu = qe_dec(DV.mu_at_constant(cx, kmod8, n))
    side = ONE if ap > 0 else -ONE
    h = D(10) ** (-20)
    mup = (mu_hp(kmod8, n, c + side * h) - mu_hp(kmod8, n, c)) / (side * h)
    inner5 = (2 * mup * d4 - 4 * mu * mup * d3 - 4 * mup * mup * d1c * d2
              - 4 * mu * mu * mup * d2 - 8 * mu * mup * mup * d1c * d1c
              - (D(8) / 3) * mu ** 3 * mup * d1c + (D(4) / 15) * mu ** 5
              - mup * d2 / 3 + (D(2) / 3) * mu * mup * d1c
              + (D(2) / 9) * mu ** 3 + mu / 60)
    d5 = (A0 * inner5
          + d3 * (ap * (A0 * A0 + B * B) / 2 + A0 * B * bp)
          + d1c * d2 * (A0 * (ap * ap + bp * bp) + 2 * B * ap * bp)
          + d1c ** 3 * (ap ** 3 + 3 * ap * bp * bp) / 6
          - d1c * (ap * (A0 ** 4 + 6 * A0 * A0 * B * B + B ** 4)
                   + 4 * A0 * B * (A0 * A0 + B * B) * bp) / 24) / ap
    return c, d1c, d2, d3, d4, d5


# --------------------------------------------------------------- driver ----

BIG_ROWS = [
    # (t, kmod8, band n) -- the 12 big-hit corpus records
    (31687, 4, 0), (31687, 6, 1), (31687, 0, 2), (31687, 2, 3),
    (31687, 4, 4), (31687, 6, 5),
    (64902, 0, 0), (64902, 2, 1), (64902, 4, 2), (64902, 6, 3),
    (64902, 0, 4), (64902, 2, 5),
]
SMALL_ROWS = [
    # float64 cross-references (P5 rows with negligible noise floor)
    (513, 0, 2), (732, 0, 2), (951, 0, 2),
    (951, 0, 4), (951, 2, 5), (965, 2, 1), (1191, 2, 2), (25, 6, 0),
]


def run_case(t, kmod8, n, cx, hp=True):
    phi = d_atan_inv(t) if hp else None
    c, d1c, d2, d3, d4, d5 = fifth_order_shift_dec(kmod8, n, cx)
    if hp:
        sc = solve_crossover_dec(phi, kmod8, n, cx, c)
        if sc is None:
            return None
        shift = sc - c
        r3 = (shift - d1c * phi - d2 * phi * phi) / phi ** 3
        gap_over_phi = (r3 - d3) / phi
        # empirical delta_5 = (gap/phi - d4)/phi  (constant per group up to O(phi))
        d5_emp = (gap_over_phi - d4) / phi
        return dict(t=t, k8=kmod8, n=n, cx=cx, sc=sc, shift=shift,
                    r3=r3, d3=d3, gap_over_phi=gap_over_phi, d4=d4,
                    d5_emp=d5_emp, d5=d5, phi=phi)
    # float64 path via the verifier itself
    phf = DV.solve_crossover(__import__("math").atan(1.0 / t), kmod8, n, cx)
    if phf is None:
        return None
    d1f, d2f, d3f = DV.third_order_shift(phf, kmod8, n, cx)
    cf = DV.C_EXACT[cx].f()
    r3f = ((phf - cf) - d1f * phf - 0)  # placeholder unused
    return phf


def main():
    print("diag_hi_hp_check: 60-digit decimal re-solve of P5 crossovers")
    print("pi check: pi - float(pi) =", str(PI - D(__import__('math').pi))[:12], "...")
    print("sqrt2 check:", str(SQ2)[:45])
    print()
    print("=== big-t rows (float64 deviation vs delta_3 law) ===")
    print("case                     s_c(60d, 30 shown)                    "
          "r3_hp        d3_hp      gap/phi = emp delta4 + delta5*phi"
          "   d4_pred   emp delta5   d5_pred")
    for (t, k8, n) in BIG_ROWS:
        for cx in ["b0", "c1", "c2", "c3", "c4", "c5", "c6", "c7"]:
            res = run_case(t, k8, n, cx)
            if res is None:
                continue
            print("t=%-6d k%%8=%d n=%d %s  %.30e  %+.6f  %+.6f  %+.4f"
                  "  %+.4f  %+.2f  %+.2f"
                  % (t, k8, n, cx, res["sc"], res["r3"], res["d3"],
                     res["gap_over_phi"], res["d4"], res["d5_emp"],
                     res["d5"]))
    print()
    print("=== small-t cross-references (60-digit; float64 noise floor < 1e-6) ===")
    for (t, k8, n) in SMALL_ROWS:
        for cx in (["b0"] if (t, k8, n) != (25, 6, 0) else ["b0", "c6"]):
            res = run_case(t, k8, n, cx)
            if res is None:
                continue
            print("t=%-6d k%%8=%d n=%d %s  r3_hp=%+.6f  d3_hp=%+.6f  "
                  "gap/phi=%+.4f  d4_pred=%+.4f  emp delta5=%+.2f  d5_pred=%+.2f"
                  % (t, k8, n, cx, res["r3"], res["d3"], res["gap_over_phi"],
                     res["d4"], res["d5_emp"], res["d5"]))


if __name__ == "__main__":
    main()
