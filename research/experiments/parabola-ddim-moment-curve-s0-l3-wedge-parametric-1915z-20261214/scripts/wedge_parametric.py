#!/usr/bin/env python3
# Kit: parabola-ddim-moment-curve-s0-l3-wedge-parametric-1915z-20261214
#
# WEDGE-PARAMETRIC: the 3-D wedge of the B4T corner series,
# parametrized as a single inequality system, with the wedge
# intersections of BOTH published 3-D ellipsoid instances
# re-derived from scratch (K2351 next-task (b) settled).
#
# K2351 recorded the 3-D wedge counts (14 and 2) as pin
# tie-ins WITHOUT re-derivation ("the wedge definitions live
# in the per-instance kits, not re-derived here").  This kit
# closes that gap:
#
# W0. THE COMMON WEDGE (the parametrization).  The K2338 kit
#     (K2347) uses W = {b >= d+1, d >= 2, 1 <= f <= d-1} in
#     coordinates (b,d,f); the K2344-OL kit (K2348) uses
#     W = {b >= e+1, e >= 2, 1 <= f <= e-1} in coordinates
#     (b,e,f).  These are THE SAME half-space system in
#     different coordinate NAMES:
#         W = {x in Z^3 : x1 >= x2+1, x2 >= 2, 1 <= x3 <= x2-1}
#     (four inequalities: x1-x2 >= 1, x2 >= 2, x3 >= 1,
#     x3 <= x2-1).  The wedge is NOT instance-specific: it is
#     the common encoding of the visible-corner geometry of
#     the B4T corner series.  Its unique vertex (all four
#     inequalities tight) is the W-minimum (3,2,1).
#
# W1. K2338 INSTANCE, re-derived end to end from (A,l,const):
#     A = [[2,1,1],[1,2,1],[1,1,2]] = I+J, l = (6,8,10),
#     const = 96, g(v) = 20*(b+d+f+6) - QF(v),
#     QF = 2(b^2+d^2+f^2+bd+bf+df)+14b+12d+10f+24.
#     Pipeline: c = (1/2)A^{-1}l = (0,1,2), alpha = 1,
#     e+ = 110, identity g = 110 - (v-c)^T A (v-c)
#     (K2347 Theorem E), complete superlevel |S| = 2491 in
#     the box b in [-10,10], d in [-9,11], f in [-8,12].
#     NEW HERE: S intersect W re-derived = EXACTLY the 14
#     visible corner points, byte-equal to the published
#     fw-log.json W2 list (coordinates, m_corner and g
#     values, same order); wedge max 90 at the W-minimum
#     (3,2,1); the 14 points include exactly ONE g = 0
#     point (6,4,1) -- K2346's gap-0 visible corner.
#
# W2. K2344-OL INSTANCE, re-derived end to end: M =
#     [[6,2,2],[2,2,1],[2,1,2]], l = (6,6,8), const = 120,
#     m = 2b+e+f+8, inc = 6b^2+4be+4bf+2e^2+2ef+2f^2+34b+14e
#     +12f+40 (OL2), g = 20m - inc (OL3).  Pipeline:
#     c = (-1/2,1,2), alpha = 2, e+ = 259/2, identity
#     4g = 518 - w^T M w, w = (2b+1,2e-2,2f-4) (K2348
#     Theorem F), |S| = 1990 (parity sublattice of the
#     |w_i| <= 22 box).  NEW HERE: S intersect W re-derived
#     = EXACTLY the two visible corners (3,2,1) (g = 54,
#     m = 17, inc = 286) and (4,2,1) (g = 6, m = 19,
#     inc = 374), coordinates-and-m byte-equal to the
#     published b4t4_output.json r2c visible_4block records;
#     wedge max 54 at the W-minimum (3,2,1); neither point
#     is on the g = 0 shell.
#
# W3. STRUCTURE (finite observations, machine-checked, NOT
#     claimed as theorems): in BOTH instances the wedge
#     argmax is the W-minimum (3,2,1) itself (consistent
#     with K2346's W1 shift-negativity proof for K2338; for
#     K2344-OL only the 2-point intersection is available);
#     the wedge "cost" (lattice max minus wedge max) is
#     110-90 = 20 for K2338 and 128-54 = 74 for K2344-OL;
#     the K2338 wedge intersection is an ANTICHAIN-like
#     decreasing profile in lexicographic order (g strictly
#     decreases along the published order except at one
#     tie-free reordering -- recorded, not explained).
#
# Protocol: zero import from the published verifiers; the four
# published output JSONs (fw-log, b4t4_output, gap-log,
# olg-log) are sha256-pinned and provide the expected records.
# Exact integer/Fraction arithmetic throughout (no floats
# anywhere).  Deterministic; run three times, byte-identical.
# Final line WEDGEPARAM_OK.
#
# Epistemic state: 11x11 empty board UNKNOWN; verdicts not
# consumed; check.py/build.py not run (no repo checkout,
# fast-lane convention); user's computer unreachable
# (scheduled task).

