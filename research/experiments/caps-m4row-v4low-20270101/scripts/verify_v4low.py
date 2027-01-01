#!/usr/bin/env python3
"""V4-LOW-J234 kit verifier (K8403, fast lane).

POSTSCRIPT (0730z fast lane session, same kit): slice j=5 (k=a-4)
added. The sigma machinery was extended to the 5th top coefficient
e_{a-4} (p5/s5 root-power sums), the j=5 N-form was derived and tied
to the engine, and both certificates were found with m=1 (M-DESCENT
continues 4,2,1,1,1). The theorem now covers j in {2,3,4,5}. Deep
census extended to j in {6..9}; G6 gains S(n+5,n); G1 gains the
T1-CLOSED-FORM regression (NumL_a(a,1,v) = 3(a-5)*prod_{i<=a-2}(v-i),
hand proof in K8404).

Verifies, with exact integer arithmetic (stdlib only, fail-closed,
deterministic, byte-identical rerun), every machine-checkable
component of:

  Theorem V4-LOW-J2345 (2-variable universal, four slices).
  For all integers a >= 8, v >= 4 and j in {2,3,4,5}:
      d_{a+1-j}(0)|(a,v) > 0.
  I.e. the t=0 column is strictly positive at k = a-1, a-2, a-3, a-4
  on every board with v >= 4, a >= 8 -- the first four slices below
  the band top of Conjecture LOW-DIAG-NONNEG-V4 (K8400), for the
  v >= 4 side.

Proof architecture per j (identical to K8402's V4-DA-POS):

  N_j  := 2 v^2 (v+1)^5 * d_{a+1-j}(0)/(a+1-j)!   (positive prefactor)
  N_j  = (v+1)^a * P_j + v^a * Q_j                (algebraic identity, G2)
  With clearing factors L_j (positive on the domain):
     j=2: L=12 v (v+1),    P2 = v^3 R2 / (12 (v+1)),
          Q2 = -(a-1)(v+1)^5 W2 / (12 v)
     j=3: L=24 v^2 (v+1)^2, P3 = v^5 R3 / (24 v^2 (v+1)^2) + ...,
          Q3 = -(a-2)(a-1)(v-1)(v+1)^7 W3 / (24 v^2 (v+1)^2)
     j=4: L=2880 v^3 (v+1)^3, analogous
     j=5: L=5760 v^4 (v+1)^4, analogous
  Nhat_j := L_j N_j = (v+1)^a A_j - v^a B_j, where
     A_j = v^{p_j} R_j  (p = 4, 5, 6, 7 for j = 2, 3, 4, 5)
     B_j = FACT_j * W_j with
        FACT_2 = (a-1)(v+1)^6
        FACT_3 = (a-2)(a-1)(v-1)(v+1)^7
        FACT_4 = (a-3)(a-2)(a-1)(v-1)(v+1)^8
        FACT_5 = (a-4)(a-3)(a-2)(a-1)(v-1)(v+1)^9
  (1) R_j > 0 for a >= 8, v >= 4: shifted certificate at (8,4),
      all-nonneg, const > 0 (G3).
  (2) TRUNC (hand, binomial theorem, omitted terms positive):
      (1+1/v)^a >= sum_{i<=m} C(a,i)/v^i, C(a,i) >= 0.
      Hand step: Nhat_j = v^a[(1+1/v)^a A_j - B_j]
                >= v^a[sum_{i<=m} C(a,i) A_j / v^i - B_j]
                = v^{a-m} G'_m,  G'_m := sum_{i<=m} C(a,i) A_j v^{m-i} - v^m B_j.
  (3) G'_m > 0 for a >= 8, v >= 4: shifted certificate at (8,4),
      all-nonneg, const > 0 (G4).  m = 2 (j=2), m = 1 (j=3, j=4, j=5).
      C(a,2) = a(a-1)/2 is rational, so j=2 uses the scaled integer
      polynomial 2*G'_2.

Gates:

  G1-REG      engine regression (LEAD-T0 identity, vanishing
              differences, board identities; NumL_a(a,1,v)=0 checked
              at v in {2,3}, same convention as K8401/K8402) plus
              the T1-CLOSED-FORM regression: NumL_a(a,1,v) equals
              3*(a-5)*prod_{i=0}^{a-2}(v-i) on a in [6,24] x
              v in [0,40] (per-a polynomial identity: degree a-1
              vs 41 points; hand proof in K8404).
  G2-NFORM    for j in {2,3,4,5}: the identity
              L_j * 2 v^2 (v+1)^5 * d_{a+1-j}(0)/(a+1-j)! == Nhat_j(a,v)
              on grid a in [8,22] x v in [4,18] plus sparse points
              (exact Fractions).
  G3-RCERT    R_2, R_3, R_4, R_5 shifted at (8,4): all coefficients
              >= 0, pinned positive constant terms.
  G4-GCERT    scaled G'_m constructed from the pinned tables by exact
              integer polynomial arithmetic; identity vs the direct
              TRUNC formula on a 12x18 grid; shifted at (8,4):
              all-nonneg, pinned positive constant terms.
  G5-CENSUS   finite ground truth: j in {2,3,4,5}: a in [6,30] x
              v in [4,15] (includes the a in {6,7} boundary, outside
              the universal claim) plus sparse large points, all
              d > 0; deep census j in {6..9}: a in [8,40] x v in
              [4,10], all d >= 0 (finite observation, NOT covered by
              the theorem; k=0/k=1 structural zeros counted -- their
              exact location is universal by T1-CLOSED-FORM).
  G6-STIR     near-diagonal Stirling sanity (used in the derivation):
              S(n+2,n), S(n+3,n), S(n+4,n), S(n+5,n) closed forms vs
              exact recurrence, n in [1,20].  (The G2 engine tie is
              the actual correctness anchor; this gate documents the
              derivation.)

Exit 0 with status "ALL PASS" only if every gate passes.
"""
import json
import os
import sys
from fractions import Fraction
from math import comb, factorial

