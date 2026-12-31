#!/usr/bin/env python3
"""verify_seed_theorem.py — fail-closed verifier for the SEED theorem.

THEOREM (SEED, universal).  For all integers v >= 2 and a >= 6:
    NumL_a(4, v) = 0   <=>   a >= 4v + 5
where NumL_a is the m=4-row numerator polynomial of the caps constructor
(the 6-term product sum defined below), and NumL_a(4,v) is its value at
t = 4, i.e. d_0(4,v).

PROOF SKELETON (each step machine-corroborated by a gate below).

(S1) Factorization identity.  At t = 4 (N = 4v+4, tv = 4v) every one of the
     six constructor terms factors through
       P4(a,v) = prod_{j=4}^{a-1} (4v+4-j)
     and the exact identity
       NumL_a(4,v) = P4(a,v) * F(a,v)
       F(a,v) = 768(a-5)v^3 - 192(a^2-10a+27)v^2
              + 32(a^3-12a^2+50a-72)v - 2(a^4-16a^3+89a^2-218a+216)
     holds.  [G1, G3]

(S2) P4 = 0  <=>  a >= 4v+5.  The product contains the factor with
     j = 4v+4 iff 4 <= 4v+4 <= a-1, i.e. a >= 4v+5 (and 4v+4 >= 8 >= 4
     for v >= 2).  For a <= 4v+4 every factor 4v+4-j >= 4v+5-a >= 1 > 0,
     hence P4 > 0.  [G2]

(S3) F > 0 on the triangle T = {v >= 2, 6 <= a <= 4v+4}.
     Case split s := 4v+4-a.
     Case A (0 <= s <= 2v): with
       Q3 = (4v)(4v-1)(4v-2)(4v-3),
       F = 4Q3 + 24Q2 + (8v-4s)R3 - 2s(s-1)(s-2)(s-3) - 12s(s-1)(s-2),
       dropping the nonnegative terms 24Q2 and (8v-4s)R3 (>= 0 since
       s <= 2v) and using s(s-1)(s-2)(s-3) <= s^4, s(s-1)(s-2) <= s^3,
       s <= 2v:
         F >= 4Q3 - 2(2v)^4 - 12(2v)^3 = GA(v)
         GA(v) = 32v(31v^3 - 51v^2 + 22v - 3) > 0 for v >= 2,
       since h(v) := 31v^3-51v^2+22v-3 satisfies h(2) = 85 > 0 and
       h'(v) = 93v^2-102v+22 >= 93v^2-102v = v(93v-102) > 0 for v >= 2
       (93*2-102 = 84 > 0).  [G4, G5]
     Case B (2v < s <= 4v-2, equivalently 6 <= a <= 2v+3):
       F(a,v) = A3 v^3 + A2 v^2 + A1 v + A0 with
         A3 = 768(a-5) > 0,  A2 = -192(a^2-10a+27) < 0,
         A1 = 32(a^3-12a^2+50a-72) > 0,
         A0 = -2(a^4-16a^3+89a^2-218a+216).
       - a in {6,7}: A0 > 0 and the cubics are increasing for v >= 2
         with positive values at v = 2.  [G6]
       - a >= 8: A0 < 0 and, grouping F = v^2(A3 v - |A2|) + A1 v + A0
         and using v >= (a-3)/2 (from a <= 2v+3) on the increasing pieces:
           A3 v - |A2| >= 384(a-5)(a-3) - 192(a^2-10a+27)
                       = 192(a^2-6a+3) > 0 for a >= 6,
           F >= 48(a-3)^2(a^2-6a+3) + 16(a-3)(a^3-12a^2+50a-72)
                - 2(a^4-16a^3+89a^2-218a+216)
              = GB(a) = 62a^4 - 784a^3 + 3502a^2 - 6572a + 4320,
         GB(8) = 28416 > 0, GB'(8) = 25908 > 0, GB''(8) = 16988 > 0,
         GB'''(8) = 7200 > 0, GB'''' = 1488 > 0, hence GB''' > GB'' > GB' > 0
         and GB > 0 for all a >= 8.  [G4, G7]

(S4) Conclusion: a >= 4v+5 => P4 = 0 => Num = 0;  a <= 4v+4 => P4 > 0 and
     F > 0 => Num > 0.  Combined with the grid corroboration of the
     theorem statement itself on the constructor.  [G8]

BONUS (proved structurally, corroborated here):
(Z-ROW) NumL_a(m, v) = 0 for every integer m in [4, M],
        M := (a-1)//(v+1):  each constructor term vanishes at t = m
        because the N-products contain the factor j = m(v+1)
        (4 <= m(v+1) <= a-1 for 4 <= m <= M) and the tv-products
        contain i = mv (mv <= m(v+1) <= a-1).  [G9]
        Corollary: d_k(4,v) = Delta^k NumL_a(4,v) = 0 for k <= M-4
        (the "<=" direction of the FRONT law for every k).
(COLLAPSE) d_{M-3}(4,v) = NumL_a(M+1, v) exactly: the binomial sum
        Delta^{M-3} Num(4) = sum_j (-1)^(M-3-j) C(M-3,j) Num(4+j)
        collapses because Num(4..M) = 0 by Z-ROW.  [G10]

THEOREM BFP (boundary positivity, universal): for all v >= 2, a >= 6
with M := (a-1)//(v+1) >= 4, NumL_a(M+1, v) > 0.  [G11]
(B1) Parametrize a-1 = M(v+1)+r, r in [0,v], tau := M+1.  Then
     tau - a = -(Mv+r); P := prod_{j=4}^{a-1}(tau(v+1)-j) > 0
     (smallest factor v+1-r >= 1); Q3' = prod_{i=0}^{3}(tau v - i) > 0,
     Q2' = prod_{i=0}^{2}(tau v - i) > 0, R3' = prod_{j=1}^{3}(tau(v+1)-j) > 0.
(B2) Vanishing classification: t5 = 0 iff v <= M+r; t6 = 0 iff
     v <= M+r-1.  Sub-cases A (v <= M+r-1), B (v = M+r), C (v > M+r).
(B3) Five-term identity:
     Num(tau) = P*[4Q3' + 2(tau-1)tau Q2' + tau R3'((M-2)v+r)] - 2 t5 - t6.
(B4) Sub-case A: t5 = t6 = 0, all bracket factors positive
     ((M-2)v+r >= 2v > 0), so Num(tau) > 0.
(B5) Offset domination (sub-cases B, C): the offset multisets
     D_P3 = {tau-j : j in [4,a-1]} u {0,-1,-2,-3} and
     D_P2 = {tau-j : j in [4,a-1]} u {0,-1,-2} dominate
     D_U5 = {0,-1,...,-(a-1)} resp. D_U6 = {0,-1,...,-(a-2)}
     position-wise after sorting (counting argument at every threshold,
     strict at x=0), hence P*Q3' > U5 and P*Q2' > U6 whenever the
     U-products are nonzero.  Sub-case B: 2(tau-1)tau P Q2' > 2 t6 > t6.
     Sub-case C: 4 P Q3' > 4 U5 = 2*(2 t5) and 2(tau-1)tau P Q2' > 2 t6
     > t6.  In both sub-cases Num(tau) > 0.

THEOREM FRONT-DEPTH (universal, = Z-ROW + COLLAPSE + BFP): for all
v >= 2, a >= 6 with M := (a-1)//(v+1):
    d_k(4,v) = 0 for all k <= M-4,   d_{M-3}(4,v) > 0,
so the zero front of v at year a is exactly {0,...,M-4} (empty for
M <= 3, where d_0(4,v) > 0 by SEED for a <= 4v+4).  [G12]
This promotes the K8325 L1 (seed) and L2 (lifetime) laws to universal
theorems: the front seeds at a = 4v+5 (M hits 4), has depth M-3, and
advances one level every v+1 years.  The remaining conjecture-grade
part of the FRONT law (d_k != 0 for ALL k >= M-3, not just the boundary)
stays open; see explore_front_law.py for the grid (508,040 checks,
a <= 200, v <= 50).

All arithmetic is exact integer arithmetic (standard library only).
Fail-closed: any gate failure => exit code 1, no report written.
"""
import hashlib
import json
import os
import sys
from datetime import datetime, timezone