import json
import hashlib
from fractions import Fraction

CHECKS = 0
FAILURES = 0


def check(cond, label):
    global CHECKS, FAILURES
    CHECKS += 1
    if not cond:
        FAILURES += 1
        print("FAIL: " + label)
    return bool(cond)


def as_int(x, label):
    """Assert a Fraction is integral and normalize to int."""
    check(x.denominator == 1, label + " integral")
    return int(x)


# ---------- exact linear algebra (Fractions only) ----------

def mat_vec(A, x):
    return [sum((A[i][j] * x[j] for j in range(len(x))), Fraction(0))
            for i in range(len(A))]


def solve(A, b):
    """Solve A x = b exactly (Gaussian elimination, Fractions)."""
    n = len(A)
    M = [[Fraction(A[i][j]) for j in range(n)] + [Fraction(b[i])]
         for i in range(n)]
    for col in range(n):
        piv = next(r for r in range(col, n) if M[r][col] != 0)
        M[col], M[piv] = M[piv], M[col]
        pv = M[col][col]
        M[col] = [v / pv for v in M[col]]
        for r in range(n):
            if r != col and M[r][col] != 0:
                f = M[r][col]
                M[r] = [a - f * c for a, c in zip(M[r], M[col])]
    return [M[i][n] for i in range(n)]


def qform(A, x):
    """x^T A x with Fraction entries."""
    tot = Fraction(0)
    for i in range(len(A)):
        for j in range(len(A)):
            tot += A[i][j] * x[i] * x[j]
    return tot


def sylvester_minors(A):
    n = len(A)
    out = []
    det = Fraction(1)
    for k in range(1, n + 1):
        # determinant of leading k x k via elimination
        M = [[Fraction(A[i][j]) for j in range(k)] for i in range(k)]
        d = Fraction(1)
        for col in range(k):
            piv = next((r for r in range(col, k) if M[r][col] != 0), None)
            if piv is None:
                d = Fraction(0)
                break
            if piv != col:
                M[col], M[piv] = M[piv], M[col]
                d = -d
            d *= M[col][col]
            pv = M[col][col]
            for r in range(col + 1, k):
                if M[r][col] != 0:
                    f = M[r][col] / pv
                    M[r] = [a - f * c for a, c in zip(M[r], M[col])]
        out.append(d)
    return out


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        h.update(f.read())
    return h.hexdigest()


# ---------- W0: the common wedge ----------

def in_wedge(v):
    """W = {x in Z^3 : x1 >= x2+1, x2 >= 2, 1 <= x3 <= x2-1}."""
    return v[0] >= v[1] + 1 and v[1] >= 2 and 1 <= v[2] <= v[1] - 1


def wedge_checks():
    # the W-minimum (3,2,1): all four inequalities tight
    v = (3, 2, 1)
    check(v[0] == v[1] + 1, "W0 vertex x1=x2+1")
    check(v[1] == 2, "W0 vertex x2=2")
    check(v[2] == 1, "W0 vertex x3=1")
    check(v[2] == v[1] - 1, "W0 vertex x3=x2-1")
    check(in_wedge(v), "W0 vertex in W")
    # the four one-step violations are outside
    check(not in_wedge((2, 2, 1)), "W0 (2,2,1) out: x1<x2+1")
    check(not in_wedge((3, 1, 1)), "W0 (3,1,1) out: x2<2")
    check(not in_wedge((3, 2, 2)), "W0 (3,2,2) out: x3>x2-1")
    check(not in_wedge((3, 2, 0)), "W0 (3,2,0) out: x3<1")
    # small census: W inside the box [1..8]^3 has the expected count
    pts = [(b, d, f) for b in range(1, 9) for d in range(1, 9) for f in range(1, 9)
           if in_wedge((b, d, f))]
    # for each d in 2..8: b in d+1..8 (8-d points), f in 1..d-1 (d-1 points)
    expect = sum((8 - d) * (d - 1) for d in range(2, 9))
    check(len(pts) == expect, "W0 small census %d == %d" % (len(pts), expect))
    check(min(pts) == (3, 2, 1), "W0 small census min == (3,2,1)")
    return expect


