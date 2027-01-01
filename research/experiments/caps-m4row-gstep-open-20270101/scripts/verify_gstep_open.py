#!/usr/bin/env python3
"""verif_gstep_open.py - Theorem G-STEP-OPEN (2345z fast lane, 2027-01-01).


Conjecture G-STEP of K8365 (g(M+2) > g(M+1), all v >= 2, a >= 6) was proved for
M >= c+1 rows by K8367 (G-STEP-S1). This kit proves the REMAINING OPEN SET
M <= c (i.e. M + r <= v) completely, in three slices:

  (A) Theorem G-STEP-M0  (M = 0, i.e. 6 <= a <= v+1, c in [0, v-5], v >= 5):
      exact closed forms
        s0 = 3*(v!/c!)*(v-c-4)
        s1 = 2*C*Psi/(2v+1),  C = (2v+1)!/(v+c+1)!,
        Psi = 5v^2 - 4cv - 21v - c^2 - 3c + 6
      elementary chain: Psi >= 6v-4 (decreasing in c, endpoint c=v-5),
        C*c!/v! = prod_{k=1}^{n}(1+(v+1)/(c+k)) >= ((2v+1)/v)^n > 2^n,
        (6v-4)/(2v+1) > 2 (v >= 4), 2^(n+1) >= 3(n-4) (n >= 5, induction cert)
        => (C*c!/v!)*Psi > 3*(2v+1)*(n-4) <=> s1 > 2*s0.

  (B) Theorem G-STEP-M1  (M = 1, 1 <= c <= min(v, 2v-4), v >= 3):
      exact closed forms
        s0 = 2*C0*Psi0/(2v+1),  C0 = (2v+1)!/c!,
        Psi0 = 8v^2 - 16v + 8 - c^2 - 2cv - c
        s1 = D*Phi1,  D = (3v+2)!/(v+c+1)!,
        Phi1 = [12v(3v-1)(3v-2) - 2(v+c+1)(v+c)(v+c+2)]/[(3v+2)(3v+1)] - 3(c+1)
      chain (v >= 4): D/C0 = prod_{x=c+1}^{2v+1}(1+(v+1)/x) >= (3/2)^(v+1)
        >= 243/32; Phi1 >= Phi1(v,v) = P(v)/((3v+2)(3v+1)) (decreasing in c),
        P(v) = 65v^3-186v^2-17v-6 > 0 (binomial cert at 4);
        Psi0 <= 8v^2-18v+6 (decreasing in c, endpoint c=1);
        polynomial certificate 243*P(v)*(2v+1) > 192*(8v^2-18v+6)*(3v+2)(3v+1)
        (binomial cert at 4) => s1 > 3*s0.  v = 3 (c in {1,2}): finite check.

  (C) Theorem G-STEP-M2C (M >= 2, M <= c <= v, v >= 2): K8367-style chain
      s_u = P_u*Br_u - 2*t5(u) - t6(u); sufficient condition
        W*(Br1/Br0)*(1 - tau1) > M+2,  W = P1/P0, tau1 = corr1/(P1*Br1).
      - Br1 > Br0 > 0:  M = 2: Br1-Br0 = A(v)*r + B(v), A = 0 all c pos (binomial cert at 2),
        B(v) = 700v^4+68v^3-904v^2-80v-24 > 0 (binomial cert at 2);
        M >= 3: part3 chain of K8367 (w0 = (M-2)v+r >= 2(M-2) >= M-1,
        ratio >= ((M+2)/(M+1))^4 (1-1/w0) > 1 via 4M+5 and 3M^2-21 certs).
      - Br1 > 4*Q3'_1:  M = 2: 320v^3-384v^2+4v-6 > 0 (cert at 2);
        M >= 3: part3_1 > 0 (w1 = w0-1 >= M-2 >= 1).
      - W telescope (K8366, unconditional): W >= f^(v+1),
        f = (N0-3+v)/(c+1+v) >= ((M+2)v+M-2)/(2v+1):
        M = 2: f >= 4v/(2v+1) >= 8/5  => W >= (8/5)^(v+1);
        M >= 3: f >= 2 (cert (M-2)v+M-4 >= 1)  => W >= 2^(v+1).
      - tau1 <= relb(delta1) (K8367 telescope, unconditional, increasing in
        delta = delta1 = 2v-M-r in [v, 2v-2]):
        relb = (d+1)(d+2)(2d+(M+1)(M+2)) / (4(tv1-3)(tv1-2)(tv1-1));
        M = 2: RELB(2,v) <= 8/35 (identity 8/35-RELB = 3(v-2)(31v-4)
          / (35(4v-3)(4v-1)) >= 0, v >= 2);
        M >= 3: RELB <= v^2(4v-4+x^2-x)/(xv-3)^3 <= 1/4 with x = M+2 >= 5,
          via G(x,v) = (xv-3)^3 - 4v^2(4v-4+x^2-x) > 0 (G(5,3)=720, G
          increasing in x and v on x>=5, v>=3).
      - Br1/Br0 >= 3 for M = 2 (ratio monotone in r; v=2 min at r=0:
        451/120 >= 3; v >= 3 min at r=v-2: e2 >= 3 by binomial cert at 3 of
        65v^4+831v^3-1208v^2-300v-72).
      - final: M=2: (8/5)^(v+1)*3*(27/35) >= (512/125)*(81/35) > 4;
        M>=3: 2^(v+1)*(3/4) > v+2 >= M+2 (v >= 3, doubling cert).

Together with K8367 (M >= c+1), this CLOSES conjecture G-STEP completely.

All arithmetic is exact (int / fractions.Fraction). stdlib only. Deterministic.
"""
import sys
from fractions import Fraction
from math import factorial, comb

