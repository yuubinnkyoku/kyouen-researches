#!/usr/bin/env python3
"""K8192 verifier: caps-leading-correction.

Theorem C4 (universal, hand proof via Vandermonde for falling factorials):
  Let R'(k) := F^{(j)}(k) - (11-3j)*C(N-3,k-1), M := N-3, kappa := (j-5)(t-j+1).
  In the falling-factorial basis M^{underline r}:
    coeff of M^{underline k-1} and M^{underline k} in R' is 0,
    coeff of M^{underline k-2} in R' is -kappa/(k-2)!.
  Consequently, as w -> inf (N = t(w-1) -> inf, j,k,t fixed):
    g_j(k) = 11 - 3j - kappa*(k-1)/N + O(1/N^2).

Theorem C5 (universal, k >= 3):
    coeff of M^{underline k-3} in R' is Num6/(6(k-3)!),
    Num6 = 3t j^2 - 15t j + 24t - 2j^3 + 9j^2 - 13j - 6.
  Consequently:
    g_j(k) = 11 - 3j - kappa*(k-1)/(N-k-1)
             + (k-1)(k-2)*Num6/(6(N-k-1)(N-k)) + O(1/N^3).

Corollaries (universal, from C4/C5):
  C4a: j>=6: for every k, g_j(k) < 11-3j for all sufficiently large w (all columns
       approach from below). C4b: j=4: g_4(k) > -1 for large w. C4c: j=5: kappa=0,
       Num6(5,t)=24(t-4)>0, so g_5(k) > -4 for large w (k>=3); k=2 exactly -4.
  C4d: the first-correction coefficient -kappa*(k-1) generalizes K8186 N1's
       c_1 = (k-1)(t-3) (the j=4 case: -kappa = t-3).

Gates:
  H1 (proof-grade, k=2..12): polynomial identity in (N,t,j):
      R'(k) == -kappa/(k-2)! * M^{underline k-2} + Num6/(6(k-3)!) * M^{underline k-3} + S_k
      with deg_N S_k <= k-4 (S_k == 0 for k <= 3). Checked by own integer/Fraction
      polynomial engine: the difference has no monomial with N-exponent >= k-3.
  H2 (proof-grade): monomial N^{k-2} coefficient of R'(k) == -kappa/(k-2)!.
  H3 (regression): direct g vs the two-term approximation on a grid.
  H4 (regression): all-columns-below for j>=6, t>=j+5, w>=13 (finite check).
  H5 (regression): asymptotic stability: |g - approx2| * N^3 stays bounded as w grows.

All computation exact (int / Fraction). Standard library only. Fail-closed.
"""
import sys
from math import comb, factorial
from fractions import Fraction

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
    return {} if c == 0 else {(0,0,0): c}
def psub(a, b): return padd(a, pscale(b, -1))
def plin(w, c):  # (w - c)
    return padd(pvar(w), pconst(-c))
def pprod(factors):
    r = pconst(1)
    for f in factors: r = pmul(r, f)
    return r

Nv, tv, jv = pvar('N'), pvar('t'), pvar('j')
# M = N - 3
Mv = plin('N', 3)
# (N - j - c) as poly
def pNj(c): return padd(padd(Nv, pconst(-c)), pscale(jv, -1))

def Cpoly(base, k):
    """C(N - s, k) as a poly: base 'Nj' means N-j (s=j symbolic); ('Ns', s) means N-s."""
    if base == 'Nj':
        num = pprod([pNj(i) for i in range(k)])
    else:
        s = base
        num = pprod([plin('N', s + i) for i in range(k)])
    return pscale(num, Fraction(1, factorial(k)))

def kappa_poly():
    return pmul(psub(jv, pconst(5)), padd(psub(tv, jv), pconst(1)))
def Num6_poly():
    # 3t j^2 - 15t j + 24t - 2j^3 + 9j^2 - 13j - 6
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

def Fpoly(k):
    F = pconst(0)
    F = padd(F, pscale(Cpoly('Nj', k), 2))                       # 2C(N-j,k)
    F = padd(F, pmul(plin('t', 1), Cpoly('Nj', k-1)))            # (t-1)C(N-j,k-1)
    F = padd(F, pscale(Cpoly(1, k), 2))                          # 2C(N-1,k)
    F = padd(F, pscale(Cpoly(3, k), -4))                         # -4C(N-3,k)
    F = padd(F, pmul(psub(tv, jv), Cpoly(1, k-1)))               # (t-j)C(N-1,k-1)
    F = padd(F, pscale(pmul(plin('t', 1), Cpoly(3, k-1)), -2))   # -2(t-1)C(N-3,k-1)
    return F

