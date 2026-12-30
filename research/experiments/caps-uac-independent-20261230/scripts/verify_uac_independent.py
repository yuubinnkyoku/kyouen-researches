#!/usr/bin/env python3
"""CAPS UAC independent verification kit (fast lane, kit
caps-uac-independent-20261230).

Independently verifies, via a different proof lane than the publishing
kit (caps-qstar-row17-20-20261230, K8145):

(1) The all-jk identity theorem (K8145 G1b): for all jk >= 2, t >= jk,
    num_{jk}(t) = raw_S(rung(jk,1)) - 2*Phi(3) = A*P/Q - (jk+3) and
    Delta_{jk}(t) = raw_S(rung(jk,1)) - raw_S(2,2) = A*P/Q - (jk-3),
    A = C(2t-2, t-2). Publishing lane: symbolic (t, jk) gamma algebra.
    THIS lane: per-jk factorial-ratio symbolic identities (jk=2..40,
    all t at each jk) + exact-integer numeric anchoring against the
    engine with math.comb (jk=2..60 x t=jk..jk+50, 6,018 points; the
    band jk=23..60 is anchored here for the first time) + the linear
    bookkeeping decomposition (Lemma BR + Lemma BK, the latter fully
    symbolic in (t, jk)).
(2) The published thresholds j=17..20 (q* = 4849732/10223692/
    21495893/45088863) and cross(19..22) (4587588/9699404/20447317/
    42991711): independent Sturm isolation (single real root on
    [jk, oo) inside the declared unit interval), independent
    N-monotonicity (root-free positive on [t*, oo)), independent
    elementary magnitude step (A >= 4^(t-1)/(3t) from the
    max-of-row bound C(2m,m) >= 4^m/(2m+1), exact bigint comparison
    4^(t-1) >= 3t(jk+5)Q(t*)), exact sign checks, and the offset row
    cross(jk) = q*_{jk-2} - 2^(jk-1) (jk=5..22) as integer identities.
    Together these re-derive the full dichotomies of K8145 Theorem A
    (j=17..20) and Theorem B (jk=19..22) without interval log2
    arithmetic and without engine bigint at the decisive points.
(3) Published-table regressions (K8088 NUM_P_14/CROSS_P_16, K8142
    NUM_P_15/CROSS_P_17, K8144 NUM_P_16/CROSS_P_18/Q_18) and the
    constants -19/-13 (jk=16), -20/-14 (jk=17), -21/-15 (jk=18) as
    instances of -(jk+-3).

Gates (fail-closed):
  V1  per-jk end-to-end symbolic identity, jk=2..40, both families
      (factorial-ratio forms, ALL t at each jk).
  V2  numeric engine identity, jk=2..60 x t=jk..jk+50 (6,018 points,
      exact Fraction; jk=23..60 anchored for the first time).
  V3  published-table regression (K8088/K8142/K8144) + constants.
  V4  bookkeeping identities, fully symbolic in (t, jk).
  V5  Lemma BR (the six Pascal-type quotient identities = publishing
      lane's L1-L6): facts (1)-(4) symbolic in t; (5),(6) symbolic per
      jk=2..40; all six exact-integer jk=2..60 x t=jk..jk+30.
  V6  Q_{jk} == K8076 closed form for both families, jk=2..60.
  V7  jk=19..22 derived tables grid-verified vs engine (t=jk..jk+50).
  V8  independent threshold re-verification: j=13..20 (num) and
      jk=17..22 (cross) Sturm isolation + N-monotonicity + elementary
      magnitude + exact signs + offset row jk=5..22 + threshold row
      j=1..20 consistency.
"""
import json
import os
import sys
sys.set_int_max_str_digits(0)
from fractions import Fraction
from math import comb as _math_comb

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

# ---------------- engine (same convention as the published kits) ------
def raw_S(p, q):
    tv = q - 1
    k = sum(p)
    D = [r for r in p if r <= tv - 1]
    h = sum(1 for r in p if r == tv)
    caps = sum(2*comb(k-ri, tv) + ri*comb(k-ri, tv-1) - 2*h for ri in D)
    return caps + sum(D)

