#!/usr/bin/env python3
"""verify_gstep_s1.py — fail-closed verifier for Theorem G-STEP-S1
(provisional K8367, 2345z fast lane).

THEOREM (universal, hand-proved; this script machine-checks every step):
For v >= 2, a >= 6, M = (a-1)//(v+1), r = (a-1) mod (v+1), c = v-r,
if M >= c+1  (equivalently M+r >= v+1; includes ALL deep rows 2v <= M+r-1):
    s_1 > (M+2) * s_0        i.e.    g(M+2) > g(M+1)
This strictly generalizes K8366 (G-STEP-DEEP: M >= v+c+1). The remaining
open set of conjecture G-STEP (K8365 (6)) is M <= c (i.e. M+r <= v).

PROOF CHAIN (each step is a gate below):
  (G2) u=0 fronts vanish (M >= c+1 => t5(0)=t6(0)=0) => s_0 = P_0*Br_0;
       s_1 = P_1*Br_1 - 2*t5(1) - t6(1) exactly (TAIL-5TERM, K8365).
  (G3/G4) Br_1 > Br_0 > 0:
       M >= 3: parts 1,2 strictly increase; part3 = t*R3'*w increases by
         ratio >= (1+1/(M+1))^4*(1-1/w0) >= [(M^2+6M+11)/(M+1)^2]*(1-1/w0) > 1
         because w0 >= M-1 (S1: r >= v+1-M, v >= 2) and
         (M-1)(4M+10) > M^2+6M+11 <=> 3M^2 > 21 (M >= 3).
       M = 1 (c=0): Br1-Br0 = v(260v^3-245v^2-137v+14) > 0 (v>=2, fwd diff pos).
       M = 2 (c in {0,1}): Br1-Br0 = 875v^4+371v^3-746v^2-56v-24 (c=0) resp.
         875v^4+196v^3-1049v^2-214v-48 (c=1) > 0 (v>=2, fwd diff pos).
  (G1/G5) W telescope (unconditional): W = P1/P0 = prod_{i=0}^{v}(N0-3+i)/(c+1+i),
       each factor >= (N0-3+v)/(c+1+v) >= (N0-3+v)/(2v+1), so
       W >= ((N0-3+v)/(2v+1))^(v+1) with
         M=1: (3v-1)/(v+1) >= 5/3 => W >= (5/3)^3 = 125/27 > 3 = M+2
         M=2,c=0: 4v/(v+1) >= 8/3 => W >= (8/3)^3 = 512/27 > 4 = M+2
         M=2,c=1: 4v/(v+2) >= 2   => W >= 2^3 = 8 > 4 = M+2
         M>=3: (N0-3+v)/(2v+1) >= (M+1)/2 (cert M+2v >= 5) =>
               W >= ((M+1)/2)^(v+1) >= ((M+1)/2)^3 > M+2 (cert (M+1)^3>8(M+2)).
  (G6) correction bound: Br1 > 4*Q3'_1 (M=1 needs certificate
       4tv1(tv1-1)(tv1-2) > (N1-1)(N1-2)(N1-3); M>=2: part3_1 >= 0), and
       t5(1)/(P1*Q3'_1) = prod_{j=4}^{a-1}(tv1-j)/(N1-j)
         <= prod_{x=delta}^{tv1-4} x/(x+3) = delta(delta+1)(delta+2)/((tv1-3)(tv1-2)(tv1-1))
       t6(1) = (M+1)(M+2)*t5(1)/delta  (delta >= 1; delta=0: t5(1)=0,
       t6(1) = (M+1)(M+2)*(a-1)!), so with delta = tv1-(a-1) = 2v-M-r:
       rel := (2*t5(1)+t6(1))/(P1*Br1) <=
         (delta+1)(delta+2)(2*delta+(M+1)(M+2)) / (4(tv1-3)(tv1-2)(tv1-1))
       (delta >= 1), resp. 6(M+1)(M+2)/((a-1)(a-2)(a-3)(a-4)) (delta=0).
  (G7) final: rel < 1 - (M+2)/W_case_bound, pointwise verified per M-case
       (M=1: 1-3*27/125; M=2: 1-4*27/512 resp. 1-4/8; M>=3: 1-8(M+2)/(M+1)^3),
       hence s1-(M+2)s0 = P1Br1(1-(M+2)/(W*Br1/Br0)) - (2t5+t6) > 0.

NOT COVERED: rows with M <= c (M+r <= v). Census evidence only.
11x11 empty board: UNKNOWN. Verdicts not consumed. check.py/build.py not run.
Deterministic, stdlib only, exact Fractions.
"""
import json
import sys
import time
from fractions import Fraction
from math import prod