FAILURES = []
CHECKS = {}

def _vadd(p, q):
    n = max(len(p), len(q))
    return [(p[i] if i < len(p) else 0) + (q[i] if i < len(q) else 0) for i in range(n)]

def _vmul(p, q):
    new = [0] * (len(p) + len(q) - 1)
    for i, x in enumerate(p):
        for j, y in enumerate(q):
            new[i + j] += x * y
    return new

def build_NumL_a(a):
    """Exact m=4-row caps constructor: NumL_a as a t-polynomial whose
    coefficients are v-polynomials (lists of ints, low-to-high)."""
    def lin(c1, c0, j):
        return [[-j], [c1, c0]]
    NL = lambda j: lin(1, 1, j)     # N - j = (v+1)t - j
    TV = lambda i: lin(0, 1, i)     # tv - i = v t - i
    T1 = [[0], [1]]                 # t
    Tm1 = [[-1], [1]]               # t - 1
    Tma = [[-a], [1]]               # t - a
    def prod(factors):
        r = [[1]]
        for f in factors:
            new = [[0] for _ in range(len(r) + len(f) - 1)]
            for i, x in enumerate(r):
                for jj, y in enumerate(f):
                    new[i + jj] = _vadd(new[i + jj], _vmul(x, y))
            r = new
        return r
    t1 = prod([NL(j) for j in range(4, a)] + [TV(i) for i in range(0, 4)])
    t2 = prod([Tm1, T1] + [NL(j) for j in range(4, a)] + [TV(i) for i in range(0, 3)])
    t3 = prod([TV(0)] + [NL(j) for j in range(1, a)])
    t4 = prod([Tma, T1] + [NL(j) for j in range(1, a)])
    t5 = prod([TV(a - 1)] + [TV(i) for i in range(0, a - 1)])
    t6 = prod([Tm1, T1] + [TV(i) for i in range(0, a - 1)])
    def tadd(p, q):
        n = max(len(p), len(q))
        return [_vadd(p[i] if i < len(p) else [0], q[i] if i < len(q) else [0]) for i in range(n)]
    def tscale(p, c):
        return [[c * x for x in row] for row in p]
    num = tadd(tadd(tscale(t1, 4), tscale(t2, 2)),
               tadd(tadd(tscale(t3, -2), tscale(t4, -1)),
                    tadd(tscale(t5, -2), tscale(t6, -1))))
    while len(num) > 1 and all(c == 0 for c in num[-1]):
        num.pop()
    return num

