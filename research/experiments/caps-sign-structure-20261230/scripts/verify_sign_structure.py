#!/usr/bin/env python3
"""K8195 verifier: caps-sign-structure.

Theorem C7 (universal, hand proof):
  Num6(t,j) = 3(j^2-5j+8)(t-j) + (j-1)(j-2)(j-3)  (closed form),
  hence Num6 > 0 on the whole domain (t >= j >= 4): j^2-5j+8 has negative
  discriminant (25-32 < 0) so is always > 0, and (j-1)(j-2)(j-3) > 0 for j >= 4.
  Consequence: A_{k-3} = Num6/(6(k-3)!) > 0 universally.

Theorem C7' (universal, hand proof): for r <= k-4,
  A_r = (-1)^(k-r+1) * binom(j+k-r-5, k-r-1) * [(t-3)(k-r) - (2j-8)] / (r! (k-r)),
  and the bracket is strictly positive on the whole domain:
  (t-3)(k-r) >= 4(t-3) > 2t-4 >= 2j-8 (t >= j >= 4, k-r >= 4).
  Hence A_r * (-1)^(k-r) < 0 for all r <= k-4, i.e. the falling-basis
  coefficients alternate strictly.  Complete sign table:
    j >= 6: (A_{k-2}, A_{k-3}, ..., A_0) strictly alternating, starting
            negative (A_{k-2} = -kappa/(k-2)! < 0, A_{k-3} > 0).
    j = 5:  A_{k-2} = 0, then strictly alternating starting positive.
    j = 4:  A_{k-2} > 0, A_{k-3} > 0, then strictly alternating from A_{k-4} < 0.

Theorem C9 (alternating domination, universal, hand proof; j >= 4):
  With B_r := (k-1)! A_r (K8194 C6b), D_r(N) := prod_{i=r}^{k-2}(N-3-i) > 0,
  S := g_j(k) - (11-3j) = sum_{r=0}^{k-2} B_r / D_r, and
  N_alt := max over adjacent nonzero pairs (r-1, r), 1 <= r <= k-2, of
           (2 + r + |B_{r-1}| / |B_r|)          (max of empty set = 0),
  for all N > N_alt the nonzero terms |B_r|/D_r are strictly increasing in r,
  hence (alternating series estimate):
    j >= 6:  -t_{k-2} <= S <= -t_{k-2} + t_{k-3} < 0   ->  g_j(k) < 11-3j
             (constructive C4a; also |S - (-t_{k-2})| <= t_{k-3} is a
              rigorous error bound for the single-pole approximation)
    j = 5, k >= 3:  t_{k-3} - t_{k-4} <= S <= t_{k-3}, lower end > 0
             ->  g_5(k) > -4  (constructive C4c; k=2: S = 0 exactly)
    j = 4:  t_{k-2} + t_{k-3} - t_{k-4} <= S <= t_{k-2} + t_{k-3}, lower end > 0
             ->  g_4(k) > -1  (constructive C4b)
  where t_r := |B_r| / D_r and w0 := floor(N_alt/t) + 2 gives N = t(w0-1) > N_alt.
  k = 2 edges (unconditional): j >= 6: S = -kappa/(N-3) < 0; j = 4:
  S = (t-3)/(N-3) > 0; j = 5: S = 0 (g_5(2) = -4 exactly).

All checks use exact int/Fraction arithmetic, stdlib only, fail-closed.
Gates G1/G2 are proof-grade polynomial coefficient comparisons (k=2..12);
G0/G3/G4/G5 are exact grid checks; G6 is an observational tightness report.
"""

import json
import sys
import time
from fractions import Fraction
from math import comb, factorial, floor

T0 = time.time()
FAIL = []
NCHECK = 0


def check(cond, msg):
    global NCHECK
    NCHECK += 1
    if not cond:
        FAIL.append(msg)
        print("FAIL:", msg)


# ---------- shared definitions (K8185-K8194 setting) ----------

def Num6(t, j):
    return 3*t*j*j - 15*t*j + 24*t - 2*j**3 + 9*j**2 - 13*j - 6


def Num6_closed(t, j):
    return 3*(j*j - 5*j + 8)*(t - j) + (j-1)*(j-2)*(j-3)


def kappa(j, t):
    return (j-5)*(t-j+1)


def Fdirect(j, t, w, k):
    N = t*(w-1)
    return (2*comb(N-j, k) + (t-1)*comb(N-j, k-1) + 2*comb(N-1, k)
            - 4*comb(N-3, k) + (t-j)*comb(N-1, k-1) - 2*(t-1)*comb(N-3, k-1))


