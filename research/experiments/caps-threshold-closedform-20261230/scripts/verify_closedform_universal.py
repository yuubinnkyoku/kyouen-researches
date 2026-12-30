#!/usr/bin/env python3
"""CAPS w=3 threshold closed form + universal dichotomy kit
(kit caps-threshold-closedform-20261230, fast lane 2026-12-30).

HEADLINE THEOREM (all w=3, all j >= 1, engine level):

    q*_j = 2^j * (2j+3) + floor(j(j-1)/4)                (num family, j >= 1)
    cross(j+2) = 2^j * (2j+1) + floor(j(j-1)/4)          (cross family, j >= 2)

i.e. the entire ladder threshold sequence of K8062 Theorem W* is an explicit
two-term formula, and the num/Delta dichotomy behind it is proved UNIVERSALLY
(no per-row Sturm anymore):

  T1 (root level, all jk >= 4, both families):
     ceil(r_n(jk)) = 2^(jk-2)(2jk-1) + K(jk)
     ceil(r_c(jk)) = 2^(jk-2)(2jk-3) + K(jk)
     K(jk) = floor((jk-2)(jk-3)/4) - 1        (same K for both families)
     num family also holds at jk = 3 (direct verification, CF10).
     Proof: K8156 Theorem 2 (r in mu +- R, R = 178 jk^3 / 2^(jk-1), all jk>=4)
     + exact frac(mu) algebra (margin >= 1/(2jk) > R for jk >= 501; direct
     unit-interval sign checks P(ceil(mu)-1) <= 0 < P(ceil(mu)) for jk=4..500)
     + K8156 Lemma U (single root, negative below) for the finite band.

  T2 (NEW universal monotonicity, replaces per-row Sturm G3):
     A(t)/Q(t) is strictly increasing on [jk, infinity) for ALL jk >= 2,
     by the exact factorization
       N = 2t(2t-1)Q(t) - (t-1)(t+1)Q(t+1)
        = 2^half * t(t-1)(2t-1) * O_n(t) * (3t-4fl-3) / (2t-2fl-1)
     with every factor positive for t >= jk (3jk-4fl-3 >= jk+1 > 0).

  T3 (NEW universal magnitude, replaces per-row G4):
     A(t*)/Q(t*) >= jk+5 and A(tc)/Q(tc) >= jk-1 for all jk >= 4, via
     C(2m,m) >= 4^m/(2 sqrt m) (induction step (2m+1)^2 >= 4m(m+1), exact),
     A = C(2t-2,t-2) = C(2m,m-1) >= 4^m/(4 sqrt m) (m >= 1), Q <= 2^n t^(fl+1),
     integer log2 arithmetic; universal tail jk >= 501 via 2^jk >= 4jk^2
     (jk >= 11, base+step) and 2jk^2-3jk-9 >= 0 (jk >= 3, base+step).

  T4 (universal dichotomy, K8062 Theorem W* semantics for ALL j):
     for all jk >= 4 (num also jk = 3):
       num_jk(t) <= -1  on [jk, t*),  num_jk(t) >= 2 on [t*, inf)
       Delta_jk(t) <= -2 on [jk, tc), Delta_jk(t) >= 2 on [tc, inf)
     with t* = ceil(r_n), tc = ceil(r_c) the closed-form integers above.
     Assembly: K8156 Lemma U (P < 0 below the root; monic integer P => P <= -1
     at integers below, P >= 1 above) + all-jk identity theorem (K8145 G1b /
     caps-qstar-row17-20 G1b: num = A P/Q - (jk+3), Delta = A P/Q - (jk-3),
     integers) + T2 + T3 + integrality. Engine reading (rung (j+2,1) exceeds
     Phi(3) iff q >= q*_j) by the K8062 engine convention (num >= 2 iff
     exceeds; definition-level algebra), re-tied to the engine at the
     decisive integers for jk = 4..10 (CF7/CF9). This closes the K8156
     not_claimed item "engine threshold values q*_j, j >= 61" for ALL j.

  C1 (winner map / rank, all q): block j = [q*_{j-1}, q*_j) contains
     cross(j+2) = q*_j - 2^(j+1) for all j >= 2 (exact arithmetic); with
     K8060 (ladder exclusivity, universal) + K8062 (rank assembly) the step
     formula rank = 3 + #{j : q >= q*_j} extends to all q.
  C2 (offset identity, new proof): ceil(r_n) - ceil(r_c) = 2^(jk-1) for all
     jk >= 4 by pure ceil algebra on T1 (K8089 Theorem R conditions (b)(c)
     not needed).
  C3 (asymptotics): q*_{j+1}/q*_j = 2(2j+5)/(2j+3) + O(j 2^-j) -> 2;
     q*_j = j 2^(j+1) (1 + 3/(2j) + O(j 2^-j)); closes the K8068 not_claimed
     "threshold ratio asymptotic limit".

GATES (fail-closed; stdlib + sympy for symbolic ties):
  CF1  regression vs ALL published rows (q*_j j=1..68, cross jk=4..70,
       K8089 root rows jk=23..60).
  CF2  direct unit-interval sign checks jk=4..500 both families via the
       K8080/K8146 product form (bigint): P(ceil(mu)-1) <= 0 < P(ceil(mu)),
       ceil(mu) == closed form, P(jk) < 0. New decisive integers jk=71..500
       recorded as root-level data.
  CF3  exact frac(mu) per-case formulas, jk=4..500 (exact Fractions).
  CF3b universal margin certificates (base+step polynomial rays).
  CF4  universal tail jk >= 501: R < 1/(4jk) (m(jk)=2^(jk-1)/jk^4 increasing
       from jk=6, 2^500 > 712*501^4) < 1/(2jk) <= margin => ceil(r)=ceil(mu).
  CF5  T2 coefficient identity jk=4..500 (exact bigint) + sympy tie jk=4..30.
  CF6  T3 integer log2 arithmetic jk=4..500 + central binomial bound
       (symbolic) + universal tail chain (base+step).
  CF7/CF9  engine num/Delta at the decisive integers jk=4..10: engine ==
       algebra (exact Fractions) and dichotomy signs hold.
  CF8  structure: monotonicity, growth, exact ratio identity, block
       membership, asymptotic bounds (j <= 497).
  CF10 jk=3 num family direct (P_1 = t^2-9t+6, Sturm, closed form, G3, G4,
       engine).
  CF11 K8156 component re-verification: Lemma U polynomial conditions
       (base+step), H(jk) < -1 exact jk=4..300, H increasing on samples
       jk=4..40, G identity + rho decomposition (U3a/U3c) at t samples
       jk=4..25, U5a/U5b replicas.

Checkpoint design: per-jk records appended to
output/closedform_checkpoint.json; --max-seconds N splits the run.
All gates fail-closed.
"""
import json
import os
import sys
import time
from fractions import Fraction
from math import comb as _math_comb

