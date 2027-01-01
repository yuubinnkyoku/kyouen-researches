#!/usr/bin/env python3
"""T3-EXACT kit verifier (K8411, fast lane).

Verifies, with exact integer/Fraction arithmetic (stdlib only,
fail-closed, deterministic, byte-identical rerun), every
machine-checkable component of:

  Theorem T3-EXACT (universal, hand proof).
  For all integers a >= 6, v >= 0:
      d_3(0)|(a,v) = 0  <=>  0 <= v <= (a-4)//3,
  and d_3(0)|(a,v) > 0 outside that band.

Here d_3(0)|(a,v) = NumL_a(a,3,v) - 3 NumL_a(a,2,v) + 3 NumL_a(a,1,v)
with NumL_a(a,0,v) = 0 identically (t=0 board identity).

Proof (hand; four regimes).  Let band := (a-4)//3 and
v_lo := (a-1)//2 = (a-3)//2 + 1.

(i) band v <= (a-4)//3: v <= a-2 (a >= 1) so NumL(1) = 0 by
    T1-CLOSED-FORM (K8404); v <= (a-3)/2 (a >= 1) so NumL(2) = 0 by
    T2-EXACT band (K8409); NumL(3) = 0 by BOARD-ZEROS (K8406), and
    each of the six summands of NumL(3) vanishes individually: at
    v = 0 via the tv factors; at v >= 1 via j = 3v+3 in [4, a-1]
    (t1..t4 carry prod_{j=4}^{a-1}(N-j) or prod_{j=1}^{a-1}(N-j),
    N = 3(v+1), N-(3v+3) = 0) and i = 3v in [0, a-4] (t5, t6 carry
    prod_{i=0}^{a-1}(tv-i) resp. prod_{i=0}^{a-2}(tv-i), 3v <= a-4).
    Hence d_3 = 0.  (This is the k=3 case of DK-ZEROS, K8406.)

(ii) mid1 (a-4)//3 < v <= (a-3)//2: NumL(1) = 0 (v <= a-2) and
     NumL(2) = 0 (T2-EXACT band), so d_3 = NumL(3) > 0 by
     T3-THRESHOLD (K8406): NumL(3) = W_3 * Q_3(v),
     W_3 = prod_{m=0}^{a-4}(3v-m) with all factors > 0
     (3v >= 3((a-4)//3+1) >= a-3 > a-4), and Q_3 positive definite
     (disc(Q_3) = -81*g(a) < 0, lead 81(a-5) > 0, a >= 6).

(iii) v >= v_lo (covers mid2 v_lo <= v <= a-2 and tail v >= a-1):
     NumL(1) >= 0 (T1: = 0 for v <= a-2, > 0 for v >= a-1), so
         d_3 >= W_3*Q_3(v) - 3*W_2*Q_2(v).
     PAIR-32: 3v-m >= (3/2)(2v-m) for all m >= 0
     (2(3v-m) - 3(2v-m) = m >= 0), hence
         W_3 >= (3/2)^(a-3) * W_2 / (2v-a+3)
     (W_2 = prod_{m=0}^{a-3}(2v-m) = prod_{m=0}^{a-4}(2v-m) * (2v-a+3)).
     On v >= v_lo: W_2 > 0 (smallest factor 2v-(a-3) >= 1) and
     2v-a+3 >= 1 > 0, and Q_3(v) > 0, so
         d_3 >= W_2 * E_a(v) / (2^(a-3) * (2v-a+3)),
         E_a(v) := 3^(a-3) Q_3(v) - 3*2^(a-3) Q_2(v)(2v-a+3).
     E_a is a quadratic in v, strictly increasing on [v_lo, inf):
         E'(v) = 2Av + B,
         A = (a-5)(81*3^(a-3) - 72*2^(a-3)) > 0 (a >= 6),
         and for v >= v_lo >= (a-2)/2:
         E'(v) >= A(a-2) + B
               = 9*3^(a-3)(a-5)(7a-13) - 12*2^(a-3)(2a^2-13a+17) > 0,
     because (3/2)^(a-3) >= 27/8 > 44/87 >= (4/3) g(a) where
     g(a) = (2a^2-13a+17)/((a-5)(7a-13)) is strictly decreasing on
     a >= 6 (g' numerator -5a^2+22a-29 < 0 for all a: disc < 0)
     with g(6) = 11/29.
     Hence E_a(v) >= E_a(v_lo), and the parity closed forms give
     (v_lo = (a-2)/2 for even a, (a-1)/2 for odd a):
       even: E_a(v_lo) = (3^(a-3) Pe(a) - 48*2^(a-3)(a-4)^2) / 4,
             Pe(a) = 53a^3 - 459a^2 + 1186a - 984,
       odd:  E_a(v_lo) = (3^(a-3) Po(a) - 48*2^(a-3)(2a^2-13a+17)) / 4,
             Po(a) = 53a^3 - 333a^2 + 403a - 219,
     both > 0: even a=6,8 and odd a=7 directly; even a >= 10 uses
     Pe(a) >= 71 a^2 (53a^3-530a^2+1186a-984 >= 0, increasing on
     a >= 10) so (3/2)^(a-3) Pe >= (27/8)*71 a^2 > 48 a^2 >= 48(a-4)^2;
     odd a >= 9 uses Po(a) >= 144 a^2 (53a-333 >= 144) so
     (3/2)^(a-3) Po >= (27/8)*144 a^2 = 486 a^2 > 96 a^2 >=
     48(2a^2-13a+17).  Hence d_3 > 0.

Gates:

  G1-REG      engine regression: NumL(0) = 0 identically; T1 closed
              form; T2 and T3 product forms as per-a polynomial
              identities in v (a+1 points vs degree <= a, a in
              [6,40]: complete per-a proof); Q_3 positive definite
              (disc identity -81*g4(a) complete via 6 points,
              g4 pinned on [6,12], g4 > 0 for a >= 13 via
              4a^3(a-13) >= 0 and 267a^2-674a+695 > 0 (disc < 0),
              lead coeff > 0); Q_2 root position (a in [6,200]).
  G2-BAND     regime (i) on a in [6,40], v in band: d_3 = 0,
              NumL(1) = NumL(2) = NumL(3) = 0, W_3 = 0, and all six
              NumL(3) summands vanish individually.
  G3-MID1     regime (ii) on a in [6,40]: NumL(1) = NumL(2) = 0,
              d_3 = NumL(3), W_3 > 0, Q_3 > 0, d_3 > 0.
  G4-OUT      regime (iii) chain on a in [6,40], v in [v_lo, v_lo+60]:
              PAIR-32 factor identity, product pairing, W_2 > 0,
              2v-a+3 > 0, NumL(1) >= 0, d_3 >= W_2*E/(2^(a-3)(2v-a+3)),
              E > 0, d_3 > 0; plus per-a in [6,200]: E' lower bound
              > 0, g-ratio inequality, (3/2)^(a-3) >= 27/8 > 44/87,
              E(v_lo) parity closed form exact and > 0, Pe/Po
              lower-bound pins, auxiliary polynomial pins,
              g monotonicity pins; E numeric monotonicity tie
              (a in [6,40], v in [v_lo, v_lo+80]).
  G5-CENSUS   zero-set exactness: a in [6,30] x v in [0,50] plus
              sparse a in {50,100} x v in [0,50]: d_3 = 0 exactly
              on the band, strictly positive outside.
  G5X-EXT     extended census: a in [6,60] x v in [0,150]: same
              zero-set exactness (finite support, wider).
  G6-DKX      DK-ZEROS cross-tie (K8406): k in {1,2,3,4},
              a in [max(6,k+1),30], v <= (a-1-k)//k: d_k(0) = 0.
  G7-KMAP     general-k finite observation (NOT a theorem): for
              k in [1,12], a in [max(6,k+1),45], v in [0,110], the
              k-EXACT pattern (d_k(0)|(a,v) = 0 iff v <= (a-1-k)//k,
              positive outside) holds with exactly the pinned
              violation set: k <= 4 clean; k in [5,12]: a = k+1
              (negatives at v in {1,2}); k in [9,12]: additionally
              a = k+2 (negative at v = 1 only); no extra zeros
              anywhere.

Exit 0 with status "ALL PASS" only if every gate passes and every
tamper test fails the gate it corrupts.
"""
import json
import sys
from fractions import Fraction
from math import comb

