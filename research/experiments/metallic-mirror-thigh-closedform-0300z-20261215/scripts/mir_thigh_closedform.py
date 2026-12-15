#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""K2369 kit: metallic mirror band upper edge, closed form (s0 fast lane).

Settles K2366 next-task (a): the mirror band upper edge T_high, previously
scan-computed per instance, has a universal closed form. Exact arithmetic
only (stdlib, Fraction + Z[sqrt(D)]), no float.

  THEOREM MIR-THIGH (hand proof; identities/inequalities machine-checked):
    mirror pair {q1, q2} = {conv_n - conv_{n-1}, conv_n} (odd n >= 1,
    conv_{-1} := (0,1)), any c >= 1.  With
        S := |conv_{n-2}|^2,   P := conv_{n-2}.conv_{n-1},
    the exact-2-tie band upper edge is
        T_high = (S - P)/2
    and the binder set is {q1 + conv_{n-2}} when P > 0 (odd n >= 3,
    UNIQUE binder, mirror coords (2, -(c+1))) and
    {q1 + conv_{n-2}, q2 + conv_{n-2}} when P = 0 (n = 1, two-way tie,
    T_high = 1/2, coords (2,-(c+1)) and (2,-c) -- the vertical unit
    neighbours, consistent with K2368 UNIT-BAND).

    Hand proof skeleton (all instance-level facts machine-checked here):
    (L1) Lagrange on consecutive convergents: S*d2 - P^2 = 1, so
         A* := S - P = 1/d2 - d2*rho*(1-rho), rho := P/d2.
    (L2) A(x,b) = x^2/d2 - d2/4 + d2*(x*tau/d2 + b + 1/2)^2
         (x = a-1 = B_p, tau/d2 = c + rho).
    (L3) Row x = 1: differences dA/db = 2*tau + 2*(b+1)*d2 satisfy
         tau - c*d2 = P >= 0 (= 0 iff n=1) and
         tau - (c+1)*d2 = P - d2 < 0 and tau - (c-1)*d2 = P + d2 > 0,
         so the integer argmin is uniquely b = -(c+1) (n >= 3) or the
         pair {-(c+1), -c} (n = 1).  Feasibility: -(c+1) <= floor(2*alpha).
    (L4) Rows x >= 2, c >= 2: with 0 < rho <= 1/2 (componentwise
         positivity of convergents: conv_{n-1} - 2*conv_{n-2} =
         (c-2)*conv_{n-2} + conv_{n-3} has x >= 1, comps >= 0, and
         conv_{n-1} has positive components), either
         case A: x*rho*(1-rho) >= 1/4, then f >= phi_+(x) and
                 A - x*A* >= x*(x-1)/d2 + d2*(x*rho*(1-rho) - 1/4) > 0;
         case B: x*rho*(1-rho) < 1/4, then x*rho < 1/2, frac(x*rho) =
                 x*rho, eps(x)^2 = (1/2 - x*rho)^2 and
                 A - x*A* >= x*(x-1)*S > 0.
         Both strict for x >= 2, all b in Z (feasibility not needed).
    (L5) c = 1, odd n >= 3: golden relabel (K2366): the mirror band IS
         the fwd(n-1) band, whose edges are closed-form (BAND-FWD);
         (S - P)/2 is exactly the fwd upper edge (T2' = S, tau' = P).
         n = 1 is covered by L3/L4 with rho = 0 (P = 0).

  COROLLARIES (all machine-checked on grids, hand-proved in the K item):
    (C1) Mirror band non-empty for ALL c >= 1, odd n >= 3, with
         width = (2S + (c-1)*(c*d2 + 2P))/2 > 0 (upgrades K2366's
         per-instance machine check to a universal corollary).
    (C2) lambda0 < T_high always: 4*P*(d2-P) <= d2^2 (AM-GM on
         P(d2-P)), so the lambda0-witness criterion is exactly
         K2366's margin' > 0, now with both band edges closed-form.
    (C3) The binder's mirror-basis coordinate b = -(c+1) is
         independent of n (the striking pattern in the published
         amax_hi data, now explained).

