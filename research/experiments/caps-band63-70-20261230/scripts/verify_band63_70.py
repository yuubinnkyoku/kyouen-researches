#!/usr/bin/env python3
"""CAPS band extension kit: engine-level threshold rows j=61..68 + cross(63..70)
(kit caps-band63-70-20261230, fast lane 2026-12-30).
Extends the engine-verified offset band past K8155 (jk=61,62): the offset
identity tc(jk) = t*_{jk-2} - 2^(jk-1) is now engine-verified at jk=63..70.
K8156 (Lemma U / Theorem 2) made the ROOT-level offset a theorem for all
jk >= 4, but its engine-level reading is conditioned on the verified
root<->engine correspondence (ceil(r_n) = t*_{jk-2}, ceil(r_c) = cross(jk)-1),
which was verified only for jk <= 62 (K8089/K8145/K8151/K8155). This kit
extends that correspondence to jk <= 70.

THEOREM A (K8062 Theorem W* machinery extended to j=61..68, w=3). For each
j in {61..68}, rung (j+2,1) = profile (t-j-2, t-1, t) exceeds Phi(3) iff
q >= q*_j, with t*_j = q*_j - 1 = smallest integer t >= jk (= j+2) with
P_j(t) > 0. All 8 values are NEW at engine level (K8156 Theorem 2 gives
root-level closed forms but no exact integers; K8155 stopped at j=59,60).

THEOREM B (cross(jk) for jk=63..70, w=3). Delta_jk = S(jk,1) - S(2,2)
satisfies Delta_jk <= -2 for t in [jk, tc(jk)) and Delta_jk >= 2 for
t >= tc(jk), tc(jk) = cross(jk) - 1. Engine-level offset identity
cross(jk) = q*_{jk-2} - 2^(jk-1) verified for jk = 63..70: together with
the published bands jk = 5..60 (K8062..K8151) and jk = 61..62 (K8155),
the engine-level offset identity is now verified for jk = 5..70.

COROLLARY (w=3 winner map, blocks 61..68). On block j = [q*_{j-1}, q*_j)
the ladder side B(j+2,1) wins below Phi(3) on [q*_{j-1}, cross(j+2)) and
the main diagonal B(2,2) wins on [cross(j+2), q*_j). The w=3
below-Phi(3) winner map is now explicit for all q <= q*_68 - 1
(~3.6e22; previously q <= 1.4e20, K8155).

G10 (new gate, K8156 Theorem 2 consistency at the new rows). The 2^-130
bisection intervals for delta_jk (num family) and eps_jk must lie inside
the K8156 universal closed-form envelopes
  delta_num = (jk+2)/(2jk-1) +- R,  eps = 2(jk+2)/((2jk-3)(2jk-1)) +- 2R,
  R = 178 jk^3 / 2^(jk-1),
at jk = 63..70: an independent engine-level verification of the universal
theorem at full precision (interval width 2^-130 ~ 1e-39 << R ~ 1e-12),
on rows past the K8156 U4b root-level bisection band (61..70).

Identity level: num_jk = A*P/Q - (jk+3) and Delta_jk = A*P/Q - (jk-3)
for ALL (t, jk) is the published all-jk symbolic identity theorem
(K8145 G1b); this kit re-verifies it symbolically (self-contained) and
ties the closed form to the engine by integer samples at jk=63..70.

Dichotomy proof per (jk, family) - same logical structure as
K8062/K8142/K8144/K8145/K8151/K8155, with the decisive integer located by
an independent doubling+bisection search on the monic integer polynomial P
(validated by the Sturm single-root gate), and the exact-bigint magnitude
step replaced by the rigorous interval log2 lower bound:
  G2  Sturm: P has exactly one real root in [jk, oo); P(jk) < 0;
      root isolated inside the located unit interval (t*-1, t*);
      P monic, so P <= -1 at integers left of the root, P >= 1 right.
  G3  N := 2t(2t-1)Q - (t-1)(t+1)Q(t+1) root-free positive on
      [t*, oo)  =>  A/Q strictly increasing past the decisive point.
  G4  Interval magnitude: A(t*)/Q(t*) >= jk+5 (num) / >= jk-1 (cross)
      via C(2m,m) >= 4^m/(2 sqrt m) (induction step verified symbolically)
      and Q <= 2^(ceil(n/2)+n/2) t^(n/2+1), all-integer log2 arithmetic.
  G5  Dichotomy: below root P <= -1 => num <= -A/Q - (jk+3) <= -1,
      Delta <= -(jk-3) <= -2; above root P >= 1 => num >= A/Q - (jk+3)
      >= 2, Delta >= A/Q - (jk-3) >= 2 (by G3+G4).
  G6  Offset: tc(jk) == t*_{jk-2} - 2^(jk-1) (exact integers, both sides
      located independently) + eps_jk = (r_n - r_c) - 2^(jk-1) in (0,1)
      with frac(r_c) + eps < 1 (2^-130 rational bisection) + delta_jk in
      (1/2, 2/3) data + full-row offset regression jk = 5..70.
  G7  Winner-map blocks 61..68: cross(j+2) strictly inside block j.
  G8  Full rows: threshold j=1..68 (60 published + 8 new), cross
      jk=4..70 (58 published + 8 new), strict monotonicity, growth > 2,
      published regression (K8145 rows + K8155 rows).
  G9  Cross-kit regression: engine rows jk=23..60 equal the K8089
      root-level rows; jk=61,62 equal the K8155 published engine rows.
  G10 K8156 Theorem 2 closed-form envelopes contain the measured
      delta/eps intervals at jk=63..70.

Checkpoint design: per-jk records are appended to
output/band63_70_checkpoint.json so the run can be split across
processes (each `--max-seconds N` invocation resumes where the last
one stopped). The final report is written once every jk is done.
All gates fail-closed.
"""
import json
import os
import sys
import time

