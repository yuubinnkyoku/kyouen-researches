#!/usr/bin/env python3
# -*- coding: utf-8 -*-
r"""metallic origin-violation universal theorem verifier (s0 fast lane, 2026-12-15).

THEOREM METAL-ALL-C5 (settles K2364 next-task (a): the c > 40 gap).

Setting identical to K2364 (kit parabola-ddim-moment-curve-s0-l4-
metallic-2tie-universal-0030z-20261215).  Fix integer c >= 1,
alpha = (sqrt(c^2+4)-c)/2 in (0,1), alpha^2 + c*alpha - 1 = 0,
1/alpha = (c+sqrt(c^2+4))/2, L = sqrt(c^2+4) = c+2*alpha = 1/alpha+alpha.
H = {y >= alpha x}, D = H cap Z^2, payoff phi_s(x) = -|x-s|^2 (A = I).
Convergents conv_k = (q_k, p_k) of [0; c, c, ...]:
conv_0 = (1,0), conv_1 = (c,1), conv_k = c*conv_{k-1} + conv_{k-2}.
For even n >= 2: t1 = conv_{n-1}, d = conv_n, t2 = t1 + d,
lambda0 = -(d2+16)/8, s = (t1+t2)/2 + lambda0*v, v = (-d_y, d_x).

MAIN CLAIM (universal, hand proof + machine-checked arithmetic).
For EVERY integer c >= 5 and EVERY even n >= 2 the origin margin

    margin(c,n) := t1.t2 - (d2+16)/4

satisfies  margin(c,n) <= -73/4 < 0, with equality iff (c,n) = (5,2).
margin < 0 means |0-s|^2 < R^2 (R^2 = |t1-s|^2): the origin in D is a
STRICT violator of the lambda0-witness, so the candidate pair
{t1, t2} is not a 2-tie (K2364 Theorem A: |p-s|^2 - R^2 = F(a,b)/4,
F(0,0) = 4*margin).  Together with K2364 part D (c in 1..40, machine
universal) this CLOSES the METAL-2TIE classification for ALL c >= 1:
exact 2-tie exactly for c in {1,2,3,4}, (c,n) != (1,2); strict origin
counterexample for every other (c, even n >= 2).

PROOF STRUCTURE (three-step reduction to ONE integer evaluation).

Lemma RED (identity, hand + machine part A):
  With u = alpha^(2n), G = (1+alpha^2)/L^2 = alpha^2/(1+alpha^2),
  A = 1 + 1/alpha - 1/(4 alpha^2) = (4a^2+4a-1)/(4a^2)  [a := alpha]
  B = 1/a^2 - 1/a - 1/4 = (4-4a-a^2)/(4a^2),
  the K2364 closed forms (d2, T2, tau; Lemma METAL) give EXACTLY
      margin(c,n) = G*(A/u + B*u) - 4.
  Also f(1) = 4*margin identically (K2364 Theorem B f(k) = F(1-k,x_k)
  at k=1 is F(0,0) = 4*t1.t2 - (d2+16)): the two negative-side
  conditions of K2364 Theorem D coincide (benign redundancy, disclosed).

Lemma MON-U (hand; sign facts machine part B):
  d/du [G(A/u + B*u) - 4] = G*(-A/u^2 + B).
  For c >= 5: A < 0 (4a^2+4a-1 < 0 iff a < rho = (sqrt2-1)/2, and
  a_c <= a_5 < rho < a_4, a_c decreasing in c) and B > 0 for ALL c >= 1
  (4-4a-a^2 > 0 iff a < 2*sqrt2-2 ~ 0.828 > a_1).  So margin is
  strictly INCREASING in u on (0, inf), and even n >= 2 gives
  u = alpha^(2n) <= alpha^4, hence
      margin(c,n) <= margin(c,2)   with strict inequality for n >= 4.

Lemma MON-ALPHA (hand; symbolic + exact rational bounds, part D):
  margin(c,2) = psi(alpha_c) where, as a rational function of alpha,
      psi(a) = [(4a^2+4a-1)a^-4 + (4-4a-a^2)a^4] / (4(1+a^2)) - 4 =: P(a)/(4(1+a^2)) - 4.
  psi'(a) = Q(a)/(4(1+a^2)^2), Q = P'(1+a^2) - 2aP (Laurent polys), and
      a^5 Q = T1+T2+T3+T4 with
      T1 = (1+a^2)(-8a^2-12a+4),  T2 = (1+a^2)a^8(16-20a-6a^2),
      T3 = -2a^2(4a^2+4a-1),      T4 = -2a^10(4-4a-a^2).
  On (0, r], r = 193/1000 > a_5: T1 >= f(r) where f(a) = -8a^2-12a+4
  is decreasing with f(r) = 4-12r-8r^2 > 0 (and (1+a^2) >= 1);
  T2 >= 0 (16-20a-6a^2 decreasing, positive at r);
  T3 >= 0 (4a^2+4a-1 increasing, negative at r);
  T4 >= -8r^10 (a^10 <= r^10, 4-4a-a^2 <= 4).
  Hence a^5 Q >= f(r) - 8r^10 > 0 exactly, so psi is strictly
  increasing on (0, r] and for c >= 5 (alpha_c <= a_5 < r):
      margin(c,2) = psi(alpha_c) <= psi(a_5) = margin(5,2),
  strict for c > 5.

ANCHOR (pure integers): c=5, n=2: t1 = (5,1), d = (26,5), t2 = (31,6),
  t1.t2 = 161, d2 = 701, margin(5,2) = 161 - 717/4 = -73/4.

COMPOSITION: margin(c,n) <= margin(c,2) <= margin(5,2) = -73/4 < 0
for all integers c >= 5 and even n >= 2 (equality iff (c,n) = (5,2)).
f(1) = 4*margin <= -73 < 0 as well.

PARTS (all exact; Fraction / Z[sqrt(D)] / Laurent polys; no floats):
  A  Lemma RED identities + f(1) = 4*margin + f(k) chain samples
     (c in 1..40 x even n in 2..40, plus c in 41..60 x even n in 2..8).
  B  Sign facts: A < 0 iff c >= 5 and B > 0 (c in 1..100, QS sign
     tests), root isolation at c=4/5, rho = (sqrt2-1)/2 is the unique
     positive root of 4x^2+4x-1 (Q(sqrt2), vertex -1/2), alpha
     decreasing in c (c in 1..100, exact bound comparisons).
  C  Direct margin table (integers only):
     c in 5..40 x even n in 2..200: margin < 0 (independent
     recomputation of the K2364 part C negative side);
     c in 41..80 x even n in 2..60: margin < 0 (new territory);
     MON-U consequence margin(c,n) < margin(c,2) (c in 5..80,
     even n in 4..40) and MON-ALPHA consequence margin(c,2) < -73/4
     (c in 6..80); anchor margin(5,2) = -73/4; (1,2): margin = -1/4.
  D  MON-ALPHA machinery: Laurent-poly symbolic identity
     a^5*Q == T1+T2+T3+T4 (coefficient-wise), exact rational bounds at
     r = 193/1000, a_5 < r, psi(a_5) = -73/4 (QS), psi-form
     margin(c,2) = psi(alpha_c) for c in 1..80, and psi strictly
     increasing on the rational grid a = k/1000, k = 1..193.
  E  Brute strip enumeration (computed, finite exhaustive):
     new fail instances (9,2),(10,2),(11,2),(12,2) beyond the 22 of
     K2364 (origin in violators), and BACKWARD-pair lambda0-probes
     (t1, t1-d) even / (conv_n, conv_n - conv_{n-1}) odd-mirrored,
     honestly graded as heuristic lambda0-witness probes.
  F  ODD-EXIT + RELABEL (K2364 next-task (b), consecutive-convergent
     scope): h(conv_k) = (-1)^(k+1) alpha^(k+1) (c in 1..20, k in 0..40);
     for odd n: det(conv_n, conv_{n-1}) = -1 (basis) but
     h(conv_n + b*conv_{n-1}) = alpha^n(alpha - b) < 0 for every
     integer b >= 1 (forward mirror exits H at the first step);
     the H-compatible consecutive pair (conv_n, conv_n + conv_{n+1})
     is exactly the even family with n' = n+1.

Output: METORIGIN_OK checks=<N> failures=0 on stdout, JSON log on disk.
"""

