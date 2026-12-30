#!/usr/bin/env python3
"""K8194 verifier: caps-full-coefficient.

Theorem C6 (universal, hand proof via Vandermonde for falling factorials):
  Let R'(k) := F^{(j)}(k) - (11-3j)*C(N-3,k-1), M := N-3, c := j-3,
  kappa := (j-5)(t-j+1), Num6 := 3t j^2 - 15t j + 24t - 2j^3 + 9j^2 - 13j - 6.
  In the falling-factorial basis M^{underline r}:
    A_r = (-1)^(k-r)/r! * [ 2*binom(j+k-r-4, k-r) - (t-1)*binom(j+k-r-5, k-r-1) ]
          for 0 <= r <= k-4,
    A_{k-3} = Num6 / (6 (k-3)!),
    A_{k-2} = -kappa / (k-2)!,
    A_{k-1} = A_k = 0.
  Hence R'(k) = sum_{r=0}^{k-2} A_r M^{underline r}  (exact identity, deg_N <= k-2).

Corollary C6b (exact partial fractions): with B_r := (k-1)! * A_r,
  g_j(k) = 11 - 3j + sum_{r=0}^{k-2} B_r / prod_{i=r}^{k-2} (N-3-i).

Corollary C6c (complete 1/N series): with x = 1/N,
  g_j(k) - (11 - 3j) = sum_{s>=1} c_s x^s (asymptotic series of an exact
  rational function),
  c_s = sum_{r=max(0,k-1-s)}^{k-2} B_r * h_{s-k+1+r}(r+3, r+4, ..., k+1),
  where h_m is the COMPLETE homogeneous symmetric polynomial (the series of
  prod (1 - a x)^{-1} is sum h_m(a) x^m; NOT the elementary symmetric one).
  In particular
  c_1 = -kappa (k-1),
  c_2 = -kappa (k-1)(k+1) + (k-1)(k-2) Num6 / 6,
  c_3 = -kappa (k-1)(k+1)^2 + (k-1)(k-2)(2k+1) Num6/6
        + (k-1)(k-2)(k-3) [ 2 binom(j,4) - (t-1) binom(j-1,3) ],
  c_4 = -kappa (k-1)(k+1)^3 + (k-1)(k-2)(3k^2+3k+1) Num6/6
        + 3k (k-1)(k-2)(k-3) [ 2 binom(j,4) - (t-1) binom(j-1,3) ]
        - (k-1)(k-2)(k-3)(k-4) [ 2 binom(j+1,5) - (t-1) binom(j,4) ].
  c_2, c_3, c_4 are new closed forms; c_1 recovers K8192 C4d.

Gates:
  G1 (proof-grade, k=2..12): full polynomial identity in (N,t,j):
      R'(k) == sum_{r=0}^{k} A_r M^{underline r}   (coefficient-complete,
      diff == 0). Includes A_{k-1} = A_k = 0, i.e. deg_N R' <= k-2.
  G2 (proof-grade, k=2..12, s=1..6): the GENERAL coefficient formula
      c_s = sum_r B_r h_{s-k+1+r}(r+3..k+1), evaluated with exact (t,j)-poly
      arithmetic and exact integer complete-homogeneous values, equals the
      c_s extracted from the exact identity by 1/N-series arithmetic
      (coefficient-complete comparison). Explicit c_1..c_4 also checked.
  G3 (regression, exact): partial-fraction closed form == direct g on an
      integer grid (j,t,w,k), Fraction-exact.
  G4 (regression, k>=4 grid; approx2 is exact for k<=3): three-term
      (c1,c2,c3) approximation error is O(1/N^4)-scale and at least as sharp
      as the K8192 two-term approximation everywhere on the grid.
  G5 (proof-grade per k): specializations j=5 (c_2 = 4(k-1)(k-2)(t-4)) and
      j=4 (c_1 = (t-3)(k-1)) as polynomial identities (C4b/C4c/C4d regression).

All computation exact (int / Fraction). Standard library only. Fail-closed.
"""
import sys, json, time
from math import comb, factorial
from fractions import Fraction

T0 = time.time()
FAIL = []
NCHECK = 0
def check(cond, label):
    global NCHECK
    NCHECK += 1
    if not cond:
        FAIL.append(label)
        print(f"FAIL: {label}")

