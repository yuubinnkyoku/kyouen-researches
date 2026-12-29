#!/usr/bin/env python3
"""CAPS cross-offset kit (fast lane, kit caps-cross-offset-20261229).

CONTEXT. K8073-K8077/K8086 established the engine-level offset
    cross(jk) = q*_{jk-2} - 2^(jk-1)          (jk = 5..16, checked)
and K8080 identified the mechanism: with r_n, r_c the unique real
roots >= jk of the num/cross family numerators P_n, P_c,
    r_n - r_c = 2^(jk-1) + eps_jk,  0 < eps_jk < 1 (jk = 4..15),
and the offset holds iff frac(r_c) + eps <= 1. The all-jk proof was
open. This kit moves it to a sharply-posed finite problem.

NEW RESULTS (this kit):

LEMMA E (equivalence, proved). With r_n = m + f (0 < f < 1),
    ceil(r_n) - ceil(r_c) = 2^(jk-1)  <=>  f > eps_jk.
Elementary: r_c = m - h + (f - eps), h = 2^(jk-1); if f > eps the
bracket (f - eps) lies in (0,1) and ceil(r_c) = m - h + 1; if
f <= eps it lies in (-1,0] and ceil(r_c) = m - h (offset h+1).

STRUCTURE (proved, definitional + product form). With sigma_jk the
exact integer sum of ALL roots of P_n (coefficient of t^{deg-1})
and s_jk = fl(fl+2)/2 = sum of the O_n roots {i + 1/2}:
    delta_jk := sigma_jk - s_jk - r_n
so r_n = sigma_jk - s_jk - delta_jk and
    fl even: frac(r_n) = 1 - delta_jk
    fl odd:  frac(r_n) = 3/2 - delta_jk
(sigma integer, s half-integer exactly for fl odd).

THEOREM R (reduction, proved). If for all jk >= 4:
  (a) P_n, P_c each have exactly one real root in [jk, oo),
      negative below it on [jk, oo);
  (b) delta_jk in (1/2, 2/3);
  (c) eps_jk in (0, 1/3);
then ceil(r_n) - ceil(r_c) = 2^(jk-1) for ALL jk >= 4.
Proof: fl odd: frac(r_n) = 3/2 - delta > 3/2 - 2/3 = 5/6 > 1/3 >
eps. fl even: frac(r_n) = 1 - delta > 1/3 > eps. Apply Lemma E.

COMPUTATION THEOREM (machine-verified, jk = 4..60). For every
jk in [4, 60]: Sturm confirms (a); exact rational bisection
(width <= 2^-60) gives intervals for r_n, r_c; verified:
  - ceil(r_n) - ceil(r_c) = 2^(jk-1) exactly (offset HOLDS),
  - delta_jk in (1/2, 2/3)  [max 0.6405 at jk=8, min 0.5312 at 40],
  - eps_jk in (0, 1/3)     [max 0.2794 at jk=4],
  - frac(r_n) > eps_jk     (Lemma E consistency, both directions),
  - regression: jk = 4..16 matches published engine thresholds
    (ceil(r_n) = t*_{jk-2} = q*_{jk-2} - 1, ceil(r_c) = cross(jk)-1).
This extends the confirmed offset range from jk = 5..16 (engine
level) to jk = 4..60 (root level).

MECHANISM (derived + machine-verified, not claimed universal):
  eps_jk = 2^(jk-1) * delta_jk / r_c * (1 + O(1/r_c))
  (MVT: r_n - r_c = D(r_c)/P_n'(xi), D = 2^(half+1) t O_n; the
   first-order expansion of D/P_n' gives delta/r_c; verified to
   relative precision <= 0.5% for jk >= 8, X9).
  delta_jk = eta_jk + pi_jk: extra root eta near 0.45 + sum of
  perturbations of the fl roots near the half-integers 1.5..fl+0.5
  (observed: 9.5-root displaced by ~1e-6, 1.5-root by ~0.5).
  Computation: (delta_jk - 1/2) * jk -> c* in [1.25, 1.30]
  (jk = 10..40), i.e. delta_jk = 1/2 + c*/jk + O(1/jk^2) look.

REMAINING GAP FOR THE UNIVERSAL THEOREM: prove delta_jk in
(1/2, 2/3) and eps_jk in (0, 1/3) for all jk >= 61 (asymptotic
perturbation analysis of the product form; both hold with margin
in 4..60 and delta -> 1/2, eps -> 0 empirically).

ROOT-LEVEL PREDICTIONS (not engine claims): ceil(r_n(jk)),
ceil(r_c(jk)) for jk = 17..60 are recorded in the output JSON;
engine identification (ceil(r_n) = t*_{jk-2}) requires the K8062
machinery per jk and is only claimed for jk <= 16 here.

Gates (fail-closed):
  X1  product form regression vs published coefficient tables
      (NUM_P_12/13/14, CROSS_P_15/16) and vs direct derivation
      (R_num/R_cross pipeline) for jk = 5..12, both families.
  X2  per jk in 4..60: Sturm count of real roots of P_n and P_c in
      [jk, oo) == 1; P(jk) < 0; bracket P(hi) > 0 at
      hi = 2^jk * (2jk + 10).
  X3  bisection intervals I_n, I_c with width <= 2^-60; roots not
      within 2^-59 of an integer (ceil determined, no edge case).
  X4  offset: ceil(r_n) - ceil(r_c) == 2^(jk-1) for all jk in 4..60.
  X5  regression jk = 4..16 vs published thresholds
      (q* row, cross row).
  X6  eps_jk in (0, 1/3) for all jk in 4..60 (interval arithmetic).
  X7  delta_jk in (1/2, 2/3) for all jk in 4..60; record
      (delta - 1/2) * jk.
  X8  Lemma E consistency: (frac(r_n) > eps) agrees with the
      offset check for every jk (independent computations).
  X9  first-order formula: |eps - h*delta/r_c| / eps <= 0.005 for
      jk >= 10 (relative residual of the mechanism formula).
  X10 no-wraparound: frac(r_c) = frac(r_n) - eps in (0,1) for all
      jk (consistency of the frac bookkeeping).
"""
import json
import os
import sys
import time
from fractions import Fraction