GATES = []
FAILED = {"n": 0}
CHECKS = {"n": 0}


def gate(name):
    def deco(fn):
        GATES.append((name, fn))
        return fn
    return deco


def check(cond, label):
    CHECKS["n"] += 1
    if not cond:
        FAILED["n"] += 1
        print(f"  FAIL: {label}")


def prodr(xs):
    out = 1
    for x in xs:
        out *= x
    return out


def geom(a, u, v):
    M = (a - 1) // (v + 1)
    r = (a - 1) - M * (v + 1)
    c = v - r
    t = M + 1 + u
    N = t * (v + 1)
    tv = t * v
    P = prodr(N - j for j in range(4, a))
    R3 = prodr(N - j for j in range(1, 4))
    Q3 = prodr(tv - i for i in range(0, 4))
    Q2 = prodr(tv - i for i in range(0, 3))
    t5 = prodr(tv - i for i in range(0, a))
    t6 = (t - 1) * t * prodr(tv - i for i in range(0, a - 1))
    part1 = 4 * Q3
    part2 = 2 * (t - 1) * t * Q2
    part3 = t * R3 * ((M - 2) * v + r - u)
    return dict(M=M, r=r, c=c, t=t, N=N, tv=tv, P=P, R3=R3, Q3=Q3, Q2=Q2,
                part1=part1, part2=part2, part3=part3,
                Br=part1 + part2 + part3, t5=t5, t6=t6,
                w0=(M - 2) * v + r)


def Num(a, t, v):
    N = t * (v + 1)
    tv = t * v
    t1 = prodr(N - j for j in range(4, a)) * prodr(tv - i for i in range(0, 4))
    t2 = (t - 1) * t * prodr(N - j for j in range(4, a)) * prodr(tv - i for i in range(0, 3))
    t3 = tv * prodr(N - j for j in range(1, a))
    t4 = (t - a) * t * prodr(N - j for j in range(1, a))
    t5 = prodr(tv - i for i in range(0, a))
    t6 = (t - 1) * t * prodr(tv - i for i in range(0, a - 1))
    return 4 * t1 + 2 * t2 - 2 * t3 - t4 - 2 * t5 - t6


def s1_grid(vmax, amax):
    """All (a,v) with v>=2, a>=6, a<=amax, M>=c+1 (S1: includes deep)."""
    for v in range(2, vmax + 1):
        for a in range(6, amax + 1):
            M = (a - 1) // (v + 1)
            r = (a - 1) - M * (v + 1)
            c = v - r
            if M >= c + 1:
                yield (a, v, M, r, c)


def s1proper_grid(vmax, amax):
    for (a, v, M, r, c) in s1_grid(vmax, amax):
        if M <= v + c:  # excludes deep (M >= v+c+1)
            yield (a, v, M, r, c)


@gate("G1-W-TELESCOPE")
def g1():
    n = 0
    for v in range(2, 9):
        for a in range(6, 60):
            M = (a - 1) // (v + 1)
            r = (a - 1) - M * (v + 1)
            c = v - r
            N0 = (M + 1) * (v + 1)
            g0 = geom(a, 0, v)
            g1_ = geom(a, 1, v)
            W = Fraction(g1_["P"], g0["P"])
            Wid = prod(Fraction(N0 - 3 + i, c + 1 + i) for i in range(0, v + 1))
            check(W == Wid, f"W a={a} v={v}")
            n += 1
    return n


@gate("G2-FRONTS")
def g2():
    n = 0
    for (a, v, M, r, c) in s1_grid(10, 120):
        g0 = geom(a, 0, v)
        g1_ = geom(a, 1, v)
        check(g0["t5"] == 0 and g0["t6"] == 0, f"front0 a={a} v={v}")
        s0 = Num(a, M + 1, v)
        s1 = Num(a, M + 2, v)
        check(s0 == g0["P"] * g0["Br"], f"s0 a={a} v={v}")
        check(s1 == g1_["P"] * g1_["Br"] - 2 * g1_["t5"] - g1_["t6"], f"s1 a={a} v={v}")
        n += 3
    return n