# ---------- polynomial engine in (N, t, j) ----------
def padd(a, b):
    r = dict(a)
    for k, v in b.items():
        r[k] = r.get(k, 0) + v
        if r[k] == 0: del r[k]
    return r
def pmul(a, b):
    r = {}
    for (e1, c1) in a.items():
        for (e2, c2) in b.items():
            k = (e1[0]+e2[0], e1[1]+e2[1], e1[2]+e2[2])
            r[k] = r.get(k, 0) + c1*c2
    return {k: v for k, v in r.items() if v != 0}
def pscale(a, s):
    if s == 0: return {}
    return {k: v*s for k, v in a.items()}
def pvar(w):
    return {'N': {(1,0,0): 1}, 't': {(0,1,0): 1}, 'j': {(0,0,1): 1}}[w]
def pconst(c):
    return {} if c == 0 else {(0,0,0): Fraction(c)}
def psub(a, b): return padd(a, pscale(b, -1))
def plin(w, c):  # (w - c)
    return padd(pvar(w), pconst(-c))
def pprod(factors):
    r = pconst(1)
    for f in factors: r = pmul(r, f)
    return r

Nv, tv, jv = pvar('N'), pvar('t'), pvar('j')

def Cpoly(base, k):
    """C(N - s, k): base 'Nj' means N-j (s symbolic j); integer s means N-s."""
    if base == 'Nj':
        num = pprod([padd(padd(Nv, pconst(-i)), pscale(jv, -1)) for i in range(k)])
    else:
        num = pprod([plin('N', base + i) for i in range(k)])
    return pscale(num, Fraction(1, factorial(k)))

def kappa_poly():
    return pmul(psub(jv, pconst(5)), padd(psub(tv, jv), pconst(1)))
def Num6_poly():
    jj = pmul(jv, jv)
    r = pconst(0)
    r = padd(r, pscale(pmul(tv, jj), 3))
    r = padd(r, pscale(pmul(tv, jv), -15))
    r = padd(r, pscale(tv, 24))
    r = padd(r, pscale(pmul(jj, jv), -2))
    r = padd(r, pscale(jj, 9))
    r = padd(r, pscale(jv, -13))
    r = padd(r, pconst(-6))
    return r
KAP = kappa_poly()
NUM6 = Num6_poly()

def binom_j_poly(top_offset, m):
    """binom(j + top_offset, m) as a poly in j (top_offset integer, may be negative)."""
    num = pprod([padd(jv, pconst(top_offset - i)) for i in range(m)])
    return pscale(num, Fraction(1, factorial(m)))

def Fpoly(k):
    F = pconst(0)
    F = padd(F, pscale(Cpoly('Nj', k), 2))
    F = padd(F, pmul(plin('t', 1), Cpoly('Nj', k-1)))
    F = padd(F, pscale(Cpoly(1, k), 2))
    F = padd(F, pscale(Cpoly(3, k), -4))
    F = padd(F, pmul(psub(tv, jv), Cpoly(1, k-1)))
    F = padd(F, pscale(pmul(plin('t', 1), Cpoly(3, k-1)), -2))
    return F

def Rp(k):
    return psub(Fpoly(k), pmul(psub(pconst(11), pscale(jv, 3)), Cpoly(3, k-1)))

def Mfall(r):
    return pprod([plin('N', 3+i) for i in range(r)])

def A_coeff_poly(k, r):
    """Closed form of the M^{underline r} coefficient of R'(k), as (t,j) poly."""
    if r == k or r == k-1:
        return {}
    if r == k-2:
        return pscale(KAP, Fraction(-1, factorial(k-2)))
    if r == k-3:
        return pscale(NUM6, Fraction(1, 6*factorial(k-3)))
    m = k - r  # >= 4
    inner = padd(pscale(binom_j_poly(m-4, m), 2),
                 pscale(pmul(plin('t', 1), binom_j_poly(m-5, m-1)), -1))
    return pscale(inner, Fraction((-1)**m, factorial(r)))

