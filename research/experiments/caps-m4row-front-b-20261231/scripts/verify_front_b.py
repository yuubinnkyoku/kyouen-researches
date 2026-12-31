#!/usr/bin/env python3
"""verify_front_b.py — fail-closed verifier for THEOREM FRONT-B (full boundary positivity).

THEOREM FRONT-B (universal).  For all integers v >= 2 and a >= 6, let
    M := (a-1) // (v+1)      (so a-1 = M(v+1)+s with s in [0, v]).
Then
    NumL_a(M+1, v) > 0,
where NumL_a(t, v) is the m=4-row caps-constructor numerator (the 6-term
product sum below; identical object to the SEED-T kit constructor).

RELATION TO K8331 THEOREM BFP.  BFP (1815z lane, commit 397be95d) proves the
same inequality under the hypothesis M >= 4, via a 5-term identity and
offset-multiset domination.  This kit proves it with NO hypothesis on M:
  - for M >= 4 the proof below is an INDEPENDENT second proof (different
    identity, different domination argument), cross-validating BFP;
  - for M in {0, 1, 2} (t = M+1 in {1, 2, 3}, the pre-seed years
    a <= 3v+3) the result is NEW: BFP does not apply there, and the
    small-M analysis yields exact closed forms, notably
        Num(1, v) = 3(a-5) * v(v-1)(v-2) * PN        (M = 0, Case I).

PROOF SKELETON (each step machine-corroborated by a gate below).

(F1) Master identity.  Write N = t(v+1), tv = tv, and
       PN  = prod_{j=4}^{a-1} (N-j)          (a-4 consecutive integer factors)
       A   = (N-1)(N-2)(N-3)
       (x)_k = x(x-1)...(x-k+1)
     The six constructor terms satisfy t1 = PN*(tv)_4, t2 = (t-1)t*PN*(tv)_3,
     t3 = tv*A*PN, t4 = (t-a)t*A*PN, hence the exact identity
       Num(t) = PN*G - 2*t5 - t6,
       G = 4(tv)_4 + 2(t-1)t(tv)_3 - A*t*(2v+t-a).          [G1]
     At t = M+1 every PN factor is >= v+1-s >= 1, so PN > 0. [G2]

(F2) Trichotomy on q := M+s vs v (complete: tv-(a-1) = v-M-s).
     Case I   (q <= v-1, tv >= a):     t5, t6 have all factors > 0.
     Case IIb (q = v, tv = a-1):       t5 = 0, t6 = M(M+1)(a-1)!.
     Case IIa (q >= v+1, tv <= a-2):   t5 = t6 = 0.         [G4, G5]

(F3) Lemma G-POS: G > 0 at t = M+1 for every v >= 2, a >= 6.
     M = 0: G = v(v-1)(v-2)(2v+a-13) > 0 (M=0 forces v >= 5).
     M = 1: G = 2(2v)(2v-1)*B, B = 2(2v-2)^2-(2v+1)u, u := v-s in [0,v];
            B >= 6v^2-17v+8 > 0 for v >= 3; v = 2 forces s = 2, u = 0, B = 8.
     M = 2: G >= 4(3v)_4 > 0.
     M >= 3: all three G-summands positive (identity
            2v+t-a = -((M-2)v+s)).                          [G3]

(F4) Case IIa: Num = PN*G > 0 by G-POS.                     [G4]

(F5) Case IIb: PN = (a+M-4)!/M!, t6 = M(M+1)(a-1)!, so
     Num = PN*G - t6 > 0 iff G*prod_{i=a}^{a+M-4} i > M(M+1)*M! (M >= 4)
     resp. PN*G > t6 (all M).
     M = 0: t = 1 so t6 = 0 and t5 = 0 (tv = a-1 = v is a t5 factor);
       Num = PN*G with G = 3v(v-1)(v-2)(v-4) > 0 (a = v+1 >= 6 => v >= 5).
     M in {1,2,3}: G >= 4(tv)_4 = 4(a-1)(a-2)(a-3)(a-4) suffices, with
       exact requirement PN*4(tv)_4 > t6 and universal margins
       M=1: 4(a-3)(a-4) > 2;  M=2: 4(a-2)(a-3)(a-4) > 12;
       M=3: (a-1)(a-2)(a-3)(a-4) > 18   (all a >= 6).
     M >= 4: A >= M^6, t = M+1, (M-2)v+s = (M-1)v-M >= M(M-2) (v >= M),
       a >= M(M+1)+1 > M^2 so prod >= M^{2M-6}, M! <= M^{M-1}, whence
       G*prod >= M^{2M+1}(M+1)(M-2) > (M+1)M^M >= M(M+1)M!.   [G5]

(F6) Case I, M = 0 (a = s+1 <= v): t6 = 0 and
       Num = PN * v(v-1)(v-2) * 3(a-5)  > 0                  [G6]
     (exact; v >= 6 since a >= 6, a <= v).

(F7) Case I, M = 1 (a = v+s+2, u = v-s in [2, v]): t5 = PN*2v(2v-1)(u-1)u,
     t6 = 2*t5/(u-1), so Num = PN*4v(2v-1)*(B-u^2) with
       B - u^2 >= 5v^2-17v+8 > 0 for v >= 4;  v = 3 forces u = 2 (14 > 0).  [G7]

(F8) Case I, M = 2 (u in [3, v]): t5 = PN*3v(u-2)(u-1)u, t6 = 6*t5/(u-2),
     R5*W = 6v*u(u-1)(u+1) <= 6v*v(v-1)(v+1), G >= 4(3v)_4 >= 324v(v-1)^3,
       324v(v-1)^3 - 6v^2(v-1)(v+1) = 6v(v-1)(53v^2-109v+54) > 0 (v >= 2).  [G8]

(F9) Case I, M >= 3: t5 = PN*R5n/R5d with
       R5n = prod_{m=v-M-s}^{v-s} m  (M+1 factors), R5d = prod_{k=1}^{M-3}(tv+k),
     t6 = t5*M(M+1)/(v-M-s), so with Wn = 2(v-M-s)+M(M+1), Wd = v-M-s:
       Num*R5d*Wd = PN*(G*R5d*Wd - R5n*Wn),
       R5n <= v^{M+1}, R5d >= ((M+1)v)^{M-3}, W <= (M+1)^2  =>
       R5*W <= v^4 (M+1)^{5-M} <= 16 v^4,
       G >= A*t*((M-2)v+s) >= M^3(M+1)(M-2) v^4 >= 108 v^4 > 16 v^4.  [G9]

(F10) End-to-end grid on the constructor + sparse large instances. [G10]

(F11) Connection to the front statement (independent re-derivation of the
     K8331 chain on a small grid): Z-ROW Num(m,v) = 0 for m in [4, M],
     collapse d_{M-3} = Num(M+1), hence d_k(4,v) = 0 for k <= M-4 and
     d_{M-3}(4,v) > 0 — the zero front of v at year a is exactly
     {0..M-4} and the boundary difference is positive.  (k > M-3
     non-vanishing is NOT proved here; see K8331 for the open part.) [G11]

All arithmetic is exact integer arithmetic (standard library only).
Fail-closed: any gate failure => exit code 1, no report written.
"""
import json
import os
import sys
from datetime import datetime, timezone