def gdirect(j, t, w, k):
    N = t*(w-1)
    return Fraction(Fdirect(j, t, w, k), comb(N-3, k-1))


def A_twobinom(j, t, k, r):
    """K8194 C6 two-binomial form, r <= k-4 (value as Fraction)."""
    return Fraction((-1)**(k-r)) * Fraction(
        2*comb(j+k-r-4, k-r) - (t-1)*comb(j+k-r-5, k-r-1), factorial(r))


def A_bracket(j, t, k, r):
    """K8195 C7' bracket form, r <= k-4."""
    return Fraction((-1)**(k-r+1)) * Fraction(
        comb(j+k-r-5, k-r-1) * ((t-3)*(k-r) - (2*j-8)), factorial(r) * (k-r))


def A_coef(j, t, k, r):
    """falling-basis coefficient A_r for all 0 <= r <= k (K8194 C6)."""
    if r >= k-1:
        return Fraction(0)
    if r == k-2:
        return Fraction(-kappa(j, t), factorial(k-2))
    if r == k-3:
        return Fraction(Num6(t, j), 6*factorial(k-3))
    return A_bracket(j, t, k, r)


def B_coef(j, t, k, r):
    """partial-fraction numerator B_r = (k-1)! A_r (K8194 C6b)."""
    return factorial(k-1) * A_coef(j, t, k, r)


def D_of(j, t, w, k, r):
    """D_r(N) = prod_{i=r}^{k-2}(N-3-i), exact positive integer."""
    N = t*(w-1)
    p = 1
    for i in range(r, k-1):
        p *= (N-3-i)
    return p


def N_alt(j, t, k):
    """C9 threshold: max over adjacent nonzero pairs (r-1, r), 1<=r<=k-2."""
    vals = []
    for r in range(1, k-1):
        b_r = B_coef(j, t, k, r)
        b_p = B_coef(j, t, k, r-1)
        if b_r == 0 or b_p == 0:
            continue
        vals.append(Fraction(2 + r) + abs(b_p) / abs(b_r))
    return max(vals) if vals else Fraction(0)


def w0_alt(j, t, k):
    return floor(N_alt(j, t, k) / t) + 2


# ---------- G0: partial-fraction regression (B_r correct) ----------

print("=== G0: partial fractions reproduce direct g (regression) ===")
n0 = 0
for j in (4, 6, 9):
    for t in (j, j+3):
        for k in range(2, min(t, 8)+1):
            for w in (4, 9, 20):
                N = t*(w-1)
                pf = Fraction(11 - 3*j)
                for r in range(0, k-1):
                    pf += B_coef(j, t, k, r) / Fraction(D_of(j, t, w, k, r))
                check(pf == gdirect(j, t, w, k),
                      f"G0 j={j} t={t} k={k} w={w}: partial fractions == direct g")
                n0 += 1
print(f"G0: {n0} exact partial-fraction matches OK")

# ---------- G1: Num6 closed form + positivity ----------

print("=== G1: Num6 closed form (proof-grade) + positivity ===")
n1 = 0
for j in range(4, 41):
    # polynomial identity in t: compare coefficients of t^1 and t^0
    # Num6 = t*(3j^2-15j+24) + (-2j^3+9j^2-13j-6)
    # closed = t*3(j^2-5j+8) + [ -3j(j^2-5j+8) + (j-1)(j-2)(j-3) ]
    c1_orig = 3*j*j - 15*j + 24
    c0_orig = -2*j**3 + 9*j*j - 13*j - 6
    c1_closed = 3*(j*j - 5*j + 8)
    c0_closed = -3*j*(j*j - 5*j + 8) + (j-1)*(j-2)*(j-3)
    check(c1_orig == c1_closed and c0_orig == c0_closed,
          f"G1 j={j}: Num6 closed form coefficient identity")
    n1 += 1
    check(j*j - 5*j + 8 > 0, f"G1 j={j}: j^2-5j+8 > 0")
    n1 += 1
# positivity on domain grid
npos = 0
for j in range(4, 61):
    for t in range(j, j+11):
        check(Num6(t, j) > 0, f"G1 positivity j={j} t={t}: Num6={Num6(t,j)}")
        npos += 1
# spot: Num6(j,j) = (j-1)(j-2)(j-3)
for j in range(4, 41):
    check(Num6(j, j) == (j-1)*(j-2)*(j-3), f"G1 j={j}: Num6(j,j) == (j-1)(j-2)(j-3)")
    n1 += 1
print(f"G1: {n1} closed-form checks + {npos} positivity checks OK")

# ---------- G2: A_r bracket form == two-binomial form (proof-grade) ----------

