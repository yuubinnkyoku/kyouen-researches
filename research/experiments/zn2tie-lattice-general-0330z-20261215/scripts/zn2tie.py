#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
K2375 kit: ZN-2TIE + LAT-BAND-CRITERION (Z^n exact 2-tie classification,
general rank-2 lattice band criterion).

Propositions verified (all exact arithmetic, Fraction only, no float):

  P1 (ROW-IDENTITY, general rank-2 lattice L = Zd + Zu, pair {0,d},
      d primitive in L):
      A(tu + kd) = d2*(k + t*rho - 1/2)^2 + t^2*h2 - d2/4
      where d2 = d.d, rho = (u.d)/d2, h2 = |u|^2 - (u.d)^2/d2 (>= 0),
      A_p = p.(p-d).  Holds for integral lattices in Z^2 and in Z^3
      (any ambient dimension; the identity is polynomial in dot products).

  P2 (F-SYMMETRY): dist(t*rho + 1/2, Z) = dist(t*rho - 1/2, Z)
      = 1/2 - dist(t*rho, Z)  for every real t*rho.
      Hence M(-t) = M(t) where M(t) = min_k A(tu+kd), so the band is
      symmetric: T- = -T+.

  P3 (LAT-BAND-CRITERION): band of exact-2-tie witnesses (over L) is
      nonempty  <=>  min_{t>=1} M(t) > 0
      <=>  for all t>=1 with t^2*h2 <= d2/4:
               d2*(1/2 - dist(t*rho,Z))^2 + t^2*h2 > d2/4 .
      Computed T+ = min_{t>=1} M(t)/(2*t*(v.u)) matches an independent
      coordinate-box brute force over lattice points (membership tested
      by determinant divisibility, not by the row machinery).

  P4 (COR-THALES-ONLY): band nonempty <=> min off-pair A > 0, i.e. the
      Thales circle (lambda=0, w=0) is itself a witness whenever any
      witness exists (band is symmetric around 0).  Verified on census.

  P5 (ZN-2TIE, main theorem, any n >= 1): pair {q1,q1+d} in Z^n admits
      an exact 2-tie  <=>  d2 = 1 (axis unit vector).
      (<=) Thales witness: A_p = (|p-q1|^2+|p-q2|^2-1)/2 >= 1/2 > 0
           off-pair (shortest nonzero vector of Z^n has norm 1).
      (=>) explicit O(1) certificates:
           - g >= 2: midrow killers q1 + k*(d/g), A < 0, B-side
             parallel to d so phi_w = A < 0 for EVERY w (w ⟂ d).
           - g = 1, d2 >= 2: pick any i with d_i != 0, a = |d_i| >= 1;
             e_i is not parallel to d (else d = +-e_i, d2 = 1), so
             L = Zd + Ze_i is rank 2 and d is primitive in it; the
             row-1 / row-(-1) minimizers
               p+ = e_i + k*.d,  k* = round(1/2 - d_i/d2)
               p- = -e_i + k'.d, k' = round(1/2 + d_i/d2)
             satisfy A(p+) = A(p-) = 1 - a <= 0, p+- not in the pair,
             and p+ + p- - 2m is parallel to d, hence for EVERY w ⟂ d:
               phi_w(p+) + phi_w(p-) = 2*(1-a) <= 0,
             so at least one of p+- is a strict violator (phi < 0),
             or a = 1 and both are extra ties (phi = 0) when
             w.(p+- - m) = 0.  Either way no exact 2-tie.
      Verified: certificate values pointwise on censuses over Z^2 and
      Z^3, sum identity on a rational w-grid, and (Z^2) box-brute band
      agreement: nonempty <=> d2 = 1.

  P6 (SHORTEST-CONVERSE-FALSE): in a general rank-2 lattice "d is a
      shortest vector" is sufficient (Thales margin d2/2) but NOT
      necessary: L = Z(2,0)+Z(0,1), pair {0,(2,0)}: band = (-1/4,1/4)
      nonempty although (0,1) is shorter than (2,0).  Orthogonal family
      Z(D,0)+Z(0,h): band always nonempty, T+ = h/(2D).  The same pair
      {0,(2,0)} has NO 2-tie in Z^2 (midrow (1,0)): sublattices are
      another "domain phenomenon" (K2374 narrative).

  P7 (K2372-CROSSWALK): for primitive d in Z^2 (L = Z^2, u with
      det(d,u) = 1), the criterion T+ equals the K2372 closed form
      T+ = (1 - s1*(d2 - s1))/(2*d2), s1 = u1.d with v.u1 = 1,
      0 <= u1.d < d2.  Also the n=2 census re-derives the K2374
      TRICHOTOMY structure: d2=1 units (Thales), sign vectors
      (nonzero coords all +-1): a=1 extra ties at lambda=0,
      everything else strict violators or midrow.

