#!/usr/bin/env python3
# Kit: parabola-ddim-moment-curve-s0-l3-wedge2d-shift-negativity-1915z-20261214
#
# WEDGE2D-SHIFT-NEGATIVITY: Proposition G-2D (the two-
# dimensional form of K2357's Proposition G), proved by
# hand, applied to ALL THREE published 2-D Gfun instances
# (K2349 / K2350 / K2352), with the wedge intersections
# re-derived and the wedge argmaxes pinned to the
# W-minimum (2,1).
#
# PROPOSITION G-2D (proved, hand proof; the kit machine-
# checks every premise and the finite conclusions):
#   Let g(v) = e+ - (v-c)^T M (v-c) with M symmetric
#   positive definite in k=2, and let
#       W = {x in Z^2 : x1 >= x2+1, x2 >= 1}
#   (the 2-D census wedge of the K2349/K2350/K2352 kits)
#   with the W-minimum m = (2,1) (the coordinatewise least
#   point of W).  Assume
#     (G1) every entry of M is nonnegative, and
#     (G2) the two W-minimum shifts
#          shift_i(m) = g(m+e_i) - g(m) = -2(M(m-c))_i - M_ii
#          are strictly negative.
#   Then argmax over the INFINITE wedge is EXACTLY {m}.
#   PROOF: identical to K2357's Proposition G with k=2:
#   every v in W satisfies v >= m coordinatewise; walking
#   from m to v, (G1) gives (M(u-c))_i >= (M(m-c))_i at
#   every intermediate u, so every step shift is
#   <= shift_i(m) < 0 by (G2).  QED.
#
# INSTANCE CHECKS (all three re-derived from (M, l, const),
# zero import, exact Fractions):
#
# K2344 window Gfun (K2349): M = [[3,2],[2,3]], l = (1,5),
#   const = 66; c = (-7/10, 13/10), alpha = 10,
#   e+ = 689/10, identity 100*g = 6890 - w^T M w with
#   w = (10b+7, 10e-13) (pinned gfe-log S1), |S| = 95
#   (pinned S4), wedge intersection 4 points (pinned S5).
#   NEW: vertex shifts -18/-12 (both negative), wedge
#   argmax = (2,1) with g = 50 (the wedge max was NOT in
#   the published record), and the 4-point wedge list.
#
# K2341 window Gfun (K2350): M = [[3,1],[1,1]], l = (5,4),
#   const = 55; c = (1/4, 7/4), alpha = 4, e+ = 473/8,
#   identity 16*g = 946 - w^T M w with w = (4b-1, 4e-7)
#   (pinned k41ge-log S1), |S| = 133 (S4), wedge 6 points
#   (S5), wedge max 52 (pinned S3 wedge_max).
#   NEW: vertex shifts -12/-3, wedge argmax = (2,1) with
#   g = 52 == the pinned wedge_max, and the 6-point list.
#
# K2340 window Gfun (K2352): M = [[1,3/2],[3/2,6]] (the
#   series' first half-integer form matrix), l = (0,6),
#   const = 66; c = (-6/5, 4/5), alpha = 5, e+ = 342/5,
#   identity 25*g = 1710 - w^T M w with w = (5b+6, 5d-4)
#   (pinned k40ge-log S1), |S| = 114 (S4), wedge 7 points
#   (S5), wedge max 56 (pinned S3 wedge_max).
#   NEW: vertex shifts -8/-18, wedge argmax = (2,1) with
#   g = 56 == the pinned wedge_max, and the 7-point list
#   byte-checked against the K2352 session-log list
#   ((2,1) 56, (3,1) 48, (4,1) 38, (5,1) 26, (6,1) 12,
#   (3,2) 27, (4,2) 14).
#
# Protocol: zero import from the published verifiers; the
# three published output JSONs (gfe-log, k41ge-log,
# k40ge-log) are sha256-pinned and provide the expected
# records.  Exact integer/Fraction arithmetic throughout
# (no floats anywhere).  Deterministic; run three times,
# byte-identical.  Final line WEDGE2DSHIFTNEG_OK.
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


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        h.update(f.read())
    return h.hexdigest()


def qform(M, x):
    tot = Fraction(0)
    for i in range(len(M)):
        for j in range(len(M)):
            tot += M[i][j] * x[i] * x[j]
    return tot


