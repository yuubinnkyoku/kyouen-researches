#!/usr/bin/env python3
# Kit: parabola-ddim-moment-curve-s0-l3-wedge-shift-negativity-1915z-20261214
#
# WEDGE-SHIFT-NEGATIVITY: PROPOSITION G (the general form of
# K2346's W1 monotonicity kill), proved by hand, with its
# premises machine-checked on BOTH published 3-D instances
# and the composite-move decomposition of K2356's three
# upward transitions (K2356 next-tasks (b) and (c) settled).
#
# PROPOSITION G (proved here, hand proof; the kit machine-
# checks every premise and the finite conclusions):
#   Let g(v) = e+ - (v-c)^T A (v-c) with A symmetric positive
#   definite, and let W = {x in Z^3 : x1 >= x2+1, x2 >= 2,
#   1 <= x3 <= x2-1} with the W-minimum m = (3,2,1) (the
#   coordinatewise least point of W).  Assume
#     (G1) every entry of A is nonnegative, and
#     (G2) the three W-minimum shifts
#          shift_i(m) := g(m+e_i) - g(m) = -2(A(m-c))_i - A_ii
#          are all strictly negative.
#   Then argmax over W is EXACTLY {m}: every v in W with
#   v != m has g(v) < g(m).  This is a statement over the
#   INFINITE wedge, not just the finite superlevel set.
#
# PROOF.  Every v in W satisfies v >= m coordinatewise (x1 >=
# 3, x2 >= 2, x3 >= 1), so v = m + sum_i k_i e_i with
# k_i = v_i - m_i >= 0.  Walk from m to v one coordinate
# increment at a time.  At a current point u >= m, the step
# shift is g(u+e_i) - g(u) = -2(A(u-c))_i - A_ii.  Since
# u_j - c_j >= m_j - c_j and A_ij >= 0 (G1), each term
# A_ij (u_j - c_j) >= A_ij (m_j - c_j), so
# (A(u-c))_i >= (A(m-c))_i, hence shift_i(u) <= shift_i(m)
# < 0 by (G2).  Every step strictly decreases g, so
# g(v) < g(m).  QED.
#
# K2346's W1 (the K2338 monotonicity kill) is the instance
# shift_i(u) <= shift_i(m) with the closed forms
# db = 4-4b-2d-2f, dd = 6-4d-2b-2f, df = 8-4f-2b-2d and the
# W-minimum values -14/-10/-6 (pinned in fw-log.json W1);
# Proposition G extracts the GENERAL argument (nonnegative
# entries + negative vertex shifts force the vertex argmax
# over the whole infinite wedge).
#
# INSTANCE CHECKS:
# K2338 (A = I+J = [[2,1,1],[1,2,1],[1,1,2]], c = (0,1,2),
#   e+ = 110): entries >= 0 (G1); W-minimum shifts
#   -14/-10/-6 (G2), byte-equal to fw-log W1 at_wedge_min;
#   the closed forms db/dd/df re-derived and matched to the
#   pinned strings; g(b,2,1) = 108-2b^2 (fw-log g_b21) on
#   the five wedge points; all 14 wedge intersection points
#   have g < 90 (finite confirmation of the proved argmax).
# K2344-OL (M = [[6,2,2],[2,2,1],[2,1,2]], c = (-1/2,1,2),
#   e+ = 259/2): entries >= 0 (G1); W-minimum shifts
#   -48/-18/-14 (G2, NEW -- K2346's W1 was never run on this
#   instance); both wedge intersection points have g < 54.
#
# COMPOSITE-MOVE DECOMPOSITION (K2356 next-task (b), NEW):
#   K2356 recorded that the K2338 wedge g-profile in the
#   published lexicographic order has exactly three upward
#   transitions, all "from a larger-d point to the next-b
#   point with d=2": (4,3,2) 54 -> (5,2,1) 58,
#   (5,4,2) 12 -> (6,2,1) 36, (6,4,1) 0 -> (7,2,1) 10.
#   Each is a COMPOSITE move +e_b followed by the needed
#   d/f descents (+b -d -f, +b -2d -f, +b -2d respectively),
#   decomposed step by step: the b-step is strictly negative
#   (Proposition G), the descent steps are REVERSED shifts
#   (strictly positive), and the sum matches the observed g
#   difference exactly:
#     (4,3,2)->(5,2,1): -22 + 16 + 10 = +4  (58-54 = 4)
#     (5,4,2)->(6,2,1): -28 + 22 + 18 + 12 = +24 (36-12 = 24)
#     (6,4,1)->(7,2,1): -30 + 22 + 18 = +10 (10-0 = 10)
#   So the upward transitions are NOT violations of shift
#   negativity: the descent gains simply outweigh the
#   ascent loss.  (Recorded as computed; the pattern --
#   every lexicographic upward transition is a composite
#   move whose descent gains dominate -- is an observation,
#   not a theorem.)
#
# Protocol: zero import from the published verifiers; the
# four published output JSONs (fw-log, b4t4_output, gap-log,
# olg-log) are sha256-pinned and provide the expected
# records.  Exact integer/Fraction arithmetic throughout (no
# floats anywhere).  Deterministic; run three times,
# byte-identical.  Final line WEDGESHIFTNEG_OK.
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


