#!/usr/bin/env python3
# -*- coding: utf-8 -*-
r"""K2367 kit: tie-pair lambda-band certificate engine, domain-independent
(11x11 long lane, 2026-12-15).

Implements K2364 next-task (d) and K2366 next-task (d): a general,
independently verifiable exact-2-tie certificate engine for an arbitrary
lattice pair {q1, q2} and arbitrary rational witness shift lambda over a
parameterized domain (metallic half-plane H or box), cross-validated
against the published K2364 (tm2-log.json) and K2366 (band-log.json)
machine results, then applied to the 11x11 board {0..10}^2 as a band
census (new computed knowledge).

FRAMEWORK (exact arithmetic only: Fraction + Q(sqrt(D)); no floats).

  Pair {q1, q2} in Z^2, d = q2 - q1, g = gcd(d), dp = d/g, d2 = |d|^2,
  v = (-d_y, d_x), m = (q1+q2)/2.  For p in Z^2:
      B_p = v.(p - q1),   A_p = (p-q1).(p-q2) = |p-m|^2 - d2/4.
  Witness at shift lambda: s = m + lambda*v, R^2 = d2/4 + lambda^2*d2.
  DISK IDENTITY: |p-s|^2 - R^2 = A_p - 2*lambda*B_p  (every p, lambda).
  {q1, q2} is an exact 2-tie over domain D at shift lambda iff q1, q2
  in D and A_p - 2*lambda*B_p > 0 for every other p in D.

  ROW PARAMETERIZATION: B_p takes values t in g*Z; row t is
  p = p0(t) + b*dp (b in Z) with A_p = Ab2*b^2 + Ab1(t)*b + Ab0(t), an
  integer quadratic, and B_p = t constant.  The unconstrained real
  minimum of A on row t is exactly t^2/d2 - d2/4 (part A identity), so
  every row with a disk point lies in the REAL WINDOW
      [d2*(lam - sqrt(lam^2+1/4)), d2*(lam + sqrt(lam^2+1/4))]
  (integer surd floors).  For one-sided domains (feasible b <= Bfea(t),
  metallic H) rows whose parabola vertex lies above the real boundary
  (b*(t) >= br(t); a QS-linear comparison, one half-line) satisfy the
  tighter BOUNDARY WINDOW {t : A(t, br(t)) - 2*lam*t <= 0}, a QS-quadratic
  in t; a rational-enclosure superset window is computed and each row is
  then checked exactly.  Per row the feasible lattice minimum of A is
  O(1) (vertex neighbours + endpoints), so the band
      T_minus = max{A_p/(2B_p) : p in D, B_p < 0}   (origin-seeded),
      T_plus  = min{A_p/(2B_p) : p in D, B_p > 0}   (phi_+ termination)
  and the disk enumeration are exact and need only a handful of rows even
  for the huge metallic instances (the boundary window is tiny there;
  this is the structural improvement over re-running a disk sweep).

  Non-primitive d (g >= 2): intermediate segment points have A < 0, B = 0,
  so they lie strictly inside every witness disk: the band is empty for
  any convex domain containing the pair (part A).

  LAMBDA0-MARGIN (K2366): lambda0 = -(d2+16)/8, margin = q1.q2 -
  (d2+16)/4 gives lambda0 - (-q1.q2/2) = margin/2 identically for every
  pair (part A).  On the metallic domain the origin binds T_minus
  (ORIGIN-EDGE), hence lambda0 in band iff margin > 0; on the 11x11
  board this is measured, not assumed (B2).

PARTS
  selftests  surd floors, QS sign/floor, quadratic root windows vs brute;
             engine band vs brute on Board(6) (all 1176 pairs); engine
             disk scan vs independent column-wise brute on small
             metallic instances.
  part A     identities: disk, row, real-min, margin, midrow, Lagrange.
  part X1    K2364's 22 brute instances re-certified: exact tie/violator
             lists reproduced by the general engine (expected_metallic.json).
  part X2    K2366's 180 band rows reproduced: t_low/t_high/nonempty/
             lam0_in/margin (+ mirror amax_hi) exact match.
  part X3    K2366's 350 disk-scan rows: verdicts from the engine's own
             band; complete rows' tie/strict counts match exactly;
             incomplete rows verified by direct O(1) witnesses.
  part B1    11x11 board band census over all 7260 pairs (by g, det
             sign, witness existence, lambda0 membership) - new.
  part B2    board rates of the ORIGIN-EDGE and lambda0-MARGIN laws - new.
  part B3    measured cost: certificate row evaluations vs brute-force
             point evaluations on a fixed pair sample - new.

Output: TIECERT_OK checks=<N> failures=0 on stdout; JSON log on disk.
"""

import json
import os
import sys
from fractions import Fraction
from math import isqrt, gcd

CHECKS = 0
FAILS = []
ROW_CAP_TIGHT = 100100   # disk-scan row budget for non-VIOLATES verdicts
ROW_CAP_VIOL = 5100      # disk-scan row budget for VIOLATES verdicts
ROW_CAP_BAND = 400000     # band-scan row budget


def check(cond, msg):
    global CHECKS
    CHECKS += 1
    if not cond and len(FAILS) < 200:
        FAILS.append(msg)
    return bool(cond)


F = Fraction


def frac(q):
    if q is None:
        return None
    return [q.numerator, q.denominator]


# ---------------------------------------------------------------- surd floors

def floor_sqrt_expr(u, v, w, D):
    """floor((u + v*sqrt(D))/w) for integers, w > 0, D >= 0."""
    if v == 0:
        return u // w
    if v > 0:
        n = (u + isqrt(v * v * D)) // w
        while True:
            t = n * w - u
            if t <= 0 or t * t <= v * v * D:
                return n
            n += 1
    n = (u - isqrt(v * v * D)) // w
    while True:
        t = n * w - u
        if t <= 0 and t * t >= v * v * D:
            return n
        n -= 1


def ceil_root(X, disc, W):
    """smallest n with W*n >= X - sqrt(disc)  (W > 0, disc >= 0)."""
    n = (X - isqrt(disc)) // W - 1
    while True:
        t = W * n - X
        if t >= 0 or t * t <= disc:
            return n
        n += 1


def floor_root(X, disc, W):
    """largest n with W*n <= X + sqrt(disc)  (W > 0, disc >= 0)."""
    n = (X + isqrt(disc)) // W + 1
    while True:
        t = W * n - X
        if t <= 0 or t * t <= disc:
            return n
        n -= 1


# ---------------------------------------------------------------- Q(sqrt(D))