def Rp(k):
    return psub(Fpoly(k), pmul(psub(pconst(11), pscale(jv, 3)), Cpoly(3, k-1)))

def Mfall(r):
    """M^{underline r} = prod_{i=0}^{r-1}(N-3-i)."""
    return pprod([plin('N', 3+i) for i in range(r)])

# H1 + H2 (proof-grade, k = 2..12)
print("=== H1/H2: proof-grade falling-basis top-2 identity, k=2..12 ===")
for k in range(2, 13):
    R = Rp(k)
    target = pscale(pmul(KAP, Mfall(k-2)), Fraction(-1, factorial(k-2)))
    if k >= 3:
        target = padd(target, pscale(pmul(NUM6, Mfall(k-3)), Fraction(1, 6*factorial(k-3))))
    diff = psub(R, target)
    bad = [e for e in diff if e[0] >= k-3]
    check(len(bad) == 0, f"H1 k={k}: residual has N-degree <= k-4 (offending monomials: {bad})")
    # H2: monomial N^{k-2} coefficient of R' == -kappa/(k-2)!
    top = {e: c for e, c in R.items() if e[0] == k-2}
    # sum over (et,ej) should equal -kappa/(k-2)! as poly in (t,j): reconstruct
    got = {}
    for (eN, et, ej), c in top.items():
        got[(et, ej)] = got.get((et, ej), Fraction(0)) + c
    want = {(e[1], e[2]): Fraction(v, factorial(k-2)) for e, v in pscale(KAP, -1).items()}
    check(got == want, f"H2 k={k}: N^(k-2) coefficient of R' == -kappa/(k-2)!")
    print(f"k={k}: H1 residual N-degree <= {k-4} OK, H2 top-coeff OK (R' terms={len(R)})")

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

def approx2(jj_, tt, ww, k):
    Nb = tt * (ww - 1)
    r = Fraction(11 - 3*jj_)
    if k >= 2:
        r -= Fraction(kap(jj_, tt)*(k-1), Nb - k - 1)
    if k >= 3:
        r += Fraction((k-1)*(k-2)*num6(jj_, tt), 6*(Nb-k-1)*(Nb-k))
    return r

# H3: approximation sanity vs direct g (regression; difference must be O(1/N^3)-small)
print("=== H3: approx2 vs direct g (regression) ===")
n3 = 0
worst = None
for jj_ in range(4, 13):
    for tt in range(jj_, jj_ + 7):
        for k in range(2, min(tt, 9) + 1):
            for ww in (10, 20, 40):
                Nb = tt * (ww - 1)
                if Nb - k - 1 <= 0: continue
                gv = gdirect(jj_, tt, ww, k)
                av = approx2(jj_, tt, ww, k)
                err = abs(gv - av) * Nb**3
                n3 += 1
                if worst is None or err > worst[0]:
                    worst = (err, jj_, tt, k, ww)
print(f"H3: {n3} points, max |g-approx2|*N^3 = {worst[0]:.3g} at j={worst[1]} t={worst[2]} k={worst[3]} w={worst[4]}")
check(worst[0] < 1e12, "H3 error bound sanity")
# H5: for fixed spots, |g-approx2|*N^3 stays bounded as w doubles (regression)
for (jj_, tt, k) in [(6, 6, 3), (6, 6, 6), (10, 12, 5), (12, 12, 12), (8, 20, 8)]:
    vals = []
    for ww in (8, 16, 32, 64, 128):
        Nb = tt * (ww - 1)
        vals.append(abs(gdirect(jj_, tt, ww, k) - approx2(jj_, tt, ww, k)) * Nb**3)
    check(max(vals) <= 2*vals[0] + Fraction(1), f"H5 spot j={jj_} t={tt} k={k}: N^3-scaled error bounded")
print("H5: asymptotic stability spots OK")

# H4: all-columns-below for j>=6, t>=j+5, w>=13 (finite regression)
print("=== H4: all-below grid (regression) ===")
n4 = 0
for jj_ in range(6, 17):
    for tt in (jj_ + 5, jj_ + 10):
        for ww in (13, 20):
            for k in range(2, tt + 1):
                check(gdirect(jj_, tt, ww, k) < 11 - 3*jj_, f"H4 j={jj_} t={tt} w={ww} k={k} below")
                n4 += 1
print(f"H4: {n4} all-below checks OK")

print()
if FAIL:
    print(f"RESULT: {len(FAIL)} FAILED / {NCHECK} checks")
    sys.exit(1)
print(f"RESULT: ALL PASS — {NCHECK} checks, 0 failures")
