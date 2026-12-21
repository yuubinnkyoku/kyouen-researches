#!/usr/bin/env python3
"""K2361 verifier: argmax tie structure for the census-wedge / ellipsoid series.

Machine-verifies (zero import -- no published-kit code, stdlib only; all
arithmetic exact via int / fractions.Fraction):

  Lemma P  (parity / midpoint gap identity, hand-proved):
      for g(v) = e+ - (v-c)^T A (v-c) with A symmetric PD, two maximizers of
      g over the integer points of a midpoint-closed convex domain cannot
      differ by an all-even vector: their midpoint is an integer domain
      point and beats both by (t1-t2)^T A (t1-t2) / 4 exactly.
  Theorem T (tie cap, hand-proved): the argmax set carries at most one
      point per parity class, hence |argmax| <= 2^k (2-D: <= 4, 3-D: <= 8).
  Tightness: 2^k ties constructed on the full lattice (k=1,2), on the
      census cone C (4-tie, 8-tie) and on the census wedges W / W3
      (4-point and 8-point argmaxes) -- single-point argmax is NOT forced
      by the wedge geometry.
  FM1 closed form: the published 3-point tie is exactly 3 of the 4 parity
      classes at A-distance^2 2 from c' = A^{-1} s; the missing class tops
      out at gain 66 (A-distance^2 8) with a 3-point tie whose pairwise
      midpoints are the gain-68/72 points; continuous cone max 147/2 at
      (7/2,7/2) on the diagonal face; integrality gap 3/2.
  Negative example (corner rounding FAILS): an integer PD matrix
      Q' = [[50,-70],[-70,99]] (det 50) with rational s' whose orthant
      integer max is attained at (13,9), which is NOT a corner rounding of
      the continuous maximizer (729/50, 51/5) and NOT a ray optimum -- no
      O(1) "round the continuous max" closed form exists in general.
  Proposition W2c (improved finite reduction, hand-proved): the max of
      phi(t) = 2 t^T s - t^T A t over any integer domain is attained on
      {t in domain : (t-t*)^T A (t-t*) <= D_c} with t* = A^{-1} s and D_c
      the deficit of ANY domain candidate; region-size comparison vs the
      W2b ball bound on every instance.  (When the true max is negative the
      W2b ball only decides the sign, while W2c still locates the max.)

Cross-checks against the pinned published records (transcribed constants;
MANIFEST-sha256 pins the published JSONs byte-exact):
  w2sn-log (K2358): 3 published 2-D Gfun wedge instances.
  pgfm-log (K2359): FM1-FM5 constructed instances.
  wsn-log  (K2357): 2 published 3-D instances.

Usage: run from the kit root; writes output/ts-log.json.
Deterministic: three runs are byte-identical on stdout/stderr/JSON.
"""

import json
import sys
from fractions import Fraction as Fr
from math import isqrt

OUT_PATH = "output/ts-log.json"
K = [0]          # check counter
BAD = [0]        # failure counter


def check(name, ok):
    ok = bool(ok)
    K[0] += 1
    if not ok:
        BAD[0] += 1
    print(("OK   " if ok else "BAD  ") + name)
    return ok


# ---------------------------------------------------------------- exact LA

def vec(x):
    return [Fr(v) for v in x]


def dot(u, v):
    return sum(a * b for a, b in zip(u, v))


def mv(A, v):
    return [dot(row, v) for row in A]


def qf(A, v):
    return dot(v, mv(A, v))


def det2(A):
    return A[0][0] * A[1][1] - A[0][1] * A[1][0]


def det3(A):
    return (A[0][0] * (A[1][1] * A[2][2] - A[1][2] * A[2][1])
            - A[0][1] * (A[1][0] * A[2][2] - A[1][2] * A[2][0])
            + A[0][2] * (A[1][0] * A[2][1] - A[1][1] * A[2][0]))


def trace(A):
    return sum(A[i][i] for i in range(len(A)))


def inv2(A):
    d = Fr(det2(A))
    return [[Fr(A[1][1]) / d, Fr(-A[0][1]) / d],
            [Fr(-A[1][0]) / d, Fr(A[0][0]) / d]]


def inv3(A):
    d = det3(A)
    cof = [[0] * 3 for _ in range(3)]
    for i in range(3):
        for j in range(3):
            rows = [A[r] for r in range(3) if r != i]
            cols = [[row[c] for c in range(3) if c != j] for row in rows]
            cof[i][j] = Fr((-1) ** (i + j)) * det2(cols)
    adj = [[cof[j][i] for j in range(3)] for i in range(3)]
    d = Fr(det3(A))
    return [[Fr(adj[i][j]) / d for j in range(3)] for i in range(3)]


def inv(A):
    return inv2(A) if len(A) == 2 else inv3(A)


def det(A):
    return det2(A) if len(A) == 2 else det3(A)


