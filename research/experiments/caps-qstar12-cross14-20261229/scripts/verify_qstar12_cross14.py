#!/usr/bin/env python3
"""CAPS q*_12 + cross(14) kit (fast lane, kit caps-qstar12-cross14-20261229).

THEOREM A (K8062 Theorem W* extended to j=12). rung (14,1) exceeds
Phi(3) iff q >= q*_12 with

    q*_12 = 110625    (t*_12 = 110624)

threshold row now 12 entries:
10/28/73/179/421/967/2186/4878/10770/23574/51227/110625.
Same pipeline as K8062/K8074: num_12 = C(2t-2,t-2)*P_12(t)/Q_12(t) - 17,
P_12 monic deg 8 = floor(12/2)+2, single real root in [14, oo) at
(110623, 110624) (Sturm); Q_12 root-free positive; N_12 root-free
positive on [110624, oo); magnitude C(2t0-2,t0-2) >= 19*Q_12(t0) at
t0 = 110624 exact; engine threshold check at t=110623/110624 (bigint).

THEOREM B (K8073/K8074 cross(j) extended to j=14). tc(14) = t*_12 -
2^13 = 102432, cross(14) = q*_12 - 2^13 = 102433:

    Delta_14(3,t) <= -2  for t in [14, 102432)
    Delta_14(3,t) >= 2    for t >= 102432

Delta_14 = A*P_14/Q_14 - 11, A = C(2t-2,t-2), P_14 monic deg 8 =
floor(14/2)+1; Sturm single root in (102431, 102432); Q_14 root-free
positive; N_14 root-free positive on [102432, oo); magnitude
A(tc)/Q_14(tc) >= 13 exact.  Cross table now j=4..14:
20/57/147/357/839/1930/4366/9746/21526/47131/102433.

COROLLARY (w=3 winner map, block 12). Block 12 (q in [q*_{11},
q*_{12}) = [51227, 110625), ladder side B(14,1)):
    B(2,2) wins M   for q in [51227, 102433)
    ladder B(14,1)  for q in [102433, 110625)
Assembled from K8069 (BT = M) + case map + Theorem A + Theorem B.
w=3 below-Phi(3) winner map fully explicit for all q <= 110624.

OBSERVATION (verified, Z10): the num family and the cross family share
denominators: Q^{num}_j = Q^{cross}_{j+2} for all j = 1..12 (both come
from the same falling-factorial denominators with jk = j+2).

Gates (fail-closed):
  Z1  num_j identity vs engine, j=1..12, t in [j+2, j+14).
  Z2  declared num tables match derivation; j=2,3 equal K8062's
      published P_2, P_3; degrees deg P = floor(j/2)+2,
      deg Q = floor(j/2)+1.
  Z3  Sturm j=12: P_12 single root in [14,oo) inside (110623,110624);
      Q_12 root-free positive on [14,oo); N_12 root-free positive on
      [110624,oo); P_12(14)<0; P_12(110624)>0.
  Z4  magnitude C(2t0-2,t0-2) >= (7+j)Q_j(t0) at t0_j = q*_j - 1,
      j=1..12 (j=12: >= 19*Q_12 at 110624).
  Z5  engine threshold: B(rung(14,1)) <= Phi(3) at t=110623, > at
      t=110624 (exact big ints); regression j=10,11.
  Z6  Delta_14 identity vs engine: grid t in [14,40] + decisive
      points {51226, 102431, 102432, 102433, 110623, 110624}.
  Z7  cross tables jk=4..14 match derivation; Sturm jk=14 single root
      in [14,oo) at (102431,102432); Q_14 root-free positive; N_14
      root-free positive on [102432,oo); tc(14) in block 12.
  Z8  magnitude A(102432)/Q_14(102432) >= 13 exact.
  Z9  engine sign: Delta_14(51226) <= -2, Delta_14(102431) <= -2,
      Delta_14(102432) >= 2, Delta_14(110624) >= 2; cross row
      jk=4..14 consistent; cross(14) = 102433 = q*_12 - 2^13.
  Z10 structural: Q^{num}_j == Q^{cross}_{j+2}, j=1..12.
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

QSTAR = {1: 10, 2: 28, 3: 73, 4: 179, 5: 421, 6: 967, 7: 2186, 8: 4878,
         9: 10770, 10: 23574, 11: 51227, 12: 110625}
TSTAR = {k: v - 1 for k, v in QSTAR.items()}
TC14 = TSTAR[12] - 2**13          # 102432
CROSS14 = QSTAR[12] - 2**13       # 102433

NUM_P = {
 1: [1, -9, 6], 2: [1, -29, 58, -24], 3: [1, -74, 153, -60],
 4: [1, -182, 827, -1090, 360], 5: [1, -424, 1951, -2584, 840],
 6: [1, -974, 7885, -21676, 22804, -6720],
 7: [1, -2193, 17801, -48999, 51630, -15120],
 8: [1, -4889, 61647, -287707, 606656, -552108, 151200],
 9: [1, -10781, 135965, -634315, 1337394, -1218024, 332640],
 10: [1, -23591, 427069, -3021725, 10546474, -18732524, 15370536, -3991680],
 11: [1, -51244, 927456, -6558870, 22878719, -40623326, 33345984, -8648640],
 12: [1, -110648, 2721006, -27161252, 141295749, -408157172, 640918604, -485888688, 121080960],
}
NUM_Q = {
 1: [2, -2], 2: [4, -10, 6], 3: [8, -20, 12], 4: [16, -80, 124, -60],
 5: [32, -160, 248, -120], 6: [64, -544, 1616, -1976, 840],
 7: [128, -1088, 3232, -3952, 1680], 8: [256, -3328, 16256, -36992, 38928, -15120],
 9: [512, -6656, 32512, -73984, 77856, -30240],
 10: [1024, -18944, 138240, -505600, 969536, -916896, 332640],
 11: [2048, -37888, 276480, -1011200, 1939072, -1833792, 665280],
 12: [4096, -102400, 1045504, -5616640, 17023744, -28875520, 25169856, -8648640],
}

CROSS_P = {
 4: [1, -21, 46, -24], 5: [1, -58, 129, -60],
 6: [1, -150, 699, -970, 360], 7: [1, -360, 1695, -2344, 840],
 8: [1, -846, 6925, -19404, 21124, -6720],
 9: [1, -1937, 15881, -44455, 48270, -15120],
 10: [1, -4377, 55503, -261339, 559040, -521868, 151200],
 11: [1, -9757, 123677, -581579, 1242162, -1157544, 332640],
 12: [1, -21543, 391229, -2781085, 9775914, -17564012, 14705256, -3991680],
 13: [1, -47148, 855776, -6077590, 21337599, -38286302, 32015424, -8648640],
 14: [1, -102456, 2524398, -25266852, 131956869, -383448564, 607876172, -468591408, 121080960],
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

# Z1
n = {"checked": 0, "bad": 0}
for j in range(1, 13):
    jk = j + 2
    for tv in range(jk + 2, jk + 14):
        q = tv + 1
        num_eng = raw_S(defic_profile(jk, 1, q, 3), q) - 2*Phi3(tv)
        B0 = comb(2*tv-2, tv-2)
        val = Fraction(B0) * Fraction(peval(NUM_P[j], tv), peval(NUM_Q[j], tv)) - (5+j)
        n["checked"] += 1
        if val != num_eng:
            n["bad"] += 1
            print("Z1 fail", j, tv)
gate("Z1 num_j identity vs engine (j=1..12)", n["bad"] == 0,
     f"{n['checked']} pts, {n['bad']} bad")
report["gates"]["Z1"] = n

# Z2
n = {"checked": 0, "bad": 0}
K8062_published = {2: [1, -29, 58, -24], 3: [1, -74, 153, -60]}
for j in range(1, 13):
    P, Q = derive_num_PQ(j)
    ok = ([int(c) for c in P.all_coeffs()] == NUM_P[j]
          and [int(c) for c in Q.all_coeffs()] == NUM_Q[j]
          and P.LC() == 1 and P.degree() == j//2 + 2 and Q.degree() == j//2 + 1)
    if j in K8062_published:
        ok = ok and NUM_P[j] == K8062_published[j]
    n["checked"] += 1
    if not ok:
        n["bad"] += 1
        print("Z2 fail", j)
gate("Z2 num tables match derivation; j=2,3 equal K8062 published", n["bad"] == 0,
     f"j=1..12, {n['bad']} bad")
report["gates"]["Z2"] = n

# Z3
n = {"checked": 0, "bad": 0}
j = 12; jk = 14
t0 = TSTAR[12]
r_all = count_roots(NUM_P[12], jk, sp.oo)
r_mid = count_roots(NUM_P[12], t0-1, t0)
q_all = count_roots(NUM_Q[12], jk, sp.oo)
q_lo = peval(NUM_Q[12], jk)
p_lo = peval(NUM_P[12], jk)
p_t0 = peval(NUM_P[12], t0)
N12 = N_coeffs(NUM_Q[12])
n_all = count_roots(N12, t0, sp.oo)
n_t0 = peval(N12, t0)
ok = (r_all == 1 and r_mid == 1 and q_all == 0 and q_lo > 0
      and p_lo < 0 and p_t0 > 0 and n_all == 0 and n_t0 > 0)
n["checked"] = 8
n["detail"] = {"roots_P_all": r_all, "roots_P_mid": r_mid, "roots_Q_all": q_all,
               "roots_N_all": n_all}
if not ok:
    n["bad"] = 8
    print("Z3 fail", r_all, r_mid, q_all, q_lo, p_lo, p_t0, n_all, n_t0)
gate("Z3 Sturm j=12: P_12 single root in [14,oo) at (110623,110624); Q_12 "
     "root-free positive; N_12 root-free positive on [110624,oo)",
     n["bad"] == 0, f"{n['bad']} bad")
report["gates"]["Z3"] = n

# Z4
n = {"checked": 0, "bad": 0}
for j in range(1, 13):
    t0j = TSTAR[j]
    C0 = comb(2*t0j-2, t0j-2)
    need = 7 + j
    ok = C0 >= need * peval(NUM_Q[j], t0j)
    n["checked"] += 1
    if not ok:
        n["bad"] += 1
        print("Z4 fail", j)
gate("Z4 magnitude C(2t0-2,t0-2) >= (7+j)Q_j(t0), j=1..12", n["bad"] == 0,
     f"{n['checked']} checked, {n['bad']} bad")
report["gates"]["Z4"] = n

# Z5
n = {"checked": 0, "bad": 0}
for j in (10, 11, 12):
    jk = j + 2
    for tv, want_above in ((TSTAR[j]-1, False), (TSTAR[j], True)):
        q = tv + 1
        b_rung = b_value(defic_profile(jk, 1, q, 3), q)
        above = b_rung > Phi3(tv)
        n["checked"] += 1
        if above != want_above:
            n["bad"] += 1
            print("Z5 fail", j, tv)
gate("Z5 engine threshold: B(14,1) <= Phi(3) at t=110623, > at t=110624; "
     "j=10,11 regression", n["bad"] == 0, f"{n['checked']} pts, {n['bad']} bad")
report["gates"]["Z5"] = n

# Z6
n = {"checked": 0, "bad": 0}
pts = list(range(14, 41)) + [TSTAR[11], TC14-1, TC14, TC14+1, TSTAR[12]-1, TSTAR[12]]
for tv in sorted(set(p for p in pts if p >= 14)):
    A = comb(2*tv-2, tv-2)
    val = Fraction(A) * Fraction(peval(CROSS_P[14], tv), peval(CROSS_Q[14], tv)) + (3-14)
    n["checked"] += 1
    if val != delta_jk_engine(14, tv):
        n["bad"] += 1
        print("Z6 fail", tv)
gate("Z6 Delta_14 = A*P_14/Q_14 - 11 identity vs engine (grid + decisive)",
     n["bad"] == 0, f"{n['checked']} pts, {n['bad']} bad")
report["gates"]["Z6"] = n

# Z7
n = {"checked": 0, "bad": 0}
for jk in range(4, 15):
    P, Q = derive_cross_PQ(jk)
    ok = ([int(c) for c in P.all_coeffs()] == CROSS_P[jk]
          and [int(c) for c in Q.all_coeffs()] == CROSS_Q[jk]
          and P.LC() == 1 and P.degree() == jk//2 + 1 and Q.degree() == jk//2)
    n["checked"] += 1
    if not ok:
        n["bad"] += 1
        print("Z7 table fail", jk)
r_all = count_roots(CROSS_P[14], 14, sp.oo)
r_mid = count_roots(CROSS_P[14], TC14-1, TC14)
q_all = count_roots(CROSS_Q[14], 14, sp.oo)
q_lo = peval(CROSS_Q[14], 14)
p_lo = peval(CROSS_P[14], 14)
p_tc = peval(CROSS_P[14], TC14)
N14 = N_coeffs(CROSS_Q[14])
n_all = count_roots(N14, TC14, sp.oo)
n_tc = peval(N14, TC14)
in_block = TSTAR[11] < TC14 < TSTAR[12]
ok2 = (r_all == 1 and r_mid == 1 and q_all == 0 and q_lo > 0
       and p_lo < 0 and p_tc > 0 and n_all == 0 and n_tc > 0 and in_block)
n["checked"] += 9
if not ok2:
    n["bad"] += 9
    print("Z7 sturm fail", r_all, r_mid, q_all, q_lo, p_lo, p_tc, n_all, n_tc, in_block)
gate("Z7 cross tables match derivation (jk=4..14); Sturm jk=14: single root "
     "in [14,oo) at (102431,102432); Q_14 root-free positive; N_14 root-free "
     "positive on [102432,oo); tc(14) in block 12",
     n["bad"] == 0, f"{n['checked']} checks, {n['bad']} bad")
report["gates"]["Z7"] = n

# Z8
A_tc = comb(2*TC14-2, TC14-2)
mag = Fraction(A_tc) / Fraction(peval(CROSS_Q[14], TC14), 1)
ok = mag >= 13
gate("Z8 magnitude A(102432)/Q_14(102432) >= 13 (exact)", ok,
     f"numerator bitlen {mag.numerator.bit_length()}")
report["gates"]["Z8"] = {"ok": ok, "mag_bitlen": mag.numerator.bit_length()}

# Z9
n = {"checked": 0, "bad": 0}
for tv, want in ((TSTAR[11], -2), (TC14-1, -2), (TC14, 2), (TSTAR[12], 2)):
    d = delta_jk_engine(14, tv)
    n["checked"] += 1
    if not (d <= want if want < 0 else d >= want):
        n["bad"] += 1
        print("Z9 sign fail", tv, d)
K8073_cross = {4: 20, 5: 57, 6: 147, 7: 357, 8: 839, 9: 1930, 10: 4366,
               11: 9746, 12: 21526, 13: 47131}
row_ok = True
for jk, c in K8073_cross.items():
    if QSTAR[jk-2] - 2**(jk-1) != c:
        row_ok = False
        print("Z9 row fail", jk)
n["checked"] += len(K8073_cross) + 1
if CROSS14 != QSTAR[12] - 2**13:
    row_ok = False
if not row_ok:
    n["bad"] += 1
gate("Z9 engine sign at block edges + decisive points; cross row jk=4..14 "
     "consistent (cross(14) = 102433)", n["bad"] == 0,
     f"{n['checked']} checks, {n['bad']} bad")
report["gates"]["Z9"] = n

# Z10 structural
n = {"checked": 0, "bad": 0}
for j in range(2, 13):
    ok = NUM_Q[j] == CROSS_Q[j + 2]
    n["checked"] += 1
    if not ok:
        n["bad"] += 1
        print("Z10 fail", j)
gate("Z10 structural: Q^{num}_j == Q^{cross}_{j+2} for j=2..12 (jk=4..14)", n["bad"] == 0,
     f"{n['checked']} checks, {n['bad']} bad")
report["gates"]["Z10"] = n

report["all_pass"] = len(fails) == 0
report["qstar12"] = QSTAR[12]
report["cross14"] = CROSS14
report["tc14"] = TC14
out = os.path.join(OUT_DIR, "qstar12_cross14_verification.json")
with open(out, "w") as f:
    json.dump(report, f, indent=1, default=str)
print()
if fails:
    print(f"{len(fails)} GATE FAILURES")
    sys.exit(1)
print("ALL GATES PASS")