import json
import sys
from fractions import Fraction
from math import isqrt

CHECKS = [0]
FAILURES = []


def check(cond, label):
    CHECKS[0] += 1
    if not cond:
        FAILURES.append(label)
        print("FAIL: " + label)
    return bool(cond)


# ---------------------------------------------------------------- Q(sqrt(D))

class QS:
    """Element x + y*sqrt(D) of Q(sqrt(D)), D a positive non-square int."""

    __slots__ = ("x", "y", "D")

    def __init__(self, x, y, D):
        self.x = Fraction(x)
        self.y = Fraction(y)
        self.D = D

    def __add__(self, o):
        if isinstance(o, QS):
            assert o.D == self.D
            return QS(self.x + o.x, self.y + o.y, self.D)
        return QS(self.x + o, self.y, self.D)

    __radd__ = __add__

    def __sub__(self, o):
        if isinstance(o, QS):
            assert o.D == self.D
            return QS(self.x - o.x, self.y - o.y, self.D)
        return QS(self.x - o, self.y, self.D)

    def __rsub__(self, o):
        return QS(o - self.x, -self.y, self.D)

    def __neg__(self):
        return QS(-self.x, -self.y, self.D)

    def __mul__(self, o):
        if isinstance(o, QS):
            assert o.D == self.D
            return QS(self.x * o.x + self.y * o.y * self.D,
                      self.x * o.y + self.y * o.x, self.D)
        return QS(self.x * o, self.y * o, self.D)

    __rmul__ = __mul__

    def __pow__(self, e):
        assert isinstance(e, int) and e >= 0
        r = QS(1, 0, self.D)
        for _ in range(e):
            r = r * self
        return r

    def inv(self):
        den = self.x * self.x - self.y * self.y * self.D
        assert den != 0
        return QS(self.x / den, -self.y / den, self.D)

    def __truediv__(self, o):
        if isinstance(o, QS):
            return self * o.inv()
        return QS(self.x / o, self.y / o, self.D)

    def __eq__(self, o):
        if isinstance(o, QS):
            return (self.D == o.D and self.x == o.x and self.y == o.y)
        return self.y == 0 and self.x == o

    def is_zero(self):
        return self.x == 0 and self.y == 0

    def sign(self):
        """Exact sign of x + y*sqrt(D)."""
        if self.y == 0:
            return (self.x > 0) - (self.x < 0)
        if self.x == 0:
            return (self.y > 0) - (self.y < 0)
        sx = (self.x > 0) - (self.x < 0)
        sy = (self.y > 0) - (self.y < 0)
        if sx == sy:
            return sx
        l = self.x * self.x
        r = self.y * self.y * self.D
        if l > r:
            return sx
        if l < r:
            return sy
        return 0

    def __gt__(self, o):
        return (self - o).sign() > 0

    def __ge__(self, o):
        return (self - o).sign() >= 0

    def __lt__(self, o):
        return (self - o).sign() < 0

    def __le__(self, o):
        return (self - o).sign() <= 0

    def rat_ub(self):
        cs = isqrt(self.D)
        if cs * cs < self.D:
            cs += 1
        return abs(self.x) + abs(self.y) * cs

    def ub_prec(self):
        """TIGHT rational upper bound (error < |y|*10^-30)."""
        sc = 10 ** 30
        lo = isqrt(self.D * sc * sc)
        hi = lo + 1
        if self.y >= 0:
            return self.x + self.y * Fraction(hi, sc)
        return self.x + self.y * Fraction(lo, sc)

    def lb_prec(self):
        return -(-self).ub_prec()

    def __str__(self):
        return "QS(%s,%s,%d)" % (self.x, self.y, self.D)


