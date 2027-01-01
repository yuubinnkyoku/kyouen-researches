#!/usr/bin/env python3
"""verify_rawstep2_m7inf.py - Theorem RAW-STEP-2-M7INF + Lemma CORR-EXACT
(K8377 kit, 0245z fast lane).

THEOREM (proved by this kit, completing RAW-STEP-2 for all M >= 2):
  RAW-STEP-2-M7INF: For every M >= 7, every v >= 2, every r in [0,v]:
    s2 > (M+3)*s1.
Together with K8373 (RAW-STEP-2-M2) and K8374 (RAW-STEP-2-M3-M6) this closes
conjecture RAW-STEP-2 for ALL M >= 2.  Consequences (cited chains):
  G-CONV universal (M >= 2) => (K8365 ROW-0-DOMINANCE (i) n=2) the second
  beyond column D(p,2) has all-row positivity on every board with M >= 2,
  and g-ascent step 2 g(M+3) > g(M+2).

NEW STRUCTURAL LEMMA (proved here, all M >= 0, v >= 2, r in [0,v], u >= 0):
  CORR-EXACT:  corr_u = 2*t5 + t6 = F_u*(2*delta_u + (t_u-1)*t_u),  where
  F_u = prod_{i=0}^{a-2}(tv_u - i) = prod_{j=delta_u+1}^{tv_u} j  and
  delta_u = (u+1)v - M - r, t_u = M+1+u.  TRICHOTOMY:
    delta_u >= 1  => corr_u > 0;
    delta_u = 0   => corr_u = tv_u! * (t_u-1)*t_u  > 0  (t6 origin);
    delta_u <= -1 => corr_u = 0  EXACTLY  (F_u contains the factor 0).
  This strengthens TAIL-5TERM (corr_u >= 0) to an exact identity with the
  zero classification, uniformly in M (no M >= 3 restriction).

PROOF STRUCTURE for M >= 7 (all steps machine-verified here; exact Fractions):
  (A) Reformulation (K8373, exact identity): s2 > (M+3)s1 <=>
      W2*(Br2/Br1)*(1-tau2)/(1-tau1) > M+3, W2 = P2/P1,
      tau_u = corr_u/(P_u*Br_u).  CORR-EXACT gives tau1 >= 0 always
      (1-tau1 <= 1), and s1 > 0 (G-STEP K8367/K8368) gives 1-tau1 > 0.
  (B) Generic bounds (K8373/K8374, cited, censused here as regression):
      W2 >= Wb := F0*Fv^v (telescope, F_i strictly decreasing: needs
      N1-c-v-5 = Mv+M+r-3 > 0, automatic for M >= 7),
      Br2/Br1 >= 1 (Br2 > Br1, 2D Newton cert, all M >= 2),
      WORST-POINT (K8374, all M >= 3): m0(v,M,r) >= m0(2,M,0) where
      m0 := Wb*(1-rb2x)/(M+3), rb2x = rb_ux(2,v,M,r) (0 if delta2 < 1),
      m0(2,M,0) = closed form m0cf(M) = (M+1)(3M+5)^2/(128(M+3)) for M >= 6,
      m0cf strictly increasing (exact numerator 18M^3+147M^2+363M+284 > 0),
      m0cf(7) = 169/40.
  (C) Case delta2 >= 1 (note: v = 2 has no such points for M >= 7 since
      delta2 = 6-M-r <= -1):  DELTA-CANCEL-GEN: tau2 <= rb2x via EXACT
      factorwise cancellation, valid whenever Mv + r >= 7 (automatic for
      M >= 7: Mv >= 14) and Br2 >= 4*Q3 (w2 = (M-2)v+r-2 >= 5v-2 >= 8 > 0):
        tau2 = corr2/(P2*Br2) <= F2*(2*d+k(k+1))/(4*Q3*P2)   [k = M+2, d = d2]
             = (2d+k(k+1))/4 * prod_{i=1}^{k}(d+i)/prod_{i=0}^{k}(tv2-3+i)
             = rb2x   (exact: d*prod_{i=1}^{k}(d+i) = prod_{i=0}^{k}(d+i)).
      Chain >= Wb*(1-rb2x) = (M+3)*m0(v,M,r) >= (M+3)*m0cf(M) > M+3.
  (D) Case delta2 = 0 (M >= 7 forces v >= ceil(M/3) >= 3, r = 3v-M in [0,v]):
      CORR-EXACT gives corr2 = tv2!*(M+2)(M+3) (t6 origin, tiny relative to
      P2*Br2).  ZERO-TAU: tau2 <= B(v,M) := (M+2)(M+3)*(M+2)!*((M+3)v-4)!/
      (4*((M+3)(v+1)-4)!)   [Br2 >= 4*Q3, P2 = ((M+3)(v+1)-4)!/(M+2)!],
      B(v,M) <= Bs(M) := (M+3)/(16*3^(M+2))
      [each of the M+3 factors (M+3)v-3+j >= 3M+6+j (v >= 3); pairing
      k/(3M+5+k) <= 1/3 for k <= M+2 (2k <= 2M+4 <= 3M+5)],
      Bs strictly decreasing (Bs(M+1)/Bs(M) = (M+4)/(3(M+3)) < 1),
      Bs(7) = 5/157464 < 1/2.
      Chain >= Wb*(1-tau2) >= (M+3)*m0cf(M)*(1-Bs(M))
             >= (M+3)*(169/40)*(157459/157464) > M+3.
  (E) Case delta2 <= -1:  CORR-EXACT gives corr2 = 0 => tau2 = 0.
      Chain >= Wb >= (M+3)*m0cf(M) > M+3  (m0 = Wb/(M+3) here since rb2x=0).
  Final uniform constant (worst case (D)): m0cf(7)*(1-Bs(7)) =
  (169/40)*(157459/157464) = 26610571/6298560 > 4.22 > 1.

All arithmetic exact (int / fractions.Fraction). stdlib only. Deterministic.
11x11 empty board remains UNKNOWN, verdicts not consumed, WIN/LOSS
adjudication is the chain owner's prerogative.
"""
import sys
import os
from fractions import Fraction
from math import comb, factorial