FAILURES = []
CHECKS = [0]

def check(cond, msg):
    CHECKS[0] += 1
    if not cond:
        FAILURES.append(msg)
        print(f"FAIL: {msg}")
        return False
    return True

def gate(name):
    def deco(fn):
        fn.gate_name = name
        GATES.append(fn)
        return fn
    return deco
GATES = []

def prodr(xs):
    r = 1
    for x in xs:
        r *= x
    return r

def NumL_a(a, t, v):
    """Exact NumL_a row value at (t, v) (K8365 definitions)."""
    N = t * (v + 1)
    tv = t * v
    t1 = prodr(N - j for j in range(4, a)) * prodr(tv - i for i in range(0, 4))
    t2 = (t - 1) * t * prodr(N - j for j in range(4, a)) * prodr(tv - i for i in range(0, 3))
    t3 = tv * prodr(N - j for j in range(1, a))
    t4 = (t - a) * t * prodr(N - j for j in range(1, a))
    t5 = prodr(tv - i for i in range(0, a))
    t6 = (t - 1) * t * prodr(tv - i for i in range(0, a - 1))
    return 4 * t1 + 2 * t2 - 2 * t3 - t4 - 2 * t5 - t6

Num = NumL_a
NumL = NumL_a

def geom(a, u, v):
    M = (a - 1) // (v + 1)
    r = (a - 1) - M * (v + 1)
    t = M + 1 + u
    N = t * (v + 1)
    tv = t * v
    P = prodr(N - j for j in range(4, a))
    R3 = prodr(N - j for j in range(1, 4))
    Q3 = prodr(tv - i for i in range(0, 4))
    Q2 = prodr(tv - i for i in range(0, 3))
    t5 = prodr(tv - i for i in range(0, a))
    t6 = (t - 1) * t * prodr(tv - i for i in range(0, a - 1))
    w = (M - 2) * v + r - u  # TAIL-5TERM bracket factor (K8365 (5))
    part1 = 4 * Q3
    part2 = 2 * (t - 1) * t * Q2
    part3 = t * R3 * w
    Br = part1 + part2 + part3
    return dict(M=M, r=r, t=t, N=N, tv=tv, P=P, R3=R3, Q3=Q3, Q2=Q2,
                t5=t5, t6=t6, w=w, part1=part1, part2=part2, part3=part3, Br=Br)

def binom_cert(coeffs, F, v0, v_hi, name):
    """Newton forward certificate: F(v) = sum_k b_k C(v-v0), k for v in [v0, v_hi],
    b_k = coeffs (computed as Delta^k F(v0)); all b_k >= 0 and b_0 > 0
    => F(v) > 0 for all integer v >= v0."""
    ok = check(all(b >= 0 for b in coeffs), f"{name} coeff-nonneg")
    ok &= check(coeffs[0] > 0, f"{name} b0>0")
    for v in range(v0, v_hi + 1):
        recon = sum(b * comb(v - v0, k) for k, b in enumerate(coeffs))
        ok &= check(recon == F(v), f"{name} recon v={v}")
    return ok

# =====================================================================
# (A) M = 0 slice
# =====================================================================

def psi_m0(v, c):
    return 5 * v * v - 4 * c * v - 21 * v - c * c - 3 * c + 6

@gate("G1-M0-FORMS")
def g1():
    n = 0
    for v in range(5, 46):
        for c in range(0, v - 4):
            a = v - c + 1
            M = (a - 1) // (v + 1)
            r = (a - 1) % (v + 1)
            check(M == 0 and r == v - c and a >= 6, f"m0dom v={v} c={c}")
            s0 = Num(a, 1, v)
            s1 = Num(a, 2, v)
            f0 = 3 * Fraction(factorial(v), factorial(c)) * (v - c - 4)
            C = Fraction(factorial(2 * v + 1), factorial(v + c + 1))
            f1 = 2 * C * psi_m0(v, c) / (2 * v + 1)
            check(s0 == f0, f"m0s0 v={v} c={c}")
            check(s1 == f1, f"m0s1 v={v} c={c}")
            check(s0 > 0 and s1 > 2 * s0, f"m0ineq v={v} c={c}")
            n += 3
    # large spots
    for (v, c) in [(60, 0), (60, 55), (80, 3), (100, 95), (120, 114)]:
        a = v - c + 1
        s0 = Num(a, 1, v)
        s1 = Num(a, 2, v)
        f0 = 3 * Fraction(factorial(v), factorial(c)) * (v - c - 4)
        C = Fraction(factorial(2 * v + 1), factorial(v + c + 1))
        f1 = 2 * C * psi_m0(v, c) / (2 * v + 1)
        check(s0 == f0 and s1 == f1, f"m0spot v={v} c={c}")
        n += 1
    return n