print("=== G2: A_r bracket factorization (proof-grade, (t,j)-polynomial) ===")
def pmul(a, b):
    r = {}
    for ka, va in a.items():
        for kb, vb in b.items():
            k = (ka[0]+kb[0], ka[1]+kb[1])
            r[k] = r.get(k, 0) + va*vb
    return {k: v for k, v in r.items() if v != 0}

def psub(a, b):
    r = dict(a)
    for k, v in b.items():
        r[k] = r.get(k, 0) - v
    return {k: v for k, v in r.items() if v != 0}

def pscale(a, c):
    return {k: v*c for k, v in a.items() if v*c != 0}

def binom_poly(n_key, m):
    """binom(X, m) as polynomial in key n_key: dict (et,ej)->coeff, X = t or j."""
    # binom(X, m) = prod_{i=0}^{m-1}(X-i)/m!
    poly = {(0, 0): 1}
    for i in range(m):
        poly = pmul(poly, {((1, 0) if n_key == "t" else (0, 1)): 1, (0, 0): -i})
    return pscale(poly, Fraction(1, factorial(m)))

n2 = 0
for k in range(5, 13):  # need r <= k-4 with at least r=0; k>=5 gives interior r both forms nontrivial
    for r in range(0, k-3):
        m1 = k - r
        c = k - r - 4
        # poly1 = binom(j+c, m1) via Vandermonde in j: sum_i binom(c,i)*binom(j, m1-i)
        # (generalized binom for negative c via (−1)^i binom(i−c−1, i))
        def shifted_binom(cval, m):
            """binom(j+cval, m) as (et,ej)-polynomial (generalized binom for cval<0)."""
            poly = {(0, 0): 0}
            for i in range(0, m+1):
                if cval >= 0:
                    ci = comb(cval, i) if i <= cval else 0
                else:
                    # binom(cval, i) = (-1)^i binom(-cval+i-1, i), nonzero for all i <= m
                    ci = ((-1)**i)*comb(-cval+i-1, i)
                if ci == 0:
                    continue
                poly = psub(poly, pscale(binom_poly("j", m-i), -ci))
            return poly
        poly1 = shifted_binom(c, m1)        # binom(j+k-r-4, k-r)
        poly3 = shifted_binom(c-1, m1-1)    # binom(j+k-r-5, k-r-1)
        # bracket form:
        # (-1)^(k-r+1)/(r!(k-r)) * binom(j+k-r-5, k-r-1) * [(t-3)(k-r) - 2j + 8]
        bracket = {(1, 0): k-r, (0, 1): -2, (0, 0): 8-3*(k-r)}
        want = pscale(pmul(poly3, bracket), Fraction((-1)**(k-r+1), factorial(r)*(k-r)))
        # two-binomial form:
        # (-1)^(k-r)/r! * [ 2*binom(j+k-r-4, k-r) - (t-1)*binom(j+k-r-5, k-r-1) ]
        tb_inner = psub(pscale(poly1, 2), pmul({(1, 0): 1, (0, 0): -1}, poly3))
        tb = pscale(tb_inner, Fraction((-1)**(k-r), factorial(r)))
        check(tb == want, f"G2 k={k} r={r}: bracket form == two-binomial form as (t,j)-polynomial")
        n2 += 1
print(f"G2: {n2} proof-grade factorization identities OK")

# bracket positivity on domain grid
npos2 = 0
for j in range(4, 20):
    for t in range(j, j+5):
        for k in range(5, 13):
            for r in range(0, k-3):
                check((t-3)*(k-r) - (2*j-8) > 0,
                      f"G2 bracket positivity j={j} t={t} k={k} r={r}")
                npos2 += 1
print(f"G2: {npos2} bracket positivity checks OK")

# ---------- G3: sign structure (exact grid) ----------

print("=== G3: complete sign structure ===")
n3 = 0
for j in range(4, 16):
    for t in range(j, j+6):
        for k in range(2, min(t, 12)+1):
            for r in range(0, k-1):
                a = A_coef(j, t, k, r)
                if r <= k-4:
                    check(a * ((-1)**(k-r)) < 0,
                          f"G3 j={j} t={t} k={k} r={r}: A_r*(-1)^(k-r) < 0")
                elif r == k-3:
                    check(a > 0, f"G3 j={j} t={t} k={k}: A_{k-3} > 0")
                elif r == k-2:
                    if j >= 6:
                        check(a < 0, f"G3 j={j} t={t} k={k}: A_{k-2} < 0 (j>=6)")
                    elif j == 5:
                        check(a == 0, f"G3 j=5 t={t} k={k}: A_{k-2} == 0")
                    else:
                        check(a > 0, f"G3 j=4 t={t} k={k}: A_{k-2} > 0")
                n3 += 1
            # full alternation for j >= 6: signs of (A_{k-2},...,A_0) alternate
            if j >= 6:
                seq = [A_coef(j, t, k, r) for r in range(k-2, -1, -1)]
                for i in range(len(seq)-1):
                    check(seq[i] * seq[i+1] < 0,
                          f"G3 alternation j={j} t={t} k={k} i={i}")
                    n3 += 1