def comb(n, k):
    return _math_comb(n, k)

def Phi3(tv):
    return 2*comb(2*tv-2, tv) + (tv-1)*comb(2*tv-2, tv-1) + (tv-1)

def defic_profile(x, y, q, w=3):
    tv = q - 1
    return tuple(sorted([tv-x, tv-y] + [tv]*(w-2)))

# ---------------- generic derivation (kit convention) -----------------
t_sym, jk_sym = sp.symbols('t jk', integer=True, positive=True)

def ff(expr, m):
    if m == 0:
        return sp.Integer(1)
    return FF(expr, m)

def derive_R(jk, family):
    n = jk - 2
    if family == "num":
        R = (2*(2*t_sym-1)/(t_sym-1) + (t_sym-jk)*(2*t_sym-1)/(t_sym-1)
             + 2*ff(t_sym-2, n)/ff(2*t_sym-2, n)
             + t_sym*ff(t_sym-1, n)/ff(2*t_sym-2, n) - (4+2*t_sym))
    else:
        R = (-2 + (6-t_sym-jk)*t_sym/(t_sym-1) + (t_sym-jk)
             + 2*ff(t_sym-2, n)/ff(2*t_sym-2, n)
             + (t_sym-1)*t_sym*ff(t_sym-2, n-1)/ff(2*t_sym-2, n))
    return sp.cancel(R)

def derive_PQ(jk, family):
    R = derive_R(jk, family)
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

def pev(coeffs, x):
    r = 0
    for c in coeffs:
        r = r*x + c
    return r

def bfr(a, c):
    """binomial(a, c) as an exact factorial ratio."""
    return sp.factorial(a)/(sp.factorial(c)*sp.factorial(a-c))

def ffr(x, k):
    """FF(x, k) as an exact factorial ratio (k integer >= 0)."""
    if k == 0:
        return sp.Integer(1)
    return sp.factorial(x)/sp.factorial(x-k)

def N_of(Qe):
    return sp.expand(2*t_sym*(2*t_sym-1)*Qe
                     - (t_sym-1)*(t_sym+1)*Qe.subs(t_sym, t_sym+1))

def count_roots(expr, a, b):
    return int(sp.polys.polytools.count_roots(expr, a, b))

# ---------------- published regression tables --------------------------
NUM_P_16 = [1, -2293859, 93065340, -1609991886, 15502634133, -90931869651,
            333855767510, -757410754204, 1003484117016, -677856175200,
            158789030400]
CROSS_P_18 = [1, -2162787, 87822460, -1520993998, 14667705493, -86213490643,
              317476027350, -723472354972, 965352732696, -660212949600,
              158789030400]
Q_18 = [65536, -2686976, 47120384, -461963264, 2776653824, -10549059584,
        25159069696, -36034891776, 27887304960, -8821612800]
NUM_P_15 = [1, -1081427, 34687822, -464368310, 3364778809, -14298961523,
            36016044168, -51443810820, 36617566320, -8821612800]
CROSS_P_17 = [1, -1015891, 32623438, -437416630, 3176403769, -13540959859,
              34269188232, -49322886660, 35579729520, -8821612800]
NUM_P_14 = [1, -507980, 16296308, -218206226, 1581563039, -6723527930,
            16942471132, -24207996984, 17228282400, -4151347200]
CROSS_P_16 = [1, -475212, 15264116, -204730386, 1487375519, -6344527098,
              16069043164, -23147534904, 16709364000, -4151347200]

# published threshold / cross rows (K8062..K8145)
QSTAR = {1: 10, 2: 28, 3: 73, 4: 179, 5: 421, 6: 967, 7: 2186, 8: 4878,
         9: 10770, 10: 23574, 11: 51227, 12: 110625, 13: 237607,
         14: 507949, 15: 1081396, 16: 2293820, 17: 4849732,
         18: 10223692, 19: 21495893, 20: 45088863}
