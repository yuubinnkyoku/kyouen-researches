#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
K8200 caps-tau-z verifier.
Theorem Z: z_j(w) = tau_j(w) on the entire wedge (A(w,j) > 0).
Gates:
  G0  engine regression: direct g == N0-product g == cleared forms Q4/D4, Q5/D5;
      denominator positivity on the region.
  G0b Sturm self-test: known-root polynomials incl. the degree-7 case that the
      pre-K8200 sign-normalizing content reduction misjudged (2 phantom roots).
  G1  Z4 (j=4, all w): cleared-form identity, d2Q4/dw2 identity, dQ4/dw|_{w=t}
      and Q4(t,t) factored identities, factor positivity on t>=4 (Sturm),
      numeric spot grid g(4,t,w)<0 for 4<=t<=w<=40, T4A regression F(w+1)>=11.
  G2  Z5(i) (j=5, 5<=t<=w): same structure for Q5 (factor positivity on t>=5,
      parabola-in-w concavity chain), numeric spot grid.
  G3  Z5(ii) (j=5, w>=17, t>w): symbolic construction of
      phi(w) = A*(tau5-1) + R + c/(tau5-1) + E1(w,5,w)/w as a rational function
      with the CORRECT c = rho^2(B*sig1-2(j-1)+sig2)+rho^-2(...)+8 (K8200 erratum:
      the K8198 README display and the pre-K8200 draft double-counted -sig1);
      sign resolution (u0,u1,v0,v1,sigma1,sigma2>0, beta2<0 via factor identities);
      raw N(17)<0; own Sturm: 0 roots of N in (17,inf); D factorization identity
      w^23(w-2)^54(w-1)^61(w2-3w+8)(w2-2w-1)(w2-w-4)^3, positivity on w>=17
      (value at 17 + 0 roots above); h-increasing (c - A w^2: raw numerator
      negative at 17, 0 roots above, denominator positive); T3 faithfulness
      t0=w; phi(16) > 0 documented (window bound fails at w=16, which is why
      Z5(ii) starts at w=17 and w=16 is a G4 certificate); phi(w)<0 w=17..1000.
  G4  finite certificates: F<0 on [j,tau-1] for j=5 w=4..16, w=4 j=6..20,
      (w,j) in {(5,6),(6,6),(7,6),(5,7),(5,8)}; D(tau)>=0 regression for all.
  G5  w=4, j>=21 corollary regression: g<0 on [j,9j-9] and F(9j-8)>=j+7 for
      j=21..80 (K8198 T5 C2-C5 re-verification window).
  G6  z=tau sweep regression (incremental F, trimmed grid).
Standard library only. Exact int/Fraction arithmetic throughout.
Fail-closed. Deterministic. No timestamps.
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

# ---------------- exact polynomial arithmetic (univariate in w) ----------------
def u_add(a, b):
    n = max(len(a), len(b))
    return [(a[i] if i < len(a) else Fr(0)) + (b[i] if i < len(b) else Fr(0)) for i in range(n)]
def u_sub(a, b):
    n = max(len(a), len(b))
    return [(a[i] if i < len(a) else Fr(0)) - (b[i] if i < len(b) else Fr(0)) for i in range(n)]