FAILURES = []
CHECKS = {}


def prodr(xs):
    r = 1
    for x in xs:
        r *= x
    return r


def Num_prod(a, t, v):
    """6-term product form of the m=4-row constructor (same object as the
    SEED-T kit's build_NumL_a evaluated at t)."""
    N = t * (v + 1)
    tv = t * v
    t1 = prodr(N - j for j in range(4, a)) * prodr(tv - i for i in range(0, 4))
    t2 = ((t - 1) * t * prodr(N - j for j in range(4, a))
          * prodr(tv - i for i in range(0, 3)))
    t3 = tv * prodr(N - j for j in range(1, a))
    t4 = (t - a) * t * prodr(N - j for j in range(1, a))
    t5 = prodr(tv - i for i in range(0, a))
    t6 = (t - 1) * t * prodr(tv - i for i in range(0, a - 1))
    return 4 * t1 + 2 * t2 - 2 * t3 - t4 - 2 * t5 - t6


def build_NumL_a(a):
    """Exact m=4-row constructor as a t-polynomial with v-polynomial
    coefficients (independent evaluation path; same construction as the
    SEED-T kit)."""
    def _vadd(p, q):
        n = max(len(p), len(q))
        return [(p[i] if i < len(p) else 0) + (q[i] if i < len(q) else 0)
                for i in range(n)]

    def _vmul(p, q):
        new = [0] * (len(p) + len(q) - 1)
        for i, x in enumerate(p):
            for j, y in enumerate(q):
                new[i + j] += x * y
        return new

    def lin(c1, c0, j):
        return [[-j], [c1, c0]]

    NL = lambda j: lin(1, 1, j)
    TV = lambda i: lin(0, 1, i)
    T1 = [[0], [1]]
    Tm1 = [[-1], [1]]
    Tma = [[-a], [1]]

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
        return [_vadd(p[i] if i < len(p) else [0],
                      q[i] if i < len(q) else [0]) for i in range(n)]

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