TSTAR = {k: v - 1 for k, v in QSTAR.items()}
CROSS_ROW = {4: 20, 5: 57, 6: 147, 7: 357, 8: 839, 9: 1930, 10: 4366,
             11: 9746, 12: 21526, 13: 47131, 14: 102433, 15: 221223,
             16: 475181, 17: 1015860, 18: 2162748, 19: 4587588,
             20: 9699404, 21: 20447317, 22: 42991711}
TC = {jk: TSTAR[jk-2] - 2**(jk-1) for jk in range(5, 23)}

JK_SYMB = range(2, 41)   # symbolic gate band
JK_NUM = range(2, 61)    # numeric anchoring band
report = {"gates": {}}

# ---------------- V1: per-jk end-to-end symbolic identity --------------
n = {"checked": 0, "bad": 0}
for jk in JK_SYMB:
    k = jk - 2
    A_f = bfr(2*t_sym-2, t_sym-2)
    for family, const in (("num", jk + 3), ("cross", jk - 3)):
        if family == "num":
            R = (2*(2*t_sym-1)/(t_sym-1)
                 + (t_sym-jk)*(2*t_sym-1)/(t_sym-1)
                 + 2*ffr(t_sym-2, k)/ffr(2*t_sym-2, k)
                 + t_sym*ffr(t_sym-1, k)/ffr(2*t_sym-2, k) - (4+2*t_sym))
        else:
            R = (-2 + (6-t_sym-jk)*t_sym/(t_sym-1) + (t_sym-jk)
                 + 2*ffr(t_sym-2, k)/ffr(2*t_sym-2, k)
                 + (t_sym-1)*t_sym*ffr(t_sym-2, k-1)/ffr(2*t_sym-2, k))
        eng = (2*bfr(2*t_sym-1, t_sym)
               + (t_sym-jk)*bfr(2*t_sym-1, t_sym-1)
               + 2*bfr(2*t_sym-jk, t_sym)
               + (t_sym-1)*bfr(2*t_sym-jk, t_sym-1)
               - 4 + (t_sym-jk) + (t_sym-1))
        if family == "num":
            eng = eng - 2*(2*bfr(2*t_sym-2, t_sym)
                           + (t_sym-1)*bfr(2*t_sym-2, t_sym-1) + (t_sym-1))
        else:
            eng = eng - (4*bfr(2*t_sym-2, t_sym)
                        + 2*(t_sym-2)*bfr(2*t_sym-2, t_sym-1)
                        - 4 + 2*(t_sym-2))
        diff = sp.simplify(eng - (A_f*R - const))
        n["checked"] += 1
        if diff != 0:
            n["bad"] += 1
            print("V1 fail", jk, family)
gate("V1 per-jk end-to-end symbolic identity (factorial-ratio forms, "
     "ALL t), jk=2..40, both families", n["bad"] == 0,
     f"{n['checked']} identities, {n['bad']} bad")
report["gates"]["V1"] = n

# ---------------- V2: numeric engine identity --------------------------
n = {"checked": 0, "bad": 0}
pq_cache = {}
for jk in JK_NUM:
    Pn, Qn = derive_PQ(jk, "num")
    Pc, Qc = derive_PQ(jk, "cross")
    pq_cache[jk] = ([int(c) for c in Pn.all_coeffs()],
                    [int(c) for c in Qn.all_coeffs()],
                    [int(c) for c in Pc.all_coeffs()],
                    [int(c) for c in Qc.all_coeffs()])
    Pnc, Qnc, Pcc, Qcc = pq_cache[jk]
    for tv in range(jk, jk + 51):
        q = tv + 1
        A = comb(2*tv-2, tv-2)
        num_eng = raw_S(defic_profile(jk, 1, q, 3), q) - 2*Phi3(tv)
        d_eng = (raw_S(defic_profile(jk, 1, q, 3), q)
                 - raw_S(defic_profile(2, 2, q, 3), q))
        val_n = Fraction(A) * Fraction(pev(Pnc, tv), pev(Qnc, tv)) - (jk + 3)
        val_c = Fraction(A) * Fraction(pev(Pcc, tv), pev(Qcc, tv)) - (jk - 3)
        n["checked"] += 2
        if val_n != num_eng or val_c != d_eng:
            n["bad"] += 1
            print("V2 fail", jk, tv)