# ---------------------------------------------------------------- engine ----
# Identical to the K8400/K8401/K8402 kit engine.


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
    return 4 * t1 + 2 * t2 - 2 * t3 - t4 - 2 * t5 - t6


def diff(k, t0_, a, v):
    return sum((-1) ** (k - j) * comb(k, j) * NumL_a(a, t0_ + j, v)
               for j in range(k + 1))


def c_a(a, v):
    return 2 * (v + 1) ** (a - 4) * v ** 3 - (v + 1) ** (a - 1) - v ** (a - 1)


# ------------------------------------------------------- pinned constants ----
# R_j, W_j: pinned integer coefficient tables ((ia, iv), c).

R2_TABLE = [
    ((0, 0), 96), ((0, 1), -528), ((0, 2), -144), ((0, 3), -720),
    ((1, 0), -4), ((1, 1), 10), ((1, 2), 150), ((1, 3), 94), ((1, 4), 74),
    ((1, 5), -24),
    ((2, 1), -33), ((2, 2), -195), ((2, 3), -147), ((2, 4), -87),
    ((2, 5), 24),
    ((3, 0), 4), ((3, 1), 26), ((3, 2), 54), ((3, 3), 62), ((3, 4), 10),
    ((4, 1), -3), ((4, 2), -9), ((4, 3), -9), ((4, 4), 3),
]
W2_TABLE = [
    ((0, 0), -24), ((0, 1), -24), ((1, 0), 38), ((1, 2), -38), ((1, 3), 24),
    ((2, 0), -19), ((2, 1), 18), ((2, 2), 1), ((3, 0), 3), ((3, 1), -6),
    ((3, 2), 3),
]
R3_TABLE = [
    ((0, 0), 1152), ((0, 1), -2496), ((0, 2), 1152), ((0, 3), -5280),
    ((0, 4), -1440),
    ((1, 0), -200), ((1, 1), 764), ((1, 2), 2072), ((1, 3), 2240),
    ((1, 4), 2416), ((1, 5), 92), ((1, 6), -40),
    ((2, 0), 4), ((2, 1), 58), ((2, 2), -954), ((2, 3), -1002),
    ((2, 4), -1306), ((2, 5), -232), ((2, 6), 84),
    ((3, 0), 8), ((3, 1), 72), ((3, 2), 329), ((3, 3), 715), ((3, 4), 495),
    ((3, 5), 195), ((3, 6), -56),
    ((4, 0), -4), ((4, 1), -34), ((4, 2), -125), ((4, 3), -267),
    ((4, 4), -203), ((4, 5), -57), ((4, 6), 12),
    ((5, 1), 4), ((5, 2), 23), ((5, 3), 45), ((5, 4), 41), ((5, 5), 1),
    ((6, 2), -1), ((6, 3), -3), ((6, 4), -3), ((6, 5), 1),
]
W3_TABLE = [
    ((0, 0), 24), ((0, 1), 24), ((1, 0), -50), ((1, 1), -14), ((1, 2), 16),
    ((1, 3), -20), ((2, 0), 35), ((2, 1), -16), ((2, 2), -19), ((2, 3), 12),
    ((3, 0), -10), ((3, 1), 12), ((3, 2), -2), ((4, 0), 1), ((4, 1), -2),
    ((4, 2), 1),
]
R4_TABLE = [
    ((0, 0), 691200), ((0, 1), -944640), ((0, 2), 1267200),
    ((0, 3), -2257920), ((0, 4), -2039040), ((0, 5), -345600),
    ((1, 0), -301248), ((1, 1), 310944), ((1, 2), 854112),
    ((1, 3), 1544016), ((1, 4), 2611632), ((1, 5), 836112),
    ((1, 6), 12432), ((1, 7), -8640),
    ((2, 0), 24480), ((2, 1), 19600), ((2, 2), -655760), ((2, 3), -882740),
    ((2, 4), -1374460), ((2, 5), -790060), ((2, 6), -43420),
    ((2, 7), 23040),
    ((3, 0), 1440), ((3, 1), 2160), ((3, 2), 167040), ((3, 3), 470100),
    ((3, 4), 546300), ((3, 5), 420540), ((3, 6), 57420), ((3, 7), -23280),
    ((4, 0), -1440), ((4, 1), -13520), ((4, 2), -58760), ((4, 3), -183215),
    ((4, 4), -233245), ((4, 5), -159565), ((4, 6), -36025), ((4, 7), 11280),
    ((5, 0), 288), ((5, 1), 3696), ((5, 2), 18408), ((5, 3), 50184),
    ((5, 4), 75048), ((5, 5), 46968), ((5, 6), 10848), ((5, 7), -2640),
    ((6, 1), -320), ((6, 2), -2600), ((6, 3), -8270), ((6, 4), -13690),
    ((6, 5), -9370), ((6, 6), -1210), ((6, 7), 240),
    ((7, 2), 120), ((7, 3), 660), ((7, 4), 1260), ((7, 5), 1020),
    ((7, 6), -60),
    ((8, 3), -15), ((8, 4), -45), ((8, 5), -45), ((8, 6), 15),
]
W4_TABLE = [
    ((0, 0), 960), ((0, 1), -960), ((0, 2), -1920),
    ((1, 0), -2632), ((1, 1), 3128), ((1, 2), 2008), ((1, 3), -1352),
    ((1, 4), 1440),
    ((2, 0), 2538), ((2, 1), -3822), ((2, 2), 78), ((2, 3), 2118),
    ((2, 4), -1200),
    ((3, 0), -1085), ((3, 1), 2095), ((3, 2), -775), ((3, 3), -475),
    ((3, 4), 240),
    ((4, 0), 210), ((4, 1), -510), ((4, 2), 390), ((4, 3), -90),
    ((5, 0), -15), ((5, 1), 45), ((5, 2), -45), ((5, 3), 15),
]
R5_TABLE = [
    ((0, 0), 7741440), ((0, 1), -6543360), ((0, 2), 18524160),
    ((0, 3), -10344960), ((0, 4), -34836480), ((0, 5), -16012800),
    ((0, 6), -2073600), ((1, 0), -5078016), ((1, 1), 695040),
    ((1, 2), 3183360), ((1, 3), 13561920), ((1, 4), 43096896),
    ((1, 5), 29575872), ((1, 6), 6000768), ((1, 7), 26112),
    ((1, 8), -48192), ((2, 0), 977664), ((2, 1), 1124160),
    ((2, 2), -6826112), ((2, 3), -12522544), ((2, 4), -24794208),
    ((2, 5), -23452288), ((2, 6), -7260048), ((2, 7), -144112),
    ((2, 8), 146960), ((3, 0), -40320), ((3, 1), -264608),
    ((3, 2), 2123824), ((3, 3), 6800352), ((3, 4), 10575236),
    ((3, 5), 11431692), ((3, 6), 5085052), ((3, 7), 276172),
    ((3, 8), -181680), ((4, 0), -9600), ((4, 1), -68640), ((4, 2), -585400),
    ((4, 3), -2489340), ((4, 4), -4237220), ((4, 5), -4404020),
    ((4, 6), -2406520), ((4, 7), -256640), ((4, 8), 119420), ((5, 0), 3456),
    ((5, 1), 41440), ((5, 2), 211600), ((5, 3), 737080), ((5, 4), 1438039),
    ((5, 5), 1484373), ((5, 6), 833217), ((5, 7), 130253), ((5, 8), -45408),
    ((6, 0), -384), ((6, 1), -7200), ((6, 2), -47488), ((6, 3), -164136),
    ((6, 4), -345539), ((6, 5), -389273), ((6, 6), -213073),
    ((6, 7), -36821), ((6, 8), 10040), ((7, 1), 448), ((7, 2), 5056),
    ((7, 3), 22528), ((7, 4), 53134), ((7, 5), 68298), ((7, 6), 38418),
    ((7, 7), 5258), ((7, 8), -1200), ((8, 2), -200), ((8, 3), -1580),
    ((8, 4), -4790), ((8, 5), -7210), ((8, 6), -4510), ((8, 7), -190),
    ((8, 8), 60), ((9, 3), 40), ((9, 4), 215), ((9, 5), 405), ((9, 6), 305),
    ((9, 7), -35), ((10, 4), -3), ((10, 5), -9), ((10, 6), -9),
    ((10, 7), 3),
]
W5_TABLE = [
    ((0, 0), 480), ((0, 1), -1920), ((0, 2), 480), ((0, 3), 2880),
    ((1, 0), -1676), ((1, 1), 5984), ((1, 2), -3104), ((1, 3), -3784),
    ((1, 4), 2092), ((1, 5), -2008), ((2, 0), 2156), ((2, 1), -7120),
    ((2, 2), 5580), ((2, 3), 1340), ((2, 4), -3704), ((2, 5), 1940),
    ((3, 0), -1293), ((3, 1), 4200), ((3, 2), -4130), ((3, 3), 360),
    ((3, 4), 1463), ((3, 5), -600), ((4, 0), 385), ((4, 1), -1300),
    ((4, 2), 1490), ((4, 3), -560), ((4, 4), -75), ((4, 5), 60),
    ((5, 0), -55), ((5, 1), 200), ((5, 2), -270), ((5, 3), 160),
    ((5, 4), -35), ((6, 0), 3), ((6, 1), -12), ((6, 2), 18), ((6, 3), -12),
    ((6, 4), 3),
]