def Num_poly(a, t, v):
    num = build_NumL_a(a)
    return sum(pval(num[j], v) * t ** j for j in range(len(num)))


def parts(a, t, v):
    """PN, G, t5, t6 and the raw constructor terms at (t, v)."""
    N = t * (v + 1)
    tv = t * v
    PN = prodr(N - j for j in range(4, a))
    A = (N - 1) * (N - 2) * (N - 3)
    tv4 = prodr(tv - i for i in range(0, 4))
    tv3 = prodr(tv - i for i in range(0, 3))
    G = 4 * tv4 + 2 * (t - 1) * t * tv3 - A * t * (2 * v + t - a)
    t1 = PN * tv4
    t2 = (t - 1) * t * PN * tv3
    t3 = tv * A * PN
    t4 = (t - a) * t * A * PN
    t5 = prodr(tv - i for i in range(0, a))
    t6 = (t - 1) * t * prodr(tv - i for i in range(0, a - 1))
    return PN, A, G, t1, t2, t3, t4, t5, t6


def msv(a, v):
    M = (a - 1) // (v + 1)
    s = (a - 1) - M * (v + 1)
    return M, s


def fact(n):
    r = 1
    for i in range(2, n + 1):
        r *= i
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


@gate("G1_master_identity_and_constructor")
def g1():
    """Master identity Num = PN*G - 2*t5 - t6, term factorizations
    t1 = PN*(tv)_4, t2 = (t-1)t*PN*(tv)_3, t3 = tv*A*PN, t4 = (t-a)t*A*PN,
    and equality with the polynomial constructor (independent path)."""
    n = 0
    fails = 0
    for a in range(6, 81):
        for v in range(2, 41):
            M, s = msv(a, v)
            for t in {1, 2, 3, 4, 7, M + 1, M + 2}:
                PN, A, G, t1, t2, t3, t4, t5, t6 = parts(a, t, v)
                num = Num_prod(a, t, v)
                if 4 * t1 + 2 * t2 - 2 * t3 - t4 - 2 * t5 - t6 != num:
                    fails += 1
                    if fails <= 5:
                        print(f"  G1 FAIL (6-term) a={a} t={t} v={v}")
                if PN * G - 2 * t5 - t6 != num:
                    fails += 1
                    if fails <= 5:
                        print(f"  G1 FAIL (master) a={a} t={t} v={v}")
                n += 1
    for a in range(6, 41):
        for v in range(2, 21):
            M, s = msv(a, v)
            for t in {1, 2, 3, M + 1, 7}:
                if Num_poly(a, t, v) != Num_prod(a, t, v):
                    fails += 1
                    if fails <= 5:
                        print(f"  G1 FAIL (poly) a={a} t={t} v={v}")
                n += 1
    return n, fails


@gate("G2_PN_positive_at_boundary")
def g2():
    """At t = M+1: s in [0, v], every PN factor >= 1, PN > 0."""
    n = 0
    fails = 0
    for a in range(6, 201):
        for v in range(2, 101):
            M, s = msv(a, v)
            if not (0 <= s <= v):
                fails += 1
                if fails <= 5:
                    print(f"  G2 FAIL (s range) a={a} v={v} s={s}")
            t = M + 1
            N = t * (v + 1)
            for j in range(4, a):
                if N - j < 1:
                    fails += 1
                    if fails <= 5:
                        print(f"  G2 FAIL (factor) a={a} v={v} j={j} N-j={N-j}")
                    break
            PN, A, G, t1, t2, t3, t4, t5, t6 = parts(a, t, v)
            if PN <= 0:
                fails += 1
                if fails <= 5:
                    print(f"  G2 FAIL (PN>0) a={a} v={v} PN={PN}")
            n += 1
    return n, fails