gate("V2 numeric engine identity, jk=2..60 x t=jk..jk+50, exact "
     "Fraction, num and Delta (jk=23..60 anchored for the first time)",
     n["bad"] == 0, f"{n['checked']} pts, {n['bad']} bad")
report["gates"]["V2"] = n

# ---------------- V3: published-table regression -----------------------
n = {"checked": 0, "bad": 0}
reg = {(16, "num"): NUM_P_14, (16, "cross"): CROSS_P_16,
       (17, "num"): NUM_P_15, (17, "cross"): CROSS_P_17,
       (18, "num"): NUM_P_16, (18, "cross"): CROSS_P_18}
for (jk, family), table in reg.items():
    P, Q = derive_PQ(jk, family)
    ok = [int(c) for c in P.all_coeffs()] == table
    n["checked"] += 1
    if not ok:
        n["bad"] += 1
        print("V3 fail", jk, family)
ok_q18 = pq_cache[18][1] == Q_18
n["checked"] += 1
if not ok_q18:
    n["bad"] += 1
    print("V3 fail Q_18")
gate("V3 published-table regression: NUM_P_14/CROSS_P_16 (K8088), "
     "NUM_P_15/CROSS_P_17 (K8142), NUM_P_16/CROSS_P_18 + Q_18 (K8144); "
     "constants -19/-13, -20/-14, -21/-15 are the -(jk+-3) instances",
     n["bad"] == 0, f"{n['checked']} tables, {n['bad']} bad")
report["gates"]["V3"] = n

# ---------------- V4: bookkeeping, fully symbolic in (t, jk) -----------
n = {"checked": 0, "bad": 0}
res_num = sp.expand(-4 + (t_sym-jk_sym) + (t_sym-1) - 2*(t_sym-1))
res_cro = sp.expand(-4 + (t_sym-jk_sym) + (t_sym-1) + 4 - 2*(t_sym-2))
ok = (sp.expand(res_num + (jk_sym + 3)) == 0
      and sp.expand(res_cro + (jk_sym - 3)) == 0)
n["checked"] = 2
if not ok:
    n["bad"] = 2
gate("V4 bookkeeping identities, fully symbolic in (t, jk): A-free "
     "residues == -(jk+3) and -(jk-3) identically", n["bad"] == 0,
     f"{n['checked']} identities, {n['bad']} bad")
report["gates"]["V4"] = n

# ---------------- V5: Lemma BR (= publishing lane L1-L6) --------------
n = {"checked": 0, "bad": 0}
A_f = bfr(2*t_sym-2, t_sym-2)
f1 = sp.simplify(bfr(2*t_sym-2, t_sym) - A_f)
f2 = sp.simplify(bfr(2*t_sym-2, t_sym-1) - A_f*t_sym/(t_sym-1))
f3 = sp.simplify(bfr(2*t_sym-1, t_sym) - A_f*(2*t_sym-1)/(t_sym-1))
f4 = sp.simplify(bfr(2*t_sym-1, t_sym-1) - bfr(2*t_sym-1, t_sym))
n["checked"] += 4
if not (f1 == 0 and f2 == 0 and f3 == 0 and f4 == 0):
    n["bad"] += 4
    print("V5 symbolic fail facts 1-4")
for jk in JK_SYMB:
    k = jk - 2
    lhs5 = bfr(2*t_sym-jk, t_sym)
    rhs5 = A_f * ffr(t_sym-2, k)/ffr(2*t_sym-2, k)
    lhs6 = bfr(2*t_sym-jk, t_sym-1)
    rhs6 = A_f * t_sym * ffr(t_sym-1, k)/((t_sym-1)*ffr(2*t_sym-2, k))
    d5 = sp.simplify(lhs5 - rhs5)
    d6 = sp.simplify(lhs6 - rhs6)
    n["checked"] += 2
    if d5 != 0 or d6 != 0:
        n["bad"] += 1
        print("V5 symbolic fail", jk)