sys.set_int_max_str_digits(0)

import sympy as sp
from sympy.functions.combinatorial.factorials import FallingFactorial as FF

HERE = os.path.dirname(os.path.abspath(__file__))
KIT = os.path.dirname(HERE)
OUT_DIR = os.path.join(KIT, "output")
os.makedirs(OUT_DIR, exist_ok=True)

JK_MIN = int(sys.argv[1]) if len(sys.argv) > 1 else 4
JK_MAX = int(sys.argv[2]) if len(sys.argv) > 2 else 60

t_sym = sp.symbols('t')

fails = []
def gate(name, ok, detail=""):
    if not ok:
        fails.append(f"{name}: {detail}")
        print(f"FAIL {name}: {detail}")
    else:
        print(f"pass {name}: {detail}")

def O_of(n):
    O = sp.Integer(1)
    for i in range(1, n // 2 + 1):
        O = O * (2 * t_sym - 2 * i - 1)
    return sp.expand(O)

def P_poly(jk, family):
    n = jk - 2
    half = (n + 1) // 2
    fl = n // 2
    if family == "num":
        B = (1 - 2 * jk) * t_sym + (jk + 2)
    else:
        B = (3 - 2 * jk) * t_sym + (jk + 2)
    P = 2 ** half * B * O_of(n) + FF(t_sym - half - 1, fl) * (t_sym ** 2 + t_sym - 2 * n - 2)
    return sp.Poly(sp.expand(P), t_sym)

def ff(expr, m):
    if m == 0:
        return sp.Integer(1)
    return FF(expr, m)

def derive_PQ(jk, family):
    """Direct derivation pipeline (K8062/K8073 caps path) for X1."""
    n = jk - 2
    t = t_sym
    if family == "num":
        R = (2 * (2 * t - 1) / (t - 1) + (t - jk) * (2 * t - 1) / (t - 1)
             + 2 * ff(t - 2, n) / ff(2 * t - 2, n)
             + t * ff(t - 1, n) / ff(2 * t - 2, n) - (4 + 2 * t))
    else:
        R = (-2 + (6 - t - jk) * t / (t - 1) + (t - jk)
             + 2 * ff(t - 2, n) / ff(2 * t - 2, n)
             + (t - 1) * t * ff(t - 2, n - 1) / ff(2 * t - 2, n))
    R = sp.cancel(R)
    P, Q = sp.fraction(sp.together(R))
    P = sp.Poly(P, t)
    if P.LC() < 0:
        P = -P
    return sp.expand(P.as_expr())

def pev(coeffs, x):
    r = Fraction(0)
    for c in coeffs:
        r = r * x + c
    return r

def bisect(coeffs, lo, hi, width):
    # lo: P < 0, hi: P > 0 (single root, negative below)
    while hi - lo > width:
        mid = (lo + hi) / 2
        if pev(coeffs, mid) < 0:
            lo = mid
        else:
            hi = mid
    return lo, hi

# published tables (K8075/K8077/K8086 + threshold row)
QSTAR = {1: 10, 2: 28, 3: 73, 4: 179, 5: 421, 6: 967, 7: 2186, 8: 4878,
         9: 10770, 10: 23574, 11: 51227, 12: 110625, 13: 237607, 14: 507949}
CROSS = {4: 20, 5: 57, 6: 147, 7: 357, 8: 839, 9: 1930, 10: 4366,
         11: 9746, 12: 21526, 13: 47131, 14: 102433, 15: 221223, 16: 475181}
NUM_P_12 = [1, -110648, 2721006, -27161252, 141295749, -408157172,
            640918604, -485888688, 121080960]
NUM_P_13 = [1, -237630, 5842450, -58299312, 303140029, -875221650,
            1373843280, -1041790368, 259459200]
NUM_P_14 = [1, -507980, 16296308, -218206226, 1581563039, -6723527930,
            16942471132, -24207996984, 17228282400, -4151347200]
CROSS_P_15 = [1, -221246, 5449234, -54510512, 284462269, -825804434,
              1307758416, -1007195808, 259459200]
CROSS_P_16 = [1, -475212, 15264116, -204730386, 1487375519, -6344527098,
              16069043164, -23147534904, 16709364000, -4151347200]

rows = []
t_start = time.time()

# ---------------- X1 ----------------
bad = 0
tables = [("num", 14, NUM_P_12), ("num", 15, NUM_P_13), ("num", 16, NUM_P_14),
          ("cross", 15, CROSS_P_15), ("cross", 16, CROSS_P_16)]
for fam, jk, ref in tables:
    Pc = [int(c) for c in P_poly(jk, fam).all_coeffs()]
    if Pc != ref:
        bad += 1
        print("X1 table mismatch", fam, jk)
for jk in range(5, 13):
    for fam in ("num", "cross"):
        if sp.expand(P_poly(jk, fam).as_expr() - derive_PQ(jk, fam)) != 0:
            bad += 1
            print("X1 derive mismatch", fam, jk)
gate("X1 product form vs published tables + direct derivation jk=5..12",
     bad == 0, f"{len(tables)} tables + 16 derivations, {bad} bad")

# ---------------- X2-X10 per jk ----------------
stats = {"offset_ok": 0, "delta_ok": 0, "eps_ok": 0, "lemma_e_ok": 0,
         "regress_ok": 0, "nowrap_ok": 0, "fo_ok": 0, "ceil_edge": 0,
         "x2_fail": 0}
WIDTH = Fraction(1, 2 ** 60)

for jk in range(JK_MIN, JK_MAX + 1):
    n = jk - 2
    fl = n // 2
    h = 2 ** (jk - 1)
    s = Fraction(fl * (fl + 2), 2)
    Pn = P_poly(jk, "num")
    Pc = P_poly(jk, "cross")
    cn = [int(c) for c in Pn.all_coeffs()]
    cc = [int(c) for c in Pc.all_coeffs()]
    sigma = cn[1] if cn[1] > 0 else -cn[1]
    # sum of roots = -coeff of t^{deg-1}; P monic so sigma = -cn[1]
    sigma = -cn[1]

    # X2: Sturm single root + signs
    cnt_n = int(sp.polys.polytools.count_roots(Pn.as_expr(), jk, sp.oo))
    cnt_c = int(sp.polys.polytools.count_roots(Pc.as_expr(), jk, sp.oo))
    lo = Fraction(jk)
    hi = Fraction(2 ** jk * (2 * jk + 10))
    ok2 = (cnt_n == 1 and cnt_c == 1
           and pev(cn, lo) < 0 and pev(cc, lo) < 0
           and pev(cn, hi) > 0 and pev(cc, hi) > 0)
    if not ok2:
        stats["x2_fail"] += 1
        print(f"X2 FAIL jk={jk}: sturm {cnt_n}/{cnt_c} or signs")
        continue

    # X3: bisection
    nlo, nhi = bisect(cn, lo, hi, WIDTH)
    clo, chi = bisect(cc, lo, hi, WIDTH)
    # roots must not be near an integer (ceil well-defined)
    def int_inside(a, b):
        ca = -((-a) // 1)  # ceil(a)
        return ca < b
    edge = int_inside(nlo, nhi) or int_inside(clo, chi)
    if edge:
        stats["ceil_edge"] += 1
        gate(f"X3 jk={jk}", False, "root too close to integer")
        continue

    T = int(-((-nlo) // 1))   # ceil: no integer inside (nlo, nhi)
    TC = int(-((-clo) // 1))
    # X4: offset
    offset_ok = (T - TC == h)
    if offset_ok:
        stats["offset_ok"] += 1

    # intervals for derived quantities
    rn_lo, rn_hi = nlo, nhi
    rc_lo, rc_hi = clo, chi
    eps_lo = (rn_lo - rc_hi) - h
    eps_hi = (rn_hi - rc_lo) - h
    delta_lo = sigma - s - rn_hi
    delta_hi = sigma - s - rn_lo
    frac_rn_lo = rn_lo - (rn_lo.numerator // rn_lo.denominator)
    frac_rn_hi = rn_hi - (rn_hi.numerator // rn_hi.denominator)
    frac_rc_lo = rc_lo - (rc_lo.numerator // rc_lo.denominator)
    frac_rc_hi = rc_hi - (rc_hi.numerator // rc_hi.denominator)

    # X5: regression vs published (jk=4..16)
    regress_ok = None
    if jk in CROSS:
        regress_ok = (T == QSTAR[jk - 2] - 1 and TC == CROSS[jk] - 1)
        if regress_ok:
            stats["regress_ok"] += 1

    # X6: eps in (0, 1/3)
    eps_ok = (eps_lo > 0 and eps_hi < Fraction(1, 3))
    if eps_ok:
        stats["eps_ok"] += 1

    # X7: delta in (1/2, 2/3)
    delta_ok = (delta_lo > Fraction(1, 2) and delta_hi < Fraction(2, 3))
    if delta_ok:
        stats["delta_ok"] += 1

    # X8: Lemma E consistency: frac(r_n) > eps <=> offset
    lemma_e = (frac_rn_lo > eps_hi)  # frac(r_n) > eps (interval-safe)
    if lemma_e == offset_ok:
        stats["lemma_e_ok"] += 1

    # X9: first-order formula residual
    delta_mid = (delta_lo + delta_hi) / 2
    rc_mid = (rc_lo + rc_hi) / 2
    eps_mid = (eps_lo + eps_hi) / 2
    fo = h * delta_mid / rc_mid
    fo_rel = abs(eps_mid - fo) / eps_mid if eps_mid else 0
    if jk >= 10 and fo_rel <= Fraction(1, 200):
        stats["fo_ok"] += 1

    # X10: no wraparound: frac(r_c) = frac(r_n) - eps in (0,1)
    nowrap = (frac_rc_lo > 0 and frac_rc_hi < 1
              and abs((frac_rn_lo - eps_hi) - frac_rc_lo) < Fraction(1, 10**9)
              and frac_rn_lo - eps_hi > 0)
    if nowrap:
        stats["nowrap_ok"] += 1

    rows.append({
        "jk": jk, "T": T, "tc": TC, "offset": bool(offset_ok),
        "eps": [str(eps_lo), str(eps_hi)],
        "delta": [str(delta_lo), str(delta_hi)],
        "frac_rn": [str(frac_rn_lo), str(frac_rn_hi)],
        "delta_minus_half_times_jk": float((delta_mid - Fraction(1, 2)) * jk),
        "eps_times_jk": float(eps_mid * jk),
        "fo_rel": float(fo_rel),
        "regress": bool(regress_ok) if jk in CROSS else None,
        "sturm": [cnt_n, cnt_c],
    })
    print(f"jk={jk}: T={T} tc={TC} offset={offset_ok} "
          f"delta={float(delta_mid):.6f} eps={float(eps_mid):.6f} "
          f"fo_rel={float(fo_rel):.5f} [{time.time()-t_start:.0f}s]", flush=True)

n_jk = JK_MAX - JK_MIN + 1
gate("X2 Sturm single root in [jk,oo) + signs, both families", stats["x2_fail"] == 0, f"{n_jk - stats['x2_fail']}/{n_jk}")
gate("X3 bisection + no integer edge", stats["ceil_edge"] == 0,
     f"{stats['ceil_edge']} edge cases")
gate("X4 offset ceil(r_n)-ceil(r_c)=2^(jk-1) all jk",
     stats["offset_ok"] == n_jk, f"{stats['offset_ok']}/{n_jk}")
n_reg = sum(1 for jk in range(JK_MIN, min(JK_MAX, 16) + 1) if jk in CROSS)
gate("X5 regression jk=4..16 vs published thresholds",
     stats["regress_ok"] == n_reg, f"{stats['regress_ok']}/{n_reg}")
gate("X6 eps in (0,1/3)", stats["eps_ok"] == n_jk, f"{stats['eps_ok']}/{n_jk}")
gate("X7 delta in (1/2,2/3)", stats["delta_ok"] == n_jk, f"{stats['delta_ok']}/{n_jk}")
gate("X8 Lemma E consistency", stats["lemma_e_ok"] == n_jk, f"{stats['lemma_e_ok']}/{n_jk}")
n_fo = sum(1 for r in rows if r["jk"] >= 10)
gate("X9 first-order formula rel residual <= 0.5% (jk>=10)",
     stats["fo_ok"] == n_fo, f"{stats['fo_ok']}/{n_fo}")
gate("X10 no wraparound frac(r_c)=frac(r_n)-eps",
     stats["nowrap_ok"] == n_jk, f"{stats['nowrap_ok']}/{n_jk}")

report = {
    "all_pass": len(fails) == 0,
    "jk_range": [JK_MIN, JK_MAX],
    "n_jk": n_jk,
    "rows": rows,
    "fails": fails,
}
out = os.path.join(OUT_DIR, "cross_offset_verification.json")
with open(out, "w") as f:
    json.dump(report, f, indent=1)
print()
if fails:
    print(f"{len(fails)} GATE FAILURES")
    sys.exit(1)
print("ALL GATES PASS")