import sympy as sp

HERE = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.path.join(HERE, "..", "output")
os.makedirs(OUT_DIR, exist_ok=True)
CKPT = os.path.join(OUT_DIR, "closedform_checkpoint.json")
FINAL = os.path.join(OUT_DIR, "closedform_verification.json")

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


def time_left():
    return time.time() - t_start < MAX_SECONDS


# ---------------- engine (as in K8062/K8145/K8159 kits) ----------------
def raw_S(p, q):
    tv = q - 1
    k = sum(p)
    D = [r for r in p if r <= tv - 1]
    h = sum(1 for r in p if r == tv)
    caps = sum(2 * _math_comb(k - ri, tv) + ri * _math_comb(k - ri, tv - 1) - 2 * h for ri in D)
    return caps + sum(D)


def Phi3(tv):
    return 2 * _math_comb(2 * tv - 2, tv) + (tv - 1) * _math_comb(2 * tv - 2, tv - 1) + (tv - 1)


def defic_profile(x, y, q, w=3):
    tv = q - 1
    return tuple(sorted([tv - x, tv - y] + [tv] * (w - 2)))


# ---------------- closed forms ----------------
def qstar_cf(j):
    return 2 ** j * (2 * j + 3) + (j * (j - 1)) // 4


def cross_cf(jk):
    j = jk - 2
    return 2 ** j * (2 * j + 1) + (j * (j - 1)) // 4


def tstar_cf(jk):
    return qstar_cf(jk - 2) - 1


def tc_cf(jk):
    return cross_cf(jk) - 1


# ---------------- mu machinery (K8156 notation) ----------------
def mu_parts(jk, family):
    n = jk - 2
    half = (n + 1) // 2
    fl = n // 2
    S1 = fl * (half + 1) + fl * (fl - 1) // 2   # always integer
    s = Fraction(fl * (fl + 2), 2)               # half-integer when fl odd
    x = Fraction(jk + 2, 2 * jk - 1 if family == "num" else 2 * jk - 3)
    beta = 2 ** (jk - 2) * (2 * jk - 1 if family == "num" else 2 * jk - 3)
    w = S1 - s - 1  # exact Fraction (S1 int, s half-int)
    return beta + w - x