def pval(cs, x):
    r = 0
    for c in reversed(cs):
        r = r * x + c
    return r

def Num_at4(a, v):
    num = build_NumL_a(a)
    return sum(pval(num[j], v) * 4 ** j for j in range(len(num)))

# ---- independent product formulas (S1) ----
def P4(a, v):
    p = 1
    for j in range(4, a):
        p *= (4 * v + 4 - j)
    return p

def Fval(a, v):
    Q3 = (4*v) * (4*v - 1) * (4*v - 2) * (4*v - 3)
    Q2 = (4*v) * (4*v - 1) * (4*v - 2)
    R3 = (4*v + 3) * (4*v + 2) * (4*v + 1)
    W4 = (4*v - a + 4) * (4*v - a + 3) * (4*v - a + 2) * (4*v - a + 1)
    W3 = (4*v - a + 4) * (4*v - a + 3) * (4*v - a + 2)
    return 4*Q3 + 24*Q2 + (4*a - 16 - 8*v)*R3 - 2*W4 - 12*W3

def Fclosed(a, v):
    """Closed form of F as a cubic in v with a-dependent coefficients."""
    A3 = 768 * (a - 5)
    A2 = -192 * (a*a - 10*a + 27)
    A1 = 32 * (a**3 - 12*a*a + 50*a - 72)
    A0 = -2 * (a**4 - 16*a**3 + 89*a*a - 218*a + 216)
    return A3*v**3 + A2*v*v + A1*v + A0

def GA(v):
    """Case A dominance polynomial: 4Q3 - 2(2v)^4 - 12(2v)^3."""
    Q3 = (4*v) * (4*v - 1) * (4*v - 2) * (4*v - 3)
    return 4*Q3 - 2*(2*v)**4 - 12*(2*v)**3

def GA_closed(v):
    return 32 * v * (31*v**3 - 51*v*v + 22*v - 3)

def h(v):
    return 31*v**3 - 51*v*v + 22*v - 3

def GB(a):
    return 62*a**4 - 784*a**3 + 3502*a*a - 6572*a + 4320

def GB_grouped(a):
    """The grouped form used in the proof: 48(a-3)^2(a^2-6a+3)
    + 16(a-3)(a^3-12a^2+50a-72) - 2(a^4-16a^3+89a^2-218a+216)."""
    return (48*(a-3)**2*(a*a - 6*a + 3)
            + 16*(a-3)*(a**3 - 12*a*a + 50*a - 72)
            - 2*(a**4 - 16*a**3 + 89*a*a - 218*a + 216))

def terms6(a, t, v):
    """Direct product evaluation of the six constructor terms at (t, v)."""
    N = t * (v + 1); tv = t * v
    t1 = prodr(N - j for j in range(4, a)) * prodr(tv - i for i in range(0, 4))
    t2 = ((t - 1) * t * prodr(N - j for j in range(4, a))
          * prodr(tv - i for i in range(0, 3)))
    t3 = tv * prodr(N - j for j in range(1, a))
    t4 = (t - a) * t * prodr(N - j for j in range(1, a))
    t5 = prodr(tv - i for i in range(0, a))
    t6 = (t - 1) * t * prodr(tv - i for i in range(0, a - 1))
    return t1, t2, t3, t4, t5, t6

def prodr(xs):
    r = 1
    for x in xs:
        r *= x
    return r

def gate(name):
    def deco(fn):
        def wrapped():
            n, fails = fn()
            CHECKS[name] = {"checks": n, "failures": fails}
            if fails:
                FAILURES.append(name)
            return n, fails
        wrapped.__name__ = fn.__name__
        return wrapped
    return deco

