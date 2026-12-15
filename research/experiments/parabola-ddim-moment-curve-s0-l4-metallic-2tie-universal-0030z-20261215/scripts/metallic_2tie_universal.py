#!/usr/bin/env python3
# -*- coding: utf-8 -*-
r"""metallic 2-tie universal theorem verifier (s0 fast lane, 2026-12-15).

THEOREM METAL-2TIE (hand proofs A/B/C + machine-universal part D).

Fix integer c >= 1, alpha = (sqrt(c^2+4)-c)/2 in (0,1), alpha^2+c*alpha-1=0,
1/alpha = (c+sqrt(c^2+4))/2, L = sqrt(c^2+4) = c+2*alpha.  H = {y >= alpha x},
D = H cap Z^2, payoff phi_s(x) = -|x-s|^2 (K2362/K2363 convention, A = I).

Convergents conv_k = (q_k, p_k) of [0; c, c, ...]: p_0=0,q_0=1, then
p_k = c*p_{k-1}+p_{k-2}, q_k = c*q_{k-1}+q_{k-2}.  For even n >= 2 set

    t1 = conv_{n-1},  d = conv_n,  t2 = t1 + d,  v = (-d_y, d_x),
    lambda0 = -(d2+16)/8  (d2 = |d|^2),  s = (t1+t2)/2 + lambda0 * v.

MAIN CLAIM.  For c in {1,2,3,4} and even n >= 2 with (c,n) != (1,2),
the argmax of phi_s over D is EXACTLY {t1, t2} (exact 2-tie).
For c in {5,...,40} (all even n >= 2) and for (c,n) = (1,2), the origin
(0,0) in D is STRICTLY closer to s than t1/t2, so this witness fails
(counterexample: the universal family starts at n=4 for c=1).

PROOF STRUCTURE (all grades disclosed; hand steps are re-verified
machine-exactly below).

Lemma METAL (hand, machine-checked in part A):
  det(conv_{k-1}, conv_k) = (-1)^(k-1); for even n: det(t1,d) = -1 so
  {t1, d} is a unimodular basis of Z^2; every p in Z^2 is p = a*t1 + b*d
  with integers a = -det(p,d), b = -det(t1,p).
  h(p) = p_y - alpha*p_x (h(conv_k) = (-1)^(k+1) alpha^(k+1)):
  h(t1) = alpha^n > 0, h(d) = -alpha^(n+1), h(t2) = alpha^n*(1-alpha) > 0,
  so t1, t2 in H.  h(p) = alpha^n*(a - alpha*b) for p = a*t1+b*d.
  mu(p) = p_x + alpha*p_y: mu(conv_k) = alpha^(-k).
  Q_c(p) = p_x^2 - c*p_x*p_y - p_y^2 = mu(p)*mu'(p), mu' = p_x - p_y/alpha:
  Q_c(d) = (-1)^n, Q_c(t1) = -1, Q_c(t2) = -c.
  Closed forms (n even; G = (1+alpha^2)/L^2):
    d2  = |conv_n|^2     = G*(alpha^(-2n-2) + alpha^(2n))
    T2  = |conv_(n-1)|^2 = G*(alpha^(-2n) + alpha^(2n-2))
    tau = t1 . d         = G*(alpha^(-2n-1) - alpha^(2n-1))
  Asymptotic tangency: R/dist(s, line) -> 1 (the witness circle is
  asymptotically tangent to the boundary line from below).

Theorem A (hand, domain-free line safety; part A/E checks):
  With A_p = (p-t1).(p-t2) = |p-m|^2 - d2/4 (m = (t1+t2)/2) and
  B_p = v.(p-t1) = a-1 (v.t1 = det(d,t1) = +1 for even n):
    |p-s|^2 - R^2 = A_p - 2*lambda0*B_p,  R^2 = d2/4 + lambda0^2*d2.
  Feasibility of p (not beating the tie) is exactly
    F(a,b) := 4*A_p + (d2+16)*(a-1) >= 0.
  Line a >= 2: A_p >= -d2/4 gives F >= 16 > 0 (strict, all b).
  Line a = 1: A_p = b*(b-1)*d2, F = 4*b*(b-1)*d2 > 0 unless b in {0,1}
  (b=0 is t1, b=1 is t2).  So no point of any other line even ties.

Theorem B (hand reduction; part E crosschecks against brute force):
  Lines a <= 0 (k = 1-a >= 1): H-membership is b <= (1-k)/alpha =: x_k,
  and x_k <= 0 < 1/2 <= b*(k) := k*tau/d2 + 1/2 (vertex of the upward
  parabola b -> F(1-k, b)), so F is decreasing on (-inf, b*(k)] and
    F(1-k, b) >= F(1-k, x_k) =: f(k)   for every H-point b <= x_k.
  f(k) = a2*k^2 - a1*k + a0 with (1/alpha = c+alpha):
    a2 = 4*T2 + 8*tau/alpha + 4*d2/alpha^2
    a1 = 4*tau*(2-alpha)/alpha + 4*d2*(2-alpha)/alpha^2 + (d2+16)
    a0 = 4*d2*(1-alpha)/alpha^2
  Hence: f(k) > 0 for all integers k >= 1  ==>  exact 2-tie.

Theorem C (hand): a2 > 0 (a2 = 4*|t1 + d/alpha|^2), so f is increasing
  on [k*, inf), k* = a1/(2*a2).  If a1 <= 2*a2 (k* <= 1) and f(1) > 0
  then f(k) > 0 for all k >= 1.

Theorem D (machine-universal, part C+D): for each c in 1..40 the two
  conditions (vertex: a1 <= 2*a2; margin: f(1) > 0) and the origin margin
  t1.t2 - (d2+16)/4 are checked EXACTLY for all even n in [2, 200], and
  for all even n > 200 via the exact degree-2 closed-form decomposition
  X(n) = P + Q*alpha^(2n) + R*alpha^(4n) (Vandermonde-solved at
  n=2,4,6, verified at 97 further even n, then bounded with the exact
  rational tail bound alpha^(400) <= B_c).  Result:
    c in {1,2,3,4} minus the exception (1,2): vertex OK and f(1) > 0 for
        ALL even n >= 2  ==>  exact 2-tie (universal, with A+B+C).
    c in {5,...,40} and (c,n)=(1,2): f(1) < 0 and the origin margin
        t1.t2 - (d2+16)/4 < 0 for ALL even n >= 2, i.e. the origin is a
        strict violator (brute-confirmed on small instances in part B).
  The c=4/5 boundary is sharp: sigma_c = alpha_c + 1/2 satisfies
  sigma_c^2 > 1/2 exactly iff c <= 4 (part D).

Part B (brute strip, computed): for the listed instances every lattice
  point of H inside the witness disk is enumerated exactly (rational
  outward-rounded windows derived from |p-s|^2 <= R^2 and h(p) >= 0 only;
  final decision by pure integer arithmetic on 8-scaled coordinates)
  and the argmax is determined.  golden j=5..11 and Pell n=2,4,6 are
  independent re-verifications of the K2363 published instances;
  golden j=3, j=13, c=3, c=4 families are NEW.

All arithmetic is exact (Fraction / Z[sqrt(D)]); no floats anywhere.
Output: TIE2METAL_OK checks=<N> failures=0 on stdout, JSON log on disk.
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
        """Rational upper bound |x|+|y|*ceil(sqrt(D)) >= self."""
        cs = isqrt(self.D)
        if cs * cs < self.D:
            cs += 1
        return abs(self.x) + abs(self.y) * cs

    def ub_prec(self):
        """TIGHT rational upper bound of x+y*sqrt(D) (error < |y|*10^-30)."""
        sc = 10 ** 30
        lo = isqrt(self.D * sc * sc)   # floor(sqrt(D)*sc)
        hi = lo + 1                    # > sqrt(D)*sc
        if self.y >= 0:
            return self.x + self.y * Fraction(hi, sc)
        return self.x + self.y * Fraction(lo, sc)

    def lb_prec(self):
        """TIGHT rational lower bound of x+y*sqrt(D) (error < |y|*10^-30)."""
        return -(-self).ub_prec()

    def __str__(self):
        return "QS(%s,%s,%d)" % (self.x, self.y, self.D)


def qs_floor(z):
    """Exact floor of QS element z = x + y*sqrt(D), returned as a python int.

    D = c^2+4 is never a perfect square for c >= 1 (m^2-c^2=4 has no
    solution with c >= 1), so x+y*sqrt(D) is irrational whenever y != 0
    and is never an integer; rational bounds pin the floor down.
    The naive decomposition floor(x)+floor(y*sqrt(D)) is WRONG when the
    two fractional parts sum across an integer (e.g. 1.5-1.5*sqrt(5) =
    -1.854 has floor -2, not floor(1.5)+floor(-3.354) = -3); that bug
    made the H-side line bound yh = ceil(alpha*x) too large by 1 and
    dropped lattice ties from the scan.
    """
    if z.y == 0:
        return z.x.numerator // z.x.denominator
    k = 32
    while True:
        sc = 1 << k
        s = isqrt(z.D * sc * sc)      # s <= sqrt(D)*sc < s+1
        if z.y >= 0:
            lo = z.x + z.y * Fraction(s, sc)
            hi = z.x + z.y * Fraction(s + 1, sc)
        else:
            lo = z.x + z.y * Fraction(s + 1, sc)
            hi = z.x + z.y * Fraction(s, sc)
        flo = lo.numerator // lo.denominator
        fhi = hi.numerator // hi.denominator
        # lo <= z < hi and floor(lo) == floor(hi)  =>  floor(z) = flo
        if flo == fhi:
            return flo
        k *= 2


def qs_ceil(z):
    return -qs_floor(-z)


# ---------------------------------------------------------------- instance

class Inst:
    """One (c, n) instance, exact arithmetic only."""

    def __init__(self, c, n):
        assert c >= 1 and n >= 2 and n % 2 == 0
        self.c = c
        self.n = n
        self.D = c * c + 4
        # alpha = (sqrt(D)-c)/2 ; 1/alpha = (c+sqrt(D))/2 ; L = sqrt(D)
        self.alpha = QS(Fraction(-c, 2), Fraction(1, 2), self.D)
        self.one_over_alpha = QS(Fraction(c, 2), Fraction(1, 2), self.D)
        self.L = QS(0, 1, self.D)
        # convergents
        conv = [(1, 0), (c, 1)]
        for k in range(2, n + 1):
            conv.append((c * conv[-1][0] + conv[-2][0],
                         c * conv[-1][1] + conv[-2][1]))
        self.conv = conv
        self.t1 = conv[n - 1]
        self.d = conv[n]
        self.t2 = (self.t1[0] + self.d[0], self.t1[1] + self.d[1])
        self.d2 = self.d[0] ** 2 + self.d[1] ** 2
        self.T2 = self.t1[0] ** 2 + self.t1[1] ** 2
        self.tau = self.t1[0] * self.d[0] + self.t1[1] * self.d[1]
        self.t1t2 = self.T2 + self.tau
        # lambda0, s (Fractions), R^2
        self.lam = Fraction(-(self.d2 + 16), 8)
        v = (-self.d[1], self.d[0])
        self.v = v
        self.s = (Fraction(self.t1[0] + self.t2[0], 2) + self.lam * v[0],
                  Fraction(self.t1[1] + self.t2[1], 2) + self.lam * v[1])
        self.R2 = Fraction(self.d2, 4) + self.lam * self.lam * self.d2
        R64 = self.R2 * 64
        assert R64.denominator == 1
        self.R2_64 = R64.numerator
        s8 = (self.s[0] * 8, self.s[1] * 8)
        assert s8[0].denominator == 1 and s8[1].denominator == 1
        self.s8 = (s8[0].numerator, s8[1].numerator)
        # quadratic criterion coefficients (QS)
        ia = self.one_over_alpha
        ia2 = ia * ia
        self.a2 = 4 * self.T2 + 8 * self.tau * ia + 4 * self.d2 * ia2
        self.a1 = (4 * self.tau * (2 - self.alpha) * ia
                   + 4 * self.d2 * (2 - self.alpha) * ia2 + (self.d2 + 16))
        self.a0 = 4 * self.d2 * (1 - self.alpha) * ia2
        self.f1 = self.a2 - self.a1 + self.a0

    def h(self, px, py):
        """h(p) = p_y - alpha*p_x as QS (p integer point)."""
        return QS(py, 0, self.D) - self.alpha * px

    def h_qs(self, sx, sy):
        """h at Fraction coordinates."""
        return QS(sy, 0, self.D) - self.alpha * sx

    def h_sign_int(self, px, py):
        """Exact sign of h(p) by pure integers: 2*py + c*px vs px*sqrt(D)."""
        a = 2 * py + self.c * px
        b = px
        if b <= 0:
            if a >= 0:
                return 1
            return 1 if a * a <= b * b * self.D else -1
        if a < 0:
            return -1
        return 1 if a * a >= b * b * self.D else -1

    def fk(self, k):
        """f(k) = a2 k^2 - a1 k + a0 as QS, k integer."""
        return self.a2 * (k * k) - self.a1 * k + self.a0

    def ab_of(self, px, py):
        """(a,b) coordinates of integer point p in basis {t1, d}."""
        det = -1  # det(t1,d) = (-1)^(n-1), n even
        a = (px * self.d[1] - py * self.d[0]) // det
        b = (self.t1[0] * py - self.t1[1] * px) // det
        return a, b


# ---------------------------------------------------------------- part A

def part_a():
    """Lemma METAL identities, exact, c in 1..40, even n in 2..40."""
    for c in range(1, 41):
        for n in range(2, 41, 2):
            I = Inst(c, n)
            al = I.alpha
            D = I.D
            one = QS(1, 0, D)
            # alpha satisfies alpha^2 + c alpha - 1 = 0; 1/alpha = c+alpha
            check(al * al + al * c == 1, "A:alpha-poly c=%d" % c)
            check(I.one_over_alpha * al == 1, "A:alpha-inv c=%d" % c)
            # sigma_c^2 vs 1/2 boundary (c <= 4 iff > 1/2)
            sig = al + Fraction(1, 2)
            sig2m = sig * sig - Fraction(1, 2)
            if c <= 4:
                check(sig2m.sign() > 0, "A:sigma-bound c=%d" % c)
            else:
                check(sig2m.sign() < 0, "A:sigma-bound c=%d" % c)
            # closed form of convergents:
            # conv_k = alpha^(-k) A + (-1)^k alpha^k B,
            # A = (1/(alpha L), 1/L), B = (alpha/L, -1/L)
            Avec = (I.one_over_alpha / I.L, one / I.L)
            Bvec = (al / I.L, -one / I.L)
            am = one      # alpha^(-k), incremental
            apk = one     # alpha^k, incremental
            for k in range(0, n + 1):
                if k > 0:
                    am = am / al
                    apk = apk * al
                sgn = 1 if k % 2 == 0 else -1
                qx = am * Avec[0] + apk * (Bvec[0] if sgn == 1 else -Bvec[0])
                py = am * Avec[1] + apk * (Bvec[1] if sgn == 1 else -Bvec[1])
                check(qx == I.conv[k][0] and py == I.conv[k][1],
                      "A:conv-closed c=%d k=%d" % (c, k))
            # determinants
            dkm1 = I.t1[0] * I.d[1] - I.t1[1] * I.d[0]
            check(dkm1 == -1, "A:det c=%d n=%d" % (c, n))
            # Q_c values
            def Qc(p):
                return p[0] * p[0] - c * p[0] * p[1] - p[1] * p[1]
            check(Qc(I.d) == 1, "A:Qc-d c=%d n=%d" % (c, n))
            check(Qc(I.t1) == -1, "A:Qc-t1 c=%d n=%d" % (c, n))
            check(Qc(I.t2) == -c, "A:Qc-t2 c=%d n=%d" % (c, n))
            # h values
            check(I.h(*I.t1) == al ** n, "A:h-t1 c=%d n=%d" % (c, n))
            check(I.h(*I.d) == -(al ** (n + 1)), "A:h-d c=%d n=%d" % (c, n))
            check(I.h(*I.t2) == al ** n * (1 - al), "A:h-t2 c=%d n=%d" % (c, n))
            check(I.h_sign_int(*I.t1) > 0, "A:h-t1-pos c=%d n=%d" % (c, n))
            check(I.h_sign_int(*I.t2) > 0, "A:h-t2-pos c=%d n=%d" % (c, n))
            # mu value
            mu_d = QS(I.d[0], 0, D) + al * I.d[1]
            am = one
            for _ in range(n):
                am = am / al
            check(mu_d == am, "A:mu-d c=%d n=%d" % (c, n))
            # closed forms for d2, T2, tau  (G = (1+alpha^2)/L^2)
            G = (one + al * al) / (I.L * I.L)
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
            # ellipse identity on a grid (polynomial identity in a,b)
            C0 = I.d2 ** 2 * ((I.d2 + 16) ** 2 + 16)
            for a in range(-2, 3):
                for b in range(-2, 3):
                    Ap = ((a - 1) ** 2 * I.T2 + (a - 1) * (2 * b - 1) * I.tau
                          + b * (b - 1) * I.d2)
                    F = 4 * Ap + (I.d2 + 16) * (a - 1)
                    X2 = 2 * (a - 1) * I.tau + (2 * b - 1) * I.d2
                    Y8 = 8 * (a - 1) + (I.d2 + 16) * I.d2
                    check(16 * I.d2 * F == 16 * X2 * X2 + Y8 * Y8 - C0,
                          "A:ellipse c=%d n=%d a=%d b=%d" % (c, n, a, b))
            # reduction identities: v.t1 = 1
            check(I.v[0] * I.t1[0] + I.v[1] * I.t1[1] == 1,
                  "A:vt1 c=%d n=%d" % (c, n))
            # basis decomposition on samples
            for p in (I.t1, I.t2, (0, 0), (1, 0), (0, 1), (3, -7)):
                a, b = I.ab_of(*p)
                check(a * I.t1[0] + b * I.d[0] == p[0] and
                      a * I.t1[1] + b * I.d[1] == p[1],
                      "A:basis c=%d n=%d p=%s" % (c, n, str(p)))
            check(I.ab_of(*I.t1) == (1, 0), "A:t1-ab c=%d n=%d" % (c, n))
            check(I.ab_of(*I.t2) == (1, 1), "A:t2-ab c=%d n=%d" % (c, n))
            check(I.ab_of(0, 0) == (0, 0), "A:origin-ab c=%d n=%d" % (c, n))
            # |t1-s|^2 = R^2 exactly, t1,t2 in H
            dt1 = ((Fraction(I.t1[0]) - I.s[0]) ** 2
                   + (Fraction(I.t1[1]) - I.s[1]) ** 2)
            check(dt1 == I.R2, "A:R2-t1 c=%d n=%d" % (c, n))
            check(I.h_sign_int(*I.t1) > 0 and I.h_sign_int(*I.t2) > 0,
                  "A:H-membership c=%d n=%d" % (c, n))
    return {"ok": True}


# ---------------------------------------------------------------- part B

def brute(inst, expect_success):
    """Exact strip enumeration of H cap (witness disk).  Returns dict."""
    I = inst
    c, D = I.c, I.D
    al = I.alpha
    one = QS(1, 0, D)
    one_a2 = one + al * al
    K0 = one_a2 * I.R2
    hs = I.h_qs(I.s[0], I.s[1])
    check(hs.sign() < 0, "B:h(s)<0 c=%d n=%d" % (c, I.n))
    Dh = -hs
    K1 = K0 - Dh * Dh
    check(K1.sign() > 0, "B:K1>0 c=%d n=%d" % (c, I.n))

    def sqrt_rat_ub_frac(m):
        """rational ub of sqrt(m) for rational m > 0."""
        mn, md = m.numerator, m.denominator
        r = isqrt(mn * md)
        return Fraction(r + 1, md)

    # tight rational over-bounds (error < |y|*10^-30 on the QS side):
    K1_ub = K1.ub_prec()
    K0_ub = K0.ub_prec()
    check(K1_ub > 0 and K0_ub > 0, "B:Kub c=%d n=%d" % (c, I.n))
    sK1 = sqrt_rat_ub_frac(K1_ub)
    sK0 = sqrt_rat_ub_frac(K0_ub)
    hmax_ub = hs.ub_prec() + sK0
    As = QS(I.s[0], 0, D) + al * I.s[1]
    # x-window:  x(1+alpha^2) in [A(s)-sqrt(K1)-alpha*h_max, A(s)+sqrt(K1)]
    lo_qs = (As - sK1 - al * hmax_ub) / one_a2
    hi_qs = (As + sK1) / one_a2
    x0 = qs_ceil(lo_qs)
    x1 = qs_floor(hi_qs)
    check(x1 >= x0, "B:window c=%d n=%d" % (c, I.n))
    s8x, s8y = I.s8
    R64 = I.R2_64
    ties = []
    viol = []
    npts = 0
    for x in range(x0, x1 + 1):
        yh = qs_ceil(al * x)          # smallest y with h(x,y) >= 0
        dx8 = 8 * x - s8x
        rem = R64 - dx8 * dx8
        if rem < 0:
            continue
        dy8 = isqrt(rem)
        ylo = -((dy8 - s8y) // 8)    # ceil((s8y-dy8)/8)
        yhi = (s8y + dy8) // 8        # floor((s8y+dy8)/8)
        if yhi < yh:
            continue
        if ylo < yh:
            ylo = yh
        for y in range(ylo, yhi + 1):
            npts += 1
            dyv = 8 * y - s8y
            val = dx8 * dx8 + dyv * dyv
            if val <= R64 and I.h_sign_int(x, y) >= 0:
                if val == R64:
                    ties.append((x, y))
                else:
                    viol.append((x, y))
    t1, t2 = I.t1, I.t2
    out = {"c": c, "n": I.n, "d2": I.d2, "t1": list(t1), "t2": list(t2),
           "d": list(I.d), "R2": [I.R2.numerator, I.R2.denominator],
           "window": [x0, x1], "points_scanned": npts,
           "ties": [list(p) for p in sorted(ties)],
           "violators": [list(p) for p in sorted(viol)]}
    if expect_success:
        ok = check(sorted(ties) == sorted([t1, t2]) and not viol,
                   "B:exact2tie c=%d n=%d" % (c, I.n))
        out["verdict"] = "EXACT_2TIE" if ok else "FAIL"
    else:
        ok = check((0, 0) in viol, "B:origin-violates c=%d n=%d" % (c, I.n))
        out["verdict"] = "ORIGIN_VIOLATES" if ok else "FAIL"
        out["origin_in_violators"] = (0, 0) in viol
    return out


def part_b():
    succ = [(1, 4), (1, 6), (1, 8), (1, 10), (1, 12), (1, 14),
            (2, 2), (2, 4), (2, 6),
            (3, 2), (3, 4),
            (4, 2), (4, 4)]
    fail = [(1, 2), (5, 2), (5, 4), (6, 2), (6, 4),
            (7, 2), (7, 4), (8, 2), (8, 4)]
    results = []
    for (c, n) in succ:
        results.append(brute(Inst(c, n), True))
    for (c, n) in fail:
        results.append(brute(Inst(c, n), False))
    return results


# ---------------------------------------------------------------- part C

def part_c():
    """Exact vertex/margin checks, c in 1..40, even n in 2..200."""
    rows = []
    for c in range(1, 41):
        for n in range(2, 201, 2):
            I = Inst(c, n)
            vertex_ok = I.a1 <= 2 * I.a2
            f1s = I.f1.sign()
            om = QS(Fraction(I.t1t2), 0, I.D) - Fraction(I.d2 + 16, 4)
            oms = om.sign()
            if c <= 4 and (c, n) != (1, 2):
                check(vertex_ok, "C:vertex c=%d n=%d" % (c, n))
                check(f1s > 0, "C:f1>0 c=%d n=%d" % (c, n))
                check(oms > 0, "C:origin-safe c=%d n=%d" % (c, n))
            else:
                check(f1s < 0, "C:f1<0 c=%d n=%d" % (c, n))
                check(oms < 0, "C:origin-violates c=%d n=%d" % (c, n))
            rows.append({"c": c, "n": n, "vertex_ok": vertex_ok,
                         "f1_sign": f1s, "origin_margin_sign": oms})
    return rows


# ---------------------------------------------------------------- part D

def solve3(xs, gs, D):
    """Solve P + Q x + R x^2 = g at 3 points; returns (P, Q, R) in QS(D)."""
    def det3(m):
        return (m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1])
                - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0])
                + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0]))
    cols = [[QS(1, 0, D) for _ in range(3)], xs, [x * x for x in xs]]
    den = det3([[cols[j][i] for j in range(3)] for i in range(3)])
    assert not den.is_zero()
    out = []
    for j in range(3):
        M = []
        for i in range(3):
            M.append([gs[i] if k == j else cols[k][i] for k in range(3)])
        out.append(det3(M) / den)
    return out


def part_d():
    """Closed-form decomposition + exact rational tail bound, c in 1..40."""
    results = []
    for c in range(1, 41):
        D = c * c + 4
        one = QS(1, 0, D)
        insts = {n: Inst(c, n) for n in (2, 4, 6)}
        al = insts[2].alpha

        def apow(m):
            return al ** m

        def ainvpow(m):
            r = one
            for _ in range(m):
                r = r / al
            return r

        xs = [apow(2 * n) for n in (2, 4, 6)]

        def g_of(I, val):
            return val * apow(2 * I.n)

        gs_f = [g_of(insts[n], insts[n].f1) for n in (2, 4, 6)]
        gs_v = [g_of(insts[n], insts[n].a1 - 2 * insts[n].a2) for n in (2, 4, 6)]
        gs_o = [g_of(insts[n],
                     QS(Fraction(insts[n].t1t2), 0, D)
                     - Fraction(insts[n].d2 + 16, 4)) for n in (2, 4, 6)]
        P_f, Q_f, R_f = solve3(xs, gs_f, D)
        P_v, Q_v, R_v = solve3(xs, gs_v, D)
        P_o, Q_o, R_o = solve3(xs, gs_o, D)
        # verify decomposition on all even n in 8..200 (97 points:
        # a nonzero degree<=2 polynomial has <= 2 roots, so equality at
        # 97 distinct x values proves the identity over Q(sqrt(D)))
        for n in range(8, 201, 2):
            I = Inst(c, n)
            x = apow(2 * n)
            gf = g_of(I, I.f1)
            gv = g_of(I, I.a1 - 2 * I.a2)
            go = g_of(I, QS(Fraction(I.t1t2), 0, D) - Fraction(I.d2 + 16, 4))
            check(P_f + Q_f * x + R_f * x * x == gf,
                  "D:decomp-f c=%d n=%d" % (c, n))
            check(P_v + Q_v * x + R_v * x * x == gv,
                  "D:decomp-v c=%d n=%d" % (c, n))
            check(P_o + Q_o * x + R_o * x * x == go,
                  "D:decomp-o c=%d n=%d" % (c, n))
        # exact alpha upper bounds: alpha < 62/100 (c=1), alpha < 1/2 (c>=2)
        if c == 1:
            check((QS(Fraction(62, 100), 0, D) ** 2 + Fraction(62, 100)
                   - 1).sign() > 0, "D:alpha<0.62 c=1")
            B = Fraction(62, 100) ** 400
        else:
            check((QS(Fraction(1, 2), 0, D) ** 2 + Fraction(1, 2) * c
                   - 1).sign() > 0, "D:alpha<1/2 c=%d" % c)
            B = Fraction(1, 2 ** 400)
        # tail: for even n > 200, x = alpha^(2n) <= alpha^(402) <= B < 1
        def tail_ok(P, Q, R, want_pos):
            slack = B * (Q.rat_ub() + R.rat_ub())
            if want_pos:
                return (P - slack).sign() > 0
            return (P + slack).sign() < 0

        if c <= 4:
            check(tail_ok(P_f, Q_f, R_f, True), "D:tail-f1 c=%d" % c)
            check(tail_ok(P_v, Q_v, R_v, False), "D:tail-vertex c=%d" % c)
            check(tail_ok(P_o, Q_o, R_o, True), "D:tail-origin c=%d" % c)
            check(P_f.sign() > 0, "D:P_f>0 c=%d" % c)
            check(P_v.sign() < 0, "D:P_v<0 c=%d" % c)
            check(P_o.sign() > 0, "D:P_o>0 c=%d" % c)
        else:
            check(tail_ok(P_f, Q_f, R_f, False), "D:tail-f1neg c=%d" % c)
            check(tail_ok(P_o, Q_o, R_o, False), "D:tail-oneg c=%d" % c)
            check(P_f.sign() < 0, "D:P_f<0 c=%d" % c)
            check(P_o.sign() < 0, "D:P_o<0 c=%d" % c)
        # sigma_c consistency: sign(P_f) matches sign(sigma_c^2 - 1/2)
        alI = Inst(c, 2)
        sig2m = (alI.alpha + Fraction(1, 2)) ** 2 - Fraction(1, 2)
        check((P_f.sign() > 0) == (sig2m.sign() > 0),
              "D:sigma-consistency c=%d" % c)
        results.append({
            "c": c,
            "sigma_c_squared_minus_half_sign": sig2m.sign(),
            "P_f_sign": P_f.sign(), "P_v_sign": P_v.sign(),
            "P_o_sign": P_o.sign(),
        })
    return results


# ---------------------------------------------------------------- part E

def part_e():
    """Crosschecks of the reduction (Theorem B) against brute + samples."""
    rows = []
    for (c, n) in [(1, 4), (1, 6), (1, 8), (2, 2), (2, 4), (3, 2), (4, 2)]:
        I = Inst(c, n)
        C0 = I.d2 ** 2 * ((I.d2 + 16) ** 2 + 16)
        base = (I.d2 + 16) * I.d2
        r = isqrt(C0)
        kmax = (base + r) // 8
        check(kmax >= 1, "E:kmax c=%d n=%d" % (c, n))
        # f(k) > 0 for every k in 1..kmax (all lines with a window)
        allpos = True
        for k in range(1, min(kmax, 300000) + 1):
            if I.fk(k).sign() <= 0:
                allpos = False
                check(False, "E:f(k)>0 c=%d n=%d k=%d" % (c, n, k))
                break
        check(allpos, "E:f-allpos c=%d n=%d" % (c, n))
        # F(1-k, x_k) == f(k) and monotonicity on the H side, samples
        for k in [1, 2, 3, 17, 101]:
            a = 1 - k
            xk = (1 - k) * I.one_over_alpha
            Ap = (QS((a - 1) ** 2 * I.T2, 0, I.D)
                  + (a - 1) * (2 * xk - 1) * I.tau
                  + xk * (xk - 1) * I.d2)
            Fdirect = 4 * Ap + (I.d2 + 16) * (a - 1)
            check(Fdirect == I.fk(k), "E:F=f c=%d n=%d k=%d" % (c, n, k))
            fl = qs_floor(xk)
            check(fl <= 0, "E:xk<=0 c=%d n=%d k=%d" % (c, n, k))
            for bb in range(fl - 20, fl + 1):
                Ap2 = ((a - 1) ** 2 * I.T2 + (a - 1) * (2 * bb - 1) * I.tau
                       + bb * (bb - 1) * I.d2)
                Fb = 4 * Ap2 + (I.d2 + 16) * (a - 1)
                check(Fb >= I.fk(k),
                      "E:mono c=%d n=%d k=%d b=%d" % (c, n, k, bb))
        rows.append({"c": c, "n": n, "kmax": kmax, "f_allpos": allpos})
    return rows


# ---------------------------------------------------------------- main

def main():
    out = {}
    out["part_a"] = part_a()
    out["part_b"] = part_b()
    out["part_c_summary"] = {
        "c_range": [1, 40], "n_even_range": [2, 200],
        "success_c": [1, 2, 3, 4],
        "exception": [1, 2],
        "failure_c_range": [5, 40],
    }
    rows = part_c()
    out["part_c_rows_sample"] = rows[:4] + rows[-4:]
    out["part_d"] = part_d()
    out["part_e"] = part_e()
    out["checks"] = CHECKS[0]
    out["failures"] = len(FAILURES)
    with open("output/tm2-log.json", "w") as f:
        json.dump(out, f, sort_keys=True, default=str)
    if FAILURES:
        print("TIE2METAL_FAIL checks=%d failures=%d"
              % (CHECKS[0], len(FAILURES)))
        sys.exit(1)
    print("TIE2METAL_OK checks=%d failures=0" % CHECKS[0])


if __name__ == "__main__":
    main()
