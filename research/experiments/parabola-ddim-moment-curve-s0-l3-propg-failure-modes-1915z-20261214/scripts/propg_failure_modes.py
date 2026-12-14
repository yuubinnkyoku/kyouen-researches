#!/usr/bin/env python3
# Kit: parabola-ddim-moment-curve-s0-l3-propg-failure-modes-1915z-20261214
#
# PROPG-FAILURE-MODES: classification of the failure modes of
# the two premises of K2357's Proposition G (3-D) and K2358's
# Proposition G-2D, on five constructed 2-D instances.
#
# RECAP (K2357 / K2358).  Proposition G-2D: let
#     g(v) = e+ - (v-c)^T M (v-c),  M symmetric PD in k=2,
#     W = {x in Z^2 : x1 >= x2+1, x2 >= 1},  m = (2,1).
# If (G1) every entry of M is nonnegative and (G2) both
# vertex shifts shift_i(m) = g(m+e_i) - g(m)
#                      = -2(M(m-c))_i - M_ii
# are strictly negative, then the argmax of g over the
# INFINITE wedge is exactly {m}.  This kit delimits where
# the conclusion actually needs its premises.
#
# LEMMA R (hand proof; membership premises machine-checked
# below, and the FM1 witness demonstrates it concretely):
#   For BOTH published wedge families -- W2 above with
#   m = (2,1), and the 3-D census wedge
#   W3 = {x : x1 >= x2+1, x2 >= 2, 1 <= x3 <= x2-1} with
#   m = (3,2,1) -- we have m+e_1 in W but m+e_2 not in W
#   (and m+e_3 not in W3).  Hence shift_1(m) > 0 implies
#   g(m+e_1) = g(m) + shift_1(m) > g(m) with m+e_1 in W,
#   so the Proposition-G conclusion FAILS.  I.e. (G2)
#   restricted to direction 1 (the free direction) is
#   NECESSARY.  Directions 2 (both families) and 3 (W3)
#   have no immediate witness.
#
# FIVE CONSTRUCTED INSTANCES (all self-defined, outside the
# published template family -- disclosed as such; every
# argmax below is a COMPLETE enumeration of S cap W, hence
# a rigorous finite conclusion, not a heuristic):
#
# FM1  M = [[2,1],[1,2]], c = (5,5), const = 0, e+ = 150.
#   (G1) holds; vertex shifts +18/+20, so (G2) fails in
#   BOTH directions.  Lemma R applies: witness (3,1) in W
#   with g = 94 > g(m) = 76.  Complete enumeration: argmax
#   = {(6,5), (5,4), (6,4)}, a THREE-point tie at g = 148;
#   each argmax point sits at A-distance^2 exactly 2 from
#   c (the integer wedge points closest to c in the
#   A-metric).  Conclusion FAILS, argmax moved off m
#   toward c and is not unique.
#
# FM4  M = [[2,5],[5,20]] (PD: det 15 > 0), c = (-3,3),
#   const = 200, e+ = 308.  (G1) holds; vertex shifts
#   -2/+10, so (G2) fails in direction 2 ONLY.  The
#   reversal is ABSORBED by the wedge geometry: m+e_2 =
#   (2,2) is not in W, and the cheapest two-step
#   m -> m+e_1 -> m+(1,1) has gain shift_2(m+e_1) +
#   shift_1(m) = 0 + (-2) = -2 < 0 (shift_2(m+e_1) = 0
#   exactly: g(3,2) = g(3,1) = g(m) - 2).  Complete
#   enumeration: argmax = {(2,1)} = m, g* = 278.
#   Conclusion HOLDS despite (G2) failing.
#
# FM5  M = [[2,1],[1,2]], c = (3/2, 13/5), const = 10,
#   e+ = 1791/50.  (G1) holds; vertex shifts -4/5 and
#   +17/5, so (G2) again fails in direction 2 only.  This
#   time the DIAGONAL step breaks it:
#   g(m+(1,1)) - g(m) = shift_2(m+e_1) + shift_1(m)
#   = 7/5 - 4/5 = 3/5 > 0.  Complete enumeration: argmax
#   = {(3,2)} = m+(1,1), g* = 162/5.  Conclusion FAILS.
#   Together FM4/FM5 show: direction-2 vertex-shift
#   positivity is neither sufficient to break the
#   conclusion (FM4) nor harmless (FM5).
#
# FM2  M = [[3,-1],[-1,3]] (PD: det 8 > 0), c = (0,0),
#   const = 100, e+ = 100.  (G1) FAILS (entry -1); vertex
#   shifts -13/-5, so (G2) holds.  Complete enumeration:
#   argmax = {(2,1)} = m, g* = 89.  Conclusion HOLDS
#   without (G1) -- (G1) is NOT necessary -- even though
#   S cap W contains LOCAL shift reversals away from the
#   argmax: (5,1) has shift_2 = +1 and (6,1) has
#   shift_2 = +3 (no direction-1 reversal exists in
#   S cap W: shift_1 = -6b+2d-3 <= -4d-9 < 0 on W).
#
# FM3  M = [[3,-1],[-1,3]], c = (27/10, 17/10),
#   const = 1966/25, e+ = 100.  (G1) fails; vertex shifts
#   -1/5 and -1/5, so (G2) holds (barely).  The negative
#   cross-term tilts the A-metric: c lies exactly on the
#   wedge edge b = d+1, and the interior point (3,2) =
#   c + (0.3, 0.3) beats m = c - (0.7, 0.7):
#   g(3,2) - g(m) = 8/5 > 0.  Complete enumeration: argmax
#   = {(3,2)}, g* = 2491/25.  Conclusion FAILS.  Together
#   FM2/FM3 show: (G1) cannot be dropped (FM3) but is not
#   necessary (FM2).
#
# ENUMERATION PROTOCOL (rigorous, exact Fractions, no
# floats): for 2x2 PD M, lambda_min >= det/tr (since
# lambda_min lambda_max = det and lambda_max <= tr), so
# g(v) >= 0 forces (det/tr)|v-c|^2 <= e+, i.e.
# |v-c|^2 <= R2 = e+ tr/det.  The box [floor(c_i)-Rint-1,
# floor(c_i)+Rint+1] with Rint = floor(sqrt(R2)) (exact
# integer isqrt) contains every such v; enumerating the
# box gives the COMPLETE set S cap W.  Since m in S cap W
# (g(m) >= 0 checked) and every wedge point outside S has
# g < 0 <= g(m), the argmax over the INFINITE wedge equals
# the argmax over S cap W.  A second enumeration with the
# box padded by +2 confirms stability.
#
# Protocol: zero import from the published verifiers; the
# five instances are self-defined (no dependency pins).
# Exact integer/Fraction arithmetic throughout.  Determin-
# istic; run three times, byte-identical.  Final line
# PROPGFAILUREMODES_OK.
#
# Epistemic state: 11x11 empty board UNKNOWN; verdicts not
# consumed; check.py/build.py not run (no repo checkout,
# fast-lane convention); user's computer unreachable
# (scheduled task).