@gate("G1_identity_constructor_vs_products")
def g1():
    """NumL_a(4,v) == P4(a,v)*Fval(a,v) exactly, constructor vs products."""
    n = 0; fails = 0
    for a in range(6, 61):
        num = build_NumL_a(a)
        for v in range(2, 41):
            lhs = sum(pval(num[j], v) * 4 ** j for j in range(len(num)))
            rhs = P4(a, v) * Fval(a, v)
            if lhs != rhs:
                fails += 1
                if fails <= 5:
                    print(f"  G1 FAIL a={a} v={v} lhs={lhs} rhs={rhs}")
            n += 1
    return n, fails

@gate("G2_P4_zero_law")
def g2():
    """P4 == 0 <=> a >= 4v+5, and P4 > 0 on 6 <= a <= 4v+4."""
    n = 0; fails = 0
    for a in range(6, 101):
        for v in range(2, 101):
            p = P4(a, v)
            if (p == 0) != (a >= 4*v + 5):
                fails += 1
                if fails <= 5:
                    print(f"  G2 FAIL a={a} v={v} P4={p}")
            if a <= 4*v + 4 and p <= 0:
                fails += 1
                if fails <= 5:
                    print(f"  G2 FAIL (positivity) a={a} v={v} P4={p}")
            n += 1
    return n, fails

@gate("G3_F_closed_form")
def g3():
    """Fclosed(a,v) == Fval(a,v) exactly."""
    n = 0; fails = 0
    for a in range(6, 121):
        for v in range(2, 121):
            if Fclosed(a, v) != Fval(a, v):
                fails += 1
                if fails <= 5:
                    print(f"  G3 FAIL a={a} v={v}")
            n += 1
    return n, fails

@gate("G4_F_positive_on_triangle")
def g4():
    """F > 0 on the triangle {v>=2, 6<=a<=4v+4}: dense + sparse grids."""
    n = 0; fails = 0
    for a in range(6, 301):
        for v in range(2, 301):
            if a <= 4*v + 4:
                if Fval(a, v) <= 0:
                    fails += 1
                    if fails <= 5:
                        print(f"  G4 FAIL a={a} v={v} F={Fval(a,v)}")
                n += 1
    for a in [400, 700, 1000, 2000, 5000]:
        for v in [200, 350, 500, 1000, 2500, 6000]:
            if a <= 4*v + 4:
                if Fval(a, v) <= 0:
                    fails += 1
                    print(f"  G4 FAIL (sparse) a={a} v={v}")
                n += 1
    return n, fails

@gate("G5_caseA_dominance")
def g5():
    """Case A: F >= GA(v) on the grid, GA closed form, GA > 0, and the
    exact monotonicity certificates for h."""
    n = 0; fails = 0
    # F >= GA on case-A grid
    for v in range(2, 200):
        for s in range(0, 2*v + 1):
            a = 4*v + 4 - s
            if a < 6:
                continue
            if Fval(a, v) < GA(v):
                fails += 1
                if fails <= 5:
                    print(f"  G5 FAIL (bound) v={v} s={s} F={Fval(a,v)} GA={GA(v)}")
            n += 1
    # GA closed form identity
    for v in range(2, 5000):
        if GA(v) != GA_closed(v):
            fails += 1
            if fails <= 5:
                print(f"  G5 FAIL (GA closed) v={v}")
        n += 1
    # GA > 0 grid
    for v in range(2, 200001):
        if GA_closed(v) <= 0:
            fails += 1
            if fails <= 5:
                print(f"  G5 FAIL (GA>0) v={v} GA={GA_closed(v)}")
        n += 1
    # certificates: h(2) = 85 > 0; h'(v) = 93v^2-102v+22;
    #   h'(v) - v(93v-102) = 22 > 0 for all v; 93*2-102 = 84 > 0
    #   => for v >= 2: h'(v) >= v(93v-102) >= 2*84 > 0  (93v-102 increasing)
    if h(2) != 85:
        fails += 1; print("  G5 FAIL h(2) != 85")
    n += 1
    for v in range(1, 5000):
        hp = 93*v*v - 102*v + 22
        if hp - (v * (93*v - 102)) != 22:
            fails += 1
            if fails <= 5:
                print(f"  G5 FAIL (h' decomposition) v={v}")
        n += 1
    if 93*2 - 102 <= 0:
        fails += 1; print("  G5 FAIL 93*2-102 <= 0")
    n += 1
    # h increasing on v >= 2 (grid corroboration of the certificate)
    prev = h(2)
    for v in range(3, 200001):
        hv = h(v)
        if hv <= prev:
            fails += 1
            if fails <= 5:
                print(f"  G5 FAIL (h monotone) v={v}")
        prev = hv
        n += 1
    return n, fails

