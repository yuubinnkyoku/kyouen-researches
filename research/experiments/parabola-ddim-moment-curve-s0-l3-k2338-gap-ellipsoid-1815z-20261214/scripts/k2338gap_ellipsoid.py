#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
=== L3 K2338-GAP-ELLIPSOID: the exact ellipsoid identity of the K2338
off-lattice corner gap, the COMPLETE integer superlevel set, and the
finiteness/decidability core of the monotonicity-kill pattern ===

Setting (identical to K2346 / the K2338FW kit): the K2338 off-lattice
corner gap
  g(b,d,f) = 20*(b+d+f+6) - QF(b,d,f),
  QF(b,d,f) = 2(b^2+d^2+f^2+bd+bf+df) + 14b + 12d + 10f + 24.

THEOREM E (PROVED, S1-S3): the exact completing-the-square identity
  g(b,d,f) = 110 - [ b^2 + (d-1)^2 + (f-2)^2 + (b+d+f-3)^2 ].
The bracket is (v-c)^T M (v-c) with c = (0,1,2) and
M = [[2,1,1],[1,2,1],[1,1,2]] = I + J, so g is strictly concave with
a UNIQUE maximum g(0,1,2) = 110 (an OFF-wedge point), and
M = I + J gives the exact lower bound (v-c)^T M (v-c) >= ||v-c||^2
(the lambda_min(M) = 1 fact as an identity, not an estimate).

COROLLARY (COMPUTED, S4): the COMPLETE integer superlevel set
  S = {v in Z^3 : g(v) >= 0}
is the set of integer points of the explicit ellipsoid
  b^2 + (d-1)^2 + (f-2)^2 + (b+d+f-3)^2 <= 110,
contained in the box b in [-10,10], d in [-9,11], f in [-8,12]
(each squared term is >= 0 and <= 110).  The enumeration is complete
(double-checked against the independent path g = 20m - QF on a
strictly larger box).

WEDGE TIE-IN (S5): S intersected with the wedge
W = {b >= d+1, d >= 2, 1 <= f <= d-1} is EXACTLY the 14 visible
corner points of K2346 (byte-equal to the published fw-log W2 list):
the visible-corner classification is decidable by direct enumeration
of the ellipsoid, with no monotonicity argument needed.

GENERAL LEMMA (proved in the item; S6 instantiates): for any corner
gap of the family shape g(v) = 20*(a.v + m0) - (v^T M v + c.v + c0)
with M positive definite, {g >= 0} is finite and contained in the
explicit ball ||v|| <= R, R = (||20a-c|| + sqrt(||20a-c||^2 +
4*lambda_min(M)*max(20m0-c0, 0))) / (2*lambda_min(M)).  For K2338:
||d|| = sqrt(200), e = 96, lambda = 1, R = (sqrt(200)+sqrt(584))/2,
R^2 = 196 + 20*sqrt(73) ~= 366.88, so g >= 0 implies b^2+d^2+f^2
<= 366 unconditionally (machine-confirmed on S; the exact ellipsoid
gives the sharper ||v||^2 <= 161).