import json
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
    """Exact floor of a Fraction."""
    return x.numerator // x.denominator


W2MIN = (2, 1)


def in_wedge2(v):
    """W = {x in Z^2 : x1 >= x2+1, x2 >= 1} (2-D census wedge)."""
    return v[0] >= v[1] + 1 and v[1] >= 1


def in_wedge3(v):
    """W3 = {x : x1 >= x2+1, x2 >= 2, 1 <= x3 <= x2-1} (3-D)."""
    return (v[0] >= v[1] + 1 and v[1] >= 2 and
            1 <= v[2] <= v[1] - 1)


def add1(u, i):
    w = list(u)
    w[i] += 1
    return w


def lemma_r():
    """Lemma R membership premises for both wedge families."""
    m2 = [2, 1]
    m3 = [3, 2, 1]
    check(in_wedge2(add1(m2, 0)), "LemmaR W2: m+e1 in W2")
    check(not in_wedge2(add1(m2, 1)), "LemmaR W2: m+e2 not in W2")
    check(in_wedge3(add1(m3, 0)), "LemmaR W3: m+e1 in W3")
    check(not in_wedge3(add1(m3, 1)), "LemmaR W3: m+e2 not in W3")
    check(not in_wedge3(add1(m3, 2)), "LemmaR W3: m+e3 not in W3")