@gate("G2-M0-CHAIN")
def g2():
    n = 0
    # Psi decreasing in c: Psi(v,c)-Psi(v,c+1) = 2c+4v+4
    for v in range(5, 60):
        check(psi_m0(v, v - 5) == 6 * v - 4, f"m0psi-end v={v}")
        n += 1
    for v in range(5, 30):
        for c in range(0, v - 5):
            check(psi_m0(v, c) - psi_m0(v, c + 1) == 2 * c + 4 * v + 4,
                  f"m0psi-diff v={v} c={c}")
            check(psi_m0(v, c) >= 6 * v - 4 >= 26, f"m0psi-lb v={v} c={c}")
            n += 2
    # product identity + factor bound
    for v in range(5, 30):
        for c in range(0, v - 4):
            nn = v - c
            W0 = Fraction(factorial(2 * v + 1), factorial(v + c + 1)) * \
                 Fraction(factorial(c), factorial(v))
            Wp = prodr(Fraction(v + c + 1 + k, c + k) for k in range(1, nn + 1))
            check(W0 == Wp, f"m0prod-id v={v} c={c}")
            for k in range(1, nn + 1):
                check(Fraction(v + c + 1 + k, c + k) >= Fraction(2 * v + 1, v),
                      f"m0factor v={v} c={c} k={k}")
            check(Fraction(2 * v + 1, v) > 2, f"m0f>2 v={v}")
            check(W0 > 2 ** nn, f"m0W>2^n v={v} c={c}")
            n += nn + 3
    # (6v-4)/(2v+1) > 2 for v >= 5  <=> 2v > 6
    for v in range(5, 60):
        check(6 * v - 4 > 2 * (2 * v + 1), f"m0f-end v={v}")
        n += 1
    # induction cert 2^(n+1) >= 3(n-4) for ALL n >= 5:
    # h(n) = 2^(n+1) - 3(n-4); h(5) = 61 > 0 and h(n+1) - h(n) = 2^(n+1) - 3,
    # itself increasing and >= 2^6 - 3 = 61 > 0 for n >= 5.
    check(2 ** 6 - 3 * 1 == 61 and 61 > 0, "m0ind-base n=5")
    n += 1
    for nn in range(5, 300):
        check(2 ** (nn + 1) - 3 * (nn - 4) > 0, f"m0ind-val n={nn}")
        check((2 ** (nn + 2) - 3 * (nn - 3)) - (2 ** (nn + 1) - 3 * (nn - 4))
              == 2 ** (nn + 1) - 3, f"m0ind-diff-id n={nn}")
        check(2 ** (nn + 1) - 3 >= 61, f"m0ind-step n={nn}")
        check(2 ** (nn + 2) > 2 ** (nn + 1), f"m0ind-mon n={nn}")
        n += 4
    # final chain spot checks at large (v, c):
    # (C*c!/v!)*Psi > 3*(2v+1)*(n-4)  <=>  s1 > 2*s0
    for (v, c) in [(60, 0), (60, 55), (100, 95), (200, 195), (500, 495)]:
        a = v - c + 1
        s0 = NumL(a, 1, v)
        s1 = NumL(a, 2, v)
        C = Fraction(factorial(2 * v + 1), factorial(v + c + 1))
        nn = v - c
        lhs = C * Fraction(factorial(c), factorial(v)) * psi_m0(v, c)
        check(lhs > 3 * (2 * v + 1) * (nn - 4), f"m0chain v={v} c={c}")
        check(s1 > 2 * s0, f"m0final v={v} c={c}")
        n += 2
    return n

# =====================================================================
# (B) M = 1 slice
# =====================================================================

def psi0_m1(v, c):
    return 8 * v * v - 16 * v + 8 - c * c - 2 * c * v - c

def phi1_m1(v, c):
    num = 12 * v * (3 * v - 1) * (3 * v - 2) - 2 * (v + c + 1) * (v + c) * (v + c + 2)
    return Fraction(num, (3 * v + 2) * (3 * v + 1)) - 3 * (c + 1)

def P_m1(v):
    return 65 * v ** 3 - 186 * v * v - 17 * v - 6

def newton_coeffs(F, v0, deg):
    vals = [F(v0 + k) for k in range(deg + 1)]
    coeffs = []
    cur = vals
    for _ in range(deg + 1):
        coeffs.append(cur[0])
        cur = [cur[i + 1] - cur[i] for i in range(len(cur) - 1)]
    return coeffs

@gate("G3-M1-FORMS")
def g3():
    n = 0
    for v in range(3, 40):
        for c in range(1, min(v, 2 * v - 4) + 1):
            a = 2 * v + 2 - c
            M = (a - 1) // (v + 1)
            r = (a - 1) - M * (v + 1)
            check(M == 1 and r == v - c and a >= 6, f"m1dom v={v} c={c}")
            s0 = NumL(a, 2, v)
            s1 = NumL(a, 3, v)
            C0 = Fraction(factorial(2 * v + 1), factorial(c))
            f0 = 2 * C0 * psi0_m1(v, c) / (2 * v + 1)
            D = Fraction(factorial(3 * v + 2), factorial(v + c + 1))
            f1 = D * phi1_m1(v, c)
            check(s0 == f0, f"m1s0 v={v} c={c}")
            check(s1 == f1, f"m1s1 v={v} c={c}")
            check(s0 > 0 and s1 > 3 * s0, f"m1ineq v={v} c={c}")
            n += 3
    for (v, c) in [(60, 1), (60, 60), (100, 1), (100, 100), (200, 196)]:
        a = 2 * v + 2 - c
        s0 = NumL(a, 2, v)
        s1 = NumL(a, 3, v)
        C0 = Fraction(factorial(2 * v + 1), factorial(c))
        D = Fraction(factorial(3 * v + 2), factorial(v + c + 1))
        check(s0 == 2 * C0 * psi0_m1(v, c) / (2 * v + 1), f"m1s0spot v={v} c={c}")
        check(s1 == D * phi1_m1(v, c), f"m1s1spot v={v} c={c}")
        check(s1 > 3 * s0, f"m1ineqspot v={v} c={c}")
        n += 3
    return n