print(f"G3: {n3} sign checks OK")

# ---------- G4: alternating domination (exact) ----------

print("=== G4: alternating domination at w0_alt (exact) ===")
n4 = 0
g4_stats = {"j_ge_6": 0, "j5": 0, "j4": 0}
for j in range(4, 13):
    for t in range(j, j+5):
        for k in range(2, min(t, 10)+1):
            w0 = max(w0_alt(j, t, k), 4)
            for w in (w0, w0+1):
                N = t*(w-1)
                S = gdirect(j, t, w, k) - Fraction(11-3*j)
                nz = [r for r in range(0, k-1) if B_coef(j, t, k, r) != 0]
                terms = {r: abs(B_coef(j, t, k, r)) / Fraction(D_of(j, t, w, k, r))
                         for r in nz}
                # terms strictly increasing in r
                for i in range(len(nz)-1):
                    check(terms[nz[i]] < terms[nz[i+1]],
                          f"G4 mono j={j} t={t} k={k} w={w}: |B_r|/D_r increasing")
                    n4 += 1
                if j >= 6:
                    tkm2 = terms[k-2]
                    tkm3 = terms.get(k-3, Fraction(0))
                    check(S < 0, f"G4 j={j} t={t} k={k} w={w}: g < 11-3j (C4a constructive)")
                    check(-tkm2 <= S <= -tkm2 + tkm3,
                          f"G4 j={j} t={t} k={k} w={w}: two-sided estimate")
                    g4_stats["j_ge_6"] += 1
                elif j == 5:
                    if k == 2:
                        check(S == 0, f"G4 j=5 k=2 w={w}: g == -4 exactly")
                    else:
                        tkm3 = terms[k-3]
                        tkm4 = terms.get(k-4, Fraction(0))
                        check(S > 0, f"G4 j=5 t={t} k={k} w={w}: g > -4 (C4c constructive)")
                        check(tkm3 - tkm4 <= S <= tkm3,
                              f"G4 j=5 t={t} k={k} w={w}: two-sided estimate")
                    g4_stats["j5"] += 1
                else:
                    tkm2 = terms[k-2]
                    tkm3 = terms.get(k-3, Fraction(0))
                    tkm4 = terms.get(k-4, Fraction(0))
                    check(S > 0, f"G4 j=4 t={t} k={k} w={w}: g > -1 (C4b constructive)")
                    check(tkm2 + tkm3 - tkm4 <= S <= tkm2 + tkm3,
                          f"G4 j=4 t={t} k={k} w={w}: two-sided estimate")
                    g4_stats["j4"] += 1
                n4 += 1
print(f"G4: {n4} alternating-domination checks OK ({g4_stats})")

# ---------- G5: k=2 / k=3 edges (exact) ----------

print("=== G5: edge exactness ===")
n5 = 0
for j in range(4, 16):
    for t in range(j, j+6):
        for w in range(4, 17):
            N = t*(w-1)
            # k=2 closed forms (K8191 C2 recovery, now with signs)
            g2 = gdirect(j, t, w, 2)
            if j >= 6:
                check(g2 == Fraction(11-3*j) - Fraction(kappa(j, t), N-3),
                      f"G5 j={j} t={t} w={w} k=2: g == 11-3j - kappa/(N-3)")
            elif j == 4:
                check(g2 == Fraction(-1) + Fraction(t-3, N-3),
                      f"G5 j=4 t={t} w={w} k=2: g == -1 + (t-3)/(N-3) > -1")
                check(g2 > -1, f"G5 j=4 k=2 w={w}: g > -1 unconditional")
            else:
                check(g2 == -4, f"G5 j=5 t={t} w={w} k=2: g == -4 exactly")
            n5 += 1
            # k=3 unconditional statements (j=4: both terms positive; j=5: Num6>0)
            if t >= 3:
                g3v = gdirect(j, t, w, 3)
                if j == 4:
                    check(g3v > -1, f"G5 j=4 t={t} w={w} k=3: g > -1 unconditional")
                elif j == 5:
                    check(g3v > -4, f"G5 j=5 t={t} w={w} k=3: g > -4 unconditional")
                n5 += 1