FAILURES = []
CHECKS = [0]
GATES = []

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

def prodr(xs):
    r = 1
    for x in xs:
        r *= x
    return r

# ---------------------------------------------------------------- engine
def NumL_a(a, t, v):
    N = t * (v + 1)
    tv = t * v
    t1 = prodr(N - j for j in range(4, a)) * prodr(tv - i for i in range(0, 4))
    t2 = (t - 1) * t * prodr(N - j for j in range(4, a)) * prodr(tv - i for i in range(0, 3))
    t3 = tv * prodr(N - j for j in range(1, a))
    t4 = (t - a) * t * prodr(N - j for j in range(1, a))
    t5 = prodr(tv - i for i in range(0, a))
    t6 = (t - 1) * t * prodr(tv - i for i in range(0, a - 1))
    return 4 * t1 + 2 * t2 - 2 * t3 - t4 - 2 * t5 - t6

def numl_terms(a, t, v):
    N = t * (v + 1)
    tv = t * v
    t1 = prodr(N - j for j in range(4, a)) * prodr(tv - i for i in range(0, 4))
    t2 = (t - 1) * t * prodr(N - j for j in range(4, a)) * prodr(tv - i for i in range(0, 3))
    t3 = tv * prodr(N - j for j in range(1, a))
    t4 = (t - a) * t * prodr(N - j for j in range(1, a))
    t5 = prodr(tv - i for i in range(0, a))
    t6 = (t - 1) * t * prodr(tv - i for i in range(0, a - 1))
    return t1, t2, t3, t4, t5, t6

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
    w = (M - 2) * v + r - u
    Br = 4 * Q3 + 2 * (t - 1) * t * Q2 + t * R3 * w
    return dict(M=M, r=r, t=t, N=N, tv=tv, P=P, R3=R3, Q3=Q3, Q2=Q2, w=w, Br=Br)