TAMPER = {}  # non-empty keys activate tampering


def prodr(xs):
    r = 1
    for x in xs:
        r *= x
    return r


def NumL_a(a, t, v):
    N = t * (v + 1)
    tv = t * v
    t1 = prodr(N - j for j in range(4, a)) * prodr(tv - i for i in range(0, 4))
    t2 = (t - 1) * t * prodr(N - j for j in range(4, a)) * prodr(tv - i for i in range(0, 3))
    t3 = tv * prodr(N - j for j in range(1, a))
    t4 = (t - a) * t * prodr(N - j for j in range(1, a))
    t5 = prodr(tv - i for i in range(0, a))
    t6 = (t - 1) * t * prodr(tv - i for i in range(0, a - 1))
    r = 4 * t1 + 2 * t2 - 2 * t3 - t4 - 2 * t5 - t6
    if TAMPER.get("numl"):
        r += 1  # constant shift cancels in diff(k) for k >= 2
    if TAMPER.get("numl_t3") and t == 3:
        r += 1  # t-selective shift survives the alternating sum
    return r


def NumL3_terms(a, v):
    """The six signed summands of NumL_a(a,3,v)."""
    N = 3 * (v + 1)
    tv = 3 * v
    t1 = prodr(N - j for j in range(4, a)) * prodr(tv - i for i in range(0, 4))
    t2 = 2 * 3 * prodr(N - j for j in range(4, a)) * prodr(tv - i for i in range(0, 3))
    t3 = -2 * tv * prodr(N - j for j in range(1, a))
    t4 = -(3 - a) * 3 * prodr(N - j for j in range(1, a))
    t5 = -2 * prodr(tv - i for i in range(0, a))
    t6 = -2 * 3 * prodr(tv - i for i in range(0, a - 1))
    return (t1, t2, t3, t4, t5, t6)


