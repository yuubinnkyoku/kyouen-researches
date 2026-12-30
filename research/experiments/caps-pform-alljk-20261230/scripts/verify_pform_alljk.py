#!/usr/bin/env python3
"""CAPS product form (K8080) ALL-JK theorem kit (fast lane,
kit caps-pform-alljk-20261230).

THEOREM (all-jk product form, both families, both parities).
Let n = jk - 2 >= 1, half = (n+1)//2, fl = n//2 (parity split:
n = 2s -> half = fl = s; n = 2s+1 -> half = s+1, fl = s),
O_n(t) = prod_{i=1}^{fl} (2t - 2i - 1),
B_num(t) = (1-2jk)t + (jk+2), B_cross(t) = (3-2jk)t + (jk+2),
D(t) = 2^half * B(t) * O_n(t) + FF(t - half - 1, fl) * (t^2 + t - 2n - 2),
Q_n(t) = 2^ceil(n/2) (t-1) O_n(t)  (K8076 closed form).

For BOTH families (num, cross) and BOTH parities, as an identity of
rational functions in (t, s):

    R(t, jk) * Q_n(t) - D(t) == 0   for all (t, s),

where R is the engine quotient of the family (K8145 G1b). Hence
R = D/Q_n for every jk: after clearing the K8076 closed-form
denominator, the numerator of the engine quotient admits the K8080
product form for EVERY jk (previously verified only at isolated jk).

Proof (machine-checked): cancel(together(R*Q - D)) followed by
gammasimp leaves exactly c(t,s) * (t*Gamma(t) - Gamma(t+1)) with a
universal rational c; the bracket vanishes identically by the gamma
recurrence Gamma(z+1) = z Gamma(z) (the defining functional
equation). Gate G1 applies the recurrence (subs) and checks 0.

At jk = 3..22 the derived monic numerator P_jk (num and cross) is
EQUAL to D (gate G2 regression), i.e. Q_n is exactly the reduced
denominator there and P is monic of degree jk//2 + 1 (gate G3).
The all-jk claim is R = D/Q_n as rational functions; P = D beyond
jk = 22 is a further (plausible, unclaimed) statement.

Gates (fail-closed):
  G1  four symbolic cases (num/cross x even/odd n) with symbolic
      (t, s): residual after gammasimp has the form
      c(t,s)*(t*Gamma(t) - Gamma(t+1)); after applying the gamma
      recurrence the expression is exactly 0.
  G2  numeric regression jk = 3..22, both families: derived P (via
      cancel/together of R) == expand(product form D), and derived
      Q == closed form Q_n.
  G3  tables: P monic of degree jk//2+1, LC(Q_n) = 2^(ceil(n/2)+n/2),
      jk = 3..22 (K8076/K8080 regressions).
"""
import json
import os
import sys
sys.set_int_max_str_digits(0)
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

t, s = sp.symbols('t s', integer=True, positive=True)
t_sym = t

def fg(x, m):
    return sp.gamma(x+1)/sp.gamma(x-m+1)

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

def product_form_P(jk, family):
    n = jk - 2
    half = (n + 1) // 2
    fl = n // 2
    O = sp.Integer(1)
    for i in range(1, fl + 1):
        O = O * (2*t_sym - 2*i - 1)
    B = ((1 - 2*jk)*t_sym + (jk + 2)) if family == "num" else ((3 - 2*jk)*t_sym + (jk + 2))
    return sp.expand(2**half * B * O + ff(t_sym - half - 1, fl) * (t_sym**2 + t_sym - 2*n - 2))

