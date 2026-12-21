#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
=== L3 K2340-GFUN-ELLIPSOID: the exact 2-D ellipsoid identity of the
K2340 (B4T7) on-lattice window quadratic, the COMPLETE integer
superlevel set (114 points), and the SECOND consecutive break of
the lambda_min = 1 streak ===

Setting (identical to K2340/B4T7 D3b): the K2340 7-ray template
has cap algebra with
  Q = 3(d+1)(b+d+4),  m0 = b+3d+9,  D = b+3d-6,
and the window classification is governed by
  G(b,d) = Q - m0*D = -b^2-3bd-6d^2+6d+66
(window nonempty iff G >= 0; B4T7 proved G strictly decreasing
on the wedge with the G(7,d) = -6d^2-15d+17 < 0 kill for b >= 7
and the corner kill G(d+1,d) = -10d^2+d+65 < 0 for d >= 3).

THEOREM I (PROVED, S1-S2): the 2-D completing-the-square identity
  25*G(b,d) = 1710 - w^T M w,
  w = (5b+6, 5d-4),  M = [[1,3/2],[3/2,6]],
i.e. G(v) = 342/5 - (v-c)^T M (v-c) with the FIFTH-INTEGER
center c = (-6/5, 4/5) (the FIFTH center type of the series:
integer K2347, half-integer K2348, tenth-integer K2349,
quarter-integer K2350, fifth-integer here) and M positive
definite: Sylvester on the INTEGER matrix 2M = [[2,3],[3,12]]
(minors 2, det 15), so det M = 15/4, trace M = 7, characteristic
polynomial x^2-7x+15/4, eigenvalues {(7-sqrt34)/2, (7+sqrt34)/2}
-- IRRATIONAL, the second consecutive irrational spectrum.

TREND BREAK, SECOND (S2, EXACT): lambda_min(M) = (7-sqrt34)/2 is
NOT 1: p(1) = -9/4 != 0 (as 4p(1) = -9), so 1 is not an
eigenvalue; and 4p(1/2) = 2 > 0, 4p(1) = -9 < 0, 4p(2) = -25 < 0,
4p(7) = 15 > 0 give 1/2 < lambda_min < 1 < 2 < lambda_max < 7
exactly (all integer arithmetic on 4p(x) = 4x^2-28x+15).  After
K2350's first break (lambda_min = 2-sqrt2), the SECOND
consecutive instance breaks the streak: lambda_min = 1 is now 2
counterexamples deep (K2349 {1,5} was the last hit), settling
K2351 next-task (a) NEGATIVELY for the B4T7 row as well.

COROLLARY (COMPUTED, S3-S4): the COMPLETE integer superlevel set
  S = {v in Z^2 : G(v) >= 0}  <=>  {w : w^T M w <= 1710}
is contained in the box b in [-12,10], d in [-10,12]
(lambda_min > 1/2 gives |w|^2 < 2*1710 = 3420, |w_i| <= 58
(58^2 = 3364 < 3420 < 59^2 = 3481), then the parity
w = (1,1) mod 5).  |S| = 114 points; the G = 0 cap-tight shell
has EXACTLY 4 points (-9,5), (-6,-1), (-6,5), (9,-1), all
OFF-wedge; the lattice maximum is 68 at the TWO points
(-2,1), (-1,1) -- the series' first TWO-POINT maximizer set
(K2349 had a 3-point set, also with max 68: the COINCIDENCE
68 = 68 across the two templates is recorded, not explained) --
with the real-vs-lattice gap 342/5 - 68 = 2/5 (K2347: 0,
K2348: 3/2, K2349: 9/10, K2350: 1/8, here 2/5).

WEDGE TIE-IN (S5): S intersected with the K2340 census wedge
W = {b >= d+1, d >= 1} is EXACTLY the seven visible pairs of
K2340: the immortals (2,1) (G = 56, D = -1) and (3,1) (G = 48,
D = 0, window algebra N/A) and the five windowed (4,1) (G = 38,
D = 1, len 39), (5,1) (G = 26, D = 2, len 14), (6,1) (G = 12,
D = 3, len 5), (3,2) (G = 27, D = 3, len 10), (4,2) (G = 14,
D = 4, len 4 -- the closest one-point-window candidate with
G = 3.5*D) -- byte-consistent with the published b4t7_output.json
theorem string, r2 visible_pairs = 7, r3 windowed = 5 /
immortal = 2, immortal_pairs = 2, and the published stdout D3b
claim string: the window classification is decidable by DIRECT
enumeration of the ellipse, with no monotonicity kill needed.