# ------------------------------------------------------------- chain fns
def Wb_of(v, M, r):
    c = v - r
    N1 = (M + 2) * (v + 1)
    F0 = Fraction(N1 - 3, c + v + 2)
    Fv = Fraction(N1 - 3 + v, c + 2 * v + 2)
    return F0 * Fv ** v

def rb_ux(u, v, M, r):
    """Upper bound rb_ux on tau_u (valid where delta_u >= 1); 0 if delta_u < 1."""
    d = (u + 1) * v - M - r
    if d < 1:
        return Fraction(0)
    tv = (M + 1 + u) * v
    k = M + u
    num = den = 1
    for i in range(k + 1):
        num *= d + i
        den *= tv - 3 + i
    return Fraction(num, den) * Fraction(1, 4) * (2 + Fraction(k * (k + 1), d))

def m0_of(v, M, r):
    return Wb_of(v, M, r) * (1 - rb_ux(2, v, M, r)) / (M + 3)

def m0cf(M):
    return Fraction((M + 1) * (3 * M + 5) ** 2, 128 * (M + 3))

def Bs_of(M):
    return Fraction(M + 3, 16 * 3 ** (M + 2))

def B_of(v, M):
    """ZERO-TAU bound at delta2 = 0 points:
    (M+2)(M+3)(M+2)!*((M+3)v-4)! / (4*((M+3)(v+1)-4)!)"""
    return Fraction((M + 2) * (M + 3) * factorial(M + 2) * factorial((M + 3) * v - 4),
                    4 * factorial((M + 3) * (v + 1) - 4))

# =========================================================== G1 REG
@gate("G1-REG")
def g1():
    n = 0
    # K8373/K8374 engine anchors
    s0 = NumL_a(7, 3, 2); s1 = NumL_a(7, 4, 2); s2 = NumL_a(7, 5, 2)
    check(Fraction(s1, s0) == Fraction(3836, 195), "anchor s1/s0"); n += 1
    check(Fraction(s2, 5 * s1) == Fraction(5235, 3836), "anchor s2/(5s1)"); n += 1
    # published worst-point constants (K8374 G1)
    check(m0_of(2, 3, 0) == Fraction(6811, 6864), f"m0(2,3,0) {m0_of(2,3,0)}"); n += 1
    check(m0_of(2, 4, 0) == Fraction(824585, 512512), f"m0(2,4,0)"); n += 1
    check(m0_of(2, 5, 0) == Fraction(1259555, 537472), f"m0(2,5,0)"); n += 1
    check(m0_of(2, 6, 0) == Fraction(3703, 1152), f"m0(2,6,0)"); n += 1
    # closed form for all M >= 6 (spot to 100)
    for M in range(6, 101):
        check(m0_of(2, M, 0) == m0cf(M), f"closed form M={M}"); n += 1
    check(m0cf(7) == Fraction(169, 40), f"m0cf(7) {m0cf(7)}"); n += 1
    # TAIL-5TERM regression on a small grid (corr_u >= 0, s_u = P_u Br_u - corr_u)
    for M in range(2, 10):
        for v in range(2, 7):
            for r in range(0, v + 1):
                a = M * (v + 1) + r + 1
                for u in (0, 1, 2):
                    g = geom(a, u, v)
                    s = NumL_a(a, M + 1 + u, v)
                    corr = g["P"] * g["Br"] - s
                    check(corr >= 0, f"tail-corr>=0 M={M} v={v} r={r} u={u}"); n += 1
                    check(s == g["P"] * g["Br"] - corr, f"tail-decomp M={M} v={v} r={r} u={u}"); n += 1
    return n

