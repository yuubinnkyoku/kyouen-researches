#!/usr/bin/env python3
"""V4-LOW kit verifier (K8403, fast lane; postscripts 0730z, 0745z).

POSTSCRIPT 2 (0745z fast lane session, same kit): slices j=6 (k=a-5)
and j=7 (k=a-6) added. The N-forms were derived by exact rational
interpolation (EXP-POLY, K8401: per-v 26/30-point linear solve in a,
out-of-sample verified, then coefficient-wise v-fits; the pinned
R_5/W_5 tables were first reconstructed EXACTLY by the same
machinery, validating it), tied to the engine (222/222 and 220/220
grid points), and both certificates were found with m=1 (M-DESCENT
continues 4,2,1,1,1,1,1). Structural feature: R_6 carries an
(a-5)(a-4) factor and R_7 an (a-6)(a-5)(a-4) factor (R_5 carries
(a-4)); like R_5, the factored polynomials shift all-nonneg at (8,4)
DIRECTLY, so G3 keeps the identical gate structure for j in {2..7}
(no division). L_j = (D_j/2) v^{j-1} (v+1)^{j-1} continues with
D_6 = 2903040, D_7 = 5806080. G5 becomes a unified census with the
structural k-rules of the t=0 column (k=0: board identity zero;
k=1: T1-CLOSED-FORM exact, K8404; k=2: T2-EXACT band, K8409;
k>=3: positive finite ground truth), main j in {2..7}, deep
j in {8..11}: the two k=2 zeros the previous deep census flagged
((11,4),(12,4)) are exactly the T2-EXACT band. G6 gains S(n+6,n),
S(n+7,n). New G7-T2CENSUS pins the T2-EXACT zero set and the
six-term vanishing mechanism inside the band.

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

  Theorem V4-LOW-J234567 (2-variable universal, six slices).
  For all integers a >= 8, v >= 4 and j in {2,3,4,5,6,7}:
      d_{a+1-j}(0)|(a,v) > 0.
  I.e. the t=0 column is strictly positive at k = a-1, a-2, a-3,
  a-4, a-5, a-6 on every board with v >= 4, a >= 8 -- the first six
  slices below the band top of Conjecture LOW-DIAG-NONNEG-V4
  (K8400), for the v >= 4 side.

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
     j=6: L=1451520 v^5 (v+1)^5, analogous
     j=7: L=2903040 v^6 (v+1)^6, analogous
  Nhat_j := L_j N_j = (v+1)^a A_j - v^a B_j, where
     A_j = v^{p_j} R_j  (p = 4, 5, 6, 7, 8, 9 for j = 2..7)
     B_j = FACT_j * W_j with
        FACT_2 = (a-1)(v+1)^6
        FACT_3 = (a-2)(a-1)(v-1)(v+1)^7
        FACT_4 = (a-3)(a-2)(a-1)(v-1)(v+1)^8
        FACT_5 = (a-4)(a-3)(a-2)(a-1)(v-1)(v+1)^9
        FACT_6 = (a-5)(a-4)(a-3)(a-2)(a-1)(v-1)(v+1)^10
        FACT_7 = (a-6)(a-5)(a-4)(a-3)(a-2)(a-1)(v-1)(v+1)^11
     R_6 carries the extra factor pair (a-5)(a-4) and R_7 the triple
     (a-6)(a-5)(a-4) inside the pinned tables; like R_5's (a-4),
     these are positive on a >= 8 and the factored R_j shifts
     all-nonneg at (8,4) directly (G3).
  (1) R_j > 0 for a >= 8, v >= 4: shifted certificate at (8,4),
      all-nonneg, const > 0 (G3).
  (2) TRUNC (hand, binomial theorem, omitted terms positive):
      (1+1/v)^a >= sum_{i<=m} C(a,i)/v^i, C(a,i) >= 0.
      Hand step: Nhat_j = v^a[(1+1/v)^a A_j - B_j]
                >= v^a[sum_{i<=m} C(a,i) A_j / v^i - B_j]
                = v^{a-m} G'_m,  G'_m := sum_{i<=m} C(a,i) A_j v^{m-i} - v^m B_j.
  (3) G'_m > 0 for a >= 8, v >= 4: shifted certificate at (8,4),
      all-nonneg, const > 0 (G4).  m = 2 (j=2), m = 1 (j=3..7).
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
  G2-NFORM    for j in {2..7}: the identity
              L_j * 2 v^2 (v+1)^5 * d_{a+1-j}(0)/(a+1-j)! == Nhat_j(a,v)
              on grid a in [8,22] x v in [4,18] plus sparse points
              (exact Fractions).
  G3-RCERT    R_2, ..., R_7 shifted at (8,4): all coefficients
              >= 0, pinned positive constant terms.
  G4-GCERT    scaled G'_m constructed from the pinned tables by exact
              integer polynomial arithmetic; identity vs the direct
              TRUNC formula on a degree-sized grid (>= deg+1 points
              per variable, so a per-variable identity proof;
              12x18 for j in {2..5}, 14x18 for j=6, 16x20 for j=7);
              shifted at (8,4): all-nonneg, pinned positive constants.
  G5-CENSUS   unified finite ground truth with the structural
              k-rules: k=0 -> d=0 (board identity, universal);
              k=1 -> d equals the T1-CLOSED-FORM value exactly
              (K8404, universal); k=2 -> d=0 iff v <= (a-3)//2, else
              d>0 (T2-EXACT, K8409, universal a>=6); k>=3 -> d>0
              (finite ground truth; universal where the theorem
              covers it). Main j in {2..7}: a in [6,30] x v in
              [4,15] (includes the a in {6,7} boundary, outside the
              universal claim) plus sparse large points; deep
              j in {8..11}: a in [max(8,j-1),40] x v in [4,10]
              (finite observation, NOT covered by the theorem).
  G6-STIR     near-diagonal Stirling sanity (used in the derivation):
              S(n+2,n), ..., S(n+7,n) closed forms vs
              exact recurrence, n in [1,20].  (The G2 engine tie is
              the actual correctness anchor; this gate documents the
              derivation.)
  G7-T2CENSUS T2-EXACT regression (K8409): d_2(0)|(a,v) = 0 iff
              0 <= v <= (a-3)//2 on a in [6,30] x v in [0,50];
              inside the band also NumL(0)=NumL(1)=0, d_2=NumL(2)
              and all six NumL(2) summands vanish individually
              (mechanism of the band zeros).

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


def NumL_terms(a, t, v):
    """The six signed summands of NumL_a (same decomposition)."""
    N = t * (v + 1)
    tv = t * v
    t1 = prodr(N - j for j in range(4, a)) * prodr(tv - i for i in range(0, 4))
    t2 = (t - 1) * t * prodr(N - j for j in range(4, a)) * prodr(tv - i for i in range(0, 3))
    t3 = tv * prodr(N - j for j in range(1, a))
    t4 = (t - a) * t * prodr(N - j for j in range(1, a))
    t5 = prodr(tv - i for i in range(0, a))
    t6 = (t - 1) * t * prodr(tv - i for i in range(0, a - 1))
    return (4 * t1, 2 * t2, -2 * t3, -t4, -2 * t5, -t6)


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

R6_TABLE = [
    ((0, 0), 12541132800), ((0, 1), -4807434240), ((0, 2), 35951247360), ((0, 3), 17505331200),
    ((0, 4), -61341235200), ((0, 5), -60539996160), ((0, 6), -19520040960), ((0, 7), -2090188800),
    ((1, 0), -10528911360), ((1, 1), -4973916672), ((1, 2), -8374920192), ((1, 3), 1039305600),
    ((1, 4), 81864017280), ((1, 5), 101749738752), ((1, 6), 44238776832), ((1, 7), 6752626560),
    ((1, 8), -17285760), ((1, 9), -45964800), ((2, 0), 3064642560), ((2, 1), 5044765824),
    ((2, 2), -6044645376), ((2, 3), -18695684448), ((2, 4), -55116518688), ((2, 5), -77385367584),
    ((2, 6), -44436718368), ((2, 7), -9446411520), ((2, 8), -9067968), ((2, 9), 153457920),
    ((3, 0), -344977920), ((3, 1), -1384879104), ((3, 2), 2959171264), ((3, 3), 13280825376),
    ((3, 4), 26687755248), ((3, 5), 37604310856), ((3, 6), 27135408888), ((3, 7), 7842350712),
    ((3, 8), 124461064), ((3, 9), -215383392), ((4, 0), 1935360), ((4, 1), 68122656),
    ((4, 2), -863466912), ((4, 3), -5060151432), ((4, 4), -10694961144), ((4, 5), -14511522564),
    ((4, 6), -11936050812), ((4, 7), -4432002372), ((4, 8), -196589988), ((4, 9), 168648480),
    ((5, 0), 4838400), ((5, 1), 51593472), ((5, 2), 328661088), ((5, 3), 1507503312),
    ((5, 4), 3590791596), ((5, 5), 4944405606), ((5, 6), 4216229514), ((5, 7), 1826676306),
    ((5, 8), 148565886), ((5, 9), -81776520), ((6, 0), -967680), ((6, 1), -15067584),
    ((6, 2), -95667264), ((6, 3), -376960752), ((6, 4), -948111192), ((6, 5), -1402605729),
    ((6, 6), -1220898483), ((6, 7), -562874067), ((6, 8), -64644111), ((6, 9), 25596648),
    ((7, 0), 69120), ((7, 1), 1799424), ((7, 2), 15436416), ((7, 3), 67526784),
    ((7, 4), 181465092), ((7, 5), 296427666), ((7, 6), 274219038), ((7, 7), 128968902),
    ((7, 8), 16962402), ((7, 9), -5192208), ((8, 1), -82656), ((8, 2), -1255968),
    ((8, 3), -7422408), ((8, 4), -23314536), ((8, 5), -43169553), ((8, 6), -44408259),
    ((8, 7), -21463659), ((8, 8), -2587095), ((8, 9), 660240), ((9, 2), 40544),
    ((9, 3), 434448), ((9, 4), 1844724), ((9, 5), 4081322), ((9, 6), 4852134),
    ((9, 7), 2502654), ((9, 8), 183554), ((9, 9), -47880), ((10, 3), -10080),
    ((10, 4), -78120), ((10, 5), -231147), ((10, 6), -331569), ((10, 7), -193473),
    ((10, 8), 3339), ((10, 9), 1512), ((11, 4), 1260), ((11, 5), 6678),
    ((11, 6), 12474), ((11, 7), 8946), ((11, 8), -1386), ((12, 5), -63),
    ((12, 6), -189), ((12, 7), -189), ((12, 8), 63),
]

W6_TABLE = [
    ((0, 0), 24192), ((0, 1), -193536), ((0, 2), 411264), ((0, 3), 48384),
    ((0, 4), -580608), ((1, 0), -103920), ((1, 1), 721632), ((1, 2), -1400208),
    ((1, 3), 327504), ((1, 4), 868800), ((1, 5), -430512), ((1, 6), 383040),
    ((2, 0), 172132), ((2, 1), -1032932), ((2, 2), 1898752), ((2, 3), -970016),
    ((2, 4), -503732), ((2, 5), 819268), ((2, 6), -404208), ((3, 0), -138768),
    ((3, 1), 737940), ((3, 2), -1334760), ((3, 3), 887880), ((3, 4), 106176),
    ((3, 5), -412188), ((3, 6), 153720), ((4, 0), 58499), ((4, 1), -288379),
    ((4, 2), 522830), ((4, 3), -398230), ((4, 4), 63791), ((4, 5), 66689),
    ((4, 6), -25200), ((5, 0), -13041), ((5, 1), 62433), ((5, 2), -115290),
    ((5, 3), 100170), ((5, 4), -37485), ((5, 5), 1701), ((5, 6), 1512),
    ((6, 0), 1449), ((6, 1), -6993), ((6, 2), 13482), ((6, 3), -12978),
    ((6, 4), 6237), ((6, 5), -1197), ((7, 0), -63), ((7, 1), 315),
    ((7, 2), -630), ((7, 3), 630), ((7, 4), -315), ((7, 5), 63),
]

R7_TABLE = [
    ((0, 0), 183936614400), ((0, 1), 12541132800), ((0, 2), 612750458880), ((0, 3), 902009364480),
    ((0, 4), -553783910400), ((0, 5), -1466557747200), ((0, 6), -892080967680), ((0, 7), -226413895680),
    ((0, 8), -20901888000), ((1, 0), -183175188480), ((1, 1), -184481141760), ((1, 2), -373968976896),
    ((1, 3), -571862013696), ((1, 4), 951409336320), ((1, 5), 2435345544960), ((1, 6), 1816556276736),
    ((1, 7), 588058857216), ((1, 8), 72741565440), ((1, 9), -575043840), ((1, 10), -439764480),
    ((2, 0), 68852229120), ((2, 1), 147211603200), ((2, 2), 61559380224), ((2, 3), -82804115520),
    ((2, 4), -868508275968), ((2, 5), -1900545122304), ((2, 6), -1690338614400), ((2, 7), -690335349696),
    ((2, 8), -112018923648), ((2, 9), 1373442048), ((2, 10), 1570334976), ((3, 0), -11946009600),
    ((3, 1), -46253221632), ((3, 2), 4299438720), ((3, 3), 184580472256), ((3, 4), 523075865344),
    ((3, 5), 968415986800), ((3, 6), 981367467392), ((3, 7), 496355285536), ((3, 8), 104230454336),
    ((3, 9), -888147696), ((3, 10), -2412094496), ((4, 0), 836801280), ((4, 1), 6181479360),
    ((4, 2), -6052251072), ((4, 3), -85599323824), ((4, 4), -227744848464), ((4, 5), -385315140952),
    ((4, 6), -419249885768), ((4, 7), -252300720504), ((4, 8), -66890232584), ((4, 9), -418226592),
    ((4, 10), 2125909296), ((5, 0), 34836480), ((5, 1), 191624832), ((5, 2), 3958647840),
    ((5, 3), 27021095584), ((5, 4), 77492667840), ((5, 5), 131722869684), ((5, 6), 147348632620),
    ((5, 7), 99094506252), ((5, 8), 31637757732), ((5, 9), 977480560), ((5, 10), -1202924856),
    ((6, 0), -15966720), ((6, 1), -225106560), ((6, 2), -1523642400), ((6, 3), -7209962592),
    ((6, 4), -21282968028), ((6, 5), -38307990546), ((6, 6), -44092793346), ((6, 7), -31394523930),
    ((6, 8), -11350593450), ((6, 9), -679861140), ((6, 10), 461166804), ((7, 0), 2073600),
    ((7, 1), 41236992), ((7, 2), 325984320), ((7, 3), 1504224576), ((7, 4), 4558944360),
    ((7, 5), 8845616424), ((7, 6), 10780102209), ((7, 7), 8001803091), ((7, 8), 3106817079),
    ((7, 9), 266579691), ((7, 10), -122702712), ((8, 0), -103680), ((8, 1), -3585600),
    ((8, 2), -39132288), ((8, 3), -214109616), ((8, 4), -712710036), ((8, 5), -1520205978),
    ((8, 6), -2022870993), ((8, 7), -1591523271), ((8, 8), -644370495), ((8, 9), -65454957),
    ((8, 10), 22728132), ((9, 1), 125568), ((9, 2), 2485536), ((9, 3), 18840992),
    ((9, 4), 75946160), ((9, 5), 185232464), ((9, 6), 276940261), ((9, 7), 237810575),
    ((9, 8), 99895627), ((9, 9), 10089375), ((9, 10), -2879464), ((10, 2), -65184),
    ((10, 3), -912128), ((10, 4), -5105604), ((10, 5), -15243830), ((10, 6), -26504065),
    ((10, 7), -25668447), ((10, 8), -11351935), ((10, 9), -883617), ((10, 10), 238140),
    ((11, 3), 18368), ((11, 4), 191016), ((11, 5), 789096), ((11, 6), 1684739),
    ((11, 7), 1909593), ((11, 8), 918645), ((11, 9), 23345), ((11, 10), -11592),
    ((12, 4), -2940), ((12, 5), -22470), ((12, 6), -65499), ((12, 7), -91245),
    ((12, 8), -50421), ((12, 9), 3129), ((12, 10), 252), ((13, 5), 252),
    ((13, 6), 1323), ((13, 7), 2457), ((13, 8), 1701), ((13, 9), -315),
    ((14, 6), -9), ((14, 7), -27), ((14, 8), -27), ((14, 9), 9),
]

W7_TABLE = [
    ((0, 0), 8064), ((0, 1), -104832), ((0, 2), 459648), ((0, 3), -669312),
    ((0, 4), -274176), ((0, 5), 967680), ((1, 0), -41360), ((1, 1), 469136),
    ((1, 2), -1794096), ((1, 3), 2450256), ((1, 4), -98976), ((1, 5), -1579392),
    ((1, 6), 728288), ((1, 7), -610784), ((2, 0), 85236), ((2, 1), -827516),
    ((2, 2), 2759032), ((2, 3), -3663440), ((2, 4), 1280212), ((2, 5), 1157908),
    ((2, 6), -1455296), ((2, 7), 684600), ((3, 0), -89168), ((3, 1), 739186),
    ((3, 2), -2200338), ((3, 3), 2895984), ((3, 4), -1428420), ((3, 5), -465150),
    ((3, 6), 843110), ((3, 7), -295204), ((4, 0), 50757), ((4, 1), -367276),
    ((4, 2), 1007489), ((4, 3), -1311940), ((4, 4), 744359), ((4, 5), 10724),
    ((4, 6), -195853), ((4, 7), 61740), ((5, 0), -16100), ((5, 1), 105462),
    ((5, 2), -273882), ((5, 3), 354816), ((5, 4), -227976), ((5, 5), 50022),
    ((5, 6), 13958), ((5, 7), -6300), ((6, 0), 2814), ((6, 1), -17346),
    ((6, 2), 43680), ((6, 3), -57288), ((6, 4), 40782), ((6, 5), -14322),
    ((6, 6), 1428), ((6, 7), 252), ((7, 0), -252), ((7, 1), 1512),
    ((7, 2), -3780), ((7, 3), 5040), ((7, 4), -3780), ((7, 5), 1512),
    ((7, 6), -252), ((8, 0), 9), ((8, 1), -54), ((8, 2), 135),
    ((8, 3), -180), ((8, 4), 135), ((8, 5), -54), ((8, 6), 9),
]

# per-j structure: A_j = v^p * R_j ; B_j = FACT_j(a,v) * W_j
JP = {2: 4, 3: 5, 4: 6, 5: 7, 6: 8, 7: 9}      # v-power in A_j
JR = {2: R2_TABLE, 3: R3_TABLE, 4: R4_TABLE, 5: R5_TABLE,
      6: R6_TABLE, 7: R7_TABLE}
JW = {2: W2_TABLE, 3: W3_TABLE, 4: W4_TABLE, 5: W5_TABLE,
      6: W6_TABLE, 7: W7_TABLE}
# FACT_j as (a-poly as (i, c) pairs meaning sum c*a^i), (v-1 exponent), (v+1 exponent)
JFACT = {2: ([(1, 1), (0, -1)], 0, 6),            # (a-1), (v-1)^0, (v+1)^6
         3: ([(2, 1), (1, -3), (0, 2)], 1, 7),    # (a-2)(a-1)
         4: ([(3, 1), (2, -6), (1, 11), (0, -6)], 1, 8),  # (a-3)(a-2)(a-1)
         5: ([(4, 1), (3, -10), (2, 35), (1, -50), (0, 24)], 1, 9),  # (a-4)..(a-1)
         6: ([(5, 1), (4, -15), (3, 85), (2, -225), (1, 274), (0, -120)], 1, 10),
         7: ([(6, 1), (5, -21), (4, 175), (3, -735), (2, 1624), (1, -1764), (0, 720)], 1, 11)}
JL = {2: (12, 1, 1), 3: (24, 2, 2), 4: (2880, 3, 3), 5: (5760, 4, 4),
      6: (1451520, 5, 5), 7: (2903040, 6, 6)}  # L_j = c v^x (v+1)^y
JM = {2: 2, 3: 1, 4: 1, 5: 1, 6: 1, 7: 1}     # truncation order m
# R_j shifted-at-(8,4) pinned constant terms (direct shift, factors
# kept inside the tables, same structure for all j in {2..7}).
R_CONST = {2: 3296832, 3: 229090752, 4: 365832460800, 5: 3431614464000,
           6: 1026962012160000, 7: 197522841600000}
G_SCALE = {2: 2, 3: 1, 4: 1, 5: 1, 6: 1, 7: 1}  # pinned poly = G_SCALE * G'_m
G_CONST = {2: 37818326784, 3: 497612160576, 4: 6308757113241600,
           5: 328926256538112000,
           6: 508150925147013120000, 7: 529907373460684800000}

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
    for j in (2, 3, 4, 5, 6, 7):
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
    for j in (2, 3, 4, 5, 6, 7):
        sh = pshift(from_table(JR[j]), 8, 4)
        require(all(c >= 0 for c in sh.values()),
                "G3: R_%d shifted has negative coefficient" % j)
        require(sh.get((0, 0)) == R_CONST[j], "G3: R_%d shifted const mismatch" % j)
        require(R_CONST[j] > 0, "G3: R_%d const not positive" % j)
        res["j%d" % j] = {"n_coeffs": len(sh), "const": R_CONST[j]}
    stats["g3_rcert"] = {**res, "status": "PASS"}


def g4_gcert(stats):
    res = {}
    for j in (2, 3, 4, 5, 6, 7):
        m = JM[j]
        G = Gpoly(j)
        # identity vs direct TRUNC formula on a degree-sized grid
        # (>= deg+1 distinct values per variable proves the bivariate
        # identity: per-variable root counting); 12x18 for j<=5
        # (unchanged), 14x18 for j=6, 16x20 for j=7.
        da = max(k[0] for k in G)
        dv = max(k[1] for k in G)
        for a in range(0, max(12, da + 1)):
            for v in range(0, max(18, dv + 1)):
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
    # Unified census with the structural k-rules of the t=0 column:
    #   k=0: d = 0 (board identity, universal);
    #   k=1: d equals the T1-CLOSED-FORM value exactly (K8404, universal);
    #   k=2: d = 0 iff v <= (a-3)//2, else d > 0 (T2-EXACT, K8409,
    #        universal a >= 6);
    #   k>=3: d > 0 (finite ground truth on the grid; universal only
    #        where the theorem covers it).
    # For j in {2..5} the rules reduce exactly to the previous
    # unconditional d > 0 (k >= 2 and the T2 band never meets v >= 4
    # there), so the published j=2..5 behavior is regression-stable.
    n = 0
    z = [0, 0, 0]  # k0 zeros, k1 zeros, k2 band zeros

    def kcheck(k, a, v, d):
        nonlocal n
        n += 1
        if k == 0:
            require(d == 0, "G5: k=0 nonzero at a=%d v=%d" % (a, v))
            z[0] += 1
        elif k == 1:
            cf = 3 * (a - 5)
            for i in range(0, a - 1):
                cf *= (v - i)
            require(d == cf, "G5: k=1 T1 mismatch at a=%d v=%d" % (a, v))
            if d == 0:
                z[1] += 1
        elif k == 2:
            if v <= (a - 3) // 2:
                require(d == 0, "G5: k=2 band nonzero at a=%d v=%d" % (a, v))
                z[2] += 1
            else:
                require(d > 0, "G5: k=2 non-positive at a=%d v=%d" % (a, v))
        else:
            require(d > 0, "G5: census non-positive at a=%d v=%d k=%d" % (a, v, k))

    for j in (2, 3, 4, 5, 6, 7):
        for a in range(6, 31):
            for v in range(4, 16):
                kk = a + 1 - j
                kcheck(kk, a, v, diff(kk, 0, a, v))
        for (a, v) in CENSUS_SPARSE:
            kk = a + 1 - j
            kcheck(kk, a, v, diff(kk, 0, a, v))
    deep = 0
    for j in (8, 9, 10, 11):
        for a in range(max(8, j - 1), 41):
            for v in range(4, 11):
                kk = a + 1 - j
                kcheck(kk, a, v, diff(kk, 0, a, v))
                deep += 1
    stats["g5_census"] = {"checks": n, "deep_checks_j8to11": deep,
                         "structural_zeros": {"k0": z[0], "k1": z[1], "k2_band": z[2]},
                         "grid": ("j in [2,7]: a in [6,30] x v in [4,15] + sparse; "
                                  "deep j in [8,11] a in [max(8,j-1),40] x v in [4,10]"),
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
        num6 = (p * (p + 1) * (p + 2) * (p + 3) * (p + 4) * (p + 5) * (p + 6)
                * (63 * p ** 5 + 315 * p ** 4 + 315 * p ** 3 - 91 * p ** 2 - 42 * p + 16))
        require(num6 // 2903040 == S_exact(p + 6, p), "G6: S(n+6,n) at n=%d" % p)
        num7 = (p ** 2 * (p + 1) ** 2 * (p + 2) * (p + 3) * (p + 4) * (p + 5)
                * (p + 6) * (p + 7) * (9 * p ** 4 + 54 * p ** 3 + 51 * p ** 2 - 58 * p + 16))
        require(num7 // 5806080 == S_exact(p + 7, p), "G6: S(n+7,n) at n=%d" % p)
        n += 7
    stats["g6_stir"] = {"checks": n, "status": "PASS"}


def g7_t2census(stats):
    # T2-EXACT regression (K8409): d_2(0)|(a,v) = 0 iff 0 <= v <=
    # (a-3)//2 (a >= 6), strictly positive outside. Zero-set
    # exactness on a finite grid plus the six-term vanishing
    # mechanism inside the band (each NumL(2) summand is 0 there:
    # v=0 via the tv factors, v>=1 via j=2v+2 in [4,a-1] killing
    # t1..t4 and i=2v in [0,a-1] killing t5,t6).
    n = 0
    nterm = 0
    for a in range(6, 31):
        for v in range(0, 51):
            d = diff(2, 0, a, v)
            inband = v <= (a - 3) // 2
            if inband:
                require(d == 0, "G7: band nonzero at a=%d v=%d" % (a, v))
                require(NumL_a(a, 0, v) == 0 and NumL_a(a, 1, v) == 0,
                        "G7: band NumL(0)/NumL(1) nonzero at a=%d v=%d" % (a, v))
                require(d == NumL_a(a, 2, v),
                        "G7: band d_2 != NumL(2) at a=%d v=%d" % (a, v))
                for term in NumL_terms(a, 2, v):
                    require(term == 0,
                            "G7: band summand nonzero at a=%d v=%d" % (a, v))
                    nterm += 1
            else:
                require(d > 0, "G7: outside-band non-positive at a=%d v=%d" % (a, v))
            n += 1
    stats["g7_t2census"] = {"checks": n, "band_summand_checks": nterm,
                            "grid": "a in [6,30] x v in [0,50]",
                            "status": "PASS"}


def main():
    stats = {"theorem": "V4-LOW-J234567",
             "statement": ("for all integers a >= 8, v >= 4, j in {2,3,4,5,6,7}: "
                           "d_{a+1-j}(0)|(a,v) > 0 (t=0 column positive at "
                           "k = a-1, ..., a-6 on the v >= 4 side)"),
             "slices": {"j=2": "k=a-1, m=2, cert consts R=3296832 G=37818326784 (2*v^2*G)",
                        "j=3": "k=a-2, m=1, cert consts R=229090752 G=497612160576",
                        "j=4": "k=a-3, m=1, cert consts R=365832460800 G=6308757113241600",
                        "j=5": "k=a-4, m=1, cert consts R=3431614464000 G=328926256538112000",
                        "j=6": "k=a-5, m=1, cert consts R=1026962012160000 G=508150925147013120000",
                        "j=7": "k=a-6, m=1, cert consts R=197522841600000 G=529907373460684800000"},
             "engine": "identical to K8400/K8401/K8402 kit engine",
             }
    gates = [g1_reg, g2_nform, g3_rcert, g4_gcert, g5_census, g6_stir,
             g7_t2census]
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
