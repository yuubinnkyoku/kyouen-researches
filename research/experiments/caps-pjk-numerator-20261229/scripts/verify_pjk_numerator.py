#!/usr/bin/env python3
"""CAPS P_jk numerator product-form kit (fast lane, kit caps-pjk-numerator-20261229).

THEOREM P (general jk >= 3, both families; extends K8076). With
n = jk - 2, half = ceil(n/2), fl = floor(n/2),
O_n(t) = prod_{i=1}^{fl} (2t-2i-1),
B_num(t)   = (1-2jk)t + (jk+2),
B_cross(t) = (3-2jk)t + (jk+2),
the reduced numerator of both families' rational function (repo
convention, monic) is EXACTLY the product form

    P_jk(t) = 2^half * B_jk(t) * O_n(t)
              + FF(t - half - 1, fl) * (t^2 + t - 2n - 2)

PROOF: K8076 (P4)/(P5) give P_jk = num_total / FF(t-1, half) with
num_total = B*FF(2t-2,n) + (t-1)*FF(t-2,n-1)*(t^2+t-2n-2). Divide
termwise: FF(2t-2,n)/FF(t-1,half) = 2^half*O_n (K8076 P1), and
(t-1)*FF(t-2,n-1)/FF(t-1,half) = FF(t-2,n-1)/[(t-2)...(t-half)]
= (t-half-1)...(t-n) = FF(t-half-1, n-half) = FF(t-half-1, fl).
Exact for all jk >= 3, both families (no scalar ambiguity: the
second term is monic of degree fl+2 = floor(jk/2)+1).

COROLLARY 1 (proved). P^cross_jk(t) - P^num_{jk-2}(t)
    = 2^(half+1) * t * O_n(t)      (all jk >= 3)
because B_cross - B_num = 2t and the second term is shared.

COROLLARY 2 (proved). For all t in the engine domain and all
jk >= 3, with A = C(2t-2, t-2):
    Delta_jk(3,t) - num_{jk-2}(t) = A*2t/(t-1) + 6
(Delta = A*P^cross/Q + 3-jk, num = A*P^num/Q - (5+j), shared
denominator Q (K8076 C1), and (3-jk)+(5+j) = 6.)

COROLLARY 3 (proved). S of the (2,2) profile has the closed form
    S((t-2,t-2,t)) = 2*Phi(3) - 2t*C(2t-2,t-2)/(t-1) - 6
since Delta - num = 2*Phi(3) - S(2,2) identically.

COMPUTED (this kit, not claimed in general):
(R1) threshold = ceiling-of-root: for j = 1..13 the num-family
     root r_n satisfies ceil(r_n) = t*_j, and for jk = 4..15 the
     cross-family root r_c satisfies ceil(r_c) = tc(jk) (exact
     sign-change check at the published thresholds + Sturm single
     root from K8062..K8077).
(R2) root offset: r_n - r_c = 2^(jk-1) + eps_jk with
     0 < eps_jk < 1 (jk = 4..15), eps decreasing from 0.2794
     (jk=4) to 0.0435 (jk=15); in particular frac(r_c) + eps < 1
     in all computed rows, which is exactly the mechanism behind
     t*_{jk-2} - tc(jk) = 2^(jk-1) (cross row jk=4..15).
     The all-jk statement remains OPEN.

Gates (fail-closed):
  T1  product form vs derivation, jk=3..32, both families (exact).
  T2  Corollary 1, jk=3..32 (exact).
  T3  Corollary 2 vs engine: grids jk=3..16 (t in [jk+2, jk+8)) +
      big points (13, 51226), (14, 110624), (15, 221222) (exact).
  T4  Corollary 3 vs engine: t = 3..60 (exact).
  T5  (R1) exact sign change P(t0-1) < 0 < P(t0) at published
      thresholds: num j=1..13 at t*_j, cross jk=4..15 at tc(jk);
      plus ceil(nroot) == published threshold (high precision).
  T6  (R2) offset table jk=4..15: eps in (0,1), recorded;
      published t*_{jk-2} - tc(jk) == 2^(jk-1) for jk=4..15.
  T7  regression: product form at jk=13,14,15 reproduces the
      published coefficient tables NUM_P[11..13] (K8074/K8075/
      K8077) and CROSS_P[13..15] (K8074/K8075/K8077).
  T8  symbolic Corollary 2: cancel(A*(P^cross-P^num)/Q + 6 -
      A*2t/(t-1)) == 0, jk=3..16.
"""
import json
import os
import sys
from fractions import Fraction
from math import comb
import sympy as sp
from sympy.functions.combinatorial.factorials import FallingFactorial as FF