@gate("G4-M1-CHAIN")
def g4():
    n = 0
    # D/C0 product identity + per-factor bounds (v >= 4 chain)
    for v in range(4, 30):
        for c in range(1, min(v, 2 * v - 4) + 1):
            C0 = Fraction(factorial(2 * v + 1), factorial(c))
            D = Fraction(factorial(3 * v + 2), factorial(v + c + 1))
            Wp = prodr(Fraction(x + v + 1, x) for x in range(c + 1, 2 * v + 2))
            check(D / C0 == Wp, f"m1prod-id v={v} c={c}")
            for x in range(c + 1, 2 * v + 2):
                check(Fraction(x + v + 1, x) >= Fraction(3 * v + 2, 2 * v + 1),
                      f"m1factor v={v} c={c} x={x}")
            check(Fraction(3 * v + 2, 2 * v + 1) >= Fraction(3, 2), f"m1f32 v={v}")
            cnt = (2 * v + 1) - c
            check(cnt >= v + 1, f"m1cnt v={v} c={c}")
            check(D / C0 >= Fraction(3, 2) ** (v + 1), f"m1Wbound v={v} c={c}")
            check(Fraction(3, 2) ** (v + 1) >= Fraction(243, 32), f"m1W243 v={v}")
            n += cnt + 6
    # Phi1 strictly decreasing in c; endpoint Phi1(v,v) = P(v)/((3v+2)(3v+1))
    for v in range(3, 40):
        cmax = min(v, 2 * v - 4)
        for c in range(1, cmax + 1):
            if c + 1 <= cmax:
                check(phi1_m1(v, c) - phi1_m1(v, c + 1) > 0, f"m1phi-dec v={v} c={c}")
                n += 1
            if c == v:
                check(phi1_m1(v, c) == Fraction(P_m1(v), (3 * v + 2) * (3 * v + 1)),
                      f"m1phi-end v={v}")
                n += 1
    # P(v) > 0 for all v >= 4: binomial certificate at 4
    Pc = newton_coeffs(P_m1, 4, 3)
    ok = binom_cert(Pc, P_m1, 4, 80, "m1P-cert")
    n += 1
    for v in range(4, 80):
        check(P_m1(v) > 0, f"m1P v={v}")
        n += 1
    # Psi0 <= 8v^2-18v+6 (decreasing in c, endpoint c=1)
    for v in range(3, 40):
        cmax = min(v, 2 * v - 4)
        for c in range(1, cmax + 1):
            check(psi0_m1(v, c) <= 8 * v * v - 18 * v + 6, f"m1psi-ub v={v} c={c}")
            if c + 1 <= cmax:
                check(psi0_m1(v, c) - psi0_m1(v, c + 1) > 0, f"m1psi-dec v={v} c={c}")
                n += 1
            n += 1
    for v in range(3, 40):
        check(psi0_m1(v, 1) == 8 * v * v - 18 * v + 6, f"m1psi-end v={v}")
        n += 1
    # polynomial certificate:
    # 243*P(v)*(2v+1) > 192*(8v^2-18v+6)*(3v+2)(3v+1) for all v >= 4
    def CERT(v):
        return 243 * P_m1(v) * (2 * v + 1) - 192 * (8 * v * v - 18 * v + 6) * (3 * v + 2) * (3 * v + 1)
    Cc = newton_coeffs(CERT, 4, 5)
    binom_cert(Cc, CERT, 4, 80, "m1CERT-cert")
    n += 1
    for v in range(4, 80):
        check(CERT(v) > 0, f"m1CERT v={v}")
        n += 1
    # final chain spots: s1 > 3*s0 at large (v, c) (v >= 4)
    for (v, c) in [(60, 1), (60, 60), (100, 100), (200, 196)]:
        a = 2 * v + 2 - c
        s0 = NumL(a, 2, v)
        s1 = NumL(a, 3, v)
        check(s1 > 3 * s0, f"m1final v={v} c={c}")
        n += 1
    # v = 3 (c in {1,2}): finite check
    for c in (1, 2):
        a = 8 - c
        s0 = NumL(a, 2, 3)
        s1 = NumL(a, 3, 3)
        check(s1 > 3 * s0, f"m1v3 c={c}")
        n += 1
    return n

# =====================================================================
# (C) M >= 2, M <= c slice (K8367-style chain)
# =====================================================================

def sval(a, u, v):
    """s_u = NumL_a(M+1+u, v) via the TAIL-5TERM decomposition (exact)."""
    g = geom(a, u, v)
    return g["P"] * g["Br"] - 2 * g["t5"] - g["t6"]