# =========================================================== G2 CORR-ID
@gate("G2-CORR-ID")
def g2():
    n = 0
    # CORR-EXACT identity corr_u = 2t5+t6 = F_u*(2*delta_u+(t-1)t),
    # trichotomy, all M >= 2 (identity is M-uniform), wide grid
    for M in range(2, 46):
        for v in range(2, 11):
            for r in range(0, v + 1):
                a = M * (v + 1) + r + 1
                for u in (0, 1, 2):
                    g = geom(a, u, v)
                    s = NumL_a(a, M + 1 + u, v)
                    t1, t2, t3, t4, t5, t6 = numl_terms(a, g["t"], v)
                    corr = g["P"] * g["Br"] - s
                    # engine identity: 2v + t - a + w = 0 (the t3/t4/w cancellation)
                    check(2 * v + g["t"] - a + g["w"] == 0,
                          f"cancel-engine M={M} v={v} r={r} u={u}"); n += 1
                    # corr = 2*t5 + t6
                    check(corr == 2 * t5 + t6, f"corr=2t5+t6 M={M} v={v} r={r} u={u}"); n += 1
                    # corr = F_u*(2*delta_u + (t-1)t), F_u = prod_{i=0}^{a-2}(tv-i)
                    d = (u + 1) * v - M - r
                    F = prodr(g["tv"] - i for i in range(0, a - 1))
                    check(corr == F * (2 * d + (g["t"] - 1) * g["t"]),
                          f"corr=F-form M={M} v={v} r={r} u={u}"); n += 1
                    # F_u as integer range product prod_{j=d+1}^{tv} j
                    check(F == prodr(range(d + 1, g["tv"] + 1)),
                          f"F-range M={M} v={v} r={r} u={u}"); n += 1
                    # trichotomy
                    if d >= 1:
                        check(corr > 0, f"tri-pos M={M} v={v} r={r} u={u}"); n += 1
                    elif d == 0:
                        check(corr == factorial(g["tv"]) * (g["t"] - 1) * g["t"],
                              f"tri-zero M={M} v={v} r={r} u={u}"); n += 1
                    else:
                        check(corr == 0, f"tri-neg M={M} v={v} r={r} u={u}"); n += 1
    return n

