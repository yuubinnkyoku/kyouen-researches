#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
diag_hi_verify.py -- Theorem A' (diag hi-range exact window) verification kit.

Verifies, against the published slim corpus (633 records, 7 files):
  P0  regression: sweep_ray(544,173) reproduces the published hi-rays record
  P1  theory-window reconstruction: for every record, reconstruct the min-mu
      5-entry lattice window from (k, s*, kappa, band), take the exact bigint
      W = max(xspan, yspan), and compare sha256(str(W)) with the recorded
      Wdiag.sha256.  Also float-model check |model - Wdiag_over_m|/Wdiag_over_m
      vs the rf quantization floor.
  P2  structure: span of the reconstructed window == 1 (multiset-span-1
      lemma), mu-tie census, rung-set equality vs recorded diag_rungs.
  P3  verdict consistency: model W_best_diag < minTT  iff  recorded diag_beats
      (with TIGHT handling for sub-floor margins).
  P4  near-crossover audit: for records within 5e-3 of a crossover constant,
      the exact closed-form comparison (diag form vs axis family form)
      predicts the recorded winner (via recorded Wshadow sha vs Wdiag sha).
  P5  exact crossover solve: bisection on the closed forms gives s_c(phi,
      kappa, n mod 4, crossover); compare with the first-, second-, and
      third-order predictions (residual = O(phi^4)); see also
      diag_hi_hp_check.py for 60-digit big-t re-solves and the fourth-order
      law (float64 rows with phi < 1e-4 hit the evaluation noise floor).
  P6  determinism: two full runs of sweep_ray(544,173) give identical output.

Exact arithmetic: Q(sqrt2) class for the mu(c_i) tables; Fraction for
constants; python ints (bigint) for W; sha256 for W comparison.

Usage:
  python3 diag_hi_verify.py tables                    # P-tables (mu tables, d-table)
  python3 diag_hi_verify.py p0 [--data DIR] [--out F] # P0 regression + P6 determinism
  python3 diag_hi_verify.py all [--data DIR] [--kmax K] [--out PREFIX]
                                                      # P1..P5 over the corpus
  python3 diag_hi_verify.py one --data DIR --k K --t T # single-record debug

--data DIR: directory with the published slim corpus (7 jsonl files:
  sweep-16x5, sweep-38x12, sweep-710x226, tscan-rays, tscan-901-1400,
  tscan-big-hits from the 0421z/0520z kits; hi-rays from the 0952z K3044 kit).
  Can also be set via KTP_DATA_DIR. Output of `all` goes to PREFIX-verification.txt.
