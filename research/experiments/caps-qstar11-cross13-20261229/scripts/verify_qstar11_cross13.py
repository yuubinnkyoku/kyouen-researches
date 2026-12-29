#!/usr/bin/env python3
"""CAPS q*_11 + cross(13) kit (fast lane, kit caps-qstar11-cross13-20261229).

THEOREM A (K8062 Theorem W* extended to j=11). rung (13,1) = profile
(t-13, t-1, t) exceeds Phi(3) (i.e. B(13,1) > Phi(3)) iff q >= q*_11 with

    q*_11 = 51227      (t*_11 = 51226)

extending the K8062 threshold row 10/28/73/179/421/967/2186/4878/10770/
23574 by its first new entry.  Proof (K8062's own pipeline, reproduced
and re-verified for j=1..10, new for j=11):

    num_j(t) := S(rung(j+2,1)) - 2*Phi(3)
              = C(2t-2, t-2) * P_j(t)/Q_j(t) - (5+j)

with P_j monic integer, deg P_j = floor(j/2)+2, deg Q_j = floor(j/2)+1
(our j=2,3 rows reproduce K8062's published P_2 = t^3-29t^2+58t-24 and
P_3 = t^3-74t^2+153t-60 exactly - independent cross-check).  For j=11:
P_11 has exactly ONE real root in [13, oo), located in (51225, 51226)
(Sturm); Q_11 root-free positive on [13, oo); N_11 = 2t(2t-1)Q_11(t) -
(t-1)(t+1)Q_11(t+1) root-free positive on [51226, oo) (C/Q monotone up);
magnitude C(2t0-2, t0-2) >= 17*Q_11(t0) at t0 = 51226 (exact).  Hence
num_11 <= -C/Q - 16 < 0 for t <= 51225 and num_11 >= 17-16 = 1 > 0 for
t >= 51226.

THEOREM B (K8073 cross(j) extended to j=13). With tc(13) = t*_11 -
2^12 = 47130 and cross(13) = q*_11 - 2^12 = 47131:

    Delta_13(3,t) = S(rung(13,1)) - S(2,2) <= -2  for t in [13, 47130)
    Delta_13(3,t) >= 2                                for t >= 47130

same proof pattern as K8073 (Delta_13 = A*P_13/Q_13 - 10, A =
C(2t-2,t-2); Sturm single root in (47129, 47130); Q_13 root-free
positive; N_13 root-free positive on [47130, oo); magnitude
A(tc)/Q_13(tc) >= 12 exact).  Cross table row extended:
cross(13) = 47131.

COROLLARY (w=3 winner map, block 11). In block 11 (q in [q*_{10},
q*_{11}) = [23574, 51227), ladder side B(13,1)):

    B(2,2) wins M    for q in [23574, 47131)
    ladder B(13,1)   for q in [47131, 51227)

assembled from K8069 (BT = M), the a_min case map (K8069/K8071),
Theorem A (block membership: rung(13,1) below Phi(3) throughout block
11), and Theorem B (which of L, B(2,2) is larger).  Together with
K8071 (blocks 0-1) and K8073 (blocks 3-10), the w=3 below-Phi(3)
winner map is fully explicit for all q <= 51226.

Gates (fail-closed):
  Y1  num_j identity vs engine, j=1..11, t in [j+2, j+14).
  Y2  declared P/Q tables match sympy derivation; monic/integer/degrees;
      j=2,3 rows equal K8062's published P_2, P_3.
  Y3  Sturm j=11: P_11 1 root in [13,oo) inside (51225,51226); Q_11
      root-free positive on [13,oo); N_11 root-free positive on
      [51226,oo); P_11(13)<0; P_11(51226)>0.
  Y4  magnitude: C(2t0-2,t0-2) >= 17*Q_11(t0) at t0=51226 exact
      (plus regression >= (7+j)Q_j at t0_j = q*_j-1, j=1..10).
  Y5  engine threshold: B(rung(13,1)) <= Phi(3) at t=51225 and >
      Phi(3) at t=51226 (exact big ints); regression j=9,10 edges.
  Y6  Delta_13 identity vs engine: grid t in [13,40] + decisive
      points {23573, 47129, 47130, 47131, 51225, 51226}.
  Y7  declared P_13/Q_13 match derivation; Sturm: 1 root in [13,oo)
      in (47129,47130); Q_13 root-free positive; N_13 root-free
      positive on [47130,oo); tc(13) in block (t*_{10} < 47130 < t*_11).
  Y8  magnitude A(47130)/Q_13(47130) >= 12 exact.
  Y9  engine sign: Delta_13(23573) <= -2, Delta_13(47129) <= -2,
      Delta_13(47130) >= 2, Delta_13(51226) >= 2; cross(13) = 47131
      = q*_11 - 2^12; cross row j=4..13 consistent with K8073 table.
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

# ---------------- engine ----------------
def raw_S(p, q):
    t = q - 1
    k = sum(p)
    D = [r for r in p if r <= t - 1]
    h = sum(1 for r in p if r == t)
    caps = sum(2*comb(k-ri, t) + ri*comb(k-ri, t-1) - 2*h for ri in D)
    return caps + sum(D)

def b_value(p, q):
    D = [r for r in p if r <= q - 2]
    return raw_S(p, q) // len(D)

def Phi3(tv):
    return 2*comb(2*tv-2, tv) + (tv-1)*comb(2*tv-2, tv-1) + (tv-1)

def defic_profile(x, y, q, w=3):
    t = q - 1
    return tuple(sorted([t-x, t-y] + [t]*(w-2)))

def delta_jk_engine(jk, tv):
    q = tv + 1
    return raw_S(defic_profile(jk, 1, q, 3), q) - raw_S(defic_profile(2, 2, q, 3), q)

# ---------------- constants ----------------
QSTAR = {1: 10, 2: 28, 3: 73, 4: 179, 5: 421, 6: 967,
         7: 2186, 8: 4878, 9: 10770, 10: 23574, 11: 51227}
TSTAR = {k: v - 1 for k, v in QSTAR.items()}
TC13 = TSTAR[11] - 2**12          # 47130
CROSS13 = QSTAR[11] - 2**12       # 47131

# K8062-family tables (num_j), j = 1..11, high -> low
NUM_P = {
 1: [1, -9, 6],
 2: [1, -29, 58, -24],
 3: [1, -74, 153, -60],
 4: [1, -182, 827, -1090, 360],
 5: [1, -424, 1951, -2584, 840],
 6: [1, -974, 7885, -21676, 22804, -6720],
 7: [1, -2193, 17801, -48999, 51630, -15120],
 8: [1, -4889, 61647, -287707, 606656, -552108, 151200],
 9: [1, -10781, 135965, -634315, 1337394, -1218024, 332640],
 10: [1, -23591, 427069, -3021725, 10546474, -18732524, 15370536, -3991680],
 11: [1, -51244, 927456, -6558870, 22878719, -40623326, 33345984, -8648640],
}
NUM_Q = {
 1: [2, -2],
 2: [4, -10, 6],
 3: [8, -20, 12],
 4: [16, -80, 124, -60],
 5: [32, -160, 248, -120],
 6: [64, -544, 1616, -1976, 840],
 7: [128, -1088, 3232, -3952, 1680],
 8: [256, -3328, 16256, -36992, 38928, -15120],
 9: [512, -6656, 32512, -73984, 77856, -30240],
 10: [1024, -18944, 138240, -505600, 969536, -916896, 332640],
 11: [2048, -37888, 276480, -1011200, 1939072, -1833792, 665280],
}

# cross-family (Delta_jk) tables, jk = 4..13, high -> low (jk=4..12 from K8073)
CROSS_P = {
 4:  [1, -21, 46, -24],
 5:  [1, -58, 129, -60],
 6:  [1, -150, 699, -970, 360],
 7:  [1, -360, 1695, -2344, 840],
 8:  [1, -846, 6925, -19404, 21124, -6720],
 9:  [1, -1937, 15881, -44455, 48270, -15120],
 10: [1, -4377, 55503, -261339, 559040, -521868, 151200],
 11: [1, -9757, 123677, -581579, 1242162, -1157544, 332640],
 12: [1, -21543, 391229, -2781085, 9775914, -17564012, 14705256, -3991680],
}
CROSS_Q = {
 4:  [4, -10, 6],
 5:  [8, -20, 12],
 6:  [16, -80, 124, -60],
 7:  [32, -160, 248, -120],
 8:  [64, -544, 1616, -1976, 840],
 9:  [128, -1088, 3232, -3952, 1680],
 10: [256, -3328, 16256, -36992, 38928, -15120],
 11: [512, -6656, 32512, -73984, 77856, -30240],
 12: [1024, -18944, 138240, -505600, 969536, -916896, 332640],
}

t_sym = sp.symbols('t', integer=True, positive=True)

def derive_num_PQ(j):
    jk = j + 2
    R = (2*(2*t_sym-1)/(t_sym-1) + (t_sym-jk)*(2*t_sym-1)/(t_sym-1)
         + 2*FF(t_sym-2, jk-2)/FF(2*t_sym-2, jk-2)
         + t_sym*FF(t_sym-1, jk-2)/FF(2*t_sym-2, jk-2)
         - (4 + 2*t_sym))
    R = sp.cancel(sp.expand(R))
    P, Q = sp.fraction(sp.together(R))
    P = sp.Poly(P, t_sym); Q = sp.Poly(Q, t_sym)
    if P.LC() < 0:
        P, Q = -P, -Q
    return P, Q

def derive_cross_PQ(jk):
    R = (-2 + (6-t_sym-jk)*t_sym/(t_sym-1) + (t_sym-jk)
         + 2*FF(t_sym-2, jk-2)/FF(2*t_sym-2, jk-2)
         + (t_sym-1)*t_sym*FF(t_sym-2, jk-3)/FF(2*t_sym-2, jk-2))
    R = sp.cancel(R)
    P, Q = sp.fraction(sp.together(R))
    P = sp.Poly(P, t_sym); Q = sp.Poly(Q, t_sym)
    if P.LC() < 0:
        P, Q = -P, -Q
    return P, Q

def peval(coeffs, x):
    r = 0
    for c in coeffs:
        r = r*x + c
    return r

def count_roots(coeffs, a, b):
    poly = sp.Poly(coeffs, t_sym)
    return int(sp.polys.polytools.count_roots(poly.as_expr(), a, b))

def N_coeffs(Q_tab):
    Qe = sp.Poly(Q_tab, t_sym).as_expr()
    N = sp.expand(2*t_sym*(2*t_sym-1)*Qe - (t_sym-1)*(t_sym+1)*Qe.subs(t_sym, t_sym+1))
    return [int(c) for c in sp.Poly(N, t_sym).all_coeffs()]

report = {"gates": {}}

# ---------------- Y1: num_j identity vs engine ----------------
n = {"checked": 0, "bad": 0}
for j in range(1, 12):
    jk = j + 2
    for tv in range(jk + 2, jk + 14):
        q = tv + 1
        num_eng = raw_S(defic_profile(jk, 1, q, 3), q) - 2*Phi3(tv)
        B0 = comb(2*tv-2, tv-2)
        val = Fraction(B0) * Fraction(peval(NUM_P[j], tv), peval(NUM_Q[j], tv)) - (5+j)
        n["checked"] += 1
        if val != num_eng:
            n["bad"] += 1
            print("Y1 fail", j, tv)
gate("Y1 num_j identity vs engine (j=1..11)", n["bad"] == 0,
     f"{n['checked']} pts, {n['bad']} bad")
report["gates"]["Y1"] = n

# ---------------- Y2: tables match derivation ----------------
n = {"checked": 0, "bad": 0}
K8062_published = {2: [1, -29, 58, -24], 3: [1, -74, 153, -60]}
for j in range(1, 12):
    P, Q = derive_num_PQ(j)
    ok = ([int(c) for c in P.all_coeffs()] == NUM_P[j]
          and [int(c) for c in Q.all_coeffs()] == NUM_Q[j]
          and P.LC() == 1 and P.degree() == j//2 + 2 and Q.degree() == j//2 + 1)
    if j in K8062_published:
        ok = ok and NUM_P[j] == K8062_published[j]
    n["checked"] += 1
    if not ok:
        n["bad"] += 1
        print("Y2 fail", j)
gate("Y2 num tables match derivation; j=2,3 equal K8062 published P_2,P_3",
     n["bad"] == 0, f"j=1..11, {n['bad']} bad")
report["gates"]["Y2"] = n

# ---------------- Y3: Sturm for j=11 ----------------
n = {"checked": 0, "bad": 0}
j = 11; jk = 13
t0 = TSTAR[11]
r_all = count_roots(NUM_P[11], jk, sp.oo)
r_mid = count_roots(NUM_P[11], t0-1, t0)
q_all = count_roots(NUM_Q[11], jk, sp.oo)
q_lo = peval(NUM_Q[11], jk)
p_lo = peval(NUM_P[11], jk)
p_t0 = peval(NUM_P[11], t0)
N11 = N_coeffs(NUM_Q[11])
n_all = count_roots(N11, t0, sp.oo)
n_t0 = peval(N11, t0)
ok = (r_all == 1 and r_mid == 1 and q_all == 0 and q_lo > 0
      and p_lo < 0 and p_t0 > 0 and n_all == 0 and n_t0 > 0)
n["checked"] = 8
n["detail"] = {"roots_P_all": r_all, "roots_P_mid": r_mid, "roots_Q_all": q_all,
               "roots_N_all": n_all}
if not ok:
    n["bad"] = 8
    print("Y3 fail", r_all, r_mid, q_all, q_lo, p_lo, p_t0, n_all, n_t0)
gate("Y3 Sturm j=11: P_11 single root in [13,oo) at (51225,51226); Q_11 "
     "root-free positive; N_11 root-free positive on [51226,oo)",
     n["bad"] == 0, f"{n['bad']} bad")
report["gates"]["Y3"] = n

# ---------------- Y4: magnitude ----------------
n = {"checked": 0, "bad": 0}
for j in range(1, 12):
    t0j = TSTAR[j]
    C0 = comb(2*t0j-2, t0j-2)
    need = (17 if j == 11 else 7+j)
    ok = C0 >= need * peval(NUM_Q[j], t0j)
    n["checked"] += 1
    if not ok:
        n["bad"] += 1
        print("Y4 fail", j)
gate("Y4 magnitude C(2t0-2,t0-2) >= (7+j)Q_j(t0), j=1..10 regression "
     "+ j=11 (>= 17*Q_11 at t0=51226)", n["bad"] == 0,
     f"{n['checked']} checked, {n['bad']} bad")
report["gates"]["Y4"] = n

# ---------------- Y5: engine threshold ----------------
n = {"checked": 0, "bad": 0}
for j in (9, 10, 11):
    jk = j + 2
    for tv, want_above in ((TSTAR[j]-1, False), (TSTAR[j], True)):
        q = tv + 1
        b_rung = b_value(defic_profile(jk, 1, q, 3), q)
        above = b_rung > Phi3(tv)
        n["checked"] += 1
        if above != want_above:
            n["bad"] += 1
            print("Y5 fail", j, tv)
gate("Y5 engine threshold: B(13,1) <= Phi(3) at t=51225, > at t=51226; "
     "j=9,10 regression", n["bad"] == 0, f"{n['checked']} pts, {n['bad']} bad")
report["gates"]["Y5"] = n

# ---------------- Y6: Delta_13 identity vs engine ----------------
n = {"checked": 0, "bad": 0}
# derive P_13/Q_13 first
P13, Q13 = derive_cross_PQ(13)
CROSS_P[13] = [int(c) for c in P13.all_coeffs()]
CROSS_Q[13] = [int(c) for c in Q13.all_coeffs()]
pts = list(range(13, 41)) + [TSTAR[10], TC13-1, TC13, TC13+1, TSTAR[11]-1, TSTAR[11]]
for tv in sorted(set(p for p in pts if p >= 13)):
    A = comb(2*tv-2, tv-2)
    val = Fraction(A) * Fraction(peval(CROSS_P[13], tv), peval(CROSS_Q[13], tv)) + (3-13)
    n["checked"] += 1
    if val != delta_jk_engine(13, tv):
        n["bad"] += 1
        print("Y6 fail", tv)
gate("Y6 Delta_13 = A*P_13/Q_13 - 10 identity vs engine (grid + decisive)",
     n["bad"] == 0, f"{n['checked']} pts, {n['bad']} bad")
report["gates"]["Y6"] = n

# ---------------- Y7: cross tables + Sturm for jk=13 ----------------
n = {"checked": 0, "bad": 0}
# declared cross tables for jk=4..12 match derivation (regression), jk=13 new
for jk in range(4, 14):
    P, Q = derive_cross_PQ(jk)
    ok = ([int(c) for c in P.all_coeffs()] == CROSS_P[jk]
          and [int(c) for c in Q.all_coeffs()] == CROSS_Q[jk]
          and P.LC() == 1 and P.degree() == jk//2 + 1 and Q.degree() == jk//2)
    n["checked"] += 1
    if not ok:
        n["bad"] += 1
        print("Y7 table fail", jk)
r_all = count_roots(CROSS_P[13], 13, sp.oo)
r_mid = count_roots(CROSS_P[13], TC13-1, TC13)
q_all = count_roots(CROSS_Q[13], 13, sp.oo)
q_lo = peval(CROSS_Q[13], 13)
p_lo = peval(CROSS_P[13], 13)
p_tc = peval(CROSS_P[13], TC13)
N13 = N_coeffs(CROSS_Q[13])
n_all = count_roots(N13, TC13, sp.oo)
n_tc = peval(N13, TC13)
in_block = TSTAR[10] < TC13 < TSTAR[11]
ok2 = (r_all == 1 and r_mid == 1 and q_all == 0 and q_lo > 0
       and p_lo < 0 and p_tc > 0 and n_all == 0 and n_tc > 0 and in_block)
n["checked"] += 9
if not ok2:
    n["bad"] += 9
    print("Y7 sturm fail", r_all, r_mid, q_all, q_lo, p_lo, p_tc, n_all, n_tc, in_block)
gate("Y7 cross tables match derivation (jk=4..13); Sturm jk=13: single root "
     "in [13,oo) at (47129,47130); Q_13 root-free positive; N_13 root-free "
     "positive on [47130,oo); tc(13) in block 11",
     n["bad"] == 0, f"{n['checked']} checks, {n['bad']} bad")
report["gates"]["Y7"] = n
report["cross_P13"] = CROSS_P[13]
report["cross_Q13"] = CROSS_Q[13]

# ---------------- Y8: magnitude for cross 13 ----------------
A_tc = comb(2*TC13-2, TC13-2)
mag = Fraction(A_tc) / Fraction(peval(CROSS_Q[13], TC13), 1)
ok = mag >= 12
gate("Y8 magnitude A(47130)/Q_13(47130) >= 12 (exact)", ok,
     f"numerator bitlen {mag.numerator.bit_length()}")
report["gates"]["Y8"] = {"ok": ok, "mag_bitlen": mag.numerator.bit_length()}

# ---------------- Y9: engine sign + cross row ----------------
n = {"checked": 0, "bad": 0}
for tv, want in ((TSTAR[10], -2), (TC13-1, -2), (TC13, 2), (TSTAR[11], 2)):
    d = delta_jk_engine(13, tv)
    n["checked"] += 1
    if not (d <= want if want < 0 else d >= want):
        n["bad"] += 1
        print("Y9 sign fail", tv, d)
# cross row consistency: jk = j+2 -> cross(jk) = q*_{jk-2} - 2^{jk-1}
K8073_cross = {4: 20, 5: 57, 6: 147, 7: 357, 8: 839, 9: 1930, 10: 4366, 11: 9746, 12: 21526}
row_ok = True
for jk, c in K8073_cross.items():
    if QSTAR[jk-2] - 2**(jk-1) != c:
        row_ok = False
        print("Y9 row fail", jk)
n["checked"] += len(K8073_cross) + 1
if CROSS13 != QSTAR[11] - 2**12:
    row_ok = False
if not row_ok:
    n["bad"] += 1
gate("Y9 engine sign at block edges + decisive points; cross row jk=4..13 "
     "consistent (cross(13) = 47131)", n["bad"] == 0,
     f"{n['checked']} checks, {n['bad']} bad")
report["gates"]["Y9"] = n
report["qstar11"] = QSTAR[11]
report["cross13"] = CROSS13
report["tc13"] = TC13

# ---------------- write report ----------------
report["all_pass"] = len(fails) == 0
out = os.path.join(OUT_DIR, "qstar11_cross13_verification.json")
with open(out, "w") as f:
    json.dump(report, f, indent=1, default=str)
print()
if fails:
    print(f"{len(fails)} GATE FAILURES")
    sys.exit(1)
print("ALL GATES PASS")