def solve(M, b):
    n = len(M)
    A = [[Fraction(M[i][j]) for j in range(n)] + [Fraction(b[i])]
         for i in range(n)]
    for col in range(n):
        piv = next(r for r in range(col, n) if A[r][col] != 0)
        A[col], A[piv] = A[piv], A[col]
        pv = A[col][col]
        A[col] = [v / pv for v in A[col]]
        for r in range(n):
            if r != col and A[r][col] != 0:
                f = A[r][col]
                A[r] = [a - f * c for a, c in zip(A[r], A[col])]
    return [A[i][n] for i in range(n)]


WMIN = (2, 1)


def in_wedge(v):
    """W = {x in Z^2 : x1 >= x2+1, x2 >= 1}."""
    return v[0] >= v[1] + 1 and v[1] >= 1


def instance(name, M, l, const, alpha, eplus, wfun, size_expect,
             wedge_n_expect, wedge_max_expect, pins):
    """Full Proposition G-2D check for one 2-D instance."""
    # center by exact elimination
    c = [v / 2 for v in solve(M, l)]
    check(c == pins['c'], name + " c == " + str(pins['c']))
    # e+ by two formulas
    e1 = const + qform(M, c)
    e2 = const + sum(Fraction(l[i]) * c[i] for i in range(2)) / 2
    check(e1 == eplus and e2 == eplus, name + " e+ two formulas")
    # (G1) entries nonnegative
    check(all(M[i][j] >= 0 for i in range(2) for j in range(2)),
          name + " (G1) entries nonnegative")
    # shift identity on a grid + vertex shifts
    def g(v):
        w = [v[i] - c[i] for i in range(2)]
        return eplus - qform(M, w)

    def shift(i, v):
        return -2 * sum(M[i][j] * (v[j] - c[j]) for j in range(2)) - M[i][i]

    ok = all(shift(i, [a, b]) == g([a + (1 if i == 0 else 0),
                                    b + (1 if i == 1 else 0)]) - g([a, b])
             for i in range(2)
             for a in range(-6, 7) for b in range(-6, 7))
    check(ok, name + " shift identity (grid)")
    shifts = [shift(0, list(WMIN)), shift(1, list(WMIN))]
    check(all(s < 0 for s in shifts), name + " (G2) vertex shifts negative")
    check(shifts == pins['vertex_shifts'],
          name + " vertex shifts == " + str(pins['vertex_shifts']))
    # published identity: alpha^2*g = alpha^2*e+ - w^T M w
    ok2 = all(qform(M, wfun([a, b])) == alpha * alpha * (eplus - g([a, b]))
              for a in range(-4, 5) for b in range(-4, 5))
    check(ok2, name + " published identity alpha^2*g = alpha^2*e+ - w^TMw (grid)")
    # complete superlevel enumeration in the proved ellipse ball
    # ||v - c||^2 <= e+ / lambda_min; use the pinned ball records:
    # enumerate a generous box and double-check with a larger one
    B = pins['ball']
    S = []
    for x in range(-B, B + 1):
        for y in range(-B, B + 1):
            if g([x, y]) >= 0:
                S.append((x, y))
    check(len(S) == size_expect,
          name + " |S| == %d (got %d)" % (size_expect, len(S)))
    # completeness: a strictly larger box adds nothing
    S2 = []
    for x in range(-B - 4, B + 5):
        for y in range(-B - 4, B + 5):
            if g([x, y]) >= 0:
                S2.append((x, y))
    check(len(S2) == size_expect, name + " larger box adds nothing")
    # wedge intersection
    SW = sorted(v for v in S if in_wedge(v))
    check(len(SW) == wedge_n_expect,
          name + " |S^W| == %d (got %d)" % (wedge_n_expect, len(SW)))
    # wedge argmax = W-minimum (Proposition G-2D conclusion)
    wmax = max(g(list(v)) for v in SW)
    check(wmax == g(list(WMIN)),
          name + " wedge argmax is the W-minimum (2,1)")
    check(wmax == wedge_max_expect,
          name + " wedge max == %s (got %s)" % (wedge_max_expect, wmax))
    check(WMIN in SW, name + " (2,1) in the wedge intersection")
    # all non-vertex wedge points strictly below
    check(all(g(list(v)) < wmax for v in SW if v != WMIN),
          name + " all non-vertex wedge points strictly below")
    # g values integral on the wedge intersection
    check(all(g(list(v)).denominator == 1 for v in SW),
          name + " wedge g values integral")
    rows = [[list(v), int(g(list(v)))] for v in SW]
    return rows, int(shifts[0]), int(shifts[1]), int(wmax)