@gate("G3_lemma_G_POS")
def g3():
    """G > 0 at t = M+1 for all v >= 2, a >= 6, with per-M certificates."""
    n = 0
    fails = 0
    for a in range(6, 151):
        for v in range(2, 81):
            M, s = msv(a, v)
            t = M + 1
            PN, A, G, t1, t2, t3, t4, t5, t6 = parts(a, t, v)
            tv = t * v
            u = v - s
            if M == 0:
                if a != s + 1:
                    fails += 1
                    print(f"  G3 FAIL (M0 a=s+1) a={a} v={v}")
                gclosed = v * (v - 1) * (v - 2) * (2 * v + a - 13)
                if G != gclosed:
                    fails += 1
                    if fails <= 5:
                        print(f"  G3 FAIL (M0 closed) a={a} v={v}")
                if v < 5:
                    fails += 1
                    print(f"  G3 FAIL (M0 v>=5) a={a} v={v}")
                if gclosed <= 0:
                    fails += 1
                    if fails <= 5:
                        print(f"  G3 FAIL (M0 pos) a={a} v={v}")
            elif M == 1:
                if a != v + s + 2:
                    fails += 1
                    print(f"  G3 FAIL (M1 a) a={a} v={v}")
                B = 2 * (2 * v - 2) ** 2 - (2 * v + 1) * u
                if G != 2 * (2 * v) * (2 * v - 1) * B:
                    fails += 1
                    if fails <= 5:
                        print(f"  G3 FAIL (M1 closed) a={a} v={v}")
                if v >= 3:
                    if B < 6 * v * v - 17 * v + 8:
                        fails += 1
                        print(f"  G3 FAIL (M1 bound) a={a} v={v}")
                    if 6 * v * v - 17 * v + 8 <= 0:
                        fails += 1
                        print(f"  G3 FAIL (M1 cert) v={v}")
                else:
                    if u != 0 or B != 8:
                        fails += 1
                        print(f"  G3 FAIL (M1 v=2) a={a} v={v} u={u} B={B}")
            elif M == 2:
                tv4 = prodr(tv - i for i in range(0, 4))
                if G < 4 * tv4 or tv4 <= 0:
                    fails += 1
                    if fails <= 5:
                        print(f"  G3 FAIL (M2) a={a} v={v}")
            else:
                if 2 * v + t - a != -((M - 2) * v + s):
                    fails += 1
                    print(f"  G3 FAIL (identity) a={a} v={v}")
                tv4 = prodr(tv - i for i in range(0, 4))
                tv3 = prodr(tv - i for i in range(0, 3))
                if tv4 <= 0 or tv3 <= 0 or A <= 0 or (M - 2) * v + s <= 0:
                    fails += 1
                    if fails <= 5:
                        print(f"  G3 FAIL (M>=3 summands) a={a} v={v}")
            if G <= 0:
                fails += 1
                if fails <= 5:
                    print(f"  G3 FAIL (G>0) a={a} v={v} M={M} G={G}")
            n += 1
    return n, fails


@gate("G4_case_IIa")
def g4():
    """Case IIa (M+s >= v+1): t5 = 0, t6 = 0, Num = PN*G > 0."""
    n = 0
    fails = 0
    for a in range(6, 201):
        for v in range(2, 101):
            M, s = msv(a, v)
            if M + s >= v + 1:
                t = M + 1
                PN, A, G, t1, t2, t3, t4, t5, t6 = parts(a, t, v)
                num = Num_prod(a, t, v)
                if t5 != 0 or t6 != 0:
                    fails += 1
                    if fails <= 5:
                        print(f"  G4 FAIL (vanish) a={a} v={v} t5={t5} t6={t6}")
                if num != PN * G:
                    fails += 1
                    if fails <= 5:
                        print(f"  G4 FAIL (Num=PN*G) a={a} v={v}")
                if num <= 0:
                    fails += 1
                    if fails <= 5:
                        print(f"  G4 FAIL (Num>0) a={a} v={v} num={num}")
                n += 1
    return n, fails