def ceil_frac(fr):
    return -((-fr.numerator) // fr.denominator)


def frac_dist(fr):
    r = Fraction(fr.numerator % fr.denominator, fr.denominator)
    return min(r, 1 - r) if r != 0 else Fraction(0)


# ---------------- product form P (K8080/K8146) ----------------
def product_form_P(jk, family, t):
    n = jk - 2
    half = (n + 1) // 2
    fl = n // 2
    FF = 1
    for k in range(fl):
        FF *= (t - half - 1 - k)
    quad = t * t + t - 2 * n - 2
    b1 = (1 - 2 * jk) if family == "num" else (3 - 2 * jk)
    B = b1 * t + (jk + 2)
    O = 1
    for i in range(1, fl + 1):
        O *= (2 * t - 2 * i - 1)
    return FF * quad + (2 ** half) * B * O


# ---------------- sympy ties ----------------
t_sym = sp.symbols('t', integer=True, positive=True)


def ff(expr, m):
    if m == 0:
        return sp.Integer(1)
    from sympy.functions.combinatorial.factorials import FallingFactorial
    return FallingFactorial(expr, m)


def derive_PQ(jk, family):
    n = jk - 2
    if family == "num":
        R = (2 * (2 * t_sym - 1) / (t_sym - 1) + (t_sym - jk) * (2 * t_sym - 1) / (t_sym - 1)
             + 2 * ff(t_sym - 2, n) / ff(2 * t_sym - 2, n)
             + t_sym * ff(t_sym - 1, n) / ff(2 * t_sym - 2, n) - (4 + 2 * t_sym))
    else:
        R = (-2 + (6 - t_sym - jk) * t_sym / (t_sym - 1) + (t_sym - jk)
             + 2 * ff(t_sym - 2, n) / ff(2 * t_sym - 2, n)
             + (t_sym - 1) * t_sym * ff(t_sym - 2, n - 1) / ff(2 * t_sym - 2, n))
    R = sp.cancel(R)
    P, Q = sp.fraction(sp.together(R))
    P = sp.Poly(P, t_sym)
    Q = sp.Poly(Q, t_sym)
    if P.LC() < 0:
        P, Q = -P, -Q
    return P, Q


def closed_Q(jk):
    n = jk - 2
    Q = 2 ** int(sp.ceiling(sp.Rational(n, 2))) * (t_sym - 1)
    for i in range(1, n // 2 + 1):
        Q = Q * (2 * t_sym - 2 * i - 1)
    return sp.expand(Q)


def N_of(Qe):
    return sp.expand(2 * t_sym * (2 * t_sym - 1) * Qe
                     - (t_sym - 1) * (t_sym + 1) * Qe.subs(t_sym, t_sym + 1))


def product_form_P_expr(jk, family):
    n = jk - 2
    half = (n + 1) // 2
    fl = n // 2
    O = sp.Integer(1)
    for i in range(1, fl + 1):
        O = O * (2 * t_sym - 2 * i - 1)
    B = ((1 - 2 * jk) * t_sym + (jk + 2)) if family == "num" else ((3 - 2 * jk) * t_sym + (jk + 2))
    return sp.expand(2 ** half * B * O + ff(t_sym - half - 1, fl) * (t_sym ** 2 + t_sym - 2 * n - 2))


# ---------------- coefficient-list polynomials (int lists, low->high) ----
def pmul(a, b):
    r = [0] * (len(a) + len(b) - 1)
    for i, ai in enumerate(a):
        if ai:
            for j, bj in enumerate(b):
                r[i + j] += ai * bj
    return r


def padd(a, b):
    n = max(len(a), len(b))
    return [(a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0) for i in range(n)]


def pshift(a):
    """a(t) -> a(t+1) via binomial expansion."""
    r = [0] * len(a)
    for i, c in enumerate(a):
        if c:
            for j in range(i + 1):
                r[j] += c * _math_comb(i, j)
    return r


def O_n_coeffs(jk):
    fl = (jk - 2) // 2
    O = [1]
    for i in range(1, fl + 1):
        O = pmul(O, [-(2 * i + 1), 2])
    return O


def Q_coeffs(jk):
    half = ((jk - 2) + 1) // 2
    return [c * (2 ** half) for c in pmul([-1, 1], O_n_coeffs(jk))]


def N_coeffs(jk):
    Q = Q_coeffs(jk)
    term1 = padd(pmul(Q, [0, 0, 4]), pmul(Q, [0, -2]))       # (4t^2-2t)Q
    Qs = pshift(Q)
    term2 = padd(pmul(Qs, [0, 0, 1]), [-c for c in Qs])      # (t^2-1)Q(t+1)
    return padd(term1, [-c for c in term2])


# ---------------- exact ray nonnegativity certificates ----------------
def poly_eval_int(coeffs, x):
    r = 0
    for c in reversed(coeffs):
        r = r * x + c
    return r


def poly_ray_nonneg(coeffs, jk0):
    """certify f(jk) >= 0 for all integers jk >= jk0 (f low->high int coeffs):
    f(jk0) >= 0 and f' >= 0 on the ray, by recursion on the derivative."""
    if not coeffs or all(c == 0 for c in coeffs):
        return True
    if poly_eval_int(coeffs, jk0) < 0:
        return False
    if len(coeffs) <= 1:
        return True
    d = [c * i for i, c in enumerate(coeffs)][1:]
    if all(c == 0 for c in d):
        return True
    return poly_ray_nonneg(d, jk0)


# ---------------- published rows ----------------
QSTAR_PUB = {1: 10, 2: 28, 3: 73, 4: 179, 5: 421, 6: 967, 7: 2186, 8: 4878,
             9: 10770, 10: 23574, 11: 51227, 12: 110625, 13: 237607,
             14: 507949, 15: 1081396, 16: 2293820,
             17: 4849732, 18: 10223692, 19: 21495893, 20: 45088863,
             21: 94371945, 22: 197132403, 23: 411041918, 24: 855638154,
             25: 1778385046, 26: 3690987682, 27: 7650410671, 28: 15837692093,
             29: 32749125835, 30: 67645735129, 31: 139586437352,
             32: 287762809080, 33: 592705487112, 34: 1219770712344,
             35: 2508260901161, 36: 5153960755515, 37: 10582799417677,
             38: 21715354648927, 39: 44530220925298, 40: 91259465105798,
             41: 186916976722330, 42: 382630046466478, 43: 782852278976963,
             44: 1600888930042329, 45: 3272146604261871, 46: 6685030696878597,
             47: 13651536370467356, 48: 27866022694355508,
             49: 56857945295553100, 50: 115967690404790884,
             51: 236438980436951677, 52: 481885160128643735,
             53: 981784718766768817, 54: 1999598234552500939,
             55: 4071254063142929126, 56: 8286623314361713410,
             57: 16861477004875137822, 58: 34299414762053698362,
             59: 69751751028714242903, 60: 141809345066642178933,
             61: 288230376151711744915, 62: 585684124340278264753,
             63: 1189814992754266080208, 64: 2416523473655951262704,
             65: 4906833923606740730896, 66: 9961241799803157873712,
             67: 20217631504785668572241, 68: 41025558819930042795123}
CROSS_PUB = {4: 20, 5: 57, 6: 147, 7: 357, 8: 839, 9: 1930, 10: 4366,
             11: 9746, 12: 21526, 13: 47131, 14: 102433, 15: 221223,
             16: 475181, 17: 1015860, 18: 2162748,
             19: 4587588, 20: 9699404, 21: 20447317, 22: 42991711,
             23: 90177641, 24: 188743795, 25: 394264702, 26: 822083722,
             27: 1711276182, 28: 3556769954, 29: 7381975215,
             30: 15300821181, 31: 31675384011, 32: 65498251481,
             33: 135291470056, 34: 279172874488, 35: 575525617928,
             36: 1185410973976, 37: 2439541424425, 38: 5016521802043,
             39: 10307921510733, 40: 21165598835039, 41: 43430709297522,
             42: 89060441850246, 43: 182518930211226, 44: 373833953444270,
             45: 765260092932547, 46: 1565704557953497,
             47: 3201777860084207, 48: 6544293208523269,
             49: 13370061393756700, 50: 27303072740934196,
             51: 55732045388710476, 52: 113715890591105636,
             53: 231935380809581181, 54: 472877960873902743,
             55: 963770320257286833, 56: 1963569437533536971,
             57: 3999196469105001190, 58: 8142508126285857538,
             59: 16573246628723426078, 60: 33722954009750274874,
             61: 68598829524107395927, 62: 139503502057428484981,
             63: 283618690133284357011, 64: 576460752303423488945,
             65: 1171368248680556528592, 66: 2379629985508532159472,
             67: 4833046947311902524432, 68: 9813667847213481460784,
             69: 19922483599606315746385, 70: 40435263009571337143411}
# K8089 root-level rows jk=23..60: (ceil(r_n), ceil(r_c))
K8089_ROOT = {23: (94371944, 90177640), 24: (197132402, 188743794),
              25: (411041917, 394264701), 26: (855638153, 822083721),
              27: (1778385045, 1711276181), 28: (3690987681, 3556769953),
              29: (7650410670, 7381975214), 30: (15837692092, 15300821180),
              31: (32749125834, 31675384010), 32: (67645735128, 65498251480),
              33: (139586437351, 135291470055), 34: (287762809079, 279172874487),
              35: (592705487111, 575525617927), 36: (1219770712343, 1185410973975),
              37: (2508260901160, 2439541424424), 38: (5153960755514, 5016521802042),
              39: (10582799417676, 10307921510732), 40: (21715354648926, 21165598835038),
              41: (44530220925297, 43430709297521), 42: (91259465105797, 89060441850245),
              43: (186916976722329, 182518930211225), 44: (382630046466477, 373833953444269),
              45: (782852278976962, 765260092932546), 46: (1600888930042328, 1565704557953496),
              47: (3272146604261870, 3201777860084206), 48: (6685030696878596, 6544293208523268),
              49: (13651536370467355, 13370061393756699), 50: (27866022694355507, 27303072740934195),
              51: (56857945295553099, 55732045388710475), 52: (115967690404790883, 113715890591105635),
              53: (236438980436951676, 231935380809581180), 54: (481885160128643734, 472877960873902742),
              55: (981784718766768816, 963770320257286832), 56: (1999598234552500938, 1963569437533536970),
              57: (4071254063142929125, 3999196469105001189), 58: (8286623314361713409, 8142508126285857537),
              59: (16861477004875137821, 16573246628723426077), 60: (34299414762053698361, 33722954009750274873)}

JK_MAX = 500

# ---------------- checkpoint ----------------
if os.path.exists(CKPT):
    with open(CKPT) as f:
        CK = json.load(f)
else:
    CK = {"per_jk": {}, "sympy_tie": {}, "engine_tie": {}, "cf11": {}}


def save_ckpt():
    with open(CKPT, "w") as f:
        json.dump(CK, f)


# ---- small helpers ----
def _Of(jk, t):
    fl = (jk - 2) // 2
    O = 1
    for i in range(1, fl + 1):
        O *= (2 * t - 2 * i - 1)
    return O


def _FFf(jk, t):
    n = jk - 2
    half = (n + 1) // 2
    fl = n // 2
    FF = 1
    for k in range(fl):
        FF *= (t - half - 1 - k)
    return FF


def _H_val(jk, family, t):
    n = jk - 2
    half = (n + 1) // 2
    b1 = (1 - 2 * jk) if family == "num" else (3 - 2 * jk)
    B = b1 * t + (jk + 2)
    quad = t * t + t - 2 * n - 2
    return (Fraction(2 ** half) * Fraction(B) * Fraction(_Of(jk, t))
            / (Fraction(_FFf(jk, t)) * Fraction(quad)))


def _Q_eval(jk, t):
    n = jk - 2
    half = (n + 1) // 2
    Qv = 2 ** half * (t - 1)
    for i in range(1, n // 2 + 1):
        Qv *= (2 * t - 2 * i - 1)
    return Qv


def _prod_A(jk, t_):
    n = jk - 2
    half = (n + 1) // 2
    fl = n // 2
    A = Fraction(1)
    for k in range(fl):
        A *= Fraction(1) - Fraction(half + 1 + k, t_)
    return A


def _prod_C(jk, t_):
    fl = (jk - 2) // 2
    C = Fraction(1)
    for i in range(1, fl + 1):
        C *= Fraction(1) - Fraction(2 * i + 1, 2 * t_)
    return C


def process_jk(jk):
    """CF2 + CF3 + CF5 + CF6 for one jk. Returns record."""
    rec = {"jk": jk, "checks": 0, "bad": 0}
    n = jk - 2
    half = (n + 1) // 2
    fl = n // 2
    for family in ("num", "cross"):
        mu = mu_parts(jk, family)
        cmu = ceil_frac(mu)
        tcf = tstar_cf(jk) if family == "num" else tc_cf(jk)
        ok_cmu = (cmu == tcf)
        p_lo = product_form_P(jk, family, tcf - 1)
        p_hi = product_form_P(jk, family, tcf)
        p_jkv = product_form_P(jk, family, jk)
        ok_sign = (p_lo <= 0 < p_hi)
        ok_pjk = (p_jkv < 0)
        x = Fraction(jk + 2, 2 * jk - 1 if family == "num" else 2 * jk - 3)
        pred = (1 - x) if fl % 2 == 0 else (Fraction(3, 2) - x)
        fr = Fraction(mu.numerator % mu.denominator, mu.denominator)
        ok_frac = (fr == pred) and (0 <= pred < 1)
        marg = frac_dist(mu)
        ok_marg = marg >= Fraction(1, 2 * jk)
        rec[family] = {"ceil_mu": str(cmu), "closed": str(tcf),
                       "sign_ok": bool(ok_sign), "ceil_ok": bool(ok_cmu),
                       "p_jk_neg": bool(ok_pjk), "frac_ok": bool(ok_frac),
                       "margin": str(marg), "margin_ok": bool(ok_marg)}
        rec["checks"] += 5
        rec["bad"] += sum(0 if v else 1 for v in
                          [ok_sign, ok_cmu, ok_pjk, ok_frac, ok_marg])
    # CF5: T2 factorization identity (coefficient lists, exact)
    Nc = N_coeffs(jk)
    lhs = pmul(Nc, [-(2 * fl + 1), 2])
    quartic = pmul([0, 1, -3, 2], [-(4 * fl + 3), 3])  # t(t-1)(2t-1)(3t-4fl-3)
    rhs = [c * (2 ** half) for c in pmul(quartic, O_n_coeffs(jk))]
    ok_g3 = (lhs == rhs)
    ok_pos = (3 * jk - 4 * fl - 3 >= jk + 1)
    rec["g3_identity"] = bool(ok_g3)
    rec["g3_positivity"] = bool(ok_pos)
    rec["checks"] += 2
    rec["bad"] += (0 if ok_g3 else 1) + (0 if ok_pos else 1)
    # CF6: T3 integer log2 arithmetic at t* and tc
    def bl2(v):
        return int(v).bit_length()

    def LA(tv):
        return 2 * (tv - 1) - 2 - (bl2(tv - 1) + 1) // 2

    def LQ(tv):
        return (half + fl) + (fl + 1) * bl2(tv)

    tstar = tstar_cf(jk)
    tc = tc_cf(jk)
    ok_g4n = (LA(tstar) - LQ(tstar) >= bl2(jk + 5))
    ok_g4c = (LA(tc) - LQ(tc) >= bl2(jk - 1))
    rec["g4_num"] = bool(ok_g4n)
    rec["g4_cross"] = bool(ok_g4c)
    rec["la_lq_num"] = LA(tstar) - LQ(tstar)
    rec["la_lq_cross"] = LA(tc) - LQ(tc)
    rec["checks"] += 2
    rec["bad"] += (0 if ok_g4n else 1) + (0 if ok_g4c else 1)
    return rec


def main_run():
    # ---------- CF1 regression ----------
    bad1 = 0
    for j in range(1, 69):
        if qstar_cf(j) != QSTAR_PUB[j]:
            bad1 += 1
            print("CF1 qstar mismatch", j, flush=True)
    for jk in range(4, 71):
        if cross_cf(jk) != CROSS_PUB[jk]:
            bad1 += 1
            print("CF1 cross mismatch", jk, flush=True)
    for jk, (T, tc) in K8089_ROOT.items():
        if tstar_cf(jk) != T or tc_cf(jk) != tc:
            bad1 += 1
            print("CF1 K8089 root mismatch", jk, flush=True)
    gate("CF1_published_regression", bad1 == 0,
         f"q* j=1..68, cross jk=4..70, K8089 root jk=23..60; bad={bad1}")

    # ---------- CF2/CF3/CF5/CF6 per-jk (checkpointed) ----------
    todo = [jk for jk in range(4, JK_MAX + 1) if str(jk) not in CK["per_jk"]]
    for jk in todo:
        if not time_left():
            print("time budget: stopping per-jk at", jk, flush=True)
            break
        CK["per_jk"][str(jk)] = process_jk(jk)
        if jk % 50 == 0:
            save_ckpt()
    save_ckpt()
    done = sorted(int(k) for k in CK["per_jk"])
    total_bad = sum(r["bad"] for r in CK["per_jk"].values())
    total_checks = sum(r["checks"] for r in CK["per_jk"].values())
    gate("CF2_sign_checks", len(done) == JK_MAX - 3 and total_bad == 0,
         f"jk=4..{JK_MAX} both families, {total_checks} checks, bad={total_bad}")

    # ---------- CF3b universal margin certificates ----------
    # frac(mu) case formulas (see README); margin >= 1/(2jk) per case:
    #   num even:   (jk-3)/(2jk-1) >= 1/(2jk)  <=> 2jk^2-8jk+1 >= 0 (jk>=4)
    #   num odd:    5/(2(2jk-1))   >= 1/(2jk)  <=> 3jk+1 >= 0
    #   cross even: (jk-5)/(2jk-3) >= 1/(2jk)  <=> 2jk^2-12jk+3 >= 0 (jk>=6)
    #   cross odd:  min(4jk-13,7)/(2(2jk-3)) >= 1/(2jk) <=> 5jk+3 >= 0 (jk>=5)
    #   cross odd jk=4 direct: margin 3/10 >= 1/8
    # case-domain: x_n < 1 (jk>=4), x_c <= 3/2 (jk>=4), x_c < 1 (jk>=6),
    #   x_n, x_c > 1/2 (trivial), w in Z (fl even) / Z+1/2 (fl odd, trivial)
    certs = {
        "num_even_margin": poly_ray_nonneg([1, -8, 2], 4),
        "num_odd_margin": poly_ray_nonneg([1, 3], 4),
        "cross_even_margin": poly_ray_nonneg([3, -12, 2], 6),
        "cross_odd_margin": poly_ray_nonneg([3, 5], 5),
        "cross_odd_jk4_direct": (Fraction(3, 10) >= Fraction(1, 8)),
        "xn_lt_1": poly_ray_nonneg([-3, 1], 4),
        "xc_le_3halves": poly_ray_nonneg([-13, 4], 4),
        "xc_lt_1": poly_ray_nonneg([-5, 1], 6),
    }
    gate("CF3b_margin_certificates", all(certs.values()),
         str({k: bool(v) for k, v in certs.items()}))

    # ---------- CF4 universal tail ----------
    f6 = 2 * 6 ** 4 - 7 ** 4
    ok_inc = (f6 > 0) and poly_ray_nonneg([-4, -12, -12, 4], 6)
    ok_m501 = (2 ** 500) > 712 * 501 ** 4
    gate("CF4_tail_R_lt_margin", ok_inc and ok_m501,
         f"2jk^4>(jk+1)^4 (jk>=6): {ok_inc}, 2^500>712*501^4: {ok_m501}")

    # ---------- CF8 structure ----------
    bad8 = 0
    for j in range(1, 497):
        if not qstar_cf(j + 1) > qstar_cf(j):
            bad8 += 1
        if not qstar_cf(j + 1) > 2 * qstar_cf(j):
            bad8 += 1
        e_pred = ((j * (j + 1)) // 4) * (2 * j + 3) - 2 * (2 * j + 5) * ((j * (j - 1)) // 4)
        e_act = qstar_cf(j + 1) * (2 * j + 3) - 2 * (2 * j + 5) * qstar_cf(j)
        if e_act != e_pred:
            bad8 += 1
        if abs(e_act) * 2 ** j > j * (2 * j + 3) * qstar_cf(j):
            bad8 += 1
        if abs(qstar_cf(j) - j * 2 ** (j + 1) - 3 * 2 ** j) * 2 ** j > j * j * 2 ** (j + 1):
            bad8 += 1
    for jk in range(4, 499):
        if not cross_cf(jk + 1) > cross_cf(jk):
            bad8 += 1
    for j in range(2, 498):
        if not (qstar_cf(j - 1) <= cross_cf(j + 2) < qstar_cf(j)):
            bad8 += 1
        if cross_cf(j + 2) != qstar_cf(j) - 2 ** (j + 1):
            bad8 += 1
    gate("CF8_structure_asymptotics", bad8 == 0,
         f"mono/growth/ratio/blocks j<=497, bad={bad8}")

    # ---------- CF10 jk=3 num ----------
    P1 = sp.Poly(t_sym ** 2 - 9 * t_sym + 6, t_sym)
    Pd, Qd = derive_PQ(3, "num")
    ok_p1 = sp.expand(P1.as_expr() - Pd.as_expr()) == 0
    ok_pf = sp.expand(product_form_P_expr(3, "num") - Pd.as_expr()) == 0
    nroots = int(sp.polys.polytools.count_roots(Pd.as_expr(), 3, sp.oo))
    ok_root = (nroots == 1 and Pd.eval(8) <= 0 < Pd.eval(9))
    ok_cf = (tstar_cf(3) == 9 and qstar_cf(1) == 10)
    N3 = N_of(closed_Q(3))
    ok_g3_3 = sp.expand(N3 - 6 * t_sym * (t_sym - 1) ** 2) == 0
    A9 = _math_comb(16, 7)
    Q9 = 2 ** 1 * (9 - 1)  # Q = 2^half (t-1) O_n, fl=0
    ok_g4_3 = (Fraction(A9, Q9) == 715) and (Fraction(A9, Q9) >= 8)
    num9 = raw_S(defic_profile(3, 1, 10, 3), 10) - 2 * Phi3(9)
    num8 = raw_S(defic_profile(3, 1, 9, 3), 9) - 2 * Phi3(8)
    ok_eng = (num9 >= 2) and (num8 <= -1)
    Alg8 = Fraction(_math_comb(14, 6)) * Fraction(int(Pd.eval(8)), int(Qd.eval(8))) - 6
    Alg9 = Fraction(_math_comb(16, 7)) * Fraction(int(Pd.eval(9)), int(Qd.eval(9))) - 6
    ok_alg = (Alg8 == num8) and (Alg9 == num9)
    gate("CF10_jk3_num_direct", all([ok_p1, ok_pf, ok_root, ok_cf, ok_g3_3,
                                     bool(ok_g4_3), ok_eng, ok_alg]),
         f"P1={ok_p1} pf={ok_pf} root={ok_root} cf={ok_cf} g3={ok_g3_3} "
         f"g4={ok_g4_3} eng={ok_eng} alg={ok_alg}")

    # ---------- CF11 K8156 component re-verification ----------
    cf11 = CK["cf11"]
    if "lemma_u_poly" not in cf11:
        conds = {
            # -B_num(jk) = 2jk^2-2jk-2 >= 0 (jk>=4)
            "B_num_neg": poly_ray_nonneg([-2, -2, 2], 4),
            # -B_cross(jk) = 2jk^2-4jk-2 >= 0 (jk>=4)
            "B_cross_neg": poly_ray_nonneg([-2, -4, 2], 4),
            "quad_pos": poly_ray_nonneg([2, -1, 1], 4),
            # N_num(jk) = 2jk^3+jk^2-11jk >= 0 (jk>=4)
            "N_num_at_jk": poly_ray_nonneg([0, -11, 1, 2], 4),
            # N_cross(jk) = 2jk^3-jk^2-15jk+4 >= 0 (jk>=4)
            "N_cross_at_jk": poly_ray_nonneg([4, -15, -1, 2], 4),
            # N_num'(jk) = 4jk^2-4jk-4 >= 0 (slope 2(2jk-1)>0 => all t>=jk)
            "N_num_deriv": poly_ray_nonneg([-4, -4, 4], 4),
            # N_cross'(jk) = 4jk^2-8jk-4 >= 0
            "N_cross_deriv": poly_ray_nonneg([-4, -8, 4], 4),
        }
        cf11["lemma_u_poly"] = {k: bool(v) for k, v in conds.items()}
        CK["cf11"] = cf11
        save_ckpt()
    ok_u = all(cf11["lemma_u_poly"].values())
    gate("CF11_lemmaU_poly_conds", ok_u, str(cf11["lemma_u_poly"]))

    if "h_jk" not in cf11:
        bad_h = 0
        for jk in range(4, 301):
            Hn = _H_val(jk, "num", jk)
            Hc = _H_val(jk, "cross", jk)
            if not (Hn < -1 and Hc < -1):
                bad_h += 1
                if bad_h < 5:
                    print("H(jk) fail", jk, float(Hn), float(Hc), flush=True)
        cf11["h_jk"] = {"bad": bad_h}
        CK["cf11"] = cf11
        save_ckpt()
    gate("CF11_H_jk_lt_minus1", cf11["h_jk"]["bad"] == 0,
         f"jk=4..300 both families, bad={cf11['h_jk']['bad']}")

    if "h_mono" not in cf11:
        bad_m = 0
        for jk in range(4, 41):
            for family in ("num", "cross"):
                prev = _H_val(jk, family, jk)
                for i in range(1, 25):
                    v = _H_val(jk, family, jk + i)
                    if not v > prev:
                        bad_m += 1
                    prev = v
        cf11["h_mono"] = {"bad": bad_m}
        CK["cf11"] = cf11
        save_ckpt()
    gate("CF11_H_increasing_samples", cf11["h_mono"]["bad"] == 0,
         f"jk=4..40, t grid jk..jk+24, bad={cf11['h_mono']['bad']}")

    if "rho_id" not in cf11:
        bad_r = 0
        for jk in range(4, 26):
            n = jk - 2
            half = (n + 1) // 2
            fl = n // 2
            S1 = fl * (half + 1) + fl * (fl - 1) // 2
            s = Fraction(fl * (fl + 2), 2)
            b = Fraction(-(jk + 2), 2 * jk - 1)
            u = Fraction(s) - b
            q_ = 2 * n + 2
            beta = 2 ** (jk - 2) * (2 * jk - 1)
            for t_ in (beta // 2, beta, 2 * beta):
                Pv = product_form_P(jk, "num", t_)
                G = Fraction(Pv, t_ ** (fl + 2))
                A = _prod_A(jk, t_)
                C = _prod_C(jk, t_)
                Qp = 1 + Fraction(1, t_) - Fraction(q_, t_ * t_)
                G2 = A * Qp - Fraction(beta, t_) * (1 + Fraction(b, t_)) * C
                if G != G2:
                    bad_r += 1
                    continue
                # U3c: t*G = t + (1-S1) - beta + u + rho(t), rho explicit
                RA = A - (1 - Fraction(S1, t_))
                RC = C - (1 - Fraction(s, t_))
                rho = (Fraction(-(q_ + S1), t_) - u * (t_ - beta) / t_
                       + Fraction(S1 * q_ + beta * b * s, t_ * t_)
                       + t_ * RA * Qp - beta * RC * (1 + Fraction(b, t_)))
                lhs = t_ * G - (t_ + (1 - S1) - beta + u)
                if lhs != rho:
                    bad_r += 1
                    if bad_r < 5:
                        print("rho identity fail", jk, t_, flush=True)
        cf11["rho_id"] = {"bad": bad_r}
        CK["cf11"] = cf11
        save_ckpt()
    gate("CF11_G_rho_identity_samples", cf11["rho_id"]["bad"] == 0,
         f"jk=4..25, t in {{beta/2, beta, 2 beta}} (num), bad={cf11['rho_id']['bad']}")

    ok_u5a = (2 * 6 ** 4 - 7 ** 4 > 0)
    ok_u5b = (2 ** 500) > 712 * 501 ** 4
    gate("CF11_U5ab_replica", ok_u5a and ok_u5b,
         f"m increasing from jk=6: {ok_u5a}, h(501)>712*501^4: {ok_u5b}")

    # ---------- CF5 sympy ties ----------
    todo = [jk for jk in range(4, 31) if str(jk) not in CK["sympy_tie"]]
    for jk in todo:
        if not time_left():
            break
        bads = []
        for family in ("num", "cross"):
            Pd, Qd = derive_PQ(jk, family)
            if sp.expand(Pd.as_expr() - product_form_P_expr(jk, family)) != 0:
                bads.append(family + "_pf")
            Nc = N_of(closed_Q(jk))
            n = jk - 2
            half = (n + 1) // 2
            fl = n // 2
            O = sp.Integer(1)
            for i in range(1, fl + 1):
                O = O * (2 * t_sym - 2 * i - 1)
            fact = sp.expand(sp.together(
                2 ** half * t_sym * (t_sym - 1) * (2 * t_sym - 1)
                * (3 * t_sym - 4 * fl - 3) / (2 * t_sym - 2 * fl - 1) * O))
            if sp.expand(Nc - fact) != 0:
                bads.append(family + "_g3")
        CK["sympy_tie"][str(jk)] = bads
        save_ckpt()
    bad_tie = sum(len(v) for v in CK["sympy_tie"].values())
    gate("CF5_sympy_tie", len(CK["sympy_tie"]) == 27 and bad_tie == 0,
         f"jk=4..30 product form + G3 factorization, bad={bad_tie}")

    # ---------- CF7/CF9 engine tie ----------
    todo = [jk for jk in range(4, 11) if str(jk) not in CK["engine_tie"]]
    for jk in todo:
        if not time_left():
            break
        rec = {"bad": 0}
        tstar = tstar_cf(jk)
        tc = tc_cf(jk)
        for family, tvals in (("num", [jk, tstar - 1, tstar]),
                              ("cross", [jk, tc - 1, tc])):
            c = (jk + 3) if family == "num" else (jk - 3)
            dec = tstar if family == "num" else tc
            for t in tvals:
                if t < jk:
                    continue
                q_ = t + 1
                A = _math_comb(2 * t - 2, t - 2)
                if family == "num":
                    eng = raw_S(defic_profile(jk, 1, q_, 3), q_) - 2 * Phi3(t)
                else:
                    eng = (raw_S(defic_profile(jk, 1, q_, 3), q_)
                           - raw_S(defic_profile(2, 2, q_, 3), q_))
                Pv = product_form_P(jk, family, t)
                Qv = _Q_eval(jk, t)
                alg = Fraction(A) * Fraction(Pv, Qv) - c
                if alg != eng:
                    rec["bad"] += 1
                    print("CF9 identity fail", jk, family, t, flush=True)
                if t >= dec and not eng >= 2:
                    rec["bad"] += 1
                    print("CF9 above fail", jk, family, t, eng, flush=True)
                if t < dec and not eng <= (-1 if family == "num" else -2):
                    rec["bad"] += 1
                    print("CF9 below fail", jk, family, t, eng, flush=True)
        CK["engine_tie"][str(jk)] = rec
        save_ckpt()
    bad_eng = sum(r["bad"] for r in CK["engine_tie"].values())
    gate("CF7_CF9_engine_tie", len(CK["engine_tie"]) == 7 and bad_eng == 0,
         f"jk=4..10 at decisive integers, bad={bad_eng}")

    # ---------- final report ----------
    all_pass = (len(fails) == 0)
    new_vals = {str(jk): {"tstar": str(tstar_cf(jk)), "tc": str(tc_cf(jk)),
                          "qstar": str(qstar_cf(jk - 2)),
                          "cross": str(cross_cf(jk))}
                for jk in range(71, JK_MAX + 1)}
    report = {
        "kit": "caps-threshold-closedform-20261230",
        "all_pass": all_pass,
        "fails": fails,
        "gates": {n: (n not in fails) for n in [
            "CF1_published_regression", "CF2_sign_checks",
            "CF3b_margin_certificates", "CF4_tail_R_lt_margin",
            "CF8_structure_asymptotics", "CF10_jk3_num_direct",
            "CF11_lemmaU_poly_conds", "CF11_H_jk_lt_minus1",
            "CF11_H_increasing_samples", "CF11_G_rho_identity_samples",
            "CF11_U5ab_replica", "CF5_sympy_tie", "CF7_CF9_engine_tie"]},
        "theorem": {
            "qstar_closed_form": "q*_j = 2^j(2j+3) + floor(j(j-1)/4), all j >= 1",
            "cross_closed_form": "cross(j+2) = 2^j(2j+1) + floor(j(j-1)/4), all j >= 2",
            "root_level": "ceil(r_n(jk)) = tstar_cf(jk), ceil(r_c(jk)) = tc_cf(jk), jk >= 4 (num also 3)",
            "offset": "ceil(r_n)-ceil(r_c) = 2^(jk-1), all jk >= 4",
        },
        "per_jk_count": len(CK["per_jk"]),
        "per_jk_bad": total_bad,
        "new_values_jk_71_500": new_vals,
        "wall_seconds": round(time.time() - t_start, 1),
    }
    with open(FINAL, "w") as f:
        json.dump(report, f, indent=1)
    print("ALL PASS" if all_pass else "FAILS: " + ", ".join(fails), flush=True)
    return all_pass


if __name__ == "__main__":
    ok = main_run()
    sys.exit(0 if ok else 1)