# per-j structure: A_j = v^p * R_j ; B_j = FACT_j(a,v) * W_j
JP = {2: 4, 3: 5, 4: 6, 5: 7}                 # v-power in A_j
JR = {2: R2_TABLE, 3: R3_TABLE, 4: R4_TABLE, 5: R5_TABLE}
JW = {2: W2_TABLE, 3: W3_TABLE, 4: W4_TABLE, 5: W5_TABLE}
# FACT_j as (a-poly as (i, c) pairs meaning sum c*a^i), (v-1 exponent), (v+1 exponent)
JFACT = {2: ([(1, 1), (0, -1)], 0, 6),            # (a-1), (v-1)^0, (v+1)^6
         3: ([(2, 1), (1, -3), (0, 2)], 1, 7),    # (a-2)(a-1)
         4: ([(3, 1), (2, -6), (1, 11), (0, -6)], 1, 8),  # (a-3)(a-2)(a-1)
         5: ([(4, 1), (3, -10), (2, 35), (1, -50), (0, 24)], 1, 9)}  # (a-4)..(a-1)
JL = {2: (12, 1, 1), 3: (24, 2, 2), 4: (2880, 3, 3), 5: (5760, 4, 4)}  # L_j = c v^x (v+1)^y
JM = {2: 2, 3: 1, 4: 1, 5: 1}                 # truncation order m
R_CONST = {2: 3296832, 3: 229090752, 4: 365832460800, 5: 3431614464000}
G_SCALE = {2: 2, 3: 1, 4: 1, 5: 1}            # pinned poly = G_SCALE * G'_m
G_CONST = {2: 37818326784, 3: 497612160576, 4: 6308757113241600,
           5: 328926256538112000}

