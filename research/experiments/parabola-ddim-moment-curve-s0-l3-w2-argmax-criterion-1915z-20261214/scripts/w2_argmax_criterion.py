#!/usr/bin/env python3
# Kit: parabola-ddim-moment-curve-s0-l3-w2-argmax-criterion-1915z-20261214
#
# W2-ARGMAX-CRITERION: the general theory of the census-
# wedge argmax, unifying K2357 (Proposition G), K2358
# (G-2D) and K2359 (Lemma R + failure modes FM1-FM5).
#
# THEOREM W2 (2-D; hand proof, machine-checked on eight
# instances).  Let g(v) = e+ - (v-c)^T A (v-c) with A
# symmetric positive definite (ANY entry signs), W =
# {x in Z^2 : x1 >= x2+1, x2 >= 1}, m = (2,1), and
#     s := -A(m-c).
# Every v in W is m + t with t in the cone
#     C = {t in Z^2 : t1 >= t2 >= 0}
# (t2 = v2-1 >= 0; t1 = v1-2 >= v2-1 = t2), and
#     g(m+t) - g(m) = 2 t^T s - t^T A t.
#
# (W2a) EXACT EQUIVALENCE: argmax over the infinite wedge
#   is exactly {m}  iff  2 t^T s < t^T A t for every
#   nonzero t in C; more precisely
#   g* - g(m) = max(0, max over nonzero t in C of
#   2 t^T s - t^T A t), and the argmax set is
#   {m} u {m+t : t attains the max} when the max is 0.
#
# (W2b) FINITE REDUCTION: 2 t^T s - t^T A t >= 0 forces
#   lambda_min |t|^2 <= t^T A t <= 2 t^T s <= 2|s||t|,
#   so |t| <= 2|s|/lambda_min; with the rational bound
#   lambda_min >= det/tr (2x2 PD) it suffices to check
#   the integer t in C with |t|^2 <= Rw2 =
#   4|s|^2 tr^2 / det^2.  FINITE, exactly computable.
#
# PROPOSITION H (sufficient condition, hand proof; needs
# NEITHER (G1) NOR (G2)): if s1 <= 0 and s1+s2 <= 0 then
# argmax = {m}.  PROOF: t = (t1-t2)(1,0) + t2(1,1), so
# t^T s = (t1-t2) s1 + t2 (s1+s2) <= 0, and
# g(m+t)-g(m) = 2t^T s - t^T A t < 0 for t != 0 (PD).
# QED.  H is INCOMPARABLE with (G1)+(G2): FM4 satisfies
# (G1) but not H, FM2 satisfies H but not (G1); ALL
# THREE published 2-D instances satisfy BOTH.
#
# WITNESS HIERARCHY (failure certificates, all machine-
# checked): failure iff some nonzero t in C has
# 2t^T s > t^T A t; the minimal witnesses are
#   t = (1,0): 2 s1 > A11  <=> shift_1(m) > 0
#               (K2359's Lemma R; FM1),
#   t = (1,1): 2(s1+s2) > A11+2A12+A22
#               (the diagonal step; FM3: 28/5 > 4,
#                FM5: 33/5 > 6),
#   and FM4 has NO integer witness: the continuous
#   diagonal-ray maximum (s1+s2)^2/((1,1)^T A (1,1)) =
#   225/32 > 0 sits at the NON-INTEGER point
#   m + (15/32)(1,1), while every integer k(1,1) has
#   gain 30k - 32k^2 < 0 -- an exact integrality gap.
#
# 3-D EXTENSION (hand proof; premises machine-checked on
# the two published 3-D instances): for W3 = {x :
# x1 >= x2+1, x2 >= 2, 1 <= x3 <= x2-1}, m = (3,2,1),
# every v in W3 is m+t with t in the cone C3 =
# {t in Z^3 : t1 >= t2 >= t3 >= 0}, and
# t = (t1-t2)(1,0,0) + (t2-t3)(1,1,0) + t3(1,1,1).
# PROPOSITION H3: s1 <= 0, s1+s2 <= 0, s1+s2+s3 <= 0
# together imply argmax over W3 = {m}.  Both published
# 3-D instances satisfy H3 (K2338: s = (-6,-4,-2);
# K2344-OL: s = (-21,-8,-6)), so their wedge argmaxes are
# re-pinned WITHOUT Proposition G's premises; the pinned
# wsn-log records (wedge max 90 / 54 at m=(3,2,1)) agree.
#
# INSTANCE ROSTER (eight 2-D + two 3-D, all re-derived,
# zero import, exact Fractions):
#   published 2-D: K2344win / K2341win / K2340win
#     (K2349/K2350/K2352 kits; wedge maxima 50/52/56
#     pinned in w2sn-log);
#   constructed 2-D: FM1 / FM2 / FM3 / FM4 / FM5
#     (K2359; argmax records pinned in pgfm-log);
#   published 3-D: K2338 / K2344-OL (K2357; wedge maxima
#     90/54 pinned in wsn-log).
#
# Protocol: zero import from the published verifiers; the
# three published output JSONs (w2sn-log, pgfm-log,
# wsn-log) are sha256-pinned and provide the expected
# records.  Exact integer/Fraction arithmetic throughout.
# Deterministic; run three times, byte-identical.  Final
# line W2ARGMAXCRITERION_OK.
#
# Epistemic state: 11x11 empty board UNKNOWN; verdicts not
# consumed; check.py/build.py not run (no repo checkout,
# fast-lane convention); user's computer unreachable
# (scheduled task).