HERE = os.path.dirname(os.path.abspath(__file__))
KIT = os.path.dirname(HERE)
OUT_DIR = os.path.join(KIT, "output")
os.makedirs(OUT_DIR, exist_ok=True)

fails = []
def gate(name, ok, detail=""):
    if not ok:
        fails.append(f"{name}: {detail}")
        print(f"FAIL {name}: {detail}")
    else:
        print(f"pass {name}: {detail}")
    return ok

def raw_S(p, q):
    tv = q - 1
    k = sum(p)
    D = [r for r in p if r <= tv - 1]
    h = sum(1 for r in p if r == tv)
    caps = sum(2*comb(k-ri, tv) + ri*comb(k-ri, tv-1) - 2*h for ri in D)
    return caps + sum(D)

def Phi3(tv):
    return 2*comb(2*tv-2, tv) + (tv-1)*comb(2*tv-2, tv-1) + (tv-1)

def defic_profile(x, y, q, w=3):
    tv = q - 1
    return tuple(sorted([tv-x, tv-y] + [tv]*(w-2)))

t = sp.symbols('t', integer=True, positive=True)

def ff(expr, m):
    if m == 0:
        return sp.Integer(1)
    return FF(expr, m)

def O_of(n):
    O = sp.Integer(1)
    for i in range(1, n // 2 + 1):
        O = O * (2*t - 2*i - 1)
    return sp.expand(O)

def B_of(jk, family):
    if family == "num":
        return sp.expand((1 - 2*jk)*t + (jk + 2))
    return sp.expand((3 - 2*jk)*t + (jk + 2))

def product_form(jk, family):
    n = jk - 2
    half = int(sp.ceiling(sp.Rational(n, 2)))
    fl = n // 2
    return sp.expand(2**half * B_of(jk, family) * O_of(n)
                     + ff(t - half - 1, fl) * (t**2 + t - 2*n - 2))

def derive_PQ(jk, family):
    n = jk - 2
    if family == "num":
        R = (2*(2*t-1)/(t-1) + (t-jk)*(2*t-1)/(t-1)
             + 2*ff(t-2, n)/ff(2*t-2, n) + t*ff(t-1, n)/ff(2*t-2, n)
             - (4+2*t))
    else:
        R = (-2 + (6-t-jk)*t/(t-1) + (t-jk)
             + 2*ff(t-2, n)/ff(2*t-2, n)
             + (t-1)*t*ff(t-2, n-1)/ff(2*t-2, n))
    R = sp.cancel(R)
    P, Q = sp.fraction(sp.together(R))
    P = sp.Poly(P, t); Q = sp.Poly(Q, t)
    if P.LC() < 0:
        P, Q = -P, -Q
    return P, Q

TSTAR = {1: 9, 2: 27, 3: 72, 4: 178, 5: 420, 6: 966, 7: 2185, 8: 4877,
         9: 10769, 10: 23573, 11: 51226, 12: 110624, 13: 237606}
TC = {4: 19, 5: 56, 6: 146, 7: 356, 8: 838, 9: 1929, 10: 4365,
      11: 9745, 12: 21525, 13: 47130, 14: 102432, 15: 221222}
NUM_P_PUB = {
 11: [1, -51244, 927456, -6558870, 22878719, -40623326, 33345984, -8648640],
 12: [1, -110648, 2721006, -27161252, 141295749, -408157172,
      640918604, -485888688, 121080960],
 13: [1, -237630, 5842450, -58299312, 303140029, -875221650,
      1373843280, -1041790368, 259459200],
}
CROSS_P_PUB = {
 13: [1, -47148, 855776, -6077590, 21337599, -38286302, 32015424, -8648640],
 14: [1, -102456, 2524398, -25266852, 131956869, -383448564,
      607876172, -468591408, 121080960],
 15: [1, -221246, 5449234, -54510512, 284462269, -825804434,
      1307758416, -1007195808, 259459200],
}

report = {"gates": {}}

# ---------------- T1 ----------------
n_bad = 0
for jk in range(3, 33):
    for family in ("num", "cross"):
        P, Q = derive_PQ(jk, family)
        if sp.expand(P.as_expr() - product_form(jk, family)) != 0:
            n_bad += 1
            print("T1 fail", family, jk)
gate("T1 product form P_jk = 2^half*B*O_n + FF(t-half-1,fl)(t^2+t-2n-2), "
     "jk=3..32 both families", n_bad == 0, f"{n_bad} bad")
report["gates"]["T1"] = {"checked": 30*2, "bad": n_bad}

# ---------------- T2 ----------------
n_bad = 0
for jk in range(3, 33):
    n = jk - 2
    half = int(sp.ceiling(sp.Rational(n, 2)))
    Pn, _ = derive_PQ(jk, "num")
    Pc, _ = derive_PQ(jk, "cross")
    rhs = sp.expand(2**(half+1) * t * O_of(n))
    if sp.expand(Pc.as_expr() - Pn.as_expr() - rhs) != 0:
        n_bad += 1
        print("T2 fail", jk)
gate("T2 Corollary 1: P^cross_jk - P^num_{jk-2} = 2^(half+1) t O_n, "
     "jk=3..32", n_bad == 0, f"{n_bad} bad")
report["gates"]["T2"] = {"checked": 30, "bad": n_bad}

# ---------------- T3 ----------------
n_chk = 0; n_bad = 0
for jk in range(3, 17):
    for tv in range(jk + 2, jk + 8):
        q = tv + 1
        delta = (raw_S(defic_profile(jk, 1, q, 3), q)
                 - raw_S(defic_profile(2, 2, q, 3), q))
        num = raw_S(defic_profile(jk, 1, q, 3), q) - 2*Phi3(tv)
        A = comb(2*tv-2, tv-2)
        rhs = Fraction(A) * Fraction(2*tv, tv-1) + 6
        n_chk += 1
        if Fraction(delta - num) != rhs:
            n_bad += 1
            print("T3 fail", jk, tv)
for jk, tv in ((13, 51226), (14, 110624), (15, 221222)):
    q = tv + 1
    delta = (raw_S(defic_profile(jk, 1, q, 3), q)
             - raw_S(defic_profile(2, 2, q, 3), q))
    num = raw_S(defic_profile(jk, 1, q, 3), q) - 2*Phi3(tv)
    A = comb(2*tv-2, tv-2)
    rhs = Fraction(A) * Fraction(2*tv, tv-1) + 6
    n_chk += 1
    if Fraction(delta - num) != rhs:
        n_bad += 1
        print("T3 big fail", jk, tv)
gate("T3 Corollary 2 vs engine: Delta - num = A*2t/(t-1) + 6 "
     "(grids jk=3..16 + 3 big points)", n_bad == 0,
     f"{n_chk} pts, {n_bad} bad")
report["gates"]["T3"] = {"checked": n_chk, "bad": n_bad}

# ---------------- T4 ----------------
n_chk = 0; n_bad = 0
for tv in range(3, 61):
    q = tv + 1
    s22 = raw_S(defic_profile(2, 2, q, 3), q)
    A = comb(2*tv-2, tv-2)
    rhs = 2*Phi3(tv) - Fraction(2*tv*A, tv-1) - 6
    n_chk += 1
    if Fraction(s22) != rhs:
        n_bad += 1
        print("T4 fail", tv)
gate("T4 Corollary 3 vs engine: S(2,2) = 2Phi(3) - 2tA/(t-1) - 6, "
     "t=3..60", n_bad == 0, f"{n_chk} pts, {n_bad} bad")
report["gates"]["T4"] = {"checked": n_chk, "bad": n_bad}

# ---------------- T5 ----------------
n_chk = 0; n_bad = 0
for j in range(1, 14):
    jk = j + 2
    P, _ = derive_PQ(jk, "num")
    pe = P.as_expr()
    t0 = TSTAR[j]
    lo = pe.subs(t, t0 - 1)
    hi = pe.subs(t, t0)
    rn = max(sp.re(r) for r in P.nroots(n=50) if abs(sp.im(r)) < 1e-30)
    ok = (lo < 0 and hi > 0 and int(sp.ceiling(rn)) == t0)
    n_chk += 3
    if not ok:
        n_bad += 1
        print("T5 num fail", j, lo, hi, rn, t0)
for jk in range(4, 16):
    P, _ = derive_PQ(jk, "cross")
    pe = P.as_expr()
    tc = TC[jk]
    lo = pe.subs(t, tc - 1)
    hi = pe.subs(t, tc)
    rc = max(sp.re(r) for r in P.nroots(n=50) if abs(sp.im(r)) < 1e-30)
    ok = (lo < 0 and hi > 0 and int(sp.ceiling(rc)) == tc)
    n_chk += 3
    if not ok:
        n_bad += 1
        print("T5 cross fail", jk, lo, hi, rc, tc)
gate("T5 (R1) ceiling-of-root at published thresholds: num j=1..13, "
     "cross jk=4..15 (exact sign change + high-precision ceil)",
     n_bad == 0, f"{n_chk} checks, {n_bad} bad")
report["gates"]["T5"] = {"checked": n_chk, "bad": n_bad}

# ---------------- T6 ----------------
n_chk = 0; n_bad = 0
eps_table = {}
prev = None
mono_ok = True
for jk in range(4, 16):
    j = jk - 2
    Pn, _ = derive_PQ(jk, "num")
    Pc, _ = derive_PQ(jk, "cross")
    rn = max(sp.re(r) for r in Pn.nroots(n=50) if abs(sp.im(r)) < 1e-30)
    rc = max(sp.re(r) for r in Pc.nroots(n=50) if abs(sp.im(r)) < 1e-30)
    eps = float(rn - rc - 2**(jk-1))
    eps_table[jk] = round(eps, 6)
    ok = (0 < eps < 1)
    if prev is not None and eps >= prev:
        mono_ok = False
    prev = eps
    n_chk += 1
    if not ok:
        n_bad += 1
        print("T6 eps fail", jk, eps)
    if TSTAR[j] - TC[jk] != 2**(jk-1):
        n_bad += 1
        print("T6 offset fail", jk)
    n_chk += 1
report["root_offset_eps"] = eps_table
report["eps_monotone_decreasing_jk4_15"] = mono_ok
gate("T6 (R2) eps = r_n - r_c - 2^(jk-1) in (0,1), jk=4..15; published "
     "t* - tc = 2^(jk-1) regression", n_bad == 0,
     f"{n_chk} checks, {n_bad} bad, eps monotone: {mono_ok}")
report["gates"]["T6"] = {"checked": n_chk, "bad": n_bad}

# ---------------- T7 ----------------
n_bad = 0
for j, tab in NUM_P_PUB.items():
    jk = j + 2
    pf = sp.Poly(product_form(jk, "num"), t)
    if [int(c) for c in pf.all_coeffs()] != tab:
        n_bad += 1
        print("T7 num fail", j)
for jk, tab in CROSS_P_PUB.items():
    pf = sp.Poly(product_form(jk, "cross"), t)
    if [int(c) for c in pf.all_coeffs()] != tab:
        n_bad += 1
        print("T7 cross fail", jk)
gate("T7 regression: product form reproduces published NUM_P[11..13] "
     "and CROSS_P[13..15] tables", n_bad == 0, f"{n_bad} bad")
report["gates"]["T7"] = {"checked": 6, "bad": n_bad}

# ---------------- T8 ----------------
n_bad = 0
for jk in range(3, 17):
    Pn, Qn = derive_PQ(jk, "num")
    Pc, Qc = derive_PQ(jk, "cross")
    # Corollary 2's algebraic content (A cancels):
    # (P^cross - P^num)/Q = 2t/(t-1)
    expr = sp.cancel((Pc.as_expr() - Pn.as_expr())/Qc.as_expr()
                     - 2*t/(t-1))
    if expr != 0:
        n_bad += 1
        print("T8 fail", jk)
gate("T8 symbolic Corollary 2 (cancel == 0), jk=3..16", n_bad == 0,
     f"{n_bad} bad")
report["gates"]["T8"] = {"checked": 14, "bad": n_bad}

report["all_pass"] = len(fails) == 0
out = os.path.join(OUT_DIR, "pjk_numerator_verification.json")
with open(out, "w") as f:
    json.dump(report, f, indent=1, default=str)
print()
if fails:
    print(f"{len(fails)} GATE FAILURES")
    sys.exit(1)
print("ALL GATES PASS")