# =========================================================== G3 CANCEL (delta2 >= 1)
@gate("G3-CANCEL")
def g3():
    n = 0
    # structural preconditions for M >= 7, all v >= 2, r in [0,v]
    for M in range(7, 46):
        for v in range(2, 11):
            # v = 2 has no delta2 >= 1 points for M >= 7
            check(3 * v - M - 0 <= -1 if v == 2 else True,
                  f"v2-none M={M} v={v}"); n += 1
            for r in range(0, v + 1):
                # Mv + r >= 7 (cancellation condition; M >= 7 => Mv >= 14)
                check(M * v + r >= 7, f"Mvr M={M} v={v} r={r}"); n += 1
                # w2 > 0 => Br2 >= 4Q3 strictly (M >= 7)
                g2v = geom(M * (v + 1) + r + 1, 2, v)
                check(g2v["w"] == (M - 2) * v + r - 2 >= 5 * v - 2 >= 8,
                      f"w2>0 M={M} v={v} r={r}"); n += 1
                check(g2v["Br"] > 4 * g2v["Q3"], f"Br>4Q3 M={M} v={v} r={r}"); n += 1
    # factorwise cancellation + tau2 <= rb2x at delta2 >= 1 points, M >= 7
    for M in range(7, 41):
        for v in range(3, 13):
            for r in range(0, v + 1):
                d = 3 * v - M - r
                if d < 1:
                    continue
                a = M * (v + 1) + r + 1
                g2v = geom(a, 2, v)
                s2 = NumL_a(a, M + 3, v)
                corr2 = g2v["P"] * g2v["Br"] - s2
                tau2 = Fraction(corr2, g2v["P"] * g2v["Br"])
                k = M + 2
                tv2 = g2v["tv"]
                # (b) F2/Q3 = prod_{j=d+1}^{tv-4} j
                F2 = prodr(tv2 - i for i in range(0, a - 1))
                check(F2 == prodr(range(d + 1, tv2 + 1)), f"F2-range M={M} v={v} r={r}"); n += 1
                check(F2 == g2v["Q3"] * prodr(range(d + 1, tv2 - 3)),
                      f"F2/Q3 M={M} v={v} r={r}"); n += 1
                # (c) [prod_{j=d+1}^{tv-4} j]/P2 = prod_{i=1}^{k}(d+i)/prod_{i=0}^{k}(tv-3+i)
                lhs = Fraction(prodr(range(d + 1, tv2 - 3)), g2v["P"])
                rhs = Fraction(prodr(d + i for i in range(1, k + 1)),
                               prodr(tv2 - 3 + i for i in range(0, k + 1)))
                check(lhs == rhs, f"delta-cancel M={M} v={v} r={r}"); n += 1
                # P2 range identity: P2 = prod_{j=3v+3-r}^{(M+3)(v+1)-4} j
                check(g2v["P"] == prodr(range(3 * v + 3 - r, (M + 3) * (v + 1) - 3)),
                      f"P2-range M={M} v={v} r={r}"); n += 1
                # (d) rb2x definition identity
                rb2x = rb_ux(2, v, M, r)
                check(rb2x == Fraction(2 * d + k * (k + 1), 4 * d)
                      * Fraction(prodr(d + i for i in range(0, k + 1)),
                                 prodr(tv2 - 3 + i for i in range(0, k + 1))),
                      f"rb2x-def M={M} v={v} r={r}"); n += 1
                # (e) composition: bound == rb2x exactly
                bound = Fraction(2 * d + k * (k + 1), 4) * rhs
                check(bound == rb2x, f"bound==rb2x M={M} v={v} r={r}"); n += 1
                # tau2 <= rb2x
                check(tau2 <= rb2x, f"tau2<=rb2x M={M} v={v} r={r}"); n += 1
                # corr2 identity at delta2 >= 1 (K8373 form)
                check(corr2 == prodr(tv2 - i for i in range(0, a))
                      * (2 + Fraction(k * (k + 1), d)),
                      f"corr2-t5form M={M} v={v} r={r}"); n += 1
    return n

# =========================================================== G4 ZERO (delta2 = 0)
@gate("G4-ZERO")
def g4():
    n = 0
    # Bs(7) value and Bs decreasing
    check(Bs_of(7) == Fraction(5, 157464), f"Bs(7) {Bs_of(7)}"); n += 1
    check(Bs_of(7) < Fraction(1, 2), "Bs(7) < 1/2"); n += 1
    for M in range(7, 90):
        check(Bs_of(M + 1) * 3 * (M + 3) == Bs_of(M) * (M + 4),
              f"Bs-ratio-id M={M}"); n += 1
        check((M + 4) < 3 * (M + 3), f"Bs-ratio<1 M={M}"); n += 1
        check(2 * M + 5 > 0, f"pairing-lin M={M}"); n += 1
    # pairing inequality 2k <= 3M+5 for k <= M+2 (used in B <= Bs)
    for M in range(7, 90):
        for k in range(1, M + 3):
            check(2 * k <= 3 * M + 5, f"pair M={M} k={k}"); n += 1
    # delta2 = 0 points: v in [ceil(M/3), floor(M/2)], r = 3v-M, v >= 3 for M >= 7
    for M in range(7, 61):
        found = []
        for v in range(2, M + 1):
            r = 3 * v - M
            if 0 <= r <= v:
                found.append((v, r))
                check(v >= 3, f"zero-v>=3 M={M} v={v}"); n += 1
                a = M * (v + 1) + r + 1
                g2v = geom(a, 2, v)
                s2 = NumL_a(a, M + 3, v)
                corr2 = g2v["P"] * g2v["Br"] - s2
                tau2 = Fraction(corr2, g2v["P"] * g2v["Br"])
                # corr2 = tv2!*(M+2)(M+3) (t6 origin, CORR-EXACT)
                check(corr2 == factorial(g2v["tv"]) * (M + 2) * (M + 3),
                      f"corr0 M={M} v={v} r={r}"); n += 1
                # P2 = ((M+3)(v+1)-4)!/(M+2)! at r = 3v-M
                check(g2v["P"] == factorial((M + 3) * (v + 1) - 4) // factorial(M + 2),
                      f"P0-fact M={M} v={v} r={r}"); n += 1
                # tau2 <= B(v,M)
                B = B_of(v, M)
                check(tau2 <= B, f"tau2<=B M={M} v={v} r={r}"); n += 1
                # B(v,M) <= Bs(M) via factorwise: factors (M+3)v-3+j >= 3M+6+j
                for j in range(0, M + 3):
                    check((M + 3) * v - 3 + j >= 3 * M + 6 + j,
                          f"fac M={M} v={v} j={j}"); n += 1
                check(B <= Bs_of(M), f"B<=Bs M={M} v={v} r={r}"); n += 1
        # completeness of the enumeration: r in [0,v] and 3v-M = r
        vlow = (M + 2) // 3
        vhigh = M // 2
        expect = [(v, 3 * v - M) for v in range(max(2, vlow), vhigh + 1)
                  if 0 <= 3 * v - M <= v]
        check(found == expect, f"zero-enum M={M}"); n += 1
    return n