NFORM_SPARSE = [(30, 4), (30, 10), (40, 6), (60, 4), (60, 20), (100, 4), (80, 12)]
CENSUS_SPARSE = [(50, 4), (50, 12), (80, 6), (100, 4), (100, 30), (60, 50)]


# ------------------------------------------------------------- utilities ----

class KitError(Exception):
    pass


def require(cond, msg):
    if not cond:
        raise KitError(msg)


# bivariate polynomial = dict {(ia, iv): c}; monomial a^ia v^iv.

def pmul(p, q):
    out = {}
    for (i1, j1), c1 in p.items():
        for (i2, j2), c2 in q.items():
            k = (i1 + i2, j1 + j2)
            out[k] = out.get(k, 0) + c1 * c2
    return {k: c for k, c in out.items() if c != 0}


def padd(p, q):
    out = dict(p)
    for k, c in q.items():
        out[k] = out.get(k, 0) + c
    return {k: c for k, c in out.items() if c != 0}


def pscale(p, s):
    return {k: c * s for k, c in p.items()}


def peval2(p, a, v):
    return sum(c * a ** ia * v ** iv for (ia, iv), c in p.items())


def pshift(p, A, V):
    """coefficients of p(a+A, v+V), exact integers."""
    out = {}
    for (ia, iv), c in p.items():
        for u in range(ia + 1):
            ca = c * comb(ia, u) * A ** (ia - u)
            for w in range(iv + 1):
                k = (u, w)
                out[k] = out.get(k, 0) + ca * comb(iv, w) * V ** (iv - w)
    return {k: c for k, c in out.items() if c != 0}