@gate("G5-M2C-FORMS")
def g5():
    n = 0
    for v in range(2, 25):
        for M in range(2, v + 1):
            for r in range(0, v - M + 1):
                a = M * (v + 1) + r + 1
                c = v - r
                check(M <= c, f"m2dom v={v} M={M} r={r}")
                g0 = geom(a, 0, v)
                g1_ = geom(a, 1, v)
                s0 = NumL(a, M + 1, v)
                s1 = NumL(a, M + 2, v)
                check(s0 == g0["P"] * g0["Br"] - 2 * g0["t5"] - g0["t6"],
                      f"m2id0 v={v} M={M} r={r}")
                check(s1 == g1_["P"] * g1_["Br"] - 2 * g1_["t5"] - g1_["t6"],
                      f"m2id1 v={v} M={M} r={r}")
                corr0 = 2 * g0["t5"] + g0["t6"]
                corr1 = 2 * g1_["t5"] + g1_["t6"]
                check(corr0 >= 0 and corr1 >= 0, f"m2corr v={v} M={M} r={r}")
                check(s0 <= g0["P"] * g0["Br"], f"m2ub v={v} M={M} r={r}")
                tau1 = Fraction(corr1, g1_["P"] * g1_["Br"])
                check(0 <= tau1 < 1, f"m2tau v={v} M={M} r={r}")
                check(s0 > 0, f"m2s0pos v={v} M={M} r={r}")
                check(s1 > (M + 2) * s0, f"m2GSTEP v={v} M={M} r={r}")
                n += 9
    # regression anchors (K8365 census worst case (a,v,M,r) = (7,2,2,0))
    s0 = NumL(7, 3, 2)
    s1 = NumL(7, 4, 2)
    check(Fraction(s1, s0) == Fraction(3836, 195), "m2anchor-3836")
    check(Fraction(s1, 4 * s0) == Fraction(959, 195), "m2anchor-959")
    check(s1 > 4 * s0, "m2anchor-GSTEP")
    n += 3
    return n

def A_m2(v):
    # coefficient of r in Br1 - Br0 at M=2: t1*R3'_1 - t0*R3'_0
    return 4 * (4 * v + 3) * (4 * v + 2) * (4 * v + 1) - 3 * (3 * v + 2) * (3 * v + 1) * 3 * v

def B_m2(v):
    return 700 * v ** 4 + 68 * v ** 3 - 904 * v * v - 80 * v - 24

def Q_m2(v):
    # Br1 - 3*Br0 at (M=2, r=v-2): certified quartic
    return 65 * v ** 4 + 831 * v ** 3 - 1208 * v * v - 300 * v - 72

def C_m2(v):
    # part2_1 + part3_1 at M=2 equals 4*(C_m2(v) + (4v+3)(4v+2)(4v+1)*r)
    return 320 * v ** 3 - 384 * v * v + 4 * v - 6