import json
import hashlib
from fractions import Fraction
from math import isqrt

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


def jz(v):
    f = Fraction(v)
    if f.denominator == 1:
        return f.numerator
    return str(f.numerator) + "/" + str(f.denominator)


def fl(x):
    return x.numerator // x.denominator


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


W2MIN = (2, 1)


def in_wedge2(v):
    return v[0] >= v[1] + 1 and v[1] >= 1


def in_wedge3(v):
    return (v[0] >= v[1] + 1 and v[1] >= 2 and
            1 <= v[2] <= v[1] - 1)


def instance2d(name, M, l, const, pins, expect):
    """Full W2 analysis of one 2-D instance."""
    M = [[Fraction(M[i][j]) for j in range(2)] for i in range(2)]
    l = [Fraction(v) for v in l]
    const = Fraction(const)
    check(M[0][0] > 0 and
          M[0][0] * M[1][1] - M[0][1] * M[1][0] > 0,
          name + " M positive definite")
    c = [v / 2 for v in solve(M, l)]
    check(c == pins['c'], name + " c == " + str(pins['c']))
    eplus = const + qform(M, c)
    check(eplus == pins['eplus'],
          name + " e+ == " + str(pins['eplus']))

    def g(v):
        return eplus - qform(M, [v[i] - c[i] for i in range(2)])

    m = list(W2MIN)
    s = [-sum(M[i][j] * (m[j] - c[j]) for j in range(2))
         for i in range(2)]
    # shift identity: shift_i(m) = 2 s_i - M_ii
    shifts = [2 * s[i] - M[i][i] for i in range(2)]
    ok = all(shifts[i] == g([m[0] + (1 if i == 0 else 0),
                             m[1] + (1 if i == 1 else 0)]) - g(m)
             for i in range(2))
    check(ok, name + " shift_i(m) = 2 s_i - M_ii")
    # W2a identity on a cone grid: g(m+t)-g(m) = 2 t^T s - t^T M t
    ok = all(g([m[0] + t1, m[1] + t2]) - g(m) ==
             2 * (t1 * s[0] + t2 * s[1]) -
             qform(M, [t1, t2])
             for t1 in range(0, 7) for t2 in range(0, t1 + 1)
             if in_wedge2([m[0] + t1, m[1] + t2]))
    check(ok, name + " W2a identity g(m+t)-g(m) = 2ts - tMt (grid)")
    # Proposition H
    h_holds = s[0] <= 0 and s[0] + s[1] <= 0
    check(h_holds == expect['H'], name + " Proposition H verdict")
    # (W2b) finite witness region
    tr = M[0][0] + M[1][1]
    det = M[0][0] * M[1][1] - M[0][1] * M[1][0]
    sn2 = s[0] * s[0] + s[1] * s[1]
    Rw2 = 4 * sn2 * tr * tr / (det * det)
    rint = isqrt(Rw2.numerator // Rw2.denominator)
    best = None
    wit = None
    wit_set = []
    for t1 in range(0, rint + 2):
        for t2 in range(0, t1 + 1):
            if t1 == 0:
                continue
            if t1 * t1 + t2 * t2 > Rw2:
                continue
            gain = 2 * (t1 * s[0] + t2 * s[1]) - qform(M, [t1, t2])
            if best is None or gain > best:
                best = gain
            if gain > 0:
                key = (t1 * t1 + t2 * t2, t1, t2)
                if wit is None or key < wit:
                    wit = key
    criterion_holds = best is not None and best < 0
    check(criterion_holds == expect['holds'],
          name + " criterion verdict == expected")
    if expect['witness'] is None:
        check(wit is None, name + " no positive-gain witness")
    else:
        check(wit is not None and list(wit[1:]) == expect['witness'],
              name + " minimal witness == " + str(expect['witness']))
    if expect['maxgain'] is not None:
        check(best == expect['maxgain'],
              name + " max region gain == " + str(jz(expect['maxgain'])))
    # complete S^W enumeration (ball bound, as in K2359)
    R2 = eplus * tr / det
    er = isqrt(R2.numerator // R2.denominator)

    def enum(pad):
        lo = [fl(ci) - er - 1 - pad for ci in c]
        hi = [fl(ci) + er + 1 + pad for ci in c]
        pts = []
        for b in range(lo[0], hi[0] + 1):
            for d in range(lo[1], hi[1] + 1):
                v = [b, d]
                if in_wedge2(v) and g(v) >= 0:
                    pts.append(v)
        return pts

    pts = enum(0)
    pts2 = enum(2)
    check(sorted(pts) == sorted(pts2), name + " box+2 stable")
    check(m in pts, name + " m in S^W")
    gmax = max(g(v) for v in pts)
    argmax = sorted(v for v in pts if g(v) == gmax)
    conclusion_holds = argmax == [m]
    check(conclusion_holds == expect['holds'],
          name + " enumeration verdict == expected")
    check(criterion_holds == conclusion_holds,
          name + " criterion verdict == enumeration verdict")
    # W2a exact cross-check: g* - g(m) = max(0, best)
    check(gmax - g(m) == (max(Fraction(0), best)
                         if best is not None else Fraction(0)),
          name + " W2a: g*-g(m) == max(0, region max gain)")
    rec = {'c': [jz(v) for v in c], 'eplus': jz(eplus),
           's': [jz(v) for v in s],
           'vertex_shifts': [jz(v) for v in shifts],
           'H': h_holds, 'Rw2': jz(Rw2),
           'region_max_gain': jz(best),
           'minimal_witness': (list(wit[1:]) if wit else None),
           'argmax': argmax, 'argmax_g': jz(gmax),
           'g_at_m': jz(g(m)), 'wedge_size': len(pts),
           'conclusion_holds': conclusion_holds}
    return rec


def instance3d(name, M, l, const, pins):
    """H3 analysis of one published 3-D instance."""
    M = [[Fraction(M[i][j]) for j in range(3)] for i in range(3)]
    l = [Fraction(v) for v in l]
    const = Fraction(const)
    # positive definite: all leading principal minors > 0
    check(M[0][0] > 0 and
          M[0][0] * M[1][1] - M[0][1] * M[1][0] > 0 and
          (M[0][0] * (M[1][1] * M[2][2] - M[1][2] * M[2][1])
           - M[0][1] * (M[1][0] * M[2][2] - M[1][2] * M[2][0])
           + M[0][2] * (M[1][0] * M[2][1] - M[1][1] * M[2][0])) > 0,
          name + " M positive definite (leading minors)")
    c = [v / 2 for v in solve(M, l)]
    check(c == pins['c'], name + " c == " + str(pins['c']))
    eplus = const + qform(M, c)
    check(eplus == pins['eplus'],
          name + " e+ == " + str(pins['eplus']))
    m = [3, 2, 1]
    s = [-sum(M[i][j] * (m[j] - c[j]) for j in range(3))
         for i in range(3)]
    shifts = [2 * s[i] - M[i][i] for i in range(3)]
    check(shifts == pins['shifts'],
          name + " vertex shifts == pinned " + str(pins['shifts']))

    def g(v):
        return eplus - qform(M, [v[i] - c[i] for i in range(3)])

    # cone C3 membership fact on a W3 grid: v = m+t, t in C3
    ok = all((v[0] - m[0] >= v[1] - m[1] >= v[2] - m[2] >= 0)
             for b in range(3, 9) for d in range(2, 8)
             for f in range(1, d)
             for v in [[b, d, f]] if in_wedge3(v))
    check(ok, name + " W3 grid: v-m in cone C3")
    # decomposition identity: t^T s via the three rays
    ok2 = all((t[0] - t[1]) * s[0] + (t[1] - t[2]) * (s[0] + s[1])
              + t[2] * (s[0] + s[1] + s[2]) ==
              t[0] * s[0] + t[1] * s[1] + t[2] * s[2]
              for t in [[a, b2, c2]
                        for a in range(0, 6)
                        for b2 in range(0, a + 1)
                        for c2 in range(0, b2 + 1)])
    check(ok2, name + " C3 ray decomposition identity (grid)")
    # Proposition H3
    h3 = (s[0] <= 0 and s[0] + s[1] <= 0 and
          s[0] + s[1] + s[2] <= 0)
    check(h3, name + " Proposition H3 holds")
    # consistency with the pinned wsn-log records
    check(g(m) == pins['wedge_max'],
          name + " g(m) == pinned wedge max " + str(pins['wedge_max']))
    check(m == pins['wedge_argmax'],
          name + " m == pinned wedge argmax")
    # W2a-style identity on the cone grid (3-D form)
    ok3 = all(g([m[0] + t[0], m[1] + t[1], m[2] + t[2]]) - g(m) ==
              2 * (t[0] * s[0] + t[1] * s[1] + t[2] * s[2]) -
              qform(M, t)
              for t in [[a, b2, c2]
                        for a in range(0, 5)
                        for b2 in range(0, a + 1)
                        for c2 in range(0, b2 + 1)
                        if a > 0])
    check(ok3, name + " 3-D gain identity (cone grid)")
    return {'c': [jz(v) for v in c], 'eplus': jz(eplus),
            's': [jz(v) for v in s],
            'vertex_shifts': [jz(v) for v in shifts],
            'H3': h3, 'g_at_m': jz(g(m))}


def main():
    log = {'kit':
           'parabola-ddim-moment-curve-s0-l3-w2-argmax-'
           'criterion-1915z-20261214'}
    # ---- pinned published records ----
    p_w2sn = ('../parabola-ddim-moment-curve-s0-l3-wedge2d-'
              'shift-negativity-1915z-20261214/output/w2sn-log.json')
    p_pgfm = ('../parabola-ddim-moment-curve-s0-l3-propg-'
              'failure-modes-1915z-20261214/output/pgfm-log.json')
    p_wsn = ('../parabola-ddim-moment-curve-s0-l3-wedge-'
             'shift-negativity-1915z-20261214/output/wsn-log.json')
    pins = {'w2sn': 'd07d164d9475e613aa751694dba1d47233d14f1e69b8'
                    'dbc8b229776120ef4ab7',
            'pgfm': 'ce1d78bf9a2ac1572658a40a9b6a8853aa51bbc95b3f'
                    '509db9f7f7fabfba5e7e',
            'wsn': '37837173c7074baf7131a4f76c3c9f86dfbd48135997a'
                   'a736c39987ea928641c'}
    for nm, path in [('w2sn', p_w2sn), ('pgfm', p_pgfm),
                     ('wsn', p_wsn)]:
        check(sha256_file(path) == pins[nm],
              "pin " + nm + "-log sha256")
    w2sn = json.load(open(p_w2sn))
    pgfm = json.load(open(p_pgfm))
    wsn = json.load(open(p_wsn))
    log['pins'] = pins

    # ---- published 2-D instances ----
    rec = instance2d(
        'K2344win', [[3, 2], [2, 3]], [1, 5], 66,
        {'c': [Fraction(-7, 10), Fraction(13, 10)],
         'eplus': Fraction(689, 10)},
        {'H': True, 'holds': True, 'witness': None, 'maxgain': None})
    check(rec['argmax'] == [[2, 1]] and
          rec['argmax_g'] == w2sn['K2344win']['wedge_max'],
          "K2344win argmax/g == pinned w2sn wedge max 50")
    check(rec['vertex_shifts'] == w2sn['K2344win']['vertex_shifts'],
          "K2344win vertex shifts == pinned")
    log['K2344win'] = rec

    rec = instance2d(
        'K2341win', [[3, 1], [1, 1]], [5, 4], 55,
        {'c': [Fraction(1, 4), Fraction(7, 4)],
         'eplus': Fraction(473, 8)},
        {'H': True, 'holds': True, 'witness': None, 'maxgain': None})
    check(rec['argmax'] == [[2, 1]] and
          rec['argmax_g'] == w2sn['K2341win']['wedge_max'],
          "K2341win argmax/g == pinned w2sn wedge max 52")
    check(rec['vertex_shifts'] == w2sn['K2341win']['vertex_shifts'],
          "K2341win vertex shifts == pinned")
    log['K2341win'] = rec

    rec = instance2d(
        'K2340win', [[1, Fraction(3, 2)], [Fraction(3, 2), 6]],
        [0, 6], 66,
        {'c': [Fraction(-6, 5), Fraction(4, 5)],
         'eplus': Fraction(342, 5)},
        {'H': True, 'holds': True, 'witness': None, 'maxgain': None})
    check(rec['argmax'] == [[2, 1]] and
          rec['argmax_g'] == w2sn['K2340win']['wedge_max'],
          "K2340win argmax/g == pinned w2sn wedge max 56")
    check(rec['vertex_shifts'] == w2sn['K2340win']['vertex_shifts'],
          "K2340win vertex shifts == pinned")
    log['K2340win'] = rec

    # ---- constructed 2-D instances (K2359 FM1-FM5) ----
    fm_data = {
        'FM1': ([[2, 1], [1, 2]], [30, 30], 0,
                {'H': False, 'holds': False,
                 'witness': [1, 0], 'maxgain': Fraction(72)}),
        'FM2': ([[3, -1], [-1, 3]], [0, 0], 100,
                {'H': True, 'holds': True,
                 'witness': None, 'maxgain': None}),
        'FM3': ([[3, -1], [-1, 3]], [Fraction(64, 5), Fraction(24, 5)],
                Fraction(1966, 25),
                {'H': False, 'holds': False,
                 'witness': [1, 1], 'maxgain': Fraction(8, 5)}),
        'FM4': ([[2, 5], [5, 20]], [18, 90], 200,
                {'H': False, 'holds': True,
                 'witness': None, 'maxgain': Fraction(-2)}),
        'FM5': ([[2, 1], [1, 2]], [Fraction(56, 5), Fraction(67, 5)],
                10,
                {'H': False, 'holds': False,
                 'witness': [1, 1], 'maxgain': Fraction(3, 5)}),
    }
    # c pins for the FM instances (from K2359's records)
    fm_c = {'FM1': [5, 5], 'FM2': [0, 0],
            'FM3': [Fraction(27, 10), Fraction(17, 10)],
            'FM4': [-3, 3],
            'FM5': [Fraction(3, 2), Fraction(13, 5)]}
    fm_e = {'FM1': 150, 'FM2': 100, 'FM3': 100, 'FM4': 308,
            'FM5': Fraction(1791, 50)}
    for nm, (M, l, const, expect) in fm_data.items():
        rec = instance2d(nm, M, l, const,
                         {'c': fm_c[nm], 'eplus': fm_e[nm]}, expect)
        pin = pgfm[nm]
        check(rec['argmax'] == pin['argmax'],
              nm + " argmax == pinned pgfm record")
        check(rec['conclusion_holds'] == pin['conclusion_holds'],
              nm + " conclusion == pinned pgfm record")
        log[nm] = rec

    # FM1 tie structure: three witnesses with gain 72
    r = log['FM1']
    check(r['argmax'] == [[5, 4], [6, 4], [6, 5]] and
          r['argmax_g'] == 148 and r['g_at_m'] == 76,
          "FM1 3-point tie at 148 over g(m)=76 (pinned)")
    # FM4 integrality gap: continuous diagonal max 225/32 > 0
    # at the non-integer point m + (15/32)(1,1)
    s = [Fraction(x) for x in [0, 15]]
    Mf = [[2, 5], [5, 20]]
    d11 = qform(Mf, [1, 1])
    lam = (s[0] + s[1]) / d11
    cmax = (s[0] + s[1]) * (s[0] + s[1]) / d11
    check(lam == Fraction(15, 32) and
          lam.denominator != 1 and
          cmax == Fraction(225, 32) and cmax > 0,
          "FM4 integrality gap: continuous diagonal max 225/32 "
          "at non-integer lambda 15/32")
    ok = all(2 * k * (s[0] + s[1]) - k * k * d11 < 0
             for k in range(1, 40))
    check(ok, "FM4 every integer k(1,1) has negative gain")
    log['FM4_gap'] = {'lambda_star': jz(lam),
                      'continuous_max': jz(cmax)}

    # ---- published 3-D instances (H3) ----
    log['K2338'] = instance3d(
        'K2338', [[2, 1, 1], [1, 2, 1], [1, 1, 2]], [6, 8, 10], 96,
        {'c': [0, 1, 2], 'eplus': 110,
         'shifts': wsn['K2338']['vertex_shifts'],
         'wedge_max': wsn['K2338']['wedge_max'],
         'wedge_argmax': wsn['K2338']['wedge_argmax']})
    log['K2344OL'] = instance3d(
        'K2344OL', [[6, 2, 2], [2, 2, 1], [2, 1, 2]], [6, 6, 8], 120,
        {'c': [Fraction(-1, 2), 1, 2],
         'eplus': Fraction(259, 2),
         'shifts': wsn['K2344OL']['vertex_shifts'],
         'wedge_max': wsn['K2344OL']['wedge_max'],
         'wedge_argmax': wsn['K2344OL']['wedge_argmax']})

    # ---- cross-instance summary ----
    n_h = sum(1 for k in ['K2344win', 'K2341win', 'K2340win',
                          'FM1', 'FM2', 'FM3', 'FM4', 'FM5']
              if log[k]['H'])
    check(n_h == 4,
          "Proposition H holds on exactly 4 of 8 (3 published + "
          "FM2), fails on FM1/FM3/FM4/FM5")
    log['summary'] = {
        'H_holds_on': ['K2344win', 'K2341win', 'K2340win', 'FM2'],
        'H_fails_on': ['FM1', 'FM3', 'FM4', 'FM5'],
        'incomparable': 'FM4 satisfies (G1) but not H; FM2 '
                        'satisfies H but not (G1); all three '
                        'published 2-D instances satisfy both',
        'witnesses': {'FM1': [1, 0], 'FM3': [1, 1],
                      'FM5': [1, 1],
                      'FM4': 'none (integrality gap)'}}
    log['checks'] = CHECKS
    log['failures'] = FAILURES
    with open('output/w2ac-log.json', 'w') as f:
        json.dump(log, f, indent=1, sort_keys=True)
    print("W2ARGMAXCRITERION_OK checks=%d failures=%d"
          % (CHECKS, FAILURES))


if __name__ == '__main__':
    main()