@gate("G5_case_IIb")
def g5():
    """Case IIb (M+s = v): exact t6/PN + domination certificates."""
    n = 0
    fails = 0
    for a in range(6, 201):
        for v in range(2, 101):
            M, s = msv(a, v)
            if M + s == v:
                t = M + 1
                PN, A, G, t1, t2, t3, t4, t5, t6 = parts(a, t, v)
                num = Num_prod(a, t, v)
                if t5 != 0:
                    fails += 1
                    if fails <= 5:
                        print(f"  G5 FAIL (t5=0) a={a} v={v}")
                if t6 != M * (M + 1) * fact(a - 1):
                    fails += 1
                    if fails <= 5:
                        print(f"  G5 FAIL (t6) a={a} v={v}")
                if PN != fact(a + M - 4) // fact(M):
                    fails += 1
                    if fails <= 5:
                        print(f"  G5 FAIL (PN) a={a} v={v}")
                if num != PN * G - t6 or num <= 0:
                    fails += 1
                    if fails <= 5:
                        print(f"  G5 FAIL (num) a={a} v={v}")
                if PN * G <= t6:
                    fails += 1
                    if fails <= 5:
                        print(f"  G5 FAIL (PN*G>t6) a={a} v={v}")
                tv = t * v
                if tv != a - 1:
                    fails += 1
                    print(f"  G5 FAIL (tv=a-1) a={a} v={v}")
                if M == 0:
                    # t = 1: t6 = 0, t5 = 0 (tv = v = a-1 is a t5 factor)
                    if t6 != 0 or t5 != 0:
                        fails += 1
                        print(f"  G5 FAIL (M0 vanish) a={a} v={v}")
                    if v < 5:
                        fails += 1
                        print(f"  G5 FAIL (M0 v>=5) a={a} v={v}")
                    if G != v * (v - 1) * (v - 2) * (2 * v + a - 13) or G <= 0:
                        fails += 1
                        print(f"  G5 FAIL (M0 G) a={a} v={v}")
                else:
                    tv4 = prodr(tv - i for i in range(0, 4))
                    if G < 4 * tv4:
                        fails += 1
                        print(f"  G5 FAIL (M123 G) a={a} v={v}")
                    if PN * 4 * tv4 <= t6:
                        fails += 1
                        print(f"  G5 FAIL (M123 margin) a={a} v={v} M={M}")
                    # universal algebraic margins (a >= 6)
                    if M == 1 and 4 * (a - 3) * (a - 4) <= 2:
                        fails += 1
                        print(f"  G5 FAIL (M1 cert) a={a} v={v}")
                    if M == 2 and 4 * (a - 2) * (a - 3) * (a - 4) <= 12:
                        fails += 1
                        print(f"  G5 FAIL (M2 cert) a={a} v={v}")
                    if M == 3 and (a - 1) * (a - 2) * (a - 3) * (a - 4) <= 18:
                        fails += 1
                        print(f"  G5 FAIL (M3 cert) a={a} v={v}")
                if M >= 4:
                    N = t * (v + 1)
                    if A < M ** 6:
                        fails += 1
                        print(f"  G5 FAIL (A>=M^6) a={a} v={v}")
                    if v < M:
                        fails += 1
                        print(f"  G5 FAIL (v>=M) a={a} v={v}")
                    if (M - 1) * v - M < M * (M - 2):
                        fails += 1
                        print(f"  G5 FAIL ((M-1)v-M) a={a} v={v}")
                    if 2 * v + t - a != -((M - 2) * v + s):
                        fails += 1
                        print(f"  G5 FAIL (identity) a={a} v={v}")
                    if (M - 2) * v + s != (M - 1) * v - M:
                        fails += 1
                        print(f"  G5 FAIL (q=v rewrite) a={a} v={v}")
                    if a < M * M + 1:
                        fails += 1
                        print(f"  G5 FAIL (a>M^2) a={a} v={v}")
                    prodf = prodr(range(a, a + M - 3))
                    if prodf < M ** (2 * M - 6):
                        fails += 1
                        print(f"  G5 FAIL (prod) a={a} v={v}")
                    if fact(M) > M ** (M - 1):
                        fails += 1
                        print(f"  G5 FAIL (M!) a={a} v={v}")
                    if M ** (M + 1) * (M - 2) <= 1:
                        fails += 1
                        print(f"  G5 FAIL (final) a={a} v={v}")
                    if G * prodf <= M * (M + 1) * fact(M):
                        fails += 1
                        print(f"  G5 FAIL (G*prod exact) a={a} v={v}")
                n += 1
    # structural: M^{M+1}(M-2) > 1 for all M >= 4 (grid)
    for M in range(4, 501):
        if M ** (M + 1) * (M - 2) <= 1:
            fails += 1
            print(f"  G5 FAIL (final grid) M={M}")
        n += 1
    return n, fails