Protocol: zero import; exact integer arithmetic except the two
declared float comparisons (R^2 and the ellipsoid ball, both with
wide safety margins).  Deterministic; run twice, byte-identical.
Final line K2338GAP_OK.
"""
import hashlib
import json
import math
import os
import sys

KIT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EXPROOT = os.path.dirname(KIT)
FWLOG = os.path.join(
    EXPROOT, "parabola-ddim-moment-curve-s0-l3-k2338-corner-"
    "fullwedge-1745z-20261214", "output", "fw-log.json")
PIN_FWLOG = ("06f582f3f3775cf5ad3ca9baf2af918bfa8da416505ae0ed7463"
             "a8ae27c2e4b0")

CHECKS = [0]
FAILS = [0]


def ok(cond, msg):
    CHECKS[0] += 1
    if not cond:
        FAILS[0] += 1
        print("FAIL: " + msg)


def sha256file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        h.update(f.read())
    return h.hexdigest()


def qf(b, d, f):
    return (2 * (b * b + d * d + f * f + b * d + b * f + d * f) +
            14 * b + 12 * d + 10 * f + 24)


def gap(b, d, f):
    """the gap, via the published definition (independent path)."""
    return 20 * (b + d + f + 6) - qf(b, d, f)


def ell(b, d, f):
    """the ellipsoid quadratic (v-c)^T M (v-c), c = (0,1,2)."""
    return b * b + (d - 1) ** 2 + (f - 2) ** 2 + (b + d + f - 3) ** 2


def gap2(b, d, f):
    """the gap via the claimed ellipsoid identity."""
    return 110 - ell(b, d, f)


# the K2346 README 14-point table (claimed values)
README14 = [(3, 2, 1, 90), (4, 2, 1, 76), (4, 3, 1, 64), (4, 3, 2, 54),
            (5, 2, 1, 58), (5, 3, 1, 44), (5, 3, 2, 32), (5, 4, 1, 26),
            (5, 4, 2, 12), (6, 2, 1, 36), (6, 3, 1, 20), (6, 3, 2, 6),
            (6, 4, 1, 0), (7, 2, 1, 10)]

WEDGE = lambda b, d, f: (b >= d + 1 and d >= 2 and 1 <= f <= d - 1)


def main():
    out = {"kit": "parabola-ddim-moment-curve-s0-l3-k2338-gap-"
           "ellipsoid-1815z-20261214"}

    # ---------------- S0: dependency pin ----------------
    ok(sha256file(FWLOG) == PIN_FWLOG, "S0: fw-log.json pin")
    with open(FWLOG) as f:
        fw = json.load(f)
    out["S0"] = {"pins": 1}

    # ---------------- S1: the ellipsoid identity ----------------
    # both sides are degree-2 in each variable: vanishing of the
    # difference on a 7+-point product grid per variable is a
    # complete proof; the grid includes negatives and large points.
    vals = list(range(-4, 8)) + [50, 97, 150]
    bad = 0
    for b in vals:
        for d in vals:
            for f in vals:
                if gap(b, d, f) != gap2(b, d, f):
                    bad += 1
    ok(bad == 0, "S1: ellipsoid identity on the grid (%d bad)" % bad)
    # the quadratic part of QF is ||v||^2 + (sum v)^2 (the M = I+J
    # identity, the positive-definiteness certificate)
    bad = 0
    for b in vals:
        for d in vals:
            for f in vals:
                if (2 * (b * b + d * d + f * f + b * d + b * f + d * f) !=
                        b * b + d * d + f * f + (b + d + f) ** 2):
                    bad += 1
    ok(bad == 0, "S1: QF quadratic part == ||v||^2+(sum)^2 (%d)" % bad)
    out["S1"] = {"identity": "g = 110 - [b^2+(d-1)^2+(f-2)^2+(b+d+f-3)^2]",
                "center": [0, 1, 2], "max_gap": 110}

    # ---------------- S2: positive definiteness, exact ----------------
    # Sylvester's criterion on M = [[2,1,1],[1,2,1],[1,1,2]]:
    m1 = 2
    m2 = 2 * 2 - 1 * 1
    m3 = (2 * (2 * 2 - 1 * 1) - 1 * (1 * 2 - 1 * 1) +
          1 * (1 * 1 - 2 * 1))
    ok(m1 == 2 and m2 == 3 and m3 == 4,
       "S2: Sylvester minors 2/3/4")
    # lambda_min(M) = 1 as an identity: ell(v) - ||v-c||^2 = (sum-3)^2
    bad = 0
    for b in range(-6, 10):
        for d in range(-6, 10):
            for f in range(-6, 10):
                if ell(b, d, f) - ((b - 0) ** 2 + (d - 1) ** 2 +
                                   (f - 2) ** 2) != (b + d + f - 3) ** 2:
                    bad += 1
    ok(bad == 0, "S2: ell - ||v-c||^2 == (sum-3)^2 (%d)" % bad)
    # characteristic polynomial (2-x)^3 - 3(2-x) + 2 == (1-x)^2(4-x):
    bad = 0
    for x in range(-5, 12):
        lhs = (2 - x) ** 3 - 3 * (2 - x) + 2
        rhs = (1 - x) ** 2 * (4 - x)
        if lhs != rhs:
            bad += 1
    ok(bad == 0, "S2: char poly == (1-x)^2(4-x) (%d)" % bad)
    out["S2"] = {"sylvester": [2, 3, 4], "lambda_min": 1,
                 "eig": [1, 1, 4]}

    # ---------------- S3: the unique maximum ----------------
    ok(gap2(0, 1, 2) == 110 and gap(0, 1, 2) == 110,
       "S3: max gap 110 at (0,1,2)")
    bad = 0
    for b in range(-13, 14):
        for d in range(-13, 14):
            for f in range(-13, 14):
                v = (b, d, f)
                if gap2(b, d, f) > 110:
                    bad += 1
                if gap2(b, d, f) == 110 and v != (0, 1, 2):
                    bad += 1
    ok(bad == 0, "S3: unique maximum violated (%d)" % bad)
    ok(not WEDGE(0, 1, 2), "S3: the maximizer is OFF-wedge")

    # ---------------- S4: the COMPLETE superlevel set ----------------
    # containment: each squared term >= 0 and <= 110
    ok(10 * 10 <= 110 < 11 * 11, "S4: b-bound |b| <= 10")
    ok((-9 - 1) ** 2 <= 110 < 11 ** 2 and (11 - 1) ** 2 <= 110,
       "S4: d-bound")
    ok((-8 - 2) ** 2 <= 110 < 11 ** 2 and (12 - 2) ** 2 <= 110,
       "S4: f-bound")
    S = []
    for b in range(-10, 11):
        for d in range(-9, 12):
            for f in range(-8, 13):
                if ell(b, d, f) <= 110:
                    S.append((b, d, f))
    # independent-path double check on the whole box
    bad = 0
    for b in range(-10, 11):
        for d in range(-9, 12):
            for f in range(-8, 13):
                inside = ell(b, d, f) <= 110
                via_def = gap(b, d, f) >= 0
                if inside != via_def:
                    bad += 1
    ok(bad == 0, "S4: membership flip vs independent path (%d)" % bad)
    # completeness: a strictly larger box finds nothing new
    extra = []
    for b in range(-14, 15):
        for d in range(-13, 15):
            for f in range(-12, 16):
                if gap(b, d, f) >= 0:
                    if not (-10 <= b <= 10 and -9 <= d <= 11 and
                            -8 <= f <= 12):
                        extra.append((b, d, f))
    ok(extra == [], "S4: superlevel point outside the box (%s)" % extra)
    out["S4"] = {"size": len(S)}

    # ---------------- S5: the wedge intersection == the 14 points ----
    Sw = sorted(v for v in S if WEDGE(*v))
    mine = sorted((b, d, f, b + d + f + 6, gap(b, d, f)) for (b, d, f)
                  in Sw)
    ok(sorted((v[0], v[1], v[2], v[4]) for v in mine) ==
       sorted(README14), "S5: wedge intersection != README 14")
    pub14 = sorted((p[0], p[1], p[2], p[3], p[4])
                   for p in fw["W2"]["points"])
    ok(mine == pub14, "S5: wedge intersection != published fw-log W2")
    out["S5"] = {"wedge_points": 14}

    # ---------------- S6: the two unconditional balls ----------------
    # general-lemma ball: R^2 = 196 + 20*sqrt(73) ~= 366.88
    R2 = ((math.sqrt(200) + math.sqrt(584)) / 2) ** 2
    ok(abs(R2 - (196 + 20 * math.sqrt(73))) < 1e-9,
       "S6: R^2 closed form")
    ok(366 < R2 < 367, "S6: R^2 in (366, 367)")
    bad = 0
    for v in S:
        if v[0] * v[0] + v[1] * v[1] + v[2] * v[2] > 366:
            bad += 1
    ok(bad == 0, "S6: general-lemma ball 366 violated (%d)" % bad)
    # exact-ellipsoid ball: ||v|| <= ||c|| + sqrt(110),
    # (sqrt(5)+sqrt(110))^2 = 115 + 2*sqrt(550) ~= 161.90
    B2 = (math.sqrt(5) + math.sqrt(110)) ** 2
    ok(161 < B2 < 162, "S6: ellipsoid ball^2 in (161, 162)")
    bad = 0
    for v in S:
        if v[0] * v[0] + v[1] * v[1] + v[2] * v[2] > 161:
            bad += 1
    ok(bad == 0, "S6: ellipsoid ball 161 violated (%d)" % bad)
    out["S6"] = {"general_ball_sq": 366, "ellipsoid_ball_sq": 161}

    # ---------------- S7: shell statistics ----------------
    g0 = sorted(v for v in S if gap(*v) == 0)
    gmax = max(gap(*v) for v in S)
    gmin = min(gap(*v) for v in S)
    ok(gmax == 110, "S7: shell max")
    ok(gmin == 0, "S7: shell min (g=0 points exist)")
    ok((6, 4, 1) in g0, "S7: the wedge cap-tight point (6,4,1) in g=0")
    out["S7"] = {"g0_points": [[v[0], v[1], v[2]] for v in g0],
                 "g0_count": len(g0), "gap_max": gmax, "gap_min": gmin}

    # ---------------- S8: published tie-in ----------------
    ok(fw["checks"] == 451 and fw["failures"] == 0,
       "S8: published fw-log scalars")
    ok(fw["W2"]["visible"] == 14 and len(Sw) == 14,
       "S8: visible count agreement")
    out["S8"] = {"fw_log_match": True}

    out["checks"] = CHECKS[0]
    out["failures"] = FAILS[0]
    outp = os.path.join(KIT, "output", "gap-log.json")
    os.makedirs(os.path.dirname(outp), exist_ok=True)
    with open(outp, "w") as f:
        json.dump(out, f, indent=1, sort_keys=True)
    print("checks:", CHECKS[0], "failures:", FAILS[0])
    print("superlevel size:", len(S), " g=0 shell:", len(g0))
    if FAILS[0] == 0:
        print("K2338GAP_OK")
    else:
        print("K2338GAP_BAD")
    return 0 if FAILS[0] == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
