#!/usr/bin/env python3
"""CAPS threshold row j=17..20 + cross(19..22) kit (fast lane,
kit caps-qstar-row17-20-20261230).

THEOREM A (K8062 Theorem W* extended to j=17..20, w=3). For each
j in {17,18,19,20}, rung (j+2,1) = profile (t-j-2, t-1, t) exceeds
Phi(3) iff q >= q*_j with

    q*_17 = 4849732    (t*_17 = 4849731)
    q*_18 = 10223692   (t*_18 = 10223691)
    q*_19 = 21495893   (t*_19 = 21495892)
    q*_20 = 45088863   (t*_20 = 45088862)

threshold row now 20 entries:
10/28/73/179/421/967/2186/4878/10770/23574/51227/110625/237607/507949/
1081396/2293820/4849732/10223692/21495893/45088863.

Identity (generalized additive constant, K8144): num_j =
A*P_j(t)/Q_{j+2}(t) - (j+5) with A = C(2t-2,t-2) [jk = j+2, -(jk+3)].
The identity is proven for ALL t >= jk+1 by symbolic factorial algebra
(Gate G1: each Pascal-type quotient C(N(t),K(t))/A(t) is verified via
gamma-form simplification), plus engine integer samples as regression.

Dichotomy proof per j (same logical structure as K8062/K8142/K8144,
with the exact-bigint magnitude step replaced by a rigorous interval
lower bound, since A at t ~ 4.8e6..4.5e7 has 3M-28M digits):
  - Sturm: P_j has exactly one real root in [jk, oo), inside the
    declared unit interval; P_j(jk) < 0; P_j monic so P_j > 0 after
    the root. (G2)
  - N_j := 2t(2t-1)Q - (t-1)(t+1)Q(t+1) root-free positive on
    [t*_j, oo)  =>  A/Q strictly increasing there. (G3)
  - Interval magnitude: A(t)/Q(t) >= (j+7) at t = t*_j via
    C(2m,m) >= 4^m/(2 sqrt m) (induction-verified) and
    Q <= 2^ceil(n/2) t (2t)^{n/2}, all-integer log2 arithmetic. (G4)
  - Then: t in [jk, t*_j): P <= -1 => num <= -A/Q - (j+5) <= -1;
    t >= t*_j: P >= 1 => num >= A/Q - (j+5) >= 2. (G5)
So B(rung (j+2,1)) <= Phi(3)-1 for q <= q*_j-1 and >= Phi(3)+1 for
q >= q*_j, all integers.

THEOREM B (cross(jk) for jk=19..22, w=3). tc(jk) = t*_{jk-2} - 2^(jk-1),
cross(jk) = q*_{jk-2} - 2^(jk-1):

    tc(19) = 4587587   cross(19) = 4587588
    tc(20) = 9699403   cross(20) = 9699404
    tc(21) = 20447316  cross(21) = 20447317
    tc(22) = 42991710  cross(22) = 42991711

Delta_jk = A*P^c_jk/Q - (jk-3); same dichotomy machinery (G2/G3/G4/G5
on the cross family: |Delta| >= 2 on both sides). Cross row now
jk=4..22:
20/57/147/357/839/1930/4366/9746/21526/47131/102433/221223/475181/
1015860/2162748/4587588/9699404/20447317/42991711.
Offset pattern cross(jk) = q*_{jk-2} - 2^(jk-1) now confirmed for
jk = 5..22 (all-jk statement still open; K8089 Theorem R reduced
jk >= 61 to explicit asymptotics; the remaining unproven band is
23 <= jk <= 60). eps_jk data (2^-30 rational bisection, G6):
eps_19 = 0.032450, eps_20 = 0.030502, eps_21 = 0.028774,
eps_22 = 0.027230 (monotone decreasing continues, jk=4..22).

COROLLARY (w=3 winner map, blocks 17..20; assembly per K8069
BT = M + a_min case map + Theorems A/B, same as blocks 13..16):
    block 17 [2293820, 4849732):  B(2,2) M on [2293820, 4587588),
                                  ladder B(19,1) on [4587588, 4849732)
    block 18 [4849732, 10223692): B(2,2) M on [4849732, 9699404),
                                  ladder B(20,1) on [9699404, 10223692)
    block 19 [10223692, 21495893):B(2,2) M on [10223692, 20447317),
                                  ladder B(21,1) on [20447317, 21495893)
    block 20 [21495893, 45088863):B(2,2) M on [21495893, 42991711),
                                  ladder B(22,1) on [42991711, 45088863)
w=3 below-Phi(3) winner map now explicit for all q <= 45088862.

Gates (fail-closed):
  G1  symbolic Pascal lemma (gamma algebra) for all quotient identities
      at jk=19..22 + engine identity samples (20 pts x 2 families x
      4 jk) + tables (deg, monic, LC(Q)) + published NUM_P_16/CROSS_P_18
      regression (K8144) + K8080 product form where applicable.
  G1b ALL-JK SYMBOLIC IDENTITY (new theorem): num_jk = A*P/Q - (jk+3)
      and Delta_jk = A*P/Q - (jk-3) verified symbolically in (t, jk)
      (full raw_S compositions, both families, symbolic-jk gamma
      algebra). Promotes the K8144 generalized additive constants to
      an all-jk identity theorem.
  G2  Sturm isolation: single root in [jk,oo) per polynomial, inside
      the declared unit intervals (num jk=19..22, cross jk=19..22),
      P(jk) < 0; regression isolation at jk=17,18 published roots.
  G3  N root-free positive on [t*,oo) (num) / [tc,oo) (cross), jk=19..22.
  G4  interval magnitude at all 8 decisive points (C(2m,m) >=
      4^m/(2 sqrt m) induction-verified symbolically; Q upper bound;
      exact integer log2 arithmetic) => A/Q >= jk+5 resp. jk-1 at
      the decisive point.
  G5  dichotomy constants arithmetic per jk (below: <= -1 / -2
      automatic; above: >= 2 by G3+G4).
  G6  offset t*-tc == 2^(jk-1) jk=19..22 + published jk<=18 regression
      + eps_jk in (0,1), frac(r_c)+eps < 1 (2^-30 refinement).
  G7  winner-map block 17..20 bounds.
  G8  full rows: threshold j=1..20, cross jk=4..22, offset identity
      for all jk=5..22, strict monotonicity of both rows.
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

# ---------------- declared values (this kit's claims) ----------------
QSTAR = {1: 10, 2: 28, 3: 73, 4: 179, 5: 421, 6: 967, 7: 2186, 8: 4878,
         9: 10770, 10: 23574, 11: 51227, 12: 110625, 13: 237607,
         14: 507949, 15: 1081396, 16: 2293820,
         17: 4849732, 18: 10223692, 19: 21495893, 20: 45088863}
TSTAR = {k: v - 1 for k, v in QSTAR.items()}
CROSS_ROW = {4: 20, 5: 57, 6: 147, 7: 357, 8: 839, 9: 1930, 10: 4366,
             11: 9746, 12: 21526, 13: 47131, 14: 102433, 15: 221223,
             16: 475181, 17: 1015860, 18: 2162748,
             19: 4587588, 20: 9699404, 21: 20447317, 22: 42991711}
TC = {jk: TSTAR[jk-2] - 2**(jk-1) for jk in range(19, 23)}
NEW_JK = [19, 20, 21, 22]
EPS_DECL = {19: (0.032450, 0.032451), 20: (0.030502, 0.030503),
            21: (0.028774, 0.028775), 22: (0.027230, 0.027231)}

# published regressions (K8144 kit constants)
NUM_P_16 = [1, -2293859, 93065340, -1609991886, 15502634133, -90931869651,
            333855767510, -757410754204, 1003484117016, -677856175200,
            158789030400]
CROSS_P_18 = [1, -2162787, 87822460, -1520993998, 14667705493, -86213490643,
              317476027350, -723472354972, 965352732696, -660212949600,
              158789030400]

report = {"gates": {}}

# ---------------- G1: symbolic lemma + identity samples ----------------
n_g1 = {"checked": 0, "bad": 0}

def gamma_simplify_zero(expr):
    """True iff expr simplifies to 0 via gamma (factorial) algebra."""
    g = sp.simplify(sp.expand_func(sp.gamma(sp.hyper_as_gamma(expr) if False else expr.rewrite(sp.gamma))))
    return sp.simplify(g) == 0

# Pascal-type quotient identities, stated with factorials via gamma:
# for integer t >= jk+1 (domain where all binomials are defined), with
# A(t) = C(2t-2, t-2):
#   L1: C(2t-1, t)   = A*(2t-1)/(t-1)
#   L2: C(2t-1, t-1) = A*(2t-1)/(t-1)
#   L3: C(2t-2, t)   = A
#   L4: C(2t-2, t-1) = A*t/(t-1)
#   L5: C(2t-jk, t)   = A*ff(t-2,n)/ff(2t-2,n)      (n = jk-2)
#   L6: C(2t-jk, t-1) = A*t*ff(t-1,n)/((t-1)*ff(2t-2,n))
t = t_sym
A_expr = sp.gamma(2*t-1)/(sp.gamma(t-1)*sp.gamma(t+1))
def binom_g(N, K):
    return sp.gamma(N+1)/(sp.gamma(K+1)*sp.gamma(N-K+1))

lemma_ok = True
lemma_detail = []
for jk in NEW_JK:
    nn = jk - 2
    L1 = sp.simplify(binom_g(2*t-1, t) - A_expr*(2*t-1)/(t-1))
    L2 = sp.simplify(binom_g(2*t-1, t-1) - A_expr*(2*t-1)/(t-1))
    L3 = sp.simplify(binom_g(2*t-2, t) - A_expr)
    L4 = sp.simplify(binom_g(2*t-2, t-1) - A_expr*t/(t-1))
    ff_lo = ff(t-2, nn).rewrite(sp.gamma)
    ff_hi = ff(2*t-2, nn).rewrite(sp.gamma)
    L5 = sp.simplify(binom_g(2*t-jk, t) - A_expr*ff_lo/ff_hi)
    ff_lo1 = ff(t-1, nn).rewrite(sp.gamma)
    L6 = sp.simplify(binom_g(2*t-jk, t-1) - A_expr*t*ff_lo1/((t-1)*ff_hi))
    ok_jk = all(x == 0 for x in (L1, L2, L3, L4, L5, L6))
    lemma_ok = lemma_ok and ok_jk
    n_g1["checked"] += 6
    if not ok_jk:
        n_g1["bad"] += 6
        lemma_detail.append(jk)

# engine identity samples: 20 points per (jk, family)
for jk in NEW_JK:
    j = jk - 2
    Pn, Qn = derive_PQ(jk, "num")
    Pc, Qc = derive_PQ(jk, "cross")
    Pnc = [int(c) for c in Pn.all_coeffs()]
    Qnc = [int(c) for c in Qn.all_coeffs()]
    Pcc = [int(c) for c in Pc.all_coeffs()]
    Qcc = [int(c) for c in Qc.all_coeffs()]
    for tv in range(jk + 1, jk + 21):
        q = tv + 1
        A = comb(2*tv-2, tv-2)
        num_eng = raw_S(defic_profile(jk, 1, q, 3), q) - 2*Phi3(tv)
        d_eng = (raw_S(defic_profile(jk, 1, q, 3), q)
                 - raw_S(defic_profile(2, 2, q, 3), q))
        v1 = Fraction(A) * Fraction(pev(Pnc, tv), pev(Qnc, tv)) - (jk + 3)
        v2 = Fraction(A) * Fraction(pev(Pcc, tv), pev(Qcc, tv)) - (jk - 3)
        n_g1["checked"] += 2
        if v1 != num_eng:
            n_g1["bad"] += 1
            print("G1 num identity fail", jk, tv)
        if v2 != d_eng:
            n_g1["bad"] += 1
            print("G1 cross identity fail", jk, tv)

# tables + published regression
P16r, Q16r = derive_PQ(18, "num")
P18r, _ = derive_PQ(18, "cross")
tab_ok = ([int(c) for c in P16r.all_coeffs()] == NUM_P_16
          and [int(c) for c in P18r.all_coeffs()] == CROSS_P_18)
for jk in NEW_JK:
    n_ = jk - 2
    Pn, Qn = derive_PQ(jk, "num")
    Pc, Qc = derive_PQ(jk, "cross")
    Qcl = closed_Q(jk)
    tab_ok = tab_ok and (
        Pn.LC() == 1 and Pn.degree() == jk // 2 + 1
        and Pc.LC() == 1 and Pc.degree() == jk // 2 + 1
        and sp.expand(Qn.as_expr() - Qcl) == 0
        and sp.expand(Qc.as_expr() - Qcl) == 0
        and sp.Poly(Qcl, t_sym).LC() == 2**(int(sp.ceiling(sp.Rational(n_, 2))) + n_ // 2))
    n_g1["checked"] += 6
n_g1["bad"] += 0 if tab_ok else 1

# K8080 product form (verified for jk=17,18 in prior kits; check 19..22)
pf_results = {}
for jk in NEW_JK:
    Pn, _ = derive_PQ(jk, "num")
    Pc, _ = derive_PQ(jk, "cross")
    okn = sp.expand(product_form_P(jk, "num") - Pn.as_expr()) == 0
    okc = sp.expand(product_form_P(jk, "cross") - Pc.as_expr()) == 0
    pf_results[jk] = bool(okn and okc)
    n_g1["checked"] += 2
gate("G1 symbolic Pascal lemma (gamma algebra, 6 identities x jk=19..22) + "
     "engine identity samples (20 pts x 2 families x 4 jk, constants -(jk+3)/"
     "-(jk-3)) + tables + NUM_P_16/CROSS_P_18 regression + product form "
     f"(jk: {pf_results})",
     n_g1["bad"] == 0, f"{n_g1['checked']} checks, {n_g1['bad']} bad, "
     f"lemma_ok={lemma_ok}")
report["gates"]["G1"] = n_g1
report["product_form_19_22"] = pf_results

# ------- G1b: all-jk symbolic identity (strongest form, NEW) -------
# num_jk = A*P/Q - (jk+3) and Delta_jk = A*P/Q - (jk-3) hold for ALL
# (t, jk): the full raw_S compositions are verified symbolically in
# (t, jk) via gamma algebra. This promotes the K8144 generalized
# additive constants from jk=17..22 evidence to an all-jk theorem
# (identity level; the closed-form raw_S is tied to the engine
# implementation by the G1 integer samples).
j_sym = sp.symbols('j', integer=True, positive=True)
n_sym = j_sym - 2
A_g = sp.gamma(2*t_sym-1)/(sp.gamma(t_sym-1)*sp.gamma(t_sym+1))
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
n_g1b = {"checked": 0, "bad": 0}
# L5 symbolic n: piecewise with t>=2 branch 0 (domain t>=jk+1>=3)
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
    print("G1b L5 fail:", L5s)
# L6 symbolic n
L6s = sp.simplify(binom_g(2*t_sym-j_sym, t_sym-1)
                  - A_g*t_sym*ff(t_sym-1, n_sym).rewrite(sp.gamma)
                  / ((t_sym-1)*ff(2*t_sym-2, n_sym).rewrite(sp.gamma)))
n_g1b["checked"] += 1
if L6s != 0:
    n_g1b["bad"] += 1
    print("G1b L6 fail:", L6s)
# full compositions, symbolic (t, jk)
comp_num = sp.simplify(A_g*R_num_g - (j_sym+3) - (rawS_j - Phi3x2))
comp_cross = sp.simplify(A_g*R_cross_g - (j_sym-3) - (rawS_j - rawS_2))
n_g1b["checked"] += 2
if comp_num != 0:
    n_g1b["bad"] += 1
    print("G1b num composition fail")
if comp_cross != 0:
    n_g1b["bad"] += 1
    print("G1b cross composition fail")
gate("G1b all-jk symbolic identity: num_jk = A*P/Q - (jk+3), Delta_jk = "
     "A*P/Q - (jk-3) for ALL (t, jk) via symbolic-jk gamma algebra "
     "(raw_S compositions both families; L5 on the t>=2 domain branch)",
     n_g1b["bad"] == 0, f"{n_g1b['checked']} checks, {n_g1b['bad']} bad")
report["gates"]["G1b"] = n_g1b

# ---------------- G2: Sturm isolation ----------------
n_g2 = {"checked": 0, "bad": 0}
for jk in NEW_JK:
    j = jk - 2
    Pn, Qn = derive_PQ(jk, "num")
    Pc, Qc = derive_PQ(jk, "cross")
    pen, pec = Pn.as_expr(), Pc.as_expr()
    tstar = TSTAR[j]
    tc = TC[jk]
    checks = [
        count_roots(pen, jk, sp.oo) == 1,
        count_roots(pen, tstar - 1, tstar) == 1,
        pen.subs(t_sym, jk) < 0,
        pen.subs(t_sym, tstar) > 0,
        count_roots(pec, jk, sp.oo) == 1,
        count_roots(pec, tc - 1, tc) == 1,
        pec.subs(t_sym, jk) < 0,
        pec.subs(t_sym, tc) > 0,
        Pn.LC() == 1, Pc.LC() == 1,
    ]
    n_g2["checked"] += len(checks)
    if not all(checks):
        n_g2["bad"] += len(checks)
        print("G2 fail", jk, checks)
# published isolation regression at jk=17,18
for jk, tstar, tc in ((17, 1081395, 1015859), (18, 2293819, 2162747)):
    Pn, _ = derive_PQ(jk, "num")
    Pc, _ = derive_PQ(jk, "cross")
    pen, pec = Pn.as_expr(), Pc.as_expr()
    checks = [count_roots(pen, tstar-1, tstar) == 1, pen.subs(t_sym, tstar) > 0,
              count_roots(pec, tc-1, tc) == 1, pec.subs(t_sym, tc) > 0]
    n_g2["checked"] += len(checks)
    if not all(checks):
        n_g2["bad"] += len(checks)
        print("G2 regression fail", jk)
gate("G2 Sturm isolation: single root in [jk,oo) inside declared unit "
     "intervals for num jk=19..22 (t* = 4849731/10223691/21495892/45088862) "
     "and cross jk=19..22 (tc = 4587587/9699403/20447316/42991710), "
     "P(jk) < 0; regression jk=17,18",
     n_g2["bad"] == 0, f"{n_g2['checked']} checks, {n_g2['bad']} bad")
report["gates"]["G2"] = n_g2

# ---------------- G3: monotonicity (N root-free positive) ----------------
n_g3 = {"checked": 0, "bad": 0}
for jk in NEW_JK:
    j = jk - 2
    Pn, Qn = derive_PQ(jk, "num")
    Pc, Qc = derive_PQ(jk, "cross")
    Nn = N_of(Qn.as_expr())
    Nc = N_of(Qc.as_expr())
    tstar = TSTAR[j]
    tc = TC[jk]
    checks = [count_roots(Nn, tstar, sp.oo) == 0, Nn.subs(t_sym, tstar) > 0,
              count_roots(Nc, tc, sp.oo) == 0, Nc.subs(t_sym, tc) > 0]
    n_g3["checked"] += len(checks)
    if not all(checks):
        n_g3["bad"] += len(checks)
        print("G3 fail", jk)
gate("G3 N root-free positive on [t*,oo)/[tc,oo), jk=19..22 "
     "(A/Q strictly increasing past the decisive points)",
     n_g3["bad"] == 0, f"{n_g3['checked']} checks, {n_g3['bad']} bad")
report["gates"]["G3"] = n_g3

# ---------------- G4: interval magnitude ----------------
n_g4 = {"checked": 0, "bad": 0}
# Lemma C(2m,m) >= 4^m/(2 sqrt m): induction step (2m+1)^2 >= 4m(m+1)
# symbolic + base m=1 equality + numeric spot checks
m_sym = sp.symbols('m', integer=True, positive=True)
step_ok = sp.expand((2*m_sym+1)**2 - 4*m_sym*(m_sym+1)) == 1
base_ok = _math_comb(2, 1) == 2 and 2**1 == 2  # 4^1/(2*1) = 2
spot_ok = all(_math_comb(2*mm, mm) * 2 * mm >= 4**mm for mm in range(1, 300))
n_g4["checked"] += 3
if not (step_ok and base_ok and spot_ok):
    n_g4["bad"] += 3
    print("G4 lemma fail")

def bl2(x):
    return int(x).bit_length()

def log2_A_lower(tv):
    """log2 A(tv) >= 2(tv-1) - 2 - ceil(bl2(tv-1)/2), rigorous.
    A = C(2tv-2, tv-2) = C(2m,m)*(m)/(tv) with m = tv-1; C(2m,m) >=
    4^m/(2 sqrt m) and sqrt m < 2^(bl2(m)/2), (tv-1)/tv >= 1/2."""
    m = tv - 1
    return 2*(tv-1) - 2 - (bl2(m) + 1) // 2 - 1  # extra -1 for (t-1)/t >= 1/2

def log2_Q_upper(tv, jk):
    n_ = jk - 2
    # Q <= 2^ceil(n/2) * t * (2t)^(n/2) = 2^(ceil(n/2)+n/2) * t^(n/2+1)
    return int(sp.ceiling(sp.Rational(n_, 2))) + n_ // 2 + (n_ // 2 + 1) * bl2(tv)

mag_detail = []
for jk in NEW_JK:
    j = jk - 2
    n_ = jk - 2
    tstar = TSTAR[j]
    tc = TC[jk]
    # num: need A/Q >= (jk+3)+2 = jk+5 at t >= tstar (A/Q increasing by G3)
    need_n = bl2(jk + 5)
    lb_n = log2_A_lower(tstar) - log2_Q_upper(tstar, jk)
    # cross: need A/Q >= (jk-3)+2 = jk-1 at t >= tc
    need_c = bl2(jk - 1)
    lb_c = log2_A_lower(tc) - log2_Q_upper(tc, jk)
    ok = lb_n >= need_n and lb_c >= need_c
    mag_detail.append({"jk": jk, "lb_num": lb_n, "need_num": need_n,
                       "lb_cross": lb_c, "need_cross": need_c, "ok": bool(ok)})
    n_g4["checked"] += 2
    if not ok:
        n_g4["bad"] += 2
        print("G4 magnitude fail", jk, lb_n, need_n, lb_c, need_c)
gate("G4 interval magnitude: A(t*)/Q(t*) >= jk+5, A(tc)/Q(tc) >= jk-1 for "
     "jk=19..22 via C(2m,m) >= 4^m/(2 sqrt m) (induction-verified) + "
     "Q upper bound, exact integer log2 arithmetic",
     n_g4["bad"] == 0, f"{n_g4['checked']} checks, {n_g4['bad']} bad; "
     f"worst margins {min(d['lb_num']-d['need_num'] for d in mag_detail)} / "
     f"{min(d['lb_cross']-d['need_cross'] for d in mag_detail)} bits")
report["gates"]["G4"] = n_g4
report["magnitude_details"] = mag_detail

# ---------------- G5: dichotomy arithmetic ----------------
n_g5 = {"checked": 0, "bad": 0}
for jk in NEW_JK:
    j = jk - 2
    cn = jk + 3
    cc = jk - 3
    # below root (P <= -1 integer): num <= -A/Q - cn <= -(cn+1) <= -1
    # cross: Delta <= -A/Q - cc <= -(cc+1) <= -2  (cc >= 16)
    # above root (P >= 1): num >= A/Q - cn >= 2 by G3+G4; same cross.
    checks = [cn >= 4, cc >= 16, cn + 2 <= 2**bl2(cn + 2), cc + 2 <= 2**bl2(cc + 2)]
    n_g5["checked"] += len(checks)
    if not all(checks):
        n_g5["bad"] += len(checks)
        print("G5 fail", jk)
gate("G5 dichotomy arithmetic (below: num <= -1, Delta <= -2 automatic; "
     "above: >= 2 by G3 monotonicity + G4 magnitude), jk=19..22",
     n_g5["bad"] == 0, f"{n_g5['checked']} checks, {n_g5['bad']} bad")
report["gates"]["G5"] = n_g5

# ---------------- G6: offset + eps ----------------
n_g6 = {"checked": 0, "bad": 0}
eps_report = {}
for jk in NEW_JK:
    j = jk - 2
    tstar = TSTAR[j]
    tc = TC[jk]
    off = tstar - tc
    ok_off = off == 2**(jk-1) and CROSS_ROW[jk] == QSTAR[j] - 2**(jk-1)
    n_g6["checked"] += 2
    if not ok_off:
        n_g6["bad"] += 2
        print("G6 offset fail", jk)
    # eps refinement (2^-30)
    Pn, _ = derive_PQ(jk, "num")
    Pc, _ = derive_PQ(jk, "cross")
    pen, pec = Pn.as_expr(), Pc.as_expr()
    def refine(expr, lo, hi, bits=30):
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
    rn_lo, rn_hi = refine(pen, tstar-1, tstar)
    rc_lo, rc_hi = refine(pec, tc-1, tc)
    eps_lo = (rn_lo - 2**(jk-1)) - rc_hi
    eps_hi = (rn_hi - 2**(jk-1)) - rc_lo
    frac_c_hi = rc_hi - (tc - 1)
    ok_eps = (0 < eps_lo and eps_hi < 1 and eps_lo + frac_c_hi < 1)
    ok_decl = (float(eps_lo) >= EPS_DECL[jk][0] - 1e-6
               and float(eps_hi) <= EPS_DECL[jk][1] + 1e-6)
    n_g6["checked"] += 2
    if not (ok_eps and ok_decl):
        n_g6["bad"] += 2
        print("G6 eps fail", jk, float(eps_lo), float(eps_hi))
    eps_report[jk] = [str(eps_lo), str(eps_hi)]
# published offset regression jk=5..18
reg_ok = all(QSTAR[jk-2] - 2**(jk-1) == CROSS_ROW[jk] for jk in range(5, 23))
n_g6["checked"] += 1
if not reg_ok:
    n_g6["bad"] += 1
    print("G6 published row regression fail")
gate("G6 offset t*-tc == 2^(jk-1) for jk=19..22 + eps_jk in (0,1) with "
     "frac(r_c)+eps < 1 (2^-30) + full-row offset regression jk=5..22",
     n_g6["bad"] == 0, f"{n_g6['checked']} checks, {n_g6['bad']} bad")
report["gates"]["G6"] = n_g6
report["eps_intervals"] = eps_report

# ---------------- G7: winner-map blocks 17..20 ----------------
n_g7 = {"checked": 0, "bad": 0}
for jk in NEW_JK:
    j = jk - 2
    ok = (QSTAR[j-1] <= CROSS_ROW[jk] <= QSTAR[j]
          and TSTAR[j-1] < TC[jk] < TSTAR[j]
          and CROSS_ROW[jk] - QSTAR[j-1] >= 1
          and QSTAR[j] - CROSS_ROW[jk] >= 1)
    n_g7["checked"] += 3
    if not ok:
        n_g7["bad"] += 3
        print("G7 fail", jk)
gate("G7 winner-map blocks 17..20: cross(jk) strictly inside block j "
     "= [q*_{j-1}, q*_j), ladder side B(j+2,1)",
     n_g7["bad"] == 0, f"{n_g7['checked']} checks, {n_g7['bad']} bad")
report["gates"]["G7"] = n_g7

# ---------------- G8: full rows ----------------
n_g8 = {"checked": 0, "bad": 0}
row_thr = [QSTAR[j] for j in range(1, 21)]
row_cross = [CROSS_ROW[jk] for jk in range(4, 23)]
mono_thr = all(row_thr[i] < row_thr[i+1] for i in range(19))
mono_cross = all(row_cross[i] < row_cross[i+1] for i in range(18))
off_all = all(QSTAR[jk-2] - 2**(jk-1) == CROSS_ROW[jk] for jk in range(5, 23))
growth_ok = all(Fraction(row_thr[i+1], row_thr[i]) > 2 for i in range(19))
checks = [mono_thr, mono_cross, off_all, growth_ok,
          row_thr == [10, 28, 73, 179, 421, 967, 2186, 4878, 10770, 23574,
                      51227, 110625, 237607, 507949, 1081396, 2293820,
                      4849732, 10223692, 21495893, 45088863],
          row_cross == [20, 57, 147, 357, 839, 1930, 4366, 9746, 21526,
                        47131, 102433, 221223, 475181, 1015860, 2162748,
                        4587588, 9699404, 20447317, 42991711]]
n_g8["checked"] += len(checks)
if not all(checks):
    n_g8["bad"] += len(checks)
    print("G8 fail", checks)
gate("G8 full rows: threshold j=1..20 (16 published + 4 new), cross "
     "jk=4..22, offset identity jk=5..22, strict monotonicity, growth > 2",
     n_g8["bad"] == 0, f"{n_g8['checked']} checks, {n_g8['bad']} bad")
report["gates"]["G8"] = n_g8

report["all_pass"] = len(fails) == 0
report["threshold_row"] = row_thr
report["cross_row"] = row_cross
report["tstar_new"] = {str(j): TSTAR[j] for j in range(17, 21)}
report["tc_new"] = {str(jk): TC[jk] for jk in NEW_JK}
out = os.path.join(OUT_DIR, "row17_20_verification.json")
with open(out, "w") as f:
    json.dump(report, f, indent=1, default=str)
print()
if fails:
    print(f"{len(fails)} GATE FAILURES")
    sys.exit(1)
print("ALL GATES PASS")
