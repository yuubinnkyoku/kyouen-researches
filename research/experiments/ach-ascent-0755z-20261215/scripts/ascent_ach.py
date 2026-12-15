#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ASCENT-ACH kit (fast lane s11, 0755z): machine verification of the
SHIFT-APEX (ascent) witnesses for achievable on-set sizes.

THEOREM (ASCENT / SHIFT-APEX; hand proof in the item):
  Let n >= 2, L0 a rank-(n-1) lattice in R^(n-1), h in R^(n-1) with on-set
  B = S_{L0}(h) (nonempty, empty sphere, radius r > 0, so h not in L0).
  Let 0 < s < t with (t-s)^2 = r^2 + s^2.  Then
      L = L0 + Z*(h,t)  (rank n, since (h,t) not in L0 x {0})
  has on-set at c = (h,s):
      S_L(c) = (B x {0}) U {(h,t)},   size |B| + 1.
  Proof: points of L are (f + k*h, k*t), f in L0, k in Z;
  dist^2(c, (f+kh, kt)) = |(1-k)h - f|^2 + (s - kt)^2.
    k=0:  |h-f|^2 + s^2   = R^2 iff f in B (base emptiness/exactness)
    k=1:  |f|^2 + (t-s)^2 = R^2 iff f = 0 (the apex (h,t))
    k=-1: |2h-f|^2 + (s+t)^2 > (s+t)^2 > R^2        (s,t > 0)
    k>=2: (kt-s)^2 >= (2t-s)^2 > (t-s)^2 = R^2      (t > s > 0)
    k<=-2:(s+|k|t)^2 >= (s+2t)^2 > R^2
  So exactly B x {0} U {(h,t)} at distance^2 R^2 = r^2 + s^2.  QED

COROLLARY (rational parametrisation): for rational r^2 and any rational
  u in (0,r):  s = (r^2-u^2)/(2u),  t = r^2/u  are rational, 0 < s < t,
  and satisfy (t-s)^2 = r^2 + s^2.

COROLLARY (ACH-ASCENT): r in ach(n-1) (with rational witness) implies
  r+1 in ach(n).  Applied to the rank-3 frontier this gives NEW values:
    7 in ach(4)  (base: FCC octahedron, 6 points)   [closes the first
      open rank-4 value; rank-4 open shrinks to {11,13,14,15}]
    11, 13, 17 in ach(5)   (bases: PYR+Z 10-cell, FCC+Z 12-cell, Z^4 16-cell)
    14, 19, 21, 33 in ach(6) (bases: the new rank-5 witnesses 13,18,20,32)
  plus cross-checks 3,4,5,6,9 in ach(4) and 8,10 in ach(5).

This script verifies EVERY witness instance exactly (Fraction/int only):
  (1) every claimed on-set point is a lattice member;
  (2) all are at distance^2 exactly R^2 from the center;
  (3) certified-box sweep: no lattice point is strictly closer than R^2
      and the set of points at distance^2 = R^2 equals the claim exactly
      (box bound |alpha_i - gamma_i| <= sqrt(Ginv_ii * R^2) is proved);
  (4) PARITY: on-set points are pairwise distinct mod 2L;
  (5) NONNEG-PAIRS: <q1-p, q2-p> >= 0 for all distinct p,q1,q2;
  (6) affine span dimension of the on-set is recorded;
  (7) ascent structure: on-set == (B_base x {0}) U {(h_base, t)};
  (8) ascent hypotheses: 0 < s < t, (t-s)^2 = r^2 + s^2, h_base not in L0.