GENERAL LEMMA instantiation (S6): d = (0,6), ||d||^2 = 36,
e_plus = 342/5, lambda = (7-sqrt34)/2, R^2 ~= 292.60, so
G >= 0 implies b^2+d^2 <= 292 unconditionally; the exact
ellipse gives the sharper ||v||^2 <= 150 (attained max on S:
137).

Protocol: zero import; exact integer arithmetic except the two
declared float comparisons (R^2 and the ellipse ball, both with
wide safety margins).  Deterministic; run three times,
byte-identical.  Final line K2340GFUN_OK.
"""
import hashlib
import json
import math
import os
import sys

KIT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EXPROOT = os.path.dirname(KIT)
B4T7DIR = os.path.join(
    EXPROOT, "parabola-ddim-moment-curve-s0-l3-b4t7-universal-"
    "1515z-20261214", "output")
B4T7LOG = os.path.join(B4T7DIR, "b4t7_output.json")
B4T7OUT = os.path.join(B4T7DIR, "l3_b4t7_stdout.txt")
PIN_B4T7LOG = ("8fa7d60ef3347cbb283d2ec3b2201c8ed7b276d44425988a4e7da0"
               "8382aea5dd")
PIN_B4T7OUT = ("78001737acd1fb2e98d4e637c2d68451f5172ca5570d74fe7b2d0"
               "41a75db95e5")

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

def qcap(b, d):
    """the K2340 cap-algebra Q = 3(d+1)(b+d+4)."""
    return 3 * (d + 1) * (b + d + 4)

def m0f(b, d):
    return b + 3 * d + 9

def dfun(b, d):
    return b + 3 * d - 6

def gfun(b, d):
    """G via the published definition (independent path 1)."""
    return qcap(b, d) - m0f(b, d) * dfun(b, d)

def gfun2(b, d):
    """G via the expanded polynomial (independent path 2)."""
    return -b * b - 3 * b * d - 6 * d * d + 6 * d + 66

def wvec(b, d):
    return (5 * b + 6, 5 * d - 4)

def qform(w1, w2):
    """w^T M w with M = [[1,3/2],[3/2,6]] (integer w-form)."""
    return w1 * w1 + 3 * w1 * w2 + 6 * w2 * w2

WEDGE = lambda b, d: (b >= d + 1 and d >= 1)

def main():
    out = {"kit": "parabola-ddim-moment-curve-s0-l3-k2340-gfun-"
           "ellipsoid-1815z-20261214"}

    # ---------------- S0: dependency pins ----------------
    ok(sha256file(B4T7LOG) == PIN_B4T7LOG, "S0: b4t7_output.json pin")
    ok(sha256file(B4T7OUT) == PIN_B4T7OUT, "S0: l3_b4t7_stdout.txt pin")
    with open(B4T7LOG) as f:
        b4t7 = json.load(f)
    with open(B4T7OUT) as f:
        b4t7stdout = f.read()
    out["S0"] = {"pins": 2}

    # ---------------- S1: the 2-D ellipsoid identity ----------------
    vals = list(range(-4, 8)) + [50, 97, 150]
    bad = 0
    for b in vals:
        for d in vals:
            w1, w2 = wvec(b, d)
            if 25 * gfun(b, d) != 1710 - qform(w1, w2):
                bad += 1
    ok(bad == 0, "S1: 25*G == 1710 - w^T M w on the grid (%d)" % bad)
    bad = 0
    for b in vals:
        for d in vals:
            if gfun(b, d) != gfun2(b, d):
                bad += 1
    ok(bad == 0, "S1: Q - m0*D == expanded G (%d)" % bad)
    # coefficient-level: w^T M w expands to
    # 25b^2+75bd+150d^2-150d+60 (integer polynomial identity)
    bad = 0
    for b in vals:
        for d in vals:
            w1, w2 = wvec(b, d)
            if qform(w1, w2) != (25 * b * b + 75 * b * d + 150 * d * d
                                 - 150 * d + 60):
                bad += 1
    ok(bad == 0, "S1: w^T M w coefficient expansion (%d)" % bad)
    out["S1"] = {"identity": "25*G = 1710 - w^T M w, w=(5b+6,5d-4)",
                 "center": [-1.2, 0.8],
                 "max_g_rational": "342/5"}

    # ---------------- S2: positive definiteness, exact ----------------
    # M is HALF-INTEGER: Sylvester runs on the integer matrix
    # 2M = [[2,3],[3,12]]: leading minors 2 > 0, det = 24-9 = 15 > 0.
    ok(2 > 0 and (2 * 12 - 3 * 3) == 15,
       "S2: Sylvester minors of 2M: 2, 15 (M positive definite)")
    # det(2M) = 4*det(M) => det M = 15/4; trace M = 7
    # (integer arithmetic: 4*det(M) = 4*(1*6) - (2*3/2)^2 = 24-9)
    ok(4 * 6 - 9 == 15, "S2: det M = 15/4 (exact, 4*det = 15)")
    ok(1 + 6 == 7, "S2: trace M = 7")
    bad = 0
    for x in range(-5, 12):
        # 4p(x) = 4x^2-28x+15 vs 4*((x-7/2)^2 - 34/4) = (2x-7)^2-34
        if (4 * x * x - 28 * x + 15) != ((2 * x - 7) ** 2 - 34):
            bad += 1
    ok(bad == 0, "S2: char poly 4p(x) = 4x^2-28x+15 (%d)" % bad)
    # TREND BREAK, SECOND: 1 is NOT an eigenvalue (4p(1) = -9 != 0)
    ok((4 - 28 + 15) == -9,
       "S2: 4p(1) = -9 != 0: lambda_min != 1 (SECOND BREAK)")
    ok((1 - 14 + 15) == 2,
       "S2: 4p(1/2) = 2 > 0 (integer arithmetic)")
    ok((4 - 28 + 15) < 0, "S2: p(1) < 0: a root in (1/2, 1)")
    ok((16 - 56 + 15) < 0, "S2: p(2) < 0: the other root > 2")
    ok((196 - 196 + 15) > 0, "S2: p(7) > 0: the other root < 7")
    # trace/det anchors: eigenvalue sum 7, product 15/4
    ok(1 + 6 == 7 and 4 * 6 - 9 == 15,
       "S2: trace 7, det 15/4 (eigenvalues (7+-sqrt34)/2, irrational)")
    # the center: 2*M*c = dlin with c = (-6/5, 4/5), dlin = (0,6);
    # equivalently 2M*(5c) = 5*dlin with 5c = (-6, 4) (integer)
    mc = (2 * -6 + 3 * 4, 3 * -6 + 12 * 4)
    ok(mc == (0, 30) and (0, 30) == (0, 6 * 5),
       "S2: 2M*(5c) = 5*dlin (c = (-6/5, 4/5))")
    # real max 342/5: 25*G real max is 1710 (w = 0 impossible:
    # parity forbids w = (0,0)); 1710 = 25*68 + 10
    ok(1710 == 25 * 68 + 10, "S2: 1710 = 25*68 + 10 (real max 342/5 = "
       "68.4, lattice gap 2/5)")
    out["S2"] = {"sylvester_2M": [2, 15], "char_poly": "x^2-7x+15/4",
                 "eig": ["(7-sqrt34)/2", "(7+sqrt34)/2"],
                 "lambda_min": "(7-sqrt34)/2", "lambda_min_is_1": False,
                 "trend_break": "second_consecutive"}

    # ---------------- S3: the lattice maximum ----------------
    MAXPTS = [(-2, 1), (-1, 1)]
    ok(all(gfun(*p) == 68 for p in MAXPTS),
       "S3: lattice max 68 at the two maximizer points")
    maxpts = []
    gmax = -10 ** 9
    for b in range(-15, 15):
        for d in range(-15, 15):
            g = gfun2(b, d)
            if g > gmax:
                gmax = g
                maxpts = [(b, d)]
            elif g == gmax:
                maxpts.append((b, d))
    ok(gmax == 68 and sorted(maxpts) == MAXPTS,
       "S3: lattice max set (%s, max %d)" % (sorted(maxpts), gmax))
    ok(not any(WEDGE(*p) for p in MAXPTS),
       "S3: both maximizers are OFF-wedge")
    # wedge maximum: 56 at the immortal pair (2,1)
    ok(gfun(2, 1) == 56, "S3: wedge max 56 at the immortal (2,1)")
    out["S3"] = {"lattice_max": 68,
                 "max_points": [[p[0], p[1]] for p in MAXPTS],
                 "wedge_max": 56}

    # ---------------- S4: the COMPLETE superlevel set ----------------
    # lambda_min > 1/2: |w|^2 < 2*1710 = 3420, |w_i| <= 58
    # (58^2 = 3364 < 3420 < 59^2 = 3481); parity w = (1,1) mod 5
    # gives the box b in [-12,10], d in [-10,12].
    ok(58 * 58 < 3420 < 59 * 59, "S4: |w_i| <= 58 bound")
    ok((5 * -12 + 6 >= -58) and (5 * 10 + 6 <= 58) and
       (5 * -10 - 4 >= -58) and (5 * 12 - 4 <= 58),
       "S4: parity box b in [-12,10], d in [-10,12]")
    S = []
    for b in range(-12, 11):
        for d in range(-10, 13):
            w1, w2 = wvec(b, d)
            if qform(w1, w2) <= 1710:
                S.append((b, d))
    bad = 0
    for b in range(-12, 11):
        for d in range(-10, 13):
            w1, w2 = wvec(b, d)
            inside = qform(w1, w2) <= 1710
            via_def = gfun(b, d) >= 0
            if inside != via_def:
                bad += 1
    ok(bad == 0, "S4: membership flip vs Q-m0*D path (%d)" % bad)
    extra = []
    for b in range(-20, 20):
        for d in range(-20, 20):
            if gfun2(b, d) >= 0:
                if not (-12 <= b <= 10 and -10 <= d <= 12):
                    extra.append((b, d))
    ok(extra == [], "S4: superlevel point outside the box (%s)" % extra)
    ok(all((5 * b + 6) % 5 == 1 and (5 * d - 4) % 5 == 1 for b, d in S),
       "S4: parity w = (1,1) mod 5 on all of S")
    ok(len(S) == 114, "S4: |S| = 114 (got %d)" % len(S))
    out["S4"] = {"size": len(S)}

    # ---------------- S5: wedge intersection == the 7 pairs ----
    Sw = sorted(v for v in S if WEDGE(*v))
    ok(Sw == [(2, 1), (3, 1), (3, 2), (4, 1), (4, 2), (5, 1), (6, 1)],
       "S5: wedge intersection != the K2340 visible 7 pairs")
    # immortals: window algebra N/A (D <= 0)
    ok(dfun(2, 1) == -1, "S5: (2,1) immortal (D = -1 < 0)")
    ok(dfun(3, 1) == 0, "S5: (3,1) immortal (D = 0, algebra N/A)")
    # windowed lengths: floor(G/D) + 1
    ok(dfun(4, 1) == 1 and gfun(4, 1) // dfun(4, 1) == 38,
       "S5: (4,1) window length 39")
    ok(dfun(5, 1) == 2 and gfun(5, 1) // dfun(5, 1) == 13,
       "S5: (5,1) window length 14")
    ok(dfun(6, 1) == 3 and gfun(6, 1) // dfun(6, 1) == 4,
       "S5: (6,1) window length 5")
    ok(dfun(3, 2) == 3 and gfun(3, 2) // dfun(3, 2) == 9,
       "S5: (3,2) window length 10")
    ok(dfun(4, 2) == 4 and gfun(4, 2) // dfun(4, 2) == 3,
       "S5: (4,2) window length 4")
    ok(2 * gfun(4, 2) == 7 * dfun(4, 2),
       "S5: closest one-point-window candidate (4,2): G = 3.5*D")
    # monotonicity kill re-derivation (published D3b)
    ok(all(gfun(b + 1, d) - gfun(b, d) == -2 * b - 3 * d - 1
           for b in range(0, 8) for d in range(0, 8)),
       "S5: Delta_b G = -2b-3d-1 (integer identity)")
    ok(all(-2 * b - 3 * d - 1 < 0 for b in range(2, 12)
           for d in range(1, 12)),
       "S5: Delta_b < 0 on the wedge (b >= 2, d >= 1)")
    ok(all(gfun(b, d + 1) - gfun(b, d) == -3 * b - 12 * d
           for b in range(0, 8) for d in range(0, 8)),
       "S5: Delta_d G = -3b-12d (integer identity)")
    ok(all(-3 * b - 12 * d < 0 for b in range(2, 12)
           for d in range(1, 12)),
       "S5: Delta_d < 0 on the wedge (b >= 2, d >= 1)")
    ok(all(gfun(7, d) == -6 * d * d - 15 * d + 17 for d in range(0, 8)),
       "S5: G(7,d) = -6d^2-15d+17 (the b >= 7 kill)")
    ok(all(-6 * d * d - 15 * d + 17 < 0 for d in range(1, 12)),
       "S5: G(7,d) < 0 for all d >= 1")
    ok(all(gfun(d + 1, d) == -10 * d * d + d + 65 for d in range(0, 8)),
       "S5: corner G(d+1,d) = -10d^2+d+65 (the d >= 3 kill)")
    ok(all(-10 * d * d + d + 65 < 0 for d in range(3, 12)),
       "S5: corner kill for all d >= 3")
    # published tie-ins (byte-level)
    ok("(4,1) len 39, (5,1) len 14, (6,1) len 5, (3,2) len 10, "
       "(4,2) len 4" in b4t7stdout,
       "S5: published stdout D3b claim string mismatch")
    ok(b4t7["r2"]["visible_pairs"] == 7,
       "S5: published r2 visible_pairs != 7")
    ok(b4t7["r3"]["windowed"] == 5 and b4t7["r3"]["immortal"] == 2,
       "S5: published r3 windowed/immortal != 5/2")
    ok(b4t7["immortal_pairs"] == 2,
       "S5: published immortal_pairs != 2")
    ok("exactly 5 windowed pairs" in b4t7["theorem"],
       "S5: published theorem string mismatch")
    out["S5"] = {"wedge_points": 7}

    # ---------------- S6: the two unconditional balls ----------------
    # general-lemma ball: R = (||d|| + sqrt(||d||^2+4*lambda*e+))/(2*lambda)
    # with d = (0,6), lambda = (7-sqrt34)/2, e+ = 342/5: R^2 ~= 292.60
    lmin = (7 - math.sqrt(34)) / 2
    R2 = ((math.sqrt(36) + math.sqrt(36 + 4 * lmin * 342 / 5))
          / (2 * lmin)) ** 2
    ok(292 < R2 < 293, "S6: R^2 in (292, 293)")
    bad = 0
    for v in S:
        if v[0] * v[0] + v[1] * v[1] > 292:
            bad += 1
    ok(bad == 0, "S6: general-lemma ball 292 violated (%d)" % bad)
    # exact-ellipse ball: ||v|| <= ||c|| + sqrt(e+/lambda_min)
    # = sqrt(52/25) + sqrt((342/5)/lmin), squared ~= 150.30
    B2 = (math.sqrt(52 / 25) + math.sqrt((342 / 5) / lmin)) ** 2
    ok(150 < B2 < 151, "S6: ellipse ball^2 in (150, 151)")
    bad = 0
    for v in S:
        if v[0] * v[0] + v[1] * v[1] > 150:
            bad += 1
    ok(bad == 0, "S6: ellipse ball 150 violated (%d)" % bad)
    ok(max(b * b + d * d for b, d in S) == 137,
       "S6: attained max norm^2 on S is 137")
    out["S6"] = {"general_ball_sq": 292, "ellipse_ball_sq": 150,
                 "max_norm_sq": 137}

    # ---------------- S7: shell statistics ----------------
    g0 = sorted(v for v in S if gfun(*v) == 0)
    gmaxS = max(gfun(*v) for v in S)
    gminS = min(gfun(*v) for v in S)
    ok(gmaxS == 68, "S7: shell max")
    ok(g0 == [(-9, 5), (-6, -1), (-6, 5), (9, -1)],
       "S7: the g=0 shell is EXACTLY the 4 points (%s)" % g0)
    ok(all(not WEDGE(*v) for v in g0),
       "S7: all g=0 shell points are OFF-wedge")
    ok(gminS == 0, "S7: shell min (the shell is attained)")
    # representation cross-check: w1^2+3w1w2+6w2^2 = 1710 on the shell
    ok(all(qform(*wvec(*v)) == 1710 for v in g0),
       "S7: shell representation w^T M w = 1710")
    out["S7"] = {"g0_count": len(g0), "gap_max": gmaxS,
                 "gap_min": gminS,
                 "g0_points": [[p[0], p[1]] for p in g0]}

    # ---------------- S8: published tie-in scalars ----------------
    ok(b4t7.get("checks") == 5139,
       "S8: published b4t7_output checks scalar")
    ok(b4t7["r2"]["points"] == 41025 and b4t7["r2"]["visible"] == 265,
       "S8: published r2 points/visible scalars")
    ok(b4t7["r3"]["groups"] == 7 and
       b4t7["r3"]["offlattice_singletons"] == 0,
       "S8: published r3 groups/offlattice scalars")
    out["S8"] = {"b4t7_match": True}

    out["checks"] = CHECKS[0]
    out["failures"] = FAILS[0]
    outp = os.path.join(KIT, "output", "k40ge-log.json")
    os.makedirs(os.path.dirname(outp), exist_ok=True)
    with open(outp, "w") as f:
        json.dump(out, f, indent=1, sort_keys=True)
    print("checks:", CHECKS[0], "failures:", FAILS[0])
    print("superlevel size:", len(S), " g=0 shell:", len(g0),
          " lattice max:", gmax, "at", sorted(maxpts))
    if FAILS[0] == 0:
        print("K2340GFUN_OK")
    else:
        print("K2340GFUN_BAD")
    return 0 if FAILS[0] == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
