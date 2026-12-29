#!/usr/bin/env python3
"""CAPS q*_14 + cross(16) kit (fast lane, kit caps-qstar14-cross16-20261229).

THEOREM A (K8062 Theorem W* extended to j=14). rung (16,1) exceeds
Phi(3) iff q >= q*_14 with

    q*_14 = 507949    (t*_14 = 507948)

threshold row now 14 entries:
10/28/73/179/421/967/2186/4878/10770/23574/51227/110625/237607/507949.
Same pipeline as K8062/K8074/K8075/K8077: num_14 =
C(2t-2,t-2)*P_14(t)/Q_16(t) - 19, P_14 monic deg 9 = floor(16/2)+1,
single real root in [16, oo) at (507947, 507948) (Sturm); N root-free
positive on [507948, oo); magnitude C(2t0-2,t0-2) >= 21*Q_16(t0) at
t0 = 507948 exact; engine threshold check at t=507947/507948 (bigint).

THEOREM B (cross(j) extended to j=16). tc(16) = t*_14 - 2^15 =
475180, cross(16) = q*_14 - 2^15 = 475181:

    Delta_16(3,t) <= -2  for t in [16, 475180)
    Delta_16(3,t) >= 2    for t >= 475180

Delta_16 = A*P_16/Q_16 - 13, A = C(2t-2,t-2), P_16 monic deg 9;
Sturm single root in (475179, 475180); N root-free positive on
[475180, oo); magnitude A(475180)/Q_16(475180) >= 15 exact.
Cross table now j=4..16:
20/57/147/357/839/1930/4366/9746/21526/47131/102433/221223/475181.
cross(16) = q*_14 - 2^15 confirms the offset pattern at jk=16
(checked jk=5..16; all-jk statement still open, mechanism per
K8080: ceil(r_n) - ceil(r_c) = 2^(jk-1) iff frac(r_c)+eps <= 1).

Q-side Sturm checks are structural by K8076 Theorem Q (as in
K8077): Q_16 == closed form 2^8(t-1)prod_{i=1}^{7}(2t-2i-1),
LC 2^14 = 16384, root-free positive on [16, oo).

COROLLARY (w=3 winner map, block 14). Block 14 (q in [q*_{13},
q*_{14}) = [237607, 507949), ladder side B(16,1)):
    B(2,2) wins M   for q in [237607, 475181)
    ladder B(16,1)  for q in [475181, 507949)
w=3 below-Phi(3) winner map now explicit for all q <= 507948.

Gates (fail-closed):
  V1  num_14 identity vs engine, t in [18, 32); declared P_14
      matches derivation; Q_16 == closed form; deg P = 9,
      deg Q = 8, P monic, LC(Q) = 2^14.
  V2  Sturm j=14: P_14 single root in [16,oo) inside
      (507947,507948); P_14(16) < 0; P_14(507948) > 0; N root-free
      positive on [507948,oo); Q_16 > 0 at probes.
  V3  magnitude C(2t0-2,t0-2) >= (7+j)Q_j(t0) at t0_j = q*_j - 1,
      j = 12,13,14 (j=14: >= 21*Q_16 at 507948, exact).
  V4  engine threshold: B(rung(16,1)) <= Phi(3) at t=507947, > at
      t=507948 (exact big ints); regression j=12 (t=110624),
      j=13 (t=237606).
  V5  Delta_16 identity vs engine: grid t in [16,40] + decisive
      points {237606, 475179, 475180, 507947, 507948}; declared
      P_16 matches derivation; Q_16 == closed form.
  V6  Sturm jk=16: single root in [16,oo) at (475179,475180);
      N root-free positive on [475180,oo); tc(16) in block 14
      (237606 < 475180 < 507948); cross(16) = 475181 =
      q*_14 - 2^15; cross row jk=4..16 consistent.
  V7  magnitude A(475180)/Q_16(475180) >= 15 (exact).
  V8  engine sign: Delta_16(237606) <= -2, Delta_16(475179) <= -2,
      Delta_16(475180) >= 2, Delta_16(507948) >= 2; threshold row
      j=1..14 declared values consistent.
  V9  winner-map block 14 bounds: q*_13 = 237607 <= cross(16) =
      475181 <= q*_14 = 507949.
  V10 K8076 Theorem Q + K8080 Theorem P at jk=16:
      Q^num_14 == Q^cross_16 == closed form; P_16 - P_14 ==
      2^(half+1) t O_n (K8080 Corollary 1).
"""
import json
import os
import sys
sys.set_int_max_str_digits(0)  # exact big binomials exceed the 4300-digit default
from fractions import Fraction
from math import comb as _math_comb
import sympy as sp
from sympy.functions.combinatorial.factorials import FallingFactorial as FF