from fractions import Fraction
from math import comb as _math_comb
import sympy as sp
from sympy.functions.combinatorial.factorials import FallingFactorial as FF

HERE = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.path.join(HERE, "..", "output")
os.makedirs(OUT_DIR, exist_ok=True)
CKPT = os.path.join(OUT_DIR, "band63_70_checkpoint.json")
FINAL = os.path.join(OUT_DIR, "band63_70_verification.json")

MAX_SECONDS = 240.0
if "--max-seconds" in sys.argv:
    MAX_SECONDS = float(sys.argv[sys.argv.index("--max-seconds") + 1])
t_start = time.time()

fails = []


def gate(name, ok, detail=""):
    status = "PASS" if ok else "FAIL"
    print(f"[{status}] {name} ({detail})", flush=True)
    if not ok:
        fails.append(name)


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


def bl2(x):
    return int(x).bit_length()


def log2_A_lower(tv):
    m = tv - 1
    return 2*(tv-1) - 2 - (bl2(m) + 1) // 2 - 1


def log2_Q_upper(tv, jk):
    n_ = jk - 2
    return int(sp.ceiling(sp.Rational(n_, 2))) + n_ // 2 + (n_ // 2 + 1) * bl2(tv)


def refine(expr, lo, hi, bits=130):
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


# ---------------- published rows (K8062..K8155) ----------------
QSTAR_PUB = {1: 10, 2: 28, 3: 73, 4: 179, 5: 421, 6: 967, 7: 2186, 8: 4878,
             9: 10770, 10: 23574, 11: 51227, 12: 110625, 13: 237607,
             14: 507949, 15: 1081396, 16: 2293820,
             17: 4849732, 18: 10223692, 19: 21495893, 20: 45088863,
             21: 94371945, 22: 197132403, 23: 411041918, 24: 855638154, 25: 1778385046, 26: 3690987682, 27: 7650410671, 28: 15837692093, 29: 32749125835, 30: 67645735129, 31: 139586437352, 32: 287762809080, 33: 592705487112, 34: 1219770712344, 35: 2508260901161, 36: 5153960755515, 37: 10582799417677, 38: 21715354648927, 39: 44530220925298, 40: 91259465105798, 41: 186916976722330, 42: 382630046466478, 43: 782852278976963, 44: 1600888930042329, 45: 3272146604261871, 46: 6685030696878597, 47: 13651536370467356, 48: 27866022694355508, 49: 56857945295553100, 50: 115967690404790884, 51: 236438980436951677, 52: 481885160128643735, 53: 981784718766768817, 54: 1999598234552500939, 55: 4071254063142929126, 56: 8286623314361713410, 57: 16861477004875137822, 58: 34299414762053698362,
             59: 69751751028714242903, 60: 141809345066642178933}