class QS:
    """x + y*sqrt(D), D a positive non-square int, x/y rational."""
    __slots__ = ("x", "y", "D")

    def __init__(self, x, y, D):
        self.x = F(x)
        self.y = F(y)
        self.D = D

    @staticmethod
    def rat(r, D):
        return QS(r, 0, D)

    def _co(self, o):
        return o if isinstance(o, QS) else QS.rat(o, self.D)

    def __add__(self, o):
        o = self._co(o)
        return QS(self.x + o.x, self.y + o.y, self.D)

    __radd__ = __add__

    def __neg__(self):
        return QS(-self.x, -self.y, self.D)

    def __sub__(self, o):
        return self + (-self._co(o))

    def __rsub__(self, o):
        return self._co(o) + (-self)

    def __mul__(self, o):
        o = self._co(o)
        return QS(self.x * o.x + self.y * o.y * self.D,
                  self.x * o.y + o.x * self.y, self.D)

    __rmul__ = __mul__

    def inv(self):
        den = self.x * self.x - self.y * self.y * self.D
        if den == 0:
            raise ZeroDivisionError("QS inverse of zero-like element")
        return QS(self.x / den, -self.y / den, self.D)

    def __truediv__(self, o):
        o = self._co(o)
        return self * o.inv()

    def __eq__(self, o):
        o = self._co(o)
        return self.D == o.D and self.x == o.x and self.y == o.y

    def sign(self):
        x, y, D = self.x, self.y, self.D
        if y == 0:
            return (x > 0) - (x < 0)
        if x == 0:
            return (y > 0) - (y < 0)
        if (x > 0) == (y > 0):
            return 1 if x > 0 else -1
        if x * x > y * y * D:
            return 1 if x > 0 else -1
        return -1 if x > 0 else 1