def diff(k, t0_, a, v):
    r = sum((-1) ** (k - j) * comb(k, j) * NumL_a(a, t0_ + j, v)
            for j in range(k + 1))
    return r + TAMPER.get("diff", 0)


def band3(a):
    return (a - 4) // 3 + TAMPER.get("band", 0)


def vlo(a):
    return (a - 1) // 2


def Q2(a, v):
    return 12 * (a - 5) * v - 2 * a * a + 10 * a + 4


def Q3(a, v):
    r = (81 * (a - 5) * v * v - 9 * (2 * a * a - 15 * a + 25) * v
         + 2 * (a ** 3 - 9 * a * a + 29 * a - 33))
    return r + TAMPER.get("q3", 0)


def W2(a, v):
    return prodr(2 * v - m for m in range(0, a - 2))


def W3(a, v):
    return prodr(3 * v - m for m in range(0, a - 3))


def T1val(a, v):
    return 3 * (a - 5) * prodr(v - i for i in range(0, a - 1))


def Efun(a, v):
    """E_a(v) = 3^(a-3) Q3(v) - 3*2^(a-3) Q2(v)(2v-a+3)."""
    return (3 ** (a - 3) * Q3(a, v)
            - 3 * 2 ** (a - 3) * Q2(a, v) * (2 * v - a + 3))


def Pe(a):
    return 53 * a ** 3 - 459 * a * a + 1186 * a - 984 + TAMPER.get("pe", 0)


def Po(a):
    return 53 * a ** 3 - 333 * a * a + 403 * a - 219 + TAMPER.get("po", 0)


def gfun(a):
    return Fraction(2 * a * a - 13 * a + 17, (a - 5) * (7 * a - 13))


def quartic(a):
    return (4 * a ** 4 - 52 * a ** 3 + 267 * a * a - 674 * a + 695
            + TAMPER.get("quartic", 0))


class KitError(Exception):
    pass


def require(cond, msg):
    if not cond:
        raise KitError(msg)


GATES = {}


def gate(name):
    def deco(fn):
        GATES[name] = fn
        return fn
    return deco


