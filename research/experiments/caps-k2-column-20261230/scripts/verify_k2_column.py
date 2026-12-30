#!/usr/bin/env python3
"""K8191 verifier: caps-k2-column.

Theorem C2 (universal, hand proof + proof-grade coefficient check):
  For all j>=4, t>=j, w>=4 (N = t(w-1)):
    g_j(2) = 11 - 3j - (j-5)(t-j+1)/(N-3).

Theorem C3 (universal identity, hand proof + proof-grade coefficient check):
  g_j(3) = 11 - 3j + [B(j,m) - 6*kappa*N] / (3*(N-3)*(N-4)),
  m = t-j, kappa = (j-5)(t-j+1), B(j,m) = j^3+3j^2 m-6j^2+3jm+29j-66m-96.

Corollaries C2a-C2d (universal, from C2 by one-line sign arguments):
  C2a j=4:  -1 < g_4(2) = -1 + (t-3)/(N-3) < 0, strictly decreasing in w, strictly increasing in t.
  C2b j=5:  g_5(2) = -4 identically (re-derives K8186 N3(ii)).
  C2c j>=6: g_j(2) < 11-3j = g_j(1), strictly INCREASING in w (the precise locus of the
            K8186 Theorem-N2 w-monotonicity breakdown), limit 11-3j from below as w->inf.
  C2d: sign of g_j(2)-g_j(1) = -(j-5)(t-j+1)/(N-3) flips exactly at j=5.

Observation O3 (finite witnesses only, no universal claim):
  the k=3 correction is negative for small j (e.g. j=6) but positive for large j at t=j, w=4
  (e.g. j=18: g_18(3) > 11-3*18 at (t,w)=(18,4)); sign flip between j=17 and j=18 there.

All computation exact (int / Fraction). Standard library only.
Fail-closed: any failed check aborts with nonzero exit; summary printed only if all pass.
"""
import sys
from math import comb
from fractions import Fraction

FAIL = []
NCHECK = 0

def check(cond, label):
    global NCHECK
    NCHECK += 1
    if not cond:
        FAIL.append(label)
        print(f"FAIL: {label}")

# ---------- proof-grade polynomial engine (dict: (eN,et,ej) -> int coeff) ----------
def pzero(): return {}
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
    return {k: v*s for k, v in a.items() if v*s != 0}
def pvar(which):
    return {(1,0,0): 1} if which == 'N' else ({(0,1,0): 1} if which == 't' else {(0,0,1): 1})
def pconst(c):
    return {} if c == 0 else {(0,0,0): c}
def pshift(which, c):
    """(var - c) as a poly."""
    return padd(pvar(which), pconst(-c))
def pfall(which, shifts):
    """product over c in shifts of (which - c).
    Plain falling factorial of variable which."""
    r = pconst(1)
    for c in shifts:
        r = pmul(r, pshift(which, c))
    return r
def pfallNj(shifts):
    """prod_{c in shifts} (N - j - c)."""
    r = pconst(1)
    for c in shifts:
        r = pmul(r, padd(padd(pvar('N'), pconst(-c)), pscale(pvar('j'), -1)))
    return r
def psub(a, b): return padd(a, pscale(b, -1))
def pcoefdiff(a, b):
    """full coefficient-wise difference report; returns dict of nonzero diff coefficients."""
    d = psub(a, b)
    return d

# F^{(j)}(2) as polynomial in (N, t, j):
#   (N-j)(N-j-1) + (t-1)(N-j) + (N-1)(N-2) - 2(N-3)(N-4) + (t-j)(N-1) - 2(t-1)(N-3)
F2 = pconst(0)
F2 = padd(F2, pfallNj([0, 1]))                                   # (N-j)(N-j-1)
F2 = padd(F2, pmul(pshift('t', 1), pfallNj([0])))                 # (t-1)(N-j)
F2 = padd(F2, pfall('N', [1, 2]))                                 # (N-1)(N-2)
F2 = padd(F2, pscale(pfall('N', [3, 4]), -2))                     # -2(N-3)(N-4)
F2 = padd(F2, pmul(psub(pvar('t'), pvar('j')), pshift('N', 1)))   # (t-j)(N-1)
F2 = padd(F2, pscale(pmul(pshift('t', 1), pshift('N', 3)), -2))   # -2(t-1)(N-3)

# Target: (11-3j)N + (5-j)t + j^2+3j-28
T2 = padd(pmul(psub(pconst(11), pscale(pvar('j'), 3)), pvar('N')),
          padd(pmul(psub(pconst(5), pvar('j')), pvar('t')),
               padd(pmul(pvar('j'), pvar('j')),
                    padd(pmul(pvar('j'), pconst(3)), pconst(-28)))))

# G1: proof-grade coefficient identity for k=2
d = pcoefdiff(F2, T2)
check(len(d) == 0, f"G1 k=2 coefficient identity (nonzero diff coeffs: {d})")
print(f"G1: F2 terms={len(F2)}, target terms={len(T2)}, coefficient diff={len(d)}")