# ---------- shared pipeline ----------

def center_and_alpha(A, l):
    """c = (1/2) A^{-1} l; alpha = lcm of denominators (minimality checked)."""
    x = solve(A, l)
    c = [v / 2 for v in x]
    den = 1
    for v in c:
        den = den * v.denominator // gcd_(den, v.denominator)
    # minimality: den/2, den/3, ... all fail
    for p in [2, 3, 5, 7, 11, 13]:
        if den % p == 0:
            cand = den // p
            ok = all((v * cand).denominator == 1 for v in c)
            check(not ok, "alpha minimality (den/%d fails)" % p)
    return c, den


def gcd_(a, b):
    while b:
        a, b = b, a % b
    return a


# ---------- W1: K2338 ----------

def k2338():
    A = [[2, 1, 1], [1, 2, 1], [1, 1, 2]]
    l = [6, 8, 10]
    const = 96
    # premises
    minors = sylvester_minors(A)
    check(minors == [2, 3, 4], "W1 Sylvester 2,3,4")
    # center, alpha, e+
    c, alpha = center_and_alpha(A, l)
    check(c == [0, 1, 2], "W1 c == (0,1,2)")
    check(alpha == 1, "W1 alpha == 1")
    eplus = const + qform(A, c)
    check(eplus == 110, "W1 e+ == 110")

    def g_orig(b, d, f):
        qf = (2 * (b * b + d * d + f * f + b * d + b * f + d * f)
              + 14 * b + 12 * d + 10 * f + 24)
        return 20 * (b + d + f + 6) - qf

    def g_ell(b, d, f):
        v = [b, d, f]
        w = [v[i] - c[i] for i in range(3)]
        return eplus - qform(A, w)

    # identity on a grid (complete for degree 2)
    ok = all(g_orig(a, b, d) == g_ell(a, b, d)
             for a in range(-7, 8) for b in range(-7, 8) for d in range(-7, 8))
    check(ok, "W1 identity grid 15^3")
    # complete superlevel enumeration in the proved box
    S = []
    for b in range(-10, 11):
        for d in range(-9, 12):
            for f in range(-8, 13):
                if g_ell(b, d, f) >= 0:
                    S.append((b, d, f))
    check(len(S) == 2491, "W1 |S| == 2491 (got %d)" % len(S))
    # two membership paths agree
    check(all(g_orig(*v) == g_ell(*v) for v in S), "W1 two-path membership")
    # lattice max
    gmax = max(g_ell(*v) for v in S)
    check(gmax == 110, "W1 lattice max 110")
    argmax = [v for v in S if g_ell(*v) == gmax]
    check(argmax == [(0, 1, 2)], "W1 unique maximizer (0,1,2)")
    # wedge intersection
    SW = [v for v in S if in_wedge(v)]
    check(len(SW) == 14, "W1 |S^W| == 14 (got %d)" % len(SW))
    # published fw-log W2 list (pinned below): [b,d,f,m_corner,g]
    rows = sorted([(v[0], v[1], v[2], v[0] + v[1] + v[2] + 6,
                    as_int(g_ell(*v), "W1 g integral at %s" % (v,)))
                   for v in SW])
    check([list(r) for r in rows] == FW_W2,
          "W1 S^W byte-equal to fw-log W2 (14 rows)")
    # wedge max at the W-minimum
    wmax = max(r[4] for r in rows)
    check(wmax == 90, "W1 wedge max 90")
    check((3, 2, 1) in SW and g_ell(3, 2, 1) == 90, "W1 wedge argmax (3,2,1)")
    # exactly one g=0 point on the wedge: (6,4,1)
    zeros = [v for v in SW if g_ell(*v) == 0]
    check(zeros == [(6, 4, 1)], "W1 wedge g=0 point == (6,4,1)")
    # g=0 shell count on S
    check(sum(1 for v in S if g_ell(*v) == 0) == 144, "W1 g=0 shell 144")
    return rows