HERE = os.path.dirname(os.path.abspath(__file__))
KIT = os.path.dirname(HERE)
OUT_DIR = os.path.join(KIT, "output")
os.makedirs(OUT_DIR, exist_ok=True)

# Optional disk cache of exact binomials (built by build_comb_cache.py).
# Purely an accelerator: on miss we compute live with math.comb, so the
# verifier is correct standalone (just slower, ~10-12 min without cache).
CACHE_PATH = os.path.join(HERE, "comb_cache.json")
_comb_cache = {}
if os.path.exists(CACHE_PATH):
    with open(CACHE_PATH) as _f:
        _comb_cache = {tuple(map(int, _k.split(","))): int(_v)
                       for _k, _v in json.load(_f).items()}

def comb(n, k):
    v = _comb_cache.get((n, k))
    if v is not None:
        return v
    return _math_comb(n, k)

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
         9: 10770, 10: 23574, 11: 51227, 12: 110625, 13: 237607,
         14: 507949}
TSTAR = {k: v - 1 for k, v in QSTAR.items()}
T0_14 = TSTAR[14]           # 507948
TC16 = T0_14 - 2**15        # 475180
CROSS16 = QSTAR[14] - 2**15 # 475181
CROSS_ROW = {4: 20, 5: 57, 6: 147, 7: 357, 8: 839, 9: 1930, 10: 4366,
             11: 9746, 12: 21526, 13: 47131, 14: 102433, 15: 221223,
             16: 475181}

NUM_P_14 = [1, -507980, 16296308, -218206226, 1581563039, -6723527930,
            16942471132, -24207996984, 17228282400, -4151347200]
CROSS_P_16 = [1, -475212, 15264116, -204730386, 1487375519, -6344527098,
              16069043164, -23147534904, 16709364000, -4151347200]
NUM_P_12 = [1, -110648, 2721006, -27161252, 141295749, -408157172,
            640918604, -485888688, 121080960]
NUM_P_13 = [1, -237630, 5842450, -58299312, 303140029, -875221650,
            1373843280, -1041790368, 259459200]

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