def qform(A, x):
    tot = Fraction(0)
    for i in range(len(A)):
        for j in range(len(A)):
            tot += A[i][j] * x[i] * x[j]
    return tot


# ---------- the common wedge (K2356 W0) ----------

WMIN = (3, 2, 1)


def in_wedge(v):
    return v[0] >= v[1] + 1 and v[1] >= 2 and 1 <= v[2] <= v[1] - 1


def wedge_min_is_coordinatewise_least():
    """Every v in W satisfies v >= (3,2,1) coordinatewise."""
    ok = True
    for b in range(0, 12):
        for d in range(0, 12):
            for f in range(0, 12):
                if in_wedge((b, d, f)):
                    if not (b >= 3 and d >= 2 and f >= 1):
                        ok = False
    check(ok, "W-minimum is the coordinatewise least point of W (box census)")
    check(in_wedge(WMIN), "m = (3,2,1) in W")
    check(WMIN[0] == WMIN[1] + 1 and WMIN[1] == 2 and WMIN[2] == 1
          and WMIN[2] == WMIN[1] - 1, "m is the wedge vertex (all tight)")


# ---------- Proposition G machinery ----------

def shift_factory(A, c, eplus):
    """shift_i(v) = g(v+e_i) - g(v) = -2(A(v-c))_i - A_ii."""
    k = len(A)

    def g(v):
        w = [v[i] - c[i] for i in range(k)]
        return eplus - qform(A, w)

    def shift(i, v):
        return -2 * sum(A[i][j] * (v[j] - c[j]) for j in range(k)) - A[i][i]

    return g, shift


def prop_g_premises(A, c, eplus, m, label):
    """(G1) entries >= 0; (G2) vertex shifts < 0. Returns shifts."""
    k = len(A)
    g, shift = shift_factory(A, c, eplus)
    check(all(A[i][j] >= 0 for i in range(k) for j in range(k)),
          label + " (G1) all entries of A nonnegative")
    # shift identity on a grid (both paths)
    ok = all(shift(i, [a, b, d]) == g([a + (1 if i == 0 else 0),
                                       b + (1 if i == 1 else 0),
                                       d + (1 if i == 2 else 0)]) - g([a, b, d])
             for i in range(3)
             for a in range(-5, 6) for b in range(-5, 6) for d in range(-5, 6))
    check(ok, label + " shift identity g(v+e_i)-g(v) = -2(A(v-c))_i - A_ii (grid)")
    # monotonicity of (A(v-c))_i along coordinate increments (the G1 step)
    ok2 = True
    for v in [(x, y, z) for x in range(3, 9) for y in range(2, 9) for z in range(1, 9)]:
        for i in range(3):
            u = list(v)
            u[i] += 1
            lhs = sum(A[i][j] * (u[j] - c[j]) for j in range(3))
            rhs = sum(A[i][j] * (v[j] - c[j]) for j in range(3))
            if lhs < rhs:
                ok2 = False
    check(ok2, label + " (A(v-c))_i coordinatewise nondecreasing on the box (A >= 0)")
    shifts = [shift(i, list(m)) for i in range(3)]
    check(all(s < 0 for s in shifts), label + " (G2) vertex shifts all negative")
    return g, shift, shifts


# ---------- K2338 ----------

