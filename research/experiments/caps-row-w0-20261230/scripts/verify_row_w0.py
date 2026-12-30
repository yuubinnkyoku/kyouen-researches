#!/usr/bin/env python3
"""K8196 verifier: caps-row-w0.

Theorem C10 (universal, hand proof, j >= 6): top-pair dominance.
  N_alt(j,k,t) = k + (k-2)*Num6(t,j)/(6*kappa(j,t))   for 3 <= k <= t
  (k=2 has no pairs; N_alt = 0 and g < 11-3j always).
  Proof ingredients (all universal):
    (i)   interior pairs (r <= k-4): rho_r = |B_{r-1}|/|B_r|
          = r(j+k-r-4)/(k-r+1) * [1 + (t-3)/D_u], u = k-r >= 4,
          D_u = (t-3)u - (2j-8) >= 2t-4 > 2(t-3),
          (j+u-4)/(u+1) <= j/5 (decreasing in u for j >= 5),
          so rho_r < r * (j/5) * (3/2) = 3rj/10.
    (ii)  boundary pair (r = k-3): rho_{k-3} = 3(k-3)binom(j-1,3)((j-2)+2s)/(3Qs+P)
          with s = t-j, Q = j^2-5j+8, P = (j-1)(j-2)(j-3);
          decreasing in s (2(j-1)(j-3) < 3(j^2-5j+8) <=> j^2-7j+18 > 0),
          so rho_{k-3} <= (k-3)(j-2)/2 (value at s=0).
    (iii) Num6/(6*kappa) is decreasing in s with limit mu(j) = Q/(2(j-5))
          (derivative sign = -(j-5)(j^2-4j+6) < 0 for j >= 6),
          hence Num6/(6*kappa) >= mu(j) for all t >= j.
    (iv)  mu(j) > 3j/10  (mu - 3j/10 = (j^2-5j+20)/(5(j-5)) > 0),
          mu(j) > (j-2)/2 (mu - (j-2)/2 = (j-1)/(j-5) > 0).
    Then V_r < k + (k-2)*mu(j) <= V_top for every interior/boundary pair.

Corollary C10b (row-wide closed-form w0, universal):
  N_alt is increasing in k (coefficient 1 + Num6/(6 kappa) > 0), so
  max over 2<=k<=t is at k=t, and
  w0_row(j,t) := floor((t + (t-2)*Num6/(6*kappa))/t) + 2
  satisfies: for all w >= w0_row, ALL columns 2<=k<=t have g_j(k) < 11-3j.

Corollary C10c (t-independent row bound, universal):
  Num6/(6*kappa) <= nu0(j) := P/(6(j-5)) (max at t=j), so
  w >= 3 + floor(nu0(j)) suffices for all t >= j (j=6,7: w >= 13).

All checks exact int/Fraction, stdlib only, fail-closed.
"""

import json
import os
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


def Num6(t, j):
    return 3*t*j*j - 15*t*j + 24*t - 2*j**3 + 9*j**2 - 13*j - 6


def kappa(j, t):
    return (j-5)*(t-j+1)


def Fdirect(j, t, w, k):
    N = t*(w-1)
    return (2*comb(N-j, k) + (t-1)*comb(N-j, k-1) + 2*comb(N-1, k)
            - 4*comb(N-3, k) + (t-j)*comb(N-1, k-1) - 2*(t-1)*comb(N-3, k-1))


def gdirect(j, t, w, k):
    N = t*(w-1)
    return Fraction(Fdirect(j, t, w, k), comb(N-3, k-1))


def B_coef(j, t, k, r):
    if r == k-2:
        return Fraction(-kappa(j, t)*(k-1), 1)
    if r == k-3:
        return Fraction((k-1)*(k-2)*Num6(t, j), 6)
    return Fraction((-1)**(k-r+1) * factorial(k-1), factorial(r)) * Fraction(
        comb(j+k-r-5, k-r-1) * ((t-3)*(k-r) - (2*j-8)), (k-r))


def N_alt_pairs(j, t, k):
    vals = []
    for r in range(1, k-1):
        b1, b0 = B_coef(j, t, k, r), B_coef(j, t, k, r-1)
        if b1 == 0 or b0 == 0:
            continue
        vals.append(Fraction(2 + r) + abs(b0) / abs(b1))
    return max(vals) if vals else Fraction(0)


def N_alt_closed(j, t, k):
    if k == 2:
        return Fraction(0)
    return Fraction(k) + Fraction((k-2)*Num6(t, j), 6*kappa(j, t))


def w0_row(j, t):
    return floor(N_alt_closed(j, t, t) / t) + 2


def mu(j):
    return Fraction(j*j - 5*j + 8, 2*(j-5))