for jk in JK_NUM:
    k = jk - 2
    for tv in range(jk, jk + 31):
        A = comb(2*tv-2, tv-2)
        c1 = comb(2*tv-2, tv) == A
        c2 = comb(2*tv-2, tv-1) == A*tv//(tv-1)
        c3 = comb(2*tv-1, tv) == A*(2*tv-1)//(tv-1)
        c4 = comb(2*tv-1, tv-1) == comb(2*tv-1, tv)
        FFn = 1
        for j in range(k):
            FFn *= (tv-2-j)
        FFd = 1
        for j in range(k):
            FFd *= (2*tv-2-j)
        FFm = 1
        for j in range(k):
            FFm *= (tv-1-j)
        c5 = comb(2*tv-jk, tv) == A*FFn//FFd
        c6 = comb(2*tv-jk, tv-1) == A*tv*FFm//((tv-1)*FFd)
        n["checked"] += 6
        if not (c1 and c2 and c3 and c4 and c5 and c6):
            n["bad"] += 1
            print("V5 numeric fail", jk, tv)
gate("V5 Lemma BR (= publishing lane L1-L6): facts (1)-(4) symbolic in "
     "t; (5),(6) symbolic per jk=2..40; all six exact-integer "
     "jk=2..60 x t=jk..jk+30", n["bad"] == 0,
     f"{n['checked']} checks, {n['bad']} bad")
report["gates"]["V5"] = n