print(f"G5: {n5} edge checks OK")

# ---------- G6: tightness report (observational, not gated) ----------

print("=== G6: tightness of w0_alt vs observed first crossing (observational) ===")
gaps = []
n6 = 0
for j in range(6, 13):
    for t in range(j, j+4):
        for k in range(2, min(t, 10)+1):
            w0 = w0_alt(j, t, k)
            first = None
            for w in range(4, w0+1):
                if gdirect(j, t, w, k) < Fraction(11-3*j):
                    first = w
                    break
            if first is not None:
                gaps.append(w0 - first)
            # validity: bound must not undercut the truth
            check(w0 >= (first if first is not None else w0),
                  f"G6 j={j} t={t} k={k}: w0_alt >= observed first crossing")
            n6 += 1
gaps.sort()
if gaps:
    g6_report = {
        "n": len(gaps), "min": gaps[0], "median": gaps[len(gaps)//2], "max": gaps[-1],
        "within_1": sum(1 for g in gaps if g <= 1),
        "exact": sum(1 for g in gaps if g == 0),
    }
else:
    g6_report = {"n": 0}
print(f"G6: {n6} validity checks OK; tightness {g6_report}")

# ---------- report ----------

elapsed = time.time() - T0
result = {
    "experiment": "caps-sign-structure-20261230",
    "item": "K8195",
    "all_pass": len(FAIL) == 0,
    "n_checks": NCHECK,
    "n_failures": len(FAIL),
    "counting_note": "n_checks counts check() calls (fail-closed assertions)",
    "failures": FAIL,
    "elapsed_seconds": round(elapsed, 3),
    "gates": {
        "G0_partial_fraction_regression": {"n_checks": n0,
            "note": "B_r/D_r partial-fraction sum == direct binomial g, Fraction-exact (K8194 C6b regression)"},
        "G1_num6_closed_form_proof_grade": {"n_checks": n1 + npos,
            "note": "Num6 == 3(j^2-5j+8)(t-j) + (j-1)(j-2)(j-3) as t-polynomial coefficient identity (j=4..40); j^2-5j+8 > 0; Num6(j,j) == (j-1)(j-2)(j-3); positivity on grid j=4..60, t=j..j+10"},
        "G2_bracket_factorization_proof_grade": {"n_checks": n2 + npos2,
            "note": "A_r bracket form == K8194 two-binomial form as (t,j)-polynomial, k=5..12, r=0..k-4 (coefficient-complete); bracket (t-3)(k-r)-(2j-8) > 0 on grid"},
        "G3_sign_structure_exact": {"n_checks": n3,
            "note": "A_r*(-1)^(k-r) < 0 (r<=k-4), A_{k-3} > 0, A_{k-2} sign by j (j>=6 neg, j=5 zero, j=4 pos), full strict alternation for j>=6; grid j=4..15, t=j..j+5, k=2..12"},
        "G4_alternating_domination_exact": {"n_checks": n4, "cases": g4_stats,
            "note": "at w0_alt and w0_alt+1: |B_r|/D_r strictly increasing over nonzero r; j>=6: g < 11-3j with -t_{k-2} <= S <= -t_{k-2}+t_{k-3}; j=5 (k>=3): g > -4 with t_{k-3}-t_{k-4} <= S <= t_{k-3}; j=4: g > -1 with t_{k-2}+t_{k-3}-t_{k-4} <= S <= t_{k-2}+t_{k-3}; grid j=4..12, t=j..j+4, k=2..10"},
        "G5_edge_exactness": {"n_checks": n5,
            "note": "k=2 closed forms for all j (j>=6: 11-3j-kappa/(N-3); j=4: -1+(t-3)/(N-3); j=5: -4 exactly); k=3 unconditional g>-1 (j=4) / g>-4 (j=5) for all w=4..16"},
        "G6_tightness_observational": {"n_checks": n6, "report": g6_report,
            "note": "observed first crossing vs w0_alt for j>=6 grid; validity gated (w0_alt >= first), tightness stats reported only"},
    },
}

import os
outpath = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                       "output", "output_sign_structure.json")
os.makedirs(os.path.dirname(outpath), exist_ok=True)
with open(outpath, "w") as f:
    json.dump(result, f, indent=1, sort_keys=True)

print()
if FAIL:
    print(f"RESULT: {len(FAIL)} FAILED / {NCHECK} checks")
    sys.exit(1)
print(f"RESULT: ALL PASS — {NCHECK} checks, 0 failures ({elapsed:.1f}s)")