@gate("G6-M2C-BR")
def g6():
    n = 0
    for v in range(2, 25):
        for M in range(2, v + 1):
            for r in range(0, v - M + 1):
                a = M * (v + 1) + r + 1
                g0 = geom(a, 0, v)
                g1_ = geom(a, 1, v)
                check(g0["Br"] > 0, f"m2br0 v={v} M={M} r={r}")
                check(g1_["Br"] > g0["Br"], f"m2br1 v={v} M={M} r={r}")
                check(g1_["part2"] + g1_["part3"] > 0, f"m2p23 v={v} M={M} r={r}")
                check(g1_["Br"] > 4 * g1_["Q3"], f"m2br4Q3 v={v} M={M} r={r}")
                n += 4
    # M=2 certificates: Br1-Br0 = A(v)*r + B(v), A all-coeff-pos, B binom cert at 2
    for v in range(2, 60):
        for r in range(0, max(v - 1, 1)):
            a = 2 * (v + 1) + r + 1
            g0 = geom(a, 0, v)
            g1_ = geom(a, 1, v)
            check(g1_["Br"] - g0["Br"] == A_m2(v) * r + B_m2(v), f"m2AB-id v={v} r={r}")
            n += 1
    Ac = newton_coeffs(A_m2, 2, 3)
    binom_cert(Ac, A_m2, 2, 80, "m2A-cert")
    n += 1
    Bc = newton_coeffs(B_m2, 2, 4)
    binom_cert(Bc, B_m2, 2, 80, "m2B-cert")
    n += 1
    for v in range(2, 80):
        check(A_m2(v) >= 0 and B_m2(v) > 0, f"m2AB v={v}")
        n += 1
    # M=2: part2_1+part3_1 = 4*(C_m2(v) + (4v+3)(4v+2)(4v+1)*r), C binom cert at 2
    for v in range(2, 40):
        for r in range(0, max(v - 1, 1)):
            a = 2 * (v + 1) + r + 1
            g1_ = geom(a, 1, v)
            check(g1_["part2"] + g1_["part3"]
                  == 4 * (C_m2(v) + (4 * v + 3) * (4 * v + 2) * (4 * v + 1) * r),
                  f"m2C-id v={v} r={r}")
            n += 1
    Cc = newton_coeffs(C_m2, 2, 3)
    binom_cert(Cc, C_m2, 2, 80, "m2C-cert")
    n += 1
    # M=2: Br1/Br0 >= 3. Ratio monotone in r (sign of X1*Y0 - Y1*X0, r-free),
    # v=2 single point r=0: 451/120 >= 3; v>=3 min at r=v-2: quartic cert at 3.
    def X0(v):
        a = 2 * (v + 1) + 1
        return geom(a, 0, v)["Br"]
    def X1(v):
        a = 2 * (v + 1) + 1
        return geom(a, 1, v)["Br"]
    def Y0(v):
        return 3 * (3 * v + 2) * (3 * v + 1) * 3 * v
    def Y1(v):
        return 4 * (4 * v + 3) * (4 * v + 2) * (4 * v + 1)
    def S(v):
        return X1(v) * Y0(v) - Y1(v) * X0(v)
    for v in range(2, 30):
        for r in range(0, max(v - 2, 0) + 1):
            if r + 1 <= v - 2:
                a = 2 * (v + 1) + r + 1
                r0 = Fraction(geom(a, 1, v)["Br"], geom(a, 0, v)["Br"])
                a2 = 2 * (v + 1) + r + 2
                r1 = Fraction(geom(a2, 1, v)["Br"], geom(a2, 0, v)["Br"])
                check(r0 >= r1, f"m2ratio-mon v={v} r={r}")
                n += 1
    check(Fraction(X1(2), X0(2)) == Fraction(451, 120), "m2ratio-v2-id")
    check(Fraction(451, 120) >= 3, "m2ratio-v2")
    n += 2
    for v in range(3, 60):
        a = 2 * (v + 1) + (v - 2) + 1
        g0 = geom(a, 0, v)
        g1_ = geom(a, 1, v)
        check(g1_["Br"] - 3 * g0["Br"] == Q_m2(v), f"m2Q-id v={v}")
        check(Fraction(g1_["Br"], g0["Br"]) >= 3, f"m2ratio-end v={v}")
        n += 2
    Qc = newton_coeffs(Q_m2, 3, 4)
    binom_cert(Qc, Q_m2, 3, 80, "m2Q-cert")
    n += 1
    # S(v) >= 0 (ratio nonincreasing in r) for all v >= 2: interpolate + cert
    Sc = newton_coeffs(S, 3, 9)
    def S_poly(v):
        # evaluate the interpolated Newton form
        acc = 0
        for k, ck in enumerate(Sc):
            acc += ck * comb(v - 3, k)
        return acc
    okS = True
    for v in range(3, 60):
        okS &= check(S_poly(v) == S(v), f"m2S-id v={v}")
        okS &= check(S(v) >= 0, f"m2S v={v}")
        n += 2
    binom_cert(Sc, S, 3, 59, "m2S-cert")
    n += 1
    # M >= 3: part1/part2 strictly increasing; part3 ratio chain
    for v in range(3, 25):
        for M in range(3, v + 1):
            for r in range(0, v - M + 1):
                a = M * (v + 1) + r + 1
                g0 = geom(a, 0, v)
                g1_ = geom(a, 1, v)
                check(g1_["Q3"] > g0["Q3"], f"m3part1 v={v} M={M} r={r}")
                check(g1_["part2"] > g0["part2"], f"m3part2 v={v} M={M} r={r}")
                w0 = (M - 2) * v + r
                check(w0 == g0["w"], f"m3w0-id v={v} M={M} r={r}")
                check(w0 >= 2 * (M - 2) and 2 * (M - 2) >= M - 1,
                      f"m3w0-lb v={v} M={M} r={r}")
                for j in (1, 2, 3):
                    check(Fraction(g1_["N"] - j, g0["N"] - j) >= Fraction(M + 2, M + 1),
                          f"m3R3 v={v} M={M} r={r} j={j}")
                check(Fraction(g1_["part3"], g0["part3"])
                      >= Fraction(M + 2, M + 1) ** 4 * (1 - Fraction(1, w0)),
                      f"m3p3ratio v={v} M={M} r={r}")
                check(Fraction(M + 2, M + 1) ** 4
                      >= Fraction(M * M + 6 * M + 11, (M + 1) ** 2),
                      f"m3bern v={v} M={M} r={r}")
                check(Fraction(M * M + 6 * M + 11, (M + 1) ** 2) * (1 - Fraction(1, w0)) > 1,
                      f"m3chain v={v} M={M} r={r}")
                check(w0 * (4 * M + 10) - (M * M + 6 * M + 11) > 0,
                      f"m3fw v={v} M={M} r={r}")
                n += 11
    for M in range(3, 60):
        check((M - 1) * (4 * M + 10) - (M * M + 6 * M + 11) == 3 * M * M - 21,
              f"m3fM1-id M={M}")
        check(3 * M * M - 21 > 0, f"m3fM1 M={M}")
        n += 2
    # M >= 3: part3_1 > 0 (w1 = w0-1 >= M-2 >= 1) and Br0 > 0 (w0 >= 0)
    for v in range(3, 25):
        for M in range(3, v + 1):
            for r in range(0, v - M + 1):
                a = M * (v + 1) + r + 1
                g0 = geom(a, 0, v)
                g1_ = geom(a, 1, v)
                check(g1_["w"] == g0["w"] - 1, f"m3w1-id v={v} M={M} r={r}")
                check(g1_["w"] >= M - 2 and M - 2 >= 1, f"m3w1-lb v={v} M={M} r={r}")
                check(g1_["part3"] > 0, f"m3p3pos v={v} M={M} r={r}")
                check(g0["w"] >= 0 and g0["Br"] > 0, f"m3br0 v={v} M={M} r={r}")
                n += 5
    return n