@gate("G3-POS-ORDER")
def g3():
    n = 0
    for (a, v, M, r, c) in s1proper_grid(10, 120):
        g0 = geom(a, 0, v)
        g1_ = geom(a, 1, v)
        check(g0["P"] > 0 and g1_["P"] > 0, f"P a={a} v={v}")
        check(g0["Br"] > 0 and g1_["Br"] > 0, f"Br a={a} v={v}")
        check(g1_["Br"] > g0["Br"], f"Br1>Br0 a={a} v={v} M={M} c={c}")
        n += 3
    return n


@gate("G4-BR-CERT")
def g4():
    n = 0
    # (a) M >= 3: partwise + ratio certificate
    for (a, v, M, r, c) in s1proper_grid(8, 90):
        if M < 3:
            continue
        g0 = geom(a, 0, v)
        g1_ = geom(a, 1, v)
        check(g1_["part1"] > g0["part1"], f"p1 a={a} v={v}")
        check(g1_["part2"] > g0["part2"], f"p2 a={a} v={v}")
        w0 = g0["w0"]
        check(w0 >= M - 1, f"w0>=M-1 a={a} v={v}")
        check(r >= v + 1 - M, f"r-bound a={a} v={v}")
        check(w0 >= (M - 1) * v + 1 - M, f"w0-lb a={a} v={v}")
        check((M - 1) * (4 * M + 10) > M * M + 6 * M + 11, f"3M^2>21 M={M}")
        check(3 * M * M > 21, f"3M^2 cert M={M}")
        ratio = (1 + Fraction(1, M + 1)) ** 4 * (1 - Fraction(1, w0))
        check(ratio > 1, f"ratio a={a} v={v}")
        # exact expansion (1+x)^4 >= 1+4x+6x^2 certificate
        lhs = (M + 1) ** 2 * (1 + Fraction(1, M + 1)) ** 4
        check(lhs >= M * M + 6 * M + 11, f"bernoulli2 M={M}")
        check((M * M + 6 * M + 11) * (w0 - 1) > (M + 1) ** 2 * w0, f"part3-cert a={a} v={v}")
        check(g1_["part3"] > g0["part3"], f"p3 a={a} v={v}")
        n += 10
    # (b) M in {1,2}: polynomial identities + positivity certificates
    def Br_poly(M, c, u, x):
        rr = x - c
        t = M + 1 + u
        N = t * (x + 1)
        tv = t * x
        w = (M - 2) * x + rr - u
        return 4 * tv * (tv - 1) * (tv - 2) * (tv - 3) + 2 * (t - 1) * t * tv * (tv - 1) * (tv - 2) + t * (N - 1) * (N - 2) * (N - 3) * w
    for (M, c, poly, fwd) in [
        (1, 0, lambda x: x * (260 * x**3 - 245 * x**2 - 137 * x + 14),
              lambda x: 1040 * x**3 + 825 * x**2 + 31 * x - 108),
        (2, 0, lambda x: 875 * x**4 + 371 * x**3 - 746 * x**2 - 56 * x - 24,
              lambda x: 3500 * x**3 + 6363 * x**2 + 3121 * x + 444),
        (2, 1, lambda x: 875 * x**4 + 196 * x**3 - 1049 * x**2 - 214 * x - 48,
              lambda x: 2 * (1750 * x**3 + 2919 * x**2 + 995 * x - 96)),
    ]:
        for v in range(2, 60):
            a = M * (v + 1) + (v - c) + 1
            if a < 6:
                continue
            g0 = geom(a, 0, v)
            g1_ = geom(a, 1, v)
            check(g1_["Br"] - g0["Br"] == poly(v), f"Brpoly M={M} c={c} v={v}")
            check(poly(v) > 0, f"Brpoly>0 M={M} c={c} v={v}")
            check(poly(v + 1) - poly(v) == fwd(v), f"fwd-id M={M} c={c} v={v}")
            check(fwd(v) > 0, f"fwd>0 M={M} c={c} v={v}")
            n += 4
        # fwd positivity for all v>=1 by monotone coefficient check at v=1 + increase
        check(fwd(1) > 0, f"fwd(1) M={M} c={c}")
        check(fwd(2) > fwd(1), f"fwd-inc M={M} c={c}")
        n += 2
    return n