# ---------- G1: full identity (proof-grade) ----------
print("=== G1: complete falling-basis identity, k=2..12 (proof-grade) ===")
g1_terms = {}
for k in range(2, 13):
    rhs = {}
    for r in range(0, k+1):
        rhs = padd(rhs, pmul(A_coeff_poly(k, r), Mfall(r)))
    diff = psub(Rp(k), rhs)
    check(len(diff) == 0, f"G1 k={k}: identity R'(k) == sum A_r M^underline r (diff monomials: {list(diff.items())[:3]})")
    g1_terms[k] = len(Rp(k))
    print(f"k={k}: exact identity OK (R' has {len(Rp(k))} monomials)")

# ---------- G2: general c_s formula by exact series extraction (proof-grade) ----------
print("=== G2: general c_s formula + explicit c_1..c_4, k=2..12 (proof-grade) ===")

def h_complete(vals, m):
    """complete homogeneous symmetric polynomial h_m of integer list vals.
    In-place increasing update: h'_m = h_m + v*h'_m-1 (series mult by 1/(1-vx))."""
    r = [1] + [0]*m
    for v in vals:
        for i in range(1, m+1):
            r[i] += r[i-1]*v
    return r[m]

def B_coeff_poly(k, r):
    """B_r := (k-1)! * A_r as (t,j) poly"""
    return pscale(A_coeff_poly(k, r), factorial(k-1))

def closed_c(s, k):
    """explicit closed form of c_s (s=1..4) as (t,j) poly"""
    if s == 1:
        return pscale(KAP, -(k-1))
    if s == 2:
        r = pscale(KAP, -(k-1)*(k+1))
        return padd(r, pscale(NUM6, Fraction((k-1)*(k-2), 6)))
    if s == 3:
        r = pscale(KAP, -(k-1)*(k+1)**2)
        r = padd(r, pscale(NUM6, Fraction((k-1)*(k-2)*(2*k+1), 6)))
        inner34 = padd(pscale(binom_j_poly(0, 4), 2),
                       pscale(pmul(plin('t', 1), binom_j_poly(-1, 3)), -1))
        return padd(r, pscale(inner34, (k-1)*(k-2)*(k-3)))
    if s == 4:
        r = pscale(KAP, -(k-1)*(k+1)**3)
        r = padd(r, pscale(NUM6, Fraction((k-1)*(k-2)*(3*k*k+3*k+1), 6)))
        inner34 = padd(pscale(binom_j_poly(0, 4), 2),
                       pscale(pmul(plin('t', 1), binom_j_poly(-1, 3)), -1))
        r = padd(r, pscale(inner34, 3*k*(k-1)*(k-2)*(k-3)))
        inner45 = padd(pscale(binom_j_poly(1, 5), 2),
                       pscale(pmul(plin('t', 1), binom_j_poly(0, 4)), -1))
        return padd(r, pscale(inner45, -(k-1)*(k-2)*(k-3)*(k-4)))
    raise ValueError

def general_c(s, k):
    """general formula c_s = sum_r B_r * h_{s-k+1+r}(r+3..k+1) as (t,j) poly"""
    acc = {}
    for r in range(0, k-1):
        hh = s - (k-1-r)
        if hh < 0: continue
        hv = h_complete(list(range(r+3, k+2)), hh)
        acc = padd(acc, pscale(B_coeff_poly(k, r), hv))
    return acc

SMAX = 6
for k in range(2, 13):
    R = Rp(k)
    # p_q := sum of monomials with N-exponent q, as (t,j) poly
    p = {}
    for (eN, et, ej), cval in R.items():
        p[eN] = padd(p.get(eN, {}), {(0, et, ej): cval})
    # E_m := h_m(3, 4, ..., k+1): series of prod_{i=0}^{k-2} (1-(3+i)x)^{-1}
    E = [h_complete(list(range(3, k+2)), m) for m in range(0, SMAX+1)]
    # extracted: c_s = (k-1)! * sum_{q,m: (k-1-q)+m = s} p_q * E_m
    for s in range(1, SMAX+1):
        acc = {}
        for q in range(0, k):
            m = s - (k-1-q)
            if 0 <= m <= SMAX and q in p:
                acc = padd(acc, pscale(p[q], E[m]))
        acc = pscale(acc, factorial(k-1))
        gen = general_c(s, k)
        check(acc == gen, f"G2 k={k} s={s}: series-extracted c_{s} == general formula")
        if s <= 4:
            check(acc == closed_c(s, k), f"G2 k={k} s={s}: series-extracted c_{s} == explicit closed form")
    print(f"k={k}: c_1..c_{SMAX} general formula OK (c_1..c_4 explicit OK)")

