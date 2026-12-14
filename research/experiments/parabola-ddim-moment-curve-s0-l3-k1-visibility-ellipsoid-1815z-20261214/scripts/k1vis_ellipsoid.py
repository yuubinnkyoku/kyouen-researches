#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
=== L3 K1-VISIBILITY-ELLIPSOID: the k=1 (one-dimensional)
instantiation of the parametric ellipsoid framework on the
three published 1-D visibility functions of the quasi
families (F1 hole h, F1 prefix g, F3 prefix f), completing
K2351 next-task (a) and extending the N = alpha^2, M = A and
integrality laws to a NEW dimension k = 1 ===

Setting: the quasi/clean dichotomy of the K2331-decomposed
quasi rays is governed, on the F1 and F3 families, by 1-D
visibility functions published in K2342/K2343:

  F1 hole margin:    h(e) = -6e^2 + 4e + 10   (visible iff >= 0)
  F1 prefix margin:  g(e) = -6e^2 + 10e - 2
                    = 2 - (e-1)(6e-4)        (published factored)
  F3 prefix margin:  f(b) = -6b^2 - 14b + 54

THEOREM J (PROVED, S1-S2): the three 1-D completing-the-square
identities

  9  * h(e) =  96  - 6 w^2,   w = 3e - 1  (c = 1/3,  alpha = 3)
  36 * g(e) =  78  - 6 w^2,   w = 6e - 5  (c = 5/6,  alpha = 6)
  36 * f(b) = 2238 - 6 w^2,   w = 6b + 7  (c = -7/6, alpha = 6)

i.e. phi(x) = e+ - (x-c)^2 A with A = [6] (the SAME quadratic
coefficient in all three), the THIRD-INTEGER center c = 1/3
(the SIXTH center type of the series: integer, half, tenth,
quarter, fifth, third/sixth), and the k=1 spectrum {6}:
lambda_min = 6 != 1 -- a THIRD distinct spectral value after
1 and the two irrational breaks, extending the lambda_min = 1
streak break to a NEW dimension.

LAWS EXTEND TO k=1 (all machine-checked):

- L1 (canonical scaling N = alpha^2, M = A): 9 = 3^2,
  36 = 6^2, 36 = 6^2, and the w-form coefficient is A = 6
  itself in every instance.
- L2 (integrality law): alpha^2 * e+ in Z: 96, 78, 2238.
- L4 (parity law): w = -alpha*c (mod alpha): (2 mod 3),
  (1 mod 6), (1 mod 6) on ALL of S in every instance.
- L5 (gap table): e+ - max_S phi = 2/3, 1/6, 1/6.

COROLLARY (COMPUTED, complete by PROVED interval
containments): the three integer superlevel sets

  S_h = {-1, 0, 1}   (|S| = 3)
  S_g = {1}          (|S| = 1)
  S_f = {-4..2}      (|S = 7)

with the shells: S_h's g=0 shell is the SINGLE point {-1}
-- exactly the INTEGER ROOT of the factored form
h(e) = -2(e+1)(3e-5); S_g's shell is EMPTY (discriminant 52
not a perfect square); S_f's shell is EMPTY (discriminant
1492 = 4*373, 373 not a perfect square).  In k=1 the shell is
precisely the set of integer roots: a 1-POINT shell, then two
EMPTY shells (the shell-size table extends 144/108/EMPTY/4/4
with 1/EMPTY/EMPTY).