def nu0(j):
    return Fraction((j-1)*(j-2)*(j-3), 6*(j-5))


# ---------- G1: N_alt closed form (exact, wide grid incl. large t) ----------

print("=== G1: N_alt == k + (k-2)Num6/(6 kappa) (exact) ===")
n1 = 0
for j in range(6, 21):
    for t in list(range(j, j+9)) + [50, 100]:
        for k in range(3, min(t, 20)+1):
            check(N_alt_pairs(j, t, k) == N_alt_closed(j, t, k),
                  f"G1 j={j} t={t} k={k}: N_alt(pairs) == closed form")
            n1 += 1
print(f"G1: {n1} closed-form identities OK")

# ---------- G2: proof ingredients (exact / proof-grade) ----------

print("=== G2: proof ingredients ===")
n2 = 0
# (iv) mu identities as exact rationals for all j in range
for j in range(6, 201):
    m = mu(j)
    check(m - Fraction(3*j, 10) == Fraction(j*j - 5*j + 20, 5*(j-5)),
          f"G2 j={j}: mu - 3j/10 == (j^2-5j+20)/(5(j-5)) > 0")
    check(m - Fraction(j-2, 2) == Fraction(j-1, j-5),
          f"G2 j={j}: mu - (j-2)/2 == (j-1)/(j-5) > 0")
    check(j*j - 5*j + 20 > 0 and j*j - 4*j + 6 > 0 and j*j - 7*j + 18 > 0,
          f"G2 j={j}: the three positive-definite quadratics > 0")
    n2 += 3
# (iii) Num6/(6 kappa) decreasing in s, >= mu(j): grid check
for j in range(6, 40):
    prev = None
    for t in range(j, j+30):
        v = Fraction(Num6(t, j), 6*kappa(j, t))
        check(v >= mu(j), f"G2 j={j} t={t}: Num6/(6 kappa) >= mu(j)")
        if prev is not None:
            check(v <= prev, f"G2 j={j} t={t}: Num6/(6 kappa) decreasing in t")
            n2 += 1
        prev = v
        n2 += 1
# (i) rho_r < 3rj/10 on grid (interior pairs)
for j in range(6, 25):
    for t in range(j, j+6):
        for k in range(5, 16):
            for r in range(1, k-3):
                b1, b0 = B_coef(j, t, k, r), B_coef(j, t, k, r-1)
                if b1 == 0 or b0 == 0:
                    continue
                rho = abs(b0)/abs(b1)
                check(rho < Fraction(3*r*j, 10),
                      f"G2 j={j} t={t} k={k} r={r}: rho_r < 3rj/10")
                n2 += 1
# (ii) rho_{k-3} <= (k-3)(j-2)/2 on grid (pair (k-4, k-3) exists for k >= 4)
for j in range(6, 25):
    for t in range(j, j+8):
        for k in range(4, 16):
            b1, b0 = B_coef(j, t, k, k-3), B_coef(j, t, k, k-4)
            rho = abs(b0)/abs(b1)
            check(rho <= Fraction((k-3)*(j-2), 2),
                  f"G2 j={j} t={t} k={k}: rho_(k-3) <= (k-3)(j-2)/2")
            n2 += 1
# (iii) nu0 is the max of Num6/(6 kappa) over t >= j
for j in range(6, 40):
    for t in range(j, j+20):
        check(Fraction(Num6(t, j), 6*kappa(j, t)) <= nu0(j),
              f"G2 j={j} t={t}: Num6/(6 kappa) <= nu0(j)")
        n2 += 1
print(f"G2: {n2} ingredient checks OK")

# ---------- G3: row-wide w0 (exact) ----------

print("=== G3: row-wide closed-form w0 ===")
n3 = 0
gaps = []
for j in range(6, 13):
    for t in range(j, j+6):
        w0 = w0_row(j, t)
        for w in (w0, w0+1):
            for k in range(2, t+1):
                check(gdirect(j, t, w, k) < Fraction(11-3*j, 1),
                      f"G3 j={j} t={t} k={k} w={w}: g < 11-3j (row-wide)")
                n3 += 1
        # observed row threshold (scan)
        obs = None
        for w in range(4, w0+1):
            if all(gdirect(j, t, w, k) < Fraction(11-3*j, 1) for k in range(2, t+1)):
                obs = w
                break
        if obs is not None:
            gaps.append(w0 - obs)
            check(w0 >= obs, f"G3 j={j} t={t}: w0_row >= observed row threshold")
            n3 += 1