def qs_floor(z):
    """Exact floor of z = x + y*sqrt(D) (never an integer when y != 0:
    D = c^2+4 non-square for c >= 1)."""
    if z.y == 0:
        return z.x.numerator // z.x.denominator
    k = 32
    while True:
        sc = 1 << k
        s = isqrt(z.D * sc * sc)
        if z.y >= 0:
            lo = z.x + z.y * Fraction(s, sc)
            hi = z.x + z.y * Fraction(s + 1, sc)
        else:
            lo = z.x + z.y * Fraction(s + 1, sc)
            hi = z.x + z.y * Fraction(s, sc)
        flo = lo.numerator // lo.denominator
        fhi = hi.numerator // hi.denominator
        if flo == fhi:
            return flo
        k *= 2


def qs_ceil(z):
    return -qs_floor(-z)


# ------------------------------------------------------------ Laurent polys

class LP:
    """Exact Laurent polynomial in one variable: {exponent: coeff}."""

    def __init__(self, d=None):
        self.t = {}
        if d:
            for e, co in d.items():
                if co != 0:
                    self.t[e] = Fraction(co)

    def add(self, o):
        r = dict(self.t)
        for e, co in o.t.items():
            r[e] = r.get(e, Fraction(0)) + co
            if r[e] == 0:
                del r[e]
        out = LP()
        out.t = r
        return out

    def smul(self, f):
        f = Fraction(f)
        out = LP()
        for e, co in self.t.items():
            if co * f != 0:
                out.t[e] = co * f
        return out

    def mul(self, o):
        r = {}
        for e1, c1 in self.t.items():
            for e2, c2 in o.t.items():
                r[e1 + e2] = r.get(e1 + e2, Fraction(0)) + c1 * c2
        out = LP()
        for e, co in r.items():
            if co != 0:
                out.t[e] = co
        return out

    def shift(self, k):
        out = LP()
        for e, co in self.t.items():
            out.t[e + k] = co
        return out

    def deriv(self):
        out = LP()
        for e, co in self.t.items():
            if co * e != 0:
                out.t[e - 1] = co * e
        return out

    def __eq__(self, o):
        return self.t == o.t

    def eval_frac(self, a):
        """Exact evaluation at rational a (a != 0 if negative exps)."""
        acc = Fraction(0)
        for e, co in self.t.items():
            acc += co * (Fraction(a) ** e)
        return acc

    def eval_qs(self, alpha, one):
        """Exact evaluation at QS alpha (with 1/alpha = one)."""
        acc = QS(0, 0, alpha.D)
        for e, co in self.t.items():
            if e >= 0:
                acc = acc + (alpha ** e) * co
            else:
                acc = acc + (one ** (-e)) * co
        return acc

    def __str__(self):
        return "LP(" + ",".join("%s*a^%s" % (self.t[e], e)
                                for e in sorted(self.t)) + ")"


# ---------------------------------------------------------------- instance

def convs(c, n):
    conv = [(1, 0), (c, 1)]
    for _ in range(2, n + 1):
        conv.append((c * conv[-1][0] + conv[-2][0],
                     c * conv[-1][1] + conv[-2][1]))
    return conv


class Inst:
    """One (c, n) forward-family instance, exact arithmetic only."""

    def __init__(self, c, n):
        assert c >= 1 and n >= 2 and n % 2 == 0
        self.c = c
        self.n = n
        self.D = c * c + 4
        self.alpha = QS(Fraction(-c, 2), Fraction(1, 2), self.D)
        self.one = QS(Fraction(c, 2), Fraction(1, 2), self.D)
        self.L = QS(0, 1, self.D)
        conv = convs(c, n)
        self.t1 = conv[n - 1]
        self.d = conv[n]
        self.t2 = (self.t1[0] + self.d[0], self.t1[1] + self.d[1])
        self.d2 = self.d[0] ** 2 + self.d[1] ** 2
        self.T2 = self.t1[0] ** 2 + self.t1[1] ** 2
        self.tau = self.t1[0] * self.d[0] + self.t1[1] * self.d[1]
        self.t1t2 = self.T2 + self.tau
        self.margin = Fraction(self.t1t2) - Fraction(self.d2 + 16, 4)
        # K2364 quadratic-criterion coefficients (for f(1) identity)
        ia = self.one
        ia2 = ia * ia
        al = self.alpha
        self.a2 = 4 * self.T2 + 8 * self.tau * ia + 4 * self.d2 * ia2
        self.a1 = (4 * self.tau * (2 - al) * ia
                   + 4 * self.d2 * (2 - al) * ia2 + (self.d2 + 16))
        self.a0 = 4 * self.d2 * (1 - al) * ia2
        self.f1 = self.a2 - self.a1 + self.a0

    def h(self, px, py):
        return QS(py, 0, self.D) - self.alpha * px

    def h_sign_int(self, px, py):
        a = 2 * py + self.c * px
        b = px
        if b <= 0:
            if a >= 0:
                return 1
            return 1 if a * a <= b * b * self.D else -1
        if a < 0:
            return -1
        return 1 if a * a >= b * b * self.D else -1

    def A_p(self, a, b):
        """A_p for p = a*t1 + b*d (integers a, b)."""
        return ((a - 1) ** 2 * self.T2 + (a - 1) * (2 * b - 1) * self.tau
                + b * (b - 1) * self.d2)

    def F(self, a, b):
        return 4 * self.A_p(a, b) + (self.d2 + 16) * (a - 1)