def from_table(tbl):
    return {tuple(k): c for k, c in tbl}


def vpoly(e):
    """{(iv,): c} univariate-in-v poly as bivariate with ia=0."""
    return {(0, i): c for (i,), c in e}


def A_of(j):
    """A_j = v^p * R_j (bivariate poly)."""
    p = {(0, JP[j]): 1}
    return pmul(p, from_table(JR[j]))


def B_of(j):
    """B_j = FACT_j(a,v) * W_j."""
    apoly, e1, e2 = JFACT[j]
    fac = {}
    for i, c in apoly:
        k = (i, 0)
        fac[k] = fac.get(k, 0) + c
    fac = {k: c for k, c in fac.items() if c != 0}
    if e1:
        fac = pmul(fac, {(0, 1): 1, (0, 0): -1})   # (v-1)
    fac = pmul(fac, {(0, i): comb(e2, i) for i in range(e2 + 1)})  # (v+1)^e2
    return pmul(fac, from_table(JW[j]))


def Lval(j, v):
    c, x, y = JL[j]
    return c * v ** x * (v + 1) ** y


def Gpoly(j):
    """Pinned scaled truncation polynomial:
    j=2: 2*G'_2 = A(2v^2+2av+a^2-a) - 2 v^2 B
    j=3,4,5: G'_1 = A(v+a) - v B."""
    A = A_of(j)
    B = B_of(j)
    if j == 2:
        kern = {(0, 2): 2, (1, 1): 2, (2, 0): 1, (1, 0): -1}
        return padd(pmul(A, kern), pscale(pmul({(0, 2): 1}, B), -2))
    kern = {(0, 1): 1, (1, 0): 1}
    return padd(pmul(A, kern), pscale(pmul({(0, 1): 1}, B), -1))


def Nhat_val(j, a, v):
    """Nhat_j(a,v) = (v+1)^a A_j - v^a B_j (exact integer)."""
    return ((v + 1) ** a * peval2(A_of(j), a, v)
            - v ** a * peval2(B_of(j), a, v))


# ------------------------------------------------------------------ gates ----