@gate("G1-REG")
def g1():
    n = 0
    for a in range(6, 21):
        for v in range(0, 21):
            require(NumL_a(a, 0, v) == 0, "G1: NumL(0) nonzero at a=%d v=%d" % (a, v))
            n += 1
    for a in range(6, 25):
        for v in range(0, 41):
            require(NumL_a(a, 1, v) == T1val(a, v),
                    "G1: T1 closed form fails at a=%d v=%d" % (a, v))
            n += 1
    # T2 and T3 product forms as per-a polynomial identities in v:
    # both sides have degree <= a in v; a+1 points prove it per a.
    n2 = n3 = 0
    for a in range(6, 41):
        for v in range(0, a + 1):
            require(NumL_a(a, 2, v) == W2(a, v) * Q2(a, v),
                    "G1: T2 product form fails at a=%d v=%d" % (a, v))
            n2 += 1
            require(NumL_a(a, 3, v) == W3(a, v) * Q3(a, v),
                    "G1: T3 product form fails at a=%d v=%d" % (a, v))
            n3 += 1
    # Q_3 positive definite: disc = -81*g4(a), identity complete via
    # 6 points (deg 4); g4 pinned on [6,12]; g4 > 0 for a >= 13 by
    # 4a^3(a-13) >= 0 and 267a^2-674a+695 > 0 (disc < 0, lead > 0).
    nd = 0
    for a in range(0, 6):
        c2 = 81 * (a - 5)
        c1 = -9 * (2 * a * a - 15 * a + 25)
        c0 = 2 * (a ** 3 - 9 * a * a + 29 * a - 33)
        require(c1 * c1 - 4 * c0 * c2 == -81 * quartic(a),
                "G1: disc identity fails at a=%d" % a)
        nd += 1
    require([quartic(a) for a in range(6, 13)]
            == [215, 828, 2151, 4592, 8655, 14940, 24143],
            "G1: quartic pinned values wrong")
    # 267a^2-674a+695 > 0 for all a: disc < 0 (checked once) + lead > 0
    require(674 * 674 - 4 * 267 * 695 < 0, "G1: aux quadratic disc nonneg")
    for a in range(13, 301):
        require(quartic(a) == 4 * a ** 3 * (a - 13) + (267 * a * a - 674 * a + 695),
                "G1: quartic split fails at a=%d" % a)
        require(4 * a ** 3 * (a - 13) >= 0 and 267 * a * a - 674 * a + 695 > 0,
                "G1: quartic positivity fails at a=%d" % a)
        require(81 * (a - 5) > 0, "G1: Q3 lead nonpos at a=%d" % a)
        nd += 1
    # Q_2 root position (K8406 T2-ROOT).
    nr = 0
    for a in range(6, 201):
        v0 = Fraction(a * a - 5 * a - 2, 6 * (a - 5))
        require(v0 < Fraction(a - 1, 2), "G1: Q2 root position at a=%d" % a)
        nr += 1
    return {"checks": n, "t2_form": n2, "t3_form": n3,
            "disc_checks": nd, "q2_root": nr}


@gate("G2-BAND")
def g2():
    n = nt = 0
    for a in range(6, 41):
        for v in range(0, band3(a) + 1):
            d = diff(3, 0, a, v)
            require(d == 0, "G2: band d_3 nonzero at a=%d v=%d" % (a, v))
            require(NumL_a(a, 1, v) == 0 and NumL_a(a, 2, v) == 0
                    and NumL_a(a, 3, v) == 0,
                    "G2: band NumL(1/2/3) nonzero at a=%d v=%d" % (a, v))
            require(W3(a, v) == 0, "G2: band W_3 nonzero at a=%d v=%d" % (a, v))
            for term in NumL3_terms(a, v):
                require(term == 0,
                        "G2: band summand nonzero at a=%d v=%d" % (a, v))
                nt += 1
            n += 1
    return {"checks": n, "summand_checks": nt}


