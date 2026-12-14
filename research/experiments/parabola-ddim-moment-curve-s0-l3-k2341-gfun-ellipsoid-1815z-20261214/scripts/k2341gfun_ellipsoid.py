#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
=== L3 K2341-GFUN-ELLIPSOID: the exact 2-D ellipsoid identity of the
K2341 (B4T6) on-lattice window quadratic, the COMPLETE integer
superlevel set, and the FIRST BREAK of the lambda_min = 1 streak ===

Setting (identical to K2341 D3b): the K2341 6-ray template has
cap algebra 20m - inc = 2[(7-2b-e)m + Q] with
  Q = (b+2)(b+2e+3),  m0 = 2b+e+7,  D = 2b+e-7,
and the window classification is governed by
  Gfun(b,e) = Q - m0*D = -3b^2-2be-e^2+5b+4e+55
(window nonempty iff Gfun >= 0; K2341 proved Gfun strictly
decreasing on the wedge with the Gfun(5,1) = -2 kill).

THEOREM H (PROVED, S1-S2): the 2-D completing-the-square identity
  16*Gfun(b,e) = 946 - w^T M w,
  w = (4b-1, 4e-7),  M = [[3,1],[1,1]],
i.e. Gfun(v) = 473/8 - (v-c)^T M (v-c) with the QUARTER-INTEGER
center c = (1/4, 7/4) (the FOURTH center type of the series:
integer, half-integer, tenth-integer, quarter-integer) and M
positive definite (Sylvester 3/2, char poly x^2-4x+2, eigenvalues
{2-sqrt2, 2+sqrt2} -- IRRATIONAL, the first irrational spectrum
of the series).

TREND BREAK (S2, EXACT): lambda_min(M) = 2-sqrt2 is NOT 1:
p(1) = 1-4+2 = -1 != 0, so 1 is not an eigenvalue; and
1/2 < lambda_min < 1 < 2 < lambda_max < 4 (p(1/2) = 1/4 > 0,
p(1) = -1 < 0, p(2) = -2 < 0, p(4) = 2 > 0).  The THREE-instance
streak lambda_min = 1 (K2338/K2347, K2344-OL/K2348,
K2344-window/K2349 -- observed, never claimed) is therefore NOT
a family invariant of the B4T window quadratics: the fourth
instance falsifies it.  This settles K2349 next-task (a)
NEGATIVELY for the trend.

COROLLARY (COMPUTED, S3-S4): the COMPLETE integer superlevel set
  S = {v in Z^2 : Gfun(v) >= 0}  <=>  {w : w^T M w <= 946}
