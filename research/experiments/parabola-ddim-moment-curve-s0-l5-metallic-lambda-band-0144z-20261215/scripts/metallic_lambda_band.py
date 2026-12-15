#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""K2366 kit: metallic lambda-band universal classification (s0 fast lane).

Verifies, with exact arithmetic only (stdlib, Fraction + Q(sqrt(D)), no float):

  THEOREM BAND-FWD (hand proof; identities/inequalities machine-checked here):
    forward pair {t1, t1+d} (t1=conv_{n-1}, d=conv_n, even n>=2, any c>=1):
    the exact-2-tie lambda band is ( -(T2+tau)/2 , (T2-tau)/2 ), always
    non-empty (width T2).  Lower edge = origin (universal E-argument),
    upper edge = the point 2*t1 (coords (2,0)).

  THEOREM BAND-BWD-EMPTY (hand proof): backward pair {t1-d, t1}: band =
    ( (tau-T2)/2 , (T2-tau)/2 ) is EMPTY (tau > T2 for all metallic c, n).
    No lambda on either side yields an exact 2-tie.  K2365's 11 backward
    LAM0-probe failures are instances of this universal impossibility
    (K2365 next-task (a) settled).

  THEOREM ORIGIN-EDGE + LAM0-MARGIN LAW (hand proof, all 3 families):
    T_lower = -q1.q2/2 (origin binds; E-argument), and with
    margin = q1.q2 - (d^2+16)/4:
        lambda0 - T_lower = margin/2,   lambda0 < T_upper always
    (T_upper >= phi_+(2) = 1/(2 d^2) - d^2/8 > -(d^2+16)/8).
    Hence the lambda0-witness succeeds  <=>  margin > 0, in every family.
    METAL-2TIE's dichotomy is exactly band membership.

  THEOREM MIRROR-BAND: odd-n mirror pair {conv_n - conv_{n-1}, conv_n}:
    lower edge = (tau'-T2')/2 (origin, universal), band non-empty
    (4 d'^2 (T2'-tau') + 4 > d'^4, machine-checked per instance), and
    margin' > 0 for ALL c >= 2, odd n >= 3 (E(n) >= B(alpha) > 0 with
    exact Z[sqrt(D)] checks c in 2..40 + crude rational bound c > 40),
    so lambda0 in the natural orientation IS a valid witness: NEW exact
    2-tie families on the odd side (e.g. (2,3): band (-49.5,-3.5) owns
    lambda0 = -45/8).  c=1 mirror = forward relabel (Fibonacci identity).
    K2365's backward-odd probes used the reflected side (lambda=-lambda0),
    consistent with these bands.

  EXISTENCE-ALL: every forward pair admits exact 2-ties with the explicit
    witness lambda* = -tau/2 (band midpoint); METAL-2TIE's failure side is
    lambda0-specific, not existence-level.