Epistemic state: hand proofs above; machine checks corroborate
identities, criterion, certificates, and brute agreement on finite
censuses.  11x11 empty board remains UNKNOWN; verdicts not consumed;
check.py/build.py not run (no repo checkout, fast-lane convention).
Deterministic: no randomness, no float, no time dependence.
"""

import json
import sys
from fractions import Fraction

HALF = Fraction(1, 2)
ONE = Fraction(1)
ZERO = Fraction(0)

checks = 0
failures = 0
fail_labels = []


def ok(cond, label):
    global checks, failures
    checks += 1
    if not cond:
        failures += 1
        fail_labels.append(label)
        print("FAIL: " + label)


# ---------- exact helpers ----------

def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def vadd(a, b):
    return tuple(x + y for x, y in zip(a, b))


def vsub(a, b):
    return tuple(x - y for x, y in zip(a, b))


def vmul(c, a):
    return tuple(c * x for x in a)


def det2(d, u):
    return d[0] * u[1] - d[1] * u[0]


def extgcd(a, b):
    if b == 0:
        g, x, y = a, 1, 0
    else:
        g, x, y = extgcd(b, a % b)
        g, x, y = g, y, x - (a // b) * y
    if g < 0:
        g, x, y = -g, -x, -y
    return (g, x, y)


def dist_frac(x):
    # dist(x, Z) for Fraction x
    f = x - (x // 1)
    return min(f, 1 - f)


def rnear(x):
    # nearest integer, halves round up; exact for Fraction
    return int((x + HALF) // 1)


def cross3(a, b):
    return (a[1] * b[2] - a[2] * b[1],
            a[2] * b[0] - a[0] * b[2],
            a[0] * b[1] - a[1] * b[0])


def is_parallel(a, b):
    c = cross3(a, b)
    return c == (0, 0, 0)


# ---------- row machinery (P1/P2/P3) ----------

class RowSetup(object):
    """L = Zd + Zu (rank 2), pair {0, d}, d primitive in L."""

    def __init__(self, d, u):
        self.d = d
        self.u = u
        self.d2 = dot(d, d)
        self.udotd = dot(u, d)
        self.rho = Fraction(self.udotd, self.d2)
        self.h2 = Fraction(dot(u, u) * self.d2 - self.udotd ** 2, self.d2)
        assert self.h2 > 0  # rank 2

    def A(self, p):
        return dot(p, vsub(p, self.d))

    def M(self, t):
        # min over k in Z of A(t*u + k*d); exact via P1 + P2
        delta = dist_frac(t * self.rho)
        return (Fraction(self.d2) * (HALF - delta) ** 2
                + t * t * self.h2 - Fraction(self.d2, 4))

    def kstar(self, t):
        return rnear(HALF - t * self.rho)


def band_scan(rs):
    """Exact T+ in units of 1/(v.u): returns (tstar, best_val) with
    best_val = min_{t>=1} M(t)/(2t); T+ = best_val/(v.u).
    Also returns whether the scan terminated by the growth bound."""
    d2 = rs.d2
    h2 = rs.h2
    best_val = None
    tstar = None
    t = 1
    beyond = 0
    while True:
        val = rs.M(t) / (2 * t)
        if best_val is None or val < best_val:
            best_val = val
            tstar = t
        if t * t * h2 > Fraction(d2, 4):
            lb = (Fraction(t) * h2 / 2 - Fraction(d2, 8 * t))
            if lb > best_val:
                beyond = t
                break
        t += 1
        if t > 5000:
            raise RuntimeError("scan cap exceeded")
    return tstar, best_val, beyond


# ---------- part A: row identity ----------

def part_a():
    n = 0
    # Z^2 lattices: (d, u) census
    for d in iter_z2(-3, 3):
        if d == (0, 0):
            continue
        for u in iter_z2(-2, 2):
            if u == (0, 0) or det2(d, u) == 0:
                continue
            rs = RowSetup(d, u)
            for t in range(-3, 4):
                for k in range(-4, 5):
                    p = vadd(vmul(t, u), vmul(k, d))
                    lhs = rs.A(p)
                    rhs = (Fraction(rs.d2) * (Fraction(k) + t * rs.rho - HALF) ** 2
                           + t * t * rs.h2 - Fraction(rs.d2, 4))
                    ok(lhs == rhs, "A: identity Z2 d=%s u=%s t=%d k=%d" % (d, u, t, k))
                    n += 1
            # row min vs brute over k window
            for t in range(-3, 4):
                bmin = min(rs.A(vadd(vmul(t, u), vmul(k, d)))
                           for k in range(-8, 9))
                ok(bmin == rs.M(t), "A: rowmin Z2 d=%s u=%s t=%d" % (d, u, t))
                n += 1
    # Z^3 lattices: (d, u) census (ambient dimension free identity)
    d3s = [v for v in iter_z3(-2, 2) if v != (0, 0, 0)]
    for d in d3s:
        for u in d3s:
            if is_parallel(d, u):
                continue
            rs = RowSetup(d, u)
            for t in range(-2, 3):
                for k in range(-3, 4):
                    p = vadd(vmul(t, u), vmul(k, d))
                    lhs = rs.A(p)
                    rhs = (Fraction(rs.d2) * (Fraction(k) + t * rs.rho - HALF) ** 2
                           + t * t * rs.h2 - Fraction(rs.d2, 4))
                    ok(lhs == rhs, "A: identity Z3 d=%s u=%s t=%d k=%d" % (d, u, t, k))
                    n += 1
    # P2 symmetry: dist(x +- 1/2, Z) = 1/2 - dist(x, Z)
    for q in range(-40, 41):
        for r in range(1, 41):
            x = Fraction(q, r)
            ok(dist_frac(x + HALF) == HALF - dist_frac(x), "A: Fsym+ %s" % x)
            ok(dist_frac(x - HALF) == HALF - dist_frac(x), "A: Fsym- %s" % x)
            n += 2
    return n


def iter_z2(lo, hi):
    for a in range(lo, hi + 1):
        for b in range(lo, hi + 1):
            yield (a, b)


def iter_z3(lo, hi):
    for a in range(lo, hi + 1):
        for b in range(lo, hi + 1):
            for c in range(lo, hi + 1):
                yield (a, b, c)


# ---------- part B: band criterion vs independent brute ----------

def part_b():
    n = 0
    skipped = 0
    nonempty_count = 0
    for d in iter_z2(-2, 2):
        if d == (0, 0):
            continue
        for u in iter_z2(-2, 2):
            if u == (0, 0):
                continue
            m = det2(d, u)
            if m == 0:
                continue
            if m < 0:
                u = vmul(-1, u)
                m = -m
            rs = RowSetup(d, u)
            tstar, best_val, beyond = band_scan(rs)
            nonempty = best_val > 0
            tplus = best_val / m
            # brute: coordinate box, membership by det divisibility
            kwin = max(abs(rs.kstar(t)) for t in range(-tstar - 1, tstar + 2)) + 2
            X = (tstar + 1) * max(abs(x) for x in u) + kwin * max(abs(x) for x in d) + 2
            if X > 60:
                skipped += 1
                continue
            tplus_b = None
            tminus_b = None
            minA = None
            for x in range(-X, X + 1):
                for y in range(-X, X + 1):
                    p = (x, y)
                    dp = det2(d, p)
                    pu = det2(p, u)
                    if dp % m != 0 or pu % m != 0:
                        continue  # not in L
                    # (t,k) recovery for pair exclusion only
                    A = rs.A(p)
                    if p != (0, 0) and p != d:
                        if minA is None or A < minA:
                            minA = A
                    B = det2(d, p)  # v.p with v = perp(d): v.p = det(d,p)
                    if B > 0:
                        val = Fraction(A, 2 * B)
                        if tplus_b is None or val < tplus_b:
                            tplus_b = val
                    elif B < 0:
                        val = Fraction(A, 2 * B)
                        if tminus_b is None or val > tminus_b:
                            tminus_b = val
            ok(tplus_b == tplus, "B: T+ d=%s u=%s (%s vs %s)" % (d, u, tplus_b, tplus))
            ok(tminus_b == -tplus, "B: T-=-T+ d=%s u=%s" % (d, u))
            ok((tplus_b > tminus_b) == nonempty,
               "B: nonempty d=%s u=%s" % (d, u))
            # P4: nonempty <=> Thales min off-pair A > 0
            # exact min A = min(2*d2 (row 0 off-pair), min_{t!=0} M(t))
            # brute minA covers rows |t| <= tstar+1; cross-check sign only
            if nonempty:
                ok(minA > 0, "B: thales d=%s u=%s" % (d, u))
                nonempty_count += 1
            else:
                ok(minA <= 0, "B: no-thales d=%s u=%s" % (d, u))
            n += 4
    return n, skipped, nonempty_count


# ---------- part C: ZN-2TIE certificates ----------

def thales_margin(d, box):
    """min off-pair A over coordinate box (corroboration of P5 <=)."""
    n = len(d)
    d2 = dot(d, d)
    best = None
    rng = range(-box, box + 1)
    if n == 2:
        coords = [(x, y) for x in rng for y in rng]
    else:
        coords = [(x, y, z) for x in rng for y in rng for z in rng]
    for p in coords:
        if p == (0,) * n or p == d:
            continue
        A = dot(p, vsub(p, d))
        if best is None or A < best:
            best = A
    return best


def part_c():
    n = 0
    # ---- n = 2 ----
    for d in iter_z2(-4, 4):
        if d == (0, 0):
            continue
        n += check_zn(d, 2)
    # ---- n = 3 ----
    for d in [v for v in iter_z3(-2, 2) if v != (0, 0, 0)]:
        n += check_zn(d, 3)
    # translation invariance spot-check (certificates translate)
    for (q1, d) in [((3, -2), (2, 1)), ((-1, 5), (1, 1)), ((0, 0), (3, 2))]:
        i = 0 if d[0] != 0 else 1
        a = abs(d[i])
        d2 = dot(d, d)
        kst = rnear(HALF - Fraction(d[i], d2))
        e_i = tuple(1 if j == i else 0 for j in range(2))
        p0 = vadd(e_i, vmul(kst, d))
        q2 = vadd(q1, d)
        p = vadd(q1, p0)  # translated certificate point
        A = dot(vsub(p, q1), vsub(p, q2))
        ok(A == 1 - a, "C: trans q1=%s d=%s" % (q1, d))
        n += 1
    return n


def check_zn(d, ndim):
    """Verify ZN-2TIE certificates for one d in Z^ndim. Returns checks."""
    n = 0
    d2 = dot(d, d)
    g = 0
    for x in d:
        g = gcd_abs(g, x)
    if d2 == 1:
        # sufficiency: Thales margin >= 1/2 over box (hand proof: all Z^n)
        m = thales_margin(d, 5)
        ok(m >= HALF, "C: thales d=%s (%s)" % (d, m))
        return 1
    if g >= 2:
        # midrow killers: explicit, phi_w = A < 0 for every w
        for k in range(1, g):
            p = tuple(k * x // g for x in d)
            ok(all(k * x % g == 0 for x in d), "C: midrow int d=%s k=%d" % (d, k))
            A = dot(p, vsub(p, d))
            ok(A < 0, "C: midrow A d=%s k=%d" % (d, k))
            # p - m is parallel to d  =>  w.(p-m) = 0 for w ⟂ d
            # (structural; A < 0 then gives phi_w = A < 0 for all w)
            n += 2
        return n
    # g == 1, d2 >= 2: certificate pairs for every i with d_i != 0
    for i in range(ndim):
        if d[i] == 0:
            continue
        a = abs(d[i])
        e_i = tuple(1 if j == i else 0 for j in range(ndim))
        # e_i not parallel to d (else d = +-e_i, d2 = 1)
        ok(not is_parallel(d, e_i) if ndim == 3 else det2(d, e_i) != 0,
           "C: rank2 d=%s i=%d" % (d, i))
        kst = rnear(HALF - Fraction(d[i], d2))
        kst2 = rnear(HALF + Fraction(d[i], d2))
        p_plus = vadd(e_i, vmul(kst, d))
        p_minus = vsub(vmul(kst2, d), e_i)
        A_plus = dot(p_plus, vsub(p_plus, d))
        A_minus = dot(p_minus, vsub(p_minus, d))
        ok(A_plus == 1 - a, "C: A+ d=%s i=%d (%s)" % (d, i, A_plus))
        ok(A_minus == 1 - a, "C: A- d=%s i=%d (%s)" % (d, i, A_minus))
        ok(p_plus != (0,) * ndim and p_plus != d, "C: p+ offpair d=%s i=%d" % (d, i))
        ok(p_minus != (0,) * ndim and p_minus != d, "C: p- offpair d=%s i=%d" % (d, i))
        # p+ + p- - 2m is parallel to d  =>  sum identity for all w ⟂ d
        s = vsub(vadd(p_plus, p_minus), d)
        ok(is_parallel(s, d) if ndim == 3 else det2(s, d) == 0,
           "C: sum parallel d=%s i=%d" % (d, i))
        # F(1) closed form: row-1 min = 1 - a  (via L = Zd + Ze_i)
        rs = RowSetup(d, e_i)
        ok(rs.M(1) == 1 - a, "C: M1 d=%s i=%d (%s)" % (d, i, rs.M(1)))
        ok(rs.M(-1) == 1 - a, "C: M-1 d=%s i=%d" % (d, i))
        # band over L is empty (criterion): min_t M(t) <= 0
        tstar, best_val, beyond = band_scan(rs)
        ok(best_val <= 0, "C: band empty d=%s i=%d" % (d, i))
        n += 10
    return n


def gcd_abs(a, b):
    a, b = abs(a), abs(b)
    while b:
        a, b = b, a % b
    return a


# ---------- part D: sublattice phenomena ----------

def part_d():
    n = 0
    # counterexample L = Z(2,0) + Z(0,1): band (-1/4, 1/4), d not shortest
    d = (2, 0)
    u = (0, 1)
    rs = RowSetup(d, u)
    m = det2(d, u)  # 2
    tstar, best_val, beyond = band_scan(rs)
    ok(best_val > 0, "D: counterexample band nonempty")
    ok(best_val / m == Fraction(1, 4), "D: counterexample T+ = 1/4 (%s)" % (best_val / m))
    # d is not a shortest vector of L
    ok(dot(u, u) < dot(d, d), "D: u shorter than d")
    # Thales witness over L (box brute on L-points)
    ok(thales_min_over_lattice(d, u, 8) > 0, "D: counterexample thales")
    # but in Z^2 the same pair has NO 2-tie: midrow (1,0)
    mid = (1, 0)
    ok(dot(mid, vsub(mid, d)) == -1, "D: Z2 midrow kills (2,0)")
    # orthogonal family Z(D,0)+Z(0,h): band always nonempty, T+ = h/(2D)
    for D in range(2, 6):
        for h in range(1, D):
            rs = RowSetup((D, 0), (0, h))
            tstar, best_val, beyond = band_scan(rs)
            ok(best_val > 0, "D: orth family D=%d h=%d nonempty" % (D, h))
            ok(best_val / (D * h) == Fraction(h, 2 * D),
               "D: orth T+ D=%d h=%d" % (D, h))
            ok(dot((0, h), (0, h)) < dot((D, 0), (D, 0)) or h >= D,
               "D: orth not-shortest D=%d h=%d" % (D, h))
            n += 3
    n += 5
    return n


def thales_min_over_lattice(d, u, X):
    m = det2(d, u)
    best = None
    for x in range(-X, X + 1):
        for y in range(-X, X + 1):
            p = (x, y)
            if det2(d, p) % m != 0 or det2(p, u) % m != 0:
                continue
            if p == (0, 0) or p == d:
                continue
            A = dot(p, vsub(p, d))
            if best is None or A < best:
                best = A
    return best


# ---------- part E: n=2 crosswalk (K2374 / K2372) ----------

def part_e():
    n = 0
    # brute band over Z^2 box: nonempty <=> d2 = 1
    for d in iter_z2(-3, 3):
        if d == (0, 0):
            continue
        d2 = dot(d, d)
        g = gcd_abs(gcd_abs(0, d[0]), d[1])
        X = 14
        tplus_b = None
        tminus_b = None
        for x in range(-X, X + 1):
            for y in range(-X, X + 1):
                p = (x, y)
                if p == (0, 0) or p == d:
                    continue
                A = dot(p, vsub(p, d))
                B = det2(d, p)
                if B > 0:
                    val = Fraction(A, 2 * B)
                    if tplus_b is None or val < tplus_b:
                        tplus_b = val
                elif B < 0:
                    val = Fraction(A, 2 * B)
                    if tminus_b is None or val > tminus_b:
                        tminus_b = val
        brute_nonempty = tplus_b is not None and tminus_b is not None and tplus_b > tminus_b
        ok(brute_nonempty == (d2 == 1),
           "E: Z2 brute band d=%s d2=%d" % (d, d2))
        n += 1
        # K2374 ZERO-class structure: sign vectors => extra tie at 0
        if d2 >= 2 and g == 1 and all(abs(x) <= 1 for x in d):
            # all nonzero coords are +-1: certificate a=1 tie at lambda=0
            i = 0 if d[0] != 0 else 1
            kst = rnear(HALF - Fraction(d[i], d2))
            e_i = (1, 0) if i == 0 else (0, 1)
            p_plus = vadd(e_i, vmul(kst, d))
            ok(dot(p_plus, vsub(p_plus, d)) == 0,
               "E: signvector tie d=%s" % (d,))
            ok(p_plus != (0, 0) and p_plus != d, "E: signvector offpair d=%s" % (d,))
            n += 2
    # K2372 closed-form crosswalk for primitive d in Z^2
    for d in iter_z2(-4, 4):
        if d == (0, 0):
            continue
        if gcd_abs(gcd_abs(0, d[0]), d[1]) != 1:
            continue
        d2 = dot(d, d)
        v = (-d[1], d[0])
        # u1: v.u1 = 1, 0 <= u1.d < d2
        g, s, t = extgcd(v[0], v[1])
        ok(g == 1, "E: v primitive d=%s" % (d,))
        u1 = (s, t)
        c = dot(u1, d)
        k = 0
        while c < 0:
            c += d2
            u1 = vadd(u1, d)
        while c >= d2:
            c -= d2
            u1 = vsub(u1, d)
        ok(dot(v, u1) == 1, "E: v.u1 d=%s" % (d,))
        ok(0 <= dot(u1, d) < d2, "E: u1 range d=%s" % (d,))
        s1 = dot(u1, d)
        t_k2372 = Fraction(1 - s1 * (d2 - s1), 2 * d2)
        # criterion T+ with u = extgcd partner (det(d,u)=1)
        for u in iter_z2(-3, 3):
            if det2(d, u) != 1:
                continue
            rs = RowSetup(d, u)
            tstar, best_val, beyond = band_scan(rs)
            ok(best_val == t_k2372, "E: K2372 T+ d=%s u=%s (%s vs %s)" % (d, u, best_val, t_k2372))
            n += 1
            break
        n += 3
    return n


# ---------- part F: w-grid sum identity (Z^3) ----------

def part_f():
    n = 0
    lam_grid = [Fraction(q, 4) for q in range(-8, 9)]
    for d in [v for v in iter_z3(-2, 2) if v != (0, 0, 0)]:
        d2 = dot(d, d)
        g = gcd_abs(gcd_abs(gcd_abs(0, d[0]), d[1]), d[2])
        if d2 == 1 or g >= 2:
            continue  # covered by P5 branches; here: g=1, d2>=2
        i = next(j for j in range(3) if d[j] != 0)
        a = abs(d[i])
        e_i = tuple(1 if j == i else 0 for j in range(3))
        kst = rnear(HALF - Fraction(d[i], d2))
        kst2 = rnear(HALF + Fraction(d[i], d2))
        p_plus = vadd(e_i, vmul(kst, d))
        p_minus = vsub(vmul(kst2, d), e_i)
        m = vmul(Fraction(1, 2), d)
        # rational w-grid perpendicular to d: w = r - (r.d/d2) d
        for r in [(1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 0), (2, -1, 3),
                  (-1, 2, 2), (3, 1, -2)]:
            rr = tuple(Fraction(x) for x in r)
            proj = Fraction(dot(r, d), d2)
            w = vsub(rr, vmul(proj, tuple(Fraction(x) for x in d)))
            ok(dot(w, tuple(Fraction(x) for x in d)) == 0, "F: w ⟂ d")
            phi_p = dot(p_plus, vsub(p_plus, d)) - 2 * dot(w, vsub(p_plus, m))
            phi_m = dot(p_minus, vsub(p_minus, d)) - 2 * dot(w, vsub(p_minus, m))
            ok(phi_p + phi_m == 2 * (1 - a),
               "F: sum identity d=%s r=%s" % (d, r))
            ok(not (phi_p > 0 and phi_m > 0),
               "F: never both positive d=%s r=%s" % (d, r))
            n += 3
    return n


def main():
    out = {}
    print("part A: row identity + F-symmetry")
    out["part_a"] = part_a()
    print("part B: band criterion vs brute (Z2 lattices)")
    nb, skipped, nonempty_count = part_b()
    out["part_b"] = nb
    out["part_b_skipped_large_box"] = skipped
    out["part_b_nonempty_count"] = nonempty_count
    print("part C: ZN-2TIE certificates (Z2 + Z3)")
    out["part_c"] = part_c()
    print("part D: sublattice phenomena")
    out["part_d"] = part_d()
    print("part E: n=2 crosswalk (K2374/K2372)")
    out["part_e"] = part_e()
    print("part F: w-grid sum identity (Z3)")
    out["part_f"] = part_f()
    out["checks"] = checks
    out["failures"] = failures
    out["float_used"] = False
    out["deterministic"] = "fully static instances"
    with open("output/zn2tie-log.json", "w") as f:
        json.dump(out, f, indent=1, sort_keys=True)
        f.write("\n")
    if failures == 0:
        print("ZN2TIE_OK checks=%d failures=0" % checks)
        return 0
    print("ZN2TIE_FAIL checks=%d failures=%d" % (checks, failures))
    for lab in fail_labels[:20]:
        print("  " + lab)
    return 1


if __name__ == "__main__":
    sys.exit(main())