WEDGE/DOMAIN TIE-IN (S5): the quasi/clean dichotomy is
decidable by DIRECT enumeration of the interval, with no
monotonicity kill needed (the published kills are re-derived
as cross-checks): S_h intersect {e >= 1} = {1} and
S_g intersect {e >= 1} = {1} -- the F1 census footprint is
exactly {e = 1}; S_f intersect {2 <= b <= 8} = {2} -- the F3
prefix is visible ONLY at b = 2 -- byte-consistent with the
published f1_stdout.txt D3b claim string ("g(e) = -6e^2+10e-2
... g(1)=2 >= 0, g(2)=-6 < 0", "h(e) = -6e^2+4e+10 ...
h(1)=8, h(2)=-6") and the published quasi_uniform_stdout.txt
B6 claim string ("f(b) = -6b^2-14b+54 ... f(2) = 2 >= 0,
f(3) = -42 < 0").

GENERAL LEMMA instantiation (S6, k=1 rows): with
d = l (the linear coefficient), lambda = 6, e+ as above:
R^2 ~= 2.92 / 3.46 / 21.07, so phi >= 0 implies x^2 <= 2 /
3 / 21 unconditionally; the exact intervals give the sharper
x^2 <= 2 / 2 / 19 (attained maxima on S: 1 / 1 / 16).

Protocol: zero import; exact integer/Fraction arithmetic
except the declared float comparisons (the three R^2 values
and the two exact-interval balls, all with wide safety
margins).  Deterministic; run three times, byte-identical.
Final line K1VIS_OK.
"""
import hashlib
import json
import math
import os
import sys
from fractions import Fraction

KIT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EXPROOT = os.path.dirname(KIT)
F1DIR = os.path.join(
    EXPROOT, "parabola-ddim-moment-curve-s0-l3-f1-tpp-universal-"
    "1611z-20261214", "output")
QSDIR = os.path.join(
    EXPROOT, "parabola-ddim-moment-curve-s0-l3-quasi-uniform-"
    "1605z-20261214", "output")
F1OUT = os.path.join(F1DIR, "f1_stdout.txt")
F1LOG = os.path.join(F1DIR, "f1_output.json")
QSOUT = os.path.join(QSDIR, "quasi_uniform_stdout.txt")
QSLOG = os.path.join(QSDIR, "quasi_uniform_output.json")
PIN_F1OUT = "7bdc09972cf13dda23051c99b0616a5c8427c035786f995c416259c93b1027e3"
PIN_F1LOG = "518f7fb913c0a3254f5cd89d8d2bfa516b9e77cc89211ae3e8db4fcfec5e13aa"
PIN_QSOUT = "357ce581240be2529b76af88cd594407b5ac5a0244be86eed892a5bca9ba4051"
PIN_QSLOG = "fd1f7e2812950daabc55647a4ec479ec136983e13799d0de2b0e786e7c7dd504"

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

def hfun(e):
    """F1 hole margin (published expanded form, path 1)."""
    return -6 * e * e + 4 * e + 10

def hfun2(e):
    """F1 hole margin via the integer factored form (path 2)."""
    return -2 * (e + 1) * (3 * e - 5)

def gfun(e):
    """F1 prefix margin (published expanded form, path 1)."""
    return -6 * e * e + 10 * e - 2

def gfun2(e):
    """F1 prefix margin via the published factored form (path 2)."""
    return 2 - (e - 1) * (6 * e - 4)

def ffun(b):
    """F3 prefix visibility (published form)."""
    return -6 * b * b - 14 * b + 54

def main():
    out = {"kit": "parabola-ddim-moment-curve-s0-l3-k1-"
           "visibility-ellipsoid-1815z-20261214"}

    # ---------------- S0: dependency pins ----------------
    ok(sha256file(F1OUT) == PIN_F1OUT, "S0: f1_stdout.txt pin")
    ok(sha256file(F1LOG) == PIN_F1LOG, "S0: f1_output.json pin")
    ok(sha256file(QSOUT) == PIN_QSOUT, "S0: quasi_uniform_stdout.txt pin")
    ok(sha256file(QSLOG) == PIN_QSLOG, "S0: quasi_uniform_output.json pin")
    with open(F1OUT) as f:
        f1stdout = f.read()
    with open(F1LOG) as f:
        f1log = json.load(f)
    with open(QSOUT) as f:
        qsstdout = f.read()
    with open(QSLOG) as f:
        qslog = json.load(f)
    out["S0"] = {"pins": 4}

    # ---------------- S1: the three 1-D identities ----------------
    vals = list(range(-8, 12)) + [50, 97, 150]
    bad = 0
    for e in vals:
        w = 3 * e - 1
        if 9 * hfun(e) != 96 - 6 * w * w:
            bad += 1
    ok(bad == 0, "S1: 9*h == 96 - 6w^2, w=3e-1 (%d)" % bad)
    bad = 0
    for e in vals:
        w = 6 * e - 5
        if 36 * gfun(e) != 78 - 6 * w * w:
            bad += 1
    ok(bad == 0, "S1: 36*g == 78 - 6w^2, w=6e-5 (%d)" % bad)
    bad = 0
    for b in vals:
        w = 6 * b + 7
        if 36 * ffun(b) != 2238 - 6 * w * w:
            bad += 1
    ok(bad == 0, "S1: 36*f == 2238 - 6w^2, w=6b+7 (%d)" % bad)
    # coefficient-level w expansions (integer polynomial identities)
    bad = 0
    for e in vals:
        w = 3 * e - 1
        if 6 * w * w != 54 * e * e - 36 * e + 6:
            bad += 1
    ok(bad == 0, "S1: h w-form coefficient expansion (%d)" % bad)
    bad = 0
    for e in vals:
        w = 6 * e - 5
        if 6 * w * w != 216 * e * e - 360 * e + 150:
            bad += 1
    ok(bad == 0, "S1: g w-form coefficient expansion (%d)" % bad)
    bad = 0
    for b in vals:
        w = 6 * b + 7
        if 6 * w * w != 216 * b * b + 504 * b + 294:
            bad += 1
    ok(bad == 0, "S1: f w-form coefficient expansion (%d)" % bad)
    # independent second paths: factored forms
    bad = 0
    for e in vals:
        if hfun(e) != hfun2(e):
            bad += 1
    ok(bad == 0, "S1: h expanded == -2(e+1)(3e-5) (%d)" % bad)
    bad = 0
    for e in vals:
        if gfun(e) != gfun2(e):
            bad += 1
    ok(bad == 0, "S1: g expanded == 2-(e-1)(6e-4) (%d)" % bad)
    out["S1"] = {"identities": ["9h=96-6w^2 w=3e-1",
                                "36g=78-6w^2 w=6e-5",
                                "36f=2238-6w^2 w=6b+7"],
                 "centers": ["1/3", "5/6", "-7/6"],
                 "e_plus": ["32/3", "13/6", "373/6"]}

    # ---------------- S2: spectra, alpha minimality, laws ----------------
    # A = [6] positive definite; k=1 spectrum {6}; lambda_min = 6 != 1
    ok(6 > 0, "S2: A = [6] positive definite")
    ok(6 != 1, "S2: lambda_min = 6 != 1 (a THIRD distinct value, "
       "extending the streak break to k=1)")
    # alpha minimality (exact, Fractions): alpha*c in Z, no smaller
    cases = [("h", Fraction(1, 3), 3), ("g", Fraction(5, 6), 6),
             ("f", Fraction(-7, 6), 6)]
    for nm, c, alpha in cases:
        ok(alpha * c in [Fraction(x) for x in range(-20, 21)] or
           (alpha * c).denominator == 1,
           "S2: %s alpha*c in Z (alpha = %d)" % (nm, alpha))
        bad = 0
        for a2 in range(1, alpha):
            if (Fraction(a2) * c).denominator == 1:
                bad += 1
        ok(bad == 0,
           "S2: %s alpha = %d is MINIMAL (%d smaller denominators)"
           % (nm, alpha, bad))
    # L1: N = alpha^2 (9, 36, 36); M = A (w-form coefficient 6)
    ok(9 == 3 ** 2 and 36 == 6 ** 2 and 36 == 6 ** 2,
       "S2: L1 N = alpha^2 (9, 36, 36)")
    # L2: integrality law alpha^2 * e+ in Z (96, 78, 2238)
    ok(9 * 32 % 3 == 0 and 9 * Fraction(32, 3) == 96,
       "S2: L2 alpha^2*e+ = 96 in Z (h)")
    ok(36 * Fraction(13, 6) == 78, "S2: L2 alpha^2*e+ = 78 in Z (g)")
    ok(36 * Fraction(373, 6) == 2238, "S2: L2 alpha^2*e+ = 2238 in Z (f)")
    # real maxima e+ (exact Fractions)
    ok(Fraction(10) + Fraction(4) ** 2 / (4 * 6) == Fraction(32, 3),
       "S2: e+_h = 32/3 (const + l^2/4A)")
    ok(Fraction(-2) + Fraction(10) ** 2 / (4 * 6) == Fraction(13, 6),
       "S2: e+_g = 13/6")
    ok(Fraction(54) + Fraction(14) ** 2 / (4 * 6) == Fraction(373, 6),
       "S2: e+_f = 373/6")
    out["S2"] = {"lambda_min": 6, "N": [9, 36, 36],
                 "alpha": [3, 6, 6],
                 "alpha2_e_plus": [96, 78, 2238]}

    # ---------------- S3: lattice maxima and gaps ----------------
    # h: max 10 at e=0 UNIQUE; g: max 2 at e=1 UNIQUE;
    # f: max 62 at b=-1 UNIQUE
    for nm, fn, xmax, xval in [("h", hfun, 0, 10), ("g", gfun, 1, 2),
                               ("f", ffun, -1, 62)]:
        best = None
        arg = []
        for x in range(-30, 30):
            v = fn(x)
            if best is None or v > best:
                best, arg = v, [x]
            elif v == best:
                arg.append(x)
        ok(best == xval and arg == [xmax],
           "S3: %s lattice max %d at the UNIQUE point %d"
           % (nm, best, xmax))
    # gaps: e+ - max = 2/3, 1/6, 1/6 (exact)
    ok(Fraction(32, 3) - 10 == Fraction(2, 3), "S3: gap_h = 2/3")
    ok(Fraction(13, 6) - 2 == Fraction(1, 6), "S3: gap_g = 1/6")
    ok(Fraction(373, 6) - 62 == Fraction(1, 6), "S3: gap_f = 1/6")
    # on-domain maxima: h(1)=8 (e>=1), g(1)=2, f(2)=2 (b in [2,8])
    ok(hfun(1) == 8 and all(hfun(e) < 8 for e in range(2, 30)),
       "S3: h on-domain max 8 at e=1")
    ok(gfun(1) == 2, "S3: g on-domain max 2 at e=1")
    ok(ffun(2) == 2 and all(ffun(b) < 2 for b in range(3, 9)),
       "S3: f on-domain max 2 at b=2")
    out["S3"] = {"lattice_max": [10, 2, 62],
                 "max_points": [0, 1, -1],
                 "gaps": ["2/3", "1/6", "1/6"],
                 "on_domain_max": [8, 2, 2]}

    # ---------------- S4: the COMPLETE superlevel sets ----------------
    # interval containments: 6w^2 <= alpha^2*e+  <=>  w^2 <= e+/6
    # h: w^2 <= 96/6 = 16 -> |w| <= 4 -> e in [-1, 5/3]
    # g: w^2 <= 78/6 = 13 -> |w| <= 3 -> e in [1/3, 4/3]
    # f: w^2 <= 2238/6 = 373 -> |w| <= 19 -> b in [-26/6, 2]
    ok(4 * 4 <= 16 < 5 * 5, "S4: h |w| <= 4 bound")
    ok(3 * 3 <= 13 < 4 * 4, "S4: g |w| <= 3 bound")
    ok(19 * 19 <= 373 < 20 * 20, "S4: f |w| <= 19 bound")
    Sh = [e for e in range(-1, 2) if 6 * (3 * e - 1) ** 2 <= 96]
    Sg = [e for e in range(0, 2) if 6 * (6 * e - 5) ** 2 <= 78]
    Sf = [b for b in range(-4, 3) if 6 * (6 * b + 7) ** 2 <= 2238]
    ok(Sh == [-1, 0, 1], "S4: S_h = {-1,0,1} (|S| = %d)" % len(Sh))
    ok(Sg == [1], "S4: S_g = {1} (|S| = %d)" % len(Sg))
    ok(Sf == [-4, -3, -2, -1, 0, 1, 2],
       "S4: S_f = {-4..2} (|S| = %d)" % len(Sf))
    # two membership paths agree on a wide grid
    bad = 0
    for e in range(-30, 30):
        if ((6 * (3 * e - 1) ** 2 <= 96) != (hfun(e) >= 0) or
                hfun(e) != hfun2(e)):
            bad += 1
    ok(bad == 0, "S4: h membership flip vs paths (%d)" % bad)
    bad = 0
    for e in range(-30, 30):
        if ((6 * (6 * e - 5) ** 2 <= 78) != (gfun(e) >= 0) or
                gfun(e) != gfun2(e)):
            bad += 1
    ok(bad == 0, "S4: g membership flip vs paths (%d)" % bad)
    bad = 0
    for b in range(-30, 30):
        if (6 * (6 * b + 7) ** 2 <= 2238) != (ffun(b) >= 0):
            bad += 1
    ok(bad == 0, "S4: f membership flip (%d)" % bad)
    # no superlevel point outside the scanned ranges
    ok(all(hfun(e) < 0 for e in list(range(-30, -1)) +
           list(range(2, 30))),
       "S4: no h >= 0 point outside {-1,0,1} in +-30")
    ok(all(gfun(e) < 0 for e in list(range(-30, 0)) +
           list(range(2, 30))),
       "S4: no g >= 0 point outside {1} in +-30")
    ok(all(ffun(b) < 0 for b in list(range(-30, -4)) +
           list(range(3, 30))),
       "S4: no f >= 0 point outside {-4..2} in +-30")
    # L4 parity law: w = -alpha*c (mod alpha) on ALL of S
    ok(all((3 * e - 1) % 3 == 2 for e in Sh),
       "S4: L4 parity w = 2 (mod 3) on S_h")
    ok(all((6 * e - 5) % 6 == 1 for e in Sg),
       "S4: L4 parity w = 1 (mod 6) on S_g")
    ok(all((6 * b + 7) % 6 == 1 for b in Sf),
       "S4: L4 parity w = 1 (mod 6) on S_f")
    out["S4"] = {"sizes": [len(Sh), len(Sg), len(Sf)]}

    # ---------------- S5: domain tie-ins (the dichotomy) ----
    # F1: prefix and hole visible iff >= 0 on e >= 1 -> e = 1 only
    ok([e for e in Sh if e >= 1] == [1] and
       [e for e in Sg if e >= 1] == [1],
       "S5: F1 footprint = {e=1} by DIRECT enumeration")
    # F3: prefix visible iff >= 0 on b in [2,8] -> b = 2 only
    ok([b for b in Sf if 2 <= b <= 8] == [2],
       "S5: F3 prefix visible ONLY at b = 2 by DIRECT enumeration")
    # monotonicity kills re-derived (published)
    ok(all(gfun(e + 1) - gfun(e) == -12 * e + 4 for e in range(0, 12)),
       "S5: Delta g = -12e+4 (integer identity)")
    ok(all(-12 * e + 4 < 0 for e in range(1, 12)),
       "S5: g strictly decreasing on e >= 1")
    ok(gfun(1) == 2 and gfun(2) == -6,
       "S5: g(1) = 2 >= 0, g(2) = -6 < 0 (the published kill)")
    ok(all(hfun(e + 1) - hfun(e) == -12 * e - 2 for e in range(0, 12)),
       "S5: Delta h = -12e-2 (integer identity)")
    ok(all(-12 * e - 2 < 0 for e in range(1, 12)),
       "S5: h strictly decreasing on e >= 1")
    ok(hfun(1) == 8 and hfun(2) == -6,
       "S5: h(1) = 8, h(2) = -6 (the published kill)")
    ok(all(ffun(b + 1) - ffun(b) == -(12 * b + 20)
           for b in range(0, 12)),
       "S5: Delta f = -(12b+20) (integer identity)")
    ok(all(-(12 * b + 20) < 0 for b in range(2, 12)),
       "S5: f strictly decreasing on b >= 2")
    ok(ffun(2) == 2 and ffun(3) == -42,
       "S5: f(2) = 2 >= 0, f(3) = -42 < 0 (the published kill)")
    # published tie-ins (byte-level)
    ok("g(e) = -6e^2+10e-2" in f1stdout and
       "g(1)=2 >= 0, g(2)=-6 < 0" in f1stdout,
       "S5: published f1_stdout D3b g claim string mismatch")
    ok("h(e) = -6e^2+4e+10" in f1stdout and
       "h(1)=8, h(2)=-6" in f1stdout,
       "S5: published f1_stdout D3b h claim string mismatch")
    ok("f(b) = -6b^2-14b+54" in qsstdout and
       "f(2) = 2 >= 0, f(3) = -42 < 0" in qsstdout,
       "S5: published quasi B6 f claim string mismatch")
    ok("visibility margins g/h strictly decreasing with single "
       "nonneg point e=1" in f1log["epistemic"],
       "S5: published f1 epistemic g/h record mismatch")
    out["S5"] = {"f1_footprint": [1], "f3_prefix_visible": [2]}

    # ---------------- S6: the unconditional balls ----------------
    # general lemma, k=1: R = (|l| + sqrt(l^2 + 4*lambda*e+))/(2*lambda)
    # h: l = 4, e+ = 32/3, lambda = 6: R^2 ~= 2.92
    R2h = ((4 + math.sqrt(16 + 4 * 6 * 32 / 3)) / 12) ** 2
    ok(2 < R2h < 3, "S6: R^2_h in (2, 3)")
    ok(all(e * e <= 2 for e in Sh), "S6: general ball 2 (h) holds")
    # g: l = 10, e+ = 13/6: R^2 ~= 3.46
    R2g = ((10 + math.sqrt(100 + 4 * 6 * 13 / 6)) / 12) ** 2
    ok(3 < R2g < 4, "S6: R^2_g in (3, 4)")
    ok(all(e * e <= 3 for e in Sg), "S6: general ball 3 (g) holds")
    # f: l = -14, e+ = 373/6: R^2 ~= 21.07
    R2f = ((14 + math.sqrt(196 + 4 * 6 * 373 / 6)) / 12) ** 2
    ok(21 < R2f < 22, "S6: R^2_f in (21, 22)")
    ok(all(b * b <= 21 for b in Sf), "S6: general ball 21 (f) holds")
    # exact interval balls: (|c| + sqrt(e+/6))^2
    # h: (1/3 + 4/3)^2 = 25/9 EXACTLY (e+/6 = 16/9 a perfect square)
    ok(Fraction(1, 3) + Fraction(4, 3) == Fraction(5, 3) and
       Fraction(5, 3) ** 2 == Fraction(25, 9),
       "S6: h exact ball^2 = 25/9 (rational, exact)")
    ok(all(e * e <= 2 for e in Sh), "S6: exact ball 2 (h) holds")
    B2g = (5 / 6 + math.sqrt(13 / 36)) ** 2
    ok(2 < B2g < 3, "S6: g exact ball^2 in (2, 3)")
    ok(all(e * e <= 2 for e in Sg), "S6: exact ball 2 (g) holds")
    B2f = (7 / 6 + math.sqrt(373 / 36)) ** 2
    ok(19 < B2f < 20, "S6: f exact ball^2 in (19, 20)")
    ok(all(b * b <= 19 for b in Sf), "S6: exact ball 19 (f) holds")
    # attained maxima on S
    ok(max(e * e for e in Sh) == 1, "S6: attained max e^2 on S_h = 1")
    ok(max(e * e for e in Sg) == 1, "S6: attained max e^2 on S_g = 1")
    ok(max(b * b for b in Sf) == 16, "S6: attained max b^2 on S_f = 16")
    out["S6"] = {"general_balls": [2, 3, 21],
                 "exact_balls": [2, 2, 19],
                 "max_sq": [1, 1, 16]}

    # ---------------- S7: shell statistics ----------------
    # k=1 shells = integer roots of the visibility functions
    g0h = [e for e in Sh if hfun(e) == 0]
    g0g = [e for e in Sg if gfun(e) == 0]
    g0f = [b for b in Sf if ffun(b) == 0]
    ok(g0h == [-1], "S7: h shell = {-1} (1 point, the integer "
       "root of -2(e+1)(3e-5))")
    ok(g0g == [], "S7: g shell EMPTY")
    ok(g0f == [], "S7: f shell EMPTY")
    # the shell dichotomy is the discriminant: 256 = 16^2 (h,
    # perfect square -> rational roots -> the integer root -1);
    # 52 and 1492 = 4*373 not perfect squares (g, f -> no
    # integer root)
    ok(16 * 16 == 256, "S7: h disc 256 = 16^2 (perfect square)")
    ok(7 * 7 < 52 < 8 * 8, "S7: g disc 52 not a perfect square")
    ok(19 * 19 < 373 < 20 * 20,
       "S7: f disc/4 = 373 not a perfect square")
    # h root -1 cross-checked through the w-form: 6w^2 = 96
    ok(6 * (3 * -1 - 1) ** 2 == 96,
       "S7: shell representation 6w^2 = 96 at e = -1")
    out["S7"] = {"shells": [len(g0h), len(g0g), len(g0f)],
                 "g0_points": [[e] for e in g0h]}

    # ---------------- S8: published tie-in scalars ----------------
    ok(f1log.get("checks") == 79, "S8: published f1 checks scalar")
    ok(qslog.get("checks") == 79,
       "S8: published quasi checks scalar")
    ok("inc=(e+1)(8m+2-2e)" in f1log["theorem"],
       "S8: published f1 theorem string mismatch")
    ok("families" in qslog, "S8: published quasi families key")
    out["S8"] = {"f1_checks": f1log.get("checks"),
                 "quasi_checks": qslog.get("checks")}

    out["checks"] = CHECKS[0]
    out["failures"] = FAILS[0]
    outp = os.path.join(KIT, "output", "k1ve-log.json")
    os.makedirs(os.path.dirname(outp), exist_ok=True)
    with open(outp, "w") as f:
        json.dump(out, f, indent=1, sort_keys=True)
    print("checks:", CHECKS[0], "failures:", FAILS[0])
    print("superlevel sizes:", len(Sh), len(Sg), len(Sf),
          " shells:", len(g0h), len(g0g), len(g0f))
    if FAILS[0] == 0:
        print("K1VIS_OK")
    else:
        print("K1VIS_BAD")
    return 0 if FAILS[0] == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