@gate("G6_caseI_M0_exact_form")
def g6():
    """Case I, M=0: Num = PN*v(v-1)(v-2)*3(a-5) exactly, all factors > 0."""
    n = 0
    fails = 0
    for a in range(6, 301):
        for v in range(2, 301):
            M, s = msv(a, v)
            if M == 0 and M + s <= v - 1:
                t = 1
                PN, A, G, t1, t2, t3, t4, t5, t6 = parts(a, t, v)
                num = Num_prod(a, t, v)
                if a != s + 1 or a > v:
                    fails += 1
                    print(f"  G6 FAIL (a=s+1<=v) a={a} v={v}")
                if t6 != 0:
                    fails += 1
                    print(f"  G6 FAIL (t6=0) a={a} v={v}")
                if t5 != PN * (v - s) * v * (v - 1) * (v - 2):
                    fails += 1
                    if fails <= 5:
                        print(f"  G6 FAIL (t5) a={a} v={v}")
                if num != PN * v * (v - 1) * (v - 2) * 3 * (a - 5):
                    fails += 1
                    if fails <= 5:
                        print(f"  G6 FAIL (exact) a={a} v={v}")
                if PN <= 0 or v * (v - 1) * (v - 2) <= 0 or a - 5 <= 0:
                    fails += 1
                    if fails <= 5:
                        print(f"  G6 FAIL (pos) a={a} v={v}")
                if num <= 0:
                    fails += 1
                    if fails <= 5:
                        print(f"  G6 FAIL (Num>0) a={a} v={v}")
                n += 1
    return n, fails


@gate("G7_caseI_M1_exact_form")
def g7():
    """Case I, M=1: Num = PN*4v(2v-1)*(B-u^2), B-u^2 > 0 certified."""
    n = 0
    fails = 0
    for a in range(6, 301):
        for v in range(2, 301):
            M, s = msv(a, v)
            if M == 1 and M + s <= v - 1:
                t = 2
                u = v - s
                PN, A, G, t1, t2, t3, t4, t5, t6 = parts(a, t, v)
                num = Num_prod(a, t, v)
                B = 2 * (2 * v - 2) ** 2 - (2 * v + 1) * u
                if a != v + s + 2 or not (2 <= u <= v):
                    fails += 1
                    print(f"  G7 FAIL (params) a={a} v={v} u={u}")
                if t5 != PN * 2 * v * (2 * v - 1) * (u - 1) * u:
                    fails += 1
                    if fails <= 5:
                        print(f"  G7 FAIL (t5) a={a} v={v}")
                if t6 * (u - 1) != 2 * t5:
                    fails += 1
                    if fails <= 5:
                        print(f"  G7 FAIL (t6) a={a} v={v}")
                if num != PN * 4 * v * (2 * v - 1) * (B - u * u):
                    fails += 1
                    if fails <= 5:
                        print(f"  G7 FAIL (exact) a={a} v={v}")
                if v >= 4:
                    if B - u * u < 5 * v * v - 17 * v + 8:
                        fails += 1
                        print(f"  G7 FAIL (bound) a={a} v={v}")
                    if 5 * v * v - 17 * v + 8 <= 0:
                        fails += 1
                        print(f"  G7 FAIL (cert) v={v}")
                else:
                    if v != 3 or u != 2 or B - u * u != 14:
                        fails += 1
                        print(f"  G7 FAIL (v=3) a={a} v={v} u={u}")
                if num <= 0:
                    fails += 1
                    if fails <= 5:
                        print(f"  G7 FAIL (Num>0) a={a} v={v}")
                n += 1
    # structural: 5v^2-17v+8 > 0 for v >= 4 (grid + monotonicity certificate)
    for v in range(4, 200001):
        if 5 * v * v - 17 * v + 8 <= 0:
            fails += 1
            print(f"  G7 FAIL (grid) v={v}")
        n += 1
    if 10 * 4 - 17 <= 0:
        fails += 1
        print("  G7 FAIL (monotonic certificate)")
    n += 1
    return n, fails