@gate("G7-M2C-W")
def g7():
    n = 0
    for v in range(2, 25):
        for M in range(2, v + 1):
            for r in range(0, v - M + 1):
                a = M * (v + 1) + r + 1
                c = v - r
                g0 = geom(a, 0, v)
                g1_ = geom(a, 1, v)
                W = Fraction(g1_["P"], g0["P"])
                N0 = g0["N"]
                Wp = prodr(Fraction(N0 - 3 + i, c + 1 + i) for i in range(0, v + 1))
                check(W == Wp, f"m2W-id v={v} M={M} r={r}")
                for i in range(0, v):
                    check(Fraction(N0 - 3 + i, c + 1 + i)
                          >= Fraction(N0 - 3 + i + 1, c + 1 + i + 1),
                          f"m2W-dec v={v} M={M} r={r} i={i}")
                f = Fraction(N0 - 3 + v, c + 1 + v)
                check(W >= f ** (v + 1), f"m2W-lb v={v} M={M} r={r}")
                check(c + 1 + v <= 2 * v + 1, f"m2c-lb v={v} M={M} r={r}")
                f2 = Fraction((M + 2) * v + M - 2, 2 * v + 1)
                check(f >= f2, f"m2f2 v={v} M={M} r={r}")
                if M == 2:
                    check(f2 == Fraction(4 * v, 2 * v + 1), f"m2f2-id v={v} M={M} r={r}")
                    check(Fraction(4 * v, 2 * v + 1) >= Fraction(8, 5),
                          f"m2f85 v={v} M={M} r={r}")
                    check(W >= Fraction(8, 5) ** (v + 1), f"m2W85 v={v} M={M} r={r}")
                else:
                    check(f2 >= 2, f"m3f2 v={v} M={M} r={r}")
                    check(M * v + M - 4 >= 1, f"m3fm v={v} M={M} r={r}")
                    check(W >= 2 ** (v + 1), f"m3W2 v={v} M={M} r={r}")
                n += 8 + v
    return n

@gate("G8-M2C-TAU")
def g8():
    n = 0
    for v in range(2, 25):
        for M in range(2, v + 1):
            for r in range(0, v - M + 1):
                a = M * (v + 1) + r + 1
                g1_ = geom(a, 1, v)
                tv1 = g1_["tv"]
                delta = 2 * v - M - r
                check(delta >= v and delta <= 2 * v - 2, f"m2delta v={v} M={M} r={r}")
                check(delta >= 1, f"m2delta1 v={v} M={M} r={r}")
                t5p = prodr(tv1 - j for j in range(4, a))
                check(g1_["t5"] == g1_["Q3"] * t5p, f"m2t5q3 v={v} M={M} r={r}")
                L = Fraction(g1_["t5"], g1_["P"] * g1_["Q3"])
                Lp = prodr(Fraction(x, x + M + 2) for x in range(delta, tv1 - 3))
                check(L == Lp, f"m2tel-id v={v} M={M} r={r}")
                L3 = prodr(Fraction(x, x + 3) for x in range(delta, tv1 - 3))
                check(L <= L3, f"m2tel-in v={v} M={M} r={r}")
                T = Fraction(delta * (delta + 1) * (delta + 2),
                             (tv1 - 3) * (tv1 - 2) * (tv1 - 1))
                check(L3 == T, f"m2tel3-id v={v} M={M} r={r}")
                check(g1_["t6"] * delta == (M + 1) * (M + 2) * g1_["t5"],
                      f"m2t6-id v={v} M={M} r={r}")
                corr1 = 2 * g1_["t5"] + g1_["t6"]
                tau1 = Fraction(corr1, g1_["P"] * g1_["Br"])
                relb = Fraction((delta + 1) * (delta + 2) * (2 * delta + (M + 1) * (M + 2)),
                                4 * (tv1 - 3) * (tv1 - 2) * (tv1 - 1))
                check(g1_["Br"] > 4 * g1_["Q3"], f"m2br4Q3b v={v} M={M} r={r}")
                check(tau1 <= relb, f"m2tau-relb v={v} M={M} r={r}")
                n += 11
    # relb increasing in delta
    for v in range(2, 25):
        for M in range(2, v + 1):
            tv1 = (M + 2) * v
            for d in range(v, 2 * v - 2):
                r0 = Fraction((d + 1) * (d + 2) * (2 * d + (M + 1) * (M + 2)),
                              4 * (tv1 - 3) * (tv1 - 2) * (tv1 - 1))
                r1 = Fraction((d + 2) * (d + 3) * (2 * d + 2 + (M + 1) * (M + 2)),
                              4 * (tv1 - 3) * (tv1 - 2) * (tv1 - 1))
                check(r1 >= r0, f"m2relb-inc v={v} M={M} d={d}")
                n += 1
    # M=2: relb(2v-2) = v(v+2)/((4v-3)(4v-1)) <= 8/35, exact identity
    for v in range(2, 80):
        d = 2 * v - 2
        tv1 = 4 * v
        relb = Fraction((d + 1) * (d + 2) * (2 * d + 12),
                        4 * (tv1 - 3) * (tv1 - 2) * (tv1 - 1))
        check(relb == Fraction(v * (v + 2), (4 * v - 3) * (4 * v - 1)),
              f"m2relb-id v={v}")
        check(Fraction(8, 35) - relb
              == Fraction(3 * (v - 2) * (31 * v - 4),
                         35 * (4 * v - 3) * (4 * v - 1)),
              f"m2relb835-id v={v}")
        check(relb <= Fraction(8, 35), f"m2relb835 v={v}")
        n += 3
    # M>=3: relb(2v-2) <= v^2(4v-4+x^2-x)/(xv-3)^3 <= 1/4 via G(x,v) >= 0
    for x in range(5, 25):
        for v in range(3, 25):
            M = x - 2
            d = 2 * v - 2
            tv1 = x * v
            relb = Fraction((d + 1) * (d + 2) * (2 * d + (M + 1) * (M + 2)),
                            4 * (tv1 - 3) * (tv1 - 2) * (tv1 - 1))
            ub = Fraction(v * v * (4 * v - 4 + x * x - x), (x * v - 3) ** 3)
            check(relb <= ub, f"m3relb-ub x={x} v={v}")
            check(ub <= Fraction(1, 4), f"m3ub14 x={x} v={v}")
            G = (x * v - 3) ** 3 - 4 * v * v * (4 * v - 4 + x * x - x)
            check(G >= 0, f"m3G x={x} v={v}")
            check(4 * v * v * (4 * v - 4 + x * x - x) + G == (x * v - 3) ** 3,
                  f"m3G-id x={x} v={v}")
            n += 4
    check((5 * 3 - 3) ** 3 - 4 * 9 * (4 * 3 - 4 + 25 - 5) == 720, "m3G(5,3)")
    n += 1
    # G increasing in x and v on x>=5, v>=3: 2D Newton certificate
    def Gf(x, v):
        return (x * v - 3) ** 3 - 4 * v * v * (4 * v - 4 + x * x - x)
    dx, dv = 4, 4
    vals = [[Gf(5 + i, 3 + j) for j in range(dv + 1)] for i in range(dx + 1)]
    for i in range(dx + 1):
        for j in range(dv + 1):
            cur = [row[:] for row in vals]
            for _ in range(i):
                cur = [[cur[p + 1][q] - cur[p][q] for q in range(len(cur[0]))]
                       for p in range(len(cur) - 1)]
            for _ in range(j):
                cur = [[cur[p][q + 1] - cur[p][q] for q in range(len(cur[0]) - 1)]
                       for p in range(len(cur))]
            check(cur[0][0] >= 0, f"m3G-newton i={i} j={j}")
            n += 1
    return n