def O_of(n):
    O = sp.Integer(1)
    for i in range(1, n // 2 + 1):
        O = O * (2*t_sym - 2*i - 1)
    return sp.expand(O)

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

Q16_CLOSED = closed_Q(16)
P14, Q16n = derive_PQ(16, "num")
P16, Q16c = derive_PQ(16, "cross")
P14c = [int(c) for c in P14.all_coeffs()]
Q16nc = [int(c) for c in Q16n.all_coeffs()]
P16c = [int(c) for c in P16.all_coeffs()]
Q16cc = [int(c) for c in Q16c.all_coeffs()]

# ---------------- V1 ----------------
n = {"checked": 0, "bad": 0}
ok_tab = (P14c == NUM_P_14 and P14.LC() == 1 and P14.degree() == 9
          and Q16n.degree() == 8
          and Q16nc == [int(c) for c in sp.Poly(Q16_CLOSED, t_sym).all_coeffs()]
          and sp.Poly(Q16_CLOSED, t_sym).LC() == 2**14)
if not ok_tab:
    n["bad"] += 1
    print("V1 table fail")
for tv in range(18, 32):
    q = tv + 1
    num_eng = raw_S(defic_profile(16, 1, q, 3), q) - 2*Phi3(tv)
    B0 = comb(2*tv-2, tv-2)
    val = Fraction(B0) * Fraction(pev(P14c, tv), pev(Q16nc, tv)) - 19
    n["checked"] += 1
    if val != num_eng:
        n["bad"] += 1
        print("V1 fail", tv)
gate("V1 num_14 identity vs engine (t=18..31) + tables + Q_16 == closed form",
     n["bad"] == 0, f"{n['checked']} pts, {n['bad']} bad")
report["gates"]["V1"] = n

# ---------------- V2 ----------------
n = {"checked": 0, "bad": 0}
pe14 = P14.as_expr()
r_all = count_roots(pe14, 16, sp.oo)
r_mid = count_roots(pe14, T0_14-1, T0_14)
p_lo = pe14.subs(t_sym, 16)
p_tm = pe14.subs(t_sym, T0_14-1)
p_t0 = pe14.subs(t_sym, T0_14)
N14 = N_of(Q16n.as_expr())
n_all = count_roots(N14, T0_14, sp.oo)
n_t0 = N14.subs(t_sym, T0_14)
q_pos = all(Q16n.as_expr().subs(t_sym, tv) > 0 for tv in range(16, 27))
ok = (r_all == 1 and r_mid == 1 and p_lo < 0 and p_tm < 0 and p_t0 > 0
      and n_all == 0 and n_t0 > 0 and q_pos)
n["checked"] = 8
if not ok:
    n["bad"] = 8
    print("V2 fail", r_all, r_mid, p_lo, p_tm, p_t0, n_all, n_t0, q_pos)
gate("V2 Sturm j=14: P_14 single root in [16,oo) at (507947,507948); "
     "N root-free positive on [507948,oo); Q_16 positive (Theorem Q)",
     n["bad"] == 0, f"{n['bad']} bad")
report["gates"]["V2"] = n

# ---------------- V3 ----------------
n = {"checked": 0, "bad": 0}
for j in (12, 13, 14):
    jk = j + 2
    Pj, Qj = derive_PQ(jk, "num")
    Qc = [int(c) for c in sp.Poly(closed_Q(jk), t_sym).all_coeffs()]
    t0j = TSTAR[j]
    C0 = comb(2*t0j-2, t0j-2)
    need = 7 + j
    ok = C0 >= need * pev(Qc, t0j)
    if j == 12:
        ok = ok and [int(c) for c in Pj.all_coeffs()] == NUM_P_12
    if j == 13:
        ok = ok and [int(c) for c in Pj.all_coeffs()] == NUM_P_13
    n["checked"] += 1
    if not ok:
        n["bad"] += 1
        print("V3 fail", j)
gate("V3 magnitude C(2t0-2,t0-2) >= (7+j)Q_j(t0), j=12,13,14 "
     "(j=14: >= 21*Q_16 at 507948)", n["bad"] == 0,
     f"{n['checked']} checked, {n['bad']} bad")
report["gates"]["V3"] = n

# ---------------- V4 ----------------
n = {"checked": 0, "bad": 0}
for j in (12, 13, 14):
    jk = j + 2
    for tv, want_above in ((TSTAR[j]-1, False), (TSTAR[j], True)):
        q = tv + 1
        b_rung = b_value(defic_profile(jk, 1, q, 3), q)
        above = b_rung > Phi3(tv)
        n["checked"] += 1
        if above != want_above:
            n["bad"] += 1
            print("V4 fail", j, tv)
gate("V4 engine threshold: B(16,1) <= Phi(3) at t=507947, > at t=507948; "
     "j=12,13 regression", n["bad"] == 0, f"{n['checked']} pts, {n['bad']} bad")
report["gates"]["V4"] = n

# ---------------- V5 ----------------
n = {"checked": 0, "bad": 0}
ok_tab = (P16c == CROSS_P_16 and P16.LC() == 1 and P16.degree() == 9
          and Q16c.degree() == 8
          and Q16cc == [int(c) for c in sp.Poly(Q16_CLOSED, t_sym).all_coeffs()])
if not ok_tab:
    n["bad"] += 1
    print("V5 table fail")
pts = list(range(16, 41)) + [TSTAR[13], TC16-1, TC16, TC16+1, T0_14-1, T0_14]
for tv in sorted(set(p for p in pts if p >= 16)):
    A = comb(2*tv-2, tv-2)
    val = Fraction(A) * Fraction(pev(P16c, tv), pev(Q16cc, tv)) - 13
    n["checked"] += 1
    if val != delta_jk_engine(16, tv):
        n["bad"] += 1
        print("V5 fail", tv)
gate("V5 Delta_16 = A*P_16/Q_16 - 13 identity vs engine (grid + decisive) "
     "+ tables + Q_16 == closed form", n["bad"] == 0,
     f"{n['checked']} pts, {n['bad']} bad")
report["gates"]["V5"] = n

# ---------------- V6 ----------------
n = {"checked": 0, "bad": 0}
pe16 = P16.as_expr()
r_all = count_roots(pe16, 16, sp.oo)
r_mid = count_roots(pe16, TC16-1, TC16)
p_lo = pe16.subs(t_sym, 16)
p_tc = pe16.subs(t_sym, TC16)
N16 = N_of(Q16c.as_expr())
n_all = count_roots(N16, TC16, sp.oo)
n_tc = N16.subs(t_sym, TC16)
in_block = TSTAR[13] < TC16 < T0_14
row_ok = all(QSTAR[jk-2] - 2**(jk-1) == c for jk, c in CROSS_ROW.items())
ok = (r_all == 1 and r_mid == 1 and p_lo < 0 and p_tc > 0
      and n_all == 0 and n_tc > 0 and in_block and row_ok
      and CROSS16 == QSTAR[14] - 2**15)
n["checked"] = 9
if not ok:
    n["bad"] = 9
    print("V6 fail", r_all, r_mid, p_lo, p_tc, n_all, n_tc, in_block, row_ok)
gate("V6 Sturm jk=16: single root in [16,oo) at (475179,475180); N "
     "root-free positive on [475180,oo); tc(16) in block 14; cross row "
     "jk=4..16 consistent (cross(16) = 475181 = q*_14 - 2^15)",
     n["bad"] == 0, f"{n['checked']} checks, {n['bad']} bad")
report["gates"]["V6"] = n

# ---------------- V7 ----------------
A_tc = comb(2*TC16-2, TC16-2)
mag = Fraction(A_tc) / Fraction(pev(Q16cc, TC16), 1)
ok = mag >= 15
gate("V7 magnitude A(475180)/Q_16(475180) >= 15 (exact)", ok,
     f"numerator bitlen {mag.numerator.bit_length()}")
report["gates"]["V7"] = {"ok": ok, "mag_bitlen": mag.numerator.bit_length()}

# ---------------- V8 ----------------
n = {"checked": 0, "bad": 0}
for tv, want in ((TSTAR[13], -2), (TC16-1, -2), (TC16, 2), (T0_14, 2)):
    d = delta_jk_engine(16, tv)
    n["checked"] += 1
    if not (d <= want if want < 0 else d >= want):
        n["bad"] += 1
        print("V8 sign fail", tv, d)
row_ok = all(QSTAR[jk-2] - 2**(jk-1) == c for jk, c in CROSS_ROW.items())
thr_ok = (QSTAR[14] == 507949 and TSTAR[14] == 507948
          and CROSS_ROW[16] == 475181 and CROSS_ROW[15] == 221223)
n["checked"] += 2
if not (row_ok and thr_ok):
    n["bad"] += 1
gate("V8 engine sign at block edges + decisive points; cross row jk=4..16; "
     "threshold row j=1..14", n["bad"] == 0,
     f"{n['checked']} checks, {n['bad']} bad")
report["gates"]["V8"] = n

# ---------------- V9 ----------------
n = {"checked": 0, "bad": 0}
ok = (QSTAR[13] <= CROSS16 <= QSTAR[14]
      and TSTAR[13] < TC16 < T0_14
      and CROSS16 - QSTAR[13] >= 0 and QSTAR[14] - CROSS16 >= 1)
n["checked"] = 3
if not ok:
    n["bad"] = 3
    print("V9 fail")
gate("V9 winner-map block 14 bounds: [237607, 475181) B(2,2), "
     "[475181, 507949) ladder B(16,1)", n["bad"] == 0,
     f"{n['checked']} checks, {n['bad']} bad")
report["gates"]["V9"] = n

# ---------------- V10 ----------------
n = {"checked": 0, "bad": 0}
n14 = 14  # jk - 2
half = 7  # ceil(n14/2)
ok = (Q16nc == Q16cc
      and Q16nc == [int(c) for c in sp.Poly(closed_Q(16), t_sym).all_coeffs()]
      and sp.expand(P16.as_expr() - P14.as_expr()
                    - 2**(half+1)*t_sym*O_of(n14)) == 0)
n["checked"] = 3
if not ok:
    n["bad"] = 3
    print("V10 fail")
gate("V10 K8076 Theorem Q + K8080 Theorem P/Corollary 1 at jk=16",
     n["bad"] == 0, f"{n['checked']} checks, {n['bad']} bad")
report["gates"]["V10"] = n

report["all_pass"] = len(fails) == 0
report["qstar14"] = QSTAR[14]
report["cross16"] = CROSS16
report["tc16"] = TC16
report["threshold_row"] = [QSTAR[j] for j in range(1, 15)]
report["cross_row"] = [CROSS_ROW[jk] for jk in range(4, 17)]
out = os.path.join(OUT_DIR, "qstar14_cross16_verification.json")
with open(out, "w") as f:
    json.dump(report, f, indent=1, default=str)
print()
if fails:
    print(f"{len(fails)} GATE FAILURES")
    sys.exit(1)
print("ALL GATES PASS")