@gate("G8_caseI_M2_domination")
def g8():
    """Case I, M=2: R5*W = 6v*u(u-1)(u+1), G >= 324v(v-1)^3, final
    53v^2-109v+54 > 0."""
    n = 0
    fails = 0
    for a in range(6, 301):
        for v in range(2, 301):
            M, s = msv(a, v)
            if M == 2 and M + s <= v - 1:
                t = 3
                u = v - s
                PN, A, G, t1, t2, t3, t4, t5, t6 = parts(a, t, v)
                num = Num_prod(a, t, v)
                if not (3 <= u <= v):
                    fails += 1
                    print(f"  G8 FAIL (u range) a={a} v={v} u={u}")
                if t5 != PN * 3 * v * (u - 2) * (u - 1) * u:
                    fails += 1
                    if fails <= 5:
                        print(f"  G8 FAIL (t5) a={a} v={v}")
                if t6 * (u - 2) != 6 * t5:
                    fails += 1
                    if fails <= 5:
                        print(f"  G8 FAIL (t6) a={a} v={v}")
                R5W = 6 * v * u * (u - 1) * (u + 1)
                if num != PN * (G - R5W):
                    fails += 1
                    if fails <= 5:
                        print(f"  G8 FAIL (exact) a={a} v={v}")
                tv4 = prodr(3 * v - i for i in range(0, 4))
                if G < 4 * tv4:
                    fails += 1
                    print(f"  G8 FAIL (G>=4(tv)_4) a={a} v={v}")
                if 4 * tv4 < 324 * v * (v - 1) ** 3:
                    fails += 1
                    print(f"  G8 FAIL (tv4 bound) a={a} v={v}")
                if R5W > 6 * v * v * (v - 1) * (v + 1):
                    fails += 1
                    print(f"  G8 FAIL (R5W bound) a={a} v={v}")
                if 324 * v * (v - 1) ** 3 - 6 * v * v * (v - 1) * (v + 1) <= 0:
                    fails += 1
                    print(f"  G8 FAIL (final) v={v}")
                if num <= 0:
                    fails += 1
                    if fails <= 5:
                        print(f"  G8 FAIL (Num>0) a={a} v={v}")
                n += 1
    # structural: 53v^2-109v+54 > 0 for v >= 2 (grid + certificates:
    # value 48 at v=2, derivative 106v-109 >= 103 > 0)
    for v in range(2, 200001):
        if 53 * v * v - 109 * v + 54 <= 0:
            fails += 1
            print(f"  G8 FAIL (grid) v={v}")
        n += 1
    if 53 * 4 - 109 * 2 + 54 != 48 or 106 * 2 - 109 != 103:
        fails += 1
        print("  G8 FAIL (certificate)")
    n += 1
    return n, fails


@gate("G9_caseI_Mge3_domination")
def g9():
    """Case I, M >= 3: rational R5 = R5n/R5d, W = Wn/Wd, cross-multiplied
    exact identity + bound chain G >= 108 v^4 > 16 v^4 >= R5*W."""
    n = 0
    fails = 0
    for a in range(6, 201):
        for v in range(2, 101):
            M, s = msv(a, v)
            if M >= 3 and M + s <= v - 1:
                t = M + 1
                tv = t * v
                PN, A, G, t1, t2, t3, t4, t5, t6 = parts(a, t, v)
                num = Num_prod(a, t, v)
                R5n = prodr(range(v - M - s, v - s + 1))
                R5d = prodr(range(tv + 1, tv + M - 2))
                Wd = v - M - s
                Wn = 2 * Wd + M * (M + 1)
                if t5 * R5d != PN * R5n:
                    fails += 1
                    if fails <= 5:
                        print(f"  G9 FAIL (t5) a={a} v={v}")
                if t6 * Wd != M * (M + 1) * t5:
                    fails += 1
                    if fails <= 5:
                        print(f"  G9 FAIL (t6) a={a} v={v}")
                if num * R5d * Wd != PN * (G * R5d * Wd - R5n * Wn):
                    fails += 1
                    if fails <= 5:
                        print(f"  G9 FAIL (cross) a={a} v={v}")
                if R5n > v ** (M + 1):
                    fails += 1
                    print(f"  G9 FAIL (R5n) a={a} v={v}")
                if R5d < ((M + 1) * v) ** (M - 3):
                    fails += 1
                    print(f"  G9 FAIL (R5d) a={a} v={v}")
                if Wn > (M + 1) ** 2 * Wd:
                    fails += 1
                    print(f"  G9 FAIL (W) a={a} v={v}")
                if R5n * Wn > 16 * v ** 4 * R5d * Wd:
                    fails += 1
                    print(f"  G9 FAIL (R5W<=16v^4) a={a} v={v}")
                if 2 * v + t - a != -((M - 2) * v + s):
                    fails += 1
                    print(f"  G9 FAIL (identity) a={a} v={v}")
                if G < M ** 3 * (M + 1) * (M - 2) * v ** 4:
                    fails += 1
                    print(f"  G9 FAIL (G bound) a={a} v={v}")
                if M ** 3 * (M + 1) * (M - 2) < 108:
                    fails += 1
                    print(f"  G9 FAIL (108) M={M}")
                if num <= 0:
                    fails += 1
                    if fails <= 5:
                        print(f"  G9 FAIL (Num>0) a={a} v={v}")
                n += 1
    return n, fails