@gate("G9-M2C-FINAL")
def g9():
    n = 0
    # M=2: (8/5)^(v+1)*3*(27/35) >= (512/125)*(81/35) > 4 for all v >= 2
    check(Fraction(8, 5) ** 3 * 3 * Fraction(27, 35)
          == Fraction(512, 125) * Fraction(81, 35), "m2fin-id")
    check(Fraction(512, 125) * Fraction(81, 35) > 4, "m2fin-v2")
    n += 2
    for v in range(2, 80):
        check(Fraction(8, 5) ** (v + 1) * 3 * Fraction(27, 35) > 4, f"m2fin v={v}")
        check(Fraction(8, 5) ** (v + 2) > Fraction(8, 5) ** (v + 1), f"m2fin-mon v={v}")
        n += 2
    # M>=3: 2^(v+1)*(3/4) > v+2 >= M+2 for all v >= 3 (doubling cert)
    check(2 ** 4 * Fraction(3, 4) > 5, "m3fin-base v=3")
    n += 1
    for v in range(3, 200):
        check(2 ** (v + 1) * Fraction(3, 4) > v + 2, f"m3fin v={v}")
        check((2 ** (v + 2) * Fraction(3, 4) - (v + 3))
              - (2 ** (v + 1) * Fraction(3, 4) - (v + 2))
              == 2 ** (v + 1) * Fraction(3, 4) - 1, f"m3fin-diff-id v={v}")
        check(2 ** (v + 1) * Fraction(3, 4) - 1 > 0, f"m3fin-step v={v}")
        n += 3
    # end-to-end sufficiency + implied G-STEP on the open-set grid
    for v in range(2, 25):
        for M in range(2, v + 1):
            for r in range(0, v - M + 1):
                a = M * (v + 1) + r + 1
                g0 = geom(a, 0, v)
                g1_ = geom(a, 1, v)
                W = Fraction(g1_["P"], g0["P"])
                ratio = Fraction(g1_["Br"], g0["Br"])
                corr1 = 2 * g1_["t5"] + g1_["t6"]
                tau1 = Fraction(corr1, g1_["P"] * g1_["Br"])
                check(W * ratio * (1 - tau1) > M + 2, f"m2e2e v={v} M={M} r={r}")
                check(v >= M, f"m2vM v={v} M={M} r={r}")
                s0 = NumL(a, M + 1, v)
                s1 = NumL(a, M + 2, v)
                check(s1 > (M + 2) * s0, f"m2e2eG v={v} M={M} r={r}")
                n += 3
    return n

def main():
    results = {}
    for fn in GATES:
        results[fn.gate_name] = fn()
    total = CHECKS[0]
    print(f"gates: {len(GATES)}")
    for k, v in results.items():
        print(f"  {k}: {v}")
    print(f"checks: {total}")
    print(f"failures: {len(FAILURES)}")
    if FAILURES:
        print("STATUS: FAIL")
        for m in FAILURES[:20]:
            print(f"  {m}")
        sys.exit(1)
    out = ('{"script": "verify_gstep_open.py", "theorem": "G-STEP-OPEN", '
           f'"gates": {len(GATES)}, "checks": {total}, '
           f'"failures": 0, ' + '"status": "ALL GATES PASS"}')
    print("STATUS: ALL GATES PASS")
    import os
    os.makedirs("output", exist_ok=True)
    with open("output/gstep_open_verification.json", "w") as f:
        f.write(out)

if __name__ == "__main__":
    main()