# G3: reduction identity: T2 = (11-3j)(N-3) - kappa, kappa=(j-5)(t-j+1)
kappa = pmul(psub(pvar('j'), pconst(5)), padd(psub(pvar('t'), pvar('j')), pconst(1)))
T2b = psub(pmul(psub(pconst(11), pscale(pvar('j'), 3)), pshift('N', 3)), kappa)
d = pcoefdiff(T2, T2b)
check(len(d) == 0, f"G3 reduction identity (nonzero diff coeffs: {d})")

# F^{(j)}(3) as polynomial in (N, t, j):
#   (N-j)(N-j-1)(N-j-2)/3 + (t-1)(N-j)(N-j-1)/2 + (N-1)(N-2)(N-3)/3
#   - 2(N-3)(N-4)(N-5)/3 + (t-j)(N-1)(N-2)/2 - (t-1)(N-3)(N-4)
F3 = pconst(0)
F3 = padd(F3, pscale(pfallNj([0, 1, 2]), Fraction(1, 3)))
F3 = padd(F3, pscale(pmul(pshift('t', 1), pfallNj([0, 1])), Fraction(1, 2)))
F3 = padd(F3, pscale(pfall('N', [1, 2, 3]), Fraction(1, 3)))
F3 = padd(F3, pscale(pfall('N', [3, 4, 5]), Fraction(-2, 3)))
F3 = padd(F3, pscale(pmul(psub(pvar('t'), pvar('j')), pfall('N', [1, 2])), Fraction(1, 2)))
F3 = padd(F3, pscale(pmul(pshift('t', 1), pfall('N', [3, 4])), -1))

# Target for k=3: (11-3j)(N-3)(N-4)/2 + (B - 6*kappa*N)/6
#   B(j, t-j) = j^3 + 3j^2(t-j) - 6j^2 + 3j(t-j) + 29j - 66(t-j) - 96
j = pvar('j'); t = pvar('t'); N = pvar('N')
jj = pmul(j, j)
B = pconst(0)
B = padd(B, pmul(jj, j))                                            # j^3
B = padd(B, pscale(pmul(jj, psub(t, j)), 3))                        # 3j^2(t-j)
B = padd(B, pscale(jj, -6))                                         # -6j^2
B = padd(B, pmul(pscale(j, 3), psub(t, j)))                         # 3j(t-j)
B = padd(B, pscale(j, 29))                                          # 29j
B = padd(B, pscale(psub(t, j), -66))                                # -66(t-j)
B = padd(B, pconst(-96))
T3 = padd(pmul(psub(pconst(11), pscale(j, 3)), pscale(pfall('N', [3, 4]), Fraction(1, 2))),
          pscale(psub(B, pmul(pscale(kappa, 6), N)), Fraction(1, 6)))
d = pcoefdiff(F3, T3)
check(len(d) == 0, f"G2 k=3 coefficient identity (nonzero diff coeffs: {d})")
print(f"G2: F3 terms={len(F3)}, target terms={len(T3)}, coefficient diff={len(d)}")

# G6: k=3 leading N-coefficient identity: j^2 - jt - 6j + 5t + 5 = -kappa
lead = padd(padd(psub(jj, pmul(j, t)), pscale(j, -6)),
            padd(pmul(pconst(5), t), pconst(5)))
d = pcoefdiff(lead, pscale(kappa, -1))
check(len(d) == 0, f"G6 k=3 leading-coefficient identity (diff: {d})")

# ---------- direct arithmetic (independent of the polynomial engine) ----------
def Fgen(jj_, tt, ww, k):
    Nb = tt * (ww - 1)
    def C(a, b):
        if b < 0 or b > a: return 0
        return comb(a, b)
    return (2*C(Nb-jj_, k) + (tt-1)*C(Nb-jj_, k-1) + 2*C(Nb-1, k) - 4*C(Nb-3, k)
            + (tt-jj_)*C(Nb-1, k-1) - 2*(tt-1)*C(Nb-3, k-1))

def g(jj_, tt, ww, k):
    Nb = tt * (ww - 1)
    return Fraction(Fgen(jj_, tt, ww, k), comb(Nb-3, k-1))

def kap(jj_, tt): return (jj_ - 5) * (tt - jj_ + 1)
def Bf(jj_, mm): return jj_**3 + 3*jj_*jj_*mm - 6*jj_*jj_ + 3*jj_*mm + 29*jj_ - 66*mm - 96