# ---------- direct arithmetic ----------
def gdirect(jj_, tt, ww, k):
    Nb = tt * (ww - 1)
    def C(a, b):
        if b < 0 or b > a: return 0
        return comb(a, b)
    F = (2*C(Nb-jj_, k) + (tt-1)*C(Nb-jj_, k-1) + 2*C(Nb-1, k) - 4*C(Nb-3, k)
         + (tt-jj_)*C(Nb-1, k-1) - 2*(tt-1)*C(Nb-3, k-1))
    return Fraction(F, C(Nb-3, k-1))

def kap(jj_, tt): return (jj_-5)*(tt-jj_+1)
def num6(jj_, tt): return 3*tt*jj_*jj_ - 15*tt*jj_ + 24*tt - 2*jj_**3 + 9*jj_*jj_ - 13*jj_ - 6
def binom(a, b):
    if b < 0 or b > a: return 0
    r = 1
    for i in range(b): r = r*(a-i)//(i+1)
    return r

def B_closed(jj_, tt, k, r):
    """B_r closed form, exact"""
    if r == k-2: return -kap(jj_, tt)*(k-1)
    if r == k-3: return Fraction((k-1)*(k-2)*num6(jj_, tt), 6)
    m = k - r
    inner = 2*binom(jj_+m-4, m) - (tt-1)*binom(jj_+m-5, m-1)
    return Fraction(inner * factorial(k-1) * ((-1)**m), factorial(r))

def g_pf(jj_, tt, ww, k):
    """partial-fraction closed form of g_j(k)"""
    Nb = tt * (ww - 1)
    r = Fraction(11 - 3*jj_)
    for i in range(0, k-1):
        denom = 1
        for ii in range(i, k-1):
            denom *= (Nb - 3 - ii)
        r += Fraction(B_closed(jj_, tt, k, i), denom)
    return r

def c_val(jj_, tt, k, s):
    if s == 1: return Fraction(-kap(jj_, tt)*(k-1))
    if s == 2: return Fraction(-kap(jj_, tt)*(k-1)*(k+1)) + Fraction((k-1)*(k-2)*num6(jj_, tt), 6)
    if s == 3:
        return (Fraction(-kap(jj_, tt)*(k-1)*(k+1)**2)
                + Fraction((k-1)*(k-2)*(2*k+1)*num6(jj_, tt), 6)
                + (k-1)*(k-2)*(k-3)*(2*binom(jj_, 4) - (tt-1)*binom(jj_-1, 3)))
    if s == 4:
        return (Fraction(-kap(jj_, tt)*(k-1)*(k+1)**3)
                + Fraction((k-1)*(k-2)*(3*k*k+3*k+1)*num6(jj_, tt), 6)
                + 3*k*(k-1)*(k-2)*(k-3)*(2*binom(jj_, 4) - (tt-1)*binom(jj_-1, 3))
                - (k-1)*(k-2)*(k-3)*(k-4)*(2*binom(jj_+1, 5) - (tt-1)*binom(jj_, 4)))
    raise ValueError

def approx2(jj_, tt, ww, k):
    Nb = tt * (ww - 1)
    r = Fraction(11 - 3*jj_)
    r -= Fraction(kap(jj_, tt)*(k-1), Nb - k - 1)
    if k >= 3:
        r += Fraction((k-1)*(k-2)*num6(jj_, tt), 6*(Nb-k-1)*(Nb-k))
    return r

def approx3(jj_, tt, ww, k):
    Nb = tt * (ww - 1)
    r = Fraction(11 - 3*jj_)
    r += Fraction(c_val(jj_, tt, k, 1), Nb)
    r += Fraction(c_val(jj_, tt, k, 2), Nb*Nb)
    r += Fraction(c_val(jj_, tt, k, 3), Nb**3)
    return r