gaps.sort()
g3_report = {"n": len(gaps), "min": gaps[0] if gaps else None,
             "median": gaps[len(gaps)//2] if gaps else None,
             "max": gaps[-1] if gaps else None,
             "exact": sum(1 for g in gaps if g == 0)} if gaps else {"n": 0}
print(f"G3: {n3} row-wide checks OK; tightness {g3_report}")

# ---------- G4: t-independent row bound (exact) ----------

print("=== G4: t-independent bound w >= 3+floor(nu0(j)) ===")
n4 = 0
for j in range(6, 15):
    wT = 3 + floor(nu0(j))
    for t in range(j, j+6):
        for k in range(2, t+1):
            check(gdirect(j, t, wT, k) < Fraction(11-3*j, 1),
                  f"G4 j={j} t={t} k={k} w={wT}: g < 11-3j (t-independent)")
            n4 += 1
# j=6,7 give w=13: consistency with K8192 H4 observation
check(3 + floor(nu0(6)) == 13 and 3 + floor(nu0(7)) == 13,
      "G4: j=6,7 t-independent bound is w >= 13 (K8192 H4 consistency)")
n4 += 1
print(f"G4: {n4} t-independent checks OK")

# ---------- G5: k-monotonicity of N_alt and k=2/k=3 edges ----------

print("=== G5: N_alt increasing in k; edges ===")
n5 = 0
for j in range(6, 21):
    for t in range(j, j+6):
        prev = None
        for k in range(3, min(t, 15)+1):
            v = N_alt_closed(j, t, k)
            if prev is not None:
                check(v > prev, f"G5 j={j} t={t} k={k}: N_alt increasing in k")
                n5 += 1
            prev = v
        # k=3: N_alt == 3 + Num6/(6 kappa) (single pair)
        check(N_alt_pairs(j, t, 3) == Fraction(3) + Fraction(Num6(t, j), 6*kappa(j, t)),
              f"G5 j={j} t={t} k=3: single-pair N_alt matches closed form")
        # k=2: g < 11-3j always
        for w in (4, 7, 15):
            check(gdirect(j, t, w, 2) < Fraction(11-3*j, 1),
                  f"G5 j={j} t={t} w={w} k=2: g < 11-3j unconditional")
            n5 += 1
        n5 += 1
print(f"G5: {n5} monotonicity/edge checks OK")

# ---------- report ----------

elapsed = time.time() - T0
result = {
    "experiment": "caps-row-w0-20261230",
    "item": "K8196",
    "all_pass": len(FAIL) == 0,
    "n_checks": NCHECK,
    "n_failures": len(FAIL),
    "counting_note": "n_checks counts check() calls (fail-closed assertions)",
    "failures": FAIL,
    "elapsed_seconds": round(elapsed, 3),
    "gates": {
        "G1_nalt_closed_form_exact": {"n_checks": n1,
            "note": "N_alt (max over adjacent nonzero pairs) == k + (k-2)Num6/(6 kappa) exactly, j=6..20, t=j..j+8 and t in {50,100}, k=3..min(t,20)"},
        "G2_proof_ingredients": {"n_checks": n2,
            "note": "mu identities (mu-3j/10=(j^2-5j+20)/(5(j-5)), mu-(j-2)/2=(j-1)/(j-5), three positive quadratics) for j=6..200; Num6/(6kappa) decreasing in t and >= mu(j) (j=6..39, t window 30); rho_r < 3rj/10 (interior pairs, grid); rho_(k-3) <= (k-3)(j-2)/2 (grid); Num6/(6kappa) <= nu0(j)"},
        "G3_row_wide_exact": {"n_checks": n3, "tightness": g3_report,
            "note": "at w0_row and w0_row+1 ALL columns 2..t have g < 11-3j (j=6..12, t=j..j+5); observed row threshold <= w0_row (gated); tightness stats reported only"},
        "G4_t_independent_bound": {"n_checks": n4,
            "note": "w >= 3+floor(nu0(j)) suffices for all t=j..j+5, all columns (j=6..14); j=6,7 give w>=13 (K8192 H4 consistency)"},
        "G5_monotonicity_edges": {"n_checks": n5,
            "note": "N_alt closed form strictly increasing in k (j=6..20); k=3 single-pair consistency; k=2 unconditionally below (w=4,7,15)"},
    },
}

outpath = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                       "output", "output_row_w0.json")
os.makedirs(os.path.dirname(outpath), exist_ok=True)
with open(outpath, "w") as f:
    json.dump(result, f, indent=1, sort_keys=True)

print()
if FAIL:
    print(f"RESULT: {len(FAIL)} FAILED / {NCHECK} checks")
    sys.exit(1)
print(f"RESULT: ALL PASS — {NCHECK} checks, 0 failures ({elapsed:.1f}s)")