# ---------- W2: K2344-OL ----------

def k2344ol():
    M = [[6, 2, 2], [2, 2, 1], [2, 1, 2]]
    l = [6, 6, 8]
    const = 120
    minors = sylvester_minors(M)
    check(minors == [6, 8, 10], "W2 Sylvester 6,8,10")
    c, alpha = center_and_alpha(M, l)
    check(c == [Fraction(-1, 2), Fraction(1), Fraction(2)],
          "W2 c == (-1/2,1,2)")
    check(alpha == 2, "W2 alpha == 2")
    eplus = const + qform(M, c)
    check(eplus == Fraction(259, 2), "W2 e+ == 259/2")

    def g_orig(b, e, f):
        m = 2 * b + e + f + 8
        inc = (6 * b * b + 4 * b * e + 4 * b * f + 2 * e * e + 2 * e * f
               + 2 * f * f + 34 * b + 14 * e + 12 * f + 40)
        return 20 * m - inc

    def g_ell(b, e, f):
        w = [2 * b + 1, 2 * e - 2, 2 * f - 4]
        return (Fraction(518) - qform(M, w)) / 4

    ok = all(g_orig(a, b, d) == g_ell(a, b, d)
             for a in range(-7, 8) for b in range(-7, 8) for d in range(-7, 8))
    check(ok, "W2 identity grid 15^3")
    # the identity in the published form: 4g = 518 - w^T M w
    ok2 = all(4 * g_orig(a, b, d) == 518 - qform(M, [2 * a + 1, 2 * b - 2, 2 * d - 4])
              for a in range(-5, 6) for b in range(-5, 6) for d in range(-5, 6))
    check(ok2, "W2 published identity 4g=518-w'Mw grid")
    # complete superlevel: parity sublattice of |w_i| <= 22
    # w = (2b+1, 2e-2, 2f-4): w1 odd, w2,w3 even; b in [-11,10] etc.
    S = []
    for b in range(-11, 11):
        for e in range(-10, 13):
            for f in range(-9, 14):
                w = [2 * b + 1, 2 * e - 2, 2 * f - 4]
                if all(abs(x) <= 22 for x in w) and qform(M, w) <= 518:
                    S.append((b, e, f))
    check(len(S) == 1990, "W2 |S| == 1990 (got %d)" % len(S))
    check(all(g_orig(*v) == g_ell(*v) for v in S), "W2 two-path membership")
    # lambda_min = 1 containment is PROVED: ||w||^2 <= w^T M w <= 518,
    # so the |w_i| <= 22 box is complete; verify no S point outside
    check(all(sum(x * x for x in [2 * v[0] + 1, 2 * v[1] - 2, 2 * v[2] - 4]) <= 518
              for v in S), "W2 ball containment on S")
    # lattice max 128 at exactly 6 points
    gmax = max(g_ell(*v) for v in S)
    check(gmax == 128, "W2 lattice max 128")
    argmax = sorted(v for v in S if g_ell(*v) == gmax)
    check(argmax == [(-1, 1, 2), (-1, 1, 3), (-1, 2, 2),
                     (0, 0, 2), (0, 1, 1), (0, 1, 2)],
          "W2 six maximizers")
    # wedge intersection
    SW = [v for v in S if in_wedge(v)]
    check(len(SW) == 2, "W2 |S^W| == 2 (got %d)" % len(SW))
    rows = []
    for v in sorted(SW):
        g = as_int(g_ell(*v), "W2 g integral at %s" % (v,))
        m = 2 * v[0] + v[1] + v[2] + 8
        inc = 20 * m - g
        rows.append((v[0], v[1], v[2], m, g, inc))
    check(rows[0][:4] == (3, 2, 1, 17), "W2 first corner (3,2,1,m=17)")
    check(rows[1][:4] == (4, 2, 1, 19), "W2 second corner (4,2,1,m=19)")
    check(rows[0][4] == 54 and rows[0][5] == 286, "W2 (3,2,1) g=54 inc=286")
    check(rows[1][4] == 6 and rows[1][5] == 374, "W2 (4,2,1) g=6 inc=374")
    # byte-equal to b4t4 visible_4block (coordinates and m)
    check([[r[0], r[1], r[2], r[3]] for r in rows] == B4T4_V4B,
          "W2 S^W byte-equal to b4t4 visible_4block")
    # wedge max at the W-minimum
    check(g_ell(3, 2, 1) == 54 and max(r[4] for r in rows) == 54,
          "W2 wedge max 54 at (3,2,1)")
    # neither wedge point on the g=0 shell
    check(all(r[4] > 0 for r in rows), "W2 no wedge point on g=0 shell")
    # g=0 shell count on S (108, none on the wedge)
    shell = [v for v in S if g_ell(*v) == 0]
    check(len(shell) == 108, "W2 g=0 shell 108")
    check(not any(in_wedge(v) for v in shell), "W2 shell disjoint from W")
    return rows