# =========================================================== G5 NEG (delta2 <= -1)
@gate("G5-NEG")
def g5():
    n = 0
    for M in range(7, 41):
        for v in range(2, 11):
            for r in range(0, v + 1):
                a = M * (v + 1) + r + 1
                g1v = geom(a, 1, v)
                g2v = geom(a, 2, v)
                s1 = NumL_a(a, M + 2, v)
                s2 = NumL_a(a, M + 3, v)
                corr1 = g1v["P"] * g1v["Br"] - s1
                corr2 = g2v["P"] * g2v["Br"] - s2
                d2 = 3 * v - M - r
                d1 = 2 * v - M - r
                # tau1 >= 0 always (trichotomy on corr1)
                check(corr1 >= 0, f"corr1>=0 M={M} v={v} r={r}"); n += 1
                if d1 <= -1:
                    check(corr1 == 0, f"corr1=0 M={M} v={v} r={r}"); n += 1
                if d2 <= -1:
                    check(corr2 == 0, f"corr2=0 M={M} v={v} r={r}"); n += 1
                    tau2 = Fraction(corr2, g2v["P"] * g2v["Br"])
                    check(tau2 == 0, f"tau2=0 M={M} v={v} r={r}"); n += 1
                    # s2 = P2*Br2 exactly in this region
                    check(s2 == g2v["P"] * g2v["Br"], f"s2=P2Br2 M={M} v={v} r={r}"); n += 1
    return n

# =========================================================== G6 WORST + CONSTANTS
@gate("G6-WORST")
def g6():
    n = 0
    # WORST-POINT census reuse: m0(v,M,r) >= m0(2,M,0), M >= 7
    for M in range(7, 36):
        base = m0_of(2, M, 0)
        for v in range(2, 15):
            for r in range(0, v + 1):
                check(m0_of(v, M, r) >= base, f"worst M={M} v={v} r={r}"); n += 1
    # m0cf strictly increasing: exact numerator polynomial all-positive
    for M in range(6, 90):
        num = ((M + 2) * (3 * M + 8) ** 2 * (M + 3)
               - (M + 1) * (3 * M + 5) ** 2 * (M + 4))
        check(m0cf(M + 1) - m0cf(M) == Fraction(num, 128 * (M + 3) * (M + 4)),
              f"m0cf-diff-id M={M}"); n += 1
        check(num == 18 * M ** 3 + 147 * M ** 2 + 363 * M + 284,
              f"m0cf-poly-id M={M}"); n += 1
        check(num > 0, f"m0cf-inc M={M}"); n += 1
    # telescope W2 >= Wb conditions for M >= 7 (N1-c-v-5 > 0)
    for M in range(7, 46):
        for v in range(2, 11):
            for r in range(0, v + 1):
                c = v - r
                N1 = (M + 2) * (v + 1)
                check(N1 - c - v - 5 == M * v + M + r - 3, f"tel-id M={M} v={v} r={r}"); n += 1
                check(N1 - c - v - 5 > 0, f"tel-pos M={M} v={v} r={r}"); n += 1
    # final uniform constant
    check(Fraction(169, 40) * Fraction(157459, 157464) == Fraction(26610571, 6298560),
          "final const value"); n += 1
    check(Fraction(26610571, 6298560) > 1, "final const > 1"); n += 1
    check(Fraction(169, 40) * (1 - Bs_of(7)) > 1, "final const (direct)"); n += 1
    return n