@gate("G6_caseB_a67")
def g6():
    """Case B, a in {6,7}: closed cubics, derivative certificates, grids."""
    n = 0; fails = 0
    # closed forms: F(6,v) = 768v^3-576v^2+384v+96, F(7,v) = 1536v^3-1152v^2+1056v+72
    for v in range(2, 20001):
        f6 = 768*v**3 - 576*v*v + 384*v + 96
        f7 = 1536*v**3 - 1152*v*v + 1056*v + 72
        if f6 != Fval(6, v) or f7 != Fval(7, v):
            fails += 1
            if fails <= 5:
                print(f"  G6 FAIL (closed) v={v}")
        if f6 <= 0 or f7 <= 0:
            fails += 1
            if fails <= 5:
                print(f"  G6 FAIL (positivity) v={v} f6={f6} f7={f7}")
        # derivative certificates: F'(v) = 2304v^2-1152v+384 resp. 4608v^2-2304v+1056;
        # both = 1152v(2v-1)+c resp 2304v(2v-1)+c with c>0 => positive for v>=1
        d6 = 2304*v*v - 1152*v + 384
        d7 = 4608*v*v - 2304*v + 1056
        if d6 - (1152*v*(2*v - 1)) != 384 or d7 - (2304*v*(2*v - 1)) != 1056:
            fails += 1
            if fails <= 5:
                print(f"  G6 FAIL (deriv decomp) v={v}")
        n += 1
    if 768*8 - 576*4 + 384*2 + 96 != 4704:
        fails += 1; print("  G6 FAIL F(6,2) != 4704")
    if 1536*8 - 1152*4 + 1056*2 + 72 != 9864:
        fails += 1; print("  G6 FAIL F(7,2) != 9864")
    n += 2
    return n, fails