def g1_reg(stats):
    n = 0
    for a in range(6, 17):
        for v in range(2, 9):
            require(diff(a + 1, 0, a, v) == factorial(a + 1) * c_a(a, v),
                    "G1: d_{a+1}(0) != (a+1)!*c_a at a=%d v=%d" % (a, v))
            n += 1
    for a in range(6, 15):
        for v in range(2, 7):
            for k in range(a + 2, a + 5):
                require(diff(k, 0, a, v) == 0,
                        "G1: d_k(0) != 0 at a=%d v=%d k=%d" % (a, v, k))
                n += 1
    for a in range(6, 15):
        for v in range(2, 7):
            require(NumL_a(a, 0, v) == 0, "G1: NumL_a(a,0,v) != 0")
            require(diff(0, 0, a, v) == 0, "G1: d_0(0) != 0")
            n += 2
    for a in range(6, 15):
        for v in (2, 3):
            require(NumL_a(a, 1, v) == 0, "G1: NumL_a(a,1,v) != 0")
            n += 1
    # T1-CLOSED-FORM regression (hand proof in K8404):
    # NumL_a(a,1,v) = 3(a-5) * prod_{i=0}^{a-2}(v-i). Per fixed a both
    # sides are degree-(a-1) polys in v; 41 points >= a-1, so agreement
    # on the grid proves the identity for each a in [6,24].
    nt1 = 0
    for a in range(6, 25):
        for v in range(0, 41):
            cf = 3 * (a - 5)
            for i in range(0, a - 1):
                cf *= (v - i)
            require(NumL_a(a, 1, v) == cf,
                    "G1: T1-CLOSED-FORM fails at a=%d v=%d" % (a, v))
            nt1 += 1
    stats["g1_reg"] = {"checks": n, "t1_closed_form_checks": nt1,
                       "status": "PASS"}


def g2_nform(stats):
    n = 0
    pts = [(a, v) for a in range(8, 23) for v in range(4, 19)] + NFORM_SPARSE
    for j in (2, 3, 4, 5):
        k = j  # a+1-j with a from grid; compute per point
        for (a, v) in pts:
            kk = a + 1 - j
            lhs = Fraction(Lval(j, v) * 2 * v ** 2 * (v + 1) ** 5
                           * diff(kk, 0, a, v), factorial(kk))
            require(lhs == Nhat_val(j, a, v),
                    "G2: N-form mismatch at j=%d a=%d v=%d" % (j, a, v))
            n += 1
    stats["g2_nform"] = {"checks": n, "grid": "a in [8,22] x v in [4,18] + sparse",
                         "sparse": [list(p) for p in NFORM_SPARSE],
                         "status": "PASS"}


def g3_rcert(stats):
    res = {}
    for j in (2, 3, 4, 5):
        sh = pshift(from_table(JR[j]), 8, 4)
        require(all(c >= 0 for c in sh.values()),
                "G3: R_%d shifted has negative coefficient" % j)
        require(sh.get((0, 0)) == R_CONST[j], "G3: R_%d shifted const mismatch" % j)
        require(R_CONST[j] > 0, "G3: R_%d const not positive" % j)
        res["j%d" % j] = {"n_coeffs": len(sh), "const": R_CONST[j]}
    stats["g3_rcert"] = {**res, "status": "PASS"}


def g4_gcert(stats):
    res = {}
    for j in (2, 3, 4, 5):
        m = JM[j]
        G = Gpoly(j)
        # identity vs direct TRUNC formula on a grid (degrees: j=2 -> a-deg 6,
        # v-deg 13; j=3 -> a-deg 7; j=4 -> a-deg 9; j=5 -> a-deg 11, v-deg 16;
        # use 12x18 grid)
        for a in range(0, 12):
            for v in range(0, 18):
                A = peval2(A_of(j), a, v)
                B = peval2(B_of(j), a, v)
                direct = G_SCALE[j] * (sum(comb(a, i) * A * v ** (m - i) if v >= 0 or True else 0
                                          for i in range(m + 1)) - v ** m * B)
                require(peval2(G, a, v) == direct,
                        "G4: G' identity fails at j=%d a=%d v=%d" % (j, a, v))
        sh = pshift(G, 8, 4)
        require(all(c >= 0 for c in sh.values()),
                "G4: G'_%d shifted has negative coefficient" % j)
        require(sh.get((0, 0)) == G_CONST[j], "G4: G'_%d shifted const mismatch" % j)
        require(G_CONST[j] > 0, "G4: G'_%d const not positive" % j)
        res["j%d" % j] = {"m": m, "scale": G_SCALE[j],
                          "n_coeffs_shifted": len(sh), "const": G_CONST[j]}
    stats["g4_gcert"] = {**res, "status": "PASS"}