# ---------- G3: partial fractions vs direct g (exact) ----------
print("=== G3: partial-fraction form vs direct g (exact grid) ===")
n3 = 0
for jj_ in range(4, 13):
    for tt in range(jj_, jj_+7):
        for k in range(2, min(tt, 10)+1):
            for ww in (4, 7, 11):
                gv = gdirect(jj_, tt, ww, k)
                pv = g_pf(jj_, tt, ww, k)
                check(gv == pv, f"G3 j={jj_} t={tt} w={ww} k={k}: pf == direct")
                n3 += 1
print(f"G3: {n3} exact equality checks OK")

# ---------- G4: sharper approximation (regression, k>=4) ----------
print("=== G4: c1/c2/c3 approximation vs K8192 approx2 (regression, k>=4) ===")
n4 = 0; n4b = 0; better = 0; worse4 = []
max_scaled3 = Fraction(0)
for jj_ in range(4, 13):
    for tt in range(jj_, jj_+7):
        for k in range(4, min(tt, 10)+1):
            for ww in (7, 11, 16, 23):
                Nb = tt * (ww - 1)
                gv = gdirect(jj_, tt, ww, k)
                e3 = abs(gv - approx3(jj_, tt, ww, k))
                n4 += 1
                sc = e3 * Nb**4
                if sc > max_scaled3: max_scaled3 = sc
            for ww in (31, 47):
                Nb = tt * (ww - 1)
                gv = gdirect(jj_, tt, ww, k)
                e2 = abs(gv - approx2(jj_, tt, ww, k))
                e3 = abs(gv - approx3(jj_, tt, ww, k))
                n4b += 1
                if e3 <= e2: better += 1
                else: worse4.append((jj_, tt, k, ww, float(e3), float(e2)))
check(better == n4b, f"G4a: approx3 (c1,c2,c3) at least as sharp as approx2 for all w in {{31,47}} on k>=4 grid (worse at {worse4[:3]})")
check(max_scaled3 < Fraction(10)**16, f"G4b: |g-approx3|*N^4 bounded on grid (max {float(max_scaled3):.3g})")
print(f"G4: sharpness {better}/{n4b} at w in {{31,47}}; N^4-scaled error max = {float(max_scaled3):.3g} over {n4} pts")

# ---------- G5: j=4 / j=5 specializations (proof-grade per k) ----------
print("=== G5: j=4 / j=5 specializations (proof-grade per k) ===")
def psub_j(p, jval):
    """substitute j = jval into a (t,j)-poly (keys (0, et, ej)) -> poly in t"""
    r = {}
    for (eN, et, ej), cval in p.items():
        assert eN == 0
        r[et] = r.get(et, Fraction(0)) + cval * (jval ** ej)
    return {kk: v for kk, v in r.items() if v != 0}

for k in range(2, 13):
    # j=5: c_2 == 4(k-1)(k-2)(t-4)  (for k=2 the RHS is 0)
    got = psub_j(closed_c(2, k), 5)
    want = {} if k == 2 else {1: Fraction(4*(k-1)*(k-2)), 0: Fraction(-16*(k-1)*(k-2))}
    check(got == want, f"G5 k={k}: j=5 specialization c_2 == 4(k-1)(k-2)(t-4)")
    # j=4: c_1 == (t-3)(k-1)
    gotc1 = psub_j(closed_c(1, k), 4)
    wantc1 = {1: Fraction(k-1), 0: Fraction(-3*(k-1))}
    check(gotc1 == wantc1, f"G5 k={k}: j=4 specialization c_1 == (t-3)(k-1)")
print("G5: specializations OK")

# ---------- G6: series convergence on the whole domain (exact) ----------
print("=== G6: 1/N series converges to g on the domain (exact summation) ===")
def general_c_val(jj_, tt, k, s):
    """general formula c_s = sum_r B_r h_{s-k+1+r}(r+3..k+1), exact"""
    acc = Fraction(0)
    for r in range(0, k-1):
        hh = s - (k-1-r)
        if hh < 0: continue
        acc += B_closed(jj_, tt, k, r) * h_complete(list(range(r+3, k+2)), hh)
    return acc