def margin_direct(c, n):
    """margin(c,n) for even n >= 2, pure integers."""
    conv = convs(c, n)
    t1 = conv[n - 1]
    d = conv[n]
    t1t2 = t1[0] * (t1[0] + d[0]) + t1[1] * (t1[1] + d[1])
    d2 = d[0] ** 2 + d[1] ** 2
    return Fraction(t1t2) - Fraction(d2 + 16, 4)


# ---------------------------------------------------------------- part A

def part_a():
    """Lemma RED identities + f(1)=4*margin + f(k) chain samples."""
    for c in list(range(1, 41)) + list(range(41, 61)):
        nmax = 40 if c <= 40 else 8
        for n in range(2, nmax + 1, 2):
            I = Inst(c, n)
            al = I.alpha
            D = I.D
            one = QS(1, 0, D)
            check(al * al + al * c == 1, "A:alpha-poly c=%d" % c)
            check(I.one * al == 1, "A:alpha-inv c=%d" % c)
            check(I.one == QS(Fraction(c, 2), Fraction(1, 2), D) * 1,
                  "A:one-form c=%d" % c)
            G = (one + al * al) / (I.L * I.L)
            Gal = al * al / (one + al * al)
            check(G == Gal, "A:G-identity c=%d n=%d" % (c, n))
            # closed forms (K2364 Lemma METAL, extended range re-check)
            am2np2 = one
            for _ in range(2 * n + 2):
                am2np2 = am2np2 / al
            am2n = one
            for _ in range(2 * n):
                am2n = am2n / al
            am2n1 = one
            for _ in range(2 * n + 1):
                am2n1 = am2n1 / al
            d2_cf = G * (am2np2 + al ** (2 * n))
            T2_cf = G * (am2n + al ** (2 * n - 2))
            tau_cf = G * (am2n1 - al ** (2 * n - 1))
            check(d2_cf == I.d2, "A:d2-cf c=%d n=%d" % (c, n))
            check(T2_cf == I.T2, "A:T2-cf c=%d n=%d" % (c, n))
            check(tau_cf == I.tau, "A:tau-cf c=%d n=%d" % (c, n))
            # Lemma RED: margin = G*(A/u + B*u) - 4, u = alpha^(2n)
            A = one + I.one - I.one * I.one / 4
            B = I.one * I.one - I.one - Fraction(1, 4)
            u = al ** (2 * n)
            m_cf = G * (A / u + B * u) - 4
            check(m_cf == QS(I.margin, 0, D), "A:red c=%d n=%d" % (c, n))
            # f(1) = 4*margin identity (K2364 f(k) at k=1 is F(0,0))
            check(I.f1 == QS(4 * I.margin, 0, D),
                  "A:f1-4margin c=%d n=%d" % (c, n))
            check(I.F(0, 0) == 4 * I.margin,
                  "A:F00 c=%d n=%d" % (c, n))
            check(QS(Fraction(I.F(0, 0)), 0, D) == I.f1,
                  "A:F00-f1 c=%d n=%d" % (c, n))
    # f(k) chain: F(1-k, x_k) == a2 k^2 - a1 k + a0 at x_k = (1-k)/alpha
    for c in range(1, 11):
        for n in (2, 4):
            I = Inst(c, n)
            for k in (1, 2, 3):
                xk = I.one * (1 - k)          # (1-k)/alpha as QS
                # F(1-k, b) with real b: 4*A_p(1-k,b) + (d2+16)(-k)
                a = 1 - k
                # A_p with real b: (a-1)^2 T2 + (a-1)(2b-1)tau + b(b-1)d2
                Ap = ((a - 1) ** 2 * I.T2 + (a - 1) * (2 * xk - 1) * I.tau
                      + xk * (xk - 1) * I.d2)
                Fk = 4 * Ap - (I.d2 + 16) * k
                fk = I.a2 * (k * k) - I.a1 * k + I.a0
                check(Fk == fk, "A:fchain c=%d n=%d k=%d" % (c, n, k))
    return {"ok": True}


# ---------------------------------------------------------------- part B

def alpha_of(c):
    D = c * c + 4
    return QS(Fraction(-c, 2), Fraction(1, 2), D)