stdlib only; no floats; no randomness; no timestamps; deterministic.
"""

import itertools
import json
import os
import sys
from fractions import Fraction as F
from math import gcd, isqrt

OUTDIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "output")

CHECKS = [0]
FAILS = [0]


def ok(cond, msg):
    CHECKS[0] += 1
    if not cond:
        FAILS[0] += 1
        print("FAIL: " + msg)
    return cond


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def sub(a, b):
    return tuple(x - y for x, y in zip(a, b))


def n2(a):
    return dot(a, a)


def solve(A, b):
    """Exact solve A x = b (n x n, Fractions); None if singular."""
    n = len(A)
    M = [list(A[i]) + [b[i]] for i in range(n)]
    piv = []
    r = 0
    for c in range(n):
        p = None
        for i in range(r, n):
            if M[i][c] != 0:
                p = i
                break
        if p is None:
            continue
        M[r], M[p] = M[p], M[r]
        pv = M[r][c]
        M[r] = [v / pv for v in M[r]]
        for i in range(n):
            if i != r and M[i][c] != 0:
                f = M[i][c]
                M[i] = [v - f * w for v, w in zip(M[i], M[r])]
        piv.append(c)
        r += 1
    if r < n:
        return None
    x = [F(0)] * n
    for i, c in enumerate(piv):
        x[c] = M[i][n]
    return tuple(x)


def inv(G):
    n = len(G)
    M = [list(G[i]) + [F(1) if j == i else F(0) for j in range(n)]
         for i in range(n)]
    for c in range(n):
        p = None
        for i in range(c, n):
            if M[i][c] != 0:
                p = i
                break
        if p is None:
            return None
        M[c], M[p] = M[p], M[c]
        pv = M[c][c]
        M[c] = [v / pv for v in M[c]]
        for i in range(n):
            if i != c and M[i][c] != 0:
                f = M[i][c]
                M[i] = [v - f * w for v, w in zip(M[i], M[c])]
    return [row[n:] for row in M]


def lcm(a, b):
    return a * b // gcd(a, b)


class Lat(object):
    def __init__(self, name, B):
        self.name = name
        self.B = [tuple(F(x) for x in row) for row in B]
        self.n = len(self.B)
        if any(len(row) != self.n for row in self.B):
            raise ValueError("basis shape " + name)
        den = 1
        for row in self.B:
            for x in row:
                den = lcm(den, x.denominator)
        self.D = den
        self.SB = [tuple(int(x * den) for x in row) for row in self.B]
        self.G = [[dot(self.B[i], self.B[j]) for j in range(self.n)]
                  for i in range(self.n)]
        self.Ginv = inv(self.G)
        if self.Ginv is None:
            raise ValueError("singular lattice " + name)

    def coeffs(self, p):
        rhs = [dot(tuple(p), self.B[i]) for i in range(self.n)]
        return solve(self.G, rhs)

    def has(self, p):
        a = self.coeffs(tuple(p))
        return a is not None and all(c.denominator == 1 for c in a)


def box_range(g, q):
    """All integers m with |m - g| <= sqrt(q); g Fraction, q Fraction >= 0.
    Exact: m included iff g - m <= 0 or (g-m)^2 <= q."""
    W = isqrt(q.numerator * q.denominator) // q.denominator  # floor(sqrt(q))
    lo = (g.numerator // g.denominator) - W - 2
    while True:
        d = g - lo
        if d <= 0 or d * d <= q:
            break
        lo += 1
    hi = -(((-g).numerator) // ((-g).denominator)) + W + 2
    while True:
        d = hi - g
        if d <= 0 or d * d <= q:
            break
        hi -= 1
    return lo, hi


def onset_sweep(lat, c, R2):
    """Certified sweep of all lattice points within distance^2 <= R2 of c.
    Returns (min2, sorted points at min2, box volume)."""
    n = lat.n
    gamma = lat.coeffs(tuple(c))
    M = 1
    for x in c:
        M = lcm(M, x.denominator)
    u = [int(x * M) for x in c]
    D = lat.D
    SBM = [tuple(s * M for s in row) for row in lat.SB]
    Du = [x * D for x in u]
    # dist^2(alpha) = |M alpha SB - D u|^2 / (D^2 M^2)
    Rn, Rd = R2.numerator, R2.denominator
    lo = []
    hi = []
    for i in range(n):
        q = lat.Ginv[i][i] * R2
        a, b = box_range(gamma[i], q)
        lo.append(a)
        hi.append(b)
    best = None
    pts = []
    vol = 1
    for i in range(n):
        vol *= hi[i] - lo[i] + 1
    for alpha in itertools.product(*[range(lo[i], hi[i] + 1) for i in range(n)]):
        v = [0] * n
        for ai, row in zip(alpha, SBM):
            for j in range(n):
                v[j] += ai * row[j]
        d2 = 0
        for j in range(n):
            w = v[j] - Du[j]
            d2 += w * w
        if best is None or d2 < best:
            best = d2
            pts = []
        if d2 == best:
            pts.append(alpha)
    min2 = F(best, D * D * M * M)
    pts_vec = []
    for al in pts:
        p = [F(0)] * n
        for i, a in enumerate(al):
            for j in range(n):
                p[j] += a * lat.B[i][j]
        pts_vec.append(tuple(p))
    return min2, sorted(pts_vec), vol


def affdim(points):
    if not points:
        return 0
    p0 = points[0]
    diffs = [tuple(x - y for x, y in zip(p, p0)) for p in points[1:]]
    if not diffs:
        return 0
    # Gaussian elimination over fractions on the difference vectors
    rows = [list(d) for d in diffs]
    n = len(rows[0])
    r = 0
    for c in range(n):
        p = None
        for i in range(r, len(rows)):
            if rows[i][c] != 0:
                p = i
                break
        if p is None:
            continue
        rows[r], rows[p] = rows[p], rows[r]
        pv = rows[r][c]
        rows[r] = [v / pv for v in rows[r]]
        for i in range(len(rows)):
            if i != r and rows[i][c] != 0:
                f = rows[i][c]
                rows[i] = [v - f * w for v, w in zip(rows[i], rows[r])]
        r += 1
    return r


def verify_witness(name, basis, c, S, R2, kind, note, newflag):
    """Full exact verification of one on-set witness."""
    lat = Lat(name, basis)
    c = tuple(F(x) for x in c)
    S = [tuple(F(x) for x in p) for p in S]
    ok(lat.n == len(c), name + ": dim")
    for p in S:
        ok(lat.has(p), name + ": membership " + str(p))
    for p in S:
        ok(n2(sub(c, p)) == R2, name + ": equidistance " + str(p))
    min2, pts, vol = onset_sweep(lat, c, R2)
    ok(min2 == R2, name + ": emptiness (min == R2)")
    ok(sorted(S) == pts, name + ": exactness (on-set == claim)")
    # PARITY mod 2L
    for i in range(len(S)):
        for j in range(i + 1, len(S)):
            d = sub(S[i], S[j])
            a = lat.coeffs(d)
            ok(a is not None and any(x.denominator != 1 or x % 2 != 0
                                     for x in a),
               name + ": parity " + str(i) + "," + str(j))
    # NONNEG-PAIRS
    for i in range(len(S)):
        for j in range(len(S)):
            if i == j:
                continue
            for k in range(len(S)):
                if k == i or k == j:
                    continue
                ok(dot(sub(S[j], S[i]), sub(S[k], S[i])) >= 0,
                   name + ": nonneg " + str(i) + str(j) + str(k))
    ad = affdim(S)
    rec = {
        "name": name,
        "rank": lat.n,
        "kind": kind,
        "note": note,
        "new": newflag,
        "center": [str(x) for x in c],
        "R2": str(R2),
        "onset_size": len(S),
        "onset": [[str(x) for x in p] for p in sorted(S)],
        "box_volume": vol,
        "affdim": ad,
        "det_D": lat.D,
    }
    print("%-12s rank=%d r=%2d R2=%-12s box=%7d affdim=%d %s %s" % (
        name, lat.n, len(S), str(R2), vol, ad,
        ("NEW" if newflag else "known"), note))
    return rec


def ascent_params(r2, u):
    """s, t from the rational parametrisation; returns (s, t)."""
    s = (r2 - u * u) / (2 * u)
    t = r2 / u
    return s, t


def ascent_basis(base_basis, h, t):
    """L = L0 (+) Z*(h,t): base rows extended by 0, plus (h, t)."""
    rows = [list(row) + [F(0)] for row in base_basis]
    rows.append(list(h) + [t])
    return rows


def ascent_expected(S_base, h, t):
    return [list(p) + [F(0)] for p in S_base] + [list(h) + [t]]


def ascent_witness(name, base_basis, h, S_base, r2, u, kind_note, newflag):
    """Verify the ascent witness built from base (L0, h, S_base, r2)."""
    s, t = ascent_params(r2, u)
    ok(0 < s < t, name + ": param order")
    ok((t - s) * (t - s) == r2 + s * s, name + ": param identity")
    lat0 = Lat(name + "-base", base_basis)
    ok(not lat0.has(tuple(h)), name + ": h not in L0")
    basis = ascent_basis(base_basis, h, t)
    c = tuple(list(h) + [s])
    S = ascent_expected(S_base, h, t)
    R2 = r2 + s * s
    rec = verify_witness(name, basis, c, S, R2,
                         "ascent", kind_note, newflag)
    rec["u"] = str(u)
    rec["s"] = str(s)
    rec["t"] = str(t)
    rec["base_r2"] = str(r2)
    rec["base_onset"] = [[str(x) for x in p] for p in S_base]
    # structural check: on-set == (B x {0}) U {apex}
    want = sorted([tuple(list(p) + [F(0)]) for p in S_base] +
                  [tuple(list(h) + [t])])
    got = [tuple(F(x) for x in p) for p in rec["onset"]]
    ok(sorted(got) == want, name + ": ascent structure")
    return rec


def product_expected(S1, S2):
    return [list(a) + list(b) for a in S1 for b in S2]


def main():
    records = []
    Z3 = [[1, 0, 0], [0, 1, 0], [0, 0, 1]]
    FCC = [[1, 1, 0], [1, 0, 1], [0, 1, 1]]
    PYR = [[1, 0, 0], [0, 1, 0], [F(1, 2), F(1, 2), 1]]

    # ---------- rank-3 base witnesses (ach(3) = {2,3,4,5,6,8}) ----------
    B2 = verify_witness(
        "W3-2", Z3, (F(1, 2), 0, 0),
        [(0, 0, 0), (1, 0, 0)], F(1, 4), "base",
        "segment (Z^3 facet)", False)
    B3 = verify_witness(
        "W3-3", FCC, (F(5, 6), F(1, 6), F(1, 6)),
        [(0, 0, 0), (1, 1, 0), (1, 0, 1)], F(3, 4), "base",
        "triangle (FCC 2-face)", False)
    B4 = verify_witness(
        "W3-4", FCC, (F(1, 2), F(1, 2), F(1, 2)),
        [(0, 0, 0), (1, 1, 0), (1, 0, 1), (0, 1, 1)], F(3, 4), "base",
        "tetrahedron (FCC cell)", False)
    B5 = verify_witness(
        "W3-5", PYR, (F(1, 2), F(1, 2), F(1, 4)),
        [(0, 0, 0), (1, 0, 0), (0, 1, 0), (1, 1, 0),
         (F(1, 2), F(1, 2), 1)], F(9, 16), "base",
        "square pyramid (PYR cell)", False)
    B6 = verify_witness(
        "W3-6", FCC, (1, 0, 0),
        [(0, 0, 0), (2, 0, 0), (1, 1, 0), (1, -1, 0), (1, 0, 1),
         (1, 0, -1)], F(1), "base",
        "octahedron (FCC cell)", False)
    B8 = verify_witness(
        "W3-8", Z3, (F(1, 2), F(1, 2), F(1, 2)),
        [(x, y, z) for x in (0, 1) for y in (0, 1) for z in (0, 1)],
        F(3, 4), "base",
        "cube (Z^3 cell)", False)

    # ---------- rank-4 ascent witnesses ----------
    A43 = ascent_witness(
        "A4-3", Z3, (F(1, 2), 0, 0), [(0, 0, 0), (1, 0, 0)], F(1, 4),
        F(1, 4), "ascent 2+1 (cross-check)", False)
    A44 = ascent_witness(
        "A4-4", FCC, (F(5, 6), F(1, 6), F(1, 6)),
        [(0, 0, 0), (1, 1, 0), (1, 0, 1)], F(3, 4),
        F(1, 2), "ascent 3+1 (cross-check)", False)
    A45 = ascent_witness(
        "A4-5", FCC, (F(1, 2), F(1, 2), F(1, 2)),
        [(0, 0, 0), (1, 1, 0), (1, 0, 1), (0, 1, 1)], F(3, 4),
        F(1, 2), "ascent 4+1 (cross-check)", False)
    A46 = ascent_witness(
        "A4-6", PYR, (F(1, 2), F(1, 2), F(1, 4)),
        [(0, 0, 0), (1, 0, 0), (0, 1, 0), (1, 1, 0),
         (F(1, 2), F(1, 2), 1)], F(9, 16),
        F(3, 8), "ascent 5+1 (cross-check)", False)
    A47 = ascent_witness(
        "A4-7", FCC, (1, 0, 0),
        [(0, 0, 0), (2, 0, 0), (1, 1, 0), (1, -1, 0), (1, 0, 1),
         (1, 0, -1)], F(1),
        F(1, 2), "ascent 6+1: 7 in ach(4), closes first open value", True)
    A49 = ascent_witness(
        "A4-9", Z3, (F(1, 2), F(1, 2), F(1, 2)),
        [(x, y, z) for x in (0, 1) for y in (0, 1) for z in (0, 1)],
        F(3, 4),
        F(1, 2), "ascent 8+1 (cross-check vs product 3*3)", False)

    # ---------- rank-4 direct witnesses (bases for rank-5 ascents) ------
    # W4-7 is A4-7 itself (center (1,0,0,3/4), R2 = 25/16, 7 points).
    L7_basis = ascent_basis(FCC, (1, 0, 0), F(2))
    S7 = ascent_expected(
        [(0, 0, 0), (2, 0, 0), (1, 1, 0), (1, -1, 0), (1, 0, 1),
         (1, 0, -1)], (1, 0, 0), F(2))
    W47 = verify_witness(
        "W4-7", L7_basis, (1, 0, 0, F(3, 4)), S7, F(25, 16), "direct",
        "octahedron+apex cell (7 in ach(4))", True)
    PYR4_2 = [[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0],
              [F(1, 2), F(1, 2), F(1, 2), 2]]
    S49 = [(x, y, z, 0) for x in (0, 1) for y in (0, 1) for z in (0, 1)] + \
        [(F(1, 2), F(1, 2), F(1, 2), 2)]
    W49 = verify_witness(
        "W4-9", PYR4_2, (F(1, 2), F(1, 2), F(1, 2), F(13, 16)), S49,
        F(361, 256), "direct",
        "cube-pyramid cell: direct non-product 9 in ach(4)", True)
    PYRZ = [[1, 0, 0, 0], [0, 1, 0, 0], [F(1, 2), F(1, 2), 1, 0],
            [0, 0, 0, 1]]
    S410 = product_expected(
        [(0, 0, 0), (1, 0, 0), (0, 1, 0), (1, 1, 0),
         (F(1, 2), F(1, 2), 1)], [(0,), (1,)])
    W410 = verify_witness(
        "W4-10", PYRZ, (F(1, 2), F(1, 2), F(1, 4), F(1, 2)), S410,
        F(13, 16), "direct",
        "pyramid x segment cell (10 in ach(4), product 5*2)", False)
    FCCZ = [[1, 1, 0, 0], [1, 0, 1, 0], [0, 1, 1, 0], [0, 0, 0, 1]]
    S412 = product_expected(
        [(0, 0, 0), (2, 0, 0), (1, 1, 0), (1, -1, 0), (1, 0, 1),
         (1, 0, -1)], [(0,), (1,)])
    W412 = verify_witness(
        "W4-12", FCCZ, (1, 0, 0, F(1, 2)), S412, F(5, 4), "direct",
        "octahedron x segment cell (12 in ach(4), product 6*2)", False)
    Z4 = [[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]]
    S416 = [(a, b, c, d) for a in (0, 1) for b in (0, 1)
            for c in (0, 1) for d in (0, 1)]
    W416 = verify_witness(
        "W4-16", Z4, (F(1, 2), F(1, 2), F(1, 2), F(1, 2)), S416, F(1),
        "direct",
        "4-cube cell (16 in ach(4), RECT-POWERS)", False)

    # ---------- rank-5 ascent witnesses ----------
    A58 = ascent_witness(
        "A5-8", L7_basis, (1, 0, 0, F(3, 4)), S7, F(25, 16),
        F(5, 8), "ascent 7+1 (cross-check)", False)
    A510 = ascent_witness(
        "A5-10", PYR4_2, (F(1, 2), F(1, 2), F(1, 2), F(13, 16)), S49,
        F(361, 256),
        F(1, 2), "ascent 9+1 (cross-check)", False)
    A511 = ascent_witness(
        "A5-11", PYRZ, (F(1, 2), F(1, 2), F(1, 4), F(1, 2)), S410,
        F(13, 16),
        F(1, 4), "ascent 10+1: 11 in ach(5)", True)
    A513 = ascent_witness(
        "A5-13", FCCZ, (1, 0, 0, F(1, 2)), S412, F(5, 4),
        F(1, 2), "ascent 12+1: 13 in ach(5)", True)
    A517 = ascent_witness(
        "A5-17", Z4, (F(1, 2), F(1, 2), F(1, 2), F(1, 2)), S416, F(1),
        F(1, 2), "ascent 16+1: 17 in ach(5)", True)

    # ---------- rank-5 product bases for rank-6 ascents -----------------
    ZPYR4 = [[1, 0, 0, 0, 0], [0, 1, 0, 0, 0], [0, 0, 1, 0, 0],
             [0, 0, 0, 1, 0], [0, F(1, 2), F(1, 2), F(1, 2), 2]]
    S518 = product_expected([(0,), (1,)], S49)
    W518 = verify_witness(
        "W5-18", ZPYR4, (F(1, 2), F(1, 2), F(1, 2), F(1, 2), F(13, 16)),
        S518, F(425, 256), "direct",
        "segment x cube-pyramid (18 in ach(5), product 2*9)", False)
    ZPYRZ = [[1, 0, 0, 0, 0], [0, 1, 0, 0, 0], [0, 0, 1, 0, 0],
             [0, F(1, 2), F(1, 2), 1, 0], [0, 0, 0, 0, 1]]
    S520 = product_expected([(0,), (1,)], S410)
    W520 = verify_witness(
        "W5-20", ZPYRZ, (F(1, 2), F(1, 2), F(1, 2), F(1, 4), F(1, 2)),
        S520, F(17, 16), "direct",
        "segment x pyramid x segment (20 in ach(5), product 2*10)", False)
    Z5 = [[1 if i == j else 0 for j in range(5)] for i in range(5)]
    S532 = [(a, b, c, d, e) for a in (0, 1) for b in (0, 1)
            for c in (0, 1) for d in (0, 1) for e in (0, 1)]
    W532 = verify_witness(
        "W5-32", Z5, tuple(F(1, 2) for _ in range(5)), S532, F(5, 4),
        "direct",
        "5-cube cell (32 in ach(5), RECT-POWERS)", False)

    # ---------- rank-6 ascent witnesses ----------
    # base for 14: the A5-13 witness lattice (center h13, R2 9/4, 13 pts)
    h13 = (1, 0, 0, F(1, 2), 1)
    L13_basis = ascent_basis(FCCZ, (1, 0, 0, F(1, 2)), F(5, 2))
    S13 = ascent_expected(S412, (1, 0, 0, F(1, 2)), F(5, 2))
    A614 = ascent_witness(
        "A6-14", L13_basis, h13, S13, F(9, 4),
        F(1), "ascent 13+1: 14 in ach(6)", True)
    A619 = ascent_witness(
        "A6-19", ZPYR4, (F(1, 2), F(1, 2), F(1, 2), F(1, 2), F(13, 16)),
        S518, F(425, 256),
        F(1, 2), "ascent 18+1: 19 in ach(6)", True)
    A621 = ascent_witness(
        "A6-21", ZPYRZ, (F(1, 2), F(1, 2), F(1, 2), F(1, 4), F(1, 2)),
        S520, F(17, 16),
        F(1, 4), "ascent 20+1: 21 in ach(6)", True)
    A633 = ascent_witness(
        "A6-33", Z5, tuple(F(1, 2) for _ in range(5)), S532, F(5, 4),
        F(1, 2), "ascent 32+1: 33 in ach(6)", True)

    records = [B2, B3, B4, B5, B6, B8,
               A43, A44, A45, A46, A47, A49,
               W47, W49, W410, W412, W416,
               A58, A510, A511, A513, A517,
               W518, W520, W532,
               A614, A619, A621, A633]

    # ---------- summary ----------
    print()
    print("=== ASCENT-ACH summary ===")
    print("rank-3 bases verified: 2,3,4,5,6,8 (ach(3) frontier)")
    print("rank-4 ascent: 3,4,5,6,7,9  -> NEW: 7 in ach(4)")
    print("    rank-4 open values shrink {7,11,13,14,15} -> {11,13,14,15}")
    print("rank-4 direct: 7 (octahedron+apex cell), 9 (cube-pyramid cell,"
          " new direct route), 10, 12, 16")
    print("rank-5 ascent: 8,10,11,13,17 -> NEW: 11,13,17 in ach(5)")
    print("rank-6 ascent: 14,19,21,33   -> NEW: 14,19,21,33 in ach(6)")
    print("theorem ASCENT (SHIFT-APEX) hand-proved in item;"
          " all witness instances machine-verified here")

    log = {
        "kit": "ach-ascent-0755z-20261215",
        "theorem": "ASCENT (SHIFT-APEX): r in ach(n-1) => r+1 in ach(n)",
        "new_values": {
            "ach4": [7],
            "ach5": [11, 13, 17],
            "ach6": [14, 19, 21, 33],
        },
        "rank4_open_after": [11, 13, 14, 15],
        "witnesses": records,
        "checks": CHECKS[0],
        "failures": FAILS[0],
    }
    if not os.path.isdir(OUTDIR):
        os.makedirs(OUTDIR)
    with open(os.path.join(OUTDIR, "ascent-log.json"), "w") as f:
        json.dump(log, f, sort_keys=True, indent=1)
        f.write("\n")
    print()
    print("ASCENTACH_OK checks=%d failures=%d" % (CHECKS[0], FAILS[0]))
    return 0 if FAILS[0] == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