CROSS_PUB = {4: 20, 5: 57, 6: 147, 7: 357, 8: 839, 9: 1930, 10: 4366,
             11: 9746, 12: 21526, 13: 47131, 14: 102433, 15: 221223,
             16: 475181, 17: 1015860, 18: 2162748,
             19: 4587588, 20: 9699404, 21: 20447317, 22: 42991711,
             23: 90177641, 24: 188743795, 25: 394264702, 26: 822083722, 27: 1711276182, 28: 3556769954, 29: 7381975215, 30: 15300821181, 31: 31675384011, 32: 65498251481, 33: 135291470056, 34: 279172874488, 35: 575525617928, 36: 1185410973976, 37: 2439541424425, 38: 5016521802043, 39: 10307921510733, 40: 21165598835039, 41: 43430709297522, 42: 89060441850246, 43: 182518930211226, 44: 373833953444270, 45: 765260092932547, 46: 1565704557953497, 47: 3201777860084207, 48: 6544293208523269, 49: 13370061393756700, 50: 27303072740934196, 51: 55732045388710476, 52: 113715890591105636, 53: 231935380809581181, 54: 472877960873902743, 55: 963770320257286833, 56: 1963569437533536971, 57: 3999196469105001190, 58: 8142508126285857538, 59: 16573246628723426078, 60: 33722954009750274874,
             61: 68598829524107395927, 62: 139503502057428484981}
NUM_P_16 = [1, -2293859, 93065340, -1609991886, 15502634133, -90931869651,
            333855767510, -757410754204, 1003484117016, -677856175200,
            158789030400]
CROSS_P_18 = [1, -2162787, 87822460, -1520993998, 14667705493, -86213490643,
              317476027350, -723472354972, 965352732696, -660212949600,
              158789030400]

# K8089 published root-level rows (caps-cross-offset-20261229 output,
# jk=23..60): T = ceil(r_n) = root-level t*_{jk-2}, tc = ceil(r_c).
K8089_ROOT = {23: (94371944, 90177640),
              24: (197132402, 188743794),
              25: (411041917, 394264701),
              26: (855638153, 822083721),
              27: (1778385045, 1711276181),
              28: (3690987681, 3556769953),
              29: (7650410670, 7381975214),
              30: (15837692092, 15300821180),
              31: (32749125834, 31675384010),
              32: (67645735128, 65498251480),
              33: (139586437351, 135291470055),
              34: (287762809079, 279172874487),
              35: (592705487111, 575525617927),
              36: (1219770712343, 1185410973975),
              37: (2508260901160, 2439541424424),
              38: (5153960755514, 5016521802042),
              39: (10582799417676, 10307921510732),
              40: (21715354648926, 21165598835038),
              41: (44530220925297, 43430709297521),
              42: (91259465105797, 89060441850245),
              43: (186916976722329, 182518930211225),
              44: (382630046466477, 373833953444269),
              45: (782852278976962, 765260092932546),
              46: (1600888930042328, 1565704557953496),
              47: (3272146604261870, 3201777860084206),
              48: (6685030696878596, 6544293208523268),
              49: (13651536370467355, 13370061393756699),
              50: (27866022694355507, 27303072740934195),
              51: (56857945295553099, 55732045388710475),
              52: (115967690404790883, 113715890591105635),
              53: (236438980436951676, 231935380809581180),
              54: (481885160128643734, 472877960873902742),
              55: (981784718766768816, 963770320257286832),
              56: (1999598234552500938, 1963569437533536970),
              57: (4071254063142929125, 3999196469105001189),
              58: (8286623314361713409, 8142508126285857537),
              59: (16861477004875137821, 16573246628723426077),
              60: (34299414762053698361, 33722954009750274873)}

# K8155 published engine rows (caps-band61-62-20261230 output):
# q*_j = t*_{j+2} + 1, cross(jk) = tc(jk) + 1.
K8155_TSTAR = {59: 69751751028714242902, 60: 141809345066642178932}
K8155_TC = {61: 68598829524107395926, 62: 139503502057428484980}

JK_NEW = list(range(63, 71))
J_NEW = list(range(61, 69))

# ---------------- checkpoint ----------------
if os.path.exists(CKPT):
    with open(CKPT) as f:
        CK = json.load(f)
else:
    CK = {"per_jk": {}, "g1b": None, "lemma_c": None}

PQ_CACHE = {}


def get_PQ(jk, family):
    key = (jk, family)
    if key not in PQ_CACHE:
        PQ_CACHE[key] = derive_PQ(jk, family)
    return PQ_CACHE[key]


def smallest_positive_integer(jk, family):
    """Smallest integer t >= jk with P(t) > 0, via doubling + bisection.
    Validated by the G2 single-root gate (P < 0 on [jk, root), > 0 after)."""
    P, _ = get_PQ(jk, family)
    coeffs = [int(c) for c in P.all_coeffs()]
    hi = jk
    while pev(coeffs, hi) <= 0:
        hi = hi * 2 + 1
    lo = jk
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if pev(coeffs, mid) <= 0:
            lo = mid
        else:
            hi = mid
    return hi