Parts: A identities, B band engine grids, C brute-force disk enumeration
cross-verification, D universal inequalities, E K2364/K2365 cross-walk
(22 + 17 instances with pinned origin margins and R^2 values).
"""
import json
import sys
from fractions import Fraction
from math import isqrt

CHECKS = 0
FAILS = []
ROW_LIMIT = 100000


def check(cond, msg):
    global CHECKS
    CHECKS += 1
    if not cond and len(FAILS) < 100:
        FAILS.append(msg)


F = Fraction


def fl(q):
    return q.numerator // q.denominator


def ce(q):
    return -fl(-q)


# ---------------------------------------------------------------- surd floors

def floor_sqrt_expr(u, v, w, D):
    """floor((u + v*sqrt(D))/w) for integers u,v,w,D with w>0, D>=0."""
    if v == 0:
        return u // w
    if v > 0:
        n = (u + isqrt(v * v * D)) // w
        while True:
            t = n * w - u
            if t <= 0 or t * t <= v * v * D:
                return n
            n += 1
    else:
        n = (u - isqrt(v * v * D)) // w
        while True:
            t = n * w - u
            if t <= 0 and t * t >= v * v * D:
                return n
            n -= 1


def ceil_root(X, disc, W):
    """smallest integer n with W*n >= X - sqrt(disc)  (W>0, disc>=0)."""
    n = (X - isqrt(disc)) // W - 1
    while True:
        t = W * n - X
        if t >= 0 or t * t <= disc:
            return n
        n += 1


def floor_root(X, disc, W):
    """largest integer n with W*n <= X + sqrt(disc)  (W>0, disc>=0)."""
    n = (X + isqrt(disc)) // W + 1
    while True:
        t = W * n - X
        if t <= 0 or t * t <= disc:
            return n
        n -= 1


# ------------------------------------------------------------------- Q(sqrt D)

class QS:
    """x + y*sqrt(D) with rational x, y (D a positive non-square integer)."""
    __slots__ = ("x", "y", "D")

    def __init__(self, x, y, D):
        self.x = F(x)
        self.y = F(y)
        self.D = D

    @staticmethod
    def rat(r, D):
        return QS(r, 0, D)

    def __add__(self, o):
        if not isinstance(o, QS):
            o = QS.rat(o, self.D)
        return QS(self.x + o.x, self.y + o.y, self.D)

    __radd__ = __add__

    def __neg__(self):
        return QS(-self.x, -self.y, self.D)

    def __sub__(self, o):
        return self + (-(o if isinstance(o, QS) else QS.rat(o, self.D)))

    def __rsub__(self, o):
        return (o if isinstance(o, QS) else QS.rat(o, self.D)) + (-self)

    def __mul__(self, o):
        if not isinstance(o, QS):
            o = QS.rat(o, self.D)
        return QS(self.x * o.x + self.y * o.y * self.D,
                 self.x * o.y + o.x * self.y, self.D)

    __rmul__ = __mul__

    def __pow__(self, k):
        assert isinstance(k, int) and k >= 0
        r = QS.rat(1, self.D)
        b = self
        while k:
            if k & 1:
                r = r * b
            b = b * b
            k >>= 1
        return r

    def sign(self):
        x, y, D = self.x, self.y, self.D
        if y == 0:
            return (x > 0) - (x < 0)
        if x == 0:
            return (y > 0) - (y < 0)
        if x * x > y * y * D:
            return 1 if x > 0 else -1
        return 1 if y > 0 else -1


# -------------------------------------------------------------- self tests

def selftests():
    for D in (5, 8, 13, 20, 29):
        for v in range(-25, 26):
            if v == 0:
                continue
            for u in range(-40, 41):
                r = floor_sqrt_expr(u, v, 1, D)
                if v > 0:
                    check(r == u + isqrt(v * v * D), "fs v>0 %d %d %d" % (u, v, D))
                else:
                    check(r == u - isqrt(v * v * D) - 1, "fs v<0 %d %d %d" % (u, v, D))
    for w in (1, 2, 3):
        for D in (5, 13):
            for v in range(-8, 9):
                for u in range(-20, 21):
                    r = floor_sqrt_expr(u, v, w, D)
                    SC = 10 ** 14
                    s = isqrt(D * SC * SC)
                    if v >= 0:
                        lo = F(u * SC + v * s, w * SC)
                        hi = F(u * SC + v * (s + 1), w * SC)
                    else:
                        lo = F(u * SC + v * (s + 1), w * SC)
                        hi = F(u * SC + v * s, w * SC)
                    # floor r satisfies r <= x < r+1 and lo <= x <= hi
                    check(F(r) <= hi and F(r + 1) > lo, "fs bracket %d %d %d %d" % (u, v, w, D))
    for A2 in (1, 2, 5):
        for A1 in range(-10, 11):
            for A0 in range(-10, 11):
                disc = A1 * A1 - 4 * A2 * A0
                if disc < 0:
                    continue
                lo = ceil_root(-A1, disc, 2 * A2)
                hi = floor_root(-A1, disc, 2 * A2)
                blo = bhi = None
                for n in range(-60, 61):
                    if A2 * n * n + A1 * n + A0 <= 0:
                        if blo is None:
                            blo = n
                        bhi = n
                if blo is None:
                    check(lo > hi, "roots empty %d %d %d" % (A2, A1, A0))
                else:
                    check(lo == blo and hi == bhi, "roots %d %d %d" % (A2, A1, A0))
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
                check(sg != 0, "qs zero")
                if vlo > 0:
                    check(sg == 1, "qs sign pos")
                elif vhi < 0:
                    check(sg == -1, "qs sign neg")


# ------------------------------------------------------------- families

def convs(c, k):
    xs = [(1, 0), (c, 1)]
    while len(xs) <= k:
        (a1, b1), (a2, b2) = xs[-1], xs[-2]
        xs.append((c * a1 + a2, c * b1 + b2))
    return xs


def mk_inst(c, n, kind):
    cs = convs(c, n)
    if kind in ("fwd", "bwd"):
        e1, e2 = cs[n - 1], cs[n]
        pair = ((1, 0), (1, 1)) if kind == "fwd" else ((1, -1), (1, 0))
    else:
        e1, e2 = cs[n], cs[n - 1]
        pair = ((1, -1), (1, 0))
    D = c * c + 4
    T2 = e1[0] * e1[0] + e1[1] * e1[1]
    tau = e1[0] * e2[0] + e1[1] * e2[1]
    d2 = e2[0] * e2[0] + e2[1] * e2[1]
    det = e1[0] * e2[1] - e1[1] * e2[0]
    return dict(c=c, n=n, kind=kind, e1=e1, e2=e2, pair=pair, D=D,
                T2=T2, tau=tau, d2=d2, det=det)


def A_of(I, a, b):
    x = a - 1
    if I["kind"] == "fwd":
        return x * x * I["T2"] + x * (2 * b - 1) * I["tau"] + b * (b - 1) * I["d2"]
    return x * x * I["T2"] + x * (2 * b + 1) * I["tau"] + b * (b + 1) * I["d2"]


def Bfea(I, a):
    """max feasible b at row a (H membership: fwd/bwd b<=a/alpha, mir b<=alpha*a)."""
    c, D = I["c"], I["D"]
    if I["kind"] == "mir":
        return floor_sqrt_expr(-a * c, a, 2, D)
    return a * c + floor_sqrt_expr(-a * c, a, 2, D)


def alpha_of(I):
    return QS(F(-I["c"], 2), F(1, 2), I["D"])


def to_xy(I, a, b):
    e1, e2 = I["e1"], I["e2"]
    return (a * e1[0] + b * e2[0], a * e1[1] + b * e2[1])


def h_sign(I, p):
    """sign of h(p) = p_y - alpha*p_x (exact), alpha = (-c+sqrt(D))/2."""
    return QS(2 * p[1] + I["c"] * p[0], -p[0], I["D"]).sign()


# ------------------------------------------------------------- band engine

def band_engine(I):
    T2, tau, d2, D, kind = I["T2"], I["tau"], I["d2"], I["D"], I["kind"]
    check(I["det"] == -1, "det %s" % (I,))
    check(T2 * d2 - tau * tau == 1, "lagrange %s" % (I,))
    # ---- lower edge: origin + universal E-argument ----
    A00 = A_of(I, 0, 0)
    t_low = F(-A00, 2)
    for (a, b) in ((-3, -2), (-2, -4), (-1, -1), (0, -1), (2, 3), (5, -7), (4, 1)):
        E = A_of(I, a, b) - A00 * (1 - a)
        if kind == "fwd":
            Ef = (a - 1) * (a * T2 + 2 * b * tau) + b * (b - 1) * d2
        else:
            Ef = (a - 1) * (a * T2 + 2 * b * tau) + b * (b + 1) * d2
        check(E == Ef, "E identity %s %s" % (I, (a, b)))
    check(tau > 0 and T2 > 0 and d2 > 0, "pos facts %s" % (I,))
    if kind == "mir":
        K = QS(T2 - tau * I["c"], tau, D)          # T2 + 2*alpha*tau
    else:
        K = QS(T2 + 2 * tau * I["c"], 2 * tau, D)  # T2 + 2*tau/alpha
    check(K.sign() == 1, "K>0 %s" % (I,))
    for a in range(-25, 0):
        Ba = Bfea(I, a)
        for b in (Ba - 1, Ba):
            check(F(A_of(I, a, b), 2 * (a - 1)) < t_low, "lower scan %s %s" % (I, (a, b)))
    for b in range(-3, 0):
        check(F(A_of(I, 0, b), -2) < t_low, "lower scan a0 %s %s" % (I, b))
    # ---- upper edge: scan a>=2 with phi_+ termination ----
    t_high = None
    amax_hi = []
    a = 2
    guard = 0
    while True:
        Ba = Bfea(I, a)
        if kind == "fwd":
            bstar = F(d2 - 2 * (a - 1) * tau, 2 * d2)
        else:
            bstar = F(-d2 - 2 * (a - 1) * tau, 2 * d2)
        bmin = min(bstar, Ba)
        cand = sorted({fl(bmin), ce(bmin)})
        for b in cand:
            if b > Ba:
                continue
            r = F(A_of(I, a, b), 2 * (a - 1))
            if t_high is None or r < t_high:
                t_high = r
                amax_hi = [(a, b)]
            elif r == t_high:
                amax_hi.append((a, b))
        phi = F(a - 1, 2 * d2) - F(d2, 8 * (a - 1))
        if phi > t_high:
            break
        a += 1
        guard += 1
        check(guard < I["c"] + 30, "guard %s" % (I,))
    # ---- D-argument machine facts (fwd/bwd) ----
    if kind != "mir":
        check(d2 > tau, "d2>tau %s" % (I,))
        check(T2 < 4 * (d2 - tau), "T2<4(d2-tau) %s" % (I,))
        for m in (1, 2, 3, 5, 8):
            lhs = (T2 + 2 * m * tau) ** 2 - 4 * T2 * m * (m + 1) * d2
            rhs = T2 * T2 - 4 * T2 * (d2 - tau) * m - 4 * m * m
            check(lhs == rhs, "Delta factoring %s %d" % (I, m))
            check(rhs < 0, "Delta<0 %s %d" % (I, m))
        for m in (1, 2, 3):
            d1 = T2 * T2 - 4 * T2 * (d2 - tau) * m - 4 * m * m
            d2m = T2 * T2 - 4 * T2 * (d2 - tau) * (m + 1) - 4 * (m + 1) * (m + 1)
            check(d2m - d1 == -4 * T2 * (d2 - tau) - 4 * (2 * m + 1),
                  "Delta decreasing %s %d" % (I, m))
        for (a, m) in ((3, 1), (4, 2), (5, 3), (10, 4), (6, 1)):
            x = a - 1
            Did = A_of(I, a, -m) - (T2 - tau) * (a - 1)
            if kind == "fwd":
                Dq = T2 * x * x - x * (T2 + 2 * m * tau) + m * (m + 1) * d2
            else:
                Dq = T2 * x * x - x * (T2 + 2 * (m - 1) * tau) + m * (m - 1) * d2
            check(Did == Dq, "D identity %s %s" % (I, (a, m)))
        for a in range(3, 9):
            b0 = 0 if kind == "fwd" else -1
            check(F(A_of(I, a, b0), 2 * (a - 1)) > t_high, "b0 line %s %d" % (I, a))
        for a in range(3, 8):
            for b in range(0, 6):
                if kind == "fwd" and b >= 1:
                    check(A_of(I, a, b) > 0, "fwd b>=1 %s" % ((I, a, b),))
                if kind != "fwd" and b >= 0:
                    check(A_of(I, a, b) > 0, "bwd b>=0 %s" % ((I, a, b),))
    else:
        # mirror band non-emptiness: t_high >= phi_+(2) > t_low
        check(4 * d2 * (T2 - tau) + 4 > d2 * d2, "mir nonempty int %s" % (I,))
    # ---- lambda0 margin law ----
    lam0 = F(-(d2 + 16), 8)
    margin = F(A00) - F(d2 + 16, 4)
    check(lam0 - t_low == margin / 2, "lam0-tlow %s" % (I,))
    phi2 = F(1, 2 * d2) - F(d2, 8)
    check(t_high >= phi2, "thigh>=phi2 %s" % (I,))
    check(phi2 > lam0, "phi2>lam0 %s" % (I,))
    lam0_in = (t_low < lam0 < t_high)
    check(lam0_in == (margin > 0), "margin law %s" % (I,))
    return dict(t_low=t_low, t_high=t_high, amax_low=[(0, 0)],
                amax_hi=sorted(set(amax_hi)), lam0=lam0, margin=margin,
                lam0_in=lam0_in, nonempty=t_high > t_low)


# ------------------------------------------------------------- part A

def identity_checks(I):
    c, D, kind = I["c"], I["D"], I["kind"]
    e1, e2 = I["e1"], I["e2"]
    q1 = to_xy(I, *I["pair"][0])
    q2 = to_xy(I, *I["pair"][1])
    for p in (q1, q2, (0, 0)):
        check(h_sign(I, p) >= 0, "pair in H %s %s" % (I, p))
    v = (-e2[1], e2[0])
    for a in range(-4, 6):
        for b in range(-4, 6):
            p = to_xy(I, a, b)
            Bp = v[0] * (p[0] - q1[0]) + v[1] * (p[1] - q1[1])
            check(Bp == a - 1, "B_p %s %s" % (I, (a, b)))
            Ad = (p[0] - q1[0]) * (p[0] - q2[0]) + (p[1] - q1[1]) * (p[1] - q2[1])
            check(Ad == A_of(I, a, b), "A formula %s %s" % (I, (a, b)))
            feas = (b <= Bfea(I, a))
            check((h_sign(I, p) >= 0) == feas, "feas equiv %s %s" % (I, (a, b)))
    m = (F(q1[0] + q2[0], 2), F(q1[1] + q2[1], 2))
    for lam in (F(-3, 2), F(7, 4), F(-(I["d2"] + 16), 8), F(0)):
        s = (m[0] + lam * v[0], m[1] + lam * v[1])
        R2 = F(I["d2"], 4) + lam * lam * I["d2"]
        for (a, b) in ((1, 0), (1, 1), (1, -1), (0, 0), (2, 0), (-2, 3), (3, -4)):
            p = to_xy(I, a, b)
            lhs = (p[0] - s[0]) ** 2 + (p[1] - s[1]) ** 2 - R2
            rhs = A_of(I, a, b) - 2 * lam * (a - 1)
            check(lhs == rhs, "disk identity %s %s %s" % (I, lam, (a, b)))
    cs = convs(c, min(I["n"] + 2, 10))
    alpha = alpha_of(I)
    for k in range(0, min(I["n"] + 3, 11)):
        hk = QS(2 * cs[k][1] + c * cs[k][0], -cs[k][0], D)  # 2*h(conv_k)
        want = QS((-1) ** (k + 1), 0, D) * (alpha ** (k + 1)) * 2
        check(hk.x == want.x and hk.y == want.y, "h(conv_k) %s %d" % (I, k))
    G = (QS(1, 0, D) + alpha * alpha) * QS(F(1, D), 0, D)
    ainv = QS.rat(c, D) + alpha  # 1/alpha = c + alpha
    for k in range(0, min(I["n"] + 2, 11)):
        direct = cs[k][0] ** 2 + cs[k][1] ** 2
        want = G * ((ainv ** (2 * k + 2)) + (alpha ** (2 * k)))
        check(want.x == direct and want.y == 0, "closed |conv_k| %s %d" % (I, k))
    for j in range(0, min(I["n"] + 1, 10)):
        direct = cs[j][0] * cs[j + 1][0] + cs[j][1] * cs[j + 1][1]
        want = G * ((ainv ** (2 * j + 3)) - (alpha ** (2 * j + 1)))
        check(want.x == direct and want.y == 0, "closed conv_j.j+1 %s %d" % (I, j))


def part_a(log):
    n_id = 0
    for c in (1, 2, 3, 5, 8):
        for n in range(2, 9):
            for kind in ("fwd", "bwd", "mir"):
                if kind != "mir" and n % 2 == 1:
                    continue
                if kind == "mir" and n % 2 == 0:
                    continue
                identity_checks(mk_inst(c, n, kind))
                n_id += 1
    log["part_a"] = {"instances": n_id, "failures_so_far": len(FAILS)}


# ------------------------------------------------------------- part B

def frac2(q):
    return [q.numerator, q.denominator]


def part_b(log):
    fwd_grid = [(c, n) for c in range(1, 13) for n in (2, 4, 6, 8, 10)]
    fwd_grid += [(1, 12), (1, 20), (1, 30), (2, 12), (3, 8), (5, 6), (12, 4), (20, 2)]
    bwd_grid = list(fwd_grid)
    mir_grid = [(c, n) for c in range(1, 9) for n in (1, 3, 5, 7, 9)]
    mir_grid += [(2, 11), (3, 11), (8, 3), (12, 5)]

    fb = []
    for (c, n) in fwd_grid:
        I = mk_inst(c, n, "fwd")
        B = band_engine(I)
        T2, tau = I["T2"], I["tau"]
        check(B["t_low"] == F(-(T2 + tau), 2), "fwd t_low closed %s" % (I,))
        check(B["t_high"] == F(T2 - tau, 2), "fwd t_high closed %s" % (I,))
        check(B["amax_hi"] == [(2, 0)], "fwd amax %s" % (I,))
        check(B["nonempty"], "fwd nonempty %s" % (I,))
        lstar = F(-tau, 2)
        check(B["t_low"] < lstar < B["t_high"], "fwd lstar in %s" % (I,))
        check(lstar == (B["t_low"] + B["t_high"]) / 2, "fwd lstar mid %s" % (I,))
        check(B["t_high"] - B["lam0"] == F(T2) - B["margin"] / 2,
              "fwd thigh-lam0 %s" % (I,))
        fb.append({"c": c, "n": n, "t_low": frac2(B["t_low"]),
                   "t_high": frac2(B["t_high"]), "nonempty": True,
                   "lam0_in": B["lam0_in"], "margin": frac2(B["margin"])})
    bb = []
    for (c, n) in bwd_grid:
        I = mk_inst(c, n, "bwd")
        B = band_engine(I)
        T2, tau = I["T2"], I["tau"]
        check(B["t_low"] == F(tau - T2, 2), "bwd t_low closed %s" % (I,))
        check(B["t_high"] == F(T2 - tau, 2), "bwd t_high closed %s" % (I,))
        check(B["amax_hi"] == [(2, -1)], "bwd amax %s" % (I,))
        check(not B["nonempty"], "bwd empty %s" % (I,))
        check(B["margin"] < 0, "bwd margin<0 %s" % (I,))
        bb.append({"c": c, "n": n, "t_low": frac2(B["t_low"]),
                   "t_high": frac2(B["t_high"]), "nonempty": False,
                   "lam0_in": False, "margin": frac2(B["margin"])})
    mb = []
    for (c, n) in mir_grid:
        I = mk_inst(c, n, "mir")
        B = band_engine(I)
        T2, tau = I["T2"], I["tau"]
        check(B["t_low"] == F(tau - T2, 2), "mir t_low closed %s" % (I,))
        check(B["nonempty"], "mir nonempty %s" % (I,))
        if c == 1 and n >= 3:
            Bf = band_engine(mk_inst(1, n - 1, "fwd"))
            check(B["t_low"] == Bf["t_low"] and B["t_high"] == Bf["t_high"],
                  "golden relabel %s" % (I,))
        mb.append({"c": c, "n": n, "t_low": frac2(B["t_low"]),
                   "t_high": frac2(B["t_high"]), "nonempty": True,
                   "lam0_in": B["lam0_in"], "margin": frac2(B["margin"]),
                   "amax_hi": [list(p) for p in B["amax_hi"]]})
    log["part_b"] = {"fwd": fb, "bwd": bb, "mir": mb}


# ------------------------------------------------------------- part C

def disk_scan(I, lam, viol_rows=5000):
    """Exact enumeration of witness-disk lattice points in H at shift lam.

    Returns (ties, strict, rows, complete): lists of (a,b) with Q==0 / Q<0,
    the number of rows scanned, and whether the enumeration is complete.
    viol_rows caps the per-row budget when the caller only needs violator
    membership (large reflected-side scans); tight verdicts (TIE/EXACT)
    always use ROW_LIMIT and never hit it.
    """
    kind = I["kind"]
    T2, tau, d2 = I["T2"], I["tau"], I["d2"]
    lam = F(lam)
    p_, q_ = lam.numerator, lam.denominator
    ties = []
    strict = []
    rows = [0]

    def scan_row(a):
        x = a - 1
        if kind == "fwd":
            L = 2 * x * tau - d2
            C0 = q_ * x * x * T2 - q_ * x * tau - 2 * p_ * x
        else:
            L = 2 * x * tau + d2
            C0 = q_ * x * x * T2 + q_ * x * tau - 2 * p_ * x
        A2 = q_ * d2
        A1 = q_ * L
        disc = A1 * A1 - 4 * A2 * C0
        if disc < 0:
            return
        rows[0] += 1
        if rows[0] > viol_rows:
            raise OverflowError()
        Ba = Bfea(I, a)
        n1 = ceil_root(-A1, disc, 2 * A2)
        n2 = floor_root(-A1, disc, 2 * A2)
        hi = min(n2, Ba)
        for b in range(n1, hi + 1):
            val = A2 * b * b + A1 * b + C0
            if val == 0:
                ties.append((a, b))
            elif val < 0:
                strict.append((a, b))
            else:
                check(False, "window point Q>0 %s %s" % ((I["c"], I["n"], kind), (a, b)))

    try:
        scan_row(1)
        # rows a >= 2: exactly those with min over real b of Q <= 0
        S = 4 * p_ * p_ + q_ * q_
        a_hi = floor_sqrt_expr(2 * q_ + 2 * d2 * p_, d2, 2 * q_, S)
        if a_hi - 1 > viol_rows:
            return ties, strict, rows[0], False
        for a in range(2, a_hi + 1):
            scan_row(a)
        # rows a <= 0: feasible real points require Q(a, boundary b) <= 0
        c, D = I["c"], I["D"]
        alpha = alpha_of(I)
        e1v, e2v = I["e1"], I["e2"]
        if kind == "mir":
            w_x = QS(e1v[0], 0, D) + alpha * QS(e2v[0], 0, D)
            w_y = QS(e1v[1], 0, D) + alpha * QS(e2v[1], 0, D)
        else:
            ainv = QS.rat(c, D) + alpha
            w_x = QS(e1v[0], 0, D) + ainv * QS(e2v[0], 0, D)
            w_y = QS(e1v[1], 0, D) + ainv * QS(e2v[1], 0, D)
        wsq = w_x * w_x + w_y * w_y
        q1 = to_xy(I, *I["pair"][0])
        q2 = to_xy(I, *I["pair"][1])
        m = (F(q1[0] + q2[0], 2), F(q1[1] + q2[1], 2))
        SC = 10 ** 12
        rD = isqrt(D * SC * SC)
        # tight rational enclosure of wsq = x + y*sqrt(D)
        if wsq.y >= 0:
            lb_w = wsq.x + wsq.y * F(rD, SC)
        else:
            lb_w = wsq.x + wsq.y * F(rD + 1, SC)
        check(lb_w > 0, "wsq lb>0 %s" % (I,))
        slb = F(isqrt(int(lb_w * SC * SC)), SC)      # <= sqrt(wsq) = |w|
        if slb <= 0:
            slb = F(1, SC)
        msq = m[0] * m[0] + m[1] * m[1]              # |m|^2, exact
        m_b = F(isqrt(int(msq * SC * SC)) + 1, SC)   # upper bound of |m|
        d_b = F(isqrt(d2 * SC * SC) + 1, SC)         # upper bound of |d|
        lam_abs = abs(lam)
        R2 = F(d2, 4) + lam_abs * lam_abs * d2       # exact R^2
        R_ub = F(isqrt(int(R2 * SC * SC)) + 1, SC)   # upper bound of R
        s_ub = m_b + lam_abs * d_b                   # upper bound of |s|
        # for a <= a_low: |a*w - s| >= |a|*|w| - |s| > R, so Q(a, boundary) > 0
        a_low = -(s_ub + R_ub) / slb
        for a in range(0, fl(a_low) - 2, -1):
            if kind == "mir":
                br = alpha * a
            else:
                br = QS(a * c, 0, D) + alpha * a
            x = a - 1
            if kind == "fwd":
                Lq = QS(2 * x * tau - d2, 0, D)
                Cq = QS(x * x * T2 - x * tau, 0, D) - QS(2 * lam * x, 0, D)
            else:
                Lq = QS(2 * x * tau + d2, 0, D)
                Cq = QS(x * x * T2 + x * tau, 0, D) - QS(2 * lam * x, 0, D)
            R = QS(d2, 0, D) * br * br + Lq * br + Cq
            if R.sign() <= 0:
                scan_row(a)
            elif a <= a_low:
                break
    except OverflowError:
        return ties, strict, rows[0], False
    return ties, strict, rows[0], True


def part_c(log):
    entries = []

    def run(c, n, kind):
        I = mk_inst(c, n, kind)
        B = band_engine(I)
        t_low, t_high = B["t_low"], B["t_high"]
        lam0 = B["lam0"]
        lams = []
        if B["nonempty"]:
            lams.append((t_low + t_high) / 2)
        lams += [lam0, -lam0, t_low, t_high,
                 t_low - F(1, 64), t_high + F(1, 64)]
        if B["nonempty"]:
            lams += [t_low + F(1, 64), t_high - F(1, 64)]
        if I["d2"] <= 2000:
            lams += [F(0), F(1), F(-1)]
        seen = set()
        for lam in lams:
            if lam in seen:
                continue
            seen.add(lam)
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
            ties, strict, rows, complete = disk_scan(
                I, lam, viol_rows=(5000 if verdict.startswith("VIOLATES") else ROW_LIMIT))
            pair_xy = sorted([to_xy(I, *I["pair"][0]), to_xy(I, *I["pair"][1])])
            if complete:
                ties_xy = sorted(to_xy(I, a, b) for (a, b) in ties)
                strict_xy = sorted(to_xy(I, a, b) for (a, b) in strict)
                if verdict == "TIE_UPPER":
                    want = sorted(pair_xy + [to_xy(I, a, b) for (a, b) in B["amax_hi"]])
                    check(ties_xy == want, "C tie upper %s %s" % ((c, n, kind), lam))
                    if B["nonempty"]:
                        check(strict_xy == [], "C strict empty upper %s %s" % ((c, n, kind), lam))
                    else:
                        check((0, 0) in strict_xy, "C strict origin upper %s %s" % ((c, n, kind), lam))
                elif verdict == "TIE_LOWER":
                    # universal: origin and pair tie; for nonempty bands
                    # t_high = min phi > t_low blocks any other disk point,
                    # so the tie set is exactly pair + origin and no strict.
                    # For empty bands extra ties (phi == t_low) may occur.
                    check(all(t in ties for t in I["pair"]),
                          "C tie lower pair %s %s" % ((c, n, kind), lam))
                    check((0, 0) in ties, "C tie lower origin %s %s" % ((c, n, kind), lam))
                    if B["nonempty"]:
                        want = sorted(pair_xy + [(0, 0)])
                        check(ties_xy == want, "C tie lower %s %s" % ((c, n, kind), lam))
                        check(strict_xy == [], "C strict empty lower %s %s" % ((c, n, kind), lam))
                    else:
                        for (a, b) in B["amax_hi"]:
                            check(to_xy(I, a, b) in strict_xy,
                                  "C strict amax lower %s %s" % ((c, n, kind), lam))
                elif verdict == "EXACT_2TIE":
                    check(ties_xy == pair_xy, "C exact2tie ties %s %s" % ((c, n, kind), lam))
                    check(strict_xy == [], "C exact2tie strict %s %s" % ((c, n, kind), lam))
                elif verdict == "VIOLATES_UPPER":
                    for (a, b) in B["amax_hi"]:
                        check(to_xy(I, a, b) in strict_xy,
                              "C violates upper %s %s" % ((c, n, kind), lam))
                else:
                    check((0, 0) in strict_xy, "C violates lower %s %s" % ((c, n, kind), lam))
            else:
                # incomplete enumeration: verify the claim directly (O(1))
                check(verdict in ("VIOLATES_UPPER", "VIOLATES_LOWER"),
                      "C incomplete on non-violates %s %s" % ((c, n, kind), lam))
                if verdict == "VIOLATES_UPPER":
                    for (a, b) in B["amax_hi"]:
                        check(A_of(I, a, b) - 2 * lam * (a - 1) < 0,
                              "C direct upper %s %s" % ((c, n, kind), lam))
                else:
                    check(A_of(I, 0, 0) - 2 * lam * (-1) < 0,
                          "C direct lower %s %s" % ((c, n, kind), lam))
            entries.append({"c": c, "n": n, "kind": kind,
                            "lam": frac2(lam), "verdict": verdict,
                            "rows": rows, "n_ties": len(ties),
                            "n_strict": len(strict), "complete": complete})
    for (c, n) in [(1, 2), (1, 4), (1, 6), (1, 8), (2, 2), (2, 4), (2, 6),
                   (3, 2), (3, 4), (4, 2), (4, 4), (5, 2), (5, 4), (6, 2),
                   (9, 2), (12, 2), (20, 2)]:
        run(c, n, "fwd")
    for (c, n) in [(1, 2), (2, 2), (3, 2), (4, 2), (1, 4), (1, 6)]:
        run(c, n, "bwd")
    for (c, n) in [(1, 1), (1, 3), (1, 5), (1, 7), (2, 3), (2, 5), (3, 3),
                   (3, 5), (4, 3), (2, 7)]:
        run(c, n, "mir")
    log["part_c"] = entries


# ------------------------------------------------------------- part D

def part_d(log):
    d = {}
    n_dir = 0
    for c in range(1, 13):
        for n in range(2, 61, 2):
            I = mk_inst(c, n, "fwd")
            T2, tau, d2 = I["T2"], I["tau"], I["d2"]
            check(0 < tau < d2, "D tau %s" % (I,))
            check(tau > T2, "D tau>T2 %s" % (I,))
            check(T2 < 4 * (d2 - tau), "D S %s" % (I,))
            n_dir += 1
    d["direct_grid"] = n_dir
    for c in (1, 2, 3, 4, 5, 8, 12):
        I0 = mk_inst(c, 2, "fwd")
        alpha = alpha_of(I0)
        for n in (2, 4, 10, 30, 60):
            I = mk_inst(c, n, "fwd")
            one = QS(1, 0, I["D"])
            r1 = (one - alpha) - (alpha ** (4 * n)) * (one + alpha)
            check(r1.sign() == 1, "D red tau>T2 %s" % (I,))
            r2 = (alpha * alpha + 4 * alpha - 4) + (alpha ** (4 * n)) * \
                 (one - 4 * alpha - 4 * alpha * alpha)
            check(r2.sign() == -1, "D red S %s" % (I,))
    a1 = QS(F(-1, 2), F(1, 2), 5)
    one5 = QS(1, 0, 5)
    check(((one5 - a1) - (a1 ** 8) * (one5 + a1)).sign() == 1, "D golden tau>T2 endpoint")
    a5 = QS(F(-5, 2), F(1, 2), 29)
    one29 = QS(1, 0, 29)
    check(QS(13, -2, 40).sign() == 1, "D alpha4 > rho")     # 13 > 2 sqrt(40)
    check(QS(-15, 2, 58).sign() == 1, "D alpha5 < rho")     # 15 < 2 sqrt(58)
    check((one29 * 4 - 4 * a5 - a5 * a5).sign() == 1, "D 4-4a5-a5^2")
    check(((one29 * 4 - 4 * a5 - a5 * a5) - (a5 ** 8)).sign() == 1, "D caseB worst")
    # mirror margin' > 0: B(alpha) > 0 for c in 2..40, crude for c > 40
    n_b = 0
    for c in range(2, 41):
        I = mk_inst(c, 3, "mir")
        D = I["D"]
        alpha = alpha_of(I)
        one = QS(1, 0, D)
        G = (one + alpha * alpha) * QS(F(1, D), 0, D)
        ainv = QS.rat(c, D) + alpha
        t = 4 * alpha * alpha + 4 * alpha - one
        if t.sign() < 0:
            t = -t
        Bc = G * (one * 4 - 4 * alpha - alpha * alpha) * (ainv ** 8) \
             - G * t * (alpha ** 4) - one * 16
        check(Bc.sign() == 1, "D mirror B(alpha) c=%d" % c)
        n_b += 1
    d["mirror_B_checked"] = n_b
    check(6559 * 10 >= 39 * 1681, "D crude 39/10")
    t1 = F(39, 10) * F(41 ** 8, 42 * 42)
    t2 = F(4, 41 ** 6)
    check(t1 - t2 - 16 > 0, "D crude c>40")
    for c in (41, 50, 100):
        D = c * c + 4
        check(QS(-2 * c, 1, D).sign() == -1, "D alpha<1/c c=%d" % c)
    n_m = 0
    for c in range(2, 13):
        for n in range(3, 26, 2):
            I = mk_inst(c, n, "mir")
            T2, tau, d2 = I["T2"], I["tau"], I["d2"]
            margin = F(T2 - tau) - F(d2 + 16, 4)
            check(margin > 0, "D mir margin %s" % (I,))
            check(4 * margin == 4 * (T2 - tau) - d2 - 16, "D mir E=4m %s" % (I,))
            n_m += 1
    d["mirror_direct_grid"] = n_m
    for c in (2, 3, 5, 8):
        for n in (3, 5, 9, 15):
            I = mk_inst(c, n, "mir")
            D = I["D"]
            alpha = alpha_of(I)
            one = QS(1, 0, D)
            G = (one + alpha * alpha) * QS(F(1, D), 0, D)
            ainv = QS.rat(c, D) + alpha
            t = 4 * alpha * alpha + 4 * alpha - one
            if t.sign() < 0:
                t = -t
            En = 4 * (I["T2"] - I["tau"]) - I["d2"] - 16
            Balpha = G * (one * 4 - 4 * alpha - alpha * alpha) * (ainv ** 8) \
                - G * t * (alpha ** 4) - one * 16
            check((QS(En, 0, D) - Balpha).sign() >= 0, "D E>=B %s" % (I,))
    for c in (2, 3, 5):
        for n in (3, 5, 7):
            I = mk_inst(c, n, "mir")
            D = I["D"]
            alpha = alpha_of(I)
            one = QS(1, 0, D)
            G = (one + alpha * alpha) * QS(F(1, D), 0, D)
            ainv = QS.rat(c, D) + alpha
            cf = G * ((ainv ** (2 * n + 2)) * (one * 4 - 4 * alpha - alpha * alpha)
                      + (alpha ** (2 * n - 2)) * (4 * alpha * alpha + 4 * alpha - one)) \
                 - one * 16
            direct = 4 * (I["T2"] - I["tau"]) - I["d2"] - 16
            check(cf.x == direct and cf.y == 0, "D E closed form %s" % (I,))
    log["part_d"] = d


# ------------------------------------------------------------- part E

K2364_SUCCESS = [(1, 4), (1, 6), (1, 8), (1, 10), (1, 12), (1, 14),
                 (2, 2), (2, 4), (2, 6), (3, 2), (3, 4), (4, 2), (4, 4)]
K2364_FAIL = [(1, 2), (5, 2), (5, 4), (6, 2), (6, 4), (7, 2), (7, 4),
              (8, 2), (8, 4)]
K2365_FF_MARGIN = {(9, 2): (-3505, 4), (10, 2): (-5833, 4), (11, 2): (-9121, 4),
                   (12, 2): (-13597, 4), (15, 2): (-36793, 4), (20, 2): (-127453, 4)}
K2365_BE_OM = {(1, 2): (17, 4), (2, 2): (17, 4), (3, 2): (33, 4), (4, 2): (101, 4),
               (1, 4): (9, 2), (1, 6): (29, 4)}
K2365_BO_OM = {(1, 1): (21, 4), (1, 3): (41, 4), (2, 3): (441, 4),
               (3, 3): (3441, 4), (1, 5): (93, 2)}
K2365_R2 = {(9, 2): (316609817885, 64), (10, 2): (1096443642005, 64),
            (11, 2): (3385585007285, 64), (12, 2): (9500736977729, 64),
            (15, 2): (135097823541005, 64), (20, 2): (4189762473047105, 64),
            (1, 2): (2285, 64), (2, 2): (59189, 64), (3, 2): (1704869, 64),
            (4, 2): (31432385, 64), (1, 4): (10693, 8), (1, 6): (14449961, 64),
            (1, 1): (305, 64), (1, 3): (2285, 64), (2, 3): (59189, 64),
            (3, 3): (1704869, 64), (1, 5): (10693, 8)}


def part_e(log):
    e = {}
    ok = 0
    for (c, n) in K2364_SUCCESS:
        I = mk_inst(c, n, "fwd")
        B = band_engine(I)
        check(B["lam0_in"] and B["margin"] > 0, "E k2364 success %s" % (I,))
        check(B["nonempty"], "E k2364 success band %s" % (I,))
        ok += 1
    for (c, n) in K2364_FAIL:
        I = mk_inst(c, n, "fwd")
        B = band_engine(I)
        check((not B["lam0_in"]) and B["margin"] < 0, "E k2364 fail %s" % (I,))
        check(B["lam0"] < B["t_low"], "E k2364 fail below %s" % (I,))
        check(B["nonempty"], "E k2364 fail band nonempty %s" % (I,))
        lstar = F(-I["tau"], 2)
        check(B["t_low"] < lstar < B["t_high"], "E k2364 fail lstar %s" % (I,))
        ok += 1
    e["k2364_instances"] = ok
    for (c, n), (mn, md) in K2365_FF_MARGIN.items():
        I = mk_inst(c, n, "fwd")
        B = band_engine(I)
        check(B["margin"] == F(mn, md), "E ff margin %s" % (I,))
        check(B["margin"] < 0 and not B["lam0_in"], "E ff membership %s" % (I,))
        check(B["nonempty"], "E ff band %s" % (I,))
        R2 = F(I["d2"] * (16 + (I["d2"] + 16) ** 2), 64)
        check(R2 == F(*K2365_R2[(c, n)]), "E ff R2 %s" % (I,))
    e["k2365_forward_fail"] = len(K2365_FF_MARGIN)
    for (c, n), (mn, md) in K2365_BE_OM.items():
        I = mk_inst(c, n, "bwd")
        B = band_engine(I)
        check(not B["nonempty"], "E be empty %s" % (I,))
        om = F(I["T2"] - I["tau"]) + F(I["d2"] + 16, 4)
        check(om == F(mn, md), "E be origin margin %s" % (I,))
        check(F(-B["lam0"]) > B["t_high"], "E be reflected outside %s" % (I,))
        R2 = F(I["d2"] * (16 + (I["d2"] + 16) ** 2), 64)
        check(R2 == F(*K2365_R2[(c, n)]), "E be R2 %s" % (I,))
    e["k2365_backward_even"] = len(K2365_BE_OM)
    bo = []
    for (c, n), (mn, md) in K2365_BO_OM.items():
        I = mk_inst(c, n, "mir")
        B = band_engine(I)
        check(B["nonempty"], "E bo nonempty %s" % (I,))
        om = F(I["T2"] - I["tau"]) + F(I["d2"] + 16, 4)
        check(om == F(mn, md), "E bo origin margin %s" % (I,))
        check(F(-B["lam0"]) > B["t_high"], "E bo reflected outside %s" % (I,))
        check(B["lam0_in"] == (B["margin"] > 0), "E bo margin law %s" % (I,))
        R2 = F(I["d2"] * (16 + (I["d2"] + 16) ** 2), 64)
        check(R2 == F(*K2365_R2[(c, n)]), "E bo R2 %s" % (I,))
        bo.append({"c": c, "n": n, "lam0_in": B["lam0_in"],
                   "margin": frac2(B["margin"]),
                   "t_low": frac2(B["t_low"]), "t_high": frac2(B["t_high"])})
    e["k2365_backward_odd"] = bo
    log["part_e"] = e


# ------------------------------------------------------------------- main

def main():
    selftests()
    log = {}
    part_a(log)
    part_b(log)
    part_c(log)
    part_d(log)
    part_e(log)
    log["totals"] = {"checks": CHECKS, "failures": len(FAILS)}
    out = json.dumps(log, sort_keys=True, indent=1)
    path = sys.argv[1] if len(sys.argv) > 1 else "band-log.json"
    with open(path, "w") as f:
        f.write(out)
        f.write("\n")
    print("BANDMETAL_OK checks=%d failures=%d" % (CHECKS, len(FAILS)))
    for msg in FAILS[:20]:
        print("FAIL:", msg)
    return 1 if FAILS else 0


if __name__ == "__main__":
    sys.exit(main())