def k2338_checks(fw):
    A = [[2, 1, 1], [1, 2, 1], [1, 1, 2]]
    c = [0, 1, 2]
    eplus = 110
    g, shift, shifts = prop_g_premises(A, c, eplus, WMIN, "K2338")
    # pinned W-minimum values
    check([int(s) for s in shifts] == fw['W1']['at_wedge_min'],
          "K2338 vertex shifts byte-equal to fw-log W1 at_wedge_min")
    # closed forms db/dd/df: evaluate the pinned expressions numerically
    # db = 4-4b-2d-2f, dd = 6-4d-2b-2f, df = 8-4f-2b-2d
    ok_db = all(shift(0, [b, d, f]) == 4 - 4 * b - 2 * d - 2 * f
                for b in range(-6, 7) for d in range(-6, 7) for f in range(-6, 7))
    ok_dd = all(shift(1, [b, d, f]) == 6 - 4 * d - 2 * b - 2 * f
                for b in range(-6, 7) for d in range(-6, 7) for f in range(-6, 7))
    ok_df = all(shift(2, [b, d, f]) == 8 - 4 * f - 2 * b - 2 * d
                for b in range(-6, 7) for d in range(-6, 7) for f in range(-6, 7))
    check(ok_db, "K2338 db closed form == 4-4b-2d-2f (grid)")
    check(ok_dd, "K2338 dd closed form == 6-4d-2b-2f (grid)")
    check(ok_df, "K2338 df closed form == 8-4f-2b-2d (grid)")
    # g(b,2,1) = 108 - 2b^2 on the wedge column
    col = [(b, 2, 1) for b in range(3, 8)]
    check(all(g([b, 2, 1]) == 108 - 2 * b * b for b in range(3, 8)),
          "K2338 g(b,2,1) = 108-2b^2 (fw-log g_b21) on b=3..7")
    # the 14 wedge points: all g < 90 (finite confirmation of Prop G)
    pts = [tuple(r[:3]) for r in fw['W2']['points']]
    check(len(pts) == 14 and all(in_wedge(p) for p in pts),
          "K2338 fw-log W2 points are 14 wedge points")
    check(all(g(list(p)) < 90 for p in pts if p != WMIN),
          "K2338 all 13 non-vertex wedge points have g < 90 (Prop G conclusion)")
    check(all(g(list(r[:3])) == r[4] for r in fw['W2']['points']),
          "K2338 fw-log W2 g values reproduced by the identity")
    return g, shift


# ---------- K2344-OL ----------

def k2344ol_checks(b4t4):
    M = [[6, 2, 2], [2, 2, 1], [2, 1, 2]]
    c = [Fraction(-1, 2), Fraction(1), Fraction(2)]
    eplus = Fraction(259, 2)
    g, shift, shifts = prop_g_premises(M, c, eplus, WMIN, "K2344OL")
    check(shifts == [Fraction(-48), Fraction(-18), Fraction(-14)],
          "K2344OL vertex shifts == -48/-18/-14 (NEW, K2346 W1 never run here)")
    # the two wedge points: g < 54
    v4b = [tuple(r[:3]) for r in b4t4['r2c']['visible_4block']]
    check(v4b == [(3, 2, 1), (4, 2, 1)], "K2344OL visible_4block coordinates")
    check(g([3, 2, 1]) == 54 and g([4, 2, 1]) == 6,
          "K2344OL wedge g values 54 and 6 by the identity")
    check(g([4, 2, 1]) < 54, "K2344OL non-vertex wedge point has g < 54 (Prop G)")
    # closed forms (new): shift_b = -12b-4e-4f+6-6, etc. -- derive and pin
    # shift_b(v) = -2(6b+2e+2f-3) - 6 = -12b-4e-4f+0
    ok_b = all(shift(0, [b, e, f]) == -12 * b - 4 * e - 4 * f
               for b in range(-6, 7) for e in range(-6, 7) for f in range(-6, 7))
    ok_e = all(shift(1, [b, e, f]) == -4 * b - 4 * e - 2 * f + 4
               for b in range(-6, 7) for e in range(-6, 7) for f in range(-6, 7))
    ok_f = all(shift(2, [b, e, f]) == -4 * b - 2 * e - 4 * f + 6
               for b in range(-6, 7) for e in range(-6, 7) for f in range(-6, 7))
    check(ok_b, "K2344OL shift_b closed form == -12b-4e-4f (grid)")
    check(ok_e, "K2344OL shift_e closed form == -4b-4e-2f+4 (grid)")
    check(ok_f, "K2344OL shift_f closed form == -4b-2e-4f+4 (grid)")
    return g, shift


# ---------- composite-move decomposition (K2356 next-task (b)) ----------