"""
import hashlib
import json
import math
import os
import sys
from fractions import Fraction

sys.set_int_max_str_digits(2_000_000)

BASE = os.path.dirname(os.path.abspath(__file__))
DATA = os.environ.get("KTP_DATA_DIR", "/home/user/work/data")
sys.path.insert(0, BASE)

from ray_sweep_gen import gpow, ipow, gmul, rf, sweep_ray  # noqa: E402

SQ2 = math.sqrt(2.0)

# ---------------------------------------------------------------- corpus ----

SLIM_FILES = [
    "sweep-16x5-slim.jsonl",
    "sweep-38x12-slim.jsonl",
    "sweep-710x226-slim.jsonl",
    "tscan-rays-slim.jsonl",
    "tscan-901-1400-slim.jsonl",
    "tscan-big-hits-slim.jsonl",
    "hi-rays-slim.jsonl",
]


def load_corpus():
    recs = []
    for fn in SLIM_FILES:
        path = os.path.join(DATA, fn)
        with open(path) as f:
            for line in f:
                line = line.strip()
                if line:
                    recs.append(json.loads(line))
    return recs


# ------------------------------------------------------------- Q(sqrt2) ----

class QE:
    """Exact element a + b*sqrt(2) of Q(sqrt2), a,b rational."""

    __slots__ = ("a", "b")

    def __init__(self, a=0, b=0):
        self.a = Fraction(a)
        self.b = Fraction(b)

    def __add__(s, o):
        return QE(s.a + o.a, s.b + o.b)

    def __sub__(s, o):
        return QE(s.a - o.a, s.b - o.b)

    def __neg__(s):
        return QE(-s.a, -s.b)

    def __mul__(s, o):
        return QE(s.a * o.a + 2 * s.b * o.b, s.a * o.b + s.b * o.a)

    def cmp(s, o):
        """sign(s - o) exactly."""
        A = s.a - o.a
        B = s.b - o.b
        if B == 0:
            return (A > 0) - (A < 0)
        r = A / B  # s-o = B*(r + sqrt2)
        if r >= 0:
            return 1 if B > 0 else -1
        # r < 0: r + sqrt2 > 0 iff |r| < sqrt2 iff r^2 < 2
        if r * r < 2:
            return 1 if B > 0 else -1
        return -1 if B > 0 else 1

    def floor(s):
        est = math.floor(float(s.a) + float(s.b) * 1.4142135623730951)
        lo = QE(est)
        while s.cmp(lo) < 0:
            est -= 1
            lo = QE(est)
        while s.cmp(lo + QE(1)) >= 0:
            est += 1
            lo = QE(est)
        return QE(est)

    def frac_bar(s):
        """Representative in (-1/2, 1/2]."""
        y = s - s.floor()
        if y.cmp(QE(Fraction(1, 2))) > 0:
            y = y - QE(1)
        return y

    def abs(s):
        return s if s.cmp(QE(0)) >= 0 else -s

    def f(s):
        return float(s.a) + float(s.b) * SQ2

    def __str__(s):
        if s.b == 0:
            return str(s.a)
        return "(%s + %s*sqrt2)" % (s.a, s.b)


def frac_bar(x):
    """Float version: representative in (-1/2, 1/2]."""
    y = x - math.floor(x)
    if y > 0.5:
        y -= 1.0
    return y


# ------------------------------------------------------- crossover model ----

# crossover constants (exact in Q(sqrt2))
C_EXACT = {
    "b0": QE(0, Fraction(1, 8)),
    "c1": QE(1) - QE(0, Fraction(1, 2)),
    "c2": QE(0, Fraction(1, 4)),
    "c3": QE(Fraction(2, 3)) - QE(0, Fraction(1, 6)),
    "c4": QE(Fraction(1, 3)) + QE(0, Fraction(1, 6)),
    "c5": QE(1) - QE(0, Fraction(1, 4)),
    "c6": QE(0, Fraction(1, 2)),
    "c7": QE(1) - QE(0, Fraction(1, 8)),
}
# first-order d-table: delta_i = d_i * mu(c_i) * phi + O(phi^2)
D_EXACT = {
    "b0": QE(0, Fraction(1, 4)),
    "c1": QE(0, -1),
    "c2": QE(0, Fraction(1, 2)),
    "c3": QE(0, Fraction(-1, 3)),
    "c4": QE(0, Fraction(1, 3)),
    "c5": QE(0, Fraction(-1, 2)),
    "c6": QE(0, 1),
    "c7": QE(0, Fraction(-1, 4)),
}
PHASES = [(0.0, 0.25), (0.25, 1 / 3), (1 / 3, 0.5), (0.5, 2 / 3),
          (2 / 3, 0.75), (0.75, 1.0)]


def phase_of(s):
    for i, (lo, hi) in enumerate(PHASES):
        if lo <= s < hi or (i == 5 and s == 1.0):
            return i
    raise ValueError("s* out of range: %r" % s)


def avals(p, s):
    """a-values (sorted a1<a2<a3<a4) per phase, from the K3045 offset table
    (a = 2 x nonzero coset offsets of Lambda = Z + {0, +-s*, +-2s*})."""
    if p == 0:
        return (2 * s, 4 * s, 2 - 4 * s, 2 - 2 * s)
    if p == 1:
        return (2 * s, 2 - 4 * s, 4 * s, 2 - 2 * s)
    if p == 2:
        return (2 - 4 * s, 2 * s, 2 - 2 * s, 4 * s)
    if p == 3:
        return (4 * s - 2, 2 - 2 * s, 4 - 4 * s, 4 * s)
    if p == 4:
        return (6 * s - 4, 2 - 2 * s, 4 - 4 * s, 4 * s)
    return (2 - 2 * s, 4 - 4 * s, 4 * s - 2, 2 * s)


def w_of(kmod8, n):
    """w = (kappa - n) mod 4, kappa = k/2; for even k, kappa mod 4 = kmod8/2."""
    return (kmod8 // 2 - (n % 4)) % 4


def A_of(m, w):
    """A_m = (2m+1)*w/4 mod 1 (float)."""
    return frac((2 * m + 1) * w / 4.0)


def devs_of(kmod8, n, s):
    """dev_m = |frac_bar(A_m - (2m+1)u + 1/2)|, u = s*/4.  Parity-free exact."""
    w = w_of(kmod8, n)
    u = s / 4.0
    return [abs(frac_bar(A_of(m, w) - (2 * m + 1) * u + 0.5)) for m in range(4)]


def rhos_of(kmod8, n, s):
    """Angle-position residues rho_m = frac((-1)^m (A_m - (2m+1)u))."""
    w = w_of(kmod8, n)
    u = s / 4.0
    return [frac((1 if m % 2 == 0 else -1) * (A_of(m, w) - (2 * m + 1) * u))
            for m in range(4)]


def theory_mu(kmod8, n, s):
    """mu = min_m dev_m (float, exact identity)."""
    return min(devs_of(kmod8, n, s))


def mu_tie(kmod8, n, s):
    vals = devs_of(kmod8, n, s)
    return sum(1 for v in vals if abs(v - min(vals)) < 1e-12)


# ---------------------------------------- theory window reconstruction ----
#
# Diag lattice (target 0), family m=0..3:
#   c_m = (2m+1)k/8 - (2m+1)s/4
#   even m: position p = c_m - r   (rung r)
#   odd  m: position p = r - c_m
#   residue rho_m = frac(q_m * u), u = s*/4, q = (-1,3,-5,7)
#   window: m* = argmin_m |frac_bar(rho_m + 1/2)| ; p1 = rho_{m*} - 1
#   entry of family m: p = rho_m + j_m with j_m in {-1,0} s.t. p in [p1,p1+1)
#   closing entry: family m*, p = rho_{m*}
#   rung: r = round(c_m - p) (even m) / round(c_m + p) (odd m)


def reconstruct_window(k, s, kmod8, n):
    """Return (rungs, positions, mu, m_star, ok, info)."""
    rho = rhos_of(kmod8, n, s)
    devs = [abs(frac_bar(rho[m] + 0.5)) for m in range(4)]
    m_star = min(range(4), key=lambda m: devs[m])
    mu = devs[m_star]
    p1 = rho[m_star] - 1.0
    entries = []  # (family, position)
    for m in range(4):
        if m == m_star:
            continue
        j = -1 if rho[m] >= rho[m_star] else 0
        p = rho[m] + j
        entries.append((m, p))
    entries.append((m_star, p1))
    entries.append((m_star, rho[m_star]))
    entries.sort(key=lambda e: e[1])
    rungs = []
    maxres = 0.0
    for m, p in entries:
        c_m = (2 * m + 1) * k / 8.0 - (2 * m + 1) * (n + s) / 4.0
        if m % 2 == 0:
            r = c_m - p
        else:
            r = c_m + p
        ri = int(round(r))
        rungs.append((m, ri))
        maxres = max(maxres, abs(r - ri))
    span = entries[-1][1] - entries[0][1]
    ok = maxres < 1e-6 and abs(span - 1.0) < 1e-9
    return rungs, [p for _, p in entries], mu, m_star, ok, dict(
        maxres=maxres, span=span, devs=devs, rho=rho)


def frac(x):
    return x - math.floor(x)


def window_W(k, t, rungs):
    """Exact bigint W = max(xspan, yspan) of the 5 lattice points.

    Generator (ray_sweep_gen.fam_) convention: for rung r,
      w = (t - i)^(2r),  npow = N^(k-r),  N = t^2+1
      (xa, ha) = (|w[1]*npow|, |w[0]*npow|)
    i.e. first-quadrant representative of N^k * e^(i*2r*phi).
    """
    N = t * t + 1
    xs = []
    ys = []
    for m, r in rungs:
        w = gpow((t, -1), 2 * r)
        npow = ipow(N, k - r)
        xs.append(abs(w[1] * npow))
        ys.append(abs(w[0] * npow))
    xspan = max(xs) - min(xs)
    yspan = max(ys) - min(ys)
    return max(xspan, yspan)


def sha_int(v):
    return hashlib.sha256(str(int(v)).encode()).hexdigest()


def sha_of(w, wdict):
    """Compute the sha of bigint w the way the record encodes it."""
    if wdict.get("encoding") == "hex":
        return hashlib.sha256(hex(int(w)).encode()).hexdigest()
    return hashlib.sha256(str(int(w)).encode()).hexdigest()


# ------------------------------------------------- closed forms (float) ----

def diag_form(s, phi, kmod8, n):
    """W_best_diag / (2 N^k): sin(phi) sin(pi/4 + 2 phi mu)."""
    mu = theory_mu(kmod8, n, s)
    return math.sin(phi) * math.sin(math.pi / 4 + 2 * phi * mu)


def axis_form(s, phi, kmod8, n, cx):
    """Competing axis family W / (2 N^k) at crossover cx, band n.

    Exact product forms from K3045 (vertex-cluster-windows-proof.md Sec 4):
      F_n  = 2N^k sin((1-s*)phi) cos((4n+1+s*)phi)
      E_n  = minTT cos((4n+2)phi),  minTT = 2N^k sin(a_2 phi)
      G_n  = 2N^k sin((2-3s*)phi) cos((4n+2+s*)phi)
      J_n  = 2N^k sin((3s*-1)phi) cos((4n+3-s*)phi)
      H_n  = minTT cos((4n+2+2s*)phi)
      H'_n = 2N^k sin(s*phi) cos((4n+4-s*)phi)
      I_n  = minTT cos((4n+4)phi)
      ZS/D_n (ph0) = minTT cos(4n phi),  a_2 = 4s* in ph0
    a_2 per phase (K3042 six-phase table via K3045 offsets):
      ph0: 4s*  ph1: 2-4s*  ph2: 2s*  ph3: 2-2s*  ph4: 2-2s*  ph5: 4-4s*
    """
    if cx == "b0":
        return math.sin(4 * s * phi) * math.cos(4 * n * phi)
    if cx == "c1":    # F_n
        return math.sin((1 - s) * phi) * math.cos((4 * n + 1 + s) * phi)
    if cx == "c2":    # E_n
        return math.sin(2 * s * phi) * math.cos((4 * n + 2) * phi)
    if cx == "c3":    # G_n
        return math.sin((2 - 3 * s) * phi) * math.cos((4 * n + 2 + s) * phi)
    if cx == "c4":    # J_n
        return math.sin((3 * s - 1) * phi) * math.cos((4 * n + 3 - s) * phi)
    if cx == "c5":    # H_n
        return math.sin((2 - 2 * s) * phi) * math.cos((4 * n + 2 + 2 * s) * phi)
    if cx == "c6":    # H'_n
        return math.sin(s * phi) * math.cos((4 * n + 4 - s) * phi)
    if cx == "c7":    # I_n
        return math.sin((4 - 4 * s) * phi) * math.cos((4 * n + 4) * phi)
    raise ValueError(cx)


def solve_crossover(phi, kmod8, n, cx, lo=None, hi=None):
    """Bisection for s_c: diag_form(s) = axis_form(s) near c_i."""
    c = C_EXACT[cx].f()
    if lo is None:
        lo = c - 0.02
    if hi is None:
        hi = c + 0.02
    f = lambda s: diag_form(s, phi, kmod8, n) - axis_form(s, phi, kmod8, n, cx)
    flo, fhi = f(lo), f(hi)
    if flo * fhi > 0:
        return None
    for _ in range(200):
        mid = (lo + hi) / 2
        fm = f(mid)
        if flo * fm <= 0:
            hi = mid
            fhi = fm
        else:
            lo = mid
            flo = fm
        if hi - lo < 1e-15:
            break
    return (lo + hi) / 2


def first_order_shift(phi, kmod8, n, cx):
    """delta_1 = d_i * mu(c_i; kappa, n) * phi  (float, mu exact via QE)."""
    mu = mu_at_constant(cx, kmod8, n).f()
    return D_EXACT[cx].f() * mu * phi


def axis_AB(cx, n, c):
    """(A, B, a', b') of the axis form sin(A phi) cos(B phi), A,B linear in s*."""
    if cx == "b0":
        return (4 * c, 4 * n, 4.0, 0.0)
    if cx == "c1":
        return (1 - c, 4 * n + 1 + c, -1.0, 1.0)
    if cx == "c2":
        return (2 * c, 4 * n + 2, 2.0, 0.0)
    if cx == "c3":
        return (2 - 3 * c, 4 * n + 2 + c, -3.0, 1.0)
    if cx == "c4":
        return (3 * c - 1, 4 * n + 3 - c, 3.0, -1.0)
    if cx == "c5":
        return (2 - 2 * c, 4 * n + 2 + 2 * c, -2.0, 2.0)
    if cx == "c6":
        return (c, 4 * n + 4 - c, 1.0, -1.0)
    if cx == "c7":
        return (4 - 4 * c, 4 * n + 4, -4.0, 0.0)
    raise ValueError(cx)


def mu_slope(kmod8, n, s, side):
    """One-sided slope dmu/ds* (piecewise linear mu; side = sign(a'))."""
    h = 1e-7
    m0 = theory_mu(kmod8, n, s)
    m1 = theory_mu(kmod8, n, s + side * h)
    return (m1 - m0) / (side * h)


def second_order_shift(phi, kmod8, n, cx):
    """delta_2 such that s_c = c_i + (sqrt2*mu/a')*mu*phi*... :

    s_c = c_i + d1*mu*phi + delta_2*phi^2 + O(phi^3), with
      d1 = sqrt2/a',
      delta_2 = [2*d1*mu*mu' - 2*mu^2 - 1/6 + A^2/6 + B^2/2] / (sqrt2 * a')
    (A, B) = axis sin/cos arguments at c_i, mu' = one-sided dmu/ds*.
    Returns (d1, delta_2).
    """
    c = C_EXACT[cx].f()
    A, B, ap, _bp = axis_AB(cx, n, c)
    mu = mu_at_constant(cx, kmod8, n).f()
    d1 = SQ2 / ap
    mup = mu_slope(kmod8, n, c, 1.0 if ap > 0 else -1.0)
    d2 = (2 * d1 * mu * mup - 2 * mu * mu - 1.0 / 6.0
          + A * A / 6.0 + B * B / 2.0) / (SQ2 * ap)
    return d1, d2


def third_order_shift(phi, kmod8, n, cx):
    """Third-order coefficient d3 of s_c = c_i + d1c*phi + d2*phi^2 + d3*phi^3 + O(phi^4).

    phi^4 balance of the same expansion (mu piecewise linear, mu''=0):
      diag phi^4 = (1/sqrt2)(2*mu'*d2 - 4*mu*mu'*d1c - (4/3)*mu^3 - mu/3)
      axis phi^4 = a'*d3 - a'*d1c*(B^2/2 + 1/4) - A0*B*b'*d1c   (A0 = 1/sqrt2)
    => d3 = [(1/sqrt2)(2*mu'*d2 - 4*mu*mu'*d1c - (4/3)*mu^3 - mu/3)
             + d1c*(a'*(B^2/2 + 1/4) + B*b'/sqrt2)] / a'
    with d1c = sqrt2*mu/a' (coefficient of phi), d2 = second-order delta_2.
    """
    c = C_EXACT[cx].f()
    A, B, ap, bp = axis_AB(cx, n, c)
    mu = mu_at_constant(cx, kmod8, n).f()
    d1c = SQ2 * mu / ap
    _d1, d2 = second_order_shift(phi, kmod8, n, cx)
    mup = mu_slope(kmod8, n, c, 1.0 if ap > 0 else -1.0)
    inner = 2 * mup * d2 - 4 * mu * mup * d1c - (4.0 / 3.0) * mu ** 3 - mu / 3.0
    d3 = (inner / SQ2 + d1c * (ap * (B * B / 2.0 + 0.25) + B * bp / SQ2)) / ap
    return d1c, d2, d3


def mu_at_constant(cx, kmod8, n):
    """Exact QE mu(c_i; kmod 8, n mod 4).

    dev_m = |frac_bar(A_m - (2m+1)*c_i/4 + 1/2)|,
    A_m = (2m+1)*w/4, w = (kmod8//2 - n) mod 4.  Parity-free.
    """
    c = C_EXACT[cx]
    u = c * QE(Fraction(1, 4))
    w = (kmod8 // 2 - (n % 4)) % 4
    best = None
    for m in range(4):
        A = QE(Fraction((2 * m + 1) * w, 4))
        beta = A - QE(2 * m + 1) * u
        val = (beta + QE(Fraction(1, 2))).frac_bar().abs()
        if best is None or val.cmp(best) < 0:
            best = val
    return best


# ---------------------------------------------------------------- tables ----

def cmd_tables(out):
    lines = []
    lines.append("mu(c_i; kappa mod 8, n mod 4) exact tables -- Q(sqrt2) arithmetic")
    lines.append("mu = min_m |frac_bar(beta_m + 1/2)|, beta_m = A_m - (2m+1)*c_i/4")
    lines.append("A_m = frac((2m+1)*w/4), w = (kappa - n) mod 4, kappa = k/2 (parity-free)")
    lines.append("frac_bar: rep in (-1/2, 1/2].  w even <=> the single-band-constant form")
    lines.append("(kappa'/8 - n4/4 + q_m*c_i/4, q = (-1,3,-5,7)) is valid; w odd needs A_m.")
    lines.append("")
    for cx in ["b0", "c1", "c2", "c3", "c4", "c5", "c6", "c7"]:
        c = C_EXACT[cx]
        d = D_EXACT[cx]
        lines.append("=== %s = %s   (float %.15f)   d(%s) = %s ===" % (cx, c, c.f(), cx, d))
        for kmod8 in range(0, 8):
            for n4 in range(4):
                mu = mu_at_constant(cx, kmod8, n4)
                coef = d * mu
                lines.append("  kappa%%8=%d n%%4=%d  mu = %-40s [%.10f]  d*mu = %s  [%.10f]"
                              % (kmod8, n4, mu, mu.f(), coef, coef.f()))
        lines.append("")
    lines.append("")
    lines.append("sigma-pair census: mu(c_i; kappa, n) vs mu(1-c_i; kappa, n-1)")
    lines.append("(claim: equal iff w = (kappa-n) mod 4 is even; unequal for w odd)")
    pair_ok = pair_bad = 0
    for kmod8 in (0, 2, 4, 6):
        for n in range(4):
            w = (kmod8 // 2 - n) % 4
            for cx in ["b0", "c1", "c2", "c3", "c4", "c5", "c6", "c7"]:
                cxp = {"b0": "c7", "c1": "c6", "c2": "c5", "c3": "c4",
                       "c4": "c3", "c5": "c2", "c6": "c1", "c7": "b0"}[cx]
                m1 = mu_at_constant(cx, kmod8, n).f()
                m2 = mu_at_constant(cxp, kmod8, (n - 1) % 4).f()
                eq = abs(m1 - m2) < 1e-12
                if eq == (w % 2 == 0):
                    pair_ok += 1
                else:
                    pair_bad += 1
                    lines.append("  VIOLATION k%%8=%d n=%d %s: mu=%.8f vs mu'=%.8f (w=%d)"
                                 % (kmod8, n, cx, m1, m2, w))
    lines.append("  census: %d consistent, %d violations (expect 0)"
                 % (pair_ok, pair_bad))
    lines.append("")
    lines.append("first-order crossover shift: delta_i = d_i * mu(c_i) * phi + O(phi^2)")
    lines.append("d-table: b0:+sqrt2/4  c1:-sqrt2  c2:+sqrt2/2  c3:-sqrt2/3  "
                 "c4:+sqrt2/3  c5:-sqrt2/2  c6:+sqrt2  c7:-sqrt2/4")
    lines.append("(sigma pairs (n,s*)->(n-1,1-s*) flip sign; denominators 1,2,3,4)")
    lines.append("")
    lines.append("diag-lattice 6-phase residue/gap table (u = s*/4, residues rel B):")
    lines.append("  (0,1/3):   {3u, 7u, 1-5u, 1-u}      gaps (s*, 1-3s*, s*, s*)")
    lines.append("  (1/3,1/2): {3u, 1-5u, 7u, 1-u}     gaps (1-2s*, 3s*-1, 1-2s*, s*)")
    lines.append("  (1/2,4/7): {1-5u, 3u, 7u, 1-u}     gaps (2s*-1, s*, 1-2s*, s*)")
    lines.append("  (4/7,2/3): {7u-1, 1-5u, 3u, 1-u}   gaps (2-3s*, 2s*-1, 1-s*, 2s*-1)")
    lines.append("  (2/3,4/5): {1-5u, 7u-1, 3u, 1-u}   gaps (3s*-2, 1-s*, 1-s*, 1-s*)")
    lines.append("  (4/5,1):   {7u-1, 3u, 2-5u, 1-u}   gaps (1-s*, 2-2s*, s*-1, 2s*-1)")
    txt = "\n".join(lines) + "\n"
    if out:
        with open(out, "w") as f:
            f.write(txt)
    else:
        print(txt)


# -------------------------------------------------------------- P0 / P6 ----

def cmd_p0(out):
    lines = ["P0 regression: sweep_ray(544,173) vs published hi-rays record"]
    rec = None
    with open(os.path.join(DATA, "hi-rays-slim.jsonl")) as f:
        for line in f:
            r = json.loads(line)
            if r["k"] == 544 and r["t"] == 173:
                rec = r
                break
    assert rec is not None
    full = sweep_ray(544, 173)
    checks = []
    checks.append(("s", abs(full["s"] - rec["s"]) < 1e-15))
    checks.append(("eps", abs(full["eps"] - rec["eps"]) < 1e-18))
    checks.append(("phi", abs(full["phi"] - rec["phi"]) < 1e-18))
    checks.append(("kmod8", full["kmod8"] == rec["kmod8"]))
    checks.append(("tt_pair", full["tt_pair"] == rec["tt_pair"]))
    checks.append(("minTT_over_m", full["minTT_over_m"] == rec["minTT_over_m"]))
    checks.append(("Wshadow_over_m", full["Wshadow_over_m"] == rec["Wshadow_over_m"]))
    checks.append(("shadow_ratio", full["shadow_ratio"] == rec["shadow_ratio"]))
    checks.append(("Wdiag_over_m", full["Wdiag_over_m"] == rec["Wdiag_over_m"]))
    checks.append(("shadow_rungs", full["shadow_rungs"] == rec["shadow_rungs"]))
    checks.append(("diag_rungs(set)", sorted(map(tuple, full["diag_rungs"])) == sorted(map(tuple, rec["diag_rungs"]))))
    checks.append(("diag_beats", full["diag_beats"] == rec["diag_beats"]))
    checks.append(("shadow_beats", full["shadow_beats"] == rec["shadow_beats"]))
    checks.append(("verdict_pred", full["verdict_pred"] == rec["verdict_pred"]))
    checks.append(("Wdiag sha", hashlib.sha256(str(full["Wdiag"]).encode()).hexdigest()
                   == rec["Wdiag"]["sha256"]))
    checks.append(("Wshadow sha", hashlib.sha256(str(full["Wshadow"]).encode()).hexdigest()
                   == rec["Wshadow"]["sha256"]))
    checks.append(("minTT sha", hashlib.sha256(str(full["minTT"]).encode()).hexdigest()
                   == rec["minTT"]["sha256"]))
    for name, ok in checks:
        lines.append("  %-16s %s" % (name, "OK" if ok else "MISMATCH"))
    all_ok = all(ok for _, ok in checks)
    lines.append("  P0 overall: %s" % ("PASS" if all_ok else "FAIL"))
    # P6 determinism
    full2 = sweep_ray(544, 173)
    det = (json.dumps(full, sort_keys=True) == json.dumps(full2, sort_keys=True))
    lines.append("P6 determinism (two runs identical): %s" % ("OK" if det else "FAIL"))
    txt = "\n".join(lines) + "\n"
    if out:
        with open(out, "w") as f:
            f.write(txt)
    else:
        print(txt)


# ------------------------------------------------------------- P1..P5 ----

def near_crossovers(s):
    """List of crossover names within 5e-3 of s*."""
    out = []
    for cx, c in C_EXACT.items():
        if abs(s - c.f()) < 5e-3:
            out.append(cx)
    return out


def cmd_all(out_prefix, kmax=None):
    recs = load_corpus()
    recs.sort(key=lambda r: (r["k"], r["t"]))
    lines = []
    L = lines.append
    L("P1 theory-window reconstruction vs corpus (%d records, kmax=%s)"
      % (len(recs), kmax))
    L("per record: reconstruct min-mu window -> exact bigint W -> sha256")
    L("compare with recorded Wdiag.sha256 (strong exact-equality check)")
    L("")
    n_pass = n_fail = n_tie = 0
    fails = []
    ties = 0
    span_dev_max = 0.0
    model_dev_max = 0.0
    model_dev_worst = None
    p3_pass = p3_fail = p3_tight = 0
    p3_fails = []
    rung_set_eq = rung_set_ne = 0
    fallback = 0
    audit_rows = []
    solved = {}
    for idx, rec in enumerate(recs):
        k = rec["k"]
        if kmax is not None and k > kmax:
            continue
        t = rec["t"]
        s = rec["s"]
        kmod8 = rec["kmod8"]
        band = rec.get("band_n", math.floor(rec["s"]))
        s_star = rec["s_frac"]
        wd = rec["Wdiag"]
        if not rec["diag_rungs"]:
            fallback += 1
            continue
        rungs, pos, mu, m_star, ok, info = reconstruct_window(k, s_star, kmod8, band)
        span_dev_max = max(span_dev_max, abs(info["span"] - 1.0))
        if not ok:
            n_fail += 1
            fails.append(("RECONSTRUCT", k, t, info))
            continue
        if mu_tie(kmod8, band, s_star) > 1:
            ties += 1
        W = window_W(k, t, rungs)
        sha = sha_of(W, wd)
        rec_sha = wd["sha256"]
        eq = sha == rec_sha
        if eq:
            n_pass += 1
        else:
            n_fail += 1
            fails.append(("SHA", k, t, sha, rec_sha))
        # rung set equality (informational)
        my_set = sorted(set(r for _, r in rungs))
        rec_set = sorted(set(r[0] for r in rec["diag_rungs"]))
        if my_set == rec_set:
            rung_set_eq += 1
        else:
            rung_set_ne += 1
        # float model check
        phi = rec["phi"]
        model = 2.0 * math.sin(phi) * math.sin(math.pi / 4 + 2 * phi * mu)
        over_m = rec["Wdiag_over_m"]
        if over_m:
            dev = abs(model - over_m) / over_m
            floor = 2.0 ** -64 / over_m
            if dev > model_dev_max:
                model_dev_max = dev
                model_dev_worst = (k, t, dev, floor)
        # P3 verdict consistency
        minTT_m = rec["minTT_over_m"]
        if minTT_m:
            diff = over_m - minTT_m
            fl = 2.0 ** -64 / max(abs(over_m), abs(minTT_m))
            if abs(diff) < 10 * fl:
                p3_tight += 1
            else:
                pred = over_m < minTT_m
                if pred == rec["diag_beats"]:
                    p3_pass += 1
                else:
                    p3_fail += 1
                    p3_fails.append((k, t, pred, rec["diag_beats"], diff))
        # P4 near-crossover audit
        if band >= 0:
            for cx in near_crossovers(s_star):
                # exact closed-form comparison
                df = diag_form(s_star, phi, kmod8, band)
                af = axis_form(s_star, phi, kmod8, band, cx)
                pred_diag = df < af
                rec_diag = (rec["Wshadow"]["sha256"] == rec_sha)
                agree = pred_diag == rec_diag
                margin = (af - df) / max(af, df)
                audit_rows.append((k, t, band, cx, s_star, pred_diag, rec_diag,
                                  agree, margin))
                # P5 solve (once per (t, kmod8, band, cx))
                key = (t, kmod8, band, cx)
                if key not in solved:
                    sc = solve_crossover(phi, kmod8, band, cx)
                    solved[key] = sc
        if (idx + 1) % 100 == 0:
            L("  ... %d/%d processed (pass=%d fail=%d)" % (idx + 1, len(recs), n_pass, n_fail))
    L("P1 exact window sha: PASS=%d FAIL=%d (mu-ties=%d, fallback-records=%d)"
      % (n_pass, n_fail, ties, fallback))
    L("P2 span==1 max deviation: %.3e ; rung-set equality %d / (=%d + ne=%d)"
      % (span_dev_max, rung_set_eq, rung_set_eq, rung_set_ne))
    if model_dev_worst:
        L("P1 float-model max rel dev: %.3e at (k=%d,t=%d) [rf floor %.3e]"
          % (model_dev_max, model_dev_worst[0], model_dev_worst[1],
             model_dev_worst[3]))
    L("P3 verdict consistency: PASS=%d FAIL=%d TIGHT=%d" % (p3_pass, p3_fail, p3_tight))
    for f in p3_fails[:20]:
        L("  P3 FAIL: k=%d t=%d pred=%s rec=%s diff=%.3e" % f)
    if fails:
        L("P1 failures (first 20):")
        for f in fails[:20]:
            L("  %r" % (f,))
    L("")
    L("P4 near-crossover audit (|s*-c_i| < 5e-3): %d records" % len(audit_rows))
    n_agree = sum(1 for r in audit_rows if r[7])
    L("  exact-form winner prediction vs recorded winner: AGREE=%d DISAGREE=%d"
      % (n_agree, len(audit_rows) - n_agree))
    for r in audit_rows:
        k, t, band, cx, s_star, pd, rd, ag, mg = r
        c = C_EXACT[cx].f()
        lead = "L" if ((s_star < c) == pd) else "X"  # X = leading map wrong
        L("  k=%-6d t=%-5d n=%d %s s*=%.9f (c%+.2e) pred_diag=%s rec_diag=%s %s margin=%.3e"
          % (k, t, band, cx, s_star, s_star - c, pd, rd,
             "AGREE" if ag else "DISAGREE", mg))
    L("")
    L("P5 exact crossover solve (per (t, kappa mod 8, band, crossover)):")
    for key in sorted(solved, key=lambda x: (x[3], x[0])):
        t, kmod8, band, cx = key
        sc = solved[key]
        c = C_EXACT[cx].f()
        if sc is None:
            L("  t=%-6d k%%8=%d n=%d %s: NO SIGN CHANGE IN +-0.02" % (t, kmod8, band, cx))
            continue
        # first-, second-, third-order predictions at this phi
        phi = math.atan(1.0 / t)
        d1 = first_order_shift(phi, kmod8, band, cx)
        resid = (sc - c) - d1
        d1c, d2, d3 = third_order_shift(phi, kmod8, band, cx)
        r2 = resid / (phi * phi)
        resid3 = (sc - c) - d1c * phi - d2 * phi * phi
        r3 = resid3 / (phi ** 3)
        L("  t=%-6d k%%8=%d n=%d %s: s_c=%.12f  shift=%+.6e  1st=%+.6e  "
          "resid=%+.3e  resid/phi^2=%+.4f  d2_pred=%+.4f  "
          "resid3/phi^3=%+.4f  d3_pred=%+.4f  phi=%.3e"
          % (t, kmod8, band, cx, sc, sc - c, d1, resid, r2, d2, r3, d3, phi))
    txt = "\n".join(lines) + "\n"
    if out_prefix:
        with open(out_prefix + "-verification.txt", "w") as f:
            f.write(txt)
    else:
        print(txt)


def cmd_one(k, t):
    recs = load_corpus()
    rec = None
    for r in recs:
        if r["k"] == k and r["t"] == t:
            rec = r
            break
    if rec is None:
        print("record not found")
        return
    s = rec["s"]
    kmod8 = rec["kmod8"]
    band = rec.get("band_n", math.floor(rec["s"]))
    s_star = rec["s_frac"]
    print("k=%d t=%d band=%d kmod8=%d s*=%.12f phi=%.3e" % (k, t, band, kmod8, s_star, rec["phi"]))
    rungs, pos, mu, m_star, ok, info = reconstruct_window(k, s_star, kmod8, band)
    print("m*=%d mu=%.12f devs=%s" % (m_star, mu, ["%.9f" % d for d in info["devs"]]))
    print("positions: %s" % ["%.9f" % p for p in pos])
    print("span=%.12f maxres=%.3e ok=%s" % (info["span"], info["maxres"], ok))
    print("rungs (family,rung): %s" % rungs)
    print("recorded diag_rungs: %s" % rec["diag_rungs"])
    W = window_W(k, t, rungs)
    print("W sha: %s" % sha_of(W, rec["Wdiag"]))
    print("rec sha: %s" % rec["Wdiag"]["sha256"])
    print("match: %s" % (sha_of(W, rec["Wdiag"]) == rec["Wdiag"]["sha256"]))


def main():
    global DATA
    args = sys.argv[1:]
    if not args:
        print(__doc__)
        return
    if "--data" in args:
        i = args.index("--data")
        DATA = args[i + 1]
        args = args[:i] + args[i + 2:]
    out = None
    if "--out" in args:
        i = args.index("--out")
        out = args[i + 1]
        args = args[:i] + args[i + 2:]
    if args[0] == "tables":
        cmd_tables(out)
    elif args[0] == "p0":
        cmd_p0(out)
    elif args[0] == "all":
        kmax = None
        if "--kmax" in args:
            i = args.index("--kmax")
            kmax = int(args[i + 1])
        cmd_all(out, kmax)
    elif args[0] == "one":
        k = int(args[args.index("--k") + 1])
        t = int(args[args.index("--t") + 1])
        cmd_one(k, t)
    else:
        print(__doc__)


if __name__ == "__main__":
    main()
