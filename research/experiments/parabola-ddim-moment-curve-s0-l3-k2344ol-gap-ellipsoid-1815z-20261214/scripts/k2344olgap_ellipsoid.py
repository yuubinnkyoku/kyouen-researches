#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
=== L3 K2344OL-GAP-ELLIPSOID: the exact ellipsoid identity of the K2344
off-lattice corner gap (the OL3 visibility function), the COMPLETE
integer superlevel set, and the second instance of the K2347
finiteness/decidability core ===

Setting (identical to K2344 OL1-OL3): the K2344 off-lattice corner at
m = 2b+e+f+8 has corner total inc (OL2)
  6b^2+4be+4bf+2e^2+2ef+2f^2+34b+14e+12f+40,
so the corner gap (OL3 visibility function V) is
  g(b,e,f) = 20*m - inc
           = -6b^2-4be-4bf-2e^2-2ef-2f^2+6b+6e+8f+120.

THEOREM F (PROVED, S1-S3): the half-integer completing-the-square
identity
  4*g(b,e,f) = 518 - w^T M w,
  w = (2b+1, 2e-2, 2f-4),  M = [[6,2,2],[2,2,1],[2,1,2]],
i.e. g(v) = 259/2 - (v-c)^T M (v-c) with the NON-LATTICE center
c = (-1/2, 1, 2) (a new feature vs K2338's integer center) and M
positive definite (Sylvester minors 6/8/10, eigenvalues
{1, (9-sqrt(41))/2, (9+sqrt(41))/2}, lambda_min(M) = 1 EXACTLY, the
second consecutive corner gap with lambda_min = 1).  The lattice
maximum is 128, attained at EXACTLY the six points
(-1,1,2), (-1,1,3), (-1,2,2), (0,0,2), (0,1,1), (0,1,2)
(the half-integer center splits the maximizer into the 6 nearest
lattice points of the correct w-parity (odd, even, even); the
parity is what forbids the would-be 129 at the even-w1 point).

COROLLARY (COMPUTED, S4): the COMPLETE integer superlevel set
  S = {v in Z^3 : g(v) >= 0}  <=>  {w : w^T M w <= 518}
is contained in the box b in [-11,10], e in [-10,12], f in [-9,13]
(lambda_min = 1 gives ||w||^2 <= 518, |w_i| <= 22, then parity).
Full enumeration is complete (double-checked against the two
independent paths g = 20m - inc and the K2344 OL3 polynomial).

WEDGE TIE-IN (S5): S intersected with the K2344 off-lattice corner
wedge W = {b >= e+1, e >= 2, 1 <= f <= e-1} is EXACTLY the two
visible corners of K2344 OL3: (3,2,1) (g = 54, m = 17, inc = 286)
and (4,2,1) (g = 6, m = 19, inc = 374), byte-consistent with the
published b4t4_output.json OL2/OL3 records: the visible-corner
classification is decidable by direct enumeration of the ellipsoid,
with no monotonicity kill needed (K2344's V-decrease sharpens the
box but is not needed for finiteness).

GENERAL LEMMA instantiation (S6): d = (6,6,8), ||d||^2 = 136,
e_plus = 120, lambda = 1, R^2 = 188 + 4*sqrt(1309) ~= 332.72, so
g >= 0 implies b^2+e^2+f^2 <= 332 unconditionally; the exact
ellipsoid gives the sharper ||v||^2 <= 186.

Protocol: zero import; exact integer arithmetic except the two
declared float comparisons (R^2 and the ellipsoid ball, both with
wide safety margins).  Deterministic; run twice, byte-identical.
Final line K2344OLGAP_OK.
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

def inc(b, e, f):
    """the OL2 corner total (published closed form)."""
    return (6*b*b + 4*b*e + 4*b*f + 2*e*e + 2*e*f + 2*f*f +
            34*b + 14*e + 12*f + 40)

def mcorn(b, e, f):
    return 2*b + e + f + 8

def gap(b, e, f):
    """the gap via the published definition (independent path 1)."""
    return 20 * mcorn(b, e, f) - inc(b, e, f)

def vfun(b, e, f):
    """the K2344 OL3 visibility function (independent path 2)."""
    return (-6*b*b - 4*b*e - 4*b*f - 2*e*e - 2*e*f - 2*f*f +
            6*b + 6*e + 8*f + 120)

def wvec(b, e, f):
    return (2*b + 1, 2*e - 2, 2*f - 4)

def qform(w):
    """w^T M w with M = [[6,2,2],[2,2,1],[2,1,2]]."""
    w1, w2, w3 = w
    return (6*w1*w1 + 2*w2*w2 + 2*w3*w3 +
            2*(2*w1*w2 + 2*w1*w3 + 1*w2*w3))

def gap2(b, e, f):
    """the gap via the claimed ellipsoid identity (path 3)."""
    return (518 - qform(wvec(b, e, f))) // 4 if (518 - qform(wvec(b, e, f))) % 4 == 0 else None

WEDGE = lambda b, e, f: (b >= e + 1 and e >= 2 and 1 <= f <= e - 1)

def main():
    out = {"kit": "parabola-ddim-moment-curve-s0-l3-k2344ol-gap-"
           "ellipsoid-1815z-20261214"}

    # ---------------- S0: dependency pin ----------------
    ok(sha256file(B4T4LOG) == PIN_B4T4LOG, "S0: b4t4_output.json pin")
    with open(B4T4LOG) as f:
        b4t4 = json.load(f)
    out["S0"] = {"pins": 1}

    # ---------------- S1: the ellipsoid identity ----------------
    # both sides are degree-2 in each variable: vanishing of the
    # difference on a 7+-point product grid per variable is a
    # complete proof; the grid includes negatives and large points.
    vals = list(range(-4, 8)) + [50, 97, 150]
    bad = 0
    for b in vals:
        for e in vals:
            for f in vals:
                w = wvec(b, e, f)
                if 4 * gap(b, e, f) != 518 - qform(w):
                    bad += 1
    ok(bad == 0, "S1: 4g == 518 - w^T M w on the grid (%d bad)" % bad)
    bad = 0
    for b in vals:
        for e in vals:
            for f in vals:
                if gap(b, e, f) != vfun(b, e, f):
                    bad += 1
    ok(bad == 0, "S1: gap == OL3 V on the grid (%d)" % bad)
    out["S1"] = {"identity": "4g = 518 - w^T M w, w=(2b+1,2e-2,2f-4)",
                "center": [-0.5, 1, 2], "max_gap_rational": "259/2"}

    # ---------------- S2: positive definiteness, exact ----------------
    # Sylvester's criterion on M = [[6,2,2],[2,2,1],[2,1,2]]:
    m1 = 6
    m2 = 6 * 2 - 2 * 2
    m3 = (6 * (2 * 2 - 1 * 1) - 2 * (2 * 2 - 1 * 2) +
          2 * (2 * 1 - 2 * 2))
    ok(m1 == 6 and m2 == 8 and m3 == 10, "S2: Sylvester minors 6/8/10")
    # characteristic polynomial x^3-10x^2+19x-10 == (x-1)(x^2-9x+10):
    bad = 0
    for x in range(-5, 12):
        if (x ** 3 - 10 * x * x + 19 * x - 10) != ((x - 1) * (x * x - 9 * x + 10)):
            bad += 1
    ok(bad == 0, "S2: char poly == (x-1)(x^2-9x+10) (%d)" % bad)
    # lambda_min(M) = 1 EXACTLY: M - I is PSD by the principal-minor
    # criterion (all 7 principal minors >= 0), and singular.
    # M - I = [[5,2,2],[2,1,1],[2,1,1]]
    pms = [5, 1, 1,
           5 * 1 - 2 * 2,              # rows/cols {1,2}
           5 * 1 - 2 * 2,              # rows/cols {1,3}
           1 * 1 - 1 * 1,              # rows/cols {2,3}
           (5 * (1 * 1 - 1 * 1) - 2 * (2 * 1 - 1 * 1) +
            2 * (2 * 1 - 1 * 1))]      # det(M - I)
    ok(all(p >= 0 for p in pms) and pms[6] == 0,
       "S2: M-I PSD (principal minors %s), lambda_min = 1" % pms)
    # the center: 2*M*c = d with c = (-1/2, 1, 2), d = (6,6,8)
    c = (-1, 2, 4)  # 2c, integer
    Mc = (6 * c[0] + 2 * c[1] + 2 * c[2],
          2 * c[0] + 2 * c[1] + 1 * c[2],
          2 * c[0] + 1 * c[1] + 2 * c[2])
    ok(Mc == (6, 6, 8), "S2: 2*M*c = d (c = (-1/2,1,2))")
    out["S2"] = {"sylvester": [6, 8, 10], "lambda_min": 1,
                 "eig": [1, "(9-sqrt(41))/2", "(9+sqrt(41))/2"]}

    # ---------------- S3: the lattice maximum ----------------
    MAXPTS = [(-1, 1, 2), (-1, 1, 3), (-1, 2, 2),
              (0, 0, 2), (0, 1, 1), (0, 1, 2)]
    ok(all(gap(*p) == 128 for p in MAXPTS),
       "S3: lattice max 128 at the 6 maximizer points")
    maxpts = []
    gmax = -10 ** 9
    for b in range(-14, 14):
        for e in range(-13, 15):
            for f in range(-12, 16):
                g = vfun(b, e, f)
                if g > gmax:
                    gmax = g
                    maxpts = [(b, e, f)]
                elif g == gmax:
                    maxpts.append((b, e, f))
    ok(gmax == 128 and sorted(maxpts) == MAXPTS,
       "S3: unique lattice max set (%s, max %d)" % (sorted(maxpts), gmax))
    ok(not any(WEDGE(*p) for p in MAXPTS),
       "S3: the maximizers are OFF-wedge")
    out["S3"] = {"lattice_max": 128,
                 "max_points": [[p[0], p[1], p[2]] for p in MAXPTS]}

    # ---------------- S4: the COMPLETE superlevel set ----------------
    # lambda_min = 1: ||w||^2 <= w^T M w <= 518, |w_i| <= 22;
    # parity (odd, even, even) gives the box.
    ok(22 * 22 <= 518 < 23 * 23, "S4: |w_i| <= 22 bound")
    S = []
    for b in range(-11, 11):
        for e in range(-10, 13):
            for f in range(-9, 14):
                if qform(wvec(b, e, f)) <= 518:
                    S.append((b, e, f))
    # independent-path double check on the whole box
    bad = 0
    for b in range(-11, 11):
        for e in range(-10, 13):
            for f in range(-9, 14):
                inside = qform(wvec(b, e, f)) <= 518
                via_def = gap(b, e, f) >= 0
                if inside != via_def:
                    bad += 1
    ok(bad == 0, "S4: membership flip vs 20m-inc path (%d)" % bad)
    bad = 0
    for b in range(-11, 11):
        for e in range(-10, 13):
            for f in range(-9, 14):
                if vfun(b, e, f) >= 0 and (b, e, f) not in S:
                    bad += 1
    ok(bad == 0, "S4: membership flip vs OL3 V path (%d)" % bad)
    # completeness: a strictly larger box finds nothing new
    extra = []
    for b in range(-14, 14):
        for e in range(-13, 15):
            for f in range(-12, 16):
                if vfun(b, e, f) >= 0:
                    if not (-11 <= b <= 10 and -10 <= e <= 12 and
                            -9 <= f <= 13):
                        extra.append((b, e, f))
    ok(extra == [], "S4: superlevel point outside the box (%s)" % extra)
    out["S4"] = {"size": len(S)}

    # ---------------- S5: wedge intersection == the 2 corners ----
    Sw = sorted(v for v in S if WEDGE(*v))
    mine = sorted((b, e, f, mcorn(b, e, f), inc(b, e, f), gap(b, e, f))
                  for (b, e, f) in Sw)
    ok([(p[0], p[1], p[2], p[5]) for p in mine] ==
       [(3, 2, 1, 54), (4, 2, 1, 6)],
       "S5: wedge intersection != the K2344 visible 2 corners")
    ok([(p[3], p[4]) for p in mine] == [(17, 286), (19, 374)],
       "S5: corner m/inc != published singleton values")
    ol2 = b4t4["lemmas"]["OL2"]["claim"]
    ol3 = b4t4["lemmas"]["OL3"]["claim"]
    ok("6b^2+4be+4bf+2e^2+2ef+2f^2+34b+14e+12f+40" in ol2 and
       "286" in ol2 and "374" in ol2,
       "S5: OL2 published claim string mismatch")
    ok("V(5,2,1) = -54" in ol3 and "V(4,3,1) = -16" in ol3 and
       "(V = 54)" in ol3 and "(V = 6)" in ol3,
       "S5: OL3 published claim string mismatch")
    ok(vfun(5, 2, 1) == -54 and vfun(4, 3, 1) == -16,
       "S5: independent V kill values")
    # byte-equal tie-in with the published r2c visible_4block records
    ok([[p[0], p[1], p[2], p[3]] for p in mine] ==
       b4t4["r2c"]["visible_4block"],
       "S5: wedge corners != published r2c visible_4block")
    out["S5"] = {"wedge_points": 2}

    # ---------------- S6: the two unconditional balls ----------------
    # general-lemma ball: R^2 = 188 + 4*sqrt(1309) ~= 332.72
    R2 = ((math.sqrt(136) + math.sqrt(616)) / 2) ** 2
    ok(abs(R2 - (188 + 4 * math.sqrt(1309))) < 1e-9,
       "S6: R^2 closed form")
    ok(332 < R2 < 333, "S6: R^2 in (332, 333)")
    bad = 0
    for v in S:
        if v[0] * v[0] + v[1] * v[1] + v[2] * v[2] > 332:
            bad += 1
    ok(bad == 0, "S6: general-lemma ball 332 violated (%d)" % bad)
    # exact-ellipsoid ball: ||v|| <= ||c|| + sqrt(259/2),
    # (sqrt(21)/2 + sqrt(259/2))^2 ~= 186.95
    B2 = (math.sqrt(21) / 2 + math.sqrt(259 / 2)) ** 2
    ok(186 < B2 < 187, "S6: ellipsoid ball^2 in (186, 187)")
    bad = 0
    for v in S:
        if v[0] * v[0] + v[1] * v[1] + v[2] * v[2] > 186:
            bad += 1
    ok(bad == 0, "S6: ellipsoid ball 186 violated (%d)" % bad)
    out["S6"] = {"general_ball_sq": 332, "ellipsoid_ball_sq": 186}

    # ---------------- S7: shell statistics ----------------
    g0 = sorted(v for v in S if gap(*v) == 0)
    gmaxS = max(gap(*v) for v in S)
    gminS = min(gap(*v) for v in S)
    ok(gmaxS == 128, "S7: shell max")
    ok(gminS == 0, "S7: shell min (g=0 points exist)")
    ok(all(qform(wvec(*v)) == 518 for v in g0),
       "S7: g=0 shell is the w^T M w = 518 shell")
    ok(not any(WEDGE(*v) for v in g0),
       "S7: no g=0 point on the wedge")
    out["S7"] = {"g0_points": [[v[0], v[1], v[2]] for v in g0],
                 "g0_count": len(g0), "gap_max": gmaxS, "gap_min": gminS}

    # ---------------- S8: published tie-in ----------------
    ok(b4t4.get("checks") == 228,
       "S8: published b4t4_output scalars")
    ok(all(k in b4t4["lemmas"] for k in ("OL1", "OL2", "OL3")),
       "S8: OL1/OL2/OL3 keys present")
    out["S8"] = {"b4t4_match": True}

    out["checks"] = CHECKS[0]
    out["failures"] = FAILS[0]
    outp = os.path.join(KIT, "output", "olg-log.json")
    os.makedirs(os.path.dirname(outp), exist_ok=True)
    with open(outp, "w") as f:
        json.dump(out, f, indent=1, sort_keys=True)
    print("checks:", CHECKS[0], "failures:", FAILS[0])
    print("superlevel size:", len(S), " g=0 shell:", len(g0),
          " lattice max:", gmax, "at", sorted(maxpts))
    if FAILS[0] == 0:
        print("K2344OLGAP_OK")
    else:
        print("K2344OLGAP_BAD")
    return 0 if FAILS[0] == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