def part_b():
    """Sign facts: A<0 iff c>=5, B>0 for all c, root isolation."""
    out = {"A_negative_from": None, "B_positive_all": True}
    for c in range(1, 101):
        al = alpha_of(c)
        one = QS(Fraction(c, 2), Fraction(1, 2), c * c + 4)
        A = QS(1, 0, c * c + 4) + one - one * one / 4
        B = one * one - one - Fraction(1, 4)
        sa = A.sign()
        sb = B.sign()
        if c <= 4:
            check(sa > 0, "B:A-pos c=%d" % c)
        else:
            check(sa < 0, "B:A-neg c=%d" % c)
            if out["A_negative_from"] is None:
                out["A_negative_from"] = c
        check(sb > 0, "B:B-pos c=%d" % c)
        # 4a^2+4a-1 sign via QS: 4A = (4a^2+4a-1)/a^2 has same sign
        quad = 4 * al * al + 4 * al - 1
        if c <= 4:
            check(quad.sign() > 0, "B:quad-pos c=%d" % c)
        else:
            check(quad.sign() < 0, "B:quad-neg c=%d" % c)
        # 4-4a-a^2 > 0 (B>0 numerator)
        lin = QS(4, 0, c * c + 4) - 4 * al - al * al
        check(lin.sign() > 0, "B:lin-pos c=%d" % c)
    # alpha strictly decreasing in c (exact bound comparison)
    for c in range(1, 101):
        a1 = alpha_of(c)
        a2 = alpha_of(c + 1)
        check(a2.ub_prec() < a1.lb_prec(), "B:alpha-dec c=%d" % c)
    # rho = (sqrt2-1)/2 is the unique positive root of 4x^2+4x-1
    rho = QS(Fraction(-1, 2), Fraction(1, 2), 2)
    check((4 * rho * rho + 4 * rho - 1).is_zero(), "B:rho-root")
    # vertex of 4x^2+4x-1 at x=-1/2 < 0 => strictly increasing on [0,inf)
    dquad = LP({2: 4, 1: 4, 0: -1}).deriv()
    check(dquad == LP({1: 8, 0: 4}), "B:quad-deriv")
    check(dquad.t[0] > 0 and dquad.t[1] > 0, "B:quad-inc")
    # boundary instances: a_4 > rho > a_5 (via the quadratic, monotone on x>=0)
    a4 = alpha_of(4)
    a5 = alpha_of(5)
    check((4 * a4 * a4 + 4 * a4 - 1).sign() > 0, "B:a4-above-rho")
    check((4 * a5 * a5 + 4 * a5 - 1).sign() < 0, "B:a5-below-rho")
    # 4-4a-a^2 decreasing in a, positive at a_1 (covers all c >= 1)
    a1v = alpha_of(1)
    check((QS(4, 0, 5) - 4 * a1v - a1v * a1v).sign() > 0, "B:lin-at-c1")
    dlin = LP({2: -1, 1: -4, 0: 4}).deriv()
    check(dlin == LP({1: -2, 0: -4}), "B:lin-deriv")
    check(dlin.t[0] < 0 and dlin.t[1] < 0, "B:lin-dec")
    return out


# ---------------------------------------------------------------- part C

def part_c():
    """Direct margin table (integers/Fractions only)."""
    anchor = margin_direct(5, 2)
    check(anchor == Fraction(-73, 4), "C:anchor-5-2")
    check(anchor < 0, "C:anchor-neg")
    m12 = margin_direct(1, 2)
    check(m12 == Fraction(-1, 4), "C:margin-1-2")
    check(m12 < 0, "C:margin-1-2-neg")
    # independent recomputation of the K2364 part C negative side
    for c in range(5, 41):
        for n in range(2, 201, 2):
            m = margin_direct(c, n)
            check(m < 0, "C:neg c=%d n=%d" % (c, n))
    # new territory c in 41..80
    for c in range(41, 81):
        for n in range(2, 61, 2):
            m = margin_direct(c, n)
            check(m < 0, "C:neg-new c=%d n=%d" % (c, n))
    # MON-U consequence: margin(c,n) < margin(c,2) for n >= 4 (sample)
    for c in range(5, 81):
        m2 = margin_direct(c, 2)
        nmax = 40 if c <= 20 else 20
        for n in range(4, nmax + 1, 2):
            check(margin_direct(c, n) < m2, "C:mon-u c=%d n=%d" % (c, n))
    # MON-ALPHA consequence: margin(c,2) < margin(5,2) for c > 5 (sample)
    for c in range(6, 81):
        check(margin_direct(c, 2) < anchor, "C:mon-alpha c=%d" % c)
    return {"anchor_5_2": "-73/4", "margin_1_2": "-1/4"}


# ---------------------------------------------------------------- part D

R_BOUND = Fraction(193, 1000)


def psi_lp():
    """P(a) = (4a^2+4a-1)a^-4 + (4-4a-a^2)a^4 as Laurent poly."""
    return LP({2: 4, 1: 4, 0: -1}).shift(-4).add(
        LP({2: -1, 1: -4, 0: 4}).shift(4))