def main():
    log = {}
    log['kit'] = ('parabola-ddim-moment-curve-s0-l3-'
                 'wedge2d-shift-negativity-1915z-20261214')
    PINS = {
        '../parabola-ddim-moment-curve-s0-l3-k2344-gfun-ellipsoid-1815z-20261214/output/gfe-log.json':
            '296f3206fb915cc7c6c1c4b5a1efae429472617baf9d94b14ad68a357debf1a8',
        '../parabola-ddim-moment-curve-s0-l3-k2341-gfun-ellipsoid-1815z-20261214/output/k41ge-log.json':
            'a3c2be2446e951124aed9db550e8b282b58ea113a7e5e40775c9fbff4164b5e0',
        '../parabola-ddim-moment-curve-s0-l3-k2340-gfun-ellipsoid-1815z-20261214/output/k40ge-log.json':
            'd19ab0ed1b3c88bedc01d23f7df792377b0ef1cca9ba646d141c8cf3152a6d1e',
    }
    for path, want in PINS.items():
        check(sha256_file(path) == want, "pin " + path.split('/')[-1])
    gfe = json.load(open('../parabola-ddim-moment-curve-s0-l3-k2344-gfun-ellipsoid-1815z-20261214/output/gfe-log.json'))
    k41 = json.load(open('../parabola-ddim-moment-curve-s0-l3-k2341-gfun-ellipsoid-1815z-20261214/output/k41ge-log.json'))
    k40 = json.load(open('../parabola-ddim-moment-curve-s0-l3-k2340-gfun-ellipsoid-1815z-20261214/output/k40ge-log.json'))
    check(gfe['S4']['size'] == 95 and gfe['S5']['wedge_points'] == 4,
          "gfe-log S4/S5 pinned (95/4)")
    check(k41['S4']['size'] == 133 and k41['S5']['wedge_points'] == 6
          and k41['S3']['wedge_max'] == 52,
          "k41ge-log S4/S5/S3 pinned (133/6/52)")
    check(k40['S4']['size'] == 114 and k40['S5']['wedge_points'] == 7
          and k40['S3']['wedge_max'] == 56,
          "k40ge-log S4/S5/S3 pinned (114/7/56)")

    # K2344 window Gfun (K2349)
    rows44, sb44, se44, wmax44 = instance(
        'K2344win', [[3, 2], [2, 3]], [1, 5], 66, 10, Fraction(689, 10),
        lambda v: [10 * v[0] + 7, 10 * v[1] - 13], 95, 4, 50,
        {'c': [Fraction(-7, 10), Fraction(13, 10)],
         'vertex_shifts': [Fraction(-18), Fraction(-12)], 'ball': 12})
    log['K2344win'] = {'vertex_shifts': [sb44, se44],
                       'wedge_max': wmax44, 'wedge_rows': rows44}
    # K2341 window Gfun (K2350)
    rows41, sb41, se41, wmax41 = instance(
        'K2341win', [[3, 1], [1, 1]], [5, 4], 55, 4, Fraction(473, 8),
        lambda v: [4 * v[0] - 1, 4 * v[1] - 7], 133, 6, 52,
        {'c': [Fraction(1, 4), Fraction(7, 4)],
         'vertex_shifts': [Fraction(-12), Fraction(-3)], 'ball': 14})
    log['K2341win'] = {'vertex_shifts': [sb41, se41],
                       'wedge_max': wmax41, 'wedge_rows': rows41}
    # K2340 window Gfun (K2352): half-integer M
    rows40, sb40, se40, wmax40 = instance(
        'K2340win', [[1, Fraction(3, 2)], [Fraction(3, 2), 6]], [0, 6], 66,
        5, Fraction(342, 5),
        lambda v: [5 * v[0] + 6, 5 * v[1] - 4], 114, 7, 56,
        {'c': [Fraction(-6, 5), Fraction(4, 5)],
         'vertex_shifts': [Fraction(-8), Fraction(-18)], 'ball': 13})
    log['K2340win'] = {'vertex_shifts': [sb40, se40],
                       'wedge_max': wmax40, 'wedge_rows': rows40}
    # K2352 session-log 7-point list tie-in
    expect40 = [[2, 1, 56], [3, 1, 48], [3, 2, 27], [4, 1, 38],
                [4, 2, 14], [5, 1, 26], [6, 1, 12]]
    got40 = [[r[0][0], r[0][1], r[1]] for r in rows40]
    check(got40 == expect40,
          "K2340win wedge list byte-equal to the K2352 session-log list")
    log['checks'] = CHECKS
    log['failures'] = FAILURES
    with open('output/w2sn-log.json', 'w') as f:
        json.dump(log, f, indent=1, sort_keys=True)
    print("WEDGE2DSHIFTNEG_OK checks=%d failures=%d" % (CHECKS, FAILURES))


if __name__ == '__main__':
    main()