@gate("G7_caseB_age8_GB")
def g7():
    """Case B, a >= 8: F >= GB(a) on the grid, GB grouped == closed,
    GB values/derivatives at a=8, monotonicity chain, GB > 0 grid."""
    n = 0; fails = 0
    # F >= GB on case-B grid (a >= 8, v >= (a-3)/2, a <= 2v+3)
    for a in range(8, 201):
        vmin = max(2, (a - 3 + 1) // 2)   # v >= ceil((a-3)/2)
        for v in range(vmin, 400):
            if a <= 2*v + 3:
                if Fval(a, v) < GB(a):
                    fails += 1
                    if fails <= 5:
                        print(f"  G7 FAIL (bound) a={a} v={v} F={Fval(a,v)} GB={GB(a)}")
                n += 1
    # GB grouped == closed
    for a in range(8, 5001):
        if GB_grouped(a) != GB(a):
            fails += 1
            if fails <= 5:
                print(f"  G7 FAIL (GB grouped) a={a}")
        n += 1
    # exact values at a=8
    if GB(8) != 28416:
        fails += 1; print(f"  G7 FAIL GB(8)={GB(8)} != 28416")
    # derivatives: GB' = 248a^3-2352a^2+7004a-6572, GB''=744a^2-4704a+7004,
    # GB'''=1488a-4704, GB''''=1488
    if 248*512 - 2352*64 + 7004*8 - 6572 != 25908:
        fails += 1; print("  G7 FAIL GB'(8) != 25908")
    if 744*64 - 4704*8 + 7004 != 16988:
        fails += 1; print("  G7 FAIL GB''(8) != 16988")
    if 1488*8 - 4704 != 7200:
        fails += 1; print("  G7 FAIL GB'''(8) != 7200")
    n += 4
    # derivative identities via exact polynomial differentiation of
    # GB = [4320, -6572, 3502, -784, 62] (low-to-high coefficients)
    def polydiff(cs):
        return [i * cs[i] for i in range(1, len(cs))]
    gb_cs = [4320, -6572, 3502, -784, 62]
    if polydiff(gb_cs) != [-6572, 7004, -2352, 248]:
        fails += 1; print("  G7 FAIL GB' coefficients")
    if polydiff(polydiff(gb_cs)) != [7004, -4704, 744]:
        fails += 1; print("  G7 FAIL GB'' coefficients")
    if polydiff(polydiff(polydiff(gb_cs))) != [-4704, 1488]:
        fails += 1; print("  G7 FAIL GB''' coefficients")
    if polydiff(polydiff(polydiff(polydiff(gb_cs)))) != [1488]:
        fails += 1; print("  G7 FAIL GB'''' coefficients")
    n += 4
    # derivative corroboration on a grid (exact ints)
    for a in range(8, 5001):
        d1 = 248*a**3 - 2352*a*a + 7004*a - 6572
        d3 = 1488*a - 4704
        # GB(a+1)-GB(a) >= d1 (since GB' increasing) — corroboration
        if GB(a + 1) - GB(a) <= 0:
            fails += 1
            if fails <= 5:
                print(f"  G7 FAIL (GB increasing) a={a}")
        if d3 <= 0:
            fails += 1
            if fails <= 5:
                print(f"  G7 FAIL (GB''' > 0) a={a}")
        n += 1
    # GB > 0 grid
    for a in range(8, 200001):
        if GB(a) <= 0:
            fails += 1
            if fails <= 5:
                print(f"  G7 FAIL (GB>0) a={a} GB={GB(a)}")
        n += 1
    return n, fails

@gate("G8_theorem_statement_on_constructor")
def g8():
    """End-to-end: NumL_a(4,v) == 0 <=> a >= 4v+5 on the constructor grid."""
    n = 0; fails = 0
    for a in range(6, 61):
        num = build_NumL_a(a)
        for v in range(2, 41):
            val = sum(pval(num[j], v) * 4 ** j for j in range(len(num)))
            if (val == 0) != (a >= 4*v + 5):
                fails += 1
                if fails <= 5:
                    print(f"  G8 FAIL a={a} v={v} Num={val}")
            n += 1
    return n, fails

def Num_at(num, t, v):
    return sum(pval(num[j], v) * t ** j for j in range(len(num)))

@gate("G9_structural_zero_lemma_ZROW")
def g9():
    """Lemma Z-ROW (proved structurally): NumL_a(m, v) == 0 for every
    integer m in [4, M], M := (a-1)//(v+1).  Each constructor term
    vanishes: N-terms contain the factor j = m(v+1) in range (since
    4 <= m(v+1) <= a-1 for 4 <= m <= M), tv-terms contain i = mv
    (since mv <= m(v+1) <= a-1).  Grid corroboration on the constructor."""
    n = 0; fails = 0
    for a in range(6, 81):
        num = build_NumL_a(a)
        for v in range(2, 31):
            M = (a - 1) // (v + 1)
            for m in range(4, M + 1):
                if Num_at(num, m, v) != 0:
                    fails += 1
                    if fails <= 5:
                        print(f"  G9 FAIL a={a} v={v} m={m}")
                n += 1
    return n, fails

@gate("G10_collapse_identity")
def g10():
    """Collapse identity (proved from Z-ROW): d_{M-3}(4,v) = Num(M+1, v)
    exactly, because Delta^{M-3} Num(4) = sum_j (-1)^(M-3-j) C(M-3,j)
    Num(4+j) and Num(4..M) = 0, leaving only j = M-3, i.e. Num(M+1).
    Grid corroboration on the constructor."""
    from math import comb
    n = 0; fails = 0
    for a in range(6, 71):
        num = build_NumL_a(a)
        for v in range(2, 26):
            M = (a - 1) // (v + 1)
            if M < 4:
                continue
            k = M - 3
            dk = sum((-1) ** (k - j) * comb(k, j) * Num_at(num, 4 + j, v)
                     for j in range(k + 1))
            if dk != Num_at(num, M + 1, v):
                fails += 1
                if fails <= 5:
                    print(f"  G10 FAIL a={a} v={v}")
            n += 1
    return n, fails

@gate("G11_front_boundary_positive_BFP")
def g11():
    """THEOREM BFP (boundary positivity, universal): for all v >= 2, a >= 6
    with M := (a-1)//(v+1) >= 4, NumL_a(M+1, v) > 0.

    Proof skeleton (all components checked here on the constructor):
    Parametrize a - 1 = M(v+1) + r, r in [0, v], tau := M+1.
    (B1) tau - a = -(Mv + r);  P := prod_{j=4}^{a-1}(tau(v+1)-j) > 0
         (smallest factor v+1-r >= 1);
         Q3' = prod_{i=0}^{3}(tau*v-i) > 0, Q2' = prod_{i=0}^{2}(tau*v-i) > 0,
         R3' = prod_{j=1}^{3}(tau(v+1)-j) > 0.
    (B2) Vanishing classification: t5 = prod_{i=0}^{a-1}(tau*v-i) = 0
         iff v <= M+r;  t6 = (tau-1)tau prod_{i=0}^{a-2}(tau*v-i) = 0
         iff v <= M+r-1.  Three sub-cases: A (v <= M+r-1), B (v = M+r),
         C (v > M+r).
    (B3) Five-term identity:
         Num(tau) = P*[4Q3' + 2(tau-1)tau*Q2' + tau*R3'((M-2)v+r)]
                    - 2*t5 - t6.
    (B4) Sub-case A: t5 = t6 = 0 and every bracket factor positive
         ((M-2)v+r >= 2v > 0 for M >= 4), so Num(tau) > 0.
    (B5) Offset domination (sub-cases B, C): with
         U5 = prod_{i=0}^{a-1}(tau*v-i), U6 = prod_{i=0}^{a-2}(tau*v-i),
         the offset multisets D_P3 = {tau-j : j in [4,a-1]} u {0,-1,-2,-3}
         and D_P2 = {tau-j : j in [4,a-1]} u {0,-1,-2} dominate
         D_U5 = {0,-1,...,-(a-1)} resp. D_U6 = {0,-1,...,-(a-2)}
         position-wise after sorting (counting argument: for threshold x,
         #>=x of D_P3 >= #>=x of D_U5, strictly at x=0), hence
         P*Q3' > U5 and P*Q2' > U6 whenever the U-products are nonzero.
         Sub-case B: 2(tau-1)tau*P*Q2' > 2*t6 > t6, so Num(tau) > 0.
         Sub-case C: 4*P*Q3' > 4*U5 = 2*(2*t5) and
         2(tau-1)tau*P*Q2' > 2*t6 > t6, so Num(tau) > 0.
    Grid corroboration of every component on the constructor."""
    n = 0; fails = 0
    for a in range(6, 121):
        num = build_NumL_a(a)
        for v in range(2, 31):
            M = (a - 1) // (v + 1)
            if M < 4:
                continue
            r = (a - 1) % (v + 1)
            tau = M + 1
            t1, t2, t3, t4, t5, t6 = terms6(a, tau, v)
            # (B2) vanishing classification
            if (t5 == 0) != (v <= M + r):
                fails += 1
                if fails <= 5:
                    print(f"  G11 B2 t5 FAIL a={a} v={v}")
            if (t6 == 0) != (v <= M + r - 1):
                fails += 1
                if fails <= 5:
                    print(f"  G11 B2 t6 FAIL a={a} v={v}")
            n += 2
            # (B1) component positivity
            P = prodr(tau * (v + 1) - j for j in range(4, a))
            Q3p = prodr(tau * v - i for i in range(0, 4))
            Q2p = prodr(tau * v - i for i in range(0, 3))
            R3p = prodr(tau * (v + 1) - j for j in range(1, 4))
            if P <= 0 or Q3p <= 0 or Q2p <= 0 or R3p <= 0 or (M - 2) * v + r <= 0:
                fails += 1
                if fails <= 5:
                    print(f"  G11 B1 sign FAIL a={a} v={v}")
            n += 5
            # (B3) five-term identity
            rhs = P * (4 * Q3p + 2 * (tau - 1) * tau * Q2p
                       + tau * R3p * ((M - 2) * v + r)) - 2 * t5 - t6
            if Num_at(num, tau, v) != rhs:
                fails += 1
                if fails <= 5:
                    print(f"  G11 B3 identity FAIL a={a} v={v}")
            n += 1
            # (B5) offset domination
            U5 = prodr(tau * v - i for i in range(0, a))
            U6 = prodr(tau * v - i for i in range(0, a - 1))
            if U5 != 0 and not (P * Q3p > U5):
                fails += 1
                if fails <= 5:
                    print(f"  G11 B5 P*Q3'>U5 FAIL a={a} v={v}")
            if U6 != 0 and not (P * Q2p > U6):
                fails += 1
                if fails <= 5:
                    print(f"  G11 B5 P*Q2'>U6 FAIL a={a} v={v}")
            n += 2
            # theorem statement: boundary positive
            if Num_at(num, tau, v) <= 0:
                fails += 1
                if fails <= 5:
                    print(f"  G11 BFP FAIL a={a} v={v}")
            n += 1
    return n, fails

@gate("G12_front_depth_theorem_end_to_end")
def g12():
    """THEOREM FRONT-DEPTH (universal, = Z-ROW + COLLAPSE + BFP):
    for all v >= 2, a >= 6 with M := (a-1)//(v+1):
        d_k(4,v) = 0 for all k <= M-4   [Z-ROW corollary]
        d_{M-3}(4,v) = NumL_a(M+1,v) > 0  [COLLAPSE + BFP]
    so the zero front of v at year a is exactly {0,...,M-4}
    (empty for M <= 3, where d_0(4,v) > 0 by SEED for a <= 4v+4).
    End-to-end check on the constructor via finite differences."""
    from math import comb
    n = 0; fails = 0
    for a in range(6, 81):
        num = build_NumL_a(a)
        for v in range(2, 26):
            M = (a - 1) // (v + 1)
            # zero window: d_k = 0 for k <= M-4 (empty when M <= 3)
            for k in range(0, max(M - 3, 0)):
                dk = sum((-1) ** (k - j) * comb(k, j) * Num_at(num, 4 + j, v)
                         for j in range(k + 1))
                if dk != 0:
                    fails += 1
                    if fails <= 5:
                        print(f"  G12 zero FAIL a={a} v={v} k={k}")
                n += 1
            # boundary nonzero (and equals Num(M+1) > 0)
            if M >= 4:
                k = M - 3
                dk = sum((-1) ** (k - j) * comb(k, j) * Num_at(num, 4 + j, v)
                         for j in range(k + 1))
                if dk != Num_at(num, M + 1, v) or dk <= 0:
                    fails += 1
                    if fails <= 5:
                        print(f"  G12 boundary FAIL a={a} v={v}")
                n += 1
            else:
                # M <= 3: front empty; d_0(4,v) = Num(4,v) > 0 by SEED
                if Num_at(num, 4, v) <= 0:
                    fails += 1
                    if fails <= 5:
                        print(f"  G12 M<=3 seed FAIL a={a} v={v}")
                n += 1
    return n, fails

@gate("G13_staircase_all_rows")
def g13():
    """THEOREM STAIRCASE (universal, = Z-ROW + BFP, row-generalized FRONT):
    for all v >= 2, a >= 6 with M := (a-1)//(v+1) >= 4, in the (t,k) plane:
      (i) d_k(t, v) = 0 for every t in [4, M] and k >= 0 with t+k <= M
          (zero triangle: Delta^k Num(t) only touches Num(t..t+k)
           which lies inside the Z-ROW window [4, M]);
      (ii) on the anti-diagonal t+k = M+1 (t in [4, M+1]):
           d_k(t, v) = NumL_a(M+1, v) > 0, CONSTANT in t
          (all terms vanish except the last: d_k(t) = Num(t+k) = Num(M+1)).
    The t=4 column is THEOREM FRONT-DEPTH; this gate checks all rows.
    Row t0 front = {0..M-t0} with depth M-t0+1 levels."""
    from math import comb
    n = 0; fails = 0
    for a in range(6, 61):
        num = build_NumL_a(a)
        for v in range(2, 21):
            M = (a - 1) // (v + 1)
            if M < 4:
                continue
            bnd = Num_at(num, M + 1, v)
            if bnd <= 0:
                fails += 1
                if fails <= 5:
                    print(f"  G13 boundary sign FAIL a={a} v={v}")
            n += 1
            for t0 in range(4, M + 2):
                for k in range(0, M - t0 + 1):
                    dk = sum((-1) ** (k - j) * comb(k, j)
                             * Num_at(num, t0 + j, v) for j in range(k + 1))
                    if dk != 0:
                        fails += 1
                        if fails <= 5:
                            print(f"  G13 zero FAIL a={a} v={v} t0={t0} k={k}")
                    n += 1
                k = M + 1 - t0
                dk = sum((-1) ** (k - j) * comb(k, j)
                         * Num_at(num, t0 + j, v) for j in range(k + 1))
                if dk != bnd:
                    fails += 1
                    if fails <= 5:
                        print(f"  G13 diagonal FAIL a={a} v={v} t0={t0}")
                n += 1
    return n, fails

def main():
    t0 = datetime.now(timezone.utc)
    print("verify_seed_theorem.py — SEED theorem (universal) fail-closed verifier")
    print("claim: forall v>=2, a>=6:  NumL_a(4,v) = 0  <=>  a >= 4v+5")
    print("claim: forall v>=2, a>=6, M=(a-1)//(v+1)>=4:  NumL_a(M+1,v) > 0 (BFP)")
    print("claim: front of v at year a = {0..M-4} exactly (FRONT-DEPTH)")
    print("claim: zero triangle t+k<=M + constant anti-diagonal t+k=M+1 (STAIRCASE)")
    print()
    for fn in [g1, g2, g3, g4, g5, g6, g7, g8, g9, g10, g11, g12, g13]:
        n, fails = fn()
        status = "PASS" if fails == 0 else f"FAIL ({fails})"
        print(f"[{fn.__name__}] {n} checks -> {status}")
    print()
    total = sum(c["checks"] for c in CHECKS.values())
    tfails = sum(c["failures"] for c in CHECKS.values())
    if FAILURES:
        print(f"RESULT: FAIL — gates {FAILURES}, {tfails} failing checks of {total}")
        sys.exit(1)
    t1 = datetime.now(timezone.utc)
    report = {
        "verifier": "verify_seed_theorem.py",
        "theorem": "SEED (universal): forall v>=2, a>=6: NumL_a(4,v)=0 <=> a>=4v+5",
        "grade": "theorem (universal, machine-corroborated proof)",
        "generated_utc": t1.isoformat(),
        "duration_seconds": round((t1 - t0).total_seconds(), 3),
        "total_checks": total,
        "gates": CHECKS,
        "result": "ALL GATES PASS",
    }
    outdir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
    os.makedirs(outdir, exist_ok=True)
    outpath = os.path.join(outdir, "seed_theorem_verification.json")
    with open(outpath, "w") as f:
        json.dump(report, f, indent=2)
    print(f"RESULT: ALL GATES PASS — {total} checks in {report['duration_seconds']}s")
    print(f"report: {outpath}")
    sys.exit(0)

if __name__ == "__main__":
    main()