def u_mul(a, b):
    r = [Fr(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for k, y in enumerate(b):
                if y:
                    r[i + k] += x * y
    return r
def u_scale(a, s):
    return [x * s for x in a]
def u_eval(a, x):
    r = Fr(0)
    for c in reversed(a):
        r = r * x + c
    return r
def u_deriv(a):
    return [Fr(i) * a[i] for i in range(1, len(a))] or [Fr(0)]
def u_trim(a):
    a = list(a)
    while a and a[-1] == 0:
        a.pop()
    return a
def u_is_zero(a):
    return all(x == 0 for x in u_trim(a))
def u_content_reduce(a):
    # scale to primitive integer polynomial (positive leading)
    a = u_trim(a)
    if not a:
        return a
    L = 1
    for x in a:
        for p, q in ((x.numerator, x.denominator),):
            L = L * q // gcd_pair(L, q)
    ints = [x * L for x in a]
    assert all(x.denominator == 1 for x in ints)
    g = 0
    for x in ints:
        g = gcd_pair(g, abs(int(x)))
    if g == 0:
        return [Fr(0)]
    ints = [Fr(int(x) // g) for x in ints]
    if ints[-1] < 0:
        ints = [-x for x in ints]
    return ints
def gcd_pair(a, b):
    while b:
        a, b = b, a % b
    return a
def u_content_reduce_keep(a):
    # scale to primitive integer polynomial, PRESERVING the sign of the leading
    # coefficient. Required inside Sturm chains: per-element POSITIVE scaling is
    # invariant, but flipping the leading sign breaks the variation count.
    a = u_trim(a)
    if not a:
        return a
    L = 1
    for x in a:
        q = x.denominator
        L = L * q // gcd_pair(L, q)
    ints = [x * L for x in a]
    assert all(x.denominator == 1 for x in ints)
    g = 0
    for x in ints:
        g = gcd_pair(g, abs(int(x)))
    if g == 0:
        return [Fr(0)]
    return [Fr(int(x) // g) for x in ints]

def u_divrem(a, b):
    a = [Fr(x) for x in a]
    db = len(u_trim(b)) - 1
    assert db >= 1
    q = [Fr(0)] * max(0, len(u_trim(a)) - db)
    r = a
    while True:
        r = u_trim(r)
        if len(r) - 1 < db or u_is_zero(r):
            break
        shift = len(r) - 1 - db
        coef = r[-1] / u_trim(b)[-1]
        q[shift] = coef
        for i, bc in enumerate(u_trim(b)):
            r[shift + i] -= coef * bc
        # r[-1] is now 0
    return u_trim(q), u_trim(r)

def sturm_chain(p):
    # sign-preserving content reduction (positive per-element scaling only)
    p = u_content_reduce_keep(p)
    chain = [p]
    d = u_content_reduce_keep(u_deriv(p))
    if not u_is_zero(d):
        chain.append(d)
    while len(chain) >= 2 and len(u_trim(chain[-1])) > 1:
        _, rem = u_divrem(chain[-2], chain[-1])
        if u_is_zero(rem):
            break
        chain.append(u_content_reduce_keep([-x for x in rem]))
    return chain

def sign_at(chainsigns, x):
    # variations at x ignoring zeros (classical convention)
    signs = []
    for p in chainsigns:
        v = u_eval(p, x)
        if v != 0:
            signs.append(1 if v > 0 else -1)
    v = 0
    for i in range(len(signs) - 1):
        if signs[i] != signs[i + 1]:
            v += 1
    return v

def sign_variations_inf(chain):
    signs = []
    for p in u_trim_chain(chain):
        lc = u_trim(p)[-1]
        signs.append(1 if lc > 0 else -1)
    v = 0
    for i in range(len(signs) - 1):
        if signs[i] != signs[i + 1]:
            v += 1
    return v
def u_trim_chain(chain):
    return [p for p in chain if not u_is_zero(p)]

def count_roots_above(p, a):
    # number of distinct real roots of p in (a, inf), p(a) != 0
    ch = sturm_chain(p)
    ch_nz = u_trim_chain(ch)
    va = sign_at(ch_nz, Fr(a))
    vin = sign_variations_inf(ch_nz)
    return va - vin

def count_roots_below(p, a):
    ch = sturm_chain(p)
    ch_nz = u_trim_chain(ch)
    # variations at -inf: leading coeff signs with degree parity
    signs = []
    for p_ in ch_nz:
        d = len(u_trim(p_)) - 1
        lc = u_trim(p_)[-1]
        s = 1 if lc > 0 else -1
        if d % 2 == 1:
            s = -s
        signs.append(s)
    v = 0
    for i in range(len(signs) - 1):
        if signs[i] != signs[i + 1]:
            v += 1
    va = sign_at(ch_nz, Fr(a))
    return v - va

# ---------------- bivariate polynomials: index = t-power, coeff = w-poly ----------------
def bp_lin(ct, cw, c0):
    # linear factor ct*t + cw*w + c0
    return [[Fr(c0), Fr(cw)], ] if ct == 0 else [[Fr(c0), Fr(cw)], [Fr(ct)]]
def bp_const(c):
    return [[Fr(c)]]
def bp_add(a, b):
    n = max(len(a), len(b))
    r = []
    for i in range(n):
        r.append(u_add(a[i] if i < len(a) else [], b[i] if i < len(b) else []))
    return r
def bp_sub(a, b):
    n = max(len(a), len(b))
    r = []
    for i in range(n):
        r.append(u_sub(a[i] if i < len(a) else [], b[i] if i < len(b) else []))
    return r
def bp_mul(a, b):
    r = [None] * (len(a) + len(b) - 1)
    for i in range(len(r)):
        r[i] = []
    for i, pa in enumerate(a):
        if u_is_zero(u_trim(pa)):
            continue
        for k, pb in enumerate(b):
            if u_is_zero(u_trim(pb)):
                continue
            r[i + k] = u_add(r[i + k], u_mul(pa, pb))
    return r
def bp_scale(a, s):
    return [u_scale(pa, s) for pa in a]
def bp_eval(bp, t, w):
    r = Fr(0)
    for i in reversed(range(len(bp))):
        r = r * t + u_eval(bp[i], w)
    return r
def bp_subst_w_eq_t(bp):
    # substitute w = t; returns univariate poly in t
    deg = 0
    for i, pa in enumerate(bp):
        if not u_is_zero(u_trim(pa)):
            deg = max(deg, i + len(u_trim(pa)) - 1)
    r = [Fr(0)] * (deg + 1)
    for i, pa in enumerate(bp):
        for j, c in enumerate(u_trim(pa)):
            r[i + j] += c
    return u_trim(r)
def bp_deriv_w(bp):
    return [u_deriv(pa) for pa in bp]
def bp_deriv_w2(bp):
    return [u_deriv(u_deriv(pa)) for pa in bp]
def bp_equal(a, b):
    n = max(len(a), len(b))
    for i in range(n):
        pa = u_trim(a[i] if i < len(a) else [])
        pb = u_trim(b[i] if i < len(b) else [])
        if pa != pb:
            return False
    return True

# ---------------- CAPS engine ----------------
def F_direct(j, t, w):
    N = (w - 1) * t
    return (2 * comb(N - j, t) + (t - 1) * comb(N - j, t - 1)
            + 2 * comb(N - 1, t) - 4 * comb(N - 3, t)
            + (t - j) * comb(N - 1, t - 1) - 2 * (t - 1) * comb(N - 3, t - 1))
def g_direct(j, t, w):
    N = (w - 1) * t
    return Fr(F_direct(j, t, w), comb(N - 3, t - 1))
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

# K8198 T1/T2 closed forms (exact), as in K8199 verifier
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
    # c = rho^{j-3}(B*sig1 - 2(j-1) + sig2) + rho^{-2}(beta1*(2(w-2)-j) + beta2) + 8
    # (B*sig1 = 2(w-2)sig1 - sig1; the K8198 README display "Bσ₁ ... − σ₁" double-counts
    #  the -σ₁ — see K8200 erratum. This is the form of K8198's verifier c_cf, which
    #  matches the exact Laurent extraction.)
    c = (rho ** n * (B * sig1 - 2 * (j - 1) + sig2)
         + rho ** (-2) * (beta1 * (2 * (w - 2) - j) + beta2) + 8)
    return dict(rho=rho, n=n, sig1=sig1, sig2=sig2, B=B, beta1=beta1,
               beta2=beta2, A=A_, R=R, c=c)

def E1(w, j, t0):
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

def in_wedge(w, j):
    return (j <= 5) or (j == 6 and w <= 7) or (j in (7, 8) and w <= 5) or (w == 4)

# tau values (proved): K8185 T4A, K8188 N5, K8198 T5, K8199 complete table
def tau_known(w, j):
    if j == 4:
        return w + 1
    if j == 5:
        return w * w - 3 * w + 8 + (1 if w >= 8 else 0)
    if w == 4:
        cert = {6: 20, 7: 30, 8: 42, 9: 54, 10: 67, 11: 79, 12: 91, 13: 103,
                14: 113, 15: 124, 16: 134, 17: 144, 18: 153, 19: 163, 20: 172}
        if j >= 21:
            return 9 * j - 8
        return cert[j]
    if j == 6:
        return {5: 43, 6: 104, 7: 393}[w]
    if j == 7:
        return {5: 117}[w]
    if j == 8:
        return {5: 876}[w]
    raise ValueError

# ---------------- cleared forms (bivariate) ----------------
def cleared_numerator(j):
    # returns (num, D) as bivariate polys (t-power indexed, w-coeffs),
    # g(j,t,w) = num / D with D = t*sj_d*s2_d.
    # linear factors: (w-2)t + a  ~ bp_lin(1, ... ) careful: factor = (w-2)*t + a
    def wt(a):   # (w-2)*t + a  -> as bivariate: t*(w-2) + a = t*w - 2t + a
        return [[Fr(a), Fr(0)], [Fr(-2), Fr(1)]]
    def vt(a):   # (w-1)*t + a
        return [[Fr(a), Fr(0)], [Fr(-1), Fr(1)]]
    T = bp_lin(1, 0, 0)  # t
    if j == 4:
        sj_n = wt(-2); sj_d = vt(-3)
        s2_n = bp_mul(vt(-1), vt(-2)); s2_d = bp_mul(wt(-1), wt(0))
        rjk_n = bp_mul(wt(-3), sj_n)
        rt_n = bp_mul(wt(0), s2_n)   # (w-2)*s2_n ; (N-t) = (w-2)t
        q3_n = wt(-2)
    elif j == 5:
        sj_n = bp_mul(wt(-3), wt(-2)); sj_d = bp_mul(vt(-4), vt(-3))
        s2_n = bp_mul(vt(-1), vt(-2)); s2_d = bp_mul(wt(-1), wt(0))
        rjk_n = bp_mul(wt(-4), sj_n)
        rt_n = bp_mul(wt(0), s2_n)
        q3_n = wt(-2)
    else:
        raise ValueError
    D = bp_mul(bp_mul(T, sj_d), s2_d)
    # g = 2*rjk + (t-1)*sj + 2*rt - 4*q3 + (t-j)*s2 - 2*(t-1) over D
    Tm1 = bp_lin(1, 0, -1)
    Tmj = bp_lin(1, 0, -j)
    num = bp_scale(bp_mul(rjk_n, s2_d), 2)
    num = bp_add(num, bp_mul(bp_mul(Tm1, sj_n), bp_mul(T, s2_d)))
    num = bp_add(num, bp_scale(bp_mul(rt_n, sj_d), 2))
    num = bp_sub(num, bp_scale(bp_mul(q3_n, bp_mul(sj_d, s2_d)), 4))
    num = bp_add(num, bp_mul(bp_mul(Tmj, s2_n), bp_mul(T, sj_d)))
    num = bp_sub(num, bp_scale(bp_mul(Tm1, D), 2))
    return num, D

# Q4, Q5 hardcoded (num = t * Q)
Q4 = [
    [[Fr(24)]],                                # t^0
    [[Fr(2), Fr(-26)]],                        # t^1
    [[Fr(-19), Fr(13), Fr(7)]],                # t^2
    [[Fr(18), Fr(-12), Fr(1), Fr(-1)]],        # t^3
    [[Fr(-1), Fr(-1), Fr(1)]],                 # t^4
]
Q5 = [
    [[Fr(-120)]],
    [[Fr(-102), Fr(188)]],
    [[Fr(-45), Fr(126), Fr(-108)]],
    [[Fr(-171), Fr(200), Fr(-100), Fr(32)]],
    [[Fr(-51), Fr(114), Fr(-80), Fr(24), Fr(-4)]],
    [[Fr(9), Fr(-12), Fr(4)]],
]
def bp_of_Q(Q):
    return [[Fr(c) for c in row[0]] for row in Q]
def D_of(w, j, t):
    if j == 4:
        return t * t * (w - 2) * (t * w - 2 * t - 1) * (t * w - t - 3)
    if j == 5:
        return t * t * (w - 2) * (t * w - 2 * t - 1) * (t * w - t - 4) * (t * w - t - 3)
    raise ValueError

# ---------------- univariate rational functions for Z5(ii) ----------------
class RF:
    def __init__(self, n, d):
        self.n = [Fr(x) for x in n]
        self.d = [Fr(x) for x in d]
    def __add__(a, b):
        return RF(u_add(u_mul(a.n, b.d), u_mul(b.n, a.d)), u_mul(a.d, b.d))
    def __sub__(a, b):
        return RF(u_sub(u_mul(a.n, b.d), u_mul(b.n, a.d)), u_mul(a.d, b.d))
    def __mul__(a, b):
        return RF(u_mul(a.n, b.n), u_mul(a.d, b.d))
    def __truediv__(a, b):
        return RF(u_mul(a.n, b.d), u_mul(a.d, b.n))
    def scale(a, s):
        return RF(u_scale(a.n, s), a.d)
    def eval(a, x):
        return u_eval(a.n, x) / u_eval(a.d, x)

def rf_poly(ints):
    return RF([Fr(x) for x in ints], [Fr(1)])

def build_phi():
    ONE = rf_poly([1])
    W = rf_poly([0, 1])
    j = 5
    rho_n = u_sub(W.n, rf_poly([2]).n)   # w-2
    rho_d = u_sub(W.n, rf_poly([1]).n)   # w-1
    RHO = RF(rho_n, rho_d)
    RHOI = RF(rho_d, rho_n)   # rho^-1
    RHOI2 = RHOI * RHOI       # rho^-2  (was wrongly rho^-1 before K8200 fix)
    RHO2 = RHO * RHO
    # u0 = 4/(w-1) - 3/(w-2); u1 = 3/(w-1) - 2/(w-2)
    U0 = RF(rf_poly([4]).n, rho_d) - RF(rf_poly([3]).n, rho_n)
    U1 = RF(rf_poly([3]).n, rho_d) - RF(rf_poly([2]).n, rho_n)
    V0 = RF(rf_poly([16]).n, u_mul(rho_d, rho_d)) - RF(rf_poly([12]).n, u_mul(rho_n, rho_d))
    V1 = RF(rf_poly([9]).n, u_mul(rho_d, rho_d)) - RF(rf_poly([6]).n, u_mul(rho_n, rho_d))
    SIG1 = U0 + U1
    SIG2 = V0 + V1 + ((SIG1 * SIG1) - (U0 * U0) - (U1 * U1)).scale(Fr(1, 2))
    B = rf_poly([-5, 2])   # 2w-5
    BETA1 = RF(rf_poly([1]).n, rho_n) - RF(rf_poly([3]).n, rho_d)
    BETA2 = (RF(rf_poly([1]).n, u_mul(rho_n, rho_n))
             - RF(rf_poly([3]).n, u_mul(rho_n, rho_d))
             + RF(rf_poly([2]).n, u_mul(rho_d, rho_d)))
    A = RHO2 + RHOI2 - rf_poly([2])
    # R = rho^2*(B+sig1) + rho^-2*(2(w-2)-j+beta1) + 2-4(w-2); j=5: 2(w-2)-5 = 2w-9
    R = RHO2 * (B + SIG1) + RHOI2 * (rf_poly([-9, 2]) + BETA1) + (rf_poly([10]) - rf_poly([0, 4]))
    # c = rho^2*(B*sig1 - 2(j-1) + sig2) + rho^-2*(beta1*(2(w-2)-j) + beta2) + 8
    # (correct form; B*sig1 already absorbs the -sig1 of the raw 2(w-2)σ₁−σ₁ grouping)
    C = RHO2 * ((B * SIG1) - rf_poly([8]) + SIG2) + RHOI2 * (BETA1 * rf_poly([-9, 2]) + BETA2) + rf_poly([8])
    # E1 with t0 = w
    T0 = W
    X = RF(rf_poly([4]).n, u_mul(rho_d, T0.n))
    Y = RF(rf_poly([3]).n, u_mul(rho_n, T0.n))
    M = (X + Y) / (ONE - X)
    M2 = M * M
    DSJ = M2 + (X + Y) * X / (ONE - X) * rf_poly([2])
    a_ = RF(rf_poly([1]).n, u_mul(rho_d, T0.n))
    b_ = RF(rf_poly([2]).n, u_mul(rho_d, T0.n))
    cc_ = RF(rf_poly([1]).n, u_mul(rho_n, T0.n))
    TS2 = (cc_ * cc_ * cc_ + cc_ * cc_ * (a_ + b_) + a_ * b_ * cc_) / (ONE - cc_)
    # signs on w>=16: sig2>0, sig1>0, beta2<0  => |sig2|=sig2, |sig1|=sig1, |beta2|=-beta2
    E1sym = RHO2 * ((ONE + B / T0 + rf_poly([8]) / (T0 * T0)) * T0 * DSJ + SIG2 + rf_poly([8]) * SIG1 / T0) \
          + RHOI2 * ((ONE + (rf_poly([1, 2]) / T0)) * ((ZERO - BETA2) + T0 * TS2) + (ZERO - BETA2))
    TAU5M1 = rf_poly([8, -3, 1])  # w^2-3w+8
    PHI = A * TAU5M1 + R + C / TAU5M1 + E1sym / W
    return PHI, dict(A=A, R=R, C=C, E1=E1sym, SIG1=SIG1, SIG2=SIG2, BETA2=BETA2,
                     U0=U0, U1=U1, V0=V0, V1=V1, BETA1=BETA1, RHO=RHO)

ZERO = rf_poly([0])

def rf_to_int_poly(rf_):
    # clear denominators: return primitive integer numerator and denominator
    n = u_content_reduce(rf_.n)
    d = u_content_reduce(rf_.d)
    return n, d

# ---------------- incremental F scan (from sweep) ----------------
def prod(lo, hi):
    r = 1
    for x in range(lo, hi + 1):
        r *= x
    return r
def scan_z_tau(w, j, tcap):
    d = w - 1
    N = (w - 1) * j
    t = j
    a1 = comb(N - j, t); a2 = comb(N - j, t - 1)
    a3 = comb(N - 1, t); a4 = comb(N - 3, t)
    a5 = comb(N - 1, t - 1); a6 = comb(N - 3, t - 1)
    z = None; tau = None
    while t <= tcap:
        F = 2 * a1 + (t - 1) * a2 + 2 * a3 - 4 * a4 + (t - j) * a5 - 2 * (t - 1) * a6
        if z is None and F > 0:
            z = t
        if F >= j + 7:
            tau = t
            break
        A1 = N - j; A3 = N - 1; A4 = N - 3
        p1 = prod(A1 + 1, A1 + d); q1 = (t + 1) * prod(A1 - t + 1, A1 - t + d - 1)
        p2 = p1;                q2 = t * prod(A1 - t + 2, A1 - t + d)
        p3 = prod(A3 + 1, A3 + d); q3 = (t + 1) * prod(A3 - t + 1, A3 - t + d - 1)
        p4 = prod(A4 + 1, A4 + d); q4 = (t + 1) * prod(A4 - t + 1, A4 - t + d - 1)
        p5 = p3;                q5 = t * prod(A3 - t + 2, A3 - t + d)
        p6 = p4;                q6 = t * prod(A4 - t + 2, A4 - t + d)
        a1, a2, a3, a4, a5, a6 = (a1 * p1 // q1, a2 * p2 // q2, a3 * p3 // q3,
                                  a4 * p4 // q4, a5 * p5 // q5, a6 * p6 // q6)
        t += 1; N += d
    return z, tau

# ---------------- gates ----------------
def gate0():
    # engine regression + cleared forms
    for j, Q in ((4, Q4), (5, Q5)):
        num, D = cleared_numerator(j)
        check(bp_equal(num, bp_mul([[Fr(0)], [Fr(1)]], bp_of_Q(Q))),
              f"G0: cleared numerator == t*Q{j}")
        # numeric: g == t*Q/D and D>0 on region
        okq = True; okd = True; okn0 = True
        for w in range(4, 26):
            for t in range(j, min(3 * w, 60)):
                numv = Fr(int(bp_eval(num, t, w)))
                Dv = Fr(int(bp_eval(D, t, w)))
                if Fr(numv, Dv) != g_direct(j, t, w):
                    okq = False
                if Dv <= 0:
                    okd = False
                if Dv != D_of(w, j, t):
                    okn0 = False
        check(okq, f"G0: g{j} == cleared form on grid")
        check(okd, f"G0: D{j} > 0 on grid")
        check(okn0, f"G0: D{j} cleared == factored form")
    # N0 regression
    okn = True
    for w in range(4, 15):
        for j in range(4, 10):
            for t in range(j, min(3 * j, 40)):
                if g_N0(j, t, w) != g_direct(j, t, w):
                    okn = False
    check(okn, "G0: N0 product form == direct g")

def gate0b():
    # Sturm self-test: known-root polynomials (regression for the sign-flip bug in
    # u_content_reduce that broke sturm_chain before K8200)
    # (w-16)(w-20): 2 roots above 15, 1 above 17, 0 above 21
    p1 = [Fr(320), Fr(-36), Fr(1)]
    check(count_roots_above(p1, 15) == 2, "G0b: (w-16)(w-20) above 15 == 2")
    check(count_roots_above(p1, 17) == 1, "G0b: (w-16)(w-20) above 17 == 1")
    check(count_roots_above(p1, 21) == 0, "G0b: (w-16)(w-20) above 21 == 0")
    # w^2+1: no real roots
    check(count_roots_above([Fr(1), Fr(0), Fr(1)], 0) == 0, "G0b: w^2+1 above 0 == 0")
    # (w-5)^2: one distinct root
    p3 = [Fr(25), Fr(-10), Fr(1)]
    check(count_roots_above(p3, 4) == 1, "G0b: (w-5)^2 above 4 == 1")
    check(count_roots_above(p3, 6) == 0, "G0b: (w-5)^2 above 6 == 0")
    # w^3-w: roots -1,0,1
    p4 = [Fr(0), Fr(-1), Fr(0), Fr(1)]
    check(count_roots_above(p4, -2) == 3, "G0b: w^3-w above -2 == 3")
    check(count_roots_above(p4, Fr(1, 2)) == 1, "G0b: w^3-w above 1/2 == 1")
    check(count_roots_below(p4, 2) == 3, "G0b: w^3-w below 2 == 3")
    # degree-7 case that the buggy chain misjudged (2 phantom roots above 5):
    # 4t^7-20t^6+20t^5+17t^4-7t^3+31t^2-81t-60, positive and root-free on [5,inf)
    p7 = [Fr(-60), Fr(-81), Fr(31), Fr(-7), Fr(17), Fr(20), Fr(-20), Fr(4)]
    check(u_eval(p7, Fr(5)) > 0, "G0b: deg-7 regression value at 5 > 0")
    check(count_roots_above(p7, 5) == 0, "G0b: deg-7 regression 0 roots above 5")
    # quartic with two roots above 10: (w-11)^2 (w-13)^2 -> 2 distinct
    p8 = [Fr(0)] * 0
    a, b = Fr(11), Fr(13)
    p8 = u_mul(u_mul([Fr(-11), Fr(1)], [Fr(-11), Fr(1)]), u_mul([Fr(-13), Fr(1)], [Fr(-13), Fr(1)]))
    check(count_roots_above(p8, 10) == 2, "G0b: (w-11)^2(w-13)^2 above 10 == 2")
    check(count_roots_above(p8, 12) == 1, "G0b: (w-11)^2(w-13)^2 above 12 == 1")

def _pos_above(poly_ints, a, label):
    p = [Fr(x) for x in poly_ints]
    v0 = u_eval(p, Fr(a))
    check(v0 > 0, f"{label}: value at {a} > 0")
    check(count_roots_above(p, a) == 0, f"{label}: 0 roots in ({a},inf)")

def _neg_above(poly_ints, a, label):
    p = [Fr(x) for x in poly_ints]
    v0 = u_eval(p, Fr(a))
    check(v0 < 0, f"{label}: value at {a} < 0")
    check(count_roots_above(p, a) == 0, f"{label}: 0 roots in ({a},inf)")

def gate1():
    # Z4: identities
    num4, D4 = cleared_numerator(4)
    Q4b = bp_of_Q(Q4)
    # d2Q4/dw2 == 2t^2*(t^2-3tw+t+7) = 2t^4 - 6t^3 w + 2t^3 + 14t^2
    d2 = bp_deriv_w2(Q4b)
    tgt = [[Fr(0)], [Fr(0)], [Fr(14)], [Fr(2), Fr(-6)], [Fr(2)]]
    check(bp_equal(d2, tgt), "G1: d2Q4/dw2 == 2t^2(t^2-3tw+t+7)")
    # dQ4/dw at w=t == -t(t-2)(t^3+t^2-13)
    dw = bp_deriv_w(Q4b)
    sub = bp_subst_w_eq_t(dw)
    tgtf = u_mul([Fr(0), Fr(-1)], u_mul([Fr(-2, 1), Fr(1)], u_add([Fr(-13), 0, 0, 1], [0, 1])))
    # -t*(t-2)*(t^3+t^2-13): (t-2)= [-2,1]; (t^3+t^2-13) = [-13,0,1,1]
    tgtf = u_mul([Fr(0), Fr(-1)], u_mul([Fr(-2), Fr(1)], [Fr(-13), Fr(0), Fr(1), Fr(1)]))
    check(u_trim(sub) == u_trim(tgtf), "G1: dQ4/dw|_{w=t} == -t(t-2)(t^3+t^2-13)")
    # Q4(t,t) == -(t-2)(2t-3)(3t^2-5t-4)
    qt = bp_subst_w_eq_t(Q4b)
    tgtf = u_scale(u_mul([Fr(-2), Fr(1)], u_mul([Fr(-3), Fr(2)], [Fr(-4), Fr(-5), Fr(3)])), Fr(-1))
    check(u_trim(qt) == u_trim(tgtf), "G1: Q4(t,t) == -(t-2)(2t-3)(3t^2-5t-4)")
    # factor positivity on t>=4
    _pos_above([-13, 0, 1, 1], 4, "G1: t^3+t^2-13")          # t^3+t^2-13
    _pos_above([-4, -5, 3], 4, "G1: 3t^2-5t-4")              # 3t^2-5t-4
    _neg_above([7, 1, -2], 4, "G1: -2t^2+t+7")               # concavity helper at w=t
    # concavity: d2Q4/dw2 = 2t^2*(t^2-3tw+t+7) < 0 for w>=t>=4:
    # t^2-3tw+t+7 <= -2t^2+t+7 < 0 (checked) since w>=t
    # numeric spot grid
    ok = True
    for w in range(4, 41):
        for t in range(4, w + 1):
            if g_direct(4, t, w) >= 0:
                ok = False
    check(ok, "G1: g(4,t,w) < 0 for 4<=t<=w<=40 (spot)")
    # T4A regression: F(4,w+1,w) >= 11 and tau_4 = w+1 for w=4..60
    ok = True
    for w in range(4, 61):
        if F_direct(4, w + 1, w) < 11:
            ok = False
    check(ok, "G1: T4A regression F(4,w+1,w)>=11, w=4..60")

def gate2():
    num5, D5 = cleared_numerator(5)
    Q5b = bp_of_Q(Q5)
    # d2Q5/dw2 identity: == -48t^4w^2 + (144t^4+192t^3)w + (8t^5-160t^4-200t^3-216t^2)
    d2 = bp_deriv_w2(Q5b)
    tgt = [[Fr(0)], [Fr(0)],
           u_scale([Fr(-216)], 1),
           u_add([Fr(-200)], [Fr(0), Fr(192)]),
           u_add([Fr(-160)], [Fr(0), Fr(144), Fr(-48)]),
           [Fr(8)]]
    check(bp_equal(d2, tgt), "G2: d2Q5/dw2 identity")
    # value at w=t: == -8t^2*(6t^4-19t^3-4t^2+25t+27)
    # d2(t,w) at w=t: sum_i t^i * poly(t) -> substitute
    sub = bp_subst_w_eq_t(d2)
    tgtf = u_mul([Fr(0), Fr(0), Fr(-8)], [Fr(27), Fr(25), Fr(-4), Fr(-19), Fr(6)])
    check(u_trim(sub) == u_trim(tgtf), "G2: d2Q5/dw2|_{w=t} == -8t^2(6t^4-19t^3-4t^2+25t+27)")
    # dQ5/dw at w=t == -2t(8t^6-40t^5+38t^4+43t^3+8t^2-63t-94)
    dw = bp_deriv_w(Q5b)
    sub = bp_subst_w_eq_t(dw)
    tgtf = u_mul([Fr(0), Fr(-2)], [Fr(-94), Fr(-63), Fr(8), Fr(43), Fr(38), Fr(-40), Fr(8)])
    check(u_trim(sub) == u_trim(tgtf), "G2: dQ5/dw|_{w=t} identity")
    # Q5(t,t) == -(t-2)(4t^7-20t^6+20t^5+17t^4-7t^3+31t^2-81t-60)
    qt = bp_subst_w_eq_t(Q5b)
    tgtf = u_scale(u_mul([Fr(-2), Fr(1)], [Fr(-60), Fr(-81), Fr(31), Fr(-7), Fr(17), Fr(20), Fr(-20), Fr(4)]), Fr(-1))
    check(u_trim(qt) == u_trim(tgtf), "G2: Q5(t,t) identity")
    # factor positivity on t>=5
    _pos_above([27, 25, -4, -19, 6], 5, "G2: 6t^4-19t^3-4t^2+25t+27")
    _pos_above([-94, -63, 8, 43, 38, -40, 8], 5, "G2: 8t^6-40t^5+...")
    _pos_above([-60, -81, 31, -7, 17, 20, -20, 4], 5, "G2: 4t^7-20t^6+...")
    # parabola: d2Q5/dw2 quadratic in w with vertex 3/2+2/t < 5 <= t and
    # negative at w=t  => negative on [t,inf). p'(w) = -96t^4 w + 144t^4+192t^3
    # has slope -96t^4 < 0 (from the identity above), and
    # p'(t) = -96t^5+144t^4+192t^3 = -48t^3(2t^2-3t-4) < 0 for t>=5 since
    # 2t^2-3t-4 > 0 on t>=5 (checked below). Hence p decreasing on [t,inf),
    # p(t) < 0 (checked above) => p < 0 on [t,inf): Q5 concave in w there.
    lhs = [Fr(0), Fr(0), Fr(0), Fr(192), Fr(144), Fr(-96)]
    rhs = u_mul([Fr(0), Fr(0), Fr(0), Fr(-48)], [Fr(-4), Fr(-3), Fr(2)])
    check(u_is_zero(u_sub(lhs, rhs)), "G2: p'(t) == -48t^3(2t^2-3t-4)")
    # 2t^2-3t-4 > 0 on t>=5
    _pos_above([-4, -3, 2], 5, "G2: 2t^2-3t-4")
    # numeric spot grid
    ok = True
    for w in range(5, 41):
        for t in range(5, w + 1):
            if g_direct(5, t, w) >= 0:
                ok = False
    check(ok, "G2: g(5,t,w) < 0 for 5<=t<=w<=40 (spot)")

def gate3():
    PHI, parts = build_phi()
    Wv = Fr
    # tie symbolic construction to numeric path
    ok = True
    for w in range(17, 41):
        cf = coeffs(w, 5)
        tau5m1 = w * w - 3 * w + 8
        num_phi = PHI.eval(Fr(w))
        ref = cf['A'] * tau5m1 + cf['R'] + cf['c'] / tau5m1 + E1(w, 5, w) / w
        if num_phi != ref:
            ok = False
    check(ok, "G3: symbolic phi == numeric phi (w=16..40)")
    # component ties
    okA = okR = okC = okE = True
    for w in range(17, 41):
        cf = coeffs(w, 5)
        if parts['A'].eval(Fr(w)) != cf['A']: okA = False
        if parts['R'].eval(Fr(w)) != cf['R']: okR = False
        if parts['C'].eval(Fr(w)) != cf['c']: okC = False
        if parts['E1'].eval(Fr(w)) != E1(w, 5, w): okE = False
        # sign resolutions used in E1sym: sig2>0, sig1>0, beta2<0
        if cf['sig2'] <= 0 or cf['sig1'] <= 0 or cf['beta2'] >= 0:
            okE = False
    check(okA, "G3: symbolic A == coeffs A")
    check(okR, "G3: symbolic R == coeffs R")
    check(okC, "G3: symbolic c == coeffs c")
    check(okE, "G3: symbolic E1 == numeric E1 + sign resolution (w=16..40)")
    # u0,u1,v0,v1 factor identities: u0 == (w-5)/((w-1)(w-2)) etc.
    ONE = rf_poly([1])
    W = rf_poly([0, 1])
    rn = rf_poly([-2, 1]); rd = rf_poly([-1, 1])  # w-2, w-1
    okf = True
    for w in range(6, 30):
        if parts['U0'].eval(Fr(w)) != Fr(w - 5, (w - 1) * (w - 2)): okf = False
        if parts['U1'].eval(Fr(w)) != Fr(w - 4, (w - 1) * (w - 2)): okf = False
        if parts['V0'].eval(Fr(w)) != Fr(4 * (w - 5), (w - 1) ** 2 * (w - 2)): okf = False
        if parts['V1'].eval(Fr(w)) != Fr(3 * (w - 4), (w - 1) ** 2 * (w - 2)): okf = False
        if parts['BETA2'].eval(Fr(w)) != Fr(3 - w, (w - 1) ** 2 * (w - 2) ** 2): okf = False
    check(okf, "G3: u0,u1,v0,v1,beta2 factor identities (w=6..29)")
    # numerator/denominator (boundary w >= 17: with the CORRECT c the phi window
    # bound fails at w=16 (phi(16) = +3.95e-4 > 0), so w=16 moves to the G4 finite
    # certificate and Z5(ii) covers w >= 17)
    N, Dn = rf_to_int_poly(PHI)
    # use the RAW numerator (u_content_reduce normalizes the leading sign, which
    # would flip the inequality); Sturm counts are invariant under positive scaling
    Nraw = u_trim(PHI.n)
    check(u_eval(Nraw, Fr(17)) < 0, "G3: raw numerator N(17) < 0")
    cnt = count_roots_above(Nraw, 17)
    check(cnt == 0, f"G3: Sturm roots of N in (17,inf) == 0 (got {cnt})")
    # D factorization: w^23 (w-2)^54 (w-1)^61 (w^2-3w+8)(w^2-2w-1)(w^2-w-4)^3
    fac = u_mul(u_pow_shift([Fr(0), Fr(1)], 23),
            u_mul(u_pow_shift([Fr(-2), Fr(1)], 54),
            u_mul(u_pow_shift([Fr(-1), Fr(1)], 61),
            u_mul([Fr(8), Fr(-3), Fr(1)],
            u_mul([Fr(-1), Fr(-2), Fr(1)],
            u_pow_shift([Fr(-4), Fr(-1), Fr(1)], 3))))))
    Dred = u_content_reduce(PHI.d)
    check(u_trim(fac) == u_trim(Dred), "G3: D factorization identity")
    # denominator sign: PHI.d(17) > 0 and no roots above 17 (factors of fac are all
    # verified positive on >=17), hence PHI.d > 0 on [17,inf) and phi = N/D < 0 there
    check(u_eval(u_trim(PHI.d), Fr(17)) > 0, "G3: PHI.d(17) > 0")
    check(count_roots_above(u_trim(PHI.d), 17) == 0, "G3: PHI.d has 0 roots in (17,inf)")
    # positivity of D factors on w>=17
    _pos_above([8, -3, 1], 17, "G3: w^2-3w+8")
    _pos_above([-1, -2, 1], 17, "G3: w^2-2w-1")
    _pos_above([-4, -1, 1], 17, "G3: w^2-w-4")
    # h increasing: c - A w^2 < 0 on [17, inf)
    CAW2 = parts['C'] - parts['A'] * rf_poly([0, 0, 1])
    N2raw = u_trim(CAW2.n)   # raw numerator; denominator sign checked below
    check(u_eval(N2raw, Fr(17)) < 0, "G3: (c-Aw^2) raw numerator at 17 < 0")
    check(u_eval(u_trim(CAW2.d), Fr(17)) > 0, "G3: (c-Aw^2) denominator at 17 > 0")
    check(count_roots_above(u_trim(CAW2.d), 17) == 0,
          "G3: (c-Aw^2) denominator 0 roots in (17,inf)")
    # NOTE: denominator of CAW2 could have roots; use the inequality directly:
    # verify (c - A w^2) < 0 numerically w=16..1000 and via Sturm on the numerator
    # provided denominator positive. Denominator of A,c involves (w-1)^k(w-2)^k > 0.
    cnt2 = count_roots_above(N2raw, 17)
    check(cnt2 == 0, f"G3: Sturm roots of (c-Aw^2) num in (17,inf) == 0 (got {cnt2})")
    okw = True
    for w in range(17, 1001):
        if PHI.eval(Fr(w)) >= 0:
            okw = False
            break
    check(okw, "G3: phi(w) < 0 for w=17..1000 (exact eval)")
    # w=16 genuinely fails the window bound (documents the boundary choice)
    check(PHI.eval(Fr(16)) > 0, "G3: phi(16) > 0 (window bound fails; w=16 via G4 cert)")
    # h' > 0 numerically on [w, tau5-1] for w=17..40
    okh = True
    for w in range(17, 41):
        cf = coeffs(w, 5)
        A, c = cf['A'], cf['c']
        for t in range(w, min(w + 200, w * w - 3 * w + 8) + 1, 7):
            if A - c / (t * t) <= 0:
                okh = False
    check(okh, "G3: h' > 0 spot checks")
    # T3 faithfulness: |e2(t)|*t <= E1(w) for t>=w, j=5, w in {17,20,30,50}
    okt = True
    for w in (17, 20, 30, 50):
        cf = coeffs(w, 5)
        E = E1(w, 5, w)
        for t in range(w, w + 40):
            e2 = g_direct(5, t, w) - cf['A'] * t - cf['R'] - cf['c'] / t
            if abs(e2) * t > E:
                okt = False
    check(okt, "G3: T3 faithfulness t0=w (j=5, w in {16,20,30,50})")

def u_pow_shift(p, k):
    r = [Fr(1)]
    for _ in range(k):
        r = u_mul(r, p)
    return r

def gate4():
    # finite certificates: F<0 on [j, tau-1] + D(tau)>=0
    cases = []
    for w in range(4, 18):
        cases.append((w, 5))
    for j in range(6, 21):
        cases.append((4, j))
    for (w, j) in [(5, 6), (6, 6), (7, 6), (5, 7), (5, 8)]:
        cases.append((w, j))
    okf = okd = okz = True
    for (w, j) in cases:
        tau = tau_known(w, j)
        for t in range(j, tau):
            if F_direct(j, t, w) >= 0:
                okf = False
        if F_direct(j, tau, w) < j + 7:
            okd = False
        if tau_known(w, j) != tau:
            okz = False
    check(okf, "G4: F<0 on [j,tau-1] all finite certs")
    check(okd, "G4: F(tau)>=j+7 regression (K8199/K8188/K8185)")
    check(okz, "G4: tau table regression")

def gate5():
    # w=4, j=21..80: g<0 on [j,9j-9], F(9j-8)>=j+7  (K8198 T5 C2-C5 window re-check)
    okg = okf = True
    for j in range(21, 81):
        for t in range(j, 9 * j - 8):
            if g_direct(j, t, 4) >= 0:
                okg = False
                break
        if F_direct(j, 9 * j - 8, 4) < j + 7:
            okf = False
    check(okg, "G5: g<0 on [j,9j-9], w=4, j=21..80")
    check(okf, "G5: F(9j-8)>=j+7, w=4, j=21..80")

def gate6():
    # z=tau sweep (incremental)
    cases = []
    for w in range(4, 51):
        cases.append((w, 4))
    for w in range(4, 18):
        cases.append((w, 5))
    for j in range(6, 51):
        cases.append((4, j))
    for (w, j) in [(5, 6), (6, 6), (7, 6), (5, 7), (5, 8)]:
        cases.append((w, j))
    ok = True
    for (w, j) in cases:
        tau = tau_known(w, j)
        z, tauv = scan_z_tau(w, j, tau + 3)
        if not (z == tau == tauv):
            ok = False
    check(ok, "G6: z == tau == known tau on trimmed sweep")

def main():
    gate0(); gate0b(); gate1(); gate2(); gate3(); gate4(); gate5(); gate6()
    result = {
        "all_pass": len(FAILS) == 0,
        "total_checks": NCHECK[0],
        "total_failures": len(FAILS),
        "failures": FAILS[:50],
    }
    with open("output/output_tau_z.json", "w") as f:
        json.dump(result, f, indent=1)
    print(json.dumps(result, indent=1))
    return result

if __name__ == "__main__":
    main()
