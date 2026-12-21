#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
=== L3 K2344-GFUN-ELLIPSOID: the exact 2-D ellipsoid identity of the
K2344 on-lattice window quadratic Gfun, the COMPLETE integer
superlevel set, and the THIRD consecutive corner-gap form with
lambda_min = 1 ===

Setting (identical to K2344 D3b): the K2344 on-lattice template has
cap algebra 20m - inc = 2[(6-2b-2e)m + Q] with
  Q = b^2+4be+e^2+7b+11e+12,  m0 = 2b+2e+9,  D = 2b+2e-6,
and the window classification is governed by
  Gfun(b,e) = Q - m0*D = -3b^2-4be-3e^2+b+5e+66
(window nonempty iff Gfun >= 0; K2344 proved Gfun strictly
decreasing with the Gfun(5,1) kill).

THEOREM G (PROVED, S1-S3): the 2-D completing-the-square identity
  100*Gfun(b,e) = 6890 - w^T M w,
  w = (10b+7, 10e-13),  M = [[3,2],[2,3]],
i.e. Gfun(v) = 689/10 - (v-c)^T M (v-c) with the NON-LATTICE center
c = (-7/10, 13/10) and M positive definite (Sylvester 3/5, char poly
x^2-6x+5 = (x-1)(x-5), eigenvalues {1, 5}, lambda_min(M) = 1
EXACTLY -- the THIRD consecutive corner-gap form with lambda_min = 1,
after K2338 (M = I+J, {4,1,1}) and K2344-OL ({1,(9+-sqrt41)/2})).

COROLLARY (COMPUTED, S4): the COMPLETE integer superlevel set
  S = {v in Z^2 : Gfun(v) >= 0}  <=>  {w : w^T M w <= 6890}