def process_jk(jk):
    """All per-jk work: G1 samples/tables/product-form, decisive-integer
    location, G2, G3, G4, G5, G6 (offset + eps + delta). Returns record."""
    rec = {"jk": jk, "checks": 0, "bad": 0}
    Pn, Qn = get_PQ(jk, "num")
    Pc, Qc = get_PQ(jk, "cross")
    Pnc = [int(c) for c in Pn.all_coeffs()]
    Qnc = [int(c) for c in Qn.all_coeffs()]
    Pcc = [int(c) for c in Pc.all_coeffs()]
    Qcc = [int(c) for c in Qc.all_coeffs()]
    # G1 engine identity samples (20 pts x 2 families)
    for tv in range(jk + 1, jk + 21):
        q = tv + 1
        A = comb(2*tv-2, tv-2)
        num_eng = raw_S(defic_profile(jk, 1, q, 3), q) - 2*Phi3(tv)
        d_eng = (raw_S(defic_profile(jk, 1, q, 3), q)
                 - raw_S(defic_profile(2, 2, q, 3), q))
        v1 = Fraction(A) * Fraction(pev(Pnc, tv), pev(Qnc, tv)) - (jk + 3)
        v2 = Fraction(A) * Fraction(pev(Pcc, tv), pev(Qcc, tv)) - (jk - 3)
        rec["checks"] += 2
        if v1 != num_eng:
            rec["bad"] += 1
            print("G1 num identity fail", jk, tv, flush=True)
        if v2 != d_eng:
            rec["bad"] += 1
            print("G1 cross identity fail", jk, tv, flush=True)
    # tables: monic, degree, closed-form Q, LC(Q)
    n_ = jk - 2
    Qcl = closed_Q(jk)
    tab_ok = (Pn.LC() == 1 and Pn.degree() == jk // 2 + 1
              and Pc.LC() == 1 and Pc.degree() == jk // 2 + 1
              and sp.expand(Qn.as_expr() - Qcl) == 0
              and sp.expand(Qc.as_expr() - Qcl) == 0
              and sp.Poly(Qcl, t_sym).LC() == 2**(int(sp.ceiling(sp.Rational(n_, 2))) + n_ // 2))
    rec["checks"] += 6
    if not tab_ok:
        rec["bad"] += 1
        print("G1 tables fail", jk, flush=True)
    # K8080 product form
    okn = sp.expand(product_form_P(jk, "num") - Pn.as_expr()) == 0
    okc = sp.expand(product_form_P(jk, "cross") - Pc.as_expr()) == 0
    rec["checks"] += 2
    if not (okn and okc):
        rec["bad"] += 1
        print("G1 product form fail", jk, flush=True)
    # decisive integers (independent)
    tstar = smallest_positive_integer(jk, "num")
    tc = smallest_positive_integer(jk, "cross")
    rec["tstar"] = tstar
    rec["tc"] = tc
    # G2 Sturm
    pen, pec = Pn.as_expr(), Pc.as_expr()
    checks = [
        count_roots(pen, jk, sp.oo) == 1,
        count_roots(pen, tstar - 1, tstar) == 1,
        pen.subs(t_sym, jk) < 0,
        pen.subs(t_sym, tstar) > 0,
        pev(Pnc, tstar - 1) <= 0,
        count_roots(pec, jk, sp.oo) == 1,
        count_roots(pec, tc - 1, tc) == 1,
        pec.subs(t_sym, jk) < 0,
        pec.subs(t_sym, tc) > 0,
        pev(Pcc, tc - 1) <= 0,
        Pn.LC() == 1, Pc.LC() == 1,
    ]
    rec["checks"] += len(checks)
    if not all(checks):
        rec["bad"] += len(checks)
        print("G2 fail", jk, checks, flush=True)
    # G3 monotonicity
    Nn = N_of(Qn.as_expr())
    Nc = N_of(Qc.as_expr())
    checks = [count_roots(Nn, tstar, sp.oo) == 0, Nn.subs(t_sym, tstar) > 0,
              count_roots(Nc, tc, sp.oo) == 0, Nc.subs(t_sym, tc) > 0]
    rec["checks"] += len(checks)
    if not all(checks):
        rec["bad"] += len(checks)
        print("G3 fail", jk, flush=True)
    # G4 magnitude
    need_n = bl2(jk + 5)
    lb_n = log2_A_lower(tstar) - log2_Q_upper(tstar, jk)
    need_c = bl2(jk - 1)
    lb_c = log2_A_lower(tc) - log2_Q_upper(tc, jk)
    rec["mag"] = {"lb_num": lb_n, "need_num": need_n,
                  "lb_cross": lb_c, "need_cross": need_c}
    rec["checks"] += 2
    if not (lb_n >= need_n and lb_c >= need_c):
        rec["bad"] += 2
        print("G4 magnitude fail", jk, flush=True)
    # G5 arithmetic
    cn, cc = jk + 3, jk - 3
    checks = [cn >= 4, cc >= 16, cn + 2 <= 2**bl2(cn + 2), cc + 2 <= 2**bl2(cc + 2)]
    rec["checks"] += len(checks)
    if not all(checks):
        rec["bad"] += len(checks)
        print("G5 fail", jk, flush=True)
    # G6 offset + eps + delta
    ok_off = (tc == tstar - 2**(jk-1))
    rec["checks"] += 1
    if not ok_off:
        rec["bad"] += 1
        print("G6 OFFSET FAIL at jk =", jk, "tc =", tc,
              "predicted =", tstar - 2**(jk-1), flush=True)
    rn_lo, rn_hi = refine(pen, tstar-1, tstar)
    rc_lo, rc_hi = refine(pec, tc-1, tc)
    eps_lo = (rn_lo - 2**(jk-1)) - rc_hi
    eps_hi = (rn_hi - 2**(jk-1)) - rc_lo
    frac_c_hi = rc_hi - (tc - 1)
    ok_eps = (0 < eps_lo and eps_hi < 1 and eps_lo + frac_c_hi < 1)
    rec["checks"] += 1
    if not ok_eps:
        rec["bad"] += 1
        print("G6 eps fail", jk, float(eps_lo), float(eps_hi), flush=True)
    rec["eps"] = [str(eps_lo), str(eps_hi)]
    sigma = -Pnc[1]
    fl_ = (jk - 2) // 2
    snum = fl_ * (fl_ + 2)
    s_ = sp.Rational(snum, 2)
    d_lo = sigma - s_ - rn_hi
    d_hi = sigma - s_ - rn_lo
    ok_d = (sp.Rational(1, 2) < d_lo and d_hi < sp.Rational(2, 3))
    rec["checks"] += 1
    if not ok_d:
        rec["bad"] += 1
        print("G6 delta out of (1/2,2/3)", jk, float(d_lo), float(d_hi), flush=True)
    rec["delta"] = [str(d_lo), str(d_hi)]
    return rec


def save_ck():
    with open(CKPT, "w") as f:
        json.dump(CK, f, indent=1)


# ---------------- main loop over jk (checkpointed) ----------------
done = 0
for jk in JK_NEW:
    if str(jk) in CK["per_jk"]:
        continue
    if time.time() - t_start > MAX_SECONDS:
        print(f"time budget reached; checkpoint saved after {done} jk this run",
              flush=True)
        save_ck()
        sys.exit(0)
    rec = process_jk(jk)
    CK["per_jk"][str(jk)] = rec
    save_ck()
    done += 1
    print(f"jk={jk} done (t*={rec['tstar']}, tc={rec['tc']}, "
          f"bad={rec['bad']})", flush=True)

# ---------------- one-time global gates ----------------
if CK["lemma_c"] is None:
    m_sym = sp.symbols('m', integer=True, positive=True)
    step_ok = sp.expand((2*m_sym+1)**2 - 4*m_sym*(m_sym+1)) == 1
    base_ok = _math_comb(2, 1) == 2 and 2**1 == 2
    spot_ok = all(_math_comb(2*mm, mm) * 2 * mm >= 4**mm for mm in range(1, 300))
    CK["lemma_c"] = bool(step_ok and base_ok and spot_ok)
    save_ck()

if CK["g1b"] is None:
    n_g1b = {"checked": 0, "bad": 0}
    j_sym = sp.symbols('j', integer=True, positive=True)
    n_sym = j_sym - 2
    A_g = sp.gamma(2*t_sym-1)/(sp.gamma(t_sym-1)*sp.gamma(t_sym+1))

    def binom_g(N, K):
        return sp.gamma(N+1)/(sp.gamma(K+1)*sp.gamma(N-K+1))

    rawS_j = (2*binom_g(2*t_sym-1, t_sym) + (t_sym-j_sym)*binom_g(2*t_sym-1, t_sym-1)
              + 2*binom_g(2*t_sym-j_sym, t_sym)
              + (t_sym-1)*binom_g(2*t_sym-j_sym, t_sym-1) - 4 + (2*t_sym-j_sym-1))
    Phi3x2 = 4*A_g + 2*t_sym*A_g + 2*t_sym - 2
    rawS_2 = (2*(2*binom_g(2*t_sym-2, t_sym) + (t_sym-2)*binom_g(2*t_sym-2, t_sym-1) - 2)
              + (2*t_sym-4))
    R_num_g = (2*(2*t_sym-1)/(t_sym-1) + (t_sym-j_sym)*(2*t_sym-1)/(t_sym-1)
               + 2*ff(t_sym-2, n_sym)/ff(2*t_sym-2, n_sym)
               + t_sym*ff(t_sym-1, n_sym)/ff(2*t_sym-2, n_sym) - (4+2*t_sym))
    R_cross_g = (-2 + (6-t_sym-j_sym)*t_sym/(t_sym-1) + (t_sym-j_sym)
                 + 2*ff(t_sym-2, n_sym)/ff(2*t_sym-2, n_sym)
                 + (t_sym-1)*t_sym*ff(t_sym-2, n_sym-1)/ff(2*t_sym-2, n_sym))
    L5s = sp.simplify(binom_g(2*t_sym-j_sym, t_sym)
                      - A_g*ff(t_sym-2, n_sym).rewrite(sp.gamma)
                      / ff(2*t_sym-2, n_sym).rewrite(sp.gamma))
    if L5s == 0:
        l5_ok = True
    elif isinstance(L5s, sp.Piecewise):
        l5_ok = any(sp.simplify(e) == 0 and c == (t_sym >= 2)
                    for e, c in L5s.args)
    else:
        l5_ok = False
    n_g1b["checked"] += 1
    if not l5_ok:
        n_g1b["bad"] += 1
        print("G1b L5 fail", flush=True)
    L6s = sp.simplify(binom_g(2*t_sym-j_sym, t_sym-1)
                      - A_g*t_sym*ff(t_sym-1, n_sym).rewrite(sp.gamma)
                      / ((t_sym-1)*ff(2*t_sym-2, n_sym).rewrite(sp.gamma)))
    n_g1b["checked"] += 1
    if L6s != 0:
        n_g1b["bad"] += 1
        print("G1b L6 fail", flush=True)
    comp_num = sp.simplify(A_g*R_num_g - (j_sym+3) - (rawS_j - Phi3x2))
    comp_cross = sp.simplify(A_g*R_cross_g - (j_sym-3) - (rawS_j - rawS_2))
    n_g1b["checked"] += 2
    if comp_num != 0:
        n_g1b["bad"] += 1
        print("G1b num composition fail", flush=True)
    if comp_cross != 0:
        n_g1b["bad"] += 1
        print("G1b cross composition fail", flush=True)
    # published polynomial regression (K8144 constants)
    P16r, _ = derive_PQ(18, "num")
    P18r, _ = derive_PQ(18, "cross")
    reg_ok = ([int(c) for c in P16r.all_coeffs()] == NUM_P_16
              and [int(c) for c in P18r.all_coeffs()] == CROSS_P_18)
    n_g1b["checked"] += 1
    if not reg_ok:
        n_g1b["bad"] += 1
        print("G1b published poly regression fail", flush=True)
    CK["g1b"] = n_g1b
    save_ck()

# ---------------- assemble final report ----------------
TSTAR_NEW = {int(k): v["tstar"] for k, v in CK["per_jk"].items()}
TC_NEW = {int(k): v["tc"] for k, v in CK["per_jk"].items()}
QSTAR_ALL = dict(QSTAR_PUB)
for j in J_NEW:
    QSTAR_ALL[j] = TSTAR_NEW[j + 2] + 1
CROSS_ALL = dict(CROSS_PUB)
for jk in JK_NEW:
    CROSS_ALL[jk] = TC_NEW[jk] + 1

report = {"gates": {}, "kit": "caps-band63-70-20261230"}
tot = {"checked": 0, "bad": 0}
for jk in JK_NEW:
    rec = CK["per_jk"][str(jk)]
    tot["checked"] += rec["checks"]
    tot["bad"] += rec["bad"]
tot["checked"] += 4
if not CK["lemma_c"]:
    tot["bad"] += 4
gate("G1 engine identity samples (20 pts x 2 families x jk=63..70, constants "
     "-(jk+3)/-(jk-3)) + tables (monic/degree/closed Q/LC) + K8080 product "
     "form jk=63..70 + Lemma C induction",
     tot["bad"] == 0, f"{tot['checked']} checks, {tot['bad']} bad")
report["gates"]["G1"] = dict(tot)
g1b = CK["g1b"]
gate("G1b all-jk symbolic identity (re-verified, self-contained): num_jk = "
     "A*P/Q - (jk+3), Delta_jk = A*P/Q - (jk-3) for ALL (t, jk) + published "
     "NUM_P_16/CROSS_P_18 regression",
     g1b["bad"] == 0, f"{g1b['checked']} checks, {g1b['bad']} bad")
report["gates"]["G1b"] = dict(g1b)

# G2-G5 summaries from per-jk records
for gname in ("G2", "G3", "G4", "G5"):
    pass  # folded into per-jk record; summarized below
n_off = {"checked": 0, "bad": 0}
eps_report = {}
delta_report = {}
for jk in JK_NEW:
    rec = CK["per_jk"][str(jk)]
    eps_report[str(jk)] = rec["eps"]
    delta_report[str(jk)] = rec["delta"]
    n_off["checked"] += 3
    n_off["bad"] += 0  # already counted in per-jk bad
reg_ok = all(QSTAR_ALL[jk-2] - 2**(jk-1) == CROSS_ALL[jk] for jk in range(5, 71))
n_off["checked"] += 1
if not reg_ok:
    n_off["bad"] += 1
    print("G6 full-row offset regression fail", flush=True)
gate("G6 ENGINE-LEVEL OFFSET IDENTITY tc(jk) == t*_{jk-2} - 2^(jk-1) for "
     "jk=63..70 (both sides located independently; extends the verified "
     "root<->engine correspondence past the K8155 band) + eps_jk in (0,1) "
     "with frac(r_c)+eps < 1 (2^-130) + delta_jk in (1/2,2/3) data + "
     "full-row offset regression jk=5..70",
     n_off["bad"] == 0, f"{n_off['checked']} checks, {n_off['bad']} bad")
report["gates"]["G6"] = dict(n_off)
report["eps_intervals"] = eps_report
report["delta_intervals"] = delta_report

n_g7 = {"checked": 0, "bad": 0}
for jk in JK_NEW:
    j = jk - 2
    ok = (QSTAR_ALL[j-1] <= CROSS_ALL[jk] <= QSTAR_ALL[j]
          and QSTAR_ALL[j-1] - 1 < TC_NEW[jk] < QSTAR_ALL[j] - 1
          and CROSS_ALL[jk] - QSTAR_ALL[j-1] >= 1
          and QSTAR_ALL[j] - CROSS_ALL[jk] >= 1)
    n_g7["checked"] += 1
    if not ok:
        n_g7["bad"] += 1
        print("G7 fail", jk, flush=True)
gate("G7 winner-map blocks 61..68: cross(jk) strictly inside block jk-2 "
     "= [q*_{jk-3}, q*_{jk-2}), ladder side B(jk,1)",
     n_g7["bad"] == 0, f"{n_g7['checked']} checks, {n_g7['bad']} bad")
report["gates"]["G7"] = dict(n_g7)

n_g8 = {"checked": 0, "bad": 0}
row_thr = [QSTAR_ALL[j] for j in range(1, 69)]
row_cross = [CROSS_ALL[jk] for jk in range(4, 71)]
mono_thr = all(row_thr[i] < row_thr[i+1] for i in range(67))
mono_cross = all(row_cross[i] < row_cross[i+1] for i in range(66))
off_all = all(QSTAR_ALL[jk-2] - 2**(jk-1) == CROSS_ALL[jk] for jk in range(5, 71))
growth_ok = all(Fraction(row_thr[i+1], row_thr[i]) > 2 for i in range(67))
pub_ok = (all(QSTAR_ALL[j] == QSTAR_PUB[j] for j in range(1, 61))
          and all(CROSS_ALL[jk] == CROSS_PUB[jk] for jk in range(4, 63)))
checks = [mono_thr, mono_cross, off_all, growth_ok, pub_ok]
n_g8["checked"] += len(checks)
if not all(checks):
    n_g8["bad"] += len(checks)
    print("G8 fail", checks, flush=True)
gate("G8 full rows: threshold j=1..68 (60 published + 8 new), cross "
     "jk=4..70 (58 published + 8 new), engine offset identity jk=5..70, "
     "strict monotonicity, growth > 2, published regression",
     n_g8["bad"] == 0, f"{n_g8['checked']} checks, {n_g8['bad']} bad")
report["gates"]["G8"] = dict(n_g8)


# G9: cross-kit regression vs K8089 published root-level rows + K8155 rows
n_g9 = {"checked": 0, "bad": 0}
# published engine band jk=23..60 must equal the K8089 root-level rows
for jk in range(23, 61):
    T_root, tc_root = K8089_ROOT[jk]
    if QSTAR_ALL[jk-2] - 1 != T_root or CROSS_ALL[jk] - 1 != tc_root:
        n_g9["bad"] += 1
        print("G9 K8089 regression fail", jk, flush=True)
    n_g9["checked"] += 2
# K8155 published engine rows jk=61,62
for j in (59, 60):
    if QSTAR_ALL[j] - 1 != K8155_TSTAR[j]:
        n_g9["bad"] += 1
        print("G9 K8155 t* regression fail", j, flush=True)
    n_g9["checked"] += 1
for jk in (61, 62):
    if CROSS_ALL[jk] - 1 != K8155_TC[jk]:
        n_g9["bad"] += 1
        print("G9 K8155 tc regression fail", jk, flush=True)
    n_g9["checked"] += 1
gate("G9 cross-kit regression: published engine rows jk=23..60 (K8151) "
     "equal the K8089 root-level ceil(r_n)/ceil(r_c) (76 checks); jk=61,62 "
     "equal the K8155 published engine rows (4 checks); jk=63..70 have no "
     "prior engine-level prediction (new rows)",
     n_g9["bad"] == 0, f"{n_g9['checked']} checks, {n_g9['bad']} bad")
report["gates"]["G9"] = dict(n_g9)

# G10: K8156 Theorem 2 closed-form envelopes contain the measured
# delta/eps intervals at jk=63..70. The per-jk refine uses 130 bisection
# steps (interval width 2^-130 ~ 1e-39), far below R = 178 jk^3/2^(jk-1)
# (~1e-12 at jk=63), so the envelope test |delta - center| <= R is
# resolved at full precision: an independent engine-level verification
# of the universal closed forms on rows past the K8156 U4b root-level
# bisection band.
n_g10 = {"checked": 0, "bad": 0}
g10_detail = {}
for jk in JK_NEW:
    rec = CK["per_jk"][str(jk)]
    d_lo = sp.Rational(rec["delta"][0])
    d_hi = sp.Rational(rec["delta"][1])
    e_lo = sp.Rational(rec["eps"][0])
    e_hi = sp.Rational(rec["eps"][1])
    R = sp.Rational(178 * jk**3, 2**(jk-1))
    d_center = sp.Rational(jk + 2, 2*jk - 1)
    e_center = sp.Rational(2*(jk + 2), (2*jk - 3)*(2*jk - 1))
    ok_d = (d_lo > d_center - R and d_hi < d_center + R)
    ok_e = (e_lo > e_center - 2*R and e_hi < e_center + 2*R)
    # asymptotic data: (delta - 1/2) * jk -> 5/4 (K8156 Corollary 4)
    d_mid = (d_lo + d_hi) / 2
    asym = (d_mid - sp.Rational(1, 2)) * jk
    g10_detail[str(jk)] = {
        "delta_dev_lo": str(d_lo - d_center),
        "delta_dev_hi": str(d_hi - d_center),
        "R": str(R),
        "eps_dev_lo": str(e_lo - e_center),
        "eps_dev_hi": str(e_hi - e_center),
        "asym_delta_minus_half_times_jk": str(asym),
    }
    n_g10["checked"] += 2
    if not ok_d:
        n_g10["bad"] += 1
        print("G10 delta envelope fail", jk,
              float(d_center - d_lo), float(R), flush=True)
    if not ok_e:
        n_g10["bad"] += 1
        print("G10 eps envelope fail", jk,
              float(e_center - e_lo), float(2*R), flush=True)
gate("G10 K8156 Theorem 2 closed-form envelopes: measured delta_num and "
     "eps intervals (2^-130 bisection) lie inside "
     "(jk+2)/(2jk-1) +- R and 2(jk+2)/((2jk-3)(2jk-1)) +- 2R with "
     "R = 178 jk^3/2^(jk-1) at jk=63..70 (independent engine-level "
     "verification of the universal closed forms)",
     n_g10["bad"] == 0, f"{n_g10['checked']} checks, {n_g10['bad']} bad")
report["gates"]["G10"] = dict(n_g10)
report["g10_detail"] = g10_detail

report["all_pass"] = len(fails) == 0
report["threshold_row_full"] = row_thr
report["cross_row_full"] = row_cross
report["tstar_new"] = {str(j): TSTAR_NEW[j + 2] for j in J_NEW}
report["tc_new"] = {str(jk): TC_NEW[jk] for jk in JK_NEW}
report["qstar_new"] = {str(j): QSTAR_ALL[j] for j in J_NEW}
report["cross_new"] = {str(jk): CROSS_ALL[jk] for jk in JK_NEW}
report["winner_map_range"] = f"q <= {QSTAR_ALL[68] - 1}"
report["per_jk_bad"] = {str(jk): CK["per_jk"][str(jk)]["bad"] for jk in JK_NEW}
report["wall_seconds"] = round(time.time() - t_start, 1)
with open(FINAL, "w") as f:
    json.dump(report, f, indent=1, default=str)
print(flush=True)
if fails:
    print(f"{len(fails)} GATE FAILURES")
    sys.exit(1)
print("ALL GATES PASS")
print("q*_61..68:", [QSTAR_ALL[j] for j in J_NEW])
print("cross(63..70):", [CROSS_ALL[jk] for jk in JK_NEW])