def part_d():
    """MON-ALPHA machinery: symbolic identity + exact rational bounds."""
    one_p_a2 = LP({0: 1, 2: 1})          # 1 + a^2
    P = psi_lp()
    Pp = P.deriv()
    Q = Pp.mul(one_p_a2).add(P.shift(1).smul(-2))   # P'(1+a^2) - 2aP
    S = Q.shift(5)                                    # a^5 Q
    T1 = LP({2: -8, 1: -12, 0: 4}).mul(one_p_a2)
    T2 = LP({2: -6, 1: -20, 0: 16}).mul(
        LP({0: 1, 2: 1}).shift(8))
    T3 = LP({2: 4, 1: 4, 0: -1}).shift(2).smul(-2)
    T4 = LP({2: -1, 1: -4, 0: 4}).shift(10).smul(-2)
    T = T1.add(T2).add(T3).add(T4)
    check(S == T, "D:laurent-identity")
    # LP self-tests against Fraction evaluation
    t1 = LP({1: 1, 2: 1})
    check(t1.deriv() == LP({0: 1, 1: 2}), "D:lp-selftest-deriv")
    check(LP({3: 5}).deriv() == LP({2: 15}), "D:lp-mon deriv")
    x = Fraction(3, 7)
    check(LP({2: 2}).mul(LP({1: 3})).eval_frac(x)
          == (2 * x * x) * (3 * x), "D:lp-selftest-mul")
    check(LP({3: 5}).deriv().eval_frac(x) == 15 * x * x,
          "D:lp-mon deriv-eval")
    for a in (Fraction(1, 7), Fraction(3, 5), R_BOUND):
        check(S.eval_frac(a) == T.eval_frac(a), "D:S=T-eval a=%s" % a)
    # psi form: margin(c,2) = P(a_c)/(4(1+a_c^2)) - 4 for c in 1..80
    for c in range(1, 81):
        al = alpha_of(c)
        one = QS(Fraction(c, 2), Fraction(1, 2), c * c + 4)
        Pv = P.eval_qs(al, one)
        psi_val = Pv / (4 * (QS(1, 0, c * c + 4) + al * al)) - 4
        check(psi_val == QS(margin_direct(c, 2), 0, c * c + 4),
              "D:psi-form c=%d" % c)
    # psi(a_5) = -73/4 exactly
    a5 = alpha_of(5)
    one5 = QS(Fraction(5, 2), Fraction(1, 2), 29)
    Pv = P.eval_qs(a5, one5)
    psi5 = Pv / (4 * (QS(1, 0, 29) + a5 * a5)) - 4
    check(psi5 == QS(Fraction(-73, 4), 0, 29), "D:psi-a5")
    # a_5 < r
    check((QS(R_BOUND, 0, 29) - a5).sign() > 0, "D:r-gt-a5")
    # exact rational bounds at r = 193/1000
    r = R_BOUND
    f_r = 4 - 12 * r - 8 * r * r
    check(f_r > 0, "D:f-r-pos")
    g_r = 16 - 20 * r - 6 * r * r
    check(g_r > 0, "D:g-r-pos")
    q_r = 4 * r * r + 4 * r - 1
    check(q_r < 0, "D:q-r-neg")
    h_r = 4 - 4 * r - r * r
    check(h_r > 0, "D:h-r-pos")
    LB = f_r - 8 * r ** 10
    check(LB > 0, "D:LB-pos")
    # monotonicity of the bound functions: derivative sign checks
    f = LP({2: -8, 1: -12, 0: 4})
    df = f.deriv()
    check(df == LP({1: -16, 0: -12}), "D:f-deriv")
    check(df.t[1] < 0 and df.t[0] < 0, "D:f-dec")
    g = LP({2: -6, 1: -20, 0: 16})
    dg = g.deriv()
    check(dg == LP({1: -12, 0: -20}), "D:g-deriv")
    check(dg.t[1] < 0 and dg.t[0] < 0, "D:g-dec")
    q = LP({2: 4, 1: 4, 0: -1})
    dq = q.deriv()
    check(dq == LP({1: 8, 0: 4}), "D:q-deriv")
    check(dq.t[1] > 0 and dq.t[0] > 0, "D:q-inc")
    hh = LP({2: -1, 1: -4, 0: 4})
    dh = hh.deriv()
    check(dh == LP({1: -2, 0: -4}), "D:h-deriv")
    check(dh.t[1] < 0 and dh.t[0] < 0, "D:h-dec")
    # f(0)=4>0, g(0)=16>0 (with decreasing => positive on (0,r])
    check(f.eval_frac(0) == 4, "D:f0")
    check(g.eval_frac(0) == 16, "D:g0")
    check(q.eval_frac(0) == -1, "D:q0")
    # psi strictly increasing on the rational grid k/1000, k=1..193
    prev = None
    for k in range(1, 194):
        a = Fraction(k, 1000)
        Pv = P.eval_frac(a)
        val = Pv / (4 * (1 + a * a)) - 4
        if prev is not None:
            check(val > prev, "D:psi-grid k=%d" % k)
        prev = val
    return {"LB": str(LB), "f_r": str(f_r)}


# ---------------------------------------------------------------- part E

class SkipBig(Exception):
    pass


def h_sign_int(c, D, px, py):
    a = 2 * py + c * px
    b = px
    if b <= 0:
        if a >= 0:
            return 1
        return 1 if a * a <= b * b * D else -1
    if a < 0:
        return -1
    return 1 if a * a >= b * b * D else -1