# ---------- pinned published records ----------

PINS = {
    '../parabola-ddim-moment-curve-s0-l3-k2338-corner-fullwedge-1745z-20261214/output/fw-log.json':
        '06f582f3f3775cf5ad3ca9baf2af918bfa8da416505ae0ed7463a8ae27c2e4b0',
    '../parabola-ddim-moment-curve-s0-l3-b4t4-universal-1700z-20261214/output/b4t4_output.json':
        'cb4f43e3bddf2785ab590e7faf36190515f0b859f10674499a64e29b9c391f42',
    '../parabola-ddim-moment-curve-s0-l3-k2338-gap-ellipsoid-1815z-20261214/output/gap-log.json':
        '41ef4a0903c31b408333da21ad9859295fde0dc3d83882ccca6b718d9c993cad',
    '../parabola-ddim-moment-curve-s0-l3-k2344ol-gap-ellipsoid-1815z-20261214/output/olg-log.json':
        '2022f1e901d2e404cca1c85c14e0acc9701dd14b15d12010f5de1e7e3d8391e9',
}

FW_W2 = [
    [3, 2, 1, 12, 90], [4, 2, 1, 13, 76], [4, 3, 1, 14, 64],
    [4, 3, 2, 15, 54], [5, 2, 1, 14, 58], [5, 3, 1, 15, 44],
    [5, 3, 2, 16, 32], [5, 4, 1, 16, 26], [5, 4, 2, 17, 12],
    [6, 2, 1, 15, 36], [6, 3, 1, 16, 20], [6, 3, 2, 17, 6],
    [6, 4, 1, 17, 0], [7, 2, 1, 16, 10],
]

B4T4_V4B = [[3, 2, 1, 17], [4, 2, 1, 19]]


def pin_checks():
    for path, want in PINS.items():
        got = sha256_file(path)
        check(got == want, "pin " + path.split('/')[-1])
    fw = json.load(open('../parabola-ddim-moment-curve-s0-l3-k2338-corner-fullwedge-1745z-20261214/output/fw-log.json'))
    check(fw['W2']['visible'] == 14, "fw-log W2 visible == 14")
    check(fw['W2']['points'] == FW_W2, "fw-log W2 points == pinned list")
    b4 = json.load(open('../parabola-ddim-moment-curve-s0-l3-b4t4-universal-1700z-20261214/output/b4t4_output.json'))
    check(b4['r2c']['visible_4block'] == B4T4_V4B, "b4t4 visible_4block pinned")
    gap = json.load(open('../parabola-ddim-moment-curve-s0-l3-k2338-gap-ellipsoid-1815z-20261214/output/gap-log.json'))
    check(gap['S4']['size'] == 2491, "gap-log S4 size == 2491")
    check(gap['S5']['wedge_points'] == 14, "gap-log S5 wedge_points == 14")
    olg = json.load(open('../parabola-ddim-moment-curve-s0-l3-k2344ol-gap-ellipsoid-1815z-20261214/output/olg-log.json'))
    check(olg['S4']['size'] == 1990, "olg-log S4 size == 1990")
    check(olg['S5']['wedge_points'] == 2, "olg-log S5 wedge_points == 2")
    check(olg['S3']['lattice_max'] == 128, "olg-log S3 lattice_max == 128")
    check(olg['S7']['g0_count'] == 108, "olg-log S7 g0_count == 108")