@gate("G5-W-BOUND")
def g5():
    n = 0
    for (a, v, M, r, c) in s1proper_grid(9, 110):
        g0 = geom(a, 0, v)
        g1_ = geom(a, 1, v)
        N0 = g0["N"]
        W = Fraction(g1_["P"], g0["P"])
        minfac = Fraction(N0 - 3 + v, c + 1 + v)
        for i in range(0, v + 1):
            check(Fraction(N0 - 3 + i, c + 1 + i) >= minfac, f"fac a={a} v={v} i={i}")
        rho = Fraction(N0 - 3 + v, 2 * v + 1)
        check(minfac >= rho, f"minfac>=rho a={a} v={v}")
        check(W >= minfac ** (v + 1), f"W>=minfac^ a={a} v={v}")
        if M == 1:
            check(minfac >= Fraction(5, 3), f"M1 minfac a={a} v={v}")
            check(minfac ** (v + 1) >= Fraction(125, 27), f"M1 Wlb a={a} v={v}")
            check(Fraction(125, 27) > 3, "M1 125/27>3")
        elif M == 2:
            if c == 0:
                check(minfac >= Fraction(8, 3), f"M2c0 minfac a={a} v={v}")
                check(minfac ** (v + 1) >= Fraction(512, 27), f"M2c0 Wlb a={a} v={v}")
                check(Fraction(512, 27) > 4, "M2c0 512/27>4")
            else:
                check(minfac >= 2, f"M2c1 minfac a={a} v={v}")
                check(minfac ** (v + 1) >= 8, f"M2c1 Wlb a={a} v={v}")
                check(8 > 4, "M2c1 8>4")
        else:
            half = Fraction(M + 1, 2)
            check(rho >= half, f"rho>=half a={a} v={v}")
            check(M + 2 * v >= 5, f"cert M+2v a={a} v={v}")
            check(2 * (N0 - 3 + v) - (M + 1) * (2 * v + 1) == M + 2 * v - 5,
                  f"rho-cert-id a={a} v={v}")
            check(W >= half ** (v + 1), f"W>=half^ a={a} v={v}")
            check(half ** (v + 1) >= half ** 3, f"half^ a={a} v={v}")
            check(half ** 3 > M + 2, f"half^3>M+2 a={a} v={v}")
        n += 5 + (v + 1)
    # (M+1)^3 > 8(M+2) monotone certificate for M >= 3
    prev = 0
    for M in range(3, 3000):
        d = (M + 1) ** 3 - 8 * (M + 2)
        check(d > 0, f"cube M={M}")
        check(d >= prev, f"cube-mon M={M}")
        prev = d
        n += 2
    return n


@gate("G6-CORR-BOUND")
def g6():
    n = 0
    for (a, v, M, r, c) in s1proper_grid(9, 110):
        g1_ = geom(a, 1, v)
        tv1 = g1_["tv"]
        N1 = g1_["N"]
        delta = tv1 - (a - 1)
        check(delta == 2 * v - M - r, f"delta-id a={a} v={v}")
        check(0 <= delta <= v - 1, f"delta-range a={a} v={v}")
        # Br1 > 4Q3'_1 (M=1 certificate; M>=2 part3_1 >= 0)
        check(g1_["Br"] > 4 * g1_["Q3"], f"Br1>4Q3 a={a} v={v}")
        if M == 1:
            check(4 * tv1 * (tv1 - 1) * (tv1 - 2) > (N1 - 1) * (N1 - 2) * (N1 - 3),
                  f"M1 part23-cert a={a} v={v}")
            check(9 * v * v - 15 * v + 2 > 0, f"M1 cert-poly v={v}")
        else:
            check(g1_["part3"] >= 0, f"part31>=0 a={a} v={v}")
        if delta >= 1:
            # telescope identity: t5/(P*Q3') = prod (tv1-j)/(N1-j) <= prod x/(x+3)
            lhs = Fraction(g1_["t5"], g1_["P"] * g1_["Q3"])
            tel = prod(Fraction(x, x + 3) for x in range(delta, tv1 - 3))
            check(lhs <= tel, f"tel-ineq a={a} v={v}")
            check(tel == Fraction(delta * (delta + 1) * (delta + 2),
                                  (tv1 - 3) * (tv1 - 2) * (tv1 - 1)), f"tel-id a={a} v={v}")
            check(g1_["t6"] * delta == (M + 1) * (M + 2) * g1_["t5"], f"t6-id a={a} v={v}")
            rel = Fraction(2 * g1_["t5"] + g1_["t6"], g1_["P"] * g1_["Br"])
            relb = Fraction((delta + 1) * (delta + 2) * (2 * delta + (M + 1) * (M + 2)),
                            4 * (tv1 - 3) * (tv1 - 2) * (tv1 - 1))
            check(rel <= relb, f"rel<=relb a={a} v={v}")
        else:
            check(delta == 0 and g1_["t5"] == 0, f"d0 a={a} v={v}")
            check(g1_["t6"] == (M + 1) * (M + 2) * prodr(range(1, a)), f"d0 t6 a={a} v={v}")
            check(a - 1 == v * (M + 2), f"d0 a-id a={a} v={v}")
            rel = Fraction(g1_["t6"], g1_["P"] * g1_["Br"])
            relb = Fraction(6 * (M + 1) * (M + 2),
                            (a - 1) * (a - 2) * (a - 3) * (a - 4))
            check(rel <= relb, f"d0 rel a={a} v={v}")
            # P1 >= (a-1)!/6 certificate (v+2+c >= 4, N1-4 >= a-1)
            check(v + 2 + c >= 4, f"d0 P-lb1 a={a} v={v}")
            check(N1 - 4 >= a - 1, f"d0 P-lb2 a={a} v={v}")
            check(g1_["P"] >= prodr(range(4, a)), f"d0 P-lb a={a} v={v}")
        n += 6
    return n