def floor_sqrt(q):
    q = Fr(q)
    assert q >= 0
    n = isqrt(q.numerator // q.denominator)
    while n * n * q.denominator > q.numerator:
        n -= 1
    while (n + 1) * (n + 1) * q.denominator <= q.numerator:
        n += 1
    return n


def ceil_sqrt(q):
    q = Fr(q)
    assert q > 0
    n = floor_sqrt(q)
    return n if n * n == q else n + 1


def sylvester_pd(A):
    n = len(A)
    for m in range(1, n + 1):
        if m == 1:
            minor = A[0][0]
        elif m == 2:
            minor = det2([row[:2] for row in A[:2]])
        else:
            minor = det3([row[:3] for row in A[:3]])
        if minor <= 0:
            return False
    return True


# ---------------------------------------------------------------- domains

def in_C2(t):
    return t[0] >= t[1] and t[1] >= 0


def in_W2(v):
    return v[0] >= v[1] + 1 and v[1] >= 1


def in_C3(t):
    return t[0] >= t[1] and t[1] >= t[2] and t[2] >= 0


def in_W3(v):
    return v[0] >= v[1] + 1 and v[1] >= 2 and 1 <= v[2] <= v[1] - 1


def enum_C2(R2):
    """All integer t in the cone C={t1>=t2>=0} with |t|^2 <= R2 (exact)."""
    R2 = Fr(R2)
    out = []
    t2 = 0
    while t2 * t2 <= R2:
        hi = floor_sqrt(R2 - t2 * t2)
        for t1 in range(t2, hi + 1):
            out.append((t1, t2))
        t2 += 1
    return out


def count_C3(R2):
    """|{t in C3 : |t|^2 <= R2}| by arithmetic loop (no materialization)."""
    R2 = Fr(R2)
    n = 0
    t3 = 0
    while t3 * t3 <= R2:
        t2 = t3
        while t2 * t2 + t3 * t3 <= R2:
            hi = floor_sqrt(R2 - t2 * t2 - t3 * t3)
            if hi >= t2:
                n += hi - t2 + 1
            t2 += 1
        t3 += 1
    return n


def enum_ball(c, R2, in_dom, pad=2):
    """Integer points v with |v-c|^2 <= R2, filtered by in_dom.  The box is
    padded by `pad` beyond ceil(sqrt(R2)); callers filter the exact ball /
    ellipse condition themselves.  Rigorous superset enumeration."""
    c = vec(c)
    R = ceil_sqrt(R2) + pad
    los = [int(f // 1) - R for f in c]       # floor
    his = [int(-(-f // 1)) + R for f in c]  # ceil
    out = []
    if len(c) == 2:
        for v1 in range(los[0], his[0] + 1):
            for v2 in range(los[1], his[1] + 1):
                v = (v1, v2)
                if in_dom(v) and ((Fr(v[0]) - c[0]) ** 2 + (Fr(v[1]) - c[1]) ** 2) <= R2:
                    out.append(v)
    else:
        for v1 in range(los[0], his[0] + 1):
            for v2 in range(los[1], his[1] + 1):
                for v3 in range(los[2], his[2] + 1):
                    v = (v1, v2, v3)
                    if in_dom(v) and sum((Fr(v[i]) - c[i]) ** 2 for i in range(3)) <= R2:
                        out.append(v)
    return sorted(out)


def par(t):
    return tuple(x % 2 for x in t)


def parity_distinct(pts):
    return len({par(t) for t in pts}) == len(pts)


# ------------------------------------------------------- instance functions

def gval(A, c, eplus, v):
    return Fr(eplus) - qf(A, [Fr(v[i]) - Fr(c[i]) for i in range(len(v))])


def shifts(A, c, v):
    d = [Fr(v[i]) - Fr(c[i]) for i in range(len(v))]
    Av = mv(A, d)
    return [-2 * Av[i] - A[i][i] for i in range(len(v))]


def svec(A, c, m):
    """s = -A(m-c)."""
    d = [Fr(m[i]) - Fr(c[i]) for i in range(len(m))]
    Am = mv(A, d)
    return [-Am[i] for i in range(len(m))]


def gain(A, s, t):
    return 2 * dot(vec(s), vec(t)) - qf(A, vec(t))


def fr_str(x):
    x = Fr(x)
    return str(x.numerator) if x.denominator == 1 else f"{x.numerator}/{x.denominator}"


# ========================================================================
# Pinned published records (transcribed constants; the published JSONs are
# sha256-pinned in MANIFEST-sha256).
# ========================================================================

W2SN = {  # from w2sn-log.json (K2358 kit)
    "K2344win": {"shifts": [-18, -12], "wedge_max": 50,
                 "rows": [([2, 1], "50"), ([3, 1], "32"), ([3, 2], "16"), ([4, 1], "8")]},
    "K2341win": {"shifts": [-12, -3], "wedge_max": 52,
                 "rows": [([2, 1], "52"), ([3, 1], "40"), ([3, 2], "35"),
                          ([4, 1], "22"), ([4, 2], "15"), ([4, 3], "6")]},
    "K2340win": {"shifts": [-8, -18], "wedge_max": 56,
                 "rows": [([2, 1], "56"), ([3, 1], "48"), ([3, 2], "27"),
                          ([4, 1], "38"), ([4, 2], "14"), ([5, 1], "26"), ([6, 1], "12")]},
}

PGFM = {  # from pgfm-log.json (K2359 kit)
    "FM1": {"A": [[2, 1], [1, 2]], "c": [5, 5], "eplus": 150,
            "shifts": [18, 20], "g_at_m": 76, "R2": 200, "wsize": 70,
            "argmax": [[5, 4], [6, 4], [6, 5]], "argmax_g": "148",
            "reversals": [(2, 1), (3, 1), (3, 2), (4, 1), (4, 2), (4, 3), (5, 1),
                          (5, 2), (5, 3), (5, 4), (6, 1), (6, 2), (6, 3), (7, 1),
                          (7, 2), (7, 3), (8, 1), (8, 2), (9, 1), (9, 2), (10, 1), (11, 1)]},
    "FM2": {"A": [[3, -1], [-1, 3]], "c": [0, 0], "eplus": 100,
            "shifts": [-13, -5], "g_at_m": 89, "R2": 75, "wsize": 13,
            "argmax": [[2, 1]], "argmax_g": "89",
            "reversals": [(5, 1), (6, 1)]},
    "FM3": {"A": [[3, -1], [-1, 3]], "c": [Fr(27, 10), Fr(17, 10)], "eplus": 100,
            "shifts": [Fr(-1, 5), Fr(-1, 5)], "g_at_m": Fr(2451, 25), "R2": 75, "wsize": 27,
            "argmax": [[3, 2]], "argmax_g": Fr(2491, 25),
            "reversals": [(3, 1), (4, 1), (5, 1), (6, 1), (6, 2), (7, 1), (7, 2), (8, 1), (8, 2)]},
    "FM4": {"A": [[2, 5], [5, 20]], "c": [-3, 3], "eplus": 308,
            "shifts": [-2, 10], "g_at_m": 278, "R2": Fr(6776, 15), "wsize": 29,
            "argmax": [[2, 1]], "argmax_g": "278",
            "reversals": [(2, 1)]},
    "FM5": {"A": [[2, 1], [1, 2]], "c": [Fr(3, 2), Fr(13, 5)], "eplus": Fr(1791, 50),
            "shifts": [Fr(-4, 5), Fr(17, 5)], "g_at_m": Fr(159, 5), "R2": Fr(1194, 25), "wsize": 11,
            "argmax": [[3, 2]], "argmax_g": Fr(162, 5),
            "reversals": [(2, 1), (3, 1)]},
}

WSN = {  # from wsn-log.json (K2357 kit)
    "K2338": {"A": [[2, 1, 1], [1, 2, 1], [1, 1, 2]], "c": [0, 1, 2], "eplus": 110,
              "shifts": [-14, -10, -6], "wedge_max": 90},
    "K2344OL": {"A": [[6, 2, 2], [2, 2, 1], [2, 1, 2]], "c": [Fr(-1, 2), 1, 2],
                "eplus": Fr(259, 2), "shifts": [-48, -18, -14], "wedge_max": 54},
}

M2 = (2, 1)
M3 = (3, 2, 1)


# ========================================================================
# 2-D instance analysis (published + FM)
# ========================================================================

def analyze_2d(name, A, c, eplus, exp):
    A = [[Fr(x) for x in row] for row in A]
    c = vec(c)
    eplus = Fr(eplus)
    rec = {}
    check(f"{name}:A_symmetric", A[0][1] == A[1][0])
    check(f"{name}:A_PD_sylvester", sylvester_pd(A))
    s = svec(A, c, M2)
    rec["s"] = [fr_str(x) for x in s]
    sh = shifts(A, c, M2)
    rec["vertex_shifts"] = [fr_str(x) for x in sh]
    if exp and "shifts" in exp:
        check(f"{name}:vertex_shifts==pin", [Fr(x) for x in sh] == [Fr(x) for x in exp["shifts"]])
    gm = gval(A, c, eplus, M2)
    rec["g_at_m"] = fr_str(gm)
    if exp and "g_at_m" in exp:
        check(f"{name}:g_at_m==pin", gm == Fr(exp["g_at_m"]))
    tr, dt = trace(A), det(A)
    # ---- S^W = {g >= 0} cap W; ball bound |v-c|^2 <= eplus*tr/det
    R2 = Fr(eplus) * tr / dt
    if exp and "R2" in exp:
        check(f"{name}:R2_ball==pin", R2 == Fr(exp["R2"]))
    sw = [v for v in enum_ball(c, R2, in_W2) if gval(A, c, eplus, v) >= 0]
    sw.sort()
    rec["sw_size"] = len(sw)
    if exp and "wsize" in exp:
        check(f"{name}:wedge_size==pin", len(sw) == exp["wsize"])
    sw2 = [v for v in enum_ball(c, R2, in_W2, pad=4) if gval(A, c, eplus, v) >= 0]
    check(f"{name}:SW_pad_stable", sorted(sw2) == sw)
    if exp and "rows" in exp:
        mine = [[list(v), fr_str(gval(A, c, eplus, v))] for v in sw]
        check(f"{name}:SW_rows==pin", mine == [[r[0], r[1]] for r in exp["rows"]])
    check(f"{name}:g(m)>=0", gm >= 0)
    gmax = max(gval(A, c, eplus, v) for v in sw)
    arg = sorted(v for v in sw if gval(A, c, eplus, v) == gmax)
    rec["wedge_max"] = fr_str(gmax)
    rec["argmax"] = [list(v) for v in arg]
    rec["argmax_size"] = len(arg)
    if exp and "argmax" in exp:
        check(f"{name}:argmax==pin", [list(v) for v in arg] == exp["argmax"])
        check(f"{name}:argmax_g==pin", gmax == Fr(exp["argmax_g"]))
    if exp and "wedge_max" in exp:
        check(f"{name}:wedge_max==pin", gmax == Fr(exp["wedge_max"]))
    check(f"{name}:tie_cap_4", len(arg) <= 4)
    check(f"{name}:argmax_parity_distinct", parity_distinct(arg))
    rest = [gval(A, c, eplus, v) for v in sw if gval(A, c, eplus, v) != gmax]
    rec["runner_up_gap"] = fr_str(gmax - max(rest)) if rest else "NA"
    rev = sorted(v for v in sw if max(shifts(A, c, v)) > 0)
    rec["reversals"] = [list(v) for v in rev]
    if exp and "reversals" in exp:
        check(f"{name}:reversals==pin", [list(v) for v in rev] == [list(v) for v in exp["reversals"]])
    # ---- cone gain problem: phi(t) = 2 t.s - t^T A t over C \ {0}
    cone = {}
    cone["s"] = rec["s"]
    Rw2 = 4 * dot(s, s) * tr * tr / (dt * dt)
    cone["w2b_R2"] = fr_str(Rw2)
    pts = [t for t in enum_C2(Rw2) if t != (0, 0)]
    cone["w2b_count"] = len(pts)
    ball_max = max(gain(A, s, t) for t in pts)
    cone["ball_max_gain"] = fr_str(ball_max)
    # W2c: true max located in the ellipse {deficit <= D_c} around t*,
    # candidate (1,0); ball bound for the ellipse: |t-t*|^2 <= Dc*tr/det.
    tstar = mv(inv2(A), s)
    cone["tstar"] = [fr_str(x) for x in tstar]
    Dc = qf(A, [Fr(1) - tstar[0], Fr(0) - tstar[1]])
    cone["cand_gain"] = fr_str(gain(A, s, (1, 0)))
    reg = [t for t in enum_ball(tstar, Dc * tr / dt, in_C2) if t != (0, 0)]
    reg = [t for t in reg if qf(A, [Fr(t[i]) - tstar[i] for i in range(2)]) <= Dc]
    cone["w2c_count"] = len(reg)
    check(f"{name}:W2c_region_nonempty", len(reg) >= 1)
    w2c_max = max(gain(A, s, t) for t in reg)
    cone["w2c_max_gain"] = fr_str(w2c_max)
    check(f"{name}:W2b_W2c_sign_consistent",
          max(Fr(0), ball_max) == max(Fr(0), w2c_max))
    if w2c_max >= 0:
        check(f"{name}:W2b_equals_true_max", ball_max == w2c_max)
    # W2a: max(0, true cone max gain) == wedge_max - g(m)
    check(f"{name}:W2a_identity", max(Fr(0), w2c_max) == gmax - gm)
    rec["cone"] = cone
    return rec


# ========================================================================
# main
# ========================================================================

def main():
    out = {"kit": "parabola-ddim-moment-curve-s0-l3-argmax-tie-structure-2015z-20261214"}

    # ---------------- Part A: published 2-D Gfun instances
    pub2 = {
        "K2344win": ([[3, 2], [2, 3]], [Fr(-7, 10), Fr(13, 10)], Fr(689, 10), W2SN["K2344win"]),
        "K2341win": ([[3, 1], [1, 1]], [Fr(1, 4), Fr(7, 4)], Fr(473, 8), W2SN["K2341win"]),
        "K2340win": ([[1, Fr(3, 2)], [Fr(3, 2), 6]], [Fr(-6, 5), Fr(4, 5)], Fr(342, 5), W2SN["K2340win"]),
    }
    out["published2d"] = {}
    for name, (A, c, ep, exp) in pub2.items():
        out["published2d"][name] = analyze_2d(name, A, c, ep, exp)

    # ---------------- Part B: FM1-FM5
    out["fm"] = {}
    for name in ["FM1", "FM2", "FM3", "FM4", "FM5"]:
        e = PGFM[name]
        out["fm"][name] = analyze_2d(name, e["A"], e["c"], e["eplus"], e)

    # ---------------- Part C: FM1 complete closed form
    fm1 = {}
    A = [[2, 1], [1, 2]]
    c = [5, 5]
    eplus = 150
    s = svec(A, c, M2)
    check("FM1cf:s==(10,11)", s == [10, 11])
    fm1["s"] = [10, 11]
    tr, dt = 4, 3
    Rw2 = 4 * dot(s, s) * tr * tr / (dt * dt)
    pts = [t for t in enum_C2(Rw2) if t != (0, 0)]
    gmax = max(gain(A, s, t) for t in pts)
    arg = sorted(t for t in pts if gain(A, s, t) == gmax)
    check("FM1cf:cone_max_gain==72", gmax == 72)
    check("FM1cf:cone_argmax=={(3,3),(4,3),(4,4)}", arg == [(3, 3), (4, 3), (4, 4)])
    check("FM1cf:cone_argmax==pgfm_argmax_minus_m",
          [list((M2[0] + t[0], M2[1] + t[1])) for t in arg] == PGFM["FM1"]["argmax"])
    pts2 = [t for t in enum_C2(Rw2 + 8) if t != (0, 0)]
    arg2 = sorted(t for t in pts2 if gain(A, s, t) == gmax)
    check("FM1cf:argmax_pad_stable", arg2 == arg)
    # per-parity-class maxima (rigorous: every class max is > 0, and
    # gain >= 0 forces |t|^2 <= Rw2 by W2b, so the ball sees them all)
    cls = {}
    for t in pts:
        p = par(t)
        gg = gain(A, s, t)
        if p not in cls or gg > cls[p][0]:
            cls[p] = [gg, [t]]
        elif gg == cls[p][0]:
            cls[p][1].append(t)
    check("FM1cf:class_maxima_all_positive", all(cls[p][0] > 0 for p in cls))
    fm1["class_maxima"] = {str(p): [fr_str(cls[p][0]), [list(t) for t in sorted(cls[p][1])]]
                           for p in sorted(cls)}
    check("FM1cf:class_EE_max_72_at_(4,4)", cls[(0, 0)][0] == 72 and cls[(0, 0)][1] == [(4, 4)])
    check("FM1cf:class_OO_max_72_at_(3,3)", cls[(1, 1)][0] == 72 and cls[(1, 1)][1] == [(3, 3)])
    check("FM1cf:class_EO_max_72_at_(4,3)", cls[(0, 1)][0] == 72 and cls[(0, 1)][1] == [(4, 3)])
    check("FM1cf:class_OE_max_66_at_{(3,2),(5,2),(5,4)}",
          cls[(1, 0)][0] == 66 and cls[(1, 0)][1] == [(3, 2), (5, 2), (5, 4)])
    # A-distance structure: c' = A^-1 s, gain = s^T A^-1 s - dist^2
    cinv = inv2(A)
    cc = mv(cinv, s)
    check("FM1cf:cprime==(3,4)", cc == [3, 4])
    check("FM1cf:cprime_not_in_C", not in_C2(cc))
    sAs = dot(s, cc)
    check("FM1cf:sA^-1s==74", sAs == 74)
    fm1["cprime"] = [3, 4]
    fm1["sAinv"] = 74
    for t in [(3, 3), (4, 3), (4, 4)]:
        d2 = qf(A, [t[i] - cc[i] for i in range(2)])
        check(f"FM1cf:dist2({t})==2", d2 == 2)
        check(f"FM1cf:gain_identity({t})", sAs - d2 == gain(A, s, t))
    for t in [(3, 2), (5, 2), (5, 4)]:
        d2 = qf(A, [t[i] - cc[i] for i in range(2)])
        check(f"FM1cf:dist2({t})==8", d2 == 8)
        check(f"FM1cf:gain_identity({t})", sAs - d2 == gain(A, s, t))
    fm1["maximizer_dist2"] = 2
    fm1["missing_class_dist2"] = 8
    # continuous cone max: interior critical point outside the cone; the
    # max over the closed real cone lies on a face
    f1 = lambda k: 2 * k * 10 - 2 * k * k          # face (1,0), vertex k=5
    f2 = lambda k: 2 * k * 21 - 6 * k * k          # face (1,1), vertex k=7/2
    check("FM1cf:face10_vertex_value_50", f1(Fr(5)) == 50)
    check("FM1cf:face11_vertex_value_147/2", f2(Fr(7, 2)) == Fr(147, 2))
    cont_max = max(f1(Fr(5)), f2(Fr(7, 2)))
    fm1["continuous_cone_max"] = fr_str(cont_max)
    fm1["continuous_argmax"] = [fr_str(Fr(7, 2)), fr_str(Fr(7, 2))]
    check("FM1cf:continuous_max==147/2", cont_max == Fr(147, 2))
    check("FM1cf:integrality_gap==3/2", cont_max - gmax == Fr(3, 2))
    # midpoint gap identity on maximizer pairs and level-66 pairs
    def midgap(A_, s_, t1, t2):
        mid = [Fr(t1[i] + t2[i], 2) for i in range(len(t1))]
        return (gain(A_, s_, mid)
                - Fr(gain(A_, s_, t1) + gain(A_, s_, t2), 2)
                == qf(A_, [t1[i] - t2[i] for i in range(len(t1))]) / 4)
    for t1, t2 in [((3, 3), (4, 3)), ((3, 3), (4, 4)), ((4, 3), (4, 4)),
                   ((3, 2), (5, 2)), ((3, 2), (5, 4)), ((5, 2), (5, 4))]:
        check(f"FM1cf:midgap({t1},{t2})", midgap(A, s, t1, t2))
    # the level-66 triple's midpoints are the 68/72 points (all > 66: no
    # Lemma-P contradiction, the lemma only binds the GLOBAL argmax)
    check("FM1cf:mid(3,2;5,2)=(4,2)_gain68", gain(A, s, (4, 2)) == 68)
    check("FM1cf:mid(3,2;5,4)=(4,3)_gain72", gain(A, s, (4, 3)) == 72)
    check("FM1cf:mid(5,2;5,4)=(5,3)_gain68", gain(A, s, (5, 3)) == 68)
    # W2b vs W2c region sizes for FM1
    fm1["w2b_count"] = len(pts)
    Dc = qf(A, [1 - cc[0], 0 - cc[1]])
    reg = [t for t in enum_ball(cc, Dc * tr / dt, in_C2) if t != (0, 0)]
    reg = [t for t in reg if qf(A, [t[i] - cc[i] for i in range(2)]) <= Dc]
    fm1["w2c_count"] = len(reg)
    check("FM1cf:W2c_contains_max", max(gain(A, s, t) for t in reg) == gmax)
    out["fm1_closed_form"] = fm1

    # ---------------- Part D: published 3-D instances
    out["published3d"] = {}
    for name, e in WSN.items():
        A = [[Fr(x) for x in row] for row in e["A"]]
        c = vec(e["c"])
        eplus = Fr(e["eplus"])
        rec = {}
        check(f"{name}:A_symmetric", all(A[i][j] == A[j][i] for i in range(3) for j in range(3)))
        check(f"{name}:A_PD_sylvester", sylvester_pd(A))
        s = svec(A, c, M3)
        rec["s"] = [fr_str(x) for x in s]
        sh = shifts(A, c, M3)
        rec["vertex_shifts"] = [fr_str(x) for x in sh]
        check(f"{name}:vertex_shifts==pin", [Fr(x) for x in sh] == [Fr(x) for x in e["shifts"]])
        gm = gval(A, c, eplus, M3)
        rec["g_at_m"] = fr_str(gm)
        check(f"{name}:g(m)==pin_wedge_max", gm == Fr(e["wedge_max"]))
        tr, dt = trace(A), det(A)
        # wedge argmax over W3: superlevel {g >= g(m)} cap W3,
        # ball bound |v-c|^2 <= (eplus-g(m)) * tr^2/det  (lam_min >= det/tr^2)
        R2 = (eplus - gm) * tr * tr / dt
        sup = [v for v in enum_ball(c, R2, in_W3) if gval(A, c, eplus, v) >= gm]
        sup.sort()
        gmax = max(gval(A, c, eplus, v) for v in sup)
        arg = sorted(v for v in sup if gval(A, c, eplus, v) == gmax)
        rec["wedge_max"] = fr_str(gmax)
        rec["argmax"] = [list(v) for v in arg]
        check(f"{name}:wedge_argmax=={{(3,2,1)}}", arg == [M3])
        check(f"{name}:wedge_max==pin", gmax == Fr(e["wedge_max"]))
        check(f"{name}:tie_cap_8", len(arg) <= 8)
        check(f"{name}:argmax_parity_distinct", parity_distinct(arg))
        sup2 = [v for v in enum_ball(c, R2, in_W3, pad=4) if gval(A, c, eplus, v) >= gm]
        check(f"{name}:superlevel_pad_stable", sorted(sup2) == sup)
        # cone gain problem: W2b(3-D) count vs W2c count
        cone = {}
        Rw2 = 4 * dot(s, s) * tr ** 4 / (dt * dt)
        cone["w2b_R2"] = fr_str(Rw2)
        cone["w2b_count"] = count_C3(Rw2)
        tstar = mv(inv3(A), s)
        cone["tstar"] = [fr_str(x) for x in tstar]
        Dc = qf(A, [Fr(1) - tstar[0], Fr(0) - tstar[1], Fr(0) - tstar[2]])
        reg = [t for t in enum_ball(tstar, Dc * tr * tr / dt, in_C3) if t != (0, 0, 0)]
        reg = [t for t in reg if qf(A, [Fr(t[i]) - tstar[i] for i in range(3)]) <= Dc]
        cone["w2c_count"] = len(reg)
        cone["cand_gain"] = fr_str(gain(A, s, (1, 0, 0)))
        w2c_max = max(gain(A, s, t) for t in reg)
        cone["w2c_max_gain"] = fr_str(w2c_max)
        check(f"{name}:W2c_region_nonempty", len(reg) >= 1)
        check(f"{name}:cone_max_negative", w2c_max < 0)
        # W2a-3D: max(0, true cone max gain) == wedge_max - g(m) == 0
        check(f"{name}:W2a_identity", max(Fr(0), w2c_max) == gmax - gm)
        # cross-check: second level inside the superlevel is a valid lower
        # bound of the true cone max (superlevel may be exactly {m})
        rest = [gval(A, c, eplus, v) for v in sup if v != M3]
        if rest:
            check(f"{name}:second_level_le_cone_max", max(rest) - gm <= w2c_max)
        else:
            check(f"{name}:superlevel_exactly_m", sup == [M3])
        rec["cone"] = cone
        out["published3d"][name] = rec

    # ---------------- Part E: tightness of the 2^k cap
    tight = {}

    # E1: k=1, cap 2 on Z: phi(t) = 6t - 6t^2, vertex t=1/2, tie {0,1}
    s1 = [3]
    vals = {t: 2 * s1[0] * t - 6 * t * t for t in range(-5, 7)}
    mx = max(vals.values())
    arg1 = sorted(t for t in vals if vals[t] == mx)
    check("TIE2:max==0", mx == 0)
    check("TIE2:argmax=={0,1}", arg1 == [0, 1])
    check("TIE2:cap_2", len(arg1) <= 2)
    tight["TIE2"] = {"domain": "Z", "max": fr_str(mx), "argmax": arg1}

    # E2: k=2 full lattice: A=I, s=(1/2,1/2): max 0 at 4 points
    A2 = [[1, 0], [0, 1]]
    s2 = [Fr(1, 2), Fr(1, 2)]
    box = [(a, b) for a in range(-3, 5) for b in range(-3, 5)]
    vals = {t: gain(A2, s2, t) for t in box}
    mx = max(vals.values())
    arg2 = sorted(t for t in box if vals[t] == mx)
    check("LATT4:max==0", mx == 0)
    check("LATT4:argmax==cube_corners", arg2 == [(0, 0), (0, 1), (1, 0), (1, 1)])
    check("LATT4:cap_4_tight", len(arg2) == 4)
    check("LATT4:parity_distinct", parity_distinct(arg2))
    tight["LATT4"] = {"domain": "Z^2", "max": fr_str(mx), "argmax": [list(t) for t in arg2]}

    # E3: 2-D census cone 4-tie: A=I, s=(5/2,3/2), phi over C \ {0}
    s3 = [Fr(5, 2), Fr(3, 2)]
    Rw2 = 4 * dot(s3, s3)  # lam_min = 1
    pts = [t for t in enum_C2(Rw2) if t != (0, 0)]
    mx = max(gain(A2, s3, t) for t in pts)
    arg3 = sorted(t for t in pts if gain(A2, s3, t) == mx)
    check("TIE4cone:max==8", mx == 8)
    check("TIE4cone:argmax=={(2,1),(3,1),(2,2),(3,2)}",
          arg3 == [(2, 1), (2, 2), (3, 1), (3, 2)])
    check("TIE4cone:cap_4_tight", len(arg3) == 4)
    check("TIE4cone:parity_distinct", parity_distinct(arg3))
    pts2 = [t for t in enum_C2(Rw2 + 8) if t != (0, 0)]
    check("TIE4cone:pad_stable",
          sorted(t for t in pts2 if gain(A2, s3, t) == mx) == arg3)
    tight["TIE4cone"] = {"domain": "C\\{0}", "max": fr_str(mx), "argmax": [list(t) for t in arg3]}

    # E4: 2-D census wedge 4-point argmax: A=I, c=(9/2,5/2), e+=0, m=(2,1)
    c4 = [Fr(9, 2), Fr(5, 2)]
    eplus4 = 0
    gm4 = gval(A2, c4, eplus4, M2)
    R2 = (eplus4 - gm4) * 2  # tr/det = 2
    sup = [v for v in enum_ball(c4, R2, in_W2) if gval(A2, c4, eplus4, v) >= gm4]
    gmax4 = max(gval(A2, c4, eplus4, v) for v in sup)
    arg4 = sorted(v for v in sup if gval(A2, c4, eplus4, v) == gmax4)
    check("TIE4wedge:argmax=={(4,2),(5,2),(4,3),(5,3)}",
          arg4 == [(4, 2), (4, 3), (5, 2), (5, 3)])
    check("TIE4wedge:cap_4_tight", len(arg4) == 4)
    check("TIE4wedge:parity_distinct", parity_distinct(arg4))
    check("TIE4wedge:g==-1/2", gmax4 == Fr(-1, 2))
    sup2 = [v for v in enum_ball(c4, R2, in_W2, pad=4)
            if gval(A2, c4, eplus4, v) >= gm4]
    check("TIE4wedge:pad_stable",
          sorted(v for v in sup2 if gval(A2, c4, eplus4, v) == gmax4) == arg4)
    tight["TIE4wedge"] = {"domain": "W", "max": fr_str(gmax4),
                          "argmax": [list(v) for v in arg4], "g_at_m": fr_str(gm4)}

    # E5: 3-D census cone 8-tie: A=I3, s=(5/2,3/2,1/2) over C3 \ {0}
    A3 = [[1, 0, 0], [0, 1, 0], [0, 0, 1]]
    s5 = [Fr(5, 2), Fr(3, 2), Fr(1, 2)]
    Rw2 = 4 * dot(s5, s5)  # lam_min = 1
    pts = [t for t in enum_ball([0, 0, 0], Rw2, in_C3) if t != (0, 0, 0)]
    mx = max(gain(A3, s5, t) for t in pts)
    arg5 = sorted(t for t in pts if gain(A3, s5, t) == mx)
    corners = sorted((a, b, c) for a in (2, 3) for b in (1, 2) for c in (0, 1))
    check("TIE8cone:max==8", mx == 8)
    check("TIE8cone:argmax==8_corners", arg5 == corners)
    check("TIE8cone:cap_8_tight", len(arg5) == 8)
    check("TIE8cone:parity_distinct", parity_distinct(arg5))
    pts2 = [t for t in enum_ball([0, 0, 0], Rw2 + 8, in_C3) if t != (0, 0, 0)]
    check("TIE8cone:pad_stable",
          sorted(t for t in pts2 if gain(A3, s5, t) == mx) == arg5)
    tight["TIE8cone"] = {"domain": "C3\\{0}", "max": fr_str(mx), "argmax": [list(t) for t in arg5]}

    # E6: 3-D census wedge 8-point argmax: A=I3, c=m+s, e+=0
    c6 = [Fr(11, 2), Fr(7, 2), Fr(3, 2)]
    eplus6 = 0
    gm6 = gval(A3, c6, eplus6, M3)
    R2 = (eplus6 - gm6) * 9  # tr^2/det = 9 for I3
    sup = [v for v in enum_ball(c6, R2, in_W3) if gval(A3, c6, eplus6, v) >= gm6]
    gmax6 = max(gval(A3, c6, eplus6, v) for v in sup)
    arg6 = sorted(v for v in sup if gval(A3, c6, eplus6, v) == gmax6)
    want = sorted((M3[0] + a, M3[1] + b, M3[2] + c)
                  for a in (2, 3) for b in (1, 2) for c in (0, 1))
    check("TIE8wedge:argmax==8_points", arg6 == want)
    check("TIE8wedge:cap_8_tight", len(arg6) == 8)
    check("TIE8wedge:parity_distinct", parity_distinct(arg6))
    check("TIE8wedge:g==-3/4", gmax6 == Fr(-3, 4))
    sup2 = [v for v in enum_ball(c6, R2, in_W3, pad=4)
            if gval(A3, c6, eplus6, v) >= gm6]
    check("TIE8wedge:pad_stable",
          sorted(v for v in sup2 if gval(A3, c6, eplus6, v) == gmax6) == arg6)
    tight["TIE8wedge"] = {"domain": "W3", "max": fr_str(gmax6),
                          "argmax": [list(v) for v in arg6], "g_at_m": fr_str(gm6)}
    out["tightness"] = tight

    # ---------------- Part F: Lemma P grounding
    lp = {}
    ok_id = True
    for (A_, s_, t1, t2) in [
        (A, s, (2, 5), (6, 1)), (A, s, (0, 0), (4, 4)),
        (A2, s3, (1, 0), (4, 3)), (A3, s5, (1, 1, 1), (5, 2, 0)),
    ]:
        mid = [Fr(t1[i] + t2[i], 2) for i in range(len(t1))]
        lhs = gain(A_, s_, mid) - Fr(gain(A_, s_, t1) + gain(A_, s_, t2), 2)
        rhs = qf(A_, [t1[i] - t2[i] for i in range(len(t1))]) / 4
        ok_id = ok_id and lhs == rhs
    check("LemmaP:midgap_identity_spot_checks", ok_id)
    grid = [t for t in enum_C2(400)]
    check("LemmaP:cone2_pointed_grid",
          all(not in_C2((-t[0], -t[1])) or t == (0, 0) for t in grid))
    ok_mid = True
    for t1 in grid[:120]:
        for t2 in grid[:120]:
            if t1 != t2 and all((t1[i] - t2[i]) % 2 == 0 for i in range(2)):
                mid = ((t1[0] + t2[0]) // 2, (t1[1] + t2[1]) // 2)
                if not in_C2(mid) or mid == (0, 0):
                    ok_mid = False
    check("LemmaP:cone2_midpoint_closure_grid", ok_mid)
    wgrid = [(a, b) for a in range(-6, 14) for b in range(-6, 14) if in_W2((a, b))]
    ok_w = True
    for v1 in wgrid:
        for v2 in wgrid:
            if v1 != v2 and all((v1[i] - v2[i]) % 2 == 0 for i in range(2)):
                mid = ((v1[0] + v2[0]) // 2, (v1[1] + v2[1]) // 2)
                if not in_W2(mid) or mid == M2:
                    ok_w = False
    check("LemmaP:W2_midpoint_closure_and_mid_ne_m_grid", ok_w)
    multi = []
    for sect in [out["published2d"], out["fm"]]:
        for nm, rec in sect.items():
            if rec["argmax_size"] >= 2:
                multi.append((nm, [tuple(v) for v in rec["argmax"]]))
    for nm, rec in out["published3d"].items():
        if len(rec["argmax"]) >= 2:
            multi.append((nm, [tuple(v) for v in rec["argmax"]]))
    for nm, a3 in [("TIE4cone", [tuple(t) for t in arg3]),
                   ("TIE4wedge", [tuple(v) for v in arg4]),
                   ("TIE8cone", [tuple(t) for t in arg5]),
                   ("TIE8wedge", [tuple(v) for v in arg6]),
                   ("LATT4", [tuple(t) for t in arg2]),
                   ("TIE2", [(t,) for t in arg1])]:
        multi.append((nm, a3))
    ok_odd = True
    for nm, pts_ in multi:
        for i in range(len(pts_)):
            for j in range(i + 1, len(pts_)):
                if all((pts_[i][d] - pts_[j][d]) % 2 == 0 for d in range(len(pts_[i]))):
                    ok_odd = False
    check("LemmaP:all_multi_argmax_pairwise_odd", ok_odd)
    lp["multi_argmax_instances"] = [m[0] for m in multi]
    out["lemmaP"] = lp

    # ---------------- Part G: negative example -- corner rounding fails
    neg = {}
    Q = [[50, -70], [-70, 99]]
    check("NEG:Q_integer", all(Fr(x).denominator == 1 for r in Q for x in r))
    check("NEG:Q_PD_sylvester", sylvester_pd(Q))
    check("NEG:det==50", det2(Q) == 50)
    sq = [15, Fr(-54, 5)]
    neg["s"] = [fr_str(x) for x in sq]
    xstar = mv(inv2(Q), sq)
    check("NEG:xstar==(729/50,51/5)", xstar == [Fr(729, 50), Fr(51, 5)])
    check("NEG:xstar_in_open_orthant", all(x > 0 for x in xstar))
    neg["xstar"] = [fr_str(x) for x in xstar]
    phistar = dot(sq, xstar)  # = s^T Q^-1 s
    check("NEG:phistar==5427/50", phistar == Fr(5427, 50))
    neg["continuous_max"] = fr_str(phistar)

    def phix(x):
        return 2 * dot(sq, [Fr(x[0]), Fr(x[1])]) - qf(Q, [Fr(x[0]), Fr(x[1])])

    corners = sorted((a, b) for a in (int(xstar[0] // 1), int(-(-xstar[0] // 1)))
                     for b in (int(xstar[1] // 1), int(-(-xstar[1] // 1))))
    check("NEG:corners=={(14,10),(14,11),(15,10),(15,11)}",
          corners == [(14, 10), (14, 11), (15, 10), (15, 11)])
    cbest = max(corners, key=lambda x: (phix(x), -x[0], -x[1]))
    check("NEG:corner_best==(14,10)", cbest == (14, 10))
    check("NEG:corner_best_value==104", phix((14, 10)) == 104)
    # W2c ellipse around x* with D_c = deficit of the corner best;
    # ball bound for the ellipse: |x-x*|^2 <= Dc*tr/det (lam_min >= det/tr)
    Dc = qf(Q, [Fr(cbest[0]) - xstar[0], Fr(cbest[1]) - xstar[1]])
    check("NEG:Dc==227/50", Dc == Fr(227, 50))
    trq, dtq = trace(Q), det2(Q)
    inorth = lambda v: v[0] >= 0 and v[1] >= 0
    reg = [t for t in enum_ball(xstar, Dc * trq / dtq, inorth) if t != (0, 0)]
    reg = [t for t in reg if qf(Q, [Fr(t[i]) - xstar[i] for i in range(2)]) <= Dc]
    reg.sort()
    check("NEG:ellipse=={(13,9),(14,10),(17,12)}", reg == [(13, 9), (14, 10), (17, 12)])
    reg2 = [t for t in enum_ball(xstar, Dc * trq / dtq, inorth, pad=6) if t != (0, 0)]
    reg2 = [t for t in reg2 if qf(Q, [Fr(t[i]) - xstar[i] for i in range(2)]) <= Dc]
    check("NEG:ellipse_pad_stable", sorted(reg2) == reg)
    check("NEG:true_max==533/5_at_(13,9)", phix((13, 9)) == Fr(533, 5))
    check("NEG:max_unique_in_ellipse",
          [t for t in reg if phix(t) == phix((13, 9))] == [(13, 9)])
    check("NEG:(13,9)_not_a_corner", (13, 9) not in corners)
    ray_a = max((phix((a, 0)), a) for a in range(1, 61))
    ray_b = max((phix((0, b)), b) for b in range(1, 61))
    check("NEG:ray_a_max==-20_at_(1,0)", ray_a == (-20, 1))
    check("NEG:ray_b_max<0", ray_b[0] < 0)
    check("NEG:true_max_beats_rays", phix((13, 9)) > max(ray_a[0], ray_b[0]))
    check("NEG:corner_rounding_gap==13/5", phix((13, 9)) - phix((14, 10)) == Fr(13, 5))
    # W2b region (ball bound) count vs W2c ellipse count
    Rw2 = 4 * dot(sq, sq) * trq * trq / (dtq * dtq)
    neg["w2b_R2"] = fr_str(Rw2)
    cnt = 0
    R = floor_sqrt(Rw2)
    for a in range(0, R + 1):
        cnt += floor_sqrt(Rw2 - a * a) + 1
    cnt -= 1  # remove origin
    neg["w2b_count"] = cnt
    neg["w2c_count"] = len(reg)
    check("NEG:W2c_contains_true_max", phix((13, 9)) == max(phix(t) for t in reg))
    # lambda_min of Q: roots of l^2 - 149 l + 50; det/tr bound nearly tight
    p = lambda x: x * x - 149 * x + 50
    check("NEG:lam_min>det/tr", p(Fr(dtq, trq)) > 0 and p(Fr(0)) > 0)
    check("NEG:lam_min<1<lam_max", p(Fr(1)) < 0)
    check("NEG:integrality_gap==97/50", phistar - phix((13, 9)) == Fr(97, 50))
    out["negative"] = neg

    # ---------------- Part H: summary tables
    cap_table = []
    for sect in [out["published2d"], out["fm"]]:
        for nm, rec in sect.items():
            cap_table.append({"instance": nm, "k": 2,
                              "argmax_size": rec["argmax_size"], "cap": 4})
    for nm, rec in out["published3d"].items():
        cap_table.append({"instance": nm, "k": 3,
                          "argmax_size": len(rec["argmax"]), "cap": 8})
    for nm, kk, sz, cap in [("TIE2", 1, len(arg1), 2), ("LATT4", 2, len(arg2), 4),
                            ("TIE4cone", 2, len(arg3), 4), ("TIE4wedge", 2, len(arg4), 4),
                            ("TIE8cone", 3, len(arg5), 8), ("TIE8wedge", 3, len(arg6), 8)]:
        cap_table.append({"instance": nm, "k": kk, "argmax_size": sz, "cap": cap})
    out["tie_cap_table"] = cap_table
    check("SUM:all_argmax_within_cap", all(r["argmax_size"] <= r["cap"] for r in cap_table))
    reg_table = []
    for sect in [out["published2d"], out["fm"]]:
        for nm, rec in sect.items():
            reg_table.append({"instance": nm, "k": 2,
                              "w2b_count": rec["cone"]["w2b_count"],
                              "w2c_count": rec["cone"]["w2c_count"]})
    for nm, rec in out["published3d"].items():
        reg_table.append({"instance": nm, "k": 3,
                          "w2b_count": rec["cone"]["w2b_count"],
                          "w2c_count": rec["cone"]["w2c_count"]})
    reg_table.append({"instance": "NEG", "k": 2,
                      "w2b_count": neg["w2b_count"], "w2c_count": neg["w2c_count"]})
    out["region_size_table"] = reg_table
    check("SUM:W2c_le_W2b_on_all_run_instances",
          all(r["w2c_count"] <= r["w2b_count"] for r in reg_table))

    out["checks"] = K[0]
    out["failures"] = BAD[0]
    with open(OUT_PATH, "w") as f:
        json.dump(out, f, indent=1, sort_keys=True)
        f.write("\n")
    if BAD[0] == 0:
        print(f"TIESTRUCTURE_OK checks={K[0]} failures=0")
        return 0
    print(f"TIESTRUCTURE_FAIL checks={K[0]} failures={BAD[0]}")
    return 1


if __name__ == "__main__":
    sys.exit(main())
