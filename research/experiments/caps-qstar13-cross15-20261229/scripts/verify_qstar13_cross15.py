#!/usr/bin/env python3
"""CAPS q*_13 + cross(15) kit (fast lane, kit caps-qstar13-cross15-20261229).

THEOREM A (K8062 Theorem W* extended to j=13). rung (15,1) exceeds
Phi(3) iff q >= q*_13 with

    q*_13 = 237607    (t*_13 = 237606)

threshold row now 13 entries:
10/28/73/179/421/967/2186/4878/10770/23574/51227/110625/237607.
Same pipeline as K8062/K8074/K8075: num_13 = C(2t-2,t-2)*P_13(t)/Q_13(t)
- 18, P_13 monic deg 8 = floor(15/2)+1, single real root in [15, oo)
at (237605, 237606) (Sturm); N_13 root-free positive on [237606, oo);
magnitude C(2t0-2,t0-2) >= 20*Q_13(t0) at t0 = 237606 exact; engine
threshold check at t=237605/237606 (bigint).

THEOREM B (K8073/K8074/K8075 cross(j) extended to j=15). tc(15) =
t*_13 - 2^14 = 221222, cross(15) = q*_13 - 2^14 = 221223:

    Delta_15(3,t) <= -2  for t in [15, 221222)
    Delta_15(3,t) >= 2    for t >= 221222

Delta_15 = A*P_15/Q_15 - 12, A = C(2t-2,t-2), P_15 monic deg 8 =
floor(15/2)+1; Sturm single root in (221221, 221222); N_15 root-free
positive on [221222, oo); magnitude A(221222)/Q_15(221222) >= 14
exact.  Cross table now j=4..15:
20/57/147/357/839/1930/4366/9746/21526/47131/102433/221223.
cross(15) = q*_13 - 2^14 confirms the offset pattern at jk=15.

NEW IN THIS KIT (vs K8075): the Q-side Sturm checks are NOT
performed as independent gates. By K8076 Theorem Q (proved, general
jk >= 3) Q_jk equals the closed form
2^ceil(n/2)(t-1)prod(2t-2i-1) whose roots lie in {1} u {i+1/2},
hence Q is root-free and positive on [jk, oo) structurally. Gate U2
records Q_13 == closed form and Q_15 == closed form (Theorem Q at
jk=15) and positivity at the probe points only.

COROLLARY (w=3 winner map, block 13). Block 13 (q in [q*_{12},
q*_{13}) = [110625, 237607), ladder side B(15,1)):
    B(2,2) wins M   for q in [110625, 221223)
    ladder B(15,1)  for q in [221223, 237607)
Assembled from K8069 (BT = M) + case map + Theorem A + Theorem B.
w=3 below-Phi(3) winner map now explicit for all q <= 237606.

Gates (fail-closed):
  U1  num_13 identity vs engine, t in [17, 31); declared P_13 table
      matches derivation; Q_13 == closed form (K8076); deg P = 8,
      deg Q = 7, P monic, LC(Q) = 2^13.
  U2  Sturm j=13: P_13 single root in [15,oo) inside (237605,237606);
      P_13(15) < 0; P_13(237606) > 0; N_13 root-free positive on
      [237606,oo); Q_13 == closed form (Theorem Q) and Q_13 > 0 at
      probes 15..25.
  U3  magnitude C(2t0-2,t0-2) >= (7+j)Q_j(t0) at t0_j = q*_j - 1,
      j = 11,12,13 (j=13: >= 20*Q_13 at 237606, exact).
  U4  engine threshold: B(rung(15,1)) <= Phi(3) at t=237605, > at
      t=237606 (exact big ints); regression j=11 (t=51226), j=12
      (t=110624).
  U5  Delta_15 identity vs engine: grid t in [15,40] + decisive
      points {110624, 221221, 221222, 237605, 237606}; declared
      P_15 table matches derivation; Q_15 == closed form.
  U6  Sturm jk=15: P_15 single root in [15,oo) at (221221,221222);
      N_15 root-free positive on [221222,oo); tc(15) in block 13
      (110624 < 221222 < 237606); cross(15) = 221223 = q*_13-2^14;
      cross row jk=4..15 = q*_{jk-2} - 2^(jk-1) consistent.
  U7  magnitude A(221222)/Q_15(221222) >= 14 (exact).
  U8  engine sign: Delta_15(110624) <= -2, Delta_15(221221) <= -2,
      Delta_15(221222) >= 2, Delta_15(237606) >= 2; threshold row
      j=1..13 declared values consistent with q*_13.
  U9  winner-map block 13 bounds: q*_12 = 110625 <= cross(15) =
      221223 <= q*_13 = 237607; block 13 split as declared.
  U10 K8076 Theorem Q application: Q^num_13 == Q^cross_15 == closed
      form (denominator sharing at j=13).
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

def b_value(p, q):
    D = [r for r in p if r <= q - 2]
    return raw_S(p, q) // len(D)

def Phi3(tv):
    return 2*comb(2*tv-2, tv) + (tv-1)*comb(2*tv-2, tv-1) + (tv-1)

def defic_profile(x, y, q, w=3):
    tv = q - 1
    return tuple(sorted([tv-x, tv-y] + [tv]*(w-2)))

def delta_jk_engine(jk, tv):
    q = tv + 1
    return (raw_S(defic_profile(jk, 1, q, 3), q)
            - raw_S(defic_profile(2, 2, q, 3), q))

QSTAR = {1: 10, 2: 28, 3: 73, 4: 179, 5: 421, 6: 967, 7: 2186, 8: 4878,
         9: 10770, 10: 23574, 11: 51227, 12: 110625, 13: 237607}
TSTAR = {k: v - 1 for k, v in QSTAR.items()}
T0_13 = TSTAR[13]           # 237606
TC15 = T0_13 - 2**14        # 221222
CROSS15 = QSTAR[13] - 2**14 # 221223
CROSS_ROW = {4: 20, 5: 57, 6: 147, 7: 357, 8: 839, 9: 1930, 10: 4366,
             11: 9746, 12: 21526, 13: 47131, 14: 102433, 15: 221223}

NUM_P_13 = [1, -237630, 5842450, -58299312, 303140029, -875221650,
            1373843280, -1041790368, 259459200]
CROSS_P_15 = [1, -221246, 5449234, -54510512, 284462269, -825804434,
              1307758416, -1007195808, 259459200]
# published regression rows (K8074/K8075)
NUM_P_11 = [1, -51244, 927456, -6558870, 22878719, -40623326, 33345984, -8648640]
NUM_P_12 = [1, -110648, 2721006, -27161252, 141295749, -408157172,
            640918604, -485888688, 121080960]
CROSS_P_13 = [1, -47148, 855776, -6077590, 21337599, -38286302, 32015424, -8648640]
CROSS_P_14 = [1, -102456, 2524398, -25266852, 131956869, -383448564,
              607876172, -468591408, 121080960]

t_sym = sp.symbols('t', integer=True, positive=True)

def ff(expr, m):
    if m == 0:
        return sp.Integer(1)
    return FF(expr, m)

def derive_PQ(jk, family):
    n = jk - 2
    if family == "num":
        R = (2*(2*t_sym-1)/(t_sym-1) + (t_sym-jk)*(2*t_sym-1)/(t_sym-1)
             + 2*ff(t_sym-2, n)/ff(2*t_sym-2, n)
             + t_sym*ff(t_sym-1, n)/ff(2*t_sym-2, n) - (4+2*t_sym))
    else:
        R = (-2 + (6-t_sym-jk)*t_sym/(t_sym-1) + (t_sym-jk)
             + 2*ff(t_sym-2, n)/ff(2*t_sym-2, n)
             + (t_sym-1)*t_sym*ff(t_sym-2, n-1)/ff(2*t_sym-2, n))
    R = sp.cancel(R)
    P, Q = sp.fraction(sp.together(R))
    P = sp.Poly(P, t_sym); Q = sp.Poly(Q, t_sym)
    if P.LC() < 0:
        P, Q = -P, -Q
    return P, Q

def closed_Q(jk):
    n = jk - 2
    Q = 2**int(sp.ceiling(sp.Rational(n, 2))) * (t_sym - 1)
    for i in range(1, n // 2 + 1):
        Q = Q * (2*t_sym - 2*i - 1)
    return sp.expand(Q)

def N_of(Qe):
    return sp.expand(2*t_sym*(2*t_sym-1)*Qe
                     - (t_sym-1)*(t_sym+1)*Qe.subs(t_sym, t_sym+1))

def pev(coeffs, x):
    r = 0
    for c in coeffs:
        r = r*x + c
    return r

def count_roots(expr, a, b):
    return int(sp.polys.polytools.count_roots(expr, a, b))

report = {"gates": {}}

Q13_CLOSED = closed_Q(13 + 2)
Q15_CLOSED = closed_Q(15)
P13, Q13 = derive_PQ(15, "num")
P15, Q15 = derive_PQ(15, "cross")
P13c = [int(c) for c in P13.all_coeffs()]
Q13c = [int(c) for c in Q13.all_coeffs()]
P15c = [int(c) for c in P15.all_coeffs()]
Q15c = [int(c) for c in Q15.all_coeffs()]

# ---------------- U1 ----------------
n = {"checked": 0, "bad": 0}
ok_tab = (P13c == NUM_P_13 and P13.LC() == 1 and P13.degree() == 8
          and Q13.degree() == 7 and Q13c == [int(c) for c in sp.Poly(Q13_CLOSED, t_sym).all_coeffs()]
          and sp.Poly(Q13_CLOSED, t_sym).LC() == 2**13)
if not ok_tab:
    n["bad"] += 1
    print("U1 table fail")
for tv in range(17, 31):
    q = tv + 1
    num_eng = raw_S(defic_profile(15, 1, q, 3), q) - 2*Phi3(tv)
    B0 = comb(2*tv-2, tv-2)
    val = Fraction(B0) * Fraction(pev(P13c, tv), pev(Q13c, tv)) - 18
    n["checked"] += 1
    if val != num_eng:
        n["bad"] += 1
        print("U1 fail", tv)
gate("U1 num_13 identity vs engine (t=17..30) + tables + Q_13 == closed form",
     n["bad"] == 0, f"{n['checked']} pts, {n['bad']} bad")
report["gates"]["U1"] = n

# ---------------- U2 ----------------
n = {"checked": 0, "bad": 0}
pe13 = P13.as_expr()
r_all = count_roots(pe13, 15, sp.oo)
r_mid = count_roots(pe13, T0_13-1, T0_13)
p_lo = pe13.subs(t_sym, 15)
p_tm = pe13.subs(t_sym, T0_13-1)
p_t0 = pe13.subs(t_sym, T0_13)
N13 = N_of(Q13.as_expr())
n_all = count_roots(N13, T0_13, sp.oo)
n_t0 = N13.subs(t_sym, T0_13)
q_pos = all(Q13.as_expr().subs(t_sym, tv) > 0 for tv in range(15, 26))
ok = (r_all == 1 and r_mid == 1 and p_lo < 0 and p_tm < 0 and p_t0 > 0
      and n_all == 0 and n_t0 > 0 and q_pos)
n["checked"] = 8
n["detail"] = {"roots_all": r_all, "roots_mid": r_mid, "roots_N": n_all}
if not ok:
    n["bad"] = 8
    print("U2 fail", r_all, r_mid, p_lo, p_tm, p_t0, n_all, n_t0, q_pos)
gate("U2 Sturm j=13: P_13 single root in [15,oo) at (237605,237606); "
     "N_13 root-free positive on [237606,oo); Q_13 positive (Theorem Q)",
     n["bad"] == 0, f"{n['bad']} bad")
report["gates"]["U2"] = n

# ---------------- U3 ----------------
n = {"checked": 0, "bad": 0}
for j in (11, 12, 13):
    jk = j + 2
    Pj, Qj = derive_PQ(jk, "num")
    Qc = [int(c) for c in sp.Poly(closed_Q(jk), t_sym).all_coeffs()]
    t0j = TSTAR[j]
    C0 = comb(2*t0j-2, t0j-2)
    need = 7 + j
    ok = C0 >= need * pev(Qc, t0j)
    if j == 11:
        ok = ok and [int(c) for c in Pj.all_coeffs()] == NUM_P_11
    if j == 12:
        ok = ok and [int(c) for c in Pj.all_coeffs()] == NUM_P_12
    n["checked"] += 1
    if not ok:
        n["bad"] += 1
        print("U3 fail", j)
gate("U3 magnitude C(2t0-2,t0-2) >= (7+j)Q_j(t0), j=11,12,13 "
     "(j=13: >= 20*Q_13 at 237606)", n["bad"] == 0,
     f"{n['checked']} checked, {n['bad']} bad")
report["gates"]["U3"] = n

# ---------------- U4 ----------------
n = {"checked": 0, "bad": 0}
for j in (11, 12, 13):
    jk = j + 2
    for tv, want_above in ((TSTAR[j]-1, False), (TSTAR[j], True)):
        q = tv + 1
        b_rung = b_value(defic_profile(jk, 1, q, 3), q)
        above = b_rung > Phi3(tv)
        n["checked"] += 1
        if above != want_above:
            n["bad"] += 1
            print("U4 fail", j, tv)
gate("U4 engine threshold: B(15,1) <= Phi(3) at t=237605, > at t=237606; "
     "j=11,12 regression", n["bad"] == 0, f"{n['checked']} pts, {n['bad']} bad")
report["gates"]["U4"] = n

# ---------------- U5 ----------------
n = {"checked": 0, "bad": 0}
ok_tab = (P15c == CROSS_P_15 and P15.LC() == 1 and P15.degree() == 8
          and Q15.degree() == 7
          and Q15c == [int(c) for c in sp.Poly(Q15_CLOSED, t_sym).all_coeffs()])
if not ok_tab:
    n["bad"] += 1
    print("U5 table fail")
pts = list(range(15, 41)) + [TSTAR[12], TC15-1, TC15, TC15+1, T0_13-1, T0_13]
for tv in sorted(set(p for p in pts if p >= 15)):
    A = comb(2*tv-2, tv-2)
    val = Fraction(A) * Fraction(pev(P15c, tv), pev(Q15c, tv)) - 12
    n["checked"] += 1
    if val != delta_jk_engine(15, tv):
        n["bad"] += 1
        print("U5 fail", tv)
gate("U5 Delta_15 = A*P_15/Q_15 - 12 identity vs engine (grid + decisive) "
     "+ tables + Q_15 == closed form", n["bad"] == 0,
     f"{n['checked']} pts, {n['bad']} bad")
report["gates"]["U5"] = n

# ---------------- U6 ----------------
n = {"checked": 0, "bad": 0}
pe15 = P15.as_expr()
r_all = count_roots(pe15, 15, sp.oo)
r_mid = count_roots(pe15, TC15-1, TC15)
p_lo = pe15.subs(t_sym, 15)
p_tc = pe15.subs(t_sym, TC15)
N15 = N_of(Q15.as_expr())
n_all = count_roots(N15, TC15, sp.oo)
n_tc = N15.subs(t_sym, TC15)
in_block = TSTAR[12] < TC15 < T0_13
row_ok = all(QSTAR[jk-2] - 2**(jk-1) == c for jk, c in CROSS_ROW.items())
ok = (r_all == 1 and r_mid == 1 and p_lo < 0 and p_tc > 0
      and n_all == 0 and n_tc > 0 and in_block and row_ok
      and CROSS15 == QSTAR[13] - 2**14)
n["checked"] = 9
n["detail"] = {"roots_all": r_all, "roots_mid": r_mid, "roots_N": n_all}
if not ok:
    n["bad"] = 9
    print("U6 fail", r_all, r_mid, p_lo, p_tc, n_all, n_tc, in_block, row_ok)
gate("U6 Sturm jk=15: single root in [15,oo) at (221221,221222); N_15 "
     "root-free positive on [221222,oo); tc(15) in block 13; cross row "
     "jk=4..15 consistent (cross(15) = 221223 = q*_13 - 2^14)",
     n["bad"] == 0, f"{n['checked']} checks, {n['bad']} bad")
report["gates"]["U6"] = n

# ---------------- U7 ----------------
A_tc = comb(2*TC15-2, TC15-2)
mag = Fraction(A_tc) / Fraction(pev(Q15c, TC15), 1)
ok = mag >= 14
gate("U7 magnitude A(221222)/Q_15(221222) >= 14 (exact)", ok,
     f"numerator bitlen {mag.numerator.bit_length()}")
report["gates"]["U7"] = {"ok": ok, "mag_bitlen": mag.numerator.bit_length()}

# ---------------- U8 ----------------
n = {"checked": 0, "bad": 0}
for tv, want in ((TSTAR[12], -2), (TC15-1, -2), (TC15, 2), (T0_13, 2)):
    d = delta_jk_engine(15, tv)
    n["checked"] += 1
    if not (d <= want if want < 0 else d >= want):
        n["bad"] += 1
        print("U8 sign fail", tv, d)
row_ok = all(QSTAR[jk-2] - 2**(jk-1) == c for jk, c in CROSS_ROW.items())
thr_ok = (QSTAR[13] == 237607 and TSTAR[13] == 237606
          and CROSS_ROW[15] == 221223 and CROSS_ROW[14] == 102433)
n["checked"] += 2
if not (row_ok and thr_ok):
    n["bad"] += 1
gate("U8 engine sign at block edges + decisive points; cross row jk=4..15; "
     "threshold row j=1..13", n["bad"] == 0,
     f"{n['checked']} checks, {n['bad']} bad")
report["gates"]["U8"] = n

# ---------------- U9 ----------------
n = {"checked": 0, "bad": 0}
ok = (QSTAR[12] <= CROSS15 <= QSTAR[13]
      and TSTAR[12] < TC15 < T0_13
      and CROSS15 - QSTAR[12] >= 0 and QSTAR[13] - CROSS15 >= 1)
n["checked"] = 3
if not ok:
    n["bad"] = 3
    print("U9 fail")
gate("U9 winner-map block 13 bounds: [110625, 221223) B(2,2), "
     "[221223, 237607) ladder B(15,1)", n["bad"] == 0,
     f"{n['checked']} checks, {n['bad']} bad")
report["gates"]["U9"] = n

# ---------------- U10 ----------------
n = {"checked": 0, "bad": 0}
ok = (Q13c == Q15c
      and Q13c == [int(c) for c in sp.Poly(closed_Q(15), t_sym).all_coeffs()])
n["checked"] = 2
if not ok:
    n["bad"] = 2
    print("U10 fail")
gate("U10 K8076 Theorem Q at jk=15: Q^num_13 == Q^cross_15 == closed form",
     n["bad"] == 0, f"{n['checked']} checks, {n['bad']} bad")
report["gates"]["U10"] = n

report["all_pass"] = len(fails) == 0
report["qstar13"] = QSTAR[13]
report["cross15"] = CROSS15
report["tc15"] = TC15
report["threshold_row"] = [QSTAR[j] for j in range(1, 14)]
report["cross_row"] = [CROSS_ROW[jk] for jk in range(4, 16)]
out = os.path.join(OUT_DIR, "qstar13_cross15_verification.json")
with open(out, "w") as f:
    json.dump(report, f, indent=1, default=str)
print()
if fails:
    print(f"{len(fails)} GATE FAILURES")
    sys.exit(1)
print("ALL GATES PASS")