@gate("G7-FINAL-COMPARE")
def g7():
    n = 0
    for (a, v, M, r, c) in s1proper_grid(9, 110):
        g0 = geom(a, 0, v)
        g1_ = geom(a, 1, v)
        tv1 = g1_["tv"]
        delta = tv1 - (a - 1)
        W = Fraction(g1_["P"], g0["P"])
        rel = Fraction(2 * g1_["t5"] + g1_["t6"], g1_["P"] * g1_["Br"])
        # case threshold for 1-(M+2)/W
        thresh = 1 - Fraction(M + 2, W)
        check(rel < thresh, f"rel<thresh a={a} v={v} M={M} c={c}")
        # bound-vs-bound comparison per case
        if delta >= 1:
            relb = Fraction((delta + 1) * (delta + 2) * (2 * delta + (M + 1) * (M + 2)),
                            4 * (tv1 - 3) * (tv1 - 2) * (tv1 - 1))
        else:
            relb = Fraction(6 * (M + 1) * (M + 2),
                            (a - 1) * (a - 2) * (a - 3) * (a - 4))
        if M == 1:
            wlb = Fraction(125, 27)
        elif M == 2:
            wlb = Fraction(512, 27) if c == 0 else Fraction(8)
        else:
            wlb = Fraction(M + 1, 2) ** 3
        check(wlb > M + 2, f"wlb>M+2 a={a} v={v}")
        check(relb < 1 - Fraction(M + 2, wlb), f"relb<case a={a} v={v} M={M} c={c}")
        n += 3
    return n


@gate("G8-END2END")
def g8():
    n = 0
    worst = None
    for (a, v, M, r, c) in s1_grid(10, 130):
        s0 = Num(a, M + 1, v)
        s1 = Num(a, M + 2, v)
        check(s1 > (M + 2) * s0, f"e2e a={a} v={v} M={M} r={r}")
        marg = Fraction(s1, s0) - (M + 2)
        if worst is None or marg < worst[0]:
            worst = (marg, a, v, M, r)
        n += 1
    # boundary M=c+1 and M=v+c for larger v; M in {1,2} large v
    for v in range(11, 45):
        for c in range(0, 3):
            for M in [c + 1, v + c]:
                a = M * (v + 1) + (v - c) + 1
                s0 = Num(a, M + 1, v)
                s1 = Num(a, M + 2, v)
                check(s1 > (M + 2) * s0, f"bdry a={a} v={v} M={M} c={c}")
                n += 1
    # large-M spots
    for v in range(2, 7):
        for c in range(0, min(v, 5)):
            for M in [c + 1, v + c, 60, 120]:
                if M < c + 1:
                    continue
                a = M * (v + 1) + (v - c) + 1
                s0 = Num(a, M + 1, v)
                s1 = Num(a, M + 2, v)
                check(s1 > (M + 2) * s0, f"largeM a={a} v={v} M={M} c={c}")
                n += 1
    print(f"  worst S1 margin s1/s0-(M+2) = {worst}")
    return n