@gate("G3-MID1")
def g3():
    n = 0
    for a in range(6, 41):
        for v in range(band3(a) + 1, (a - 3) // 2 + 1):
            require(NumL_a(a, 1, v) == 0 and NumL_a(a, 2, v) == 0,
                    "G3: NumL(1/2) nonzero at a=%d v=%d" % (a, v))
            d = diff(3, 0, a, v)
            require(d == NumL_a(a, 3, v),
                    "G3: d_3 != NumL(3) at a=%d v=%d" % (a, v))
            require(W3(a, v) > 0, "G3: W_3 nonpos at a=%d v=%d" % (a, v))
            require(Q3(a, v) > 0, "G3: Q_3 nonpos at a=%d v=%d" % (a, v))
            require(d > 0, "G3: mid1 d_3 nonpos at a=%d v=%d" % (a, v))
            n += 1
    return {"checks": n}


@gate("G4-OUT")
def g4():
    n = 0
    for a in range(6, 41):
        lo = vlo(a)
        for v in range(lo, lo + 61):
            # PAIR-32 factor identity: 2(3v-m) - 3(2v-m) = m >= 0.
            for m in range(0, a - 3):
                require(2 * (3 * v - m) - 3 * (2 * v - m) == m,
                        "G4: pairing identity fails at a=%d v=%d m=%d" % (a, v, m))
                require(3 * v - m >= 0 and 2 * v - m > 0,
                        "G4: pairing factor sign at a=%d v=%d m=%d" % (a, v, m))
            # product pairing: 2^(a-3) W3 (2v-a+3) >= 3^(a-3) W2.
            require(2 * v - a + 3 > 0, "G4: 2v-a+3 nonpos at a=%d v=%d" % (a, v))
            require(W2(a, v) > 0, "G4: W_2 nonpos at a=%d v=%d" % (a, v))
            require(2 ** (a - 3) * W3(a, v) * (2 * v - a + 3) >= 3 ** (a - 3) * W2(a, v),
                    "G4: product pairing fails at a=%d v=%d" % (a, v))
            # NumL(1) >= 0 on v >= v_lo (T1).
            require(NumL_a(a, 1, v) == T1val(a, v) and T1val(a, v) >= 0,
                    "G4: NumL(1) negative at a=%d v=%d" % (a, v))
            # main bound: d_3 >= W_2 * E / (2^(a-3)(2v-a+3)).
            d = diff(3, 0, a, v)
            Ev = Efun(a, v)
            require(d * (2 ** (a - 3) * (2 * v - a + 3)) >= W2(a, v) * Ev,
                    "G4: bound fails at a=%d v=%d" % (a, v))
            require(Ev > 0, "G4: E nonpos at a=%d v=%d" % (a, v))
            require(d > 0, "G4: d_3 nonpos at a=%d v=%d" % (a, v))
            n += 1
    # per-a analytic pins, a in [6,200].
    np_ = 0
    for a in range(6, 201):
        # A > 0 (lead coefficient of E).
        require((a - 5) * (81 * 3 ** (a - 3) - 72 * 2 ** (a - 3)) > 0,
                "G4: A nonpos at a=%d" % a)
        # E' lower bound on v >= (a-2)/2: positive.
        bound = (9 * 3 ** (a - 3) * (a - 5) * (7 * a - 13)
                 - 12 * 2 ** (a - 3) * (2 * a * a - 13 * a + 17))
        require(bound > 0, "G4: E' bound nonpos at a=%d" % a)
        # E_a(v) = A v^2 + B v + C with pinned coefficient formulas;
        # two-point match with pinned lead A proves the coefficient
        # identity per a, then E'(v) >= A(a-2)+B for v >= (a-2)/2.
        if a <= 60:
            A = (a - 5) * (81 * 3 ** (a - 3) - 72 * 2 ** (a - 3))
            B = (-9 * 3 ** (a - 3) * (2 * a * a - 15 * a + 25)
                 + 3 * 2 ** (a - 3) * (16 * a * a - 116 * a + 172))
            C = (2 * 3 ** (a - 3) * (a ** 3 - 9 * a * a + 29 * a - 33)
                 - 3 * 2 ** (a - 3) * (a - 3) * (2 * a * a - 10 * a - 4))
            v1, v2 = vlo(a), vlo(a) + 10
            require(Efun(a, v1) == A * v1 * v1 + B * v1 + C,
                    "G4: E coeff identity fails at a=%d v1" % a)
            require(Efun(a, v2) == A * v2 * v2 + B * v2 + C,
                    "G4: E coeff identity fails at a=%d v2" % a)
            require(A * (a - 2) + B == bound,
                    "G4: E' bound form fails at a=%d" % a)
        # g-ratio: (3/2)^(a-3) > (4/3) g(a), g decreasing, g(6)=11/29.
        require(gfun(6) == Fraction(11, 29), "G4: g(6) wrong")
        require(Fraction(3 ** (a - 3), 2 ** (a - 3))
                > Fraction(4, 3) * gfun(a),
                "G4: g-ratio fails at a=%d" % a)
        require(Fraction(3 ** (a - 3), 2 ** (a - 3)) >= Fraction(27, 8)
                and Fraction(44, 87) >= Fraction(4, 3) * gfun(a),
                "G4: 27/8 chain fails at a=%d" % a)
        # E(v_lo) parity closed form, exact and positive.
        lo = vlo(a)
        Ev = Efun(a, lo)
        if a % 2 == 0:
            form = Fraction(3 ** (a - 3) * Pe(a) - 48 * 2 ** (a - 3) * (a - 4) ** 2, 4)
        else:
            form = Fraction(3 ** (a - 3) * Po(a) - 48 * 2 ** (a - 3) * (2 * a * a - 13 * a + 17), 4)
        require(Fraction(Ev) == form, "G4: E(v_lo) form fails at a=%d" % a)
        require(Ev > 0, "G4: E(v_lo) nonpos at a=%d" % a)
        np_ += 1
    # g monotonicity pins: -5a^2+22a-29 < 0 on [6,300]; disc < 0 once.
    require(22 * 22 - 4 * 5 * 29 < 0, "G4: g' disc nonneg")
    for a in range(6, 301):
        require(-5 * a * a + 22 * a - 29 < 0, "G4: g' numerator nonneg at a=%d" % a)
        np_ += 1
    # Pe/Po lower-bound pins.
    for a in (6, 8):
        require(Pe(a) > 0 and Fraction(3 ** (a - 3) * Pe(a), 2 ** (a - 3))
                > 48 * (a - 4) ** 2, "G4: Pe direct fails at a=%d" % a)
    for a in range(10, 301, 2):
        require(53 * a ** 3 - 530 * a * a + 1186 * a - 984 >= 0,
                "G4: Pe aux nonneg fails at a=%d" % a)
        require(Pe(a) >= 71 * a * a, "G4: Pe lower bound fails at a=%d" % a)
        require(Fraction(27, 8) * 71 * a * a > 48 * (a - 4) ** 2,
                "G4: Pe domination fails at a=%d" % a)
        np_ += 1
    require(Po(7) > 0 and Fraction(3 ** 4 * Po(7), 2 ** 4) > 48 * (2 * 49 - 91 + 17),
            "G4: Po direct fails at a=7")
    for a in range(9, 301, 2):
        require(53 * a - 333 >= 144, "G4: Po slope bound fails at a=%d" % a)
        require(Po(a) >= 144 * a * a, "G4: Po lower bound fails at a=%d" % a)
        require(Fraction(27, 8) * 144 * a * a > 48 * (2 * a * a - 13 * a + 17),
                "G4: Po domination fails at a=%d" % a)
        np_ += 1
    # Pe aux increasing on a >= 10 (derivative pins).
    for a in range(10, 60):
        require(159 * a * a - 1060 * a + 1186 > 0, "G4: Pe aux deriv nonpos at a=%d" % a)
        require(318 * a - 1060 > 0, "G4: Pe aux deriv2 nonpos at a=%d" % a)
        np_ += 1
    # E numeric monotonicity tie.
    nm = 0
    for a in range(6, 41):
        prev = None
        for v in range(vlo(a), vlo(a) + 81):
            Ev = Efun(a, v)
            if prev is not None:
                require(Ev > prev, "G4: E not increasing at a=%d v=%d" % (a, v))
            prev = Ev
            nm += 1
    return {"checks": n, "pins": np_, "mono_tie": nm}


def _census(a_lo, a_hi, v_hi, sparse=()):
    n = zeros = 0
    for a in list(range(a_lo, a_hi + 1)) + list(sparse):
        for v in range(0, v_hi + 1):
            d = diff(3, 0, a, v)
            inband = v <= band3(a)
            if inband:
                require(d == 0, "census: band nonzero at a=%d v=%d" % (a, v))
                zeros += 1
            else:
                require(d > 0, "census: outside nonpos at a=%d v=%d" % (a, v))
            n += 1
    return {"checks": n, "band_zeros": zeros}


@gate("G5-CENSUS")
def g5():
    return _census(6, 30, 50, sparse=(50, 100))


@gate("G5X-EXT")
def g5x():
    return _census(6, 60, 150)


@gate("G6-DKX")
def g6():
    n = 0
    for k in (1, 2, 3, 4):
        for a in range(max(6, k + 1), 31):
            for v in range(0, (a - 1 - k) // k + 1):
                require(diff(k, 0, a, v) == 0,
                        "G6: DK-ZEROS fails at k=%d a=%d v=%d" % (k, a, v))
                n += 1
    return {"checks": n}


@gate("G7-KMAP")
def g7():
    """General-k finite observation (K-EXACT-FIXED / K-ZERO-EXACT census).

    For k in [1,12], a in [max(6,k+1),45], v in [0,110]:
      - d_k(0)|(a,v) = 0 exactly on v <= (a-1-k)//k  (no extra zeros),
      - outside the band, d_k(0) > 0 except for the pinned violation
        set: k in [5,12]: a=k+1 (negatives at v in {1,2});
        k in [9,12] additionally a=k+2 (negative at v=1 only,
        d > 0 at v=2).
    """
    n = 0
    for k in range(1, 13):
        for a in range(max(6, k + 1), 46):
            band = (a - 1 - k) // k
            for v in range(0, 111):
                d = diff(k, 0, a, v)
                if v <= band:
                    require(d == 0,
                            "G7: band nonzero at k=%d a=%d v=%d" % (k, a, v))
                elif k >= 5 and a == k + 1 and v in (1, 2):
                    require(d < 0,
                            "G7: pinned violation not negative at k=%d a=%d v=%d" % (k, a, v))
                elif k >= 9 and a == k + 2 and v == 1:
                    require(d < 0,
                            "G7: pinned violation not negative at k=%d a=%d v=%d" % (k, a, v))
                else:
                    require(d > 0,
                            "G7: outside nonpos at k=%d a=%d v=%d" % (k, a, v))
                n += 1
    return {"checks": n}


TAMPERS = {
    "T1-BAND":   ("band", 1, "G2-BAND"),
    "T2-Q3":     ("q3", 1, "G1-REG"),
    "T3-ENGINE": ("numl_t3", True, "G5-CENSUS"),
    "T3b-ENGINE": ("numl", True, "G1-REG"),
    "T4-DIFF":   ("diff", 1, "G6-DKX"),
    "T5-PE":     ("pe", 1, "G4-OUT"),
    "T6-PO":     ("po", 1, "G4-OUT"),
    "T7-QUARTIC": ("quartic", 1, "G1-REG"),
}


def main():
    out = {"gates": {}, "tamper": {}, "ok": True}
    order = ["G1-REG", "G2-BAND", "G3-MID1", "G4-OUT",
             "G5-CENSUS", "G5X-EXT", "G6-DKX", "G7-KMAP"]
    for name in order:
        try:
            res = GATES[name]()
            res["status"] = "PASS"
            out["gates"][name] = res
        except Exception as e:
            out["gates"][name] = {"status": "FAIL", "error": repr(e)}
            out["ok"] = False
    for tname, (key, val, gname) in TAMPERS.items():
        TAMPER.clear()
        TAMPER[key] = val
        try:
            GATES[gname]()
            out["tamper"][tname] = "NOT-DETECTED"
            out["ok"] = False
        except Exception:
            out["tamper"][tname] = "detected"
        finally:
            TAMPER.clear()
    out["claims"] = {
        "T3-EXACT": ("universal hand proof; machine-checked components: "
                      "product forms per-a complete (G1), band/mid1/tail "
                      "regimes (G2/G3/G4), E monotonicity + parity closed "
                      "forms + polynomial pins (G4), census (G5/G5X)"),
        "K-ZERO-EXACT-census": ("finite observation only (G7), k in [1,12] "
                                "x a in [max(6,k+1),45] x v in [0,110]; "
                                "NOT a theorem"),
    }
    print(json.dumps(out, indent=1, sort_keys=True))
    sys.exit(0 if out["ok"] else 1)


if __name__ == "__main__":
    main()