@gate("G10_end_to_end_boundary_positivity")
def g10():
    """Num(M+1, v) > 0 on the constructor: dense + sparse grids.  For
    M >= 4 instances this is a direct cross-check of K8331 BFP."""
    n = 0
    fails = 0
    for a in range(6, 201):
        for v in range(2, 101):
            M, s = msv(a, v)
            num = Num_prod(a, M + 1, v)
            if num <= 0:
                fails += 1
                if fails <= 5:
                    print(f"  G10 FAIL a={a} v={v} M={M} num={num}")
            n += 1
    for a in [400, 700, 1000, 2000, 5000]:
        for v in [200, 350, 500, 1000, 2500, 6000]:
            M, s = msv(a, v)
            num = Num_prod(a, M + 1, v)
            if num <= 0:
                fails += 1
                print(f"  G10 FAIL (sparse) a={a} v={v} M={M}")
            n += 1
    return n, fails


@gate("G11_front_connection_ZROW_collapse")
def g11():
    """Independent re-derivation of the front chain on a small grid:
    Z-ROW Num(m,v)=0 for m in [4,M]; d_k = 0 for k <= M-4;
    d_{M-3} = Num(M+1) > 0 (collapse via finite differences)."""
    n = 0
    fails = 0
    for a in range(6, 61):
        for v in range(2, 21):
            M, s = msv(a, v)
            for m in range(4, M + 1):
                if Num_prod(a, m, v) != 0:
                    fails += 1
                    if fails <= 5:
                        print(f"  G11 FAIL (Z-ROW) a={a} v={v} m={m}")
                n += 1
            if M >= 4:
                # d_k(4,v) via finite differences of Num(4), ..., Num(4+k)
                prev = [Num_prod(a, 4 + j, v) for j in range(0, M - 2)]
                for k in range(0, M - 3):
                    d = 0
                    cur = prev
                    for _ in range(k):
                        cur = [cur[i + 1] - cur[i] for i in range(len(cur) - 1)]
                    d = cur[0]
                    if d != 0:
                        fails += 1
                        if fails <= 5:
                            print(f"  G11 FAIL (d_k=0) a={a} v={v} k={k}")
                    n += 1
                cur = prev
                for _ in range(M - 3):
                    cur = [cur[i + 1] - cur[i] for i in range(len(cur) - 1)]
                d = cur[0]
                if d != Num_prod(a, M + 1, v):
                    fails += 1
                    if fails <= 5:
                        print(f"  G11 FAIL (collapse) a={a} v={v}")
                if d <= 0:
                    fails += 1
                    if fails <= 5:
                        print(f"  G11 FAIL (d>0) a={a} v={v}")
                n += 1
    return n, fails


def main():
    t0 = datetime.now(timezone.utc)
    print("verify_front_b.py — FRONT-B (full boundary positivity) fail-closed verifier")
    print("claim: forall v>=2, a>=6 (M=(a-1)//(v+1), ANY M>=0):  NumL_a(M+1,v) > 0")
    print("       (M>=4 slice = independent cross-check of K8331 THEOREM BFP;")
    print("        M in {0,1,2} pre-seed slice is new)")
    print()
    for fn in [g1, g2, g3, g4, g5, g6, g7, g8, g9, g10, g11]:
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
        "verifier": "verify_front_b.py",
        "theorem": ("FRONT-B (universal): forall v>=2, a>=6 with M=(a-1)//(v+1) "
                    "(no restriction on M): NumL_a(M+1,v) > 0"),
        "grade": "theorem (universal, machine-corroborated proof)",
        "relation_to_k8331_bfp": ("M>=4 slice independently re-proved (cross-check of "
                                  "K8331 THEOREM BFP, different route); M in {0,1,2} "
                                  "pre-seed slice new beyond K8331"),
        "generated_utc": t1.isoformat(),
        "duration_seconds": round((t1 - t0).total_seconds(), 3),
        "total_checks": total,
        "gates": CHECKS,
        "result": "ALL GATES PASS",
    }
    outdir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "output")
    outdir = os.path.normpath(outdir)
    os.makedirs(outdir, exist_ok=True)
    outpath = os.path.join(outdir, "front_b_verification.json")
    with open(outpath, "w") as f:
        json.dump(report, f, indent=2)
    print(f"RESULT: ALL GATES PASS — {total} checks in {report['duration_seconds']}s")
    print(f"report: {outpath}")
    sys.exit(0)


if __name__ == "__main__":
    main()