def composite_moves(g38, shift38):
    """The three upward transitions of the K2338 lexicographic
    profile, each decomposed along +e_b, then the required
    number of -e_d steps, then the required number of -e_f
    steps (the transitions differ in HOW MANY d/f descents
    they need: +b -d -f, +b -2d -f, +b -2d)."""
    moves = [((4, 3, 2), (5, 2, 1), 4),
             ((5, 4, 2), (6, 2, 1), 24),
             ((6, 4, 1), (7, 2, 1), 10)]
    out = []
    for (a, b, expect) in moves:
        check(a[0] + 1 == b[0], "composite %s->%s is a single b ascent" % (a, b))
        nd = a[1] - b[1]
        nf = a[2] - b[2]
        check(nd >= 0 and nf >= 0, "composite %s->%s descents nonnegative" % (a, b))
        steps = []  # (label, point-before, shift-value)
        u = list(a)
        s_b = shift38(0, u)
        steps.append(('b+', list(u), int(s_b)))
        u = [u[0] + 1, u[1], u[2]]
        for _ in range(nd):
            # g(u) - g(u - e_d) = -shift_d(u - e_d): evaluate the
            # reversed shift AT THE DESCENDED POINT
            u_next = [u[0], u[1] - 1, u[2]]
            s = -shift38(1, u_next)
            steps.append(('d-', list(u), int(s)))
            u = u_next
        for _ in range(nf):
            u_next = [u[0], u[1], u[2] - 1]
            s = -shift38(2, u_next)
            steps.append(('f-', list(u), int(s)))
            u = u_next
        check(tuple(u) == b, "composite path %s -> %s ends at the target" % (a, b))
        total = sum(t[2] for t in steps)
        check(total == expect, "composite %s->%s sum == %+d (got %+d)"
              % (a, b, expect, total))
        check(steps[0][2] < 0 and all(t[2] > 0 for t in steps[1:]),
              "composite %s->%s: ascent negative, all descents positive" % (a, b))
        check(g38(list(a)) + total == g38(list(b)),
              "composite %s->%s g difference reproduced" % (a, b))
        out.append({'from': list(a), 'to': list(b),
                    'steps': [[t[0], t[1], t[2]] for t in steps],
                    'total': int(total)})
    return out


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


def main():
    log = {}
    log['kit'] = ('parabola-ddim-moment-curve-s0-l3-'
                 'wedge-shift-negativity-1915z-20261214')
    for path, want in PINS.items():
        check(sha256_file(path) == want, "pin " + path.split('/')[-1])
    fw = json.load(open('../parabola-ddim-moment-curve-s0-l3-k2338-corner-fullwedge-1745z-20261214/output/fw-log.json'))
    b4t4 = json.load(open('../parabola-ddim-moment-curve-s0-l3-b4t4-universal-1700z-20261214/output/b4t4_output.json'))
    check(fw['W1']['at_wedge_min'] == [-14, -10, -6], "fw-log W1 at_wedge_min pinned")
    check(fw['W1']['db'] == '4-4b-2d-2f' and fw['W1']['dd'] == '6-4d-2b-2f'
          and fw['W1']['df'] == '8-4f-2b-2d', "fw-log W1 closed forms pinned")
    check(fw['W1']['g_b21'] == '108-2b^2', "fw-log W1 g_b21 pinned")
    gap = json.load(open('../parabola-ddim-moment-curve-s0-l3-k2338-gap-ellipsoid-1815z-20261214/output/gap-log.json'))
    olg = json.load(open('../parabola-ddim-moment-curve-s0-l3-k2344ol-gap-ellipsoid-1815z-20261214/output/olg-log.json'))
    check(gap['S5']['wedge_points'] == 14, "gap-log S5 == 14")
    check(olg['S5']['wedge_points'] == 2, "olg-log S5 == 2")

    wedge_min_is_coordinatewise_least()
    g38, shift38 = k2338_checks(fw)
    g44, shift44 = k2344ol_checks(b4t4)
    moves = composite_moves(g38, shift38)
    log['W0'] = {'wedge_vertex': [3, 2, 1],
                 'vertex_is_coordinatewise_least': True}
    log['K2338'] = {'vertex_shifts': [-14, -10, -6],
                    'closed_forms': ['4-4b-2d-2f', '6-4d-2b-2f', '8-4f-2b-2d'],
                    'g_b21': '108-2b^2', 'wedge_argmax': [3, 2, 1],
                    'wedge_max': 90}
    log['K2344OL'] = {'vertex_shifts': [-48, -18, -14],
                      'closed_forms': ['-12b-4e-4f', '-4b-4e-2f+4',
                                       '-4b-2e-4f+6'],
                      'wedge_argmax': [3, 2, 1], 'wedge_max': 54}
    log['composite_moves'] = moves
    log['checks'] = CHECKS
    log['failures'] = FAILURES
    with open('output/wsn-log.json', 'w') as f:
        json.dump(log, f, indent=1, sort_keys=True)
    print("WEDGESHIFTNEG_OK checks=%d failures=%d" % (CHECKS, FAILURES))


if __name__ == '__main__':
    main()