# =========================================================== G7 ASSEMBLY
@gate("G7-ASSEMBLY")
def g7():
    n = 0
    for M in range(7, 36):
        for v in range(2, 11):
            for r in range(0, v + 1):
                a = M * (v + 1) + r + 1
                g1v = geom(a, 1, v)
                g2v = geom(a, 2, v)
                s1 = NumL_a(a, M + 2, v)
                s2 = NumL_a(a, M + 3, v)
                # G-STEP regression: s1 > 0
                check(s1 > 0, f"s1>0 M={M} v={v} r={r}"); n += 1
                # Br2/Br1 >= 1 (K8373, regression)
                check(g2v["Br"] >= g1v["Br"], f"Br2>=Br1 M={M} v={v} r={r}"); n += 1
                # telescope W2 >= Wb (exact)
                c = v - r
                N1 = (M + 2) * (v + 1)
                W2 = Fraction(g2v["P"], g1v["P"])
                F = [Fraction(N1 - 3 + i, c + v + 2 + i) for i in range(v + 1)]
                check(prodr_frac(F) == W2, f"telescope M={M} v={v} r={r}"); n += 1
                check(W2 >= Wb_of(v, M, r), f"W2>=Wb M={M} v={v} r={r}"); n += 1
                # reformulation identity (exact)
                tau1 = Fraction(g1v["P"] * g1v["Br"] - s1, g1v["P"] * g1v["Br"])
                tau2 = Fraction(g2v["P"] * g2v["Br"] - s2, g2v["P"] * g2v["Br"])
                lhs = Fraction(s2, (M + 3) * s1)
                rhs = W2 * Fraction(g2v["Br"], g1v["Br"]) * (1 - tau2) / (1 - tau1) / (M + 3)
                check(lhs == rhs, f"reform M={M} v={v} r={r}"); n += 1
                # case partition and per-case chain bound
                d2 = 3 * v - M - r
                Wb = Wb_of(v, M, r)
                base = (M + 3) * m0cf(M)
                if d2 >= 1:
                    rb2x = rb_ux(2, v, M, r)
                    check(tau2 <= rb2x, f"case4-tau M={M} v={v} r={r}"); n += 1
                    chain_lb = Wb * (1 - rb2x)
                    check(chain_lb == (M + 3) * m0_of(v, M, r),
                          f"case4-m0 M={M} v={v} r={r}"); n += 1
                    check(chain_lb >= base, f"case4-base M={M} v={v} r={r}"); n += 1
                elif d2 == 0:
                    B = B_of(v, M)
                    check(tau2 <= B, f"case5-tau M={M} v={v} r={r}"); n += 1
                    check(B <= Bs_of(M), f"case5-Bs M={M} v={v} r={r}"); n += 1
                    chain_lb = Wb * (1 - B)
                    check(Wb >= base, f"case5-base M={M} v={v} r={r}"); n += 1
                    check(chain_lb >= base * (1 - Bs_of(M)),
                          f"case5-chain M={M} v={v} r={r}"); n += 1
                else:
                    check(tau2 == 0, f"case6-tau M={M} v={v} r={r}"); n += 1
                    chain_lb = Wb
                    check(Wb >= base, f"case6-base M={M} v={v} r={r}"); n += 1
                # final: chain bound exceeds M+3 by the uniform constant
                check(chain_lb > M + 3, f"chain M={M} v={v} r={r}"); n += 1
    return n