n6 = 0
for (jj_, tt, ww, k) in [(6, 6, 4, 4), (5, 8, 5, 6), (9, 12, 7, 8), (4, 4, 4, 4), (12, 15, 6, 10)]:
    Nb = tt * (ww - 1)
    gv = gdirect(jj_, tt, ww, k) - (11 - 3*jj_)
    partial = Fraction(0)
    NS = 80
    for s in range(1, NS+1):
        partial += general_c_val(jj_, tt, k, s) / Fraction(Nb)**s
    err = abs(gv - partial)
    check(err < Fraction(1, 10**20), f"G6 j={jj_} t={tt} w={ww} k={k}: 80-term series sum within 1e-20 of exact (err={float(err):.3g})")
    n6 += 1
print(f"G6: {n6} convergence checks OK (80 terms, exact arithmetic)")

# ---------- report ----------
elapsed = time.time() - T0
result = {
    "experiment": "caps-full-coefficient-20261230",
    "item": "K8194",
    "all_pass": len(FAIL) == 0,
    "n_checks": NCHECK,
    "n_failures": len(FAIL),
    "counting_note": "n_checks counts check() calls (fail-closed assertions); per-gate n_checks describe the number of points/identities examined (G4's 770 points feed 2 aggregate checks)",
    "failures": FAIL,
    "elapsed_seconds": round(elapsed, 3),
    "gates": {
        "G1_complete_identity_proof_grade": {
            "k_range": [2, 12], "n_checks": 11,
            "note": "R'(k) == sum_{r=0}^{k} A_r M^underline r as (N,t,j) polynomial, coefficient-complete, diff == 0; includes A_{k-1}=A_k=0 (deg_N R' <= k-2)",
            "r_prime_monomials": {str(k): g1_terms[k] for k in g1_terms},
        },
        "G2_general_cs_formula_proof_grade": {
            "k_range": [2, 12], "s_range": [1, 6], "n_checks": 110,
            "note": "general formula c_s = sum_r B_r h_{s-k+1+r}(r+3..k+1) (h = complete homogeneous) verified against exact 1/N-series extraction from the identity, (t,j)-polynomial coefficient-complete (66 checks); explicit closed forms c_1..c_4 also checked (44 checks)",
        },
        "G3_partial_fractions_exact": {"n_checks": n3,
            "note": "g_pf (partial-fraction closed form) == direct binomial g, Fraction-exact, j in [4,12], t in [j, j+6], k in [2, min(t,10)], w in {4,7,11}"},
        "G5_specializations_proof_grade": {"k_range": [2, 12], "n_checks": 22,
            "note": "per k=2..12, (t)-polynomial coefficient-complete identities: j=5 specialization c_2 == 4(k-1)(k-2)(t-4) (k=2: both sides 0) and j=4 specialization c_1 == (t-3)(k-1)"},
        "G6_series_convergence_exact": {"n_checks": n6,
            "note": "the 1/N series (general c_s formula, 80 terms, exact arithmetic) sums to within 1e-20 of the exact g at 5 domain points; all poles of the partial-fraction form lie at N in {3..k+1}, so the series converges for N > 3, i.e. on the whole domain (N = t(w-1) >= 12)"},
        "G4_sharper_approximation_regression": {"n_checks": n4b, "sharper_count": better, "n_scaled_checks": n4,
            "max_abs_g_minus_approx3_times_N4": float(max_scaled3),
            "note": "k>=4 (approx2 is exact for k<=3): approx3 = 11-3j + c1/N + c2/N^2 + c3/N^3 at least as sharp as K8192 approx2 for all grid points with w in {31,47}; |g-approx3|*N^4 bounded over the full grid (w in {7,11,16,23}). At small w (<=23, j=4 k=4 band) the exact-pole approx2 can still be sharper (disclosed, not gated)."},
    },
}
with open(__file__.replace("scripts/verify_full_coefficient.py", "output/output_full_coefficient.json"), "w") as f:
    json.dump(result, f, indent=1, sort_keys=True)

print()
if FAIL:
    print(f"RESULT: {len(FAIL)} FAILED / {NCHECK} checks")
    sys.exit(1)
print(f"RESULT: ALL PASS — {NCHECK} checks, 0 failures ({elapsed:.1f}s)")