# G4: closed forms vs direct g over a Fraction grid
n4 = 0
for jj_ in range(4, 22):
    for tt in range(jj_, jj_ + 30):
        for ww in range(4, 16):
            Nb = tt * (ww - 1)
            pred2 = Fraction(11 - 3*jj_) - Fraction(kap(jj_, tt), Nb - 3)
            check(pred2 == g(jj_, tt, ww, 2), f"G4 k=2 closed form j={jj_} t={tt} w={ww}")
            n4 += 1
            if Nb - 4 > 0:
                mm = tt - jj_
                pred3 = Fraction(11 - 3*jj_) + Fraction(Bf(jj_, mm) - 6*kap(jj_, tt)*Nb, 3*(Nb-3)*(Nb-4))
                check(pred3 == g(jj_, tt, ww, 3), f"G4 k=3 closed form j={jj_} t={tt} w={ww}")
                n4 += 1
print(f"G4: closed-form grid checks: {n4}")

# G5: corollaries over grid
n5 = 0
for jj_ in range(4, 17):
    for tt in range(jj_, jj_ + 21):
        for ww in range(4, 13):
            v2 = g(jj_, tt, ww, 2)
            v1 = g(jj_, tt, ww, 1)
            c = 11 - 3*jj_
            check(v1 == c, f"G5 g_j(1) identity j={jj_} t={tt} w={ww}")
            if jj_ == 4:
                check(v2 > -1, f"G5 C2a lower j=4 t={tt} w={ww}")
                check(v2 < 0, f"G5 C2a upper j=4 t={tt} w={ww}")
                if ww < 12:
                    check(g(4, tt, ww+1, 2) < v2, f"G5 C2a w-decrease j=4 t={tt} w={ww}")
                if tt < 4 + 20:
                    check(g(4, tt+1, ww, 2) > v2, f"G5 C2a t-increase j=4 t={tt} w={ww}")
            elif jj_ == 5:
                check(v2 == -4, f"G5 C2b j=5 t={tt} w={ww}")
            else:
                check(v2 < c, f"G5 C2c below j={jj_} t={tt} w={ww}")
                check(v2 < v1, f"G5 C2c below g_j(1) j={jj_} t={tt} w={ww}")
                if ww < 12:
                    check(g(jj_, tt, ww+1, 2) > v2, f"G5 C2c w-increase j={jj_} t={tt} w={ww}")
            n5 += 1
print(f"G5: corollary grid checks: {n5}")

# G5b: C2c for larger j spot checks
for jj_ in [20, 30, 50]:
    for tt in [jj_, jj_ + 10, 2*jj_]:
        for ww in [4, 7, 12]:
            v2 = g(jj_, tt, ww, 2)
            check(v2 < 11 - 3*jj_, f"G5b C2c below j={jj_} t={tt} w={ww}")
            if ww < 12:
                check(g(jj_, tt, ww+1, 2) > v2, f"G5b C2c w-increase j={jj_} t={tt} w={ww}")

# G7: k=3 sign witnesses (finite observation, no universal claim)
w6 = g(6, 6, 4, 3)
check(w6 < -7, f"G7 witness j=6 t=6 w=4 k=3 below ({w6})")
w17 = g(17, 17, 4, 3)
check(w17 < 11 - 51, f"G7 witness j=17 t=17 w=4 k=3 below ({w17})")
w18 = g(18, 18, 4, 3)
check(w18 > 11 - 54, f"G7 witness j=18 t=18 w=4 k=3 above ({w18})")
w39 = g(39, 39, 4, 3)
check(w39 > 11 - 117, f"G7 witness j=39 t=39 w=4 k=3 above ({w39})")
print(f"G7 witnesses: g_6(3)@ (6,4) = {w6} (< -7), g_17(3)@(17,4) = {w17} (< -40), "
      f"g_18(3)@(18,4) = {w18} (> -43), g_39(3)@(39,4) = {w39} (> -106)")


# G8: k=3 corollaries for j=4 and j=5 (exact closed forms + signs)
n8 = 0
for tt in range(4, 40):
    for ww in range(4, 16):
        Nb = tt * (ww - 1)
        if Nb - 4 <= 0: continue
        v34 = g(4, tt, ww, 3)
        pred34 = Fraction(-1) + Fraction(2*((tt-3)*Nb - (tt-2)), (Nb-3)*(Nb-4))
        check(v34 == pred34, f"G8 j=4 k=3 closed form t={tt} w={ww}")
        check(v34 > -1, f"G8 C3a j=4 k=3 > -1 t={tt} w={ww}")
        if tt >= 5:
            v35 = g(5, tt, ww, 3)
            pred35 = Fraction(-4) + Fraction(8*(tt-4), (Nb-3)*(Nb-4))
            check(v35 == pred35, f"G8 j=5 k=3 closed form t={tt} w={ww}")
            check(v35 > -4, f"G8 C3b j=5 k=3 > -4 t={tt} w={ww}")
        n8 += 1
print(f"G8: k=3 corollary checks (j=4,5): {n8}")

# ---------- summary ----------
print()
if FAIL:
    print(f"RESULT: {len(FAIL)} FAILED / {NCHECK} checks")
    sys.exit(1)
print(f"RESULT: ALL PASS — {NCHECK} checks, 0 failures")