Parts:
  A conventions + core identities (decomposition L2, B_p = x, binder
    identities, feasibility, disk identity)
  B sign lemmas over c in 1..40, odd n in 1..13 (L1, L3 signs, rho range,
    componentwise positivity, det = +-1)
  C row-2 (x=1) argmin: exact scan + difference signs, c in 1..12
  D rows x >= 2: exact row minima vs x*A*, case classification and
    certified gap bounds, c in 1..12, odd n in 1..11
  E independent band-engine scan (K2366 method, ported: candidate points
    near the per-row vertex + phi_+ termination), c in 1..12, odd n in 1..11
  F cross-walk: the 44 published mirror rows (K2367 expected_metallic.json
    and K2366 band-log.json, embedded as data) vs the closed form
  G corollaries: width/non-emptiness, lambda0 < T_high, lam0_in iff
    margin > 0, c=1 golden relabel (mirror band == fwd(n-1) band),
    n=1 UNIT-BAND consistency
"""
import json
import os
import sys
from fractions import Fraction
from math import isqrt

CHECKS = 0
FAILS = []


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
    """floor((u + v*sqrt(D))/w), w>0, D>=0 non-square, exact."""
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


# ------------------------------------------------------------------- Q(sqrt D)

class QS:
    """x + y*sqrt(D), rational x, y, D positive non-square."""
    __slots__ = ("x", "y", "D")

    def __init__(self, x, y, D):
        self.x, self.y, self.D = F(x), F(y), D

    @staticmethod
    def rat(r, D):
        return QS(F(r), 0, D)

    def sign(self):
        x, y, D = self.x, self.y, self.D
        if y == 0:
            return (x > 0) - (x < 0)
        if x == 0:
            return (y > 0) - (y < 0)
        if x * x > y * y * D:
            return 1 if x > 0 else -1
        return 1 if y > 0 else -1


def alpha_sign_ok(c, p):
    """h(p) = p_y - alpha*p_x >= 0 with alpha = (-c+sqrt(D))/2, exact."""
    D = c * c + 4
    return QS(2 * p[1] + c * p[0], -p[0], D).sign() >= 0


# ------------------------------------------------------------- families

def conv_list(c, kmax):
    """xs[j] = conv_{j-1}; conv_{-1} = (0,1), conv_0 = (1,0)."""
    xs = [(0, 1), (1, 0), (c, 1)]
    while len(xs) <= kmax + 1:
        (a1, b1), (a2, b2) = xs[-1], xs[-2]
        xs.append((c * a1 + a2, c * b1 + b2))
    return xs


def mk(c, n):
    """mirror instance: e1 = conv_n, e2 = conv_{n-1}, w = conv_{n-2}."""
    xs = conv_list(c, n)
    e1 = xs[n + 1]
    e2 = xs[n]
    w = xs[n - 1]
    T2 = e1[0] * e1[0] + e1[1] * e1[1]
    tau = e1[0] * e2[0] + e1[1] * e2[1]
    d2 = e2[0] * e2[0] + e2[1] * e2[1]
    S = w[0] * w[0] + w[1] * w[1]
    P = w[0] * e2[0] + w[1] * e2[1]
    det = e1[0] * e2[1] - e1[1] * e2[0]
    detw = w[0] * e2[1] - w[1] * e2[0]
    q1 = (e1[0] - e2[0], e1[1] - e2[1])
    q2 = e1
    return dict(c=c, n=n, e1=e1, e2=e2, w=w, T2=T2, tau=tau, d2=d2,
                S=S, P=P, det=det, detw=detw, q1=q1, q2=q2,
                Astar=S - P, rho=F(P, d2))


def A_of(I, x, b):
    """A_p at mirror-basis coords (a, b) = (x+1, b); x = B_p."""
    return (x * x * I["T2"] + x * (2 * b + 1) * I["tau"]
            + b * (b + 1) * I["d2"])


def to_xy(I, a, b):
    return (a * I["e1"][0] + b * I["e2"][0],
            a * I["e1"][1] + b * I["e2"][1])


def Bfea(I, a):
    """max feasible b at row a (H membership: b <= a*alpha)."""
    c, D = I["c"], I["c"] * I["c"] + 4
    return floor_sqrt_expr(-a * c, a, 2, D)


# ------------------------------------------------------------ part A

def part_a(log):
    n_id = 0
    for c in (1, 2, 3, 5, 8, 12):
        for n in (1, 3, 5, 7, 9):
            I = mk(c, n)
            c_, n_ = I["c"], I["n"]
            e1, e2, w = I["e1"], I["e2"], I["w"]
            q1, q2 = I["q1"], I["q2"]
            # basis: q1 = (1,-1), q2 = (1,0); B_p = x = a-1
            v = (-e2[1], e2[0])
            check(to_xy(I, 1, -1) == q1, "q1 coords %s" % (I,))
            check(to_xy(I, 1, 0) == q2, "q2 coords %s" % (I,))
            check(I["det"] == -1, "det e1e2 %s" % (I,))
            for a in range(-4, 7):
                for b in range(-16, 7):
                    p = to_xy(I, a, b)
                    Bp = v[0] * (p[0] - q1[0]) + v[1] * (p[1] - q1[1])
                    check(Bp == a - 1, "B_p %s %s" % (I, (a, b)))
                    Ad = ((p[0] - q1[0]) * (p[0] - q2[0])
                          + (p[1] - q1[1]) * (p[1] - q2[1]))
                    check(Ad == A_of(I, a - 1, b), "A_of %s %s" % (I, (a, b)))
                    feas = (b <= Bfea(I, a))
                    check((alpha_sign_ok(c_, p)) == feas,
                          "feas equiv %s %s" % (I, (a, b)))
            # binder identities: p* = q1 + conv_{n-2} = 2e1 - (c+1)e2
            pstar = (q1[0] + w[0], q1[1] + w[1])
            pstar2 = to_xy(I, 2, -(c_ + 1))
            check(pstar == pstar2, "binder id %s" % (I,))
            check(pstar == (2 * e1[0] - (c_ + 1) * e2[0],
                            2 * e1[1] - (c_ + 1) * e2[1]),
                  "binder id2 %s" % (I,))
            check(alpha_sign_ok(c_, pstar), "binder feasible %s" % (I,))
            # A_p* = S - P via both readings
            Ap = ((pstar[0] - q1[0]) * (pstar[0] - q2[0])
                  + (pstar[1] - q1[1]) * (pstar[1] - q2[1]))
            check(Ap == I["Astar"], "A_p* %s" % (I,))
            check(A_of(I, 1, -(c_ + 1)) == I["Astar"], "A_of binder %s" % (I,))
            # p* - q1 = conv_{n-2}, p* - q2 = conv_{n-2} - conv_{n-1}
            check((pstar[0] - q1[0], pstar[1] - q1[1]) == w,
                  "p*-q1 %s" % (I,))
            check((pstar[0] - q2[0], pstar[1] - q2[1])
                  == (w[0] - e2[0], w[1] - e2[1]), "p*-q2 %s" % (I,))
            # n=1 second binder q2 + conv_{-1}
            if n == 1:
                pB = (q2[0] + w[0], q2[1] + w[1])
                check(pB == to_xy(I, 2, -c_), "n1 binder2 %s" % (I,))
                check(alpha_sign_ok(c_, pB), "n1 binder2 feas %s" % (I,))
                check(A_of(I, 1, -c_) == 1, "n1 A=1 %s" % (I,))
                check(I["Astar"] == 1 and I["P"] == 0 and I["S"] == 1,
                      "n1 S,P %s" % (I,))
            # decomposition identity L2 (Fractions)
            T2, tau, d2 = I["T2"], I["tau"], I["d2"]
            for x in (1, 2, 3, 5, 9, 20):
                for b in (-(c_ + 3), -(c_ + 1), -c_, 0, 4):
                    lhs = A_of(I, x, b)
                    rhs = (F(x * x, d2) - F(d2, 4)
                           + d2 * (F(x * tau, d2) + b + F(1, 2)) ** 2)
                    check(lhs == rhs, "decomp %s %s" % (I, (x, b)))
            # disk identity at binder lambda = T_high
            lam = F(I["Astar"], 2)
            m = (F(q1[0] + q2[0], 2), F(q1[1] + q2[1], 2))
            s = (m[0] + lam * v[0], m[1] + lam * v[1])
            R2 = F(d2, 4) + lam * lam * d2
            for (a, b) in ((1, -1), (1, 0), (0, 0), (2, -(c_ + 1)),
                           (2, -c_), (3, -(c_ + 1)), (-2, 1)):
                p = to_xy(I, a, b)
                lhs = ((p[0] - s[0]) ** 2 + (p[1] - s[1]) ** 2) - R2
                rhs = A_of(I, a - 1, b) - 2 * lam * (a - 1)
                check(lhs == rhs, "disk id %s %s" % (I, (a, b)))
            # at lambda = T_high the binder is ON the circle (3-tie)
            p = to_xy(I, 2, -(c_ + 1))
            on = ((p[0] - s[0]) ** 2 + (p[1] - s[1]) ** 2) == R2
            check(on, "binder on circle %s" % (I,))
            n_id += 1
    log["part_a"] = {"instances": n_id, "failures_so_far": len(FAILS)}


# ------------------------------------------------------------ part B

def part_b(log):
    n_inst = 0
    rho_bad = []
    for c in range(1, 41):
        for n in (1, 3, 5, 7, 9, 11, 13):
            I = mk(c, n)
            S, P, d2, tau = I["S"], I["P"], I["d2"], I["tau"]
            e2, w = I["e2"], I["w"]
            # L1: Lagrange on (conv_{n-2}, conv_{n-1})
            check(I["detw"] in (1, -1), "det w,e2 %s" % (I,))
            check(S * d2 - P * P == 1, "Sd2-P^2 %s" % (I,))
            check(I["Astar"] == F(1, d2) - d2 * I["rho"] * (1 - I["rho"]),
                  "Astar rho form %s" % (I,))
            # recurrence identities
            check(tau - c * d2 == P, "tau-cd2 %s" % (I,))
            check(tau - (c + 1) * d2 == P - d2, "tau-(c+1)d2 %s" % (I,))
            check(tau - (c - 1) * d2 == P + d2, "tau-(c-1)d2 %s" % (I,))
            check(I["e1"][0] == c * e2[0] + w[0]
                  and I["e1"][1] == c * e2[1] + w[1], "recurrence %s" % (I,))
            # P signs: P >= 0, equality iff n = 1
            if n == 1:
                check(P == 0 and S == 1, "n1 SP %s" % (I,))
            else:
                check(P > 0, "P>0 %s" % (I,))
                check(w[0] > 0 and w[1] > 0, "w pos %s" % (I,))
                check(e2[0] > 0 and e2[1] > 0, "e2 pos %s" % (I,))
                # rho in (0, 1/2] for c >= 2 (componentwise positivity)
                if c >= 2:
                    # conv_{n-1} - 2 conv_{n-2} = (c-2) conv_{n-2} + conv_{n-3}
                    xs = conv_list(c, n)
                    wprev = xs[n - 2]  # conv_{n-3}
                    diff = (e2[0] - 2 * w[0], e2[1] - 2 * w[1])
                    check(diff == ((c - 2) * w[0] + wprev[0],
                                   (c - 2) * w[1] + wprev[1]),
                          "diff id %s" % (I,))
                    check(diff[0] >= 1 and diff[1] >= 0, "diff comps %s" % (I,))
                    check(e2[0] * diff[0] + e2[1] * diff[1] > 0,
                          "2P<d2 %s" % (I,))
                    if not (0 < I["rho"] <= F(1, 2)):
                        rho_bad.append((c, n))
                    check(0 < I["rho"] <= F(1, 2), "rho range %s" % (I,))
                    # conv_{n-1}.(conv_{n-1}-conv_{n-2}) > 0
                    d2w = (e2[0] - w[0], e2[1] - w[1])
                    check(d2w == ((c - 1) * w[0] + wprev[0],
                                  (c - 1) * w[1] + wprev[1]),
                          "d2w id %s" % (I,))
                    check(d2w[0] >= 1 and d2w[1] >= 0, "d2w comps %s" % (I,))
                    check(e2[0] * d2w[0] + e2[1] * d2w[1] > 0,
                          "d2w dot %s" % (I,))
                # A* < 0 for n >= 3
                check(I["Astar"] < 0, "A*<0 %s" % (I,))
                check(P * (d2 - P) > 1, "P(d2-P)>1 %s" % (I,))
            # AM-GM fact for C2
            check(4 * P * (d2 - P) <= d2 * d2, "AMGM %s" % (I,))
            n_inst += 1
    log["part_b"] = {"instances": n_inst, "rho_bad": rho_bad,
                     "failures_so_far": len(FAILS)}


# ------------------------------------------------------------ part C

def part_c(log):
    """Row x = 1: exact argmin over a wide b window + difference signs."""
    n_inst = 0
    rows = []
    for c in range(1, 13):
        for n in (1, 3, 5, 7, 9, 11):
            I = mk(c, n)
            T2, tau, d2, P = I["T2"], I["tau"], I["d2"], I["P"]
            # difference signs (L3)
            check(2 * (tau - c * d2) == 2 * P, "diff1 %s" % (I,))
            check(tau - (c + 1) * d2 < 0, "diff2 %s" % (I,))
            check(tau - (c - 1) * d2 > 0, "diff3 %s" % (I,))
            # exact argmin over wide window
            lo, hi = -(c + 40), -(c - 40)
            vals = [(A_of(I, 1, b), b) for b in range(lo, hi + 1)]
            mn = min(v for v, _ in vals)
            arg = sorted(b for v, b in vals if v == mn)
            if n == 1:
                want = [-(c + 1), -c]
            else:
                want = [-(c + 1)]
            check(arg == want, "row2 argmin %s %s" % (I, arg))
            check(mn == I["Astar"], "row2 min %s" % (I,))
            # feasibility of the binder(s)
            for b in want:
                check(b <= Bfea(I, 2), "binder feas %s %s" % (I, b))
                check(alpha_sign_ok(c, to_xy(I, 2, b)),
                      "binder h %s %s" % (I, b))
            # strict dominance of the runner-up
            if n >= 3:
                check(A_of(I, 1, -c) == I["Astar"] + 2 * P,
                      "runner-up gap %s" % (I,))
            rows.append({"c": c, "n": n, "argmin": want,
                         "min": I["Astar"]})
            n_inst += 1
    log["part_c"] = {"instances": n_inst, "failures_so_far": len(FAILS)}


# ------------------------------------------------------------ part D

def part_d(log):
    """Rows x >= 2: exact row minima vs x*A*; case classification + gaps."""
    n_inst = 0
    recs = []
    for c in range(1, 13):
        for n in (1, 3, 5, 7, 9, 11):
            I = mk(c, n)
            d2, tau, S, P, rho = (I["d2"], I["tau"], I["S"], I["P"],
                                  I["rho"])
            Astar = I["Astar"]
            # x1: smallest x with x*rho*(1-rho) >= 1/4 (case A permanent)
            if rho * (1 - rho) > 0:
                x1 = ce(F(1, 1) / (4 * rho * (1 - rho)))
            else:
                x1 = None  # n = 1: case B forever (rho = 0)
            xcap = 64 if x1 is None else max(64, x1 + 8)
            n_caseA = n_caseB = 0
            min_gap = None
            for x in range(2, xcap + 1):
                bstar = F(-d2 - 2 * x * tau, 2 * d2)
                cand = {fl(bstar) - 2, fl(bstar) - 1, fl(bstar),
                        ce(bstar), ce(bstar) + 1, ce(bstar) + 2}
                rowmin = min(A_of(I, x, b) for b in cand)
                # convexity in b: window edges cannot beat the vertex side
                check(A_of(I, x, fl(bstar) - 3) >= rowmin
                      and A_of(I, x, ce(bstar) + 3) >= rowmin,
                      "window %s %d" % (I, x))
                gap = rowmin - x * Astar
                check(gap > 0, "row gap %s %d" % (I, x))
                if min_gap is None or gap < min_gap:
                    min_gap = gap
                # case classification (hand-proof cases; c >= 2 only for
                # the certified bounds, but the exact gap is checked for
                # all c as computed evidence)
                if x1 is not None and x >= x1:
                    n_caseA += 1
                    check(x * rho * (1 - rho) >= F(1, 4),
                          "caseA fact %s %d" % (I, x))
                    # certified bound: gap >= x*(x-1)/d2
                    check(gap * d2 >= x * (x - 1),
                          "caseA gap %s %d" % (I, x))
                else:
                    n_caseB += 1
                    check(x * rho * (1 - rho) < F(1, 4),
                          "caseB fact %s %d" % (I, x))
                    # certified bound (valid when rho <= 1/2, i.e. c >= 2
                    # any n, or n = 1 any c; part_b verifies the range):
                    # gap >= x*(x-1)*S
                    if rho <= F(1, 2):
                        check(gap >= x * (x - 1) * S,
                              "caseB gap %s %d" % (I, x))
            # permanence: for x >= x1 case A holds (monotone in x)
            if x1 is not None:
                for x in range(x1, min(x1 + 8, xcap) + 1):
                    check(x * rho * (1 - rho) >= F(1, 4),
                          "perm %s %d" % (I, x))
            recs.append({"c": c, "n": n, "x1_caseA": x1, "xcap": xcap,
                         "rows": xcap - 1,
                         "caseA": n_caseA, "caseB": n_caseB,
                         "min_gap": [min_gap.numerator,
                                     min_gap.denominator]})
            n_inst += 1
    log["part_d"] = {"instances": n_inst, "rows": recs,
                     "failures_so_far": len(FAILS)}


# ------------------------------------------------------------ part E

def band_engine_mir(I):
    """K2366-method upper-edge scan (ported): candidates near the per-row
    vertex, feasibility b <= Bfea(a), phi_+ termination. Independent of
    the closed form."""
    T2, tau, d2, c = I["T2"], I["tau"], I["d2"], I["c"]
    t_high = None
    amax_hi = []
    a = 2
    guard = 0
    while True:
        x = a - 1
        bstar = F(-d2 - 2 * x * tau, 2 * d2)
        Ba = Bfea(I, a)
        bmin = min(bstar, F(Ba))
        for b in sorted({fl(bmin), ce(bmin)}):
            if b > Ba:
                continue
            r = F(A_of(I, x, b), 2 * x)
            if t_high is None or r < t_high:
                t_high = r
                amax_hi = [(a, b)]
            elif r == t_high:
                amax_hi.append((a, b))
        phi = F(x, 2 * d2) - F(d2, 8 * x)
        if t_high is not None and phi > t_high:
            break
        a += 1
        guard += 1
        check(guard < c + 60, "guard %s" % (I,))
    return t_high, sorted(set(amax_hi)), a - 1


def band_engine_fwd(I):
    """fwd upper edge (K2366 BAND-FWD engine, ported) for the relabel."""
    T2, tau, d2, c = I["T2"], I["tau"], I["d2"], I["c"]

    def A_fwd(x, b):
        return x * x * T2 + x * (2 * b - 1) * tau + b * (b - 1) * d2

    t_high = None
    amax_hi = []
    a = 2
    guard = 0
    while True:
        x = a - 1
        # fwd vertex: dA/db = 2x*tau + (2b-1)*d2 = 0 -> b = 1/2 - x*tau/d2
        bstar = F(d2 - 2 * x * tau, 2 * d2)
        Ba = a * c + floor_sqrt_expr(-a * c, a, 2, c * c + 4)
        bmin = min(bstar, F(Ba))
        for b in sorted({fl(bmin), ce(bmin)}):
            if b > Ba:
                continue
            r = F(A_fwd(x, b), 2 * x)
            if t_high is None or r < t_high:
                t_high = r
                amax_hi = [(a, b)]
            elif r == t_high:
                amax_hi.append((a, b))
        phi = F(x, 2 * d2) - F(d2, 8 * x)
        if t_high is not None and phi > t_high:
            break
        a += 1
        guard += 1
        check(guard < c + 60, "guard fwd %s" % (I,))
    return t_high, sorted(set(amax_hi))


def part_e(log):
    n_inst = 0
    recs = []
    for c in range(1, 13):
        for n in (1, 3, 5, 7, 9, 11):
            I = mk(c, n)
            th, amax, a_last = band_engine_mir(I)
            want_th = F(I["Astar"], 2)
            check(th == want_th, "scan thigh %s %s" % (I, th))
            if n == 1:
                want_am = [(2, -(c + 1)), (2, -c)]
            else:
                want_am = [(2, -(c + 1))]
            check(amax == want_am, "scan amax %s %s" % (I, amax))
            # lower edge consistency: origin binder, t_low = -(T2-tau)/2
            tl = F(-(I["T2"] - I["tau"]), 2)
            check(tl < th, "nonempty %s" % (I,))
            # phi_+ lower bound vs closed form (K2366 fact, re-derived)
            phi2 = F(1, 2 * I["d2"]) - F(I["d2"], 8)
            check(th >= phi2, "thigh>=phi2 %s" % (I,))
            recs.append({"c": c, "n": n,
                         "t_high": [th.numerator, th.denominator],
                         "amax_hi": [list(p) for p in amax],
                         "a_last": a_last})
            n_inst += 1
    log["part_e"] = {"instances": n_inst, "rows": recs,
                     "failures_so_far": len(FAILS)}


# ------------------------------------------------------------ part F

def load_rows(path):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def part_f(log):
    here = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    d1 = load_rows(os.path.join(here, "data", "expected-mir-44.json"))
    d2_ = load_rows(os.path.join(here, "data", "bandlog-mir-44.json"))
    r1 = d1["rows"]
    r2 = d2_["rows"]
    check(len(r1) == 44 and len(r2) == 44, "row counts")
    n_ok = 0
    for e, b in zip(r1, r2):
        check((e["c"], e["n"]) == (b["c"], b["n"]), "key order")
        for k in ("t_low", "t_high", "nonempty", "lam0_in", "margin",
                  "amax_hi"):
            check(e[k] == b[k], "file agree %s %s" % ((e["c"], e["n"]), k))
        c, n = e["c"], e["n"]
        I = mk(c, n)
        # closed form vs published
        check(F(*e["t_high"]) == F(I["Astar"], 2),
              "pub thigh %s" % ((c, n),))
        check(F(*e["t_low"]) == F(-(I["T2"] - I["tau"]), 2),
              "pub tlow %s" % ((c, n),))
        want_am = ([[2, -(c + 1)]] if n >= 3
                   else [[2, -(c + 1)], [2, -c]])
        check([list(p) for p in e["amax_hi"]] == want_am,
              "pub amax %s" % ((c, n),))
        # width formula (C1)
        if n >= 3:
            width = F(2 * I["S"] + (c - 1) * (c * I["d2"] + 2 * I["P"]), 2)
            check(F(*e["t_high"]) - F(*e["t_low"]) == width,
                  "pub width %s" % ((c, n),))
        # margin law consistency (C2): lam0 < t_high always
        lam0 = F(-(I["d2"] + 16), 8)
        check(lam0 < F(*e["t_high"]), "lam0<thigh %s" % ((c, n),))
        margin = F(*e["margin"])
        check(lam0 - F(*e["t_low"]) == margin / 2,
              "margin law %s" % ((c, n),))
        check(e["lam0_in"] == (margin > 0), "lam0_in law %s" % ((c, n),))
        check(e["lam0_in"] == (F(*e["t_low"]) < lam0 < F(*e["t_high"])),
              "lam0_in band %s" % ((c, n),))
        n_ok += 1
    log["part_f"] = {"rows": n_ok, "sources": [d1["source"], d2_["source"]],
                     "failures_so_far": len(FAILS)}


# ------------------------------------------------------------ part G

def part_g(log):
    n_inst = 0
    # G1: c=1 golden relabel: mirror band == fwd(n-1) band (both edges)
    for n in (3, 5, 7, 9, 11):
        Im = mk(1, n)
        xs = conv_list(1, n)
        # fwd(n-1) instance in the fwd convention: e1 = conv_{n-2},
        # e2 = conv_{n-1}
        e1f, e2f = xs[n - 1], xs[n]
        T2f = e1f[0] ** 2 + e1f[1] ** 2
        tauf = e1f[0] * e2f[0] + e1f[1] * e2f[1]
        d2f = e2f[0] ** 2 + e2f[1] ** 2
        If = dict(c=1, T2=T2f, tau=tauf, d2=d2f)
        thf, amf = band_engine_fwd(If)
        thm, amm, _ = band_engine_mir(Im)
        check(thf == thm, "relabel thigh (1,%d)" % n)
        check(thf == F(Im["Astar"], 2), "relabel closed (1,%d)" % n)
        check(T2f == Im["S"] and tauf == Im["P"],
              "relabel SP (1,%d)" % n)
        check(amf == [(2, 0)], "relabel amax (1,%d)" % n)
        # fwd lower edge = -(T2f+tauf)/2 == mirror lower edge
        tlf = F(-(T2f + tauf), 2)
        tlm = F(-(Im["T2"] - Im["tau"]), 2)
        check(tlf == tlm, "relabel tlow (1,%d)" % n)
        n_inst += 1
    # G2: n=1 UNIT-BAND consistency (K2368): window scan, f >= 1/2 with
    # equality exactly at the two binders, over B > 0 feasible points
    for c in range(1, 13):
        I = mk(c, n=1)
        binders = [(2, -(c + 1)), (2, -c)]
        seen = []
        for a in range(2, 10):
            Ba = Bfea(I, a)
            for b in range(-(c + 6), Ba + 1):
                p = to_xy(I, a, b)
                if not alpha_sign_ok(c, p):
                    continue
                f = F(A_of(I, a - 1, b), 2 * (a - 1))
                check(f >= F(1, 2), "n1 window f %s %s" % (c, (a, b)))
                if f == F(1, 2):
                    seen.append((a, b))
        check(seen == binders, "n1 binders %s %s" % (c, seen))
        n_inst += 1
    # G3: non-emptiness universal (C1) on a wide grid, via width formula
    for c in range(1, 41):
        for n in (3, 5, 7, 9, 11, 13):
            I = mk(c, n)
            width = 2 * I["S"] + (c - 1) * (c * I["d2"] + 2 * I["P"])
            check(width > 0, "width pos %s" % (I,))
            check(F(I["Astar"], 2) > F(-(I["T2"] - I["tau"]), 2),
                  "nonempty %s" % (I,))
            # K2366's per-instance nonemptiness fact, re-checked
            check(4 * I["d2"] * (I["T2"] - I["tau"]) + 4 > I["d2"] ** 2,
                  "k2366 nonempty int %s" % (I,))
            n_inst += 1
    # G4: lam0 < t_high via AM-GM (C2), algebraic identity form
    for c in range(1, 41):
        for n in (3, 5, 7, 9, 11, 13):
            I = mk(c, n)
            d2, P = I["d2"], I["P"]
            # lam0 < T_high  <=>  4P(d2-P) < d2^2 + 16 d2 + 4
            lhs = 4 * P * (d2 - P)
            check(lhs <= d2 * d2, "amgm tight %s" % (I,))
            check(lhs < d2 * d2 + 16 * d2 + 4, "lam0 bound %s" % (I,))
            lam0 = F(-(d2 + 16), 8)
            check(lam0 < F(I["Astar"], 2), "lam0<thigh %s" % (I,))
            n_inst += 1
    log["part_g"] = {"instances": n_inst, "failures_so_far": len(FAILS)}


# ---------------------------------------------------------------- main

def main():
    log = {}
    part_a(log)
    part_b(log)
    part_c(log)
    part_d(log)
    part_e(log)
    part_f(log)
    part_g(log)
    log["totals"] = {"checks": CHECKS, "failures": len(FAILS)}
    here = os.path.dirname(os.path.abspath(__file__))
    out = os.path.join(os.path.dirname(here), "output",
                       "mir-thigh-log.json")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        json.dump(log, f, sort_keys=True, indent=1)
        f.write("\n")
    print("MIRTHIGH_OK checks=%d failures=%d" % (CHECKS, len(FAILS)))
    for m in FAILS[:20]:
        print("FAIL:", m)
    sys.exit(1 if FAILS else 0)


if __name__ == "__main__":
    main()
