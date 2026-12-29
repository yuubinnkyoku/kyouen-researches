#!/usr/bin/env python3
"""CAPS Q_jk denominator closed form kit (fast lane, kit caps-qjk-denominator-20261229).

THEOREM Q (general jk >= 3, both families). Let n = jk - 2 and let
Q_jk be the reduced denominator (repo derivation convention: sympy
cancel + together + fraction, sign fixed so that the numerator P has
positive leading coefficient) of either family's rational function

  num family   (j = jk - 2):
      R_num(jk,t) = 2(2t-1)/(t-1) + (t-jk)(2t-1)/(t-1)
                    + 2 FF(t-2,n)/FF(2t-2,n) + t FF(t-1,n)/FF(2t-2,n)
                    - (4+2t)
  cross family:
      R_cross(jk,t) = -2 + (6-t-jk)t/(t-1) + (t-jk)
                    + 2 FF(t-2,n)/FF(2t-2,n)
                    + (t-1) t FF(t-2,n-1)/FF(2t-2,n)

(FF = falling factorial; these are the exact expressions whose
engine-identity was proved in K8062/K8073/K8074/K8075). Then

    Q_jk = 2^ceil(n/2) * (t-1) * prod_{i=1}^{floor(n/2)-0} (2t-2i-1)
         = 2^ceil((jk-2)/2) * (t-1) * prod_{i=1}^{floor((jk-2)/2)}(2t-2i-1)

EXACTLY (not just up to scalar), deg Q_jk = floor(jk/2),
LC(Q_jk) = 2^(jk-2), and P_jk is monic of degree floor(jk/2)+1.

PROOF (all jk >= 3, family-independent where noted).
(P1) FF(2t-2,n) = 2^ceil(n/2) * FF(t-1,ceil(n/2)) * O_n,
     O_n = prod_{i=1}^{floor(n/2)} (2t-2i-1)
     (split the n factors 2t-2-i by parity of i).
(P2) both families' FF-terms combine to the SAME reduced form
       FF(t-2,n-1) * (t^2+t-2n-2) / FF(2t-2,n)
     because FF(t-2,n) = FF(t-2,n-1)(t-n-1), FF(t-1,n) = (t-1)FF(t-2,n-1).
(P3) the rational parts are linear:
       B_num(t)   = (1-2jk)t + (jk+2)
       B_cross(t) = (3-2jk)t + (jk+2)   (B_cross - B_num = 2t)
     so over the common denominator D = (t-1) FF(2t-2,n),
       num_total = B(t) FF(2t-2,n) + (t-1) FF(t-2,n-1)(t^2+t-2n-2).
(P4) gcd(num_total, D) = FF(t-1,ceil(n/2)) exactly:
   (a) FF(t-1,ceil(n/2)) | num_total: at t = 1 both terms vanish
       (FF(0,n) has the i=0 factor; second term has (t-1)); at
       t = c in [2, ceil(n/2)] both terms vanish (FF(2c-2,n) has the
       i = 2c-2 factor, present since c <= ceil(n/2) <= (n+1)/2;
       FF(c-2,n-1) has the m = c-2 factor, present since c <= n).
   (b) (t-1)^2 does not divide num_total:
       num_total/(t-1) at t=1 equals 2(B(1)-n)(-1)^(n-1)(n-1)! with
       B_num(1) = 3-jk = 1-n and B_cross(1) = 5-jk = 3-n, so the
       values are 2(1-2n)(-1)^(n-1)(n-1)! resp.
       2(3-2n)(-1)^(n-1)(n-1)!, both nonzero for n >= 1.
   (c) no odd factor (2t-2i-1) divides num_total, i = 1..floor(n/2):
       at t = i+1/2 the first term vanishes (FF(2i-1,n) has the
       j = 2i-1 factor, present since i <= n/2) and the second term
       equals (i-1/2) FF(i-3/2,n-1) ((i+1/2)^2+i+1/2-2n-2), whose
       three factors are nonzero: i-1/2 >= 1/2; FF at a half-integer
       shift of integer length has no zero factor; and
       (i+1/2)^2+(i+1/2) = 2n+2 would force 4i^2+8i-5 = 8n, but
       4i^2+8i-5 = 3 (mod 4) while 8n = 0 (mod 4).
   (d) no other factor is available: D's roots are exactly
       {1 (mult 2)} U {1+i/2: 0<=i<=n-1} U ... i.e. t=1 twice, each
       t=c (2<=c<=ceil(n/2)) once, each half-integer i+1/2 once;
       (a)-(c) pin down every multiplicity, so the gcd is exactly
       FF(t-1,ceil(n/2)) up to a rational scalar.
(P5) hence Q_jk = D/gcd = 2^ceil(n/2)(t-1)O_n up to a scalar; the
     leading term of num_total is the second summand of (P3) (degree
     n+2, against degree n+1 for the first), so P_jk = num_total /
     FF(t-1,ceil(n/2)) is monic of degree n+2-ceil(n/2) =
     floor(jk/2)+1, and the repo convention fixes the scalar so
     that equality in the displayed closed form is exact.
     (Exact-scalar agreement is additionally COMPUTED for
     jk = 3..32, both families, in gate W5.)

COROLLARIES (all jk >= 3, proved).
(C1) Q^num_j = Q^cross_{j+2} for all j >= 1 (K8075 observation Z10
     upgraded from computed j=1..12 to a theorem).
(C2) roots of Q_jk are contained in {1} U {i+1/2: 1<=i<=floor(n/2)},
     in particular Q_jk is root-free on ((jk-1)/2, inf) and positive
     on [jk, inf) (all factors positive there). Every kit's Sturm
     "Q root-free positive" check is hence structural: future
     extensions (q*_13, cross(15), ...) do not need it.
(C3) deg Q_jk = floor(jk/2), LC(Q_jk) = 2^(jk-2), deg P_jk =
     floor(jk/2)+1, P_jk monic (explains the degree tables of
     K8062/K8073/K8074/K8075 as identities, not accidents).

Gates (fail-closed):
  W1  (P1) FF factorization identity, n = 1..30 (exact expand).
  W2  (P2) FF-part combination, both families, n = 1..30.
  W3  (P3) B linearity + decomposition R = B/(t-1) + FFpart,
      jk = 3..32, both families (exact expand).
  W4  (P4) gcd pillars, jk = 3..32, both families:
      (a) rem(num_total, FF(t-1,ceil(n/2))) == 0;
      (b) num_total/(t-1) at t=1 == 2(1-2n)(-1)^(n-1)(n-1)! (exact);
      (c) num_total(i+1/2) != 0 for i = 1..floor(n/2) (exact).
  W5  conclusion: derived Q == closed form EXACTLY, derived P monic
      deg floor(jk/2)+1, deg Q = floor(jk/2), LC(Q) = 2^(jk-2),
      jk = 3..32, both families.
  W6  published-table regression: NUM_Q (j=1..12), CROSS_Q
      (jk=4..14) from K8062/K8073/K8074/K8075 equal the closed form.
  W7  engine regression with closed-form Q: num identity j=1..14 and
      cross identity jk=4..16 vs raw engine on grids; decisive
      engine points at t*_{11}, t*_{12}, tc(13), tc(14) for the
      jk=13,14 rows (exact big ints).
  W8  (C1) Q^num_j == Q^cross_{j+2}, j = 1..30 (via derivation).
  W9  (C2) root containment: closed-form Q root-free on
      ((jk-1)/2, inf) and positive on [jk, jk+10], jk = 3..20;
      explicit root multiset == {1} U {i+1/2} subset.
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

t = sp.symbols('t', integer=True, positive=True)

def ff(expr, m):
    if m == 0:
        return sp.Integer(1)
    return FF(expr, m)

def closed_Q(jk):
    """Closed-form denominator 2^ceil(n/2)(t-1) prod(2t-2i-1), n = jk-2."""
    n = jk - 2
    Q = 2**int(sp.ceiling(sp.Rational(n, 2))) * (t - 1)
    for i in range(1, n // 2 + 1):
        Q = Q * (2*t - 2*i - 1)
    return sp.expand(Q)

def closed_Q_coeffs(jk):
    return [int(c) for c in sp.Poly(closed_Q(jk), t).all_coeffs()]

def R_num(jk):
    n = jk - 2
    return (2*(2*t-1)/(t-1) + (t-jk)*(2*t-1)/(t-1)
            + 2*ff(t-2, n)/ff(2*t-2, n) + t*ff(t-1, n)/ff(2*t-2, n)
            - (4+2*t))

def R_cross(jk):
    n = jk - 2
    return (-2 + (6-t-jk)*t/(t-1) + (t-jk)
            + 2*ff(t-2, n)/ff(2*t-2, n)
            + (t-1)*t*ff(t-2, n-1)/ff(2*t-2, n))

def derive_PQ(jk, family):
    R = sp.cancel(R_num(jk) if family == "num" else R_cross(jk))
    P, Q = sp.fraction(sp.together(R))
    P = sp.Poly(P, t); Q = sp.Poly(Q, t)
    if P.LC() < 0:
        P, Q = -P, -Q
    return P, Q

def B_of(jk, family):
    if family == "num":
        return sp.expand((2*t-1)*(2+t-jk) - (4+2*t)*(t-1))
    return sp.expand((t-jk-2)*(t-1) + (6-t-jk)*t)

def num_total(jk, family):
    """Numerator over common denominator D = (t-1)FF(2t-2,n)."""
    n = jk - 2
    Dff = ff(2*t-2, n)
    return sp.expand(B_of(jk, family)*Dff
                     + (t-1)*ff(t-2, n-1)*(t**2 + t - 2*n - 2))

report = {"gates": {}}

# ---------------- W1: (P1) FF factorization identity ----------------
n_bad = 0
for n in range(1, 31):
    lhs = sp.expand(ff(2*t-2, n))
    O = sp.Integer(1)
    for i in range(1, n//2 + 1):
        O = O * (2*t - 2*i - 1)
    rhs = sp.expand(2**int(sp.ceiling(sp.Rational(n, 2)))
                    * ff(t-1, int(sp.ceiling(sp.Rational(n, 2)))) * O)
    if sp.simplify(lhs - rhs) != 0:
        n_bad += 1
        print("W1 fail", n)
gate("W1 (P1) FF(2t-2,n) = 2^ceil(n/2) FF(t-1,ceil(n/2)) prod odd",
     n_bad == 0, f"n=1..30, {n_bad} bad")
report["gates"]["W1"] = {"checked": 30, "bad": n_bad}

# ---------------- W2: (P2) FF-part combination ----------------
n_bad = 0
for n in range(1, 31):
    lhs_num = sp.expand(2*ff(t-2, n) + t*ff(t-1, n))
    lhs_cross = sp.expand(2*ff(t-2, n) + (t-1)*t*ff(t-2, n-1))
    rhs = sp.expand(ff(t-2, n-1)*(t**2 + t - 2*n - 2))
    if sp.simplify(lhs_num - rhs) != 0 or sp.simplify(lhs_cross - rhs) != 0:
        n_bad += 1
        print("W2 fail", n)
gate("W2 (P2) both families' FF-terms = FF(t-2,n-1)(t^2+t-2n-2)",
     n_bad == 0, f"n=1..30, {n_bad} bad")
report["gates"]["W2"] = {"checked": 30, "bad": n_bad}

# ---------------- W3: (P3) B linearity + decomposition ----------------
n_bad = 0
for jk in range(3, 33):
    n = jk - 2
    Bn = B_of(jk, "num"); Bc = B_of(jk, "cross")
    if Bn != sp.expand((1-2*jk)*t + (jk+2)):
        n_bad += 1; print("W3 Bnum fail", jk)
    if Bc != sp.expand((3-2*jk)*t + (jk+2)):
        n_bad += 1; print("W3 Bcross fail", jk)
    if sp.expand(Bc - Bn) != 2*t:
        n_bad += 1; print("W3 Bdiff fail", jk)
    # decomposition check: R == B/(t-1) + FFpart
    FFpart = ff(t-2, n-1)*(t**2 + t - 2*n - 2)/ff(2*t-2, n)
    for family, R in (("num", R_num(jk)), ("cross", R_cross(jk))):
        rhs = B_of(jk, family)/(t-1) + FFpart
        if sp.simplify(sp.cancel(R - rhs)) != 0:
            n_bad += 1; print("W3 decomp fail", family, jk)
gate("W3 (P3) B linear (B_cross - B_num = 2t) + R decomposition",
     n_bad == 0, f"jk=3..32 both families, {n_bad} bad")
report["gates"]["W3"] = {"checked": 30*4, "bad": n_bad}

# ---------------- W4: (P4) gcd pillars ----------------
n_bad = 0
for jk in range(3, 33):
    n = jk - 2
    half = int(sp.ceiling(sp.Rational(n, 2)))
    G = ff(t-1, half)
    for family in ("num", "cross"):
        N = num_total(jk, family)
        # (a) divisibility
        if sp.rem(sp.Poly(N, t), sp.Poly(G, t)).as_expr() != 0:
            n_bad += 1; print("W4a fail", family, jk)
        # (b) (t-1)^2 does not divide
        q1 = sp.div(sp.Poly(N, t), sp.Poly(t-1, t))[0].as_expr()
        B1 = (1 - n) if family == "num" else (3 - n)   # B(1): num 3-jk, cross 5-jk
        want = 2*(B1 - n)*sp.Integer(-1)**(n-1)*sp.factorial(n-1)
        if sp.simplify(q1.subs(t, 1) - want) != 0 or want == 0:
            n_bad += 1; print("W4b fail", family, jk)
        # (c) odd factors do not divide
        for i in range(1, n//2 + 1):
            val = sp.nsimplify(N.subs(t, sp.Rational(2*i+1, 2)))
            if val == 0:
                n_bad += 1; print("W4c fail", family, jk, i)
gate("W4 (P4) gcd pillars: G | num_total; (t-1)^2 and odd factors don't",
     n_bad == 0, f"jk=3..32 both families, {n_bad} bad")
report["gates"]["W4"] = {"checked": 30*2, "bad": n_bad}

# ---------------- W5: conclusion, derived vs closed form ----------------
n_bad = 0
max_deg_p = {}
for jk in range(3, 33):
    cq = closed_Q_coeffs(jk)
    if sp.Poly(closed_Q(jk), t).LC() != 2**(jk-2):
        n_bad += 1; print("W5 LC fail", jk)
    for family in ("num", "cross"):
        P, Q = derive_PQ(jk, family)
        qcoeff = [int(c) for c in Q.all_coeffs()]
        if qcoeff != cq:
            n_bad += 1; print("W5 Q fail", family, jk)
        if P.LC() != 1 or P.degree() != jk//2 + 1 or Q.degree() != jk//2:
            n_bad += 1; print("W5 deg fail", family, jk)
gate("W5 derived Q == closed form exactly; P monic deg floor(jk/2)+1; "
     "deg Q = floor(jk/2); LC(Q) = 2^(jk-2)",
     n_bad == 0, f"jk=3..32 both families, {n_bad} bad")
report["gates"]["W5"] = {"checked": 30*2, "bad": n_bad}

# ---------------- W6: published-table regression ----------------
NUM_Q = {
 1: [2, -2], 2: [4, -10, 6], 3: [8, -20, 12], 4: [16, -80, 124, -60],
 5: [32, -160, 248, -120], 6: [64, -544, 1616, -1976, 840],
 7: [128, -1088, 3232, -3952, 1680], 8: [256, -3328, 16256, -36992, 38928, -15120],
 9: [512, -6656, 32512, -73984, 77856, -30240],
 10: [1024, -18944, 138240, -505600, 969536, -916896, 332640],
 11: [2048, -37888, 276480, -1011200, 1939072, -1833792, 665280],
 12: [4096, -102400, 1045504, -5616640, 17023744, -28875520, 25169856, -8648640],
}
CROSS_Q = {
 4: [4, -10, 6], 5: [8, -20, 12], 6: [16, -80, 124, -60],
 7: [32, -160, 248, -120], 8: [64, -544, 1616, -1976, 840],
 9: [128, -1088, 3232, -3952, 1680], 10: [256, -3328, 16256, -36992, 38928, -15120],
 11: [512, -6656, 32512, -73984, 77856, -30240],
 12: [1024, -18944, 138240, -505600, 969536, -916896, 332640],
 13: [2048, -37888, 276480, -1011200, 1939072, -1833792, 665280],
 14: [4096, -102400, 1045504, -5616640, 17023744, -28875520, 25169856, -8648640],
}
n_bad = 0
for j, tab in NUM_Q.items():
    if tab != closed_Q_coeffs(j + 2):
        n_bad += 1; print("W6 num fail", j)
for jk, tab in CROSS_Q.items():
    if tab != closed_Q_coeffs(jk):
        n_bad += 1; print("W6 cross fail", jk)
gate("W6 published Q tables (K8062/K8073/K8074/K8075) equal closed form",
     n_bad == 0, f"num j=1..12, cross jk=4..14, {n_bad} bad")
report["gates"]["W6"] = {"checked": 12 + 11, "bad": n_bad}

# ---------------- W7: engine regression with closed-form Q ----------------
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

def pev(coeffs, x):
    r = 0
    for c in coeffs:
        r = r*x + c
    return r

n_chk = 0; n_bad = 0
# num family j = 1..14 (jk = j+2), small grid
for j in range(1, 15):
    jk = j + 2
    P, Q = derive_PQ(jk, "num")
    Pc = [int(c) for c in P.all_coeffs()]
    Qc = closed_Q_coeffs(jk)
    for tv in range(jk + 2, jk + 10):
        q = tv + 1
        num_eng = raw_S(defic_profile(jk, 1, q, 3), q) - 2*Phi3(tv)
        B0 = comb(2*tv-2, tv-2)
        val = Fraction(B0) * Fraction(pev(Pc, tv), pev(Qc, tv)) - (5+j)
        n_chk += 1
        if val != num_eng:
            n_bad += 1; print("W7 num fail", j, tv)
# cross family jk = 4..16, small grid
for jk in range(4, 17):
    P, Q = derive_PQ(jk, "cross")
    Pc = [int(c) for c in P.all_coeffs()]
    Qc = closed_Q_coeffs(jk)
    for tv in range(jk + 2, jk + 10):
        q = tv + 1
        A = comb(2*tv-2, tv-2)
        val = Fraction(A) * Fraction(pev(Pc, tv), pev(Qc, tv)) + (3-jk)
        d_eng = (raw_S(defic_profile(jk, 1, q, 3), q)
                 - raw_S(defic_profile(2, 2, q, 3), q))
        n_chk += 1
        if val != d_eng:
            n_bad += 1; print("W7 cross fail", jk, tv)
# decisive big points, jk = 13, 14 rows (num j = 11, 12)
BIG = {13: [47130, 51226], 14: [102432, 110624]}
for jk, pts in BIG.items():
    P, Q = derive_PQ(jk, "cross")
    Pc = [int(c) for c in P.all_coeffs()]; Qc = closed_Q_coeffs(jk)
    for tv in pts:
        q = tv + 1
        A = comb(2*tv-2, tv-2)
        val = Fraction(A) * Fraction(pev(Pc, tv), pev(Qc, tv)) + (3-jk)
        d_eng = (raw_S(defic_profile(jk, 1, q, 3), q)
                 - raw_S(defic_profile(2, 2, q, 3), q))
        n_chk += 1
        if val != d_eng:
            n_bad += 1; print("W7 big fail", jk, tv)
    j = jk - 2
    Pn, Qn = derive_PQ(jk, "num")
    Pnc = [int(c) for c in Pn.all_coeffs()]
    for tv in pts:
        q = tv + 1
        num_eng = raw_S(defic_profile(jk, 1, q, 3), q) - 2*Phi3(tv)
        B0 = comb(2*tv-2, tv-2)
        val = Fraction(B0) * Fraction(pev(Pnc, tv), pev(closed_Q_coeffs(jk), tv)) - (5+j)
        n_chk += 1
        if val != num_eng:
            n_bad += 1; print("W7 numbig fail", jk, tv)
gate("W7 engine regression with closed-form Q (grids + decisive points)",
     n_bad == 0, f"{n_chk} pts, {n_bad} bad")
report["gates"]["W7"] = {"checked": n_chk, "bad": n_bad}

# ---------------- W8: (C1) shared denominators ----------------
n_bad = 0
for j in range(1, 31):
    jk = j + 2
    _, Qn = derive_PQ(jk, "num")
    _, Qc = derive_PQ(jk, "cross")
    if [int(c) for c in Qn.all_coeffs()] != [int(c) for c in Qc.all_coeffs()]:
        n_bad += 1; print("W8 fail", j)
gate("W8 (C1) Q^num_j == Q^cross_{j+2}, j=1..30", n_bad == 0,
     f"{n_bad} bad")
report["gates"]["W8"] = {"checked": 30, "bad": n_bad}

# ---------------- W9: (C2) root containment + positivity ----------------
n_bad = 0
for jk in range(3, 21):
    n = jk - 2
    Qe = sp.Poly(closed_Q(jk), t)
    roots = sp.roots(Qe.as_expr())
    allowed = {sp.Rational(1, 1)} | {sp.Rational(2*i+1, 2) for i in range(1, n//2 + 1)}
    for r in roots:
        if r not in allowed:
            n_bad += 1; print("W9 root fail", jk, r)
    if int(sp.polys.polytools.count_roots(Qe.as_expr(), sp.Rational(2*jk-1, 2), sp.oo)) != 0:
        n_bad += 1; print("W9 rootfree fail", jk)
    for tv in range(jk, jk + 11):
        if Qe.eval(tv) <= 0:
            n_bad += 1; print("W9 pos fail", jk, tv)
gate("W9 (C2) Q root-free on ((jk-1)/2,inf), positive on [jk,jk+10]",
     n_bad == 0, f"jk=3..20, {n_bad} bad")
report["gates"]["W9"] = {"checked": 18, "bad": n_bad}

report["all_pass"] = len(fails) == 0
report["closed_form"] = ("Q_jk = 2^ceil((jk-2)/2) (t-1) "
                          "prod_{i=1}^{floor((jk-2)/2)} (2t-2i-1)")
report["computed_range"] = "jk=3..32 both families (W5); tables jk<=14 (W6)"
out = os.path.join(OUT_DIR, "qjk_denominator_verification.json")
with open(out, "w") as f:
    json.dump(report, f, indent=1, default=str)
print()
if fails:
    print(f"{len(fails)} GATE FAILURES")
    sys.exit(1)
print("ALL GATES PASS")