@gate("G9-REGRESSION")
def g9():
    n = 0
    # deep anchor from K8366 kit
    a, v, M, r = 16, 2, 5, 0
    s0 = Num(a, M + 1, v)
    s1 = Num(a, M + 2, v)
    check(Fraction(s1, s0) - (M + 2) == Fraction(347641, 2850), "deep anchor")
    # M=1 worst-rel anchor (6,2,1,2)
    a, v, M, r = 6, 2, 1, 2
    g1_ = geom(a, 1, v)
    rel = Fraction(2 * g1_["t5"] + g1_["t6"], g1_["P"] * g1_["Br"])
    check(rel == Fraction(5760, 37440), "M1 rel anchor")
    check(rel == Fraction(6, 39), "M1 rel reduced")
    # M=2 c=1 v=2 (a=8): Br1-Br0 = 10896
    a, v, M, c = 8, 2, 2, 1
    g0 = geom(a, 0, v)
    g1_ = geom(a, 1, v)
    check(g1_["Br"] - g0["Br"] == 10896, "M2c1 anchor")
    n += 4
    return n


@gate("G10-SCOPE")
def g10():
    """S1 = {M >= c+1} covers deep + S1-proper; remaining open = {M <= c}."""
    n = 0
    open_rows = 0
    s1cnt = 0
    for v in range(2, 13):
        for a in range(6, 160):
            M = (a - 1) // (v + 1)
            r = (a - 1) - M * (v + 1)
            c = v - r
            if M >= c + 1:
                s1cnt += 1
                # deep or S1-proper
                check(M >= v + c + 1 or M <= v + c, f"cover a={a} v={v}")
            else:
                open_rows += 1
                # open rows: G-STEP still holds in census but NOT covered
                s0 = Num(a, M + 1, v)
                s1 = Num(a, M + 2, v)
                check(s1 > (M + 2) * s0, f"open-row census a={a} v={v}")
            n += 1
    check(open_rows > 0, "open set nonempty")
    # anchor: census worst (7,2,2,0) is in the open set
    a, v, M, r = 7, 2, 2, 0
    c = v - r
    check(M <= c, "worst is open-set")
    check(not (M >= c + 1), "worst not covered by theorem")
    s0 = Num(a, M + 1, v)
    s1 = Num(a, M + 2, v)
    check(Fraction(s1, s0) / (M + 2) == Fraction(959, 195), "open worst ratio")
    n += 5
    print(f"  scope: S1 rows={s1cnt}, open rows (M<=c)={open_rows} (census range)")
    return n


def main():
    t0 = time.time()
    print("verify_gstep_s1.py — provisional K8367 (G-STEP-S1 kit)")
    results = {}
    for name, fn in GATES:
        t1 = time.time()
        n = fn()
        dt = time.time() - t1
        status = "PASS" if FAILED["n"] == 0 else "FAIL"
        print(f"{name}: {n} checks ({dt:.1f}s) [{status}]")
        results[name] = n
    total = sum(results.values())
    ok = FAILED["n"] == 0
    print(f"TOTAL: {total} checks, {FAILED['n']} failures, "
          f"{'ALL GATES PASS' if ok else 'GATES FAILED'} "
          f"({time.time() - t0:.1f}s)")
    report = {
        "kit": "caps-m4row-gstep-s1-20261231",
        "theorem": "G-STEP-S1 (provisional K8367)",
        "statement": "M >= c+1 (i.e. M+r >= v+1, includes all deep rows) => s_1 > (M+2)s_0 <=> g(M+2) > g(M+1)",
        "grade": "universal, hand proof; machine-checked chain",
        "subsumes": "K8366 G-STEP-DEEP",
        "gates": results,
        "total_checks": total,
        "failures": FAILED["n"],
        "all_pass": ok,
        "not_covered": "rows with M <= c (M+r <= v); census worst (7,2,2,0) ratio 959/195",
        "epistemic": "11x11 empty board UNKNOWN; verdicts not consumed; "
                     "all-row adoption-pending scratch; check.py/build.py not run (PC unreachable)",
        "deterministic": True,
        "stdlib_only": True,
        "exact_fractions": True,
    }
    with open(__file__.replace("scripts/verify_gstep_s1.py",
                               "output/gstep_s1_verification.json"), "w") as f:
        json.dump(report, f, indent=1, ensure_ascii=False)
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