is contained in the box b in [-9,7], e in [-7,9] (lambda_min = 1
gives ||w||^2 <= 6890, |w_i| <= 83, then the parity w = (7,7)
mod 10).  |S| = 95 points; the g = 0 cap-tight shell is EMPTY
(no lattice point attains Gfun = 0 -- a new phenomenon vs the 3-D
instances' 144/108-point shells); the lattice maximum is 68 at
EXACTLY the three points (-1,1), (-1,2), (0,1), all OFF-wedge.

WEDGE TIE-IN (S5): S intersected with the K2344 census wedge
W = {b >= e+1, e >= 1} is EXACTLY the four visible pairs of K2344:
the immortal (2,1) (Gfun = 50, D = 0) and the three windowed
(3,1) (Gfun = 32 = 16D, len 17), (3,2) (Gfun = 16 = 4D, len 5),
(4,1) (Gfun = 8 = 2D, len 3) -- byte-consistent with the published
b4t4_output.json D3b claim and r2 visible_pairs = 4: the window
classification is decidable by DIRECT enumeration of the ellipse,
with no monotonicity kill needed.

GENERAL LEMMA instantiation (S6): d = (1,5), ||d||^2 = 26,
e_plus = 66, lambda = 1, R^2 = 79 + sqrt(7540)/2 ~= 122.43, so
Gfun >= 0 implies b^2+e^2 <= 122 unconditionally; the exact
ellipse gives the sharper ||v||^2 <= 95.

Protocol: zero import; exact integer arithmetic except the two
declared float comparisons (R^2 and the ellipse ball, both with
wide safety margins).  Deterministic; run twice, byte-identical.
Final line K2344GFUN_OK.
"""
import hashlib
import json
import math
import os
import sys

KIT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EXPROOT = os.path.dirname(KIT)
B4T4LOG = os.path.join(
    EXPROOT, "parabola-ddim-moment-curve-s0-l3-b4t4-universal-"
    "1700z-20261214", "output", "b4t4_output.json")
PIN_B4T4LOG = ("cb4f43e3bddf2785ab590e7faf36190515f0b859f10674499"
               "a64e29b9c391f42")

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
    """the K2344 cap-algebra Q."""
    return b * b + 4 * b * e + e * e + 7 * b + 11 * e + 12

def m0f(b, e):
    return 2 * b + 2 * e + 9

def dfun(b, e):
    return 2 * b + 2 * e - 6

def gfun(b, e):
    """Gfun via the published definition (independent path 1)."""
    return qcap(b, e) - m0f(b, e) * dfun(b, e)

def gfun2(b, e):
    """Gfun via the expanded polynomial (independent path 2)."""
    return -3 * b * b - 4 * b * e - 3 * e * e + b + 5 * e + 66

def wvec(b, e):
    return (10 * b + 7, 10 * e - 13)

def qform(w1, w2):
    """w^T M w with M = [[3,2],[2,3]]."""
    return 3 * w1 * w1 + 4 * w1 * w2 + 3 * w2 * w2

WEDGE = lambda b, e: (b >= e + 1 and e >= 1)

def main():
    out = {"kit": "parabola-ddim-moment-curve-s0-l3-k2344-gfun-"
           "ellipsoid-1815z-20261214"}

    # ---------------- S0: dependency pin ----------------
    ok(sha256file(B4T4LOG) == PIN_B4T4LOG, "S0: b4t4_output.json pin")
    with open(B4T4LOG) as f:
        b4t4 = json.load(f)
    out["S0"] = {"pins": 1}

    # ---------------- S1: the 2-D ellipsoid identity ----------------
    vals = list(range(-4, 8)) + [50, 97, 150]
    bad = 0
    for b in vals:
        for e in vals:
            w1, w2 = wvec(b, e)
            if 100 * gfun(b, e) != 6890 - qform(w1, w2):
                bad += 1
    ok(bad == 0, "S1: 100*Gfun == 6890 - w^T M w on the grid (%d)" % bad)
    bad = 0
    for b in vals:
        for e in vals:
            if gfun(b, e) != gfun2(b, e):
                bad += 1
    ok(bad == 0, "S1: Q - m0*D == expanded Gfun (%d)" % bad)
    out["S1"] = {"identity": "100*Gfun = 6890 - w^T M w, "
                 "w=(10b+7,10e-13)", "center": [-0.7, 1.3],
                 "max_gfun_rational": "689/10"}

    # ---------------- S2: positive definiteness, exact ----------------
    m1 = 3
    m2 = 3 * 3 - 2 * 2
    ok(m1 == 3 and m2 == 5, "S2: Sylvester minors 3/5")
    bad = 0
    for x in range(-5, 12):
        if (x * x - 6 * x + 5) != ((x - 1) * (x - 5)):
            bad += 1
    ok(bad == 0, "S2: char poly == (x-1)(x-5) (%d)" % bad)
    # lambda_min(M) = 1 EXACTLY: M - I = [[2,2],[2,2]] is PSD
    # (principal minors 2, 2, 0) and singular.
    pms = [2, 2, 2 * 2 - 2 * 2]
    ok(all(p >= 0 for p in pms) and pms[2] == 0,
       "S2: M-I PSD (principal minors %s), lambda_min = 1" % pms)
    # the center: 2*M*c = d with c = (-7/10, 13/10), d = (1,5);
    # equivalently M*(10c) = 5d with 10c = (-7, 13)
    mc = (3 * -7 + 2 * 13, 2 * -7 + 3 * 13)
    ok(mc == (5, 25) and (5, 25) == (5 * 1, 5 * 5),
       "S2: M*(10c) = 5d (c = (-7/10, 13/10))")
    out["S2"] = {"sylvester": [3, 5], "lambda_min": 1, "eig": [1, 5]}

    # ---------------- S3: the lattice maximum ----------------
    MAXPTS = [(-1, 1), (-1, 2), (0, 1)]
    ok(all(gfun(*p) == 68 for p in MAXPTS),
       "S3: lattice max 68 at the 3 maximizer points")
    maxpts = []
    gmax = -10 ** 9
    for b in range(-12, 10):
        for e in range(-10, 12):
            g = gfun2(b, e)
            if g > gmax:
                gmax = g
                maxpts = [(b, e)]
            elif g == gmax:
                maxpts.append((b, e))
    ok(gmax == 68 and sorted(maxpts) == MAXPTS,
       "S3: unique lattice max set (%s, max %d)" % (sorted(maxpts), gmax))
    ok(not any(WEDGE(*p) for p in MAXPTS),
       "S3: the maximizers are OFF-wedge")
    out["S3"] = {"lattice_max": 68,
                 "max_points": [[p[0], p[1]] for p in MAXPTS]}

    # ---------------- S4: the COMPLETE superlevel set ----------------
    # lambda_min = 1: ||w||^2 <= w^T M w <= 6890, |w_i| <= 83
    # (83^2 = 6889 <= 6890 < 84^2); parity w = (7,7) mod 10.
    ok(83 * 83 <= 6890 < 84 * 84, "S4: |w_i| <= 83 bound")
    ok((10 * -9 + 7 >= -83) and (10 * 7 + 7 <= 83) and
       (10 * -7 - 13 >= -83) and (10 * 9 - 13 <= 83),
       "S4: parity box b in [-9,7], e in [-7,9]")
    S = []
    for b in range(-9, 8):
        for e in range(-7, 10):
            w1, w2 = wvec(b, e)
            if qform(w1, w2) <= 6890:
                S.append((b, e))
    bad = 0
    for b in range(-9, 8):
        for e in range(-7, 10):
            w1, w2 = wvec(b, e)
            inside = qform(w1, w2) <= 6890
            via_def = gfun(b, e) >= 0
            if inside != via_def:
                bad += 1
    ok(bad == 0, "S4: membership flip vs Q-m0*D path (%d)" % bad)
    extra = []
    for b in range(-12, 10):
        for e in range(-10, 12):
            if gfun2(b, e) >= 0:
                if not (-9 <= b <= 7 and -7 <= e <= 9):
                    extra.append((b, e))
    ok(extra == [], "S4: superlevel point outside the box (%s)" % extra)
    out["S4"] = {"size": len(S)}

    # ---------------- S5: wedge intersection == the 4 pairs ----
    Sw = sorted(v for v in S if WEDGE(*v))
    ok(Sw == [(2, 1), (3, 1), (3, 2), (4, 1)],
       "S5: wedge intersection != the K2344 visible 4 pairs")
    # window lengths: floor(Gfun/D) + 1
    ok(dfun(2, 1) == 0, "S5: (2,1) is the immortal pair (D = 0)")
    ok(dfun(3, 1) == 2 and gfun(3, 1) // dfun(3, 1) == 16,
       "S5: (3,1) window length 17")
    ok(dfun(3, 2) == 4 and gfun(3, 2) // dfun(3, 2) == 4,
       "S5: (3,2) window length 5")
    ok(dfun(4, 1) == 4 and gfun(4, 1) // dfun(4, 1) == 2,
       "S5: (4,1) window length 3")
    ok(gfun(4, 1) == 2 * dfun(4, 1),
       "S5: closest one-point-window candidate (4,1): Gfun = 2D")
    d3b = b4t4["lemmas"]["D3b"]["claim"]
    ok("1 immortal (2,1) + 3 windowed ((3,1) len 17, (3,2) len 5, "
       "(4,1) len 3)" in d3b,
       "S5: D3b published claim string mismatch")
    ok(b4t4["r2"]["visible_pairs"] == 4,
       "S5: published r2 visible_pairs != 4")
    out["S5"] = {"wedge_points": 4}

    # ---------------- S6: the two unconditional balls ----------------
    # general-lemma ball: R^2 = 79 + sqrt(7540)/2 ~= 122.43
    R2 = ((math.sqrt(26) + math.sqrt(290)) / 2) ** 2
    ok(abs(R2 - (79 + math.sqrt(7540) / 2)) < 1e-9,
       "S6: R^2 closed form")
    ok(122 < R2 < 123, "S6: R^2 in (122, 123)")
    bad = 0
    for v in S:
        if v[0] * v[0] + v[1] * v[1] > 122:
            bad += 1
    ok(bad == 0, "S6: general-lemma ball 122 violated (%d)" % bad)
    # exact-ellipse ball: ||v|| <= ||c|| + sqrt(689/10),
    # (sqrt(218)/10 + sqrt(689/10))^2 ~= 95.61
    B2 = (math.sqrt(218) / 10 + math.sqrt(689 / 10)) ** 2
    ok(95 < B2 < 96, "S6: ellipse ball^2 in (95, 96)")
    bad = 0
    for v in S:
        if v[0] * v[0] + v[1] * v[1] > 95:
            bad += 1
    ok(bad == 0, "S6: ellipse ball 95 violated (%d)" % bad)
    out["S6"] = {"general_ball_sq": 122, "ellipse_ball_sq": 95}

    # ---------------- S7: shell statistics ----------------
    g0 = sorted(v for v in S if gfun(*v) == 0)
    gmaxS = max(gfun(*v) for v in S)
    gminS = min(gfun(*v) for v in S)
    ok(gmaxS == 68, "S7: shell max")
    ok(gminS > 0, "S7: the g=0 shell is EMPTY (min Gfun = %d)" % gminS)
    ok(g0 == [], "S7: no lattice point attains Gfun = 0")
    ok(all(qform(*wvec(*v)) < 6890 for v in S),
       "S7: strict inequality inside the shell")
    out["S7"] = {"g0_count": 0, "gap_max": gmaxS, "gap_min": gminS}

    # ---------------- S8: published tie-in ----------------
    ok(b4t4.get("checks") == 228,
       "S8: published b4t4_output scalars")
    ok("D3b" in b4t4["lemmas"] and "D3" in b4t4["lemmas"],
       "S8: D3/D3b keys present")
    out["S8"] = {"b4t4_match": True}

    out["checks"] = CHECKS[0]
    out["failures"] = FAILS[0]
    outp = os.path.join(KIT, "output", "gfe-log.json")
    os.makedirs(os.path.dirname(outp), exist_ok=True)
    with open(outp, "w") as f:
        json.dump(out, f, indent=1, sort_keys=True)
    print("checks:", CHECKS[0], "failures:", FAILS[0])
    print("superlevel size:", len(S), " g=0 shell:", len(g0),
          " lattice max:", gmax, "at", sorted(maxpts))
    if FAILS[0] == 0:
        print("K2344GFUN_OK")
    else:
        print("K2344GFUN_BAD")
    return 0 if FAILS[0] == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