def closed_Q(jk):
    n = jk - 2
    Q = 2**int(sp.ceiling(sp.Rational(n, 2))) * (t_sym - 1)
    for i in range(1, n // 2 + 1):
        Q = Q * (2*t_sym - 2*i - 1)
    return sp.expand(Q)

report = {"gates": {}}

# ---------------- G1: four symbolic cases ----------------
def case(family, n, half, fl):
    jk = n + 2
    O = 2**fl * fg(t - sp.Rational(3, 2), fl)
    if family == 'num':
        R = (2*(2*t-1)/(t-1) + (t-jk)*(2*t-1)/(t-1)
             + 2*fg(t-2, n)/fg(2*t-2, n)
             + t*fg(t-1, n)/fg(2*t-2, n) - (4+2*t))
        B = (1-2*jk)*t + (jk+2)
    else:
        R = (-2 + (6-t-jk)*t/(t-1) + (t-jk)
             + 2*fg(t-2, n)/fg(2*t-2, n)
             + (t-1)*t*fg(t-2, n-1)/fg(2*t-2, n))
        B = (3-2*jk)*t + (jk+2)
    D = 2**half * B * O + fg(t-half-1, fl)*(t**2 + t - 2*n - 2)
    Q = 2**half * (t-1) * O
    diff = sp.cancel(sp.together(R*Q - D))
    d2 = sp.gammasimp(diff)
    # d2 must be c(t,s) * (t*Gamma(t) - Gamma(t+1)); apply the gamma
    # recurrence Gamma(z+1) = z Gamma(z) inside the bracket
    d3 = sp.simplify(d2.subs(sp.gamma(t+1), t*sp.gamma(t)))
    return d2, d3

n_g1 = {"checked": 0, "bad": 0}
g1_details = {}
for family, par in (("num", "even"), ("cross", "even"),
                    ("num", "odd"), ("cross", "odd")):
    n = 2*s if par == "even" else 2*s + 1
    half = s if par == "even" else s + 1
    fl = s
    d2, d3 = case(family, n, half, fl)
    ok = (d3 == 0)
    has_bracket = d2.has(sp.gamma(t)) and d2.has(sp.gamma(t+1))
    n_g1["checked"] += 2
    if not (ok and has_bracket):
        n_g1["bad"] += 2
        print(f"G1 fail {family}/{par}: d3={d3}")
    g1_details[f"{family}/{par}"] = {
        "residual_form": str(d2)[:120],
        "zero_after_recurrence": bool(ok),
    }
gate("G1 all-jk product form, 4 symbolic cases (num/cross x even/odd n): "
     "R*Q_n - D reduces to c(t,s)*(t*Gamma(t)-Gamma(t+1)) == 0 by the "
     "gamma recurrence",
     n_g1["bad"] == 0, f"{n_g1['checked']} checks, {n_g1['bad']} bad")
report["gates"]["G1"] = n_g1
report["g1_residual_forms"] = g1_details

# ---------------- G2: numeric regression jk=3..22 ----------------
n_g2 = {"checked": 0, "bad": 0}
for jk in range(3, 23):
    for family in ("num", "cross"):
        P, Q = derive_PQ(jk, family)
        ok_p = sp.expand(P.as_expr() - product_form_P(jk, family)) == 0
        ok_q = sp.expand(Q.as_expr() - closed_Q(jk)) == 0
        n_g2["checked"] += 2
        if not (ok_p and ok_q):
            n_g2["bad"] += 2
            print(f"G2 fail jk={jk} {family}")
gate("G2 numeric regression jk=3..22 both families: derived P == product "
     "form D, derived Q == closed form Q_n",
     n_g2["bad"] == 0, f"{n_g2['checked']} checks, {n_g2['bad']} bad")
report["gates"]["G2"] = n_g2

# ---------------- G3: tables ----------------
n_g3 = {"checked": 0, "bad": 0}
for jk in range(3, 23):
    n_ = jk - 2
    for family in ("num", "cross"):
        P, Q = derive_PQ(jk, family)
        ok = (P.LC() == 1 and P.degree() == jk // 2 + 1
              and Q.LC() == 2**(int(sp.ceiling(sp.Rational(n_, 2))) + n_ // 2)
              and Q.degree() == n_ // 2 + 1)
        n_g3["checked"] += 1
        if not ok:
            n_g3["bad"] += 1
            print(f"G3 fail jk={jk} {family}")
gate("G3 tables jk=3..22: P monic deg jk//2+1, LC(Q) = 2^(ceil(n/2)+n/2), "
     "deg Q = n//2+1 (K8076/K8080 regressions)",
     n_g3["bad"] == 0, f"{n_g3['checked']} checks, {n_g3['bad']} bad")
report["gates"]["G3"] = n_g3

report["all_pass"] = len(fails) == 0
out = os.path.join(OUT_DIR, "pform_alljk_verification.json")
with open(out, "w") as f:
    json.dump(report, f, indent=1, default=str)
print()
if fails:
    print(f"{len(fails)} GATE FAILURES")
    sys.exit(1)
print("ALL GATES PASS")
