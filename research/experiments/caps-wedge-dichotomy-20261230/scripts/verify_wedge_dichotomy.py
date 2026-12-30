#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
K8199 caps-wedge-dichotomy verifier.
Fail-closed gates for:
  Lemma J   (j-monotonicity of F),
  Theorem W (wedge characterization A(w,j)>0),
  Theorem RN (R(inf;w,j) < 0 on the wedge),
  Theorem NFW (no false wedge: A<=0 => g<0 for all t>=j),
  Corollary TD (tau dichotomy) + complete tau certificates.
Standard library only. Exact integer/Fraction arithmetic throughout.
Deterministic. No timestamps in output.
"""
import json
from fractions import Fraction as Fr
from math import comb

FAILS = []
NCHECK = [0]

def check(cond, label):
    NCHECK[0] += 1
    if not cond:
        FAILS.append(label)
    return bool(cond)

# ---------------- engine ----------------
def F(j, t, w):
    N = (w - 1) * t
    return (2 * comb(N - j, t) + (t - 1) * comb(N - j, t - 1)
            + 2 * comb(N - 1, t) - 4 * comb(N - 3, t)
            + (t - j) * comb(N - 1, t - 1) - 2 * (t - 1) * comb(N - 3, t - 1))

def g(j, t, w):
    N = (w - 1) * t
    return Fr(F(j, t, w), comb(N - 3, t - 1))

def D(j, t, w):
    return F(j, t, w) - (j + 7)

def A(w, j):
    rho = Fr(w - 2, w - 1)
    return rho ** (j - 3) + rho ** (-2) - 2

def in_wedge(w, j):
    return (j <= 5) or (j == 6 and w <= 7) or (j in (7, 8) and w <= 5) or (w == 4)

# N0 product form (K8186 Lemma N0), independent engine
def g_N0(j, t, w):
    N = (w - 1) * t
    k = t
    sj = Fr(1)
    for i in range(0, j - 3):
        sj *= Fr(N - j - k + 2 + i, N - j + 1 + i)
    s2 = Fr((N - 1) * (N - 2), (N - k - 1) * (N - k))
    rjk = Fr(N - j - k + 1, k) * sj
    rt = Fr(N - k, k) * s2
    q3 = Fr(N - k - 2, k)
    return 2 * rjk + (t - 1) * sj + 2 * rt - 4 * q3 + (t - j) * s2 - 2 * (t - 1)

# T1/T2 closed forms (K8198), exact
def coeffs(w, j):
    rho = Fr(w - 2, w - 1)
    n = j - 3
    u = [Fr(0)] * n
    v = [Fr(0)] * n
    for i in range(n):
        p = j - 2 - i
        q = j - 1 - i
        u[i] = Fr(q, w - 1) - Fr(p, w - 2)
        v[i] = Fr(q * q, (w - 1) ** 2) - Fr(p * q, (w - 2) * (w - 1))
    sig1 = sum(u)
    sig2 = sum(v) + (sig1 * sig1 - sum(x * x for x in u)) / 2
    B = 2 * (w - 2) - 1
    beta1 = Fr(1, w - 2) - Fr(3, w - 1)
    beta2 = Fr(1, (w - 2) ** 2) - Fr(3, (w - 1) * (w - 2)) + Fr(2, (w - 1) ** 2)
    A_ = rho ** n + rho ** (-2) - 2
    R = rho ** n * (B + sig1) + rho ** (-2) * (2 * (w - 2) - j + beta1) + 2 - 4 * (w - 2)
    c = (rho ** n * (B * sig1 - 2 * (j - 1) + sig2 - sig1)
         + rho ** (-2) * (beta1 * (2 * (w - 2) - j) + beta2) + 8)
    return dict(rho=rho, n=n, sig1=sig1, sig2=sig2, B=B, beta1=beta1,
               beta2=beta2, A=A_, R=R, c=c)

def E1(w, j, t0):
    # K8198 Lemma T3 explicit residual bound E1(t0)
    cf = coeffs(w, j)
    rho, n, sig1, sig2, B, beta2 = cf['rho'], cf['n'], cf['sig1'], cf['sig2'], cf['B'], cf['beta2']
    X = Fr(j - 1, (w - 1) * t0)
    Y = Fr(j - 2, (w - 2) * t0)
    M = (X + Y) / (1 - X)
    Dsj = Fr(n * (n - 1), 2) * M * M * (1 + M) ** (n - 2) + n * (X + Y) * X / (1 - X)
    a = Fr(1, (w - 1) * t0)
    b = Fr(2, (w - 1) * t0)
    cc = Fr(1, (w - 2) * t0)
    Ts2 = (cc ** 3 + cc * cc * (a + b) + a * b * cc) / (1 - cc)
    E = rho ** n * ((1 + Fr(B, t0) + Fr(2 * (j - 1), t0 * t0)) * t0 * Dsj
                    + abs(sig2) + Fr(2 * (j - 1) * abs(sig1), t0))
    E += rho ** (-2) * ((1 + Fr(2 * (w - 2) + j, t0)) * (abs(beta2) + t0 * Ts2) + abs(beta2))
    return E

# ---------------- Sturm (exact, Fraction coefficients) ----------------
def poly_eval(pc, x):
    r = Fr(0)
    for co in reversed(pc):
        r = r * x + co
    return r

def poly_deriv(pc):
    return [Fr(i) * pc[i] for i in range(1, len(pc))] or [Fr(0)]

def poly_divrem(a, b):
    # exact division with remainder over Q; lists index=power
    a = [Fr(x) for x in a]
    while a and a[-1] == 0:
        a.pop()
    db = len(b) - 1
    assert db >= 1
    q = [Fr(0)] * max(0, len(a) - db)
    r = a
    while r and len(r) - 1 >= db:
        da = len(r) - 1
        coef = r[da] / b[db]
        shift = da - db
        q[shift] = coef
        for i in range(db + 1):
            r[i + shift] = r[i + shift] - coef * b[i]
        r.pop()
        while r and r[-1] == 0:
            r.pop()
    return q, (r if r else [Fr(0)])

def sturm_chain(pc):
    ch = [pc]
    d = poly_deriv(pc)
    if any(x != 0 for x in d):
        ch.append(d)
        while True:
            _, rr = poly_divrem(ch[-2], ch[-1])
            r = [-x for x in rr]
            if any(x != 0 for x in r):
                ch.append(r)
            else:
                break
            if len(r) == 1:
                break
    return ch

def sign_changes(vals):
    nz = [x for x in vals if x != 0]
    cnt = 0
    for i in range(len(nz) - 1):
        if (nz[i] > 0) != (nz[i + 1] > 0):
            cnt += 1
    return cnt

def roots_in(pc, a, b):
    # distinct roots in (a, b]
    ch = sturm_chain(pc)
    va = sign_changes([poly_eval(p, a) for p in ch])
    vb = sign_changes([poly_eval(p, b) for p in ch])
    return va - vb

# ---------------- gates ----------------
report = {}

# G0: engine regression
n = 0
for (w, j, tmax) in [(4, 6, 40), (5, 9, 40), (8, 6, 40), (7, 7, 40), (6, 12, 30), (10, 4, 60)]:
    for t in range(j, min(tmax, j + 25)):
        check(g(j, t, w) == g_N0(j, t, w), f"G0 N0 mismatch w={w} j={j} t={t}")
        n += 1
known_tau = {(4, 4): 5, (5, 4): 12, (6, 4): 20, (4, 5): 6, (5, 5): 18, (4, 6): 7, (4, 7): 8}
for (j, w), tv in known_tau.items():
    ok = all(D(j, t, w) < 0 for t in range(j, tv)) and D(j, tv, w) >= 0
    check(ok, f"G0 known tau mismatch ({j},{w})")
    n += 1
report['G0_engine_regression'] = n

# G1: wedge dichotomy grid + factor identities
n = 0
for w in range(4, 41):
    for j in range(4, 31):
        check((A(w, j) > 0) == in_wedge(w, j), f"G1 wedge mismatch w={w} j={j}")
        n += 1
# identity A*rho^2 = rho^(j-1) - 2rho^2 + 1
for (w, j) in [(4, 6), (7, 6), (5, 9), (9, 4), (12, 20), (4, 30)]:
    rho = Fr(w - 2, w - 1)
    check(A(w, j) * rho * rho == rho ** (j - 1) - 2 * rho * rho + 1, f"G1 fj identity w={w} j={j}")
    n += 1
# j=4: rho^3-2rho^2+1 = (rho-1)(rho^2-rho-1); j=5: rho^4-2rho^2+1=(rho^2-1)^2 (poly identity by samples)
for w in range(4, 30):
    rho = Fr(w - 2, w - 1)
    check(rho ** 3 - 2 * rho ** 2 + 1 == (rho - 1) * (rho * rho - rho - 1), f"G1 j4 factor w={w}")
    check(rho ** 4 - 2 * rho ** 2 + 1 == (rho * rho - 1) ** 2, f"G1 j5 factor w={w}")
    n += 2
# rho^2-rho-1 < 0 on [2/3,1): increasing, value at 1 is -1
check(Fr(4, 9) - Fr(2, 3) - 1 < 0 and 1 - 1 - 1 < 0, "G1 j4 neg factor endpoints")
n += 1
report['G1_wedge_grid'] = n

# G2: boundary polynomials f_j(rho) = rho^(j-1)-2rho^2+1
n = 0
def fj(j, rho):
    return rho ** (j - 1) - 2 * rho * rho + 1
r56, r67, r34, r45, r23 = Fr(5, 6), Fr(6, 7), Fr(3, 4), Fr(4, 5), Fr(2, 3)
check(fj(6, r56) > 0, "G2 f6(5/6)>0")          # 101/7776
check(fj(6, r67) < 0, "G2 f6(6/7)<0")          # -113/16807
check(fj(7, r34) > 0, "G2 f7(3/4)>0")          # 217/4096
check(fj(7, r45) < 0, "G2 f7(4/5)<0")          # -279/15625
check(fj(8, r34) > 0, "G2 f8(3/4)>0")          # 139/16384
check(fj(8, r45) < 0, "G2 f8(4/5)<0")          # -5491/78125
check(fj(9, r34) < 0, "G2 f9(3/4)<0")          # -1631/65536
n += 7
# f6' = rho(5rho^3-4) < 0 on [2/3,5/6]: 5rho^3 <= 5(5/6)^3 = 625/216 < 4
check(Fr(5 * 125, 216) < 4, "G2 f6' neg on [2/3,5/6]")
# f6' zero unique on [6/7,1): 5rho^3-4 strictly increasing; f6(1)=0
check(fj(6, Fr(1)) == 0, "G2 f6(1)=0")
# f7' = 2rho(3rho^4-2) < 0 on [2/3,3/4]: 3rho^4 <= 3(3/4)^4 = 243/256 < 2
check(Fr(243, 256) < 2, "G2 f7' neg on [2/3,3/4]")
check(Fr(3 * 256, 625) < 2, "G2 f7' neg at 4/5")
check(fj(7, Fr(1)) == 0, "G2 f7(1)=0")
# f8' = rho(7rho^5-4) < 0 on [2/3,3/4]: 7rho^5 <= 7(3/4)^5 = 1701/1024 < 4
check(Fr(1701, 1024) < 4, "G2 f8' neg on [2/3,3/4]")
check(Fr(7 * 1024, 3125) < 4, "G2 f8' neg at 4/5")
check(fj(8, Fr(1)) == 0, "G2 f8(1)=0")
# f9' = 4rho(2rho^6-1) < 0 at 3/4: 2(3/4)^6 = 1458/4096 < 1
check(Fr(1458, 4096) < 1, "G2 f9' neg at 3/4")
check(fj(9, Fr(1)) == 0, "G2 f9(1)=0")
# j>=9 on [3/4,1): rho^(j-1) <= rho^8
for j in range(9, 40):
    for w in (5, 6, 8, 20):
        rho = Fr(w - 2, w - 1)
        check(fj(j, rho) <= fj(9, rho), f"G2 fj<=f9 j={j} w={w}")
        n += 1
# positive boundary values of A at wedge edge
for (w, j) in [(4, 6), (5, 6), (6, 6), (7, 6), (4, 7), (5, 7), (4, 8), (5, 8)]:
    check(A(w, j) > 0, f"G2 A wedge-edge positive w={w} j={j}")
    n += 1
report['G2_boundary_polynomials'] = n

# G3: Lemma J (j-monotonicity)
n = 0
for (w, j) in [(4, 6), (5, 9), (8, 6), (6, 7), (10, 12), (4, 20), (9, 15)]:
    for t in range(j + 1, j + 15):
        N = (w - 1) * t
        lhs = F(j + 1, t, w) - F(j, t, w)
        rhs = -2 * comb(N - j - 1, t - 1) - (t - 1) * comb(N - j - 1, t - 2) - comb(N - 1, t - 1)
        check(lhs == rhs, f"G3 identity w={w} j={j} t={t}")
        check(lhs < 0, f"G3 negativity w={w} j={j} t={t}")
        n += 2
# chain: g_j(t) < g_{j0}(t) for j>j0
for (w, j0, j, t) in [(8, 6, 9, 9), (6, 7, 10, 10), (5, 9, 14, 14), (9, 6, 8, 8)]:
    check(g(j, t, w) < g(j0, t, w), f"G3 chain w={w} j0={j0} j={j}")
    n += 1
report['G3_lemma_J'] = n

# G4: Theorem RN (R<0 on wedge)
n = 0
# (a) j=4: R(w,4)*rho^3 == P4(rho), P4 = -3r^5+2r^4+2r^3+5r^2-8r+1
P4 = [Fr(1), Fr(-8), Fr(5), Fr(2), Fr(2), Fr(-3)]
P5 = [Fr(1), Fr(-9), Fr(5), Fr(4), Fr(-7), Fr(9), Fr(-7)]
def peval(pc, x):
    return poly_eval(pc, x)
for w in range(4, 61):
    cf = coeffs(w, 4)
    rho = cf['rho']
    check(cf['R'] * rho ** 3 == peval(P4, rho), f"G4 P4 identity w={w}")
    cf5 = coeffs(w, 5)
    check(cf5['R'] * rho ** 3 == peval(P5, rho), f"G4 P5 identity w={w}")
    n += 2
# derivative chain endpoint values (exact signs)
d1 = poly_deriv(P4); d2 = poly_deriv(d1); d3 = poly_deriv(d2); d4 = poly_deriv(d3)
check(peval(d1, Fr(2, 3)) > 0, "G4 P4'(2/3)>0")
check(peval(d1, Fr(1)) > 0, "G4 P4'(1)>0")
check(peval(d3, Fr(2, 3)) < 0, "G4 P4'''(2/3)<0")
check(peval(d4, Fr(2, 3)) < 0 and peval(poly_deriv(d4), Fr(2, 3)) < 0, "G4 P4''''<0 on [2/3,1)")
check(peval(P4, Fr(1)) == -1, "G4 P4(1)=-1")
check(peval(P4, Fr(2, 3)) < 0, "G4 P4(2/3)<0")
n += 6
e1 = poly_deriv(P5); e2 = poly_deriv(e1); e3 = poly_deriv(e2); e4 = poly_deriv(e3)
e5 = poly_deriv(e4); e6 = poly_deriv(e5)
check(peval(e1, Fr(2, 3)) < 0, "G4 P5'(2/3)<0")
check(peval(e1, Fr(1)) < 0, "G4 P5'(1)<0")
check(peval(e3, Fr(2, 3)) < 0, "G4 P5'''(2/3)<0")
check(peval(e4, Fr(2, 3)) < 0, "G4 P5''''(2/3)<0")
check(peval(e5, Fr(2, 3)) < 0 and peval(e6, Fr(0)) == -5040, "G4 P5'''''<0 on [2/3,1)")
check(peval(P5, Fr(2, 3)) < 0, "G4 P5(2/3)<0")
n += 6
# Sturm independent: P4 has exactly 1 root in (2/3,1] (at rho=1); P5 has 0 roots in (2/3,1]
check(roots_in(P4, Fr(2, 3), Fr(1)) == 0, "G4 sturm P4 roots(2/3,1]=0")
check(roots_in(P5, Fr(2, 3), Fr(1)) == 0, "G4 sturm P5 roots(2/3,1]=0")
n += 2
# sturm unit test
ut = [Fr(6), Fr(-5), Fr(1)]  # (x-2)(x-3)
check(roots_in(ut, Fr(0), Fr(5)) == 2 and roots_in(ut, Fr(0), Fr(2)) == 1
      and roots_in(ut, Fr(2), Fr(3)) == 1 and roots_in(ut, Fr(5, 2), Fr(4)) == 1 and roots_in(ut, Fr(10, 3), Fr(4)) == 0
      and roots_in(ut, Fr(0), Fr(5, 2)) == 1, "G4 sturm unit test")
n += 1
# direct R<0 sweep for j=4,5
for w in range(4, 2001):
    check(coeffs(w, 4)['R'] < 0, f"G4 R(w,4)<0 w={w}")
    check(coeffs(w, 5)['R'] < 0, f"G4 R(w,5)<0 w={w}")
    n += 2
# (c) finite combos
for j in (6,):
    for w in (4, 5, 6, 7):
        check(coeffs(w, j)['R'] < 0, f"G4 R finite w={w} j={j}")
        n += 1
for j in (7, 8):
    for w in (4, 5):
        check(coeffs(w, j)['R'] < 0, f"G4 R finite w={w} j={j}")
        n += 1
# (d) j>=9, w=4: sigma1 identity and R<0
for j in range(9, 400):
    check(coeffs(4, j)['sig1'] == -Fr((j - 3) * (j - 4), 12), f"G4 sig1 identity j={j}")
    check(coeffs(4, j)['R'] < 0, f"G4 R(4,j)<0 j={j}")
    n += 2
# structural: 3+sigma1 < 0 iff j>=10
for j in range(9, 60):
    v = 3 - Fr((j - 3) * (j - 4), 12)
    check((v < 0) == (j >= 10), f"G4 3+sig1 sign j={j}")
    n += 1
report['G4_theorem_RN'] = n

# G5: T3 faithfulness (E1 implementation vs actual residual)
n = 0
for (w, j, t0) in [(8, 6, 36), (6, 7, 42), (7, 7, 42), (5, 9, 54), (4, 12, 72), (5, 6, 36)]:
    cf = coeffs(w, j)
    E = E1(w, j, t0)
    worst = Fr(0)
    for t in list(range(t0, t0 + 25)) + [2 * t0, 5 * t0]:
        e2 = g(j, t, w) - cf['A'] * t - cf['R'] - Fr(cf['c'], t)
        worst = max(worst, abs(e2) * t)
    check(worst <= E, f"G5 T3 w={w} j={j} t0={t0} worst={float(worst):.4f} E={float(E):.4f}")
    n += 1
report['G5_T3_faithfulness'] = n

# G6: Theorem NFW
n = 0
NFW_CASES = [(6, 8), (7, 6), (7, 7), (9, 5)]
for (j, w) in NFW_CASES:
    cf = coeffs(w, j)
    check(cf['A'] < 0, f"G6 A<0 ({j},{w})")
    check(cf['R'] < 0, f"G6 R<0 ({j},{w})")
    t0 = 6 * j
    # exact check on [j, t0]
    mx = max(g(j, t, w) for t in range(j, t0 + 1))
    check(mx < 0, f"G6 exact window ({j},{w}) max={float(mx):.4f}")
    # tail: for t>=t0, g <= A*t+R+(c+E1)/t <= A*t0+R+max(c+E1,0)/t0
    E = E1(w, j, t0)
    bound = cf['A'] * t0 + cf['R'] + max(cf['c'] + E, Fr(0)) / t0
    check(bound < 0, f"G6 tail bound ({j},{w}) t0={t0} bound={float(bound):.4f}")
    # direct corroboration sweep
    mx2 = max(g(j, t, w) for t in range(t0 + 1, min(4 * t0, 1200)))
    check(mx2 < 0, f"G6 corrobor ({j},{w}) max={float(mx2):.4f}")
    n += 5
# C10b application: w0row(6,t)=9 for all t>=6
def w0row6(t):
    # Num6/(6kappa) = (7t-32)/(t-5); w0 = floor(1 + (t-2)(7t-32)/((t-5)t)) + 2
    X = Fr((t - 2) * (7 * t - 32), (t - 5) * t)
    val = Fr(1) + X
    # floor for positive fraction
    fl = (val.numerator) // (val.denominator)
    return fl + 2
for t in range(6, 2001):
    check(w0row6(t) == 9, f"G6 w0row6 t={t}")
    n += 1
# polynomial identities: (t-2)(7t-32) - 7(t^2-5t) = 64-11t ; -6(t^2-5t) leaves (t-8)^2
lhs1 = [(t - 2) * (7 * t - 32) - 7 * (t * t - 5 * t) for t in range(0, 12)]
rhs1 = [64 - 11 * t for t in range(0, 12)]
check(lhs1 == rhs1, "G6 poly identity X-7")
lhs2 = [(t - 2) * (7 * t - 32) - 6 * (t * t - 5 * t) for t in range(0, 12)]
rhs2 = [(t - 8) ** 2 for t in range(0, 12)]
check(lhs2 == rhs2, "G6 poly identity X-6")
n += 2
# C10b regression: g6(t,w) < -7 for w>=9
for w in range(9, 15):
    for t in range(6, 90):
        check(g(6, t, w) < -7, f"G6 C10b regression w={w} t={t}")
        n += 1
# non-wedge grid corroboration
for w in range(4, 26):
    for j in range(4, 31):
        if not in_wedge(w, j):
            hi = min(j + 40, 120)
            mx3 = max(g(j, t, w) for t in range(j, hi + 1))
            check(mx3 < 0, f"G6 nonwedge grid w={w} j={j} max={float(mx3):.4f}")
            n += 1
report['G6_theorem_NFW'] = n

# G7: tau certificates (finite complete verification)
n = 0
CERTS = {
    (4, 4): 5, (5, 4): 12, (6, 4): 20, (6, 5): 43, (6, 6): 104, (6, 7): 393,
    (7, 4): 30, (7, 5): 117, (8, 4): 42, (8, 5): 876,
    (9, 4): 54, (10, 4): 67, (11, 4): 79, (12, 4): 91, (13, 4): 103, (14, 4): 113,
    (15, 4): 124, (16, 4): 134, (17, 4): 144, (18, 4): 153, (19, 4): 163, (20, 4): 172,
}
for (j, w), tv in sorted(CERTS.items()):
    ok_below = all(D(j, t, w) < 0 for t in range(j, tv))
    ok_at = D(j, tv, w) >= 0
    check(ok_below, f"G7 cert below ({j},{w})")
    check(ok_at, f"G7 cert at ({j},{w}) tau={tv}")
    n += 2
# regressions: tau4(w)=w+1 (K8185 T4A), tau5(w)=w^2-3w+8+[w>=8] (K8188 N5), tau_j(4)=9j-8 j>=19 (K8198 T5)
for w in range(4, 31):
    tv = w + 1
    check(all(D(4, t, w) < 0 for t in range(4, tv)) and D(4, tv, w) >= 0, f"G7 tau4 w={w}")
    tv5 = w * w - 3 * w + 8 + (1 if w >= 8 else 0)
    check(all(D(5, t, w) < 0 for t in range(5, tv5)) and D(5, tv5, w) >= 0, f"G7 tau5 w={w}")
    n += 2
for j in range(19, 31):
    tv = 9 * j - 8
    check(all(D(j, t, 4) < 0 for t in range(j, tv)) and D(j, tv, 4) >= 0, f"G7 tauj4 j={j}")
    n += 1
report['G7_tau_certificates'] = n

# G8: complete wedge tau table (search cap 1000)
n = 0
def tau_search(j, w, cap):
    for t in range(j, cap + 1):
        if D(j, t, w) >= 0:
            return t
    return None
expected = {}
for w in range(4, 27):
    for j in range(4, 26):
        if in_wedge(w, j):
            if j == 4:
                expected[(j, w)] = w + 1
            elif j == 5:
                expected[(j, w)] = w * w - 3 * w + 8 + (1 if w >= 8 else 0)
            elif w == 4:
                expected[(j, w)] = CERTS.get((j, 4), 9 * j - 8)
            else:
                expected[(j, w)] = CERTS[(j, w)]
for (j, w), tv in sorted(expected.items()):
    found = tau_search(j, w, max(tv + 5, 100))
    check(found == tv, f"G8 wedge table ({j},{w}) found={found} expected={tv}")
    n += 1
# non-wedge: no tau up to cap (corroboration of NFW)
for w in range(4, 27):
    for j in range(4, 26):
        if not in_wedge(w, j):
            check(tau_search(j, w, 120) is None, f"G8 nonwedge no tau ({j},{w})")
            n += 1
report['G8_complete_tau_table'] = n

out = {
    'kit': 'caps-wedge-dichotomy-20261230',
    'item': 'K8199',
    'all_pass': len(FAILS) == 0,
    'total_checks': NCHECK[0],
    'total_failures': len(FAILS),
    'gates': report,
    'failures': FAILS[:50],
}
with open('output/output_wedge_dichotomy.json', 'w') as f:
    json.dump(out, f, indent=1, sort_keys=True)
    f.write('\n')
print(json.dumps(out, indent=1, sort_keys=True))