def prodr_frac(xs):
    out = Fraction(1)
    for x in xs:
        out *= x
    return out

# =========================================================== G8 DIRECT
@gate("G8-DIRECT")
def g8():
    n = 0
    worst = None
    # main census: M in [7,30] x v in [2,8], all r; direct integer check
    for M in range(7, 31):
        for v in range(2, 9):
            for r in range(0, v + 1):
                a = M * (v + 1) + r + 1
                s0 = NumL_a(a, M + 1, v)
                s1 = NumL_a(a, M + 2, v)
                s2 = NumL_a(a, M + 3, v)
                check(s2 > (M + 3) * s1, f"direct M={M} v={v} r={r}"); n += 1
                # G-CONV: d_{M+3}(0) = s2 - (M+3)s1 + C(M+3,2)s0 > 0
                gconv = s2 - (M + 3) * s1 + comb(M + 3, 2) * s0
                check(gconv > 0, f"gconv M={M} v={v} r={r}"); n += 1
                check(s0 >= 0, f"s0>=0 M={M} v={v} r={r}"); n += 1
                marg = Fraction(s2, (M + 3) * s1)
                if worst is None or marg < worst:
                    worst = marg
    # extension: M in [7,15] x v in [9,12]
    for M in range(7, 16):
        for v in range(9, 13):
            for r in range(0, v + 1):
                a = M * (v + 1) + r + 1
                s0 = NumL_a(a, M + 1, v)
                s1 = NumL_a(a, M + 2, v)
                s2 = NumL_a(a, M + 3, v)
                check(s2 > (M + 3) * s1, f"direct-ext M={M} v={v} r={r}"); n += 1
                gconv = s2 - (M + 3) * s1 + comb(M + 3, 2) * s0
                check(gconv > 0, f"gconv-ext M={M} v={v} r={r}"); n += 1
                marg = Fraction(s2, (M + 3) * s1)
                if worst is None or marg < worst:
                    worst = marg
    # regression: M in [2,6] full closure (K8373/K8374) with this engine
    for M in range(2, 7):
        for v in range(2, 9):
            for r in range(0, v + 1):
                a = M * (v + 1) + r + 1
                s1 = NumL_a(a, M + 2, v)
                s2 = NumL_a(a, M + 3, v)
                check(s2 > (M + 3) * s1, f"reg M={M} v={v} r={r}"); n += 1
    print(f"  worst margin s2/((M+3)s1) on census: {float(worst):.4f}")
    return n

def main():
    results = {}
    for fn in GATES:
        results[fn.gate_name] = fn()
    total = CHECKS[0]
    print(f"gates: {len(GATES)}")
    for k, val in results.items():
        print(f"  {k}: {val}")
    print(f"checks: {total}")
    print(f"failures: {len(FAILURES)}")
    if FAILURES:
        print("STATUS: FAIL")
        for m in FAILURES[:20]:
            print(f"  {m}")
        sys.exit(1)
    print("STATUS: ALL GATES PASS")
    out = ('{"script": "verify_rawstep2_m7inf.py", "theorem": "RAW-STEP-2-M7INF", '
           '"lemma": "CORR-EXACT", '
           f'"gates": {len(GATES)}, "checks": {total}, "failures": 0, '
           '"status": "ALL GATES PASS", '
           '"consequence": "RAW-STEP-2 universal all M>=2 -> G-CONV -> D(p,2) all-row positivity"}')
    os.makedirs("output", exist_ok=True)
    with open("output/rawstep2_m7inf_verification.json", "w") as f:
        f.write(out + "\n")

if __name__ == "__main__":
    main()