def qs_floor(z):
    x, y, D = z.x, z.y, z.D
    if y == 0:
        return x.numerator // x.denominator
    W = x.denominator * y.denominator
    u = x.numerator * (W // x.denominator)
    v = y.numerator * (W // y.denominator)
    return floor_sqrt_expr(u, v, W, D)


def qs_ceil(z):
    return -qs_floor(-z)


_SC = 10 ** 30


def qs_ub(z):
    """tight rational upper bound of x + y*sqrt(D)."""
    s = isqrt(z.D * _SC * _SC)
    if z.y >= 0:
        return z.x + z.y * F(s + 1, _SC)
    return z.x + z.y * F(s, _SC)


def qs_lb(z):
    return -qs_ub(-z)


# ---------------------------------------------------------------- geometry

def ext_gcd(a, b):
    old_r, r = a, b
    old_s, s = 1, 0
    old_t, t = 0, 1
    while r != 0:
        q = old_r // r
        old_r, r = r, old_r - q * r
        old_s, s = s, old_s - q * s
        old_t, t = t, old_t - q * t
    if old_r < 0:
        old_r, old_s, old_t = -old_r, -old_s, -old_t
    return old_s, old_t, old_r


class Pair:
    """Lattice pair {q1, q2} with row parameterization of the B coordinate."""

    def __init__(self, q1, q2):
        self.q1 = (int(q1[0]), int(q1[1]))
        self.q2 = (int(q2[0]), int(q2[1]))
        dx = self.q2[0] - self.q1[0]
        dy = self.q2[1] - self.q1[1]
        assert dx or dy
        self.d = (dx, dy)
        self.g = gcd(abs(dx), abs(dy))
        g = self.g
        self.dp = (dx // g, dy // g)
        self.dp2 = self.dp[0] ** 2 + self.dp[1] ** 2
        self.d2 = dx * dx + dy * dy
        self.v = (-dy, dx)
        s, t, gg = ext_gcd(-dy, dx)
        assert gg == g and (-dy) * s + dx * t == g
        self.u = (s, t)                    # v.u = g
        self.u2 = s * s + t * t
        self.dpu = self.dp[0] * s + self.dp[1] * t
        self.A00 = self.q1[0] * self.q2[0] + self.q1[1] * self.q2[1]
        self.lam0 = F(-(self.d2 + 16), 8)
        self.margin = F(self.A00) - F(self.d2 + 16, 4)

    def B_of(self, p):
        return self.v[0] * (p[0] - self.q1[0]) + self.v[1] * (p[1] - self.q1[1])

    def A_of(self, p):
        return ((p[0] - self.q1[0]) * (p[0] - self.q2[0])
                + (p[1] - self.q1[1]) * (p[1] - self.q2[1]))

    def row_quad(self, t):
        """A(p0(t) + b*dp) = Ab2*b^2 + Ab1*b + Ab0, integers."""
        k = t // self.g
        return (self.dp2,
                2 * k * self.dpu - self.g * self.dp2,
                k * k * self.u2 - k * self.g * self.dpu)

    def p0(self, t):
        k = t // self.g
        return (self.q1[0] + k * self.u[0], self.q1[1] + k * self.u[1])

    def point(self, t, b):
        p0 = self.p0(t)
        return (p0[0] + b * self.dp[0], p0[1] + b * self.dp[1])

    def b_of_point(self, t, p):
        p0 = self.p0(t)
        w = (p[0] - p0[0], p[1] - p0[1])
        return (w[0] * self.dp[0] + w[1] * self.dp[1]) // self.dp2


# ---------------------------------------------------------------- domains

class HalfPlane:
    """{p : h(p) >= 0} with h(p) = p_y - alpha*p_x, alpha = (-c+sqrt(c^2+4))/2.

    Requires h(dp) < 0 so per-row feasibility is b <= Bfea(t)."""
    kind = "halfplane"

    def __init__(self, c):
        self.c = c
        self.D = c * c + 4
        self.alpha = QS(F(-c, 2), F(1, 2), self.D)

    def h_qs(self, p):
        return QS(F(2 * p[1] + self.c * p[0], 2), F(-p[0], 2), self.D)

    def h_sign(self, p):
        """exact sign of 2*h(p) = a - b*sqrt(D), a = 2 p_y + c p_x, b = p_x."""
        a = 2 * p[1] + self.c * p[0]
        b = p[0]
        if b == 0:
            return (a > 0) - (a < 0)
        if a == 0:
            return -1 if b > 0 else 1
        if a > 0 and b < 0:
            return 1
        if a < 0 and b > 0:
            return -1
        if a * a > b * b * self.D:
            return 1 if a > 0 else -1
        return -1 if a > 0 else 1

    def prep(self, pair):
        self.pair = pair
        self.hq1 = self.h_qs(pair.q1)
        self.hu = self.h_qs(pair.u)
        self.hdp = self.h_qs(pair.dp)
        if not check(self.hdp.sign() < 0,
                     "hp: h(dp) < 0 required (c=%d)" % self.c):
            raise ValueError("halfplane needs h(dp) < 0")
        self.neg_hdp = -self.hdp
        g = pair.g
        # br(t) = (h(q1) + (t/g)*h(u)) / (-h(dp)) = beta1*t + beta0
        self.beta0 = self.hq1 / self.neg_hdp
        self.beta1 = self.hu / self.neg_hdp / g

    def br(self, t):
        return self.beta0 + self.beta1 * t

    def bfea(self, t):
        return qs_floor(self.br(t))


class Board:
    """Box {0..N}^2."""
    kind = "board"

    def __init__(self, N):
        self.N = N

    def prep(self, pair):
        pass

    def brange(self, pair, t):
        """feasible b interval on row t, or None if empty domain side."""
        p0 = pair.p0(t)
        N = self.N
        lo = None
        hi = None
        for c0, dc in ((p0[0], pair.dp[0]), (p0[1], pair.dp[1])):
            if dc == 0:
                if c0 < 0 or c0 > N:
                    return None
                continue
            if dc > 0:
                blo = -(c0 // dc)          # ceil((0-c0)/dc)
                bhi = (N - c0) // dc       # floor((N-c0)/dc)
            else:
                blo = -((c0 - N) // dc)    # ceil((N-c0)/dc)
                bhi = (0 - c0) // dc       # floor((0-c0)/dc)
            lo = blo if lo is None else max(lo, blo)
            hi = bhi if hi is None else min(hi, bhi)
        if lo is None:
            return None
        return (lo, hi)

    def trange(self, pair):
        """(min, max) of B_p over the board (attained at corners)."""
        N = self.N
        vs = [pair.v[0] * cx + pair.v[1] * cy
              for cx in (0, N) for cy in (0, N)]
        vq = pair.v[0] * pair.q1[0] + pair.v[1] * pair.q1[1]
        return min(vs) - vq, max(vs) - vq


def feas_range(pair, dom, t):
    if dom.kind == "board":
        return dom.brange(pair, t)
    return (None, dom.bfea(t))


# ---------------------------------------------------------------- row engine

def row_min_A(pair, t, lo, hi, stats=None):
    """(minA, [argmin b's]) of the upward integer quadratic A on row t
    over lattice b in [lo, hi] (None = unbounded side); None if empty."""
    Ab2, Ab1, Ab0 = pair.row_quad(t)
    cands = []
    if lo is not None:
        cands.append(lo)
    if hi is not None:
        cands.append(hi)
    vf = (-Ab1) // (2 * Ab2)
    for b in (vf, vf + 1):
        if (lo is None or b >= lo) and (hi is None or b <= hi):
            cands.append(b)
    if stats is not None:
        stats["rows"] += 1
        stats["evals"] += len(cands)
    best = None
    wits = []
    for b in cands:
        val = Ab2 * b * b + Ab1 * b + Ab0
        if best is None or val < best:
            best = val
            wits = [b]
        elif val == best and b not in wits:
            wits.append(b)
    if best is None:
        return None
    return best, sorted(wits)


def real_window(d2, lam):
    """integer superset window of rows with real-min(A) - 2*lam*t <= 0."""
    p, q = lam.numerator, lam.denominator
    S = 4 * p * p + q * q
    tlo = floor_sqrt_expr(2 * d2 * p, -d2, 2 * q, S)
    thi = floor_sqrt_expr(2 * d2 * p, d2, 2 * q, S)
    return tlo, thi


def rat_quad_window(a2, a1, a0):
    """integer window {t : a2 t^2 + a1 t + a0 <= 0} for rationals a2 > 0.
    Returns 'empty', None (degenerate, no pruning) or (r1, r2)."""
    den = a2.denominator * a1.denominator * a0.denominator
    A2 = a2.numerator * (den // a2.denominator)
    A1 = a1.numerator * (den // a1.denominator)
    A0 = a0.numerator * (den // a0.denominator)
    if A2 <= 0:
        return None
    disc = A1 * A1 - 4 * A2 * A0
    if disc < 0:
        return "empty"
    r1 = ceil_root(-A1, disc, 2 * A2)
    r2 = floor_root(-A1, disc, 2 * A2)
    return (r1, r2)


def A_br(pair, hp, t):
    """A at the real boundary point br(t) of row t, as QS."""
    Ab2, Ab1, Ab0 = pair.row_quad(t)
    br = hp.br(t)
    D = hp.D
    return (QS(Ab2, 0, D) * br * br + QS(Ab1, 0, D) * br
            + QS(Ab0, 0, D))


def hp_boundary_window(pair, hp, shift):
    """superset of {t : A(t, br(t)) - 2*shift*t <= 0} valid for t <= 0.
    Returns 'empty', None (degenerate) or (r1, r2)."""
    g = pair.g
    W0 = A_br(pair, hp, 0)
    Wg = A_br(pair, hp, g) - 2 * shift * g
    Wmg = A_br(pair, hp, -g) + 2 * shift * g
    c0 = W0
    c1 = (Wg - Wmg) / (2 * g)
    c2 = (Wg + Wmg - 2 * c0) / (2 * g * g)
    # enclosure valid on t <= 0:  lb = c2_lb t^2 + c1_ub t + c0_lb <= W(t)
    return rat_quad_window(qs_lb(c2), qs_ub(c1), qs_lb(c0))


def hp_vertex_halfline(pair, hp):
    """(side, tv): vertex b*(t) >= br(t) iff (t <= tv if side == 'le' else
    t >= tv); ('always'|'never', None)."""
    g, dp2, dpu = pair.g, pair.dp2, pair.dpu
    C0 = QS(F(g, 2), 0, hp.D) - hp.beta0
    C1 = hp.beta1 + QS(F(dpu, g * dp2), 0, hp.D)
    s1 = C1.sign()
    if s1 > 0:
        return ("le", qs_floor(C0 / C1))
    if s1 < 0:
        return ("ge", qs_ceil(C0 / C1))
    return ("always" if C0.sign() >= 0 else "never", None)


def hp_neg_rows(pair, hp, shift, row_cap):
    """rows t <= -g (t in gZ) that can contain a feasible point p with
    A_p - 2*shift*B_p <= 0.  None if the row set exceeds row_cap."""
    g = pair.g
    side, tv = hp_vertex_halfline(pair, hp)

    def bge(t):
        if side == "always":
            return True
        if side == "never":
            return False
        return t <= tv if side == "le" else t >= tv

    rows = set()
    bw = hp_boundary_window(pair, hp, shift)
    if bw == "empty":
        pass
    elif bw is None:
        return None
    else:
        r1, r2 = bw
        klo = -((-r1) // g)
        khi = min(-1, r2 // g)
        for k in range(klo, khi + 1):
            t = k * g
            if bge(t):
                rows.add(t)
    tlo, thi = real_window(pair.d2, shift)
    if side != "always":
        if side == "never":
            nlo, nhi = tlo, thi
        elif side == "le":
            nlo, nhi = max(tlo, tv + 1), thi
        else:
            nlo, nhi = tlo, min(thi, tv - 1)
        if nlo <= nhi:
            klo = -((-nlo) // g)
            khi = min(-1, nhi // g)
            for k in range(klo, khi + 1):
                rows.add(k * g)
    if len(rows) > row_cap:
        return None
    return sorted(rows)


# ---------------------------------------------------------------- disk scan

class _Cap(Exception):
    pass


def disk_scan(pair, dom, lam, row_cap, stats=None):
    """Exact enumeration of domain points in the closed witness disk at
    shift lam.  Returns (ties, strict, rows, complete); point lists are
    XY tuples sorted by construction order (caller sorts)."""
    g, d2 = pair.g, pair.d2
    p_, q_ = lam.numerator, lam.denominator
    ties = []
    strict = []
    rows = [0]

    def scan_row(t, lo, hi):
        Ab2, Ab1, Ab0 = pair.row_quad(t)
        A2 = Ab2 * q_
        A1 = Ab1 * q_
        A0 = Ab0 * q_ - 2 * p_ * t
        disc = A1 * A1 - 4 * A2 * A0
        if disc < 0:
            return
        rows[0] += 1
        if rows[0] > row_cap:
            raise _Cap()
        n1 = ceil_root(-A1, disc, 2 * A2)
        n2 = floor_root(-A1, disc, 2 * A2)
        if lo is not None and n1 < lo:
            n1 = lo
        if hi is not None and n2 > hi:
            n2 = hi
        for b in range(n1, n2 + 1):
            val = A2 * b * b + A1 * b + A0
            if val == 0:
                ties.append(pair.point(t, b))
            elif val < 0:
                strict.append(pair.point(t, b))
            else:
                check(False, "window point Q>0 t=%d b=%d" % (t, b))

    complete = True
    try:
        rng = feas_range(pair, dom, 0)
        if rng is not None:
            lo0, hi0 = rng
            if lo0 is None or hi0 is None or lo0 <= hi0:
                scan_row(0, lo0, hi0)
        tlo, thi = real_window(d2, lam)
        if dom.kind == "board":
            tlo_D, thi_D = dom.trange(pair)
            lo_t = max(tlo, g)
            hi_t = min(thi, thi_D)
            if lo_t <= hi_t:
                for k in range(-((-lo_t) // g), hi_t // g + 1):
                    t = k * g
                    rng = dom.brange(pair, t)
                    if rng is None or rng[0] > rng[1]:
                        continue
                    scan_row(t, rng[0], rng[1])
            lo_t = max(tlo, tlo_D)
            hi_t = min(thi, -g)
            if lo_t <= hi_t:
                for k in range(-((-lo_t) // g), hi_t // g + 1):
                    t = k * g
                    rng = dom.brange(pair, t)
                    if rng is None or rng[0] > rng[1]:
                        continue
                    scan_row(t, rng[0], rng[1])
        else:
            lo_t = max(tlo, g)
            if lo_t <= thi:
                for k in range(-((-lo_t) // g), thi // g + 1):
                    t = k * g
                    scan_row(t, None, dom.bfea(t))
            negrows = hp_neg_rows(pair, dom, lam, row_cap)
            if negrows is None:
                raise _Cap()
            for t in negrows:
                scan_row(t, None, dom.bfea(t))
    except _Cap:
        complete = False
    if stats is not None:
        stats["rows"] += rows[0]
    return ties, strict, rows[0], complete


# ---------------------------------------------------------------- band engine

def band_board(pair, board, stats=None):
    """Exact band over a box domain by full row scan (domain bounded)."""
    g = pair.g
    tlo_D, thi_D = board.trange(pair)
    kmin = -((-tlo_D) // g)
    kmax = thi_D // g
    midrow_bad = False
    rng0 = board.brange(pair, 0)
    if rng0 is not None and g >= 2:
        blo = max(rng0[0], 1)
        bhi = min(rng0[1], g - 1)
        if blo <= bhi:
            midrow_bad = True
    bestA = None
    bestt = None
    wit_low = []
    for k in range(kmin, 0):
        t = k * g
        rng = board.brange(pair, t)
        if rng is None or rng[0] > rng[1]:
            continue
        r = row_min_A(pair, t, rng[0], rng[1], stats)
        if r is None:
            continue
        minA, wits = r
        if bestA is None or minA * bestt > bestA * t:
            bestA, bestt = minA, t
            wit_low = [(t, b) for b in wits]
        elif minA * bestt == bestA * t:
            wit_low.extend((t, b) for b in wits)
    t_low = F(bestA, 2 * bestt) if bestA is not None else None
    bestA = None
    bestt = None
    wit_high = []
    for k in range(1, kmax + 1):
        t = k * g
        rng = board.brange(pair, t)
        if rng is None or rng[0] > rng[1]:
            continue
        r = row_min_A(pair, t, rng[0], rng[1], stats)
        if r is None:
            continue
        minA, wits = r
        if bestA is None or minA * bestt < bestA * t:
            bestA, bestt = minA, t
            wit_high = [(t, b) for b in wits]
        elif minA * bestt == bestA * t:
            wit_high.extend((t, b) for b in wits)
    t_high = F(bestA, 2 * bestt) if bestA is not None else None
    return {"t_low": t_low, "t_high": t_high, "midrow_bad": midrow_bad,
            "wit_low": wit_low, "wit_high": wit_high, "complete": True,
            "seed_found": True}


def band_halfplane(pair, hp, row_cap=ROW_CAP_BAND):
    """Exact band over a one-sided half-plane domain (feasible b <= Bfea)."""
    g, d2 = pair.g, pair.d2
    check(hp.h_sign(pair.q1) >= 0 and hp.h_sign(pair.q2) >= 0,
          "hp: pair feasible (c=%d)" % hp.c)
    midrow_bad = g >= 2 and any(b <= hp.bfea(0) for b in range(1, g))
    t_low = None
    wit_low = []
    seed_found = (hp.h_sign((0, 0)) >= 0) and pair.B_of((0, 0)) < 0
    complete = True
    if seed_found:
        Bo = pair.B_of((0, 0))
        Ao = pair.A_of((0, 0))
        candA, candt = Ao, Bo
        wit_low = [(Bo, pair.b_of_point(Bo, (0, 0)))]
        negrows = hp_neg_rows(pair, hp, F(Ao, 2 * Bo), row_cap)
        if negrows is None:
            complete = False
        else:
            for t in negrows:
                r = row_min_A(pair, t, None, hp.bfea(t))
                if r is None:
                    continue
                minA, wits = r
                if minA * candt > candA * t:
                    candA, candt = minA, t
                    wit_low = [(t, b) for b in wits]
                elif minA * candt == candA * t and t != candt:
                    wit_low.extend((t, b) for b in wits)
        t_low = F(candA, 2 * candt)
    candA = None
    candt = None
    wit_high = []
    k = 1
    while True:
        t = k * g
        r = row_min_A(pair, t, None, hp.bfea(t))
        if r is not None:
            minA, wits = r
            if candA is None or minA * candt < candA * t:
                candA, candt = minA, t
                wit_high = [(t, b) for b in wits]
            elif minA * candt == candA * t:
                wit_high.extend((t, b) for b in wits)
            phi = F(t, 2 * d2) - F(d2, 8 * t)
            if phi > F(candA, 2 * candt):
                break
        k += 1
        if k > row_cap:
            complete = False
            break
    t_high = F(candA, 2 * candt) if candA is not None else None
    return {"t_low": t_low, "t_high": t_high, "midrow_bad": midrow_bad,
            "wit_low": wit_low, "wit_high": wit_high, "complete": complete,
            "seed_found": seed_found}


# ---------------------------------------------------------------- metallic

def convs(c, n):
    xs = [(1, 0), (c, 1)]
    while len(xs) <= n:
        xs.append((c * xs[-1][0] + xs[-2][0], c * xs[-1][1] + xs[-2][1]))
    return xs


def mk_metallic(c, n, kind):
    """(q1, q2, e1, e2) for the K2366 families."""
    cs = convs(c, n)
    if kind == "fwd":
        e1, e2 = cs[n - 1], cs[n]
        q1 = e1
        q2 = (e1[0] + e2[0], e1[1] + e2[1])
    elif kind == "bwd":
        e1, e2 = cs[n - 1], cs[n]
        q1 = (e1[0] - e2[0], e1[1] - e2[1])
        q2 = e1
    else:
        e1, e2 = cs[n], cs[n - 1]
        q1 = (e1[0] - e2[0], e1[1] - e2[1])
        q2 = e1
    return q1, q2, e1, e2


# ---------------------------------------------------------------- selftests

def selftests():
    # S1 floor_sqrt_expr bracket test
    for D in (2, 5, 8, 13, 401):
        SC = 10 ** 14
        s = isqrt(D * SC * SC)
        for u in range(-10, 11):
            for v in range(-6, 7):
                for w in (1, 2, 3, 4):
                    r = floor_sqrt_expr(u, v, w, D)
                    if v >= 0:
                        lo = F(u * SC + v * s, w * SC)
                        hi = F(u * SC + v * (s + 1), w * SC)
                    else:
                        lo = F(u * SC + v * (s + 1), w * SC)
                        hi = F(u * SC + v * s, w * SC)
                    check(F(r) <= hi and F(r + 1) > lo, "S1")
    # S2 quadratic root windows vs brute
    for A2 in (1, 2, 3):
        for A1 in range(-12, 13):
            for A0 in range(-12, 13):
                disc = A1 * A1 - 4 * A2 * A0
                if disc < 0:
                    continue
                lo = ceil_root(-A1, disc, 2 * A2)
                hi = floor_root(-A1, disc, 2 * A2)
                blo = bhi = None
                for n_ in range(-60, 61):
                    if A2 * n_ * n_ + A1 * n_ + A0 <= 0:
                        if blo is None:
                            blo = n_
                        bhi = n_
                if blo is None:
                    check(lo > hi, "S2 empty")
                else:
                    check(lo == blo and hi == bhi, "S2 roots")
    # S3 QS sign vs rational bracket
    for D in (5, 29):
        SC = 10 ** 14
        s = isqrt(D * SC * SC)
        for xx in range(-6, 7):
            for yy in range(-6, 7):
                if xx == 0 and yy == 0:
                    continue
                q = QS(xx, yy, D)
                if yy >= 0:
                    vlo = F(xx) + F(yy * s, SC)
                    vhi = F(xx) + F(yy * (s + 1), SC)
                else:
                    vlo = F(xx) + F(yy * (s + 1), SC)
                    vhi = F(xx) + F(yy * s, SC)
                sg = q.sign()
                check(sg != 0, "S3 nonzero")
                if vlo > 0:
                    check(sg == 1, "S3 pos")
                elif vhi < 0:
                    check(sg == -1, "S3 neg")
    # S4 qs_floor bracket test
    for D in (5, 13, 401):
        SC = 10 ** 14
        s = isqrt(D * SC * SC)
        for xn in range(-6, 7):
            for xd in (1, 2, 3):
                for yn in range(-6, 7):
                    for yd in (1, 2, 3):
                        z = QS(F(xn, xd), F(yn, yd), D)
                        r = qs_floor(z)
                        x = F(xn, xd)
                        y = F(yn, yd)
                        if y >= 0:
                            vlo = x + y * F(s, SC)
                            vhi = x + y * F(s + 1, SC)
                        else:
                            vlo = x + y * F(s + 1, SC)
                            vhi = x + y * F(s, SC)
                        check(F(r) <= vhi and F(r + 1) > vlo, "S4")


def brute_band_board(pair, board):
    """brute-force band over the box (all points)."""
    N = board.N
    t_low = None
    t_high = None
    bad = False
    evals = 0
    for x in range(N + 1):
        for y in range(N + 1):
            p = (x, y)
            B = pair.B_of(p)
            A = pair.A_of(p)
            evals += 1
            if B < 0:
                r = F(A, 2 * B)
                if t_low is None or r > t_low:
                    t_low = r
            elif B > 0:
                r = F(A, 2 * B)
                if t_high is None or r < t_high:
                    t_high = r
            else:
                if A < 0:
                    bad = True
    return t_low, t_high, bad, evals


def selftest_engine_board():
    """engine band == brute band on Board(6), all 1176 pairs."""
    board = Board(6)
    pts = [(x, y) for x in range(7) for y in range(7)]
    n = 0
    for i in range(len(pts)):
        for j in range(i + 1, len(pts)):
            pair = Pair(pts[i], pts[j])
            band = band_board(pair, board)
            t_low, t_high, bad, _ = brute_band_board(pair, board)
            check(band["midrow_bad"] == bad, "S5 mid")
            check(band["t_low"] == t_low, "S5 tlow %s %s" % (pair.q1, pair.q2))
            check(band["t_high"] == t_high, "S5 thigh %s %s" % (pair.q1, pair.q2))
            n += 1
    return n


def brute_h_disk(pair, hp, lam):
    """independent column-wise brute enumeration of H cap witness disk."""
    d2 = pair.d2
    m = (F(pair.q1[0] + pair.q2[0], 2), F(pair.q1[1] + pair.q2[1], 2))
    s = (m[0] + lam * pair.v[0], m[1] + lam * pair.v[1])
    R2 = F(d2, 4) + lam * lam * d2
    SC = 10 ** 12

    def fl(q):
        return q.numerator // q.denominator

    def ce(q):
        return -fl(-q)

    R_ub = F(isqrt(int(R2 * SC * SC)) + 1, SC)
    xlo = ce(s[0] - R_ub)
    xhi = fl(s[0] + R_ub)
    ties = []
    strict = []
    for x in range(xlo, xhi + 1):
        yh = -floor_sqrt_expr(hp.c * x, -x, 2, hp.D)  # ceil(alpha*x)
        rem = R2 - (x - s[0]) ** 2
        if rem < 0:
            continue
        r_ub = F(isqrt(int(rem * SC * SC)) + 1, SC)
        yhi = fl(s[1] + r_ub)
        for y in range(yh, yhi + 1):
            p = (x, y)
            if hp.h_sign(p) < 0:
                continue
            val = (x - s[0]) ** 2 + (y - s[1]) ** 2
            if val == R2:
                ties.append(p)
            elif val < R2:
                strict.append(p)
    return ties, strict


def selftest_engine_halfplane():
    """engine disk scan == independent column brute on small metallic."""
    n = 0
    for (c, n_) in [(1, 2), (1, 4), (2, 2), (3, 2)]:
        q1, q2, e1, e2 = mk_metallic(c, n_, "fwd")
        pair = Pair(q1, q2)
        hp = HalfPlane(c)
        hp.prep(pair)
        band = band_halfplane(pair, hp)
        check(band["complete"] and band["seed_found"], "S6 band")
        lams = [pair.lam0, -pair.lam0]
        if band["t_low"] is not None:
            lams.append(band["t_low"])
        if band["t_high"] is not None:
            lams.append(band["t_high"])
        if band["t_low"] is not None and band["t_high"] is not None:
            lams.append((band["t_low"] + band["t_high"]) / 2)
        for lam in lams:
            ties, strict, rows, comp = disk_scan(pair, hp, lam, ROW_CAP_TIGHT)
            check(comp, "S6 complete c=%d n=%d" % (c, n_))
            bt, bs = brute_h_disk(pair, hp, lam)
            check(sorted(ties) == sorted(bt),
                  "S6 ties c=%d n=%d lam=%s" % (c, n_, lam))
            check(sorted(strict) == sorted(bs),
                  "S6 strict c=%d n=%d lam=%s" % (c, n_, lam))
            n += 1
    return n


# ---------------------------------------------------------------- part A

def part_a(exp):
    n_disk = 0
    n_row = 0
    n_min = 0
    n_margin = 0
    n_mid = 0
    n_lag = 0
    n_win = 0
    for kind in ("fwd", "bwd", "mir"):
        for row in exp["bands"][kind]:
            c, n_ = row["c"], row["n"]
            q1, q2, e1, e2 = mk_metallic(c, n_, kind)
            pair = Pair(q1, q2)
            T2 = e1[0] ** 2 + e1[1] ** 2
            d2e = e2[0] ** 2 + e2[1] ** 2
            tau = e1[0] * e2[0] + e1[1] * e2[1]
            det = e1[0] * e2[1] - e1[1] * e2[0]
            check(det == -1, "A det %s %d %d" % (kind, c, n_))
            check(T2 * d2e - tau * tau == det * det, "A lagrange")
            n_lag += 1
            check(pair.lam0 + F(pair.A00, 2) == pair.margin / 2, "A margin")
            n_margin += 1
            m = (F(pair.q1[0] + pair.q2[0], 2),
                 F(pair.q1[1] + pair.q2[1], 2))
            for lam in (pair.lam0, -pair.lam0, F(0), F(3, 2)):
                s = (m[0] + lam * pair.v[0], m[1] + lam * pair.v[1])
                R2 = F(pair.d2, 4) + lam * lam * pair.d2
                for p in (pair.q1, pair.q2, (0, 0), (3, -7),
                          (pair.q1[0] + pair.q2[0], pair.q1[1] + pair.q2[1])):
                    lhs = (p[0] - s[0]) ** 2 + (p[1] - s[1]) ** 2 - R2
                    rhs = pair.A_of(p) - 2 * lam * pair.B_of(p)
                    check(lhs == rhs, "A disk")
                    n_disk += 1
            for t in (-2 * pair.g, -pair.g, 0, pair.g, 3 * pair.g):
                p0 = pair.p0(t)
                check(pair.B_of(p0) == t, "A rowB")
                Ab2, Ab1, Ab0 = pair.row_quad(t)
                for b in (-2, 0, 1, 3):
                    check(pair.B_of(pair.point(t, b)) == t, "A rowB2")
                    check(Ab2 * b * b + Ab1 * b + Ab0
                          == pair.A_of(pair.point(t, b)), "A rowquad")
                    n_row += 1
                rmin = F(Ab0) - F(Ab1 * Ab1, 4 * Ab2)
                check(rmin == F(t * t, pair.d2) - F(pair.d2, 4), "A realmin")
                n_min += 1
            tlo, thi = real_window(pair.d2, pair.lam0)
            for t in (tlo - pair.g, thi + pair.g):
                Ab2, Ab1, Ab0 = pair.row_quad(t)
                rmin = (F(Ab0) - F(Ab1 * Ab1, 4 * Ab2)
                        - 2 * pair.lam0 * t)
                check(rmin > 0, "A window")
                n_win += 1
    for (q1, q2) in (((0, 0), (2, 2)), ((1, 3), (5, 7)), ((0, 0), (6, 0)),
                     ((2, 1), (4, 5)), ((0, 0), (4, 6)), ((3, 3), (9, 9))):
        pair = Pair(q1, q2)
        check(pair.g >= 2, "A g2")
        for b in range(1, pair.g):
            p = pair.point(0, b)
            check(pair.B_of(p) == 0 and pair.A_of(p) < 0, "A midrow")
            n_mid += 1
    return {"disk_identity": n_disk, "row_identity": n_row,
            "realmin_identity": n_min, "margin_identity": n_margin,
            "midrow_points": n_mid, "lagrange": n_lag,
            "window_sanity": n_win}


# ---------------------------------------------------------------- part X1

def part_x1(exp):
    n_ok = 0
    for row in exp["k2364"]:
        c, n_ = row["c"], row["n"]
        q1, q2, e1, e2 = mk_metallic(c, n_, "fwd")
        check(list(q1) == row["t1"] and list(q2) == row["t2"],
              "X1 inst c=%d n=%d" % (c, n_))
        pair = Pair(q1, q2)
        check(pair.d2 == row["d2"], "X1 d2 c=%d n=%d" % (c, n_))
        hp = HalfPlane(c)
        hp.prep(pair)
        ties, strict, rows, comp = disk_scan(pair, hp, pair.lam0, ROW_CAP_TIGHT)
        check(comp, "X1 complete c=%d n=%d" % (c, n_))
        check(sorted(ties) == sorted(tuple(p) for p in row["ties"]),
              "X1 ties c=%d n=%d" % (c, n_))
        check(sorted(strict) == sorted(tuple(p) for p in row["violators"]),
              "X1 viol c=%d n=%d" % (c, n_))
        if not strict and sorted(ties) == sorted([q1, q2]):
            verdict = "EXACT_2TIE"
        elif (0, 0) in strict:
            verdict = "ORIGIN_VIOLATES"
        else:
            verdict = "OTHER"
        check(verdict == row["verdict"], "X1 verdict c=%d n=%d" % (c, n_))
        n_ok += 1
    return {"instances": n_ok}


# ---------------------------------------------------------------- part X2

def part_x2(exp):
    out = {"rows": 0, "amax_checked": 0}
    for kind in ("fwd", "bwd", "mir"):
        for row in exp["bands"][kind]:
            c, n_ = row["c"], row["n"]
            q1, q2, e1, e2 = mk_metallic(c, n_, kind)
            pair = Pair(q1, q2)
            hp = HalfPlane(c)
            hp.prep(pair)
            band = band_halfplane(pair, hp)
            check(band["complete"] and band["seed_found"],
                  "X2 complete %s %d %d" % (kind, c, n_))
            check(band["t_low"] == F(row["t_low"][0], row["t_low"][1]),
                  "X2 tlow %s %d %d" % (kind, c, n_))
            check(band["t_high"] == F(row["t_high"][0], row["t_high"][1]),
                  "X2 thigh %s %d %d" % (kind, c, n_))
            nonempty = (not band["midrow_bad"]) and band["t_low"] < band["t_high"]
            check(nonempty == row["nonempty"],
                  "X2 nonempty %s %d %d" % (kind, c, n_))
            lam0_in = band["t_low"] < pair.lam0 < band["t_high"]
            check(lam0_in == row["lam0_in"],
                  "X2 lam0in %s %d %d" % (kind, c, n_))
            check(pair.margin == F(row["margin"][0], row["margin"][1]),
                  "X2 margin %s %d %d" % (kind, c, n_))
            if kind == "mir":
                de = e1[0] * e2[1] - e1[1] * e2[0]
                mine = []
                for (t, b) in band["wit_high"]:
                    p = pair.point(t, b)
                    a = (p[0] * e2[1] - p[1] * e2[0]) // de
                    bb = (e1[0] * p[1] - e1[1] * p[0]) // de
                    mine.append([a, bb])
                check(sorted(mine) == sorted(row["amax_hi"]),
                      "X2 amax %d %d" % (c, n_))
                out["amax_checked"] += 1
            out["rows"] += 1
    return out


# ---------------------------------------------------------------- part X3

def part_x3(exp):
    cache = {}

    def get_band(kind, c, n_):
        key = (kind, c, n_)
        if key not in cache:
            q1, q2, _, _ = mk_metallic(c, n_, kind)
            pair = Pair(q1, q2)
            hp = HalfPlane(c)
            hp.prep(pair)
            cache[key] = (pair, hp, band_halfplane(pair, hp))
        return cache[key]

    out = {"rows": 0, "verdict_ok": 0, "complete_expected": 0,
           "counts_ok": 0, "incomplete_expected": 0, "direct_ok": 0,
           "engine_completed_extra": 0}
    for row in exp["scans"]:
        kind, c, n_ = row["kind"], row["c"], row["n"]
        pair, hp, band = get_band(kind, c, n_)
        check(band["complete"] and band["seed_found"],
              "X3 band %s %d %d" % (kind, c, n_))
        lam = F(row["lam"][0], row["lam"][1])
        t_low, t_high = band["t_low"], band["t_high"]
        if lam == t_high:
            verdict = "TIE_UPPER"
        elif lam == t_low:
            verdict = "TIE_LOWER"
        elif t_low < lam < t_high:
            verdict = "EXACT_2TIE"
        elif lam > t_high:
            verdict = "VIOLATES_UPPER"
        else:
            verdict = "VIOLATES_LOWER"
        check(verdict == row["verdict"],
              "X3 verdict %s %d %d lam=%s" % (kind, c, n_, lam))
        out["verdict_ok"] += 1
        cap = ROW_CAP_VIOL if verdict.startswith("VIOLATES") else ROW_CAP_TIGHT
        ties, strict, rows, comp = disk_scan(pair, hp, lam, cap)
        if row["complete"]:
            out["complete_expected"] += 1
            check(comp, "X3 mycomplete %s %d %d lam=%s" % (kind, c, n_, lam))
            check(len(ties) == row["n_ties"],
                  "X3 n_ties %s %d %d lam=%s mine=%d want=%d"
                  % (kind, c, n_, lam, len(ties), row["n_ties"]))
            check(len(strict) == row["n_strict"],
                  "X3 n_strict %s %d %d lam=%s mine=%d want=%d"
                  % (kind, c, n_, lam, len(strict), row["n_strict"]))
            out["counts_ok"] += 1
        else:
            out["incomplete_expected"] += 1
            if comp:
                out["engine_completed_extra"] += 1
            else:
                if verdict == "VIOLATES_UPPER":
                    wits = band["wit_high"]
                    check(len(wits) > 0, "X3 wits high")
                    for (t, b) in wits:
                        check(pair.A_of(pair.point(t, b)) - 2 * lam * t < 0,
                              "X3 directU %s %d %d" % (kind, c, n_))
                else:
                    wits = band["wit_low"]
                    check(len(wits) > 0, "X3 wits low")
                    for (t, b) in wits:
                        check(pair.A_of(pair.point(t, b)) - 2 * lam * t < 0,
                              "X3 directL %s %d %d" % (kind, c, n_))
                out["direct_ok"] += 1
        out["rows"] += 1
    return out


# ---------------------------------------------------------------- part B1/B2

def part_b1():
    N = 10
    board = Board(N)
    pts = [(x, y) for x in range(N + 1) for y in range(N + 1)]
    total = 0
    by_g = {}
    det_sign = {"neg": [0, 0], "zero": [0, 0], "pos": [0, 0]}
    n_low_none = 0
    n_high_none = 0
    n_nonempty = 0
    n_lam0in = 0
    n_margin_pos = 0
    law_hold = 0
    law_fail_examples = []
    wit_examples = []
    origin = {"b_neg": 0, "bind_low": 0, "b_pos": 0, "bind_high": 0,
              "b_zero": 0}
    for i in range(len(pts)):
        for j in range(i + 1, len(pts)):
            q1, q2 = pts[i], pts[j]
            pair = Pair(q1, q2)
            band = band_board(pair, board)
            lam0_in = ((not band["midrow_bad"])
                       and (band["t_low"] is None or band["t_low"] < pair.lam0)
                       and (band["t_high"] is None or pair.lam0 < band["t_high"]))
            nonempty = ((not band["midrow_bad"])
                        and (band["t_low"] is None or band["t_high"] is None
                             or band["t_low"] < band["t_high"]))
            det = q1[0] * q2[1] - q1[1] * q2[0]
            ds = "neg" if det < 0 else ("zero" if det == 0 else "pos")
            g = pair.g
            gg = by_g.setdefault(g, {"pairs": 0, "nonempty": 0,
                                     "lam0_in": 0, "midrow_bad": 0})
            gg["pairs"] += 1
            if band["midrow_bad"]:
                gg["midrow_bad"] += 1
            if nonempty:
                gg["nonempty"] += 1
                n_nonempty += 1
            if lam0_in:
                gg["lam0_in"] += 1
                n_lam0in += 1
                if len(wit_examples) < 20:
                    wit_examples.append(
                        {"q1": list(q1), "q2": list(q2), "g": g,
                         "d2": pair.d2, "t_low": frac(band["t_low"]),
                         "t_high": frac(band["t_high"])})
            det_sign[ds][0] += 1
            if lam0_in:
                det_sign[ds][1] += 1
            if band["t_low"] is None:
                n_low_none += 1
            if band["t_high"] is None:
                n_high_none += 1
            mpos = pair.margin > 0
            if mpos:
                n_margin_pos += 1
            if lam0_in == mpos:
                law_hold += 1
            elif len(law_fail_examples) < 20:
                law_fail_examples.append(
                    {"q1": list(q1), "q2": list(q2), "g": g,
                     "margin": frac(pair.margin), "lam0_in": lam0_in})
            Bo = pair.B_of((0, 0))
            Ao = pair.A_of((0, 0))
            if Bo < 0:
                origin["b_neg"] += 1
                if band["t_low"] == F(Ao, 2 * Bo):
                    origin["bind_low"] += 1
            elif Bo > 0:
                origin["b_pos"] += 1
                if band["t_high"] == F(Ao, 2 * Bo):
                    origin["bind_high"] += 1
            else:
                origin["b_zero"] += 1
            total += 1
    check(total == 121 * 120 // 2, "B1 total")
    b1 = {"board": "0..10 x 0..10", "pairs": total, "lam0_in": n_lam0in,
          "band_nonempty": n_nonempty, "margin_pos": n_margin_pos,
          "t_low_none": n_low_none, "t_high_none": n_high_none,
          "by_g": [dict(g=g, **by_g[g]) for g in sorted(by_g)],
          "det_sign": det_sign, "origin": origin,
          "witness_examples": wit_examples,
          "margin_law_fail_examples": law_fail_examples}
    b2 = {"origin_edge_rate_low":
          frac(F(origin["bind_low"], origin["b_neg"]))
          if origin["b_neg"] else None,
          "origin_edge_rate_high":
          frac(F(origin["bind_high"], origin["b_pos"]))
          if origin["b_pos"] else None,
          "margin_law_hold": law_hold,
          "margin_law_rate": frac(F(law_hold, total)),
          "note": ("lambda0 - (-q1.q2/2) = margin/2 is an identity; the "
                   "law 'lambda0 in band iff margin > 0' additionally "
                   "needs the origin to bind the respective band edge, "
                   "which on the board is measured, not assumed")}
    return b1, b2


# ---------------------------------------------------------------- part B3

def part_b3():
    N = 10
    board = Board(N)
    pts = [(x, y) for x in range(N + 1) for y in range(N + 1)]
    all_pairs = [(pts[i], pts[j])
                 for i in range(len(pts)) for j in range(i + 1, len(pts))]
    sample = all_pairs[::24]
    e_rows = 0
    e_evals = 0
    b_evals = 0
    agree = 0
    for (q1, q2) in sample:
        pair = Pair(q1, q2)
        stats = {"rows": 0, "evals": 0}
        band = band_board(pair, board, stats)
        t_low, t_high, bad, ev = brute_band_board(pair, board)
        e_rows += stats["rows"]
        e_evals += stats["evals"]
        b_evals += ev
        check(band["midrow_bad"] == bad
              and band["t_low"] == t_low and band["t_high"] == t_high,
              "B3 agree %s %s" % (q1, q2))
        lam_in_e = ((not band["midrow_bad"])
                    and (band["t_low"] is None or band["t_low"] < pair.lam0)
                    and (band["t_high"] is None or pair.lam0 < band["t_high"]))
        lam_in_b = ((not bad)
                    and (t_low is None or t_low < pair.lam0)
                    and (t_high is None or pair.lam0 < t_high))
        if lam_in_e == lam_in_b:
            agree += 1
    return {"sample_pairs": len(sample), "engine_rows": e_rows,
            "engine_evals": e_evals, "brute_evals": b_evals,
            "eval_ratio_engine_over_brute":
            frac(F(e_evals, b_evals)) if b_evals else None,
            "verdict_agree": agree}


# ---------------------------------------------------------------- main

def main():
    here = os.path.dirname(os.path.abspath(__file__))
    exp_path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
        here, "expected_metallic.json")
    log_path = sys.argv[2] if len(sys.argv) > 2 else os.path.join(
        here, "tiecert-log.json")
    with open(exp_path) as f:
        exp = json.load(f)
    log = {}
    selftests()
    log["selftests"] = {"surds_qs": True,
                        "board6_pairs": selftest_engine_board(),
                        "halfplane_scans": selftest_engine_halfplane()}
    log["part_a"] = part_a(exp)
    log["part_x1"] = part_x1(exp)
    log["part_x2"] = part_x2(exp)
    log["part_x3"] = part_x3(exp)
    b1, b2 = part_b1()
    log["part_b1"] = b1
    log["part_b2"] = b2
    log["part_b3"] = part_b3()
    log["epistemic"] = {"n11_emptyboard": "UNKNOWN",
                        "note": "no game verdict consumed or produced"}
    log["totals"] = {"checks": CHECKS, "failures": len(FAILS)}
    with open(log_path, "w") as f:
        f.write(json.dumps(log, sort_keys=True, indent=1))
        f.write("\n")
    if FAILS:
        print("TIECERT_FAIL checks=%d failures=%d" % (CHECKS, len(FAILS)))
        for msg in FAILS[:20]:
            print("FAIL:", msg)
        return 1
    print("TIECERT_OK checks=%d failures=0" % CHECKS)
    return 0


if __name__ == "__main__":
    sys.exit(main())