def g5_census(stats):
    n = 0
    for j in (2, 3, 4, 5):
        for a in range(6, 31):
            for v in range(4, 16):
                require(diff(a + 1 - j, 0, a, v) > 0,
                        "G5: census non-positive at j=%d a=%d v=%d" % (j, a, v))
                n += 1
        for (a, v) in CENSUS_SPARSE:
            require(diff(a + 1 - j, 0, a, v) > 0,
                    "G5: sparse non-positive at j=%d a=%d v=%d" % (j, a, v))
            n += 1
    deep = 0
    k1zeros = 0
    k0zeros = 0
    for j in (6, 7, 8, 9):
        for a in range(8, 41):
            for v in range(4, 11):
                d = diff(a + 1 - j, 0, a, v)
                kk = a + 1 - j
                require(d >= 0,
                        "G5: deep census negative at j=%d a=%d v=%d" % (j, a, v))
                if kk >= 2:
                    require(d > 0,
                            "G5: deep census zero at k>=2, j=%d a=%d v=%d" % (j, a, v))
                elif d == 0:
                    # kk in {0,1}: structural zeros d_0(0)=0 (t=0 board
                    # identity) and d_1(0)=0 (t=1 identity, exactly the
                    # v <= a-2 cases of T1-CLOSED-FORM, K8404)
                    if kk == 1:
                        k1zeros += 1
                    else:
                        k0zeros += 1
                deep += 1
    stats["g5_census"] = {"checks": n, "deep_checks_j6to9": deep,
                          "deep_structural_zeros_k1": k1zeros,
                          "deep_structural_zeros_k0": k0zeros,
                          "grid": "a in [6,30] x v in [4,15] + sparse; deep j in [6,9] a in [8,40] x v in [4,10]",
                          "status": "PASS"}


def g6_stir(stats):
    # exact Stirling second kind via recurrence
    def S_exact(N, K):
        s = [[0] * (K + 1) for _ in range(N + 1)]
        s[0][0] = 1
        for i in range(1, N + 1):
            for k in range(1, min(i, K) + 1):
                s[i][k] = k * s[i - 1][k] + s[i - 1][k - 1]
        return s[N][K]
    n = 0
    for p in range(1, 21):
        require(p * (p + 1) // 2 == S_exact(p + 1, p), "G6: S(n+1,n)")
        require(p * (p + 1) * (p + 2) * (3 * p + 1) // 24 == S_exact(p + 2, p),
                "G6: S(n+2,n) at n=%d" % p)
        require(p ** 2 * (p + 1) ** 2 * (p + 2) * (p + 3) // 48 == S_exact(p + 3, p),
                "G6: S(n+3,n) at n=%d" % p)
        num = p * (p + 1) * (p + 2) * (p + 3) * (p + 4) * (15 * p ** 3 + 30 * p ** 2 + 5 * p - 2)
        require(num // 5760 == S_exact(p + 4, p), "G6: S(n+4,n) at n=%d" % p)
        num5 = p ** 2 * (p + 1) ** 2 * (p + 2) * (p + 3) * (p + 4) * (p + 5) * (3 * p ** 2 + 7 * p - 2)
        require(num5 // 11520 == S_exact(p + 5, p), "G6: S(n+5,n) at n=%d" % p)
        n += 5
    stats["g6_stir"] = {"checks": n, "status": "PASS"}


def main():
    stats = {"theorem": "V4-LOW-J2345",
             "statement": ("for all integers a >= 8, v >= 4, j in {2,3,4,5}: "
                           "d_{a+1-j}(0)|(a,v) > 0 (t=0 column positive at "
                           "k = a-1, a-2, a-3, a-4 on the v >= 4 side)"),
             "slices": {"j=2": "k=a-1, m=2, cert consts R=3296832 G=37818326784 (2*v^2*G)",
                        "j=3": "k=a-2, m=1, cert consts R=229090752 G=497612160576",
                        "j=4": "k=a-3, m=1, cert consts R=365832460800 G=6308757113241600",
                        "j=5": "k=a-4, m=1, cert consts R=3431614464000 G=328926256538112000"},
             "engine": "identical to K8400/K8401/K8402 kit engine",
             }
    gates = [g1_reg, g2_nform, g3_rcert, g4_gcert, g5_census, g6_stir]
    for g in gates:
        g(stats)
    stats["status"] = "ALL PASS"
    out = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                       "output", "v4low_verification.json")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w") as f:
        json.dump(stats, f, indent=2, sort_keys=True)
        f.write("\n")
    print("ALL PASS: %d gates, output %s" % (len(gates), out))


if __name__ == "__main__":
    main()