# ---------------- V6: Q closed form (K8076) ----------------------------
n = {"checked": 0, "bad": 0}
for jk in JK_NUM:
    k = jk - 2
    Qc = closed_Q(jk)
    Qc_coeffs = [int(c) for c in sp.Poly(Qc, t_sym).all_coeffs()]
    lc_expect = 2**(int(sp.ceiling(sp.Rational(k, 2))) + k // 2)
    ok = (pq_cache[jk][1] == Qc_coeffs and pq_cache[jk][3] == Qc_coeffs
          and sp.Poly(Qc, t_sym).LC() == lc_expect)
    n["checked"] += 1
    if not ok:
        n["bad"] += 1
        print("V6 fail", jk)
gate("V6 Q_{jk} == K8076 closed form for both families, jk=2..60, "
     "LC = 2^(ceil(n/2)+floor(n/2))", n["bad"] == 0,
     f"{n['checked']} jk, {n['bad']} bad")
report["gates"]["V6"] = n

# ---------------- V7: jk=19..22 derived tables vs engine ---------------
n = {"checked": 0, "bad": 0}
tables = {}
for jk in (19, 20, 21, 22):
    Pn, Qn = derive_PQ(jk, "num")
    Pc, Qc = derive_PQ(jk, "cross")
    Pnc = [int(c) for c in Pn.all_coeffs()]
    Qnc = [int(c) for c in Qn.all_coeffs()]
    Pcc = [int(c) for c in Pc.all_coeffs()]
    Qcc = [int(c) for c in Qc.all_coeffs()]
    tables[f"NUM_P_{jk-2}"] = Pnc
    tables[f"CROSS_P_{jk}"] = Pcc
    tables[f"Q_{jk}"] = Qnc
    for tv in range(jk, jk + 51):
        q = tv + 1
        A = comb(2*tv-2, tv-2)
        num_eng = raw_S(defic_profile(jk, 1, q, 3), q) - 2*Phi3(tv)
        d_eng = (raw_S(defic_profile(jk, 1, q, 3), q)
                 - raw_S(defic_profile(2, 2, q, 3), q))
        val_n = Fraction(A) * Fraction(pev(Pnc, tv), pev(Qnc, tv)) - (jk + 3)
        val_c = Fraction(A) * Fraction(pev(Pcc, tv), pev(Qcc, tv)) - (jk - 3)
        n["checked"] += 2
        if val_n != num_eng or val_c != d_eng:
            n["bad"] += 1
            print("V7 fail", jk, tv)
gate("V7 jk=19..22 derived tables grid-verified vs engine "
     "(t=jk..jk+50, constants -22/-16 .. -25/-19)", n["bad"] == 0,
     f"{n['checked']} pts, {n['bad']} bad")
report["gates"]["V7"] = n
report["jk19_22_tables"] = tables

# ---------------- V8: independent threshold re-verification ----------
n = {"checked": 0, "bad": 0}
def v8_check(jk, family, decisive, need_mag):
    """Full independent dichotomy re-verification for one (jk, family).

    decisive: published t* (num) or tc (cross).
    need_mag: jk+5 (num) / jk-1 (cross) magnitude target for A/Q.
    Returns True iff every step passes."""
    P, Q = derive_PQ(jk, family)
    pe = P.as_expr()
    qe = Q.as_expr()
    ok = True
    # (a) Sturm: exactly one real root on [jk, oo), inside (d-1, d)
    r_all = count_roots(pe, jk, sp.oo)
    r_mid = count_roots(pe, decisive-1, decisive)
    ok = ok and (r_all == 1 and r_mid == 1)
    # (b) exact signs at integers: P(jk) < 0, P(d) > 0 (monic: |P| >= 1)
    ok = ok and (pe.subs(t_sym, jk) < 0) and (pe.subs(t_sym, decisive) > 0)
    # (c) N-monotonicity: A/Q strictly increasing on [d, oo)
    N = N_of(qe)
    n_free = count_roots(N, decisive, sp.oo)
    ok = ok and (n_free == 0) and (N.subs(t_sym, decisive) > 0)
    # (d) elementary magnitude at the decisive point:
    #     A >= 4^(t-1)/(3t)  (max-of-row bound), so it suffices that
    #     4^(t-1) >= 3t*(need_mag)*Q(t)  as an exact integer comparison.
    Qd = pev([int(c) for c in Q.all_coeffs()], decisive)
    ok = ok and ((1 << (2*(decisive-1))) >= 3*decisive*need_mag*Qd)
    return ok

for j in range(13, 21):            # num family, j=13..20 (13..16 regressions)
    jk = j + 2
    ok = v8_check(jk, "num", TSTAR[j], jk + 5)
    n["checked"] += 1
    if not ok:
        n["bad"] += 1
        print("V8 num fail j=", j)
for jk in range(17, 23):           # cross family, jk=17..22 (17,18 regressions)
    ok = v8_check(jk, "cross", TC[jk], jk - 1)
    n["checked"] += 1
    if not ok:
        n["bad"] += 1
        print("V8 cross fail jk=", jk)
# offset row + threshold row consistency (integer identities)
row_ok = all(QSTAR[jk-2] - 2**(jk-1) == c for jk, c in CROSS_ROW.items())
row_ok = row_ok and all(TC[jk] == TSTAR[jk-2] - 2**(jk-1) for jk in range(5, 23))
thr_ok = all(QSTAR[j+1] > 2*QSTAR[j] for j in range(1, 20))
n["checked"] += 2
if not row_ok:
    n["bad"] += 1
    print("V8 offset row fail")
if not thr_ok:
    n["bad"] += 1
    print("V8 threshold row monotonicity fail")
gate("V8 independent threshold re-verification: Sturm isolation + exact "
     "signs + N-monotonicity + elementary magnitude (max-of-row bound, "
     "exact bigint) for j=13..20 (num) and jk=17..22 (cross); offset row "
     "jk=5..22 and threshold row j=1..20 consistency", n["bad"] == 0,
     f"{n['checked']} checks, {n['bad']} bad")
report["gates"]["V8"] = n

all_pass = len(fails) == 0
report["all_pass"] = all_pass
report["fails"] = fails
out_path = os.path.join(OUT_DIR, "uac_independent_verification.json")
with open(out_path, "w") as f:
    json.dump(report, f, indent=1, ensure_ascii=False)
print()
print("ALL GATES PASS" if all_pass else "GATES FAILED")
sys.exit(0 if all_pass else 1)