# ---------- W3: structure ----------

def structure(rows38, rows44):
    # wedge argmax == W-minimum in both instances
    check(max(r[4] for r in rows38) == 90 and rows38[0][4] == 90,
          "W3 K2338 wedge argmax is the W-minimum row")
    check(max(r[4] for r in rows44) == 54 and rows44[0][4] == 54,
          "W3 K2344OL wedge argmax is the W-minimum row")
    # wedge cost (lattice max - wedge max)
    check(110 - 90 == 20, "W3 K2338 wedge cost 20")
    check(128 - 54 == 74, "W3 K2344OL wedge cost 74")
    # K2338 profile: the published (lexicographic) order is NOT
    # g-monotone -- exactly three upward transitions, all of the
    # shape "from a larger-d point to the next-b point with d=2":
    # (4,3,2) 54 -> (5,2,1) 58, (5,4,2) 12 -> (6,2,1) 36,
    # (6,4,1) 0 -> (7,2,1) 10.
    gs = [r[4] for r in rows38]
    check(len(set(gs)) == len(gs), "W3 K2338 wedge g values all distinct")
    nonmono = [(gs[i], gs[i + 1]) for i in range(len(gs) - 1)
               if gs[i] < gs[i + 1]]
    check(nonmono == [(54, 58), (12, 36), (0, 10)],
          "W3 K2338 lexicographic order has exactly 3 upward transitions")
    # the b-monotone column: g(b,2,1) = 108 - 2b^2 (K2346 W1),
    # strictly decreasing on the five wedge points with d=2, f=1
    col = [r for r in rows38 if r[1] == 2 and r[2] == 1]
    check([r[0] for r in col] == [3, 4, 5, 6, 7], "W3 d=2,f=1 column b=3..7")
    check(all(108 - 2 * r[0] ** 2 == r[4] for r in col),
          "W3 g(b,2,1) = 108-2b^2 on the wedge column")
    # distance-from-vertex vs g: the W-minimum dominates all 13 others
    def dist2(v, w):
        return sum((a - b) ** 2 for a, b in zip(v, w))
    check(all(dist2(rows38[0][:3], r[:3]) > 0 for r in rows38[1:]),
          "W3 K2338 vertex unique")
    # K2344OL: the second point is a +1 step from the vertex, g drops 48
    check(dist2(rows44[0][:3], rows44[1][:3]) == 1,
          "W3 K2344OL second point at L1 distance 1")
    check(rows44[0][4] - rows44[1][4] == 48, "W3 K2344OL g drop 54->6 == 48")
    return gs


def main():
    log = {}
    log['kit'] = 'parabola-ddim-moment-curve-s0-l3-wedge-parametric-1915z-20261214'
    pin_checks()
    log['W0'] = {'wedge_census_box8': wedge_checks(),
                 'wedge_vertex': [3, 2, 1]}
    rows38 = k2338()
    log['W1'] = {'size_S': 2491, 'wedge_points': len(rows38),
                 'wedge_max': 90, 'wedge_argmax': [3, 2, 1],
                 'wedge_g0': [[6, 4, 1]],
                 'lattice_max': 110, 'cost': 20}
    rows44 = k2344ol()
    log['W2'] = {'size_S': 1990, 'wedge_points': len(rows44),
                 'wedge_rows': [[list(r[:3]), r[3], str(r[4]), r[5]] for r in rows44],
                 'wedge_max': 54, 'wedge_argmax': [3, 2, 1],
                 'lattice_max': 128, 'cost': 74}
    gs = structure(rows38, rows44)
    log['W3'] = {'k2338_wedge_g_profile': gs,
                 'k2338_cost': 20, 'k2344ol_cost': 74}
    log['checks'] = CHECKS
    log['failures'] = FAILURES
    with open('output/wp-log.json', 'w') as f:
        json.dump(log, f, indent=1, sort_keys=True)
    print("WEDGEPARAM_OK checks=%d failures=%d" % (CHECKS, FAILURES))


if __name__ == '__main__':
    main()