def instance(name, M, c, const):
    """Complete Proposition-G failure-mode analysis of one
    constructed 2-D instance.  Returns (records, helpers)."""
    M = [[Fraction(M[i][j]) for j in range(2)] for i in range(2)]
    c = [Fraction(v) for v in c]
    const = Fraction(const)
    check(M[0][0] > 0 and
          M[0][0] * M[1][1] - M[0][1] * M[1][0] > 0,
          name + " M positive definite")
    # center identities: l = 2Mc, e+ = const + c^T M c
    l = [2 * sum(M[i][j] * c[j] for j in range(2)) for i in range(2)]
    eplus = const + qform(M, c)

    def g(v):
        return eplus - qform(M, [v[i] - c[i] for i in range(2)])

    def shift(i, v):
        return (-2 * sum(M[i][j] * (v[j] - c[j]) for j in range(2))
                - M[i][i])

    # shift identity on a grid
    ok = all(shift(i, [a, b]) ==
             g([a + (1 if i == 0 else 0), b + (1 if i == 1 else 0)])
             - g([a, b])
             for i in range(2)
             for a in range(-6, 7) for b in range(-6, 7))
    check(ok, name + " shift identity (grid)")
    # vertex shifts and (G1)
    m = list(W2MIN)
    shifts = [shift(0, m), shift(1, m)]
    g1 = all(M[i][j] >= 0 for i in range(2) for j in range(2))
    # complete enumeration ball: lambda_min >= det/tr (2x2 PD)
    tr = M[0][0] + M[1][1]
    det = M[0][0] * M[1][1] - M[0][1] * M[1][0]
    R2 = eplus * tr / det
    rint = isqrt(R2.numerator // R2.denominator)  # floor(sqrt(R2))

    def enum(pad):
        lo = [fl(ci) - rint - 1 - pad for ci in c]
        hi = [fl(ci) + rint + 1 + pad for ci in c]
        pts = []
        for b in range(lo[0], hi[0] + 1):
            for d in range(lo[1], hi[1] + 1):
                v = [b, d]
                if in_wedge2(v) and g(v) >= 0:
                    pts.append(v)
        return pts, lo, hi

    pts, lo, hi = enum(0)
    pts2, _, _ = enum(2)
    check(sorted(pts) == sorted(pts2),
          name + " box+2 re-enumeration stable")
    check(all((v[0] - c[0]) ** 2 + (v[1] - c[1]) ** 2 <= R2
              for v in pts),
          name + " every S^W point inside the proved ball")
    gm = g(m)
    check(gm >= 0 and in_wedge2(m), name + " m in S^W (g(m) >= 0)")
    check(m in pts, name + " m enumerated")
    gmax = max(g(v) for v in pts)
    argmax = sorted(v for v in pts if g(v) == gmax)
    # reversals inside S^W (points with a positive shift)
    rev = sorted(v for v in pts
                 if shift(0, v) > 0 or shift(1, v) > 0)
    rec = {'c': [jz(v) for v in c], 'l': [jz(v) for v in l],
           'eplus': jz(eplus), 'G1': g1,
           'vertex_shifts': [jz(s) for s in shifts],
           'R2': jz(R2), 'box': [[lo[0], hi[0]], [lo[1], hi[1]]],
           'wedge_size': len(pts), 'argmax': argmax,
           'argmax_g': jz(gmax), 'g_at_m': jz(gm),
           'reversals_in_SW': rev,
           'conclusion_holds': argmax == [list(W2MIN)]}
    h = {'g': g, 'shift': shift, 'argmax': argmax, 'gmax': gmax,
         'gm': gm, 'pts': pts, 'shifts': shifts, 'g1': g1}
    return rec, h


def main():
    log = {'kit':
           'parabola-ddim-moment-curve-s0-l3-propg-failure-modes'
           '-1915z-20261214'}
    lemma_r()
    log['lemmaR'] = {
        'W2': {'m': [2, 1], 'm+e1_in_W': True,
               'm+e2_in_W': False},
        'W3': {'m': [3, 2, 1], 'm+e1_in_W': True,
               'm+e2_in_W': False, 'm+e3_in_W': False}}

    # ---- FM1: (G1) yes, (G2) fails both directions ----
    rec, h = instance('FM1', [[2, 1], [1, 2]], [5, 5], 0)
    check(h['shifts'] == [Fraction(18), Fraction(20)],
          "FM1 vertex shifts +18/+20")
    check(h['g1'], "FM1 (G1) holds")
    check(h['shifts'][0] > 0 and in_wedge2([3, 1]),
          "FM1 Lemma R premise: shift_1(m) > 0 and m+e1 in W")
    check(h['g']([3, 1]) == 94 and h['gm'] == 76,
          "FM1 immediate witness g(3,1)=94 > g(m)=76")
    check(h['g']([3, 1]) > h['gm'],
          "FM1 Lemma R conclusion: witness beats m")
    check(h['argmax'] == [[5, 4], [6, 4], [6, 5]],
          "FM1 argmax = 3-point tie {(5,4),(6,4),(6,5)}")
    check(h['gmax'] == 148, "FM1 argmax value 148")
    q2 = [qform([[2, 1], [1, 2]],
                [v[0] - 5, v[1] - 5]) for v in h['argmax']]
    check(all(q == 2 for q in q2),
          "FM1 each argmax point at A-distance^2 2 from c")
    check(not rec['conclusion_holds'], "FM1 conclusion FAILS")
    log['FM1'] = rec

    # ---- FM4: (G1) yes, (G2) fails direction 2 only, HOLDS ----
    rec, h = instance('FM4', [[2, 5], [5, 20]], [-3, 3], 200)
    check(h['shifts'] == [Fraction(-2), Fraction(10)],
          "FM4 vertex shifts -2/+10")
    check(h['g1'], "FM4 (G1) holds")
    check(not in_wedge2([2, 2]),
          "FM4 m+e2 = (2,2) not in W (no immediate witness)")
    check(h['shift'](1, [3, 1]) == 0,
          "FM4 shift_2(m+e1) = 0 exactly")
    diag = h['shift'](1, [3, 1]) + h['shifts'][0]
    check(diag == -2 and diag < 0,
          "FM4 diagonal gain -2 < 0 (reversal absorbed)")
    check(h['g']([3, 2]) == h['g']([3, 1]),
          "FM4 g(3,2) = g(3,1) (tie below the max)")
    check(h['argmax'] == [[2, 1]], "FM4 argmax = m = (2,1)")
    check(h['gmax'] == 278, "FM4 argmax value 278")
    check(rec['conclusion_holds'],
          "FM4 conclusion HOLDS despite (G2) failing")
    log['FM4'] = rec

    # ---- FM5: (G1) yes, (G2) fails direction 2 only, FAILS ----
    rec, h = instance('FM5', [[2, 1], [1, 2]],
                      [Fraction(3, 2), Fraction(13, 5)], 10)
    check(h['shifts'] == [Fraction(-4, 5), Fraction(17, 5)],
          "FM5 vertex shifts -4/5 and +17/5")
    check(h['g1'], "FM5 (G1) holds")
    diag = h['shift'](1, [3, 1]) + h['shifts'][0]
    check(diag == Fraction(3, 5) and diag > 0,
          "FM5 diagonal gain +3/5 > 0")
    check(h['g']([3, 2]) - h['gm'] == Fraction(3, 5),
          "FM5 g(3,2) - g(m) = 3/5 (diagonal step)")
    check(h['argmax'] == [[3, 2]], "FM5 argmax = (3,2) = m+(1,1)")
    check(h['gmax'] == Fraction(162, 5), "FM5 argmax value 162/5")
    check(not rec['conclusion_holds'], "FM5 conclusion FAILS")
    log['FM5'] = rec

    # ---- FM2: (G1) fails, (G2) holds, conclusion HOLDS ----
    rec, h = instance('FM2', [[3, -1], [-1, 3]], [0, 0], 100)
    check(h['shifts'] == [Fraction(-13), Fraction(-5)],
          "FM2 vertex shifts -13/-5")
    check(not h['g1'], "FM2 (G1) fails (entry -1)")
    check(h['argmax'] == [[2, 1]], "FM2 argmax = m = (2,1)")
    check(h['gmax'] == 89, "FM2 argmax value 89")
    check(rec['reversals_in_SW'] == [[5, 1], [6, 1]],
          "FM2 local reversals in S^W exactly {(5,1),(6,1)}")
    check(h['shift'](1, [5, 1]) == 1 and h['shift'](1, [6, 1]) == 3,
          "FM2 reversal shifts +1 / +3 (direction 2)")
    check(all(h['shift'](0, v) < 0 for v in h['pts']),
          "FM2 no direction-1 reversal in S^W")
    check(rec['conclusion_holds'],
          "FM2 conclusion HOLDS despite (G1) failing")
    log['FM2'] = rec

    # ---- FM3: (G1) fails, (G2) holds, conclusion FAILS ----
    rec, h = instance('FM3', [[3, -1], [-1, 3]],
                      [Fraction(27, 10), Fraction(17, 10)],
                      Fraction(1966, 25))
    check(h['shifts'] == [Fraction(-1, 5), Fraction(-1, 5)],
          "FM3 vertex shifts -1/5 and -1/5")
    check(not h['g1'], "FM3 (G1) fails (entry -1)")
    check(h['g']([3, 2]) - h['gm'] == Fraction(8, 5),
          "FM3 g(3,2) - g(m) = 8/5")
    check(h['argmax'] == [[3, 2]], "FM3 argmax = (3,2)")
    check(h['gmax'] == Fraction(2491, 25),
          "FM3 argmax value 2491/25")
    check(not rec['conclusion_holds'], "FM3 conclusion FAILS")
    log['FM3'] = rec

    # ---- cross-instance classification ----
    check(log['FM1']['conclusion_holds'] is False and
          log['FM4']['conclusion_holds'] is True and
          log['FM5']['conclusion_holds'] is False and
          log['FM2']['conclusion_holds'] is True and
          log['FM3']['conclusion_holds'] is False,
          "classification: FAILS/HOLDS/FAILS/HOLDS/FAILS")
    log['classification'] = {
        'dir1_necessity': 'Lemma R: shift_1(m) > 0 always '
                          'fails the conclusion (both wedge '
                          'families); FM1 demonstrates',
        'dir2_not_decisive': 'FM4 holds / FM5 fails: '
                             'direction-2 positivity is '
                             'neither sufficient to break the '
                             'conclusion nor harmless',
        'G1_not_necessary': 'FM2: conclusion holds without '
                            '(G1), even with local reversals '
                            'inside S^W',
        'G1_not_droppable': 'FM3: conclusion fails with '
                            '(G2) holding'}
    log['checks'] = CHECKS
    log['failures'] = FAILURES
    with open('output/pgfm-log.json', 'w') as f:
        json.dump(log, f, indent=1, sort_keys=True)
    print("PROPGFAILUREMODES_OK checks=%d failures=%d"
          % (CHECKS, FAILURES))


if __name__ == '__main__':
    main()
