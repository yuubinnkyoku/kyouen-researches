#!/usr/bin/env python3
"""CAPS q*_15 + cross(17) kit (fast lane, kit caps-qstar15-cross17-20261230).

THEOREM A (K8062 Theorem W* extended to j=15). rung (17,1) = profile
(t-17, t-1, t) exceeds Phi(3) iff q >= q*_15 with

    q*_15 = 1081396    (t*_15 = 1081395)

threshold row now 15 entries:
10/28/73/179/421/967/2186/4878/10770/23574/51227/110625/237607/507949/1081396.
Same pipeline as K8062/K8074/K8075/K8077/K8088: num_15 =
C(2t-2,t-2)*P_15(t)/Q_17(t) - 20, P_15 monic deg 9 = floor(17/2)+1,
single real root in [17, oo) at (1081394, 1081395) (Sturm); N root-free
positive on [1081395, oo); magnitude C(2t0-2,t0-2) >= 22*Q_17(t0) at
t0 = 1081395 exact; engine threshold check at t=1081394/1081395 (bigint).
Root-level prediction of K8089 (t*_15 = 1081395) confirmed by engine.

THEOREM B (cross(j) extended to jk=17). tc(17) = t*_15 - 2^16 = 1015859,
cross(17) = q*_15 - 2^16 = 1015860:

    Delta_17(3,t) <= -2  for t in [17, 1015859)
    Delta_17(3,t) >= 2    for t >= 1015859

Delta_17 = A*P_17/Q_17 - 14, A = C(2t-2,t-2), P_17 monic deg 9;
Sturm single root in (1015858, 1015859); N root-free positive on
[1015859, oo); magnitude A(1015859)/Q_17(1015859) >= 16 exact.
Cross table now jk=4..17:
20/57/147/357/839/1930/4366/9746/21526/47131/102433/221223/475181/1015860.
cross(17) = q*_15 - 2^16 confirms the offset pattern at jk=17
(checked jk=5..17; all-jk statement still open, mechanism per
K8080/K8089: ceil(r_n) - ceil(r_c) = 2^(jk-1) iff frac(r_c)+eps <= 1).

Q-side Sturm checks are structural by K8076 Theorem Q (as in
K8077/K8088): Q_17 == closed form 2^8(t-1)prod_{i=1}^{7}(2t-2i-1),
LC 2^15 = 32768, root-free positive on [17, oo).

COROLLARY (w=3 winner map, block 15). Block 15 (q in [q*_{14},
q*_{15}) = [507949, 1081396), ladder side B(17,1)):
    B(2,2) wins M   for q in [507949, 1015860)
    ladder B(17,1)  for q in [1015860, 1081396)
w=3 below-Phi(3) winner map now explicit for all q <= 1081395.
Assembly per K8069 (BT = M) + a_min case map + Theorem A + Theorem B
(same assembly as K8077 block 13 / K8088 block 14).

Gates (fail-closed):
  G1  num_15 identity vs engine, t in [19, 33); declared P_15 matches
      derivation AND K8080 product form; Q_17 == closed form; deg P = 9,
      deg Q = 8, P monic, LC(Q) = 2^15; published NUM_P_14 regression.
  G2  Sturm j=15: P_15 single root in [17,oo) inside (1081394,1081395);
      P_15(17) < 0; P_15(1081395) > 0; N root-free positive on
      [1081395,oo); Q_17 > 0 at probes.
  G3  magnitude C(2t0-2,t0-2) >= (7+j)Q_j(t0) at t0_j = q*_j - 1,
      j = 13,14,15 (j=15: >= 22*Q_17 at 1081395, exact).
  G4  engine threshold: B(rung(17,1)) <= Phi(3) at t=1081394, > at
      t=1081395 (exact big ints via cached A + exact integer chain);
      regression j=12,13,14 at their published thresholds; chain
      validated vs math.comb at small t and at t=1081395 directly.
  G5  Delta_17 identity vs engine: grid t in [17,40] + decisive points
      {507948, 1015858, 1015859, 1081394, 1081395}; declared P_17
      matches derivation AND product form; Q_17 == closed form.
  G6  Sturm jk=17: single root in [17,oo) at (1015858,1015859); N
      root-free positive on [1015859,oo); tc(17) in block 15
      (507948 < 1015859 < 1081395); cross(17) = 1015860 =
      q*_15 - 2^16; cross row jk=4..17 consistent.
  G7  magnitude A(1015859)/Q_17(1015859) >= 16 (exact).
  G8  engine sign: Delta_17(507948) <= -2, Delta_17(1015858) <= -2,
      Delta_17(1015859) >= 2, Delta_17(1081395) >= 2; threshold row
      j=1..15 declared values consistent.
  G9  winner-map block 15 bounds: q*_14 = 507949 <= cross(17) =
      1015860 <= q*_15 = 1081396.
  G10 K8076 Theorem Q + K8080 Theorem P/Corollary 1 at jk=17:
      Q^num_15 == Q^cross_17 == closed form; P_17 - P_15 ==
      2^(half+1) t O_n (K8080 Corollary 1, half = 8); eps_17 in (0,1)
      with frac(r_c) + eps_17 < 1 (K8089 mechanism data point).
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
# verifier is correct standalone (just slower, ~6-8 min without cache).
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

# ---------- exact integer chain from A = C(2t-2, t-2) ----------
def chain_bins(tv, m):
    """All binomials needed for raw_S of rung (m,1) and Phi(3) and (2,2)
    at w=3, derived exactly from A = C(2t-2, t-2). Requires tv >= m >= 2."""
    A = comb(2*tv - 2, tv - 2)
    b = {}
    b["A"] = A
    b["C_2t2_t1"] = A * tv // (tv - 1)          # C(2t-2, t-1)
    b["C_2t2_t"] = A                            # C(2t-2, t) by symmetry
    b["C_2t1_tm1"] = A * (2*tv - 1) // (tv - 1) # C(2t-1, t-1)
    b["C_2t1_t"] = b["C_2t1_tm1"]                # C(2t-1, t) by symmetry
    n_, k_, v = 2*tv - 2, tv - 1, b["C_2t2_t1"]
    for _ in range(m - 2):                        # C(2t-m, t-1)
        v = v * (n_ - k_) // n_
        n_ -= 1
    b["C_2tm_tm1"] = v
    b["C_2tm_t"] = v * (tv - (m - 1)) // tv      # C(2t-m, t)
    return b

def raw_S_rung_chain(b, tv, m):
    """raw_S of rung (m,1) = profile (t-m, t-1, t) at w=3 from chain bins."""
    return (2*b["C_2t1_t"] + (tv - m)*b["C_2t1_tm1"] - 2
            + 2*b["C_2tm_t"] + (tv - 1)*b["C_2tm_tm1"] - 2
            + (tv - m) + (tv - 1))

def raw_S_22_chain(b, tv):
    """raw_S of profile (t-2, t-2, t) at w=3 from chain bins."""
    return 2*(2*b["C_2t2_t"] + (tv - 2)*b["C_2t2_t1"] - 2) + 2*(tv - 2)

def Phi3_chain(b, tv):
    return 2*b["C_2t2_t"] + (tv - 1)*b["C_2t2_t1"] + (tv - 1)

QSTAR = {1: 10, 2: 28, 3: 73, 4: 179, 5: 421, 6: 967, 7: 2186, 8: 4878,
         9: 10770, 10: 23574, 11: 51227, 12: 110625, 13: 237607,
         14: 507949, 15: 1081396}
TSTAR = {k: v - 1 for k, v in QSTAR.items()}
J = 15
JK = 17
T0_15 = TSTAR[15]           # 1081395
TC17 = T0_15 - 2**16        # 1015859
CROSS17 = QSTAR[15] - 2**16 # 1015860
CROSS_ROW = {4: 20, 5: 57, 6: 147, 7: 357, 8: 839, 9: 1930, 10: 4366,
             11: 9746, 12: 21526, 13: 47131, 14: 102433, 15: 221223,
             16: 475181, 17: 1015860}

NUM_P_15 = [1, -1081427, 34687822, -464368310, 3364778809, -14298961523,
            36016044168, -51443810820, 36617566320, -8821612800]
CROSS_P_17 = [1, -1015891, 32623438, -437416630, 3176403769, -13540959859,
              34269188232, -49322886660, 35579729520, -8821612800]
Q_17 = [32768, -1064960, 14508032, -107663360, 473188352, -1252428800,
        1933890048, -1579380480, 518918400]
# published regressions (K8088 kit constants)
NUM_P_14 = [1, -507980, 16296308, -218206226, 1581563039, -6723527930,
            16942471132, -24207996984, 17228282400, -4151347200]
CROSS_P_16 = [1, -475212, 15264116, -204730386, 1487375519, -6344527098,
              16069043164, -23147534904, 16709364000, -4151347200]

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

def product_form_P(jk, family):
    n = jk - 2
    half = (n + 1) // 2
    fl = n // 2
    O = sp.Integer(1)
    for i in range(1, fl + 1):
        O = O * (2*t_sym - 2*i - 1)
    B = ((1 - 2*jk)*t_sym + (jk + 2)) if family == "num" else ((3 - 2*jk)*t_sym + (jk + 2))
    return sp.expand(2**half * B * O + ff(t_sym - half - 1, fl) * (t_sym**2 + t_sym - 2*n - 2))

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

Q17_CLOSED = closed_Q(17)
P15, Q17n = derive_PQ(17, "num")
P17, Q17c = derive_PQ(17, "cross")
P15c = [int(c) for c in P15.all_coeffs()]
Q17nc = [int(c) for c in Q17n.all_coeffs()]
P17c = [int(c) for c in P17.all_coeffs()]
Q17cc = [int(c) for c in Q17c.all_coeffs()]
P14reg, Q16reg = derive_PQ(16, "num")
P16reg, _ = derive_PQ(16, "cross")

# ---------------- G1 ----------------
n = {"checked": 0, "bad": 0}
ok_tab = (P15c == NUM_P_15 and P15.LC() == 1 and P15.degree() == 9
          and Q17n.degree() == 8
          and Q17nc == [int(c) for c in sp.Poly(Q17_CLOSED, t_sym).all_coeffs()]
          and sp.Poly(Q17_CLOSED, t_sym).LC() == 2**15
          and sp.expand(product_form_P(17, "num") - P15.as_expr()) == 0
          and [int(c) for c in P14reg.all_coeffs()] == NUM_P_14
          and [int(c) for c in P16reg.all_coeffs()] == CROSS_P_16)
if not ok_tab:
    n["bad"] += 1
    print("G1 table fail")
for tv in range(19, 33):
    q = tv + 1
    num_eng = raw_S(defic_profile(17, 1, q, 3), q) - 2*Phi3(tv)
    B0 = comb(2*tv-2, tv-2)
    val = Fraction(B0) * Fraction(pev(P15c, tv), pev(Q17nc, tv)) - 20
    n["checked"] += 1
    if val != num_eng:
        n["bad"] += 1
        print("G1 fail", tv)
gate("G1 num_15 identity vs engine (t=19..32) + tables + product form + "
     "Q_17 == closed form + NUM_P_14/CROSS_P_16 regression",
     n["bad"] == 0, f"{n['checked']} pts, {n['bad']} bad")
report["gates"]["G1"] = n

# ---------------- G2 ----------------
n = {"checked": 0, "bad": 0}
pe15 = P15.as_expr()
r_all = count_roots(pe15, 17, sp.oo)
r_mid = count_roots(pe15, T0_15-1, T0_15)
p_lo = pe15.subs(t_sym, 17)
p_tm = pe15.subs(t_sym, T0_15-1)
p_t0 = pe15.subs(t_sym, T0_15)
N15 = N_of(Q17n.as_expr())
n_all = count_roots(N15, T0_15, sp.oo)
n_t0 = N15.subs(t_sym, T0_15)
q_pos = all(Q17n.as_expr().subs(t_sym, tv) > 0 for tv in range(17, 28))
ok = (r_all == 1 and r_mid == 1 and p_lo < 0 and p_tm < 0 and p_t0 > 0
      and n_all == 0 and n_t0 > 0 and q_pos)
n["checked"] = 8
if not ok:
    n["bad"] = 8
    print("G2 fail", r_all, r_mid, p_lo, p_tm, p_t0, n_all, n_t0, q_pos)
gate("G2 Sturm j=15: P_15 single root in [17,oo) at (1081394,1081395); "
     "N root-free positive on [1081395,oo); Q_17 positive (Theorem Q)",
     n["bad"] == 0, f"{n['bad']} bad")
report["gates"]["G2"] = n

# ---------------- G3 ----------------
n = {"checked": 0, "bad": 0}
for j in (13, 14, 15):
    jk = j + 2
    Pj, Qj = derive_PQ(jk, "num")
    Qc = [int(c) for c in sp.Poly(closed_Q(jk), t_sym).all_coeffs()]
    t0j = TSTAR[j]
    C0 = comb(2*t0j-2, t0j-2)
    need = 7 + j
    ok = C0 >= need * pev(Qc, t0j)
    if j == 14:
        ok = ok and [int(c) for c in Pj.all_coeffs()] == NUM_P_14
    n["checked"] += 1
    if not ok:
        n["bad"] += 1
        print("G3 fail", j)
gate("G3 magnitude C(2t0-2,t0-2) >= (7+j)Q_j(t0), j=13,14,15 "
     "(j=15: >= 22*Q_17 at 1081395)", n["bad"] == 0,
     f"{n['checked']} checked, {n['bad']} bad")
report["gates"]["G3"] = n

# ---------------- G4 ----------------
n = {"checked": 0, "bad": 0}
# chain validation vs math.comb at small t, all rung widths
for m in (14, 15, 16, 17):
    for tv in range(m + 2, 41):
        b = chain_bins(tv, m)
        okc = (b["C_2t2_t1"] == _math_comb(2*tv-2, tv-1)
               and b["C_2t2_t"] == _math_comb(2*tv-2, tv)
               and b["C_2t1_tm1"] == _math_comb(2*tv-1, tv-1)
               and b["C_2t1_t"] == _math_comb(2*tv-1, tv)
               and b["C_2tm_tm1"] == _math_comb(2*tv-m, tv-1)
               and b["C_2tm_t"] == _math_comb(2*tv-m, tv)
               and raw_S_rung_chain(b, tv, m) == raw_S(defic_profile(m, 1, tv+1, 3), tv+1)
               and raw_S_22_chain(b, tv) == raw_S(defic_profile(2, 2, tv+1, 3), tv+1)
               and Phi3_chain(b, tv) == Phi3(tv))
        n["checked"] += 1
        if not okc:
            n["bad"] += 1
            print("G4 chain fail", m, tv)
# direct math.comb cross-check of the chain at the decisive scale t=1081395
tv = T0_15
m17 = 17
b = chain_bins(tv, m17)
okc = (b["C_2t1_tm1"] == _math_comb(2*tv-1, tv-1)
       and b["C_2tm_tm1"] == _math_comb(2*tv-m17, tv-1)
       and b["C_2tm_t"] == _math_comb(2*tv-m17, tv))
n["checked"] += 1
if not okc:
    n["bad"] += 1
    print("G4 direct big comb mismatch at", tv)
# engine threshold via chain, j=12..15 regressions + the new j=15
for j in (12, 13, 14, 15):
    m = j + 2
    for tv2, want_above in ((TSTAR[j]-1, False), (TSTAR[j], True)):
        q = tv2 + 1
        bb = chain_bins(tv2, m)
        b_rung = raw_S_rung_chain(bb, tv2, m) // 2
        above = b_rung > Phi3_chain(bb, tv2)
        n["checked"] += 1
        if above != want_above:
            n["bad"] += 1
            print("G4 fail", j, tv2)
gate("G4 engine threshold: B(17,1) <= Phi(3) at t=1081394, > at t=1081395; "
     "j=12,13,14 regression; chain validated small-t + direct big comb",
     n["bad"] == 0, f"{n['checked']} pts, {n['bad']} bad")
report["gates"]["G4"] = n

# ---------------- G5 ----------------
n = {"checked": 0, "bad": 0}
ok_tab = (P17c == CROSS_P_17 and P17.LC() == 1 and P17.degree() == 9
          and Q17c.degree() == 8
          and Q17cc == [int(c) for c in sp.Poly(Q17_CLOSED, t_sym).all_coeffs()]
          and sp.expand(product_form_P(17, "cross") - P17.as_expr()) == 0)
if not ok_tab:
    n["bad"] += 1
    print("G5 table fail")
pts = list(range(17, 41)) + [TSTAR[14], TC17-1, TC17, T0_15-1, T0_15]
for tv in sorted(set(p for p in pts if p >= 17)):
    if tv <= 40:
        A = comb(2*tv-2, tv-2)
        d_eng = (raw_S(defic_profile(17, 1, tv+1, 3), tv+1)
                 - raw_S(defic_profile(2, 2, tv+1, 3), tv+1))
    else:
        bb = chain_bins(tv, 17)
        A = bb["A"]
        d_eng = raw_S_rung_chain(bb, tv, 17) - raw_S_22_chain(bb, tv)
    val = Fraction(A) * Fraction(pev(P17c, tv), pev(Q17cc, tv)) - 14
    n["checked"] += 1
    if val != d_eng:
        n["bad"] += 1
        print("G5 fail", tv)
gate("G5 Delta_17 = A*P_17/Q_17 - 14 identity vs engine (grid + decisive) "
     "+ tables + product form + Q_17 == closed form", n["bad"] == 0,
     f"{n['checked']} pts, {n['bad']} bad")
report["gates"]["G5"] = n

# ---------------- G6 ----------------
n = {"checked": 0, "bad": 0}
pe17 = P17.as_expr()
r_all = count_roots(pe17, 17, sp.oo)
r_mid = count_roots(pe17, TC17-1, TC17)
p_lo = pe17.subs(t_sym, 17)
p_tc = pe17.subs(t_sym, TC17)
N17 = N_of(Q17c.as_expr())
n_all = count_roots(N17, TC17, sp.oo)
n_tc = N17.subs(t_sym, TC17)
in_block = TSTAR[14] < TC17 < T0_15
row_ok = all(QSTAR[jk-2] - 2**(jk-1) == c for jk, c in CROSS_ROW.items())
ok = (r_all == 1 and r_mid == 1 and p_lo < 0 and p_tc > 0
      and n_all == 0 and n_tc > 0 and in_block and row_ok
      and CROSS17 == QSTAR[15] - 2**16)
n["checked"] = 9
if not ok:
    n["bad"] = 9
    print("G6 fail", r_all, r_mid, p_lo, p_tc, n_all, n_tc, in_block, row_ok)
gate("G6 Sturm jk=17: single root in [17,oo) at (1015858,1015859); N "
     "root-free positive on [1015859,oo); tc(17) in block 15; cross row "
     "jk=4..17 consistent (cross(17) = 1015860 = q*_15 - 2^16)",
     n["bad"] == 0, f"{n['checked']} checks, {n['bad']} bad")
report["gates"]["G6"] = n

# ---------------- G7 ----------------
A_tc = comb(2*TC17-2, TC17-2)
mag = Fraction(A_tc) / Fraction(pev(Q17cc, TC17), 1)
ok = mag >= 16
gate("G7 magnitude A(1015859)/Q_17(1015859) >= 16 (exact)", ok,
     f"numerator bitlen {mag.numerator.bit_length()}")
report["gates"]["G7"] = {"ok": ok, "mag_bitlen": mag.numerator.bit_length()}

# ---------------- G8 ----------------
n = {"checked": 0, "bad": 0}
for tv, want in ((TSTAR[14], -2), (TC17-1, -2), (TC17, 2), (T0_15, 2)):
    bb = chain_bins(tv, 17)
    d = raw_S_rung_chain(bb, tv, 17) - raw_S_22_chain(bb, tv)
    n["checked"] += 1
    if not (d <= want if want < 0 else d >= want):
        n["bad"] += 1
        print("G8 sign fail", tv, d)
row_ok = all(QSTAR[jk-2] - 2**(jk-1) == c for jk, c in CROSS_ROW.items())
thr_ok = (QSTAR[15] == 1081396 and TSTAR[15] == 1081395
          and CROSS_ROW[17] == 1015860 and CROSS_ROW[16] == 475181)
n["checked"] += 2
if not (row_ok and thr_ok):
    n["bad"] += 1
gate("G8 engine sign at block edges + decisive points; cross row jk=4..17; "
     "threshold row j=1..15", n["bad"] == 0,
     f"{n['checked']} checks, {n['bad']} bad")
report["gates"]["G8"] = n

# ---------------- G9 ----------------
n = {"checked": 0, "bad": 0}
ok = (QSTAR[14] <= CROSS17 <= QSTAR[15]
      and TSTAR[14] < TC17 < T0_15
      and CROSS17 - QSTAR[14] >= 0 and QSTAR[15] - CROSS17 >= 1)
n["checked"] = 3
if not ok:
    n["bad"] = 3
    print("G9 fail")
gate("G9 winner-map block 15 bounds: [507949, 1015860) B(2,2), "
     "[1015860, 1081396) ladder B(17,1)", n["bad"] == 0,
     f"{n['checked']} checks, {n['bad']} bad")
report["gates"]["G9"] = n

# ---------------- G10 ----------------
n = {"checked": 0, "bad": 0}
n17 = 15  # jk - 2
half = 8  # ceil(n17/2)
ok = (Q17nc == Q17cc
      and Q17nc == [int(c) for c in sp.Poly(closed_Q(17), t_sym).all_coeffs()]
      and sp.expand(P17.as_expr() - P15.as_expr()
                    - 2**(half+1)*t_sym*O_of(n17)) == 0)
n["checked"] = 3
if not ok:
    n["bad"] = 3
    print("G10 fail")
# eps_17 data point (K8089 mechanism): refine both roots to 2^-30
def refine_root(expr, lo, hi, bits=30):
    assert count_roots(expr, lo, hi) == 1
    flo = expr.subs(t_sym, sp.Rational(lo))
    for _ in range(bits):
        mid = (sp.Rational(lo) + sp.Rational(hi)) / 2
        fm = expr.subs(t_sym, mid)
        if (flo < 0) == (fm < 0):
            lo = mid
        else:
            hi = mid
    return sp.Rational(lo), sp.Rational(hi)
rn_lo, rn_hi = refine_root(pe15, T0_15-1, T0_15)
rc_lo, rc_hi = refine_root(pe17, TC17-1, TC17)
eps_lo = (rn_lo - 2**16) - rc_hi   # lower bound on eps_17
eps_hi = (rn_hi - 2**16) - rc_lo   # upper bound on eps_17
frac_c_hi = rc_hi - (TC17 - 1)     # upper bound on frac(r_c)
ok_eps = (0 < eps_lo and eps_hi < 1 and eps_lo + frac_c_hi < 1)
n["checked"] += 1
if not ok_eps:
    n["bad"] += 1
    print("G10 eps fail", float(eps_lo), float(eps_hi), float(frac_c_hi))
gate("G10 K8076 Theorem Q + K8080 Theorem P/Corollary 1 at jk=17 "
     "(P_17 - P_15 == 2^9 t O_15) + eps_17 in (0,1), frac(r_c)+eps < 1",
     n["bad"] == 0, f"{n['checked']} checks, {n['bad']} bad; "
     f"eps_17 in ({float(eps_lo):.6f}, {float(eps_hi):.6f})")
report["gates"]["G10"] = n
report["eps17_interval"] = [str(eps_lo), str(eps_hi)]

report["all_pass"] = len(fails) == 0
report["qstar15"] = QSTAR[15]
report["cross17"] = CROSS17
report["tc17"] = TC17
report["threshold_row"] = [QSTAR[j] for j in range(1, 16)]
report["cross_row"] = [CROSS_ROW[jk] for jk in range(4, 18)]
out = os.path.join(OUT_DIR, "qstar15_cross17_verification.json")
with open(out, "w") as f:
    json.dump(report, f, indent=1, default=str)
print()
if fails:
    print(f"{len(fails)} GATE FAILURES")
    sys.exit(1)
print("ALL GATES PASS")