is contained in the box b in [-10,11], e in [-9,12]
(lambda_min > 1/2 gives |w|^2 < 1892, |w_i| <= 43, then the
parity w = (3,1) mod 4).  |S| = 133 points; the g = 0 cap-tight
shell has EXACTLY 4 points (-5,5), (-5,9), (-2,-3), (-2,11),
all OFF-wedge (a third shell behaviour after the 3-D instances'
144/108-point shells and K2349's empty shell); the lattice
maximum is 59 at the UNIQUE point (0,2), OFF-wedge, with the
real-vs-lattice gap 473/8 - 59 = 1/8 -- the TIGHTEST of the
series (K2347: 0, K2348: 3/2, K2349: 9/10).

WEDGE TIE-IN (S5): S intersected with the K2341 census wedge
W = {b >= e+1, e >= 1} is EXACTLY the six visible pairs of
K2341: the immortals (2,1) (Gfun = 52, D = -2) and (3,1)
(Gfun = 40, D = 0, window algebra N/A) and the four windowed
(3,2) (Gfun = 35, D = 1, len 36), (4,1) (Gfun = 22, D = 2,
len 12), (4,2) (Gfun = 15, D = 3, len 6), (4,3) (Gfun = 6,
D = 4, len 2 -- the series' shortest window; closest
one-point-window candidate with Gfun = 1.5*D) --
byte-consistent with the published b4t6_output.json theorem
string, r2 visible_pairs = 6, r3 windowed = 4 / immortal = 2,
and the published stdout D3b claim string: the window
classification is decidable by DIRECT enumeration of the
ellipse, with no monotonicity kill needed.

GENERAL LEMMA instantiation (S6): d = (5,4), ||d||^2 = 41,
e_plus = 473/8, lambda = 2-sqrt2, R^2 ~= 285.69, so
Gfun >= 0 implies b^2+e^2 <= 285 unconditionally; the exact
ellipse gives the sharper ||v||^2 <= 139.

Protocol: zero import; exact integer arithmetic except the two
declared float comparisons (R^2 and the ellipse ball, both with
wide safety margins).  Deterministic; run twice, byte-identical.
Final line K2341GFUN_OK.
"""
import hashlib
import json
import math
import os
import sys

KIT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EXPROOT = os.path.dirname(KIT)
B4T6DIR = os.path.join(
    EXPROOT, "parabola-ddim-moment-curve-s0-l3-b4t6-universal-"
    "1550z-20261214", "output")
B4T6LOG = os.path.join(B4T6DIR, "b4t6_output.json")
B4T6OUT = os.path.join(B4T6DIR, "l3_b4t6_stdout.txt")
PIN_B4T6LOG = ("2e7da69c9ff86793b8f3762a0302a15df6a15afb3d682d8f38"
               "a6ac3d5bc11e1d")
PIN_B4T6OUT = ("3da74f796fdf65f94e8e04fd1cfd9cf724dd7c48d77f035d91"
               "b639dab7c22e0b")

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

def qcap(b, e):
    """the K2341 cap-algebra Q = (b+2)(b+2e+3)."""
    return (b + 2) * (b + 2 * e + 3)

def m0f(b, e):
    return 2 * b + e + 7

def dfun(b, e):
    return 2 * b + e - 7

def gfun(b, e):
    """Gfun via the published definition (independent path 1)."""
    return qcap(b, e) - m0f(b, e) * dfun(b, e)

def gfun2(b, e):
    """Gfun via the expanded polynomial (independent path 2)."""
    return -3 * b * b - 2 * b * e - e * e + 5 * b + 4 * e + 55

def wvec(b, e):
    return (4 * b - 1, 4 * e - 7)

def qform(w1, w2):
    """w^T M w with M = [[3,1],[1,1]]."""
    return 3 * w1 * w1 + 2 * w1 * w2 + w2 * w2

WEDGE = lambda b, e: (b >= e + 1 and e >= 1)

def main():
    out = {"kit": "parabola-ddim-moment-curve-s0-l3-k2341-gfun-"
           "ellipsoid-1815z-20261214"}

    # ---------------- S0: dependency pins ----------------
    ok(sha256file(B4T6LOG) == PIN_B4T6LOG, "S0: b4t6_output.json pin")
    ok(sha256file(B4T6OUT) == PIN_B4T6OUT, "S0: l3_b4t6_stdout.txt pin")
    with open(B4T6LOG) as f:
        b4t6 = json.load(f)
    with open(B4T6OUT) as f:
        b4t6stdout = f.read()
    out["S0"] = {"pins": 2}

    # ---------------- S1: the 2-D ellipsoid identity ----------------
    vals = list(range(-4, 8)) + [50, 97, 150]
    bad = 0
    for b in vals:
        for e in vals:
            w1, w2 = wvec(b, e)
            if 16 * gfun(b, e) != 946 - qform(w1, w2):
                bad += 1
    ok(bad == 0, "S1: 16*Gfun == 946 - w^T M w on the grid (%d)" % bad)
    bad = 0
    for b in vals:
        for e in vals:
            if gfun(b, e) != gfun2(b, e):
                bad += 1
    ok(bad == 0, "S1: Q - m0*D == expanded Gfun (%d)" % bad)
    # coefficient-level: w^T M w expands to
    # 48b^2+32be+16e^2-80b-64e+66 (integer polynomial identity)
    bad = 0
    for b in vals:
        for e in vals:
            w1, w2 = wvec(b, e)
            if qform(w1, w2) != (48 * b * b + 32 * b * e + 16 * e * e
                                 - 80 * b - 64 * e + 66):
                bad += 1
    ok(bad == 0, "S1: w^T M w coefficient expansion (%d)" % bad)
    out["S1"] = {"identity": "16*Gfun = 946 - w^T M w, "
                 "w=(4b-1,4e-7)", "center": [0.25, 1.75],
                 "max_gfun_rational": "473/8"}

    # ---------------- S2: positive definiteness, exact ----------------
    m1 = 3
    m2 = 3 * 1 - 1 * 1
    ok(m1 == 3 and m2 == 2, "S2: Sylvester minors 3/2")
    bad = 0
    for x in range(-5, 12):
        if (x * x - 4 * x + 2) != ((x - 2) * (x - 2) - 2):
            bad += 1
    ok(bad == 0, "S2: char poly x^2-4x+2 (%d)" % bad)
    # TREND BREAK: 1 is NOT an eigenvalue (p(1) = -1 != 0), and
    # 1/2 < lambda_min < 1 < 2 < lambda_max < 4 exactly.
    ok(1 - 4 + 2 == -1, "S2: p(1) = -1 != 0: lambda_min != 1 (BREAK)")
    # p(1/2) = 1/4 > 0 <=> 4*p(1/2) = 1 > 0 (integer arithmetic)
    ok((1 * 1 - 4 * 2 + 2 * 4) == 1,
       "S2: 4*p(1/2) = 1 > 0 (integer arithmetic)")
    ok((1 - 4 + 2) < 0, "S2: p(1) < 0: a root in (1/2, 1)")
    ok((4 - 8 + 2) < 0, "S2: p(2) = -2 < 0: the other root > 2")
    ok((16 - 16 + 2) > 0, "S2: p(4) = 2 > 0: the other root < 4")
    # trace/det anchors: eigenvalue sum 4, product 2
    ok(3 + 1 == 4 and 3 * 1 - 1 * 1 == 2,
       "S2: trace 4, det 2 (eigenvalues 2 +- sqrt2, irrational)")
    # the center: 2*M*c = d with c = (1/4, 7/4), d = (5,4);
    # equivalently M*(4c) = 2d with 4c = (1, 7)
    mc = (3 * 1 + 1 * 7, 1 * 1 + 1 * 7)
    ok(mc == (10, 8) and (10, 8) == (2 * 5, 2 * 4),
       "S2: M*(4c) = 2d (c = (1/4, 7/4))")
    # real max 473/8: 16*Gfun real max is 946 (w = 0 impossible:
    # parity forbids w = (0,0)); 946/16 = 473/8
    ok(946 == 16 * 59 + 2, "S2: 946 = 16*59 + 2 (real max 473/8 = "
       "59.125, lattice gap 1/8)")
    out["S2"] = {"sylvester": [3, 2], "char_poly": "x^2-4x+2",
                 "eig": ["2-sqrt2", "2+sqrt2"],
                 "lambda_min": "2-sqrt2", "lambda_min_is_1": False,
                 "trend_break": True}

    # ---------------- S3: the lattice maximum ----------------
    MAXPTS = [(0, 2)]
    ok(all(gfun(*p) == 59 for p in MAXPTS),
       "S3: lattice max 59 at the maximizer point")
    maxpts = []
    gmax = -10 ** 9
    for b in range(-15, 15):
        for e in range(-15, 15):
            g = gfun2(b, e)
            if g > gmax:
                gmax = g
                maxpts = [(b, e)]
            elif g == gmax:
                maxpts.append((b, e))
    ok(gmax == 59 and sorted(maxpts) == MAXPTS,
       "S3: unique lattice max set (%s, max %d)" % (sorted(maxpts), gmax))
    ok(not any(WEDGE(*p) for p in MAXPTS),
       "S3: the maximizer is OFF-wedge")
    # wedge maximum: 52 at the immortal pair (2,1)
    ok(gfun(2, 1) == 52, "S3: wedge max 52 at the immortal (2,1)")
    out["S3"] = {"lattice_max": 59,
                 "max_points": [[p[0], p[1]] for p in MAXPTS],
                 "wedge_max": 52}

    # ---------------- S4: the COMPLETE superlevel set ----------------
    # lambda_min > 1/2: |w|^2 < 2*946 = 1892, |w_i| <= 43
    # (43^2 = 1849 < 1892 < 44^2 = 1936); parity w = (3,1) mod 4
    # gives the box b in [-10,11], e in [-9,12].
    ok(43 * 43 < 1892 < 44 * 44, "S4: |w_i| <= 43 bound")
    ok((4 * -10 - 1 >= -43) and (4 * 11 - 1 <= 43) and
       (4 * -9 - 7 >= -43) and (4 * 12 - 7 <= 43),
       "S4: parity box b in [-10,11], e in [-9,12]")
    S = []
    for b in range(-10, 12):
        for e in range(-9, 13):
            w1, w2 = wvec(b, e)
            if qform(w1, w2) <= 946:
                S.append((b, e))
    bad = 0
    for b in range(-10, 12):
        for e in range(-9, 13):
            w1, w2 = wvec(b, e)
            inside = qform(w1, w2) <= 946
            via_def = gfun(b, e) >= 0
            if inside != via_def:
                bad += 1
    ok(bad == 0, "S4: membership flip vs Q-m0*D path (%d)" % bad)
    extra = []
    for b in range(-15, 15):
        for e in range(-15, 15):
            if gfun2(b, e) >= 0:
                if not (-10 <= b <= 11 and -9 <= e <= 12):
                    extra.append((b, e))
    ok(extra == [], "S4: superlevel point outside the box (%s)" % extra)
    ok(all((4 * b - 1) % 4 == 3 and (4 * e - 7) % 4 == 1 for b, e in S),
       "S4: parity w = (3,1) mod 4 on all of S")
    out["S4"] = {"size": len(S)}

    # ---------------- S5: wedge intersection == the 6 pairs ----
    Sw = sorted(v for v in S if WEDGE(*v))
    ok(Sw == [(2, 1), (3, 1), (3, 2), (4, 1), (4, 2), (4, 3)],
       "S5: wedge intersection != the K2341 visible 6 pairs")
    # immortals: window algebra N/A (D <= 0)
    ok(dfun(2, 1) == -2, "S5: (2,1) immortal (D = -2 < 0)")
    ok(dfun(3, 1) == 0, "S5: (3,1) immortal (D = 0, algebra N/A)")
    # windowed lengths: floor(Gfun/D) + 1
    ok(dfun(3, 2) == 1 and gfun(3, 2) // dfun(3, 2) == 35,
       "S5: (3,2) window length 36")
    ok(dfun(4, 1) == 2 and gfun(4, 1) // dfun(4, 1) == 11,
       "S5: (4,1) window length 12")
    ok(dfun(4, 2) == 3 and gfun(4, 2) // dfun(4, 2) == 5,
       "S5: (4,2) window length 6")
    ok(dfun(4, 3) == 4 and gfun(4, 3) // dfun(4, 3) == 1,
       "S5: (4,3) window length 2 (the series' shortest)")
    ok(2 * gfun(4, 3) == 3 * dfun(4, 3),
       "S5: closest one-point-window candidate (4,3): Gfun = 1.5*D")
    # monotonicity kill re-derivation (published D3b)
    ok(gfun(5, 1) == -2, "S5: the Gfun(5,1) = -2 kill")
    ok(all(gfun(b + 1, e) - gfun(b, e) == -6 * b - 2 * e + 2
           for b in range(0, 8) for e in range(0, 8)),
       "S5: Delta_b Gfun = -6b-2e+2 (integer identity)")
    ok(all(-6 * b - 2 * e + 2 < 0 for b in range(2, 12)
           for e in range(1, 12)),
       "S5: Delta_b < 0 on the wedge (b >= 2, e >= 1)")
    ok(all(gfun(b, e + 1) - gfun(b, e) == -2 * b - 2 * e + 3
           for b in range(0, 8) for e in range(0, 8)),
       "S5: Delta_e Gfun = -2b-2e+3 (integer identity)")
    ok(all(-2 * b - 2 * e + 3 < 0 for b in range(2, 12)
           for e in range(1, 12)),
       "S5: Delta_e < 0 on the wedge (b >= 2, e >= 1)")
    # published tie-ins (byte-level)
    ok("(3,2) len 36, (4,1) len 12, (4,2) len 6, (4,3) len 2"
       in b4t6stdout,
       "S5: published stdout D3b claim string mismatch")
    ok(b4t6["r2"]["visible_pairs"] == 6,
       "S5: published r2 visible_pairs != 6")
    ok(b4t6["r3"]["windowed"] == 4 and b4t6["r3"]["immortal"] == 2,
       "S5: published r3 windowed/immortal != 4/2")
    ok(b4t6["immortal_pairs"] == 2,
       "S5: published immortal_pairs != 2")
    ok("exactly 4 windowed pairs" in b4t6["theorem"],
       "S5: published theorem string mismatch")
    out["S5"] = {"wedge_points": 6}

    # ---------------- S6: the two unconditional balls ----------------
    # general-lemma ball: R = (||d|| + sqrt(||d||^2+4*lambda*e+))/(2*lambda)
    # with d = (5,4), lambda = 2-sqrt2, e+ = 473/8: R^2 ~= 285.69
    lmin = 2 - math.sqrt(2)
    R2 = ((math.sqrt(41) + math.sqrt(41 + 4 * lmin * 473 / 8))
          / (2 * lmin)) ** 2
    ok(285 < R2 < 286, "S6: R^2 in (285, 286)")
    bad = 0
    for v in S:
        if v[0] * v[0] + v[1] * v[1] > 285:
            bad += 1
    ok(bad == 0, "S6: general-lemma ball 285 violated (%d)" % bad)
    # exact-ellipse ball: ||v|| <= ||c|| + sqrt(e+/lambda_min)
    # = sqrt(50/16) + sqrt((473/8)/(2-sqrt2)), squared ~= 139.58
    B2 = (math.sqrt(50 / 16) + math.sqrt((473 / 8) / lmin)) ** 2
    ok(139 < B2 < 140, "S6: ellipse ball^2 in (139, 140)")
    bad = 0
    for v in S:
        if v[0] * v[0] + v[1] * v[1] > 139:
            bad += 1
    ok(bad == 0, "S6: ellipse ball 139 violated (%d)" % bad)
    out["S6"] = {"general_ball_sq": 285, "ellipse_ball_sq": 139}

    # ---------------- S7: shell statistics ----------------
    g0 = sorted(v for v in S if gfun(*v) == 0)
    gmaxS = max(gfun(*v) for v in S)
    gminS = min(gfun(*v) for v in S)
    ok(gmaxS == 59, "S7: shell max")
    ok(g0 == [(-5, 5), (-5, 9), (-2, -3), (-2, 11)],
       "S7: the g=0 shell is EXACTLY the 4 points (%s)" % g0)
    ok(all(not WEDGE(*v) for v in g0),
       "S7: all g=0 shell points are OFF-wedge")
    ok(gminS == 0, "S7: shell min (the shell is attained)")
    # representation cross-check: 946 = 2*w1^2 + (w1+w2)^2 on the shell
    ok(all(2 * wvec(*v)[0] ** 2 + (wvec(*v)[0] + wvec(*v)[1]) ** 2
           == 946 for v in g0),
       "S7: shell representation 946 = 2w1^2+(w1+w2)^2")
    out["S7"] = {"g0_count": len(g0), "gap_max": gmaxS,
                 "gap_min": gminS,
                 "g0_points": [[p[0], p[1]] for p in g0]}

    # ---------------- S8: published tie-in scalars ----------------
    ok(b4t6.get("checks") == 3668,
       "S8: published b4t6_output checks scalar")
    ok(b4t6["r2"]["points"] == 29036 and b4t6["r2"]["visible"] == 252,
       "S8: published r2 points/visible scalars")
    ok(b4t6["r3"]["groups"] == 6 and b4t6["r3"]["quasi"] == 1,
       "S8: published r3 groups/quasi scalars")
    out["S8"] = {"b4t6_match": True}

    out["checks"] = CHECKS[0]
    out["failures"] = FAILS[0]
    outp = os.path.join(KIT, "output", "k41ge-log.json")
    os.makedirs(os.path.dirname(outp), exist_ok=True)
    with open(outp, "w") as f:
        json.dump(out, f, indent=1, sort_keys=True)
    print("checks:", CHECKS[0], "failures:", FAILS[0])
    print("superlevel size:", len(S), " g=0 shell:", len(g0),
          " lattice max:", gmax, "at", sorted(maxpts))
    if FAILS[0] == 0:
        print("K2341GFUN_OK")
    else:
        print("K2341GFUN_BAD")
    return 0 if FAILS[0] == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