def brute_pair(c, P1, P2, max_pts=3000000):
    """Exact strip enumeration of H cap witness disk for the pair
    (P1, P2) with the lambda0-heuristic witness
    s = m + lambda0*v, lambda0 = -(|w|^2+16)/8, w = P2-P1.
    Windows derived only from |p-s|^2 <= R^2 and h(p) >= 0 (outward
    rational rounding); final decision pure integer (8-scaled)."""
    D = c * c + 4
    al = QS(Fraction(-c, 2), Fraction(1, 2), D)
    w = (P2[0] - P1[0], P2[1] - P1[1])
    w2 = w[0] ** 2 + w[1] ** 2
    m = (Fraction(P1[0] + P2[0], 2), Fraction(P1[1] + P2[1], 2))
    v = (-w[1], w[0])
    lam = Fraction(-(w2 + 16), 8)
    s = (m[0] + lam * v[0], m[1] + lam * v[1])
    R2 = Fraction(w2, 4) + lam * lam * w2
    R64 = R2 * 64
    assert R64.denominator == 1
    R64 = R64.numerator
    s8 = (s[0] * 8, s[1] * 8)
    assert s8[0].denominator == 1 and s8[1].denominator == 1
    s8 = (s8[0].numerator, s8[1].numerator)
    hs = QS(s[1], 0, D) - al * s[0]
    one_a2 = QS(1, 0, D) + al * al
    K0 = one_a2 * R2
    if hs.sign() < 0:
        K1 = K0 - hs * hs
    else:
        K1 = K0
    check(K1.sign() > 0, "E:K1 c=%d %s" % (c, str(P1)))

    def sqrt_rat_ub(mfrac):
        mn, md = mfrac.numerator, mfrac.denominator
        rr = isqrt(mn * md)
        return Fraction(rr + 1, md)

    K1_ub = K1.ub_prec()
    K0_ub = K0.ub_prec()
    sK1 = sqrt_rat_ub(K1_ub)
    sK0 = sqrt_rat_ub(K0_ub)
    hmax_ub = hs.ub_prec() + sK0
    As = QS(s[0], 0, D) + al * s[1]
    lo_qs = (As - sK1 - al * hmax_ub) / one_a2
    hi_qs = (As + sK1) / one_a2
    x0 = qs_ceil(lo_qs)
    x1 = qs_floor(hi_qs)
    if x1 - x0 > 4000000:
        return {"verdict": "SKIPPED_BIG_WINDOW", "window": [x0, x1]}
    ties = []
    viol = []
    npts = 0
    s8x, s8y = s8
    for x in range(x0, x1 + 1):
        yh = qs_ceil(al * x)
        dx8 = 8 * x - s8x
        rem = R64 - dx8 * dx8
        if rem < 0:
            continue
        dy8 = isqrt(rem)
        ylo = -((dy8 - s8y) // 8)
        yhi = (s8y + dy8) // 8
        if yhi < yh:
            continue
        if ylo < yh:
            ylo = yh
        for y in range(ylo, yhi + 1):
            npts += 1
            if npts > max_pts:
                return {"verdict": "SKIPPED_BIG_POINTS",
                        "window": [x0, x1], "points_scanned": npts}
            dyv = 8 * y - s8y
            val = dx8 * dx8 + dyv * dyv
            if val <= R64 and h_sign_int(c, D, x, y) >= 0:
                if val == R64:
                    ties.append([x, y])
                else:
                    viol.append([x, y])
    # internal consistency: both pair points lie on the circle
    check(list(P1) in ties and list(P2) in ties,
          "E:pair-on-circle c=%d %s %s" % (c, str(P1), str(P2)))
    ties.sort()
    viol.sort()
    origin_in = [0, 0] in viol
    om = s[0] * s[0] + s[1] * s[1] - R2
    # trimmed, deterministic JSON payload (counts + samples, no bulk)
    return {"verdict": "SCANNED", "window": [x0, x1],
            "points_scanned": npts, "hs_sign": hs.sign(),
            "n_ties": len(ties), "n_violators": len(viol),
            "ties": ties[:8], "violators": viol[:8],
            "origin_in_violators": origin_in,
            "origin_margin": [om.numerator, om.denominator],
            "R2": [R2.numerator, R2.denominator],
            "P1": list(P1), "P2": list(P2)}


def part_e():
    """Brute: new forward fail instances + backward lambda0-probes."""
    results = []
    # forward family, new c beyond the 22 published instances
    for c in (9, 10, 11, 12, 15, 20):
        conv = convs(c, 2)
        t1, d = conv[1], conv[2]
        t2 = (t1[0] + d[0], t1[1] + d[1])
        out = brute_pair(c, t1, t2)
        rec = {"kind": "forward-fail", "c": c, "n": 2}
        rec.update(out)
        if out.get("verdict") == "SCANNED":
            ok = check(out["origin_in_violators"], "E:origin c=%d n=2" % c)
            check(out["n_violators"] == 1, "E:only-origin c=%d" % c)
            check(out["ties"] == [list(t1), list(t2)],
                  "E:ties-on-circle c=%d" % c)
            # |0-s|^2 - R^2 == margin(c,2) (Theorem A at the origin)
            check(Fraction(*out["origin_margin"]) == margin_direct(c, 2),
                  "E:origin-margin c=%d" % c)
            rec["result"] = "ORIGIN_VIOLATES" if ok else "FAIL"
        results.append(rec)
    # backward probes: even n, pair (t1, t1 - d)
    for (c, n) in ((1, 2), (2, 2), (3, 2), (4, 2), (1, 4), (1, 6)):
        conv = convs(c, n)
        t1, d = conv[n - 1], conv[n]
        P2 = (t1[0] - d[0], t1[1] - d[1])
        out = brute_pair(c, t1, P2)
        rec = {"kind": "backward-even", "c": c, "n": n}
        rec.update(out)
        if out.get("verdict") == "SCANNED":
            if out["n_violators"] > 0:
                rec["result"] = "LAM0_VIOLATES"
            elif out["ties"] == sorted([list(t1), list(P2)]):
                rec["result"] = "LAM0_EXACT_2TIE"
                check(True, "E:backward-2tie c=%d n=%d" % (c, n))
            else:
                rec["result"] = "TIES_NOT_PAIR"
        results.append(rec)
    # backward probes: odd n mirrored, pair (conv_n, conv_n - conv_{n-1})
    for (c, n) in ((1, 1), (1, 3), (2, 3), (3, 3), (1, 5)):
        conv = convs(c, n)
        t1, d = conv[n], conv[n - 1]
        P2 = (t1[0] - d[0], t1[1] - d[1])
        out = brute_pair(c, t1, P2)
        rec = {"kind": "backward-odd", "c": c, "n": n}
        rec.update(out)
        if out.get("verdict") == "SCANNED":
            if out["n_violators"] > 0:
                rec["result"] = "LAM0_VIOLATES"
            elif out["ties"] == sorted([list(t1), list(P2)]):
                rec["result"] = "LAM0_EXACT_2TIE"
                check(True, "E:backward-odd-2tie c=%d n=%d" % (c, n))
            else:
                rec["result"] = "TIES_NOT_PAIR"
        results.append(rec)
    return results


# ---------------------------------------------------------------- part F

def part_f():
    """ODD-EXIT + RELABEL (K2364 next-task (b), consecutive scope)."""
    # h(conv_k) = (-1)^(k+1) alpha^(k+1)
    for c in range(1, 21):
        al = alpha_of(c)
        conv = convs(c, 40)
        for k in range(0, 41):
            hk = QS(conv[k][1], 0, c * c + 4) - al * conv[k][0]
            want = -(al ** (k + 1)) if k % 2 == 0 else (al ** (k + 1))
            check(hk == want, "F:h-conv c=%d k=%d" % (c, k))
    # odd n: mirrored basis + forward exit + H-compatible relabel
    for c in range(1, 21):
        conv = convs(c, 40)
        for n in range(1, 40, 2):
            t1, d = conv[n], conv[n - 1]
            det = t1[0] * d[1] - t1[1] * d[0]
            check(det == -1, "F:det-mirror c=%d n=%d" % (c, n))
            # h(t1) > 0, h(d) < 0, h(t1 + b d) < 0 for b >= 1
            for b in (0, 1, 2, 3):
                p = (t1[0] + b * d[0], t1[1] + b * d[1])
                hp = QS(p[1], 0, c * c + 4) - alpha_of(c) * p[0]
                if b == 0:
                    check(hp.sign() > 0, "F:h-t1 c=%d n=%d" % (c, n))
                else:
                    check(hp.sign() < 0, "F:exit c=%d n=%d b=%d" % (c, n, b))
            # H-membership by pure integers on the same points
            for b in (0, 1, 2):
                p = (t1[0] + b * d[0], t1[1] + b * d[1])
                sg = h_sign_int(c, c * c + 4, p[0], p[1])
                if b == 0:
                    check(sg > 0, "F:h-t1-int c=%d n=%d" % (c, n))
                else:
                    check(sg < 0, "F:exit-int c=%d n=%d b=%d" % (c, n, b))
            # h(t1) = alpha^(n+1) and the alpha^n(alpha - b) identity
            al = alpha_of(c)
            h1 = QS(t1[1], 0, c * c + 4) - al * t1[0]
            check(h1 == al ** (n + 1), "F:h-t1-val c=%d n=%d" % (c, n))
            hd = QS(d[1], 0, c * c + 4) - al * d[0]
            check(hd == -(al ** n), "F:h-d-val c=%d n=%d" % (c, n))
            for b in (1, 2, 3):
                want = (al ** n) * (al - b)
                p = (t1[0] + b * d[0], t1[1] + b * d[1])
                hp = QS(p[1], 0, c * c + 4) - al * p[0]
                check(hp == want, "F:exit-val c=%d n=%d b=%d" % (c, n, b))
            # relabel: (conv_n, conv_n + conv_{n+1}) is the even family
            d2 = conv[n + 1]
            det2 = t1[0] * d2[1] - t1[1] * d2[0]
            check(det2 == -1, "F:det-relabel c=%d n=%d" % (c, n))
            s2 = (t1[0] + d2[0], t1[1] + d2[1])
            h2 = QS(s2[1], 0, c * c + 4) - al * s2[0]
            check(h2.sign() > 0, "F:relabel-in-H c=%d n=%d" % (c, n))
            check(h2 == (al ** (n + 1)) * (QS(1, 0, c * c + 4) - al),
                  "F:relabel-h-val c=%d n=%d" % (c, n))
            # and the even-family instance (c, n+1) uses exactly these
            I = Inst(c, n + 1)
            check(I.t1 == t1 and I.d == d2,
                  "F:relabel-inst c=%d n=%d" % (c, n))
    return {"ok": True}


# ---------------------------------------------------------------- main

def main():
    out = {}
    out["part_a"] = part_a()
    out["part_b"] = part_b()
    out["part_c"] = part_c()
    out["part_d"] = part_d()
    out["part_e"] = part_e()
    out["part_f"] = part_f()
    with open(sys.argv[1] if len(sys.argv) > 1 else "tmo-log.json",
              "w") as fh:
        json.dump(out, fh, sort_keys=True, indent=1)
        fh.write("\n")
    print("METORIGIN_OK checks=%d failures=%d"
          % (CHECKS[0], len(FAILURES)))
    return 0 if not FAILURES else 1


if __name__ == "__main__":
    sys.exit(main())
