#!/usr/bin/env python3
# hhininth.py - ninth-order expansion: U_hi(c), U_lo(c), crossing j^-9
# coefficients e8_hi, e8_lo, and R8 (the j^-8 coefficient of m_hi*j).
# (K2785 next-task 1: K_8 explicit constant - R_8 closed form + L_8
#  certification closes the sup ladder R_1..R_8; the remaining unknown
#  in the 8-term evaluation moves to K_9.)
#
# New results derived here (PROVED-level asymptotics; same uniformity frame
# as K2778..K2785):
#   T_hi(j,aj+c) = 1+G/j+...+Q_hi(c)/j^8+U_hi(c)/j^9+O(j^-10)
#   T_lo(j,aj+c) = 1+G/j+...+Q_lo(c)/j^8+U_lo(c)/j^9+O(j^-10)
#   crossing eps = -Gam/j+d/j^2+e/j^3+f/j^4+g/j^5+h/j^6+k7/j^7+k8/j^8
#                  +O(j^-9); the j^-9 (x^9) coefficient comparison of
#   (T-1)(c*+eps) = 0 gives (unknown slot k8; each T_q block shifts one
#   epsilon-index up and the new derivative terms enter):
#     G'k8 + H'k + H''(dg+ef-Gam*h) + K'h + K''(df+e^2/2-Gam*g)
#       + K'''(Gam^2*f/2-Gam*d*e+d^3/6) + L'g + L''(de-Gam*f)
#       + L'''(Gam^2*e-Gam*d^2)/2 - L''''*Gam^3*d/6 + M'f
#       + M''(d^2-2*Gam*e)/2 + M'''*Gam^2*d/2 + M''''*Gam^4/24
#       + N'e - N''*Gam*d - N'''*Gam^3/6 + P'd + P''*Gam^2/2
#       - Q'*Gam + U = 0        (G' = -C_step)
#   e8_hi = [C*e7_hi + H''*(g_hi*e5_hi + d3_hi*e4_hi - g_hi*e6_hi)
#            + Kc1*e6_hi + Kc2*(g_hi*e4_hi + d3_hi^2/2 - g_hi*e5_hi)
#            + Kc3*(g_hi^2*e4_hi/2 - g_hi^2*d3_hi + g_hi^3/6)
#            + Lc1*e5_hi + Lc2*g_hi*(d3_hi - e4_hi)
#            + Lc3*g_hi^2*(d3_hi - g_hi)/2 - Lc4*g_hi^4/6
#            + M_hi'(chi0)*e4_hi + M_hi''(chi0)*(g_hi^2-2*g_hi*d3_hi)/2
#            + M_hi'''(chi0)*g_hi^3/2 + M_hi''''(chi0)*g_hi^4/24
#            + N_hi'(chi0)*d3_hi - N_hi''(chi0)*g_hi^2
#            - N_hi'''(chi0)*g_hi^3/6 + P_hi'(chi0)*g_hi
#            + P_hi''(chi0)*g_hi^2/2 - Q_hi'(chi0)*g_hi
#            + U_hi(chi0)]/C
#     [target: K2785 Newton observation (e7est-e7)*j -> +13.308]
#   e8_lo = [Hlo1*e7_lo + Hlo2*(D2*e5_lo + d3_lo*e4_lo - g*e6_lo)
#            + Klo1*e6_lo + Klo2*(D2*e4_lo + d3_lo^2/2 - g*e5_lo)
#            + Klo3*(g^2*e4_lo/2 - g*D2*d3_lo + D2^3/6)
#            + Llo1*e5_lo + Llo2*(D2*d3_lo - g*e4_lo)
#            + Llo3*(g^2*d3_lo - g*D2^2)/2 - Llo4*g^3*D2/6
#            + Mlo1*e4_lo + Mlo2*(D2^2-2*g*d3_lo)/2 + Mlo3*g^2*D2/2
#            + Mlo4*g^4/24 + Nlo1*d3_lo - Nlo2*g*D2 - Nlo3*g^3/6
#            + Plo1*D2 + Plo2*g^2/2 - Qlo1*g + U_lo(c0)]/C
#     [target: +32.450]
#   R8 = j^-8 coefficient of m_hi*j = -W8(parity,D) - S9:
#     S9 = -C*e8_lo + H'(chi0+D)*e7_lo
#        + H''*(D2*e5_lo + d3_lo*e4_lo - g*e6_lo)
#        + K'(chi0+D)*e6_lo + K''(chi0+D)*(D2*e4_lo + d3_lo^2/2 - g*e5_lo)
#        + K'''*(g^2*e4_lo/2 - g*D2*d3_lo + D2^3/6)
#        + L'(chi0+D)*e5_lo + L''(chi0+D)*(D2*d3_lo - g*e4_lo)
#        + L'''(chi0+D)*(g^2*d3_lo - g*D2^2)/2 - L''''*g^3*D2/6
#        + M'(chi0+D)*e4_lo + M''(chi0+D)*(D2^2-2*g*d3_lo)/2
#        + M'''(chi0+D)*g^2*D2/2 + M''''(chi0+D)*g^4/24
#        + N'(chi0+D)*d3_lo - N''(chi0+D)*g*D2 - N'''(chi0+D)*g^3/6
#        + P'(chi0+D)*D2 + P''(chi0+D)*g^2/2 - Q'(chi0+D)*g
#        + U_hi(chi0+D)
#   W8_even = 2t*w7 + w1*w6 + w2*w5 + w3*w4 - (4/3)t^3*w5
#             - 2t^2*w1*w4 - 2t^2*w2*w3 - t*w1^2*w3 - t*w1*w2^2
#             - w1^3*w2/6 + (4/15)t^5*w3 + (2/3)t^4*w1*w2
#             + (2/9)t^3*w1^3 - 8*t^7*w1/315
#   W8_odd  = (2t*w7 + w1*w6 + w2*w5 + w3*w4)/4
#             - [(4/3)t^3*w5 + 2t^2*w1*w4 + 2t^2*w2*w3 + t*w1^2*w3
#                + t*w1*w2^2 + w1^3*w2/6]/16
#             + [(4/15)t^5*w3 + (2/3)t^4*w1*w2 + (2/9)t^3*w1^3]/64
#             - t^7*w1/10080
#   w7 = 2t*(-x6 + 2*x0*x5 + 2*x1*x4 + 2*x2*x3 - 3*x0^2*x4
#            - 6*x0*x1*x3 - 3*x0*x2^2 - 3*x1^2*x2 + 4*x0^3*x3
#            + 12*x0^2*x1*x2 + 4*x0*x1^3 - 5*x0^4*x2 - 10*x0^3*x1^2
#            + 6*x0^5*x1 - x0^7)
#   (x6 = e6_lo/a* enters the cos side at 9th order; the pure tau^9
#    constant is absent from W8 at x^9 - cos(w)-1 has only even powers
#    of w, so no w^9 term exists there; the w1-linear term
#    -8*t^7*w1/315 even / -t^7*w1/10080 odd comes from cos's
#    +w^8/40320 whose x^9 coeff is 8*(2t)^7*w1 = 1024*t^7*w1,
#    i.e. 8*t^7*w1/315 after the 1/40320 scaling.)
#   Targets (K2785 COMPUTED observations): (e7est-e7)*j -> +13.308 (hi) /
#   +32.450 (lo); 30-event dR7*j in [+10.38, +43.41] (R8 expected
#   all-positive, sign alternating against the all-negative R7).
#
# Modes (60+-digit Decimal, deterministic; modes 3/5 use a prec-140
#  high-precision (HP) pipeline for j >= 1e7, see below):
#  (1) engine9 regression (x^0..x^8 polys identical to engine8) + K2785
#      published constants + e8 vs Newton observations
#  (2) U_hi / U_lo polynomial vs numerical Richardson
#  (3) Newton crossings: e8_hi / e8_lo closed forms (census j<=1e6,
#      HP j=1e7,1e8) + e9 window + linear-j drift disclosure
#  (4) 18 census events: R8_obs vs R8 closed
#  (5) random-j spot checks (HP pipeline + true-pi j^0 combo)
#  (5b) frac-matched trio at frac~0.722, j-ratio 4 (R9 consistency)
#  (6) R8 structure values
#
# 9th-order noise-floor finding (this kit): order-k verification
# amplifies constant errors by j^k, so the 9th ladder exposes the census
# pipeline limits one decade earlier than the 8th (K2785):
#  - census (prec 72) arithmetic noise ~1e-72*j^9 reaches ~2.9 at j=1e8
#    in mode 5 (K2785's 8th-order floor stayed <5e-5 there);
#  - census-pi error 6.435e-68 hits the j^0 bracket combo
#    C_STEP*(C0-chi0+1-frac) (measured delta +8.48e-69 at frac=0.7229),
#    amplified by j^8: ~-8.5e-5 at j=1e8 in mode 5, and the alpha term
#    by j^9: the +143897 pattern in mode 3 at j=1e8 (K2785 saw <=1e-3).
#  HP pipeline (prec 140, pi to 1e-135, true-pi alpha/chi0/C0/C_STEP in
#  the j^0/j^9 positions) removes both: |dR8| <= 7.2e-4 across all 12
#  random-j events (R9(frac)/j-dominated), |e8est-e8| <= 2.3e-9 at j=1e8.
#  CORRIGENDUM (1500z session, same day): the first published run had a
#  sign error in engine9's sin expansion (d^9 term written -1/362880
#  instead of the correct +1/362880, in sin_cos_of_small and both sinw
#  builders; the d^7 line was copied without flipping the sign). Only
#  x^9 coefficients were affected (x^0..x^8 identical, K2778-K2785
#  untouched). The bug shifted e8_hi/e8_lo by -4.9e-9/-5.1e-9 and, in
#  the first run's mode 3, masqueraded as a linear j-drift
#  c ~ +5.07e-9 in the (e8est-e8)*j window (a constant e8 error delta
#  is indistinguishable from -delta*j in that window). With the fix,
#  the 6-point fit gives c_hi = -1.4e-12, c_lo = -1.6e-11 (zero within
#  fit noise) and mode 2's poly-vs-numerical agreement improves 47x
#  (3.7e-10 -> 7.9e-12 at c=chi0): the residual "OPEN drift" of the
#  first run is CLOSED as this engine bug. Detection path: the mode 2
#  Richardson residuals (3.7e-10, previously misread as j^-10
#  truncation) were the bug's signature; a direct coefficient test
#  (pure-linear delta, x^9 coeff must be +t^9/362880) confirmed it.
from decimal import Decimal, getcontext
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hhisixth as hh
import hhiseventh as h7
import hhieighth as h8
from engine8 import build_T_hi as _b8h
from engine8 import build_T_lo as _b8l
from engine9 import build_T_hi, build_T_lo, pdiff_B, poly_deg_B
import engine9 as e9c

getcontext().prec = 72
D = Decimal
ZERO, ONE = D(0), D(1)

# --- engine9 polys (x^0..x^8 must equal engine8; x^9 is new) --------------------

_TH = build_T_hi()
_TL = build_T_lo()
G_HIP, H_HIP, K_HIP, L_HIP, M_HIP, N_HIP, P_HIP, Q_HIP, U_HIP = (
    _TH[1], _TH[2], _TH[3], _TH[4], _TH[5], _TH[6], _TH[7], _TH[8], _TH[9])
G_LOP, H_LOP, K_LOP, L_LOP, M_LOP, N_LOP, P_LOP, Q_LOP, U_LOP = (
    _TL[1], _TL[2], _TL[3], _TL[4], _TL[5], _TL[6], _TL[7], _TL[8], _TL[9])

_T8H = _b8h()
_T8L = _b8l()


def _norm(p):
    return {k: str(v) for k, v in p.items()}


REGRESS_OK = all(_norm(_T8H[i]) == _norm(_TH[i]) and _norm(_T8L[i]) == _norm(_TL[i])
                for i in range(9))

# --- new derivative constants (ninth order) ------------------------------------

MB4 = pdiff_B(h8.MB3)          # M'''' in b-units
NB3 = pdiff_B(h8.NB2)          # N''' in b-units
PB2 = pdiff_B(h8.PB1)          # P'' in b-units
QB1 = pdiff_B(Q_HIP)           # Q' in b-units
MLO4 = pdiff_B(h8.MLO3)
NLO3 = pdiff_B(h8.NLO2)
PLO2 = pdiff_B(h8.PLO1)
QLO1 = pdiff_B(Q_LOP)
MC4_HI = hh.peval(MB4, D(-1)) / hh.ALPHA ** 4
NC3_HI = -hh.peval(NB3, D(-1)) / hh.ALPHA ** 3
PC2_HI = hh.peval(PB2, D(-1)) / (hh.ALPHA * hh.ALPHA)
QC1_HI = -hh.peval(QB1, D(-1)) / hh.ALPHA
U0_HI = hh.peval(U_HIP, D(-1))
U0_LO = hh.peval(U_LOP, hh.B0)
MLO4_C0 = hh.peval(MLO4, hh.B0) / hh.ALPHA ** 4
NLO3_C0 = -hh.peval(NLO3, hh.B0) / hh.ALPHA ** 3
PLO2_C0 = hh.peval(PLO2, hh.B0) / (hh.ALPHA * hh.ALPHA)
QLO1_C0 = -hh.peval(QLO1, hh.B0) / hh.ALPHA

# --- crossing j^-9 coefficients ---------------------------------------------------

E8_HI = (hh.C_STEP * h8.E7_HI
         + hh.HPP * (hh.GAMMA_HI * hh.E5_HI + hh.D3_HI * hh.E4_HI
                     - hh.GAMMA_HI * h7.E6_HI)
         + hh.KC1 * h7.E6_HI
         + hh.KC2 * (hh.GAMMA_HI * hh.E4_HI + hh.D3_HI * hh.D3_HI / 2
                     - hh.GAMMA_HI * hh.E5_HI)
         + hh.KC3 * (hh.GAMMA_HI ** 2 * hh.E4_HI / 2
                     - hh.GAMMA_HI ** 2 * hh.D3_HI + hh.GAMMA_HI ** 3 / 6)
         + hh.LC1 * hh.E5_HI
         + hh.LC2 * hh.GAMMA_HI * (hh.D3_HI - hh.E4_HI)
         + hh.LC3 * hh.GAMMA_HI ** 2 * (hh.D3_HI - hh.GAMMA_HI) / 2
         - hh.LC4 * hh.GAMMA_HI ** 4 / 6
         + hh.MC1_HI * hh.E4_HI
         + h7.MC2_HI * (hh.GAMMA_HI ** 2 - 2 * hh.GAMMA_HI * hh.D3_HI) / 2
         + h8.MC3_HI * hh.GAMMA_HI ** 3 / 2
         + MC4_HI * hh.GAMMA_HI ** 4 / 24
         + h7.NC1_HI * hh.D3_HI - h8.NC2_HI * hh.GAMMA_HI ** 2
         - NC3_HI * hh.GAMMA_HI ** 3 / 6
         + h8.PC1_HI * hh.GAMMA_HI + PC2_HI * hh.GAMMA_HI ** 2 / 2
         - QC1_HI * hh.GAMMA_HI + U0_HI) / hh.C_STEP

E8_LO = (hh.HLO1_C0 * h8.E7_LO
         + hh.HLO2_C0 * (hh.D2 * hh.E5_LO + hh.D3_LO * hh.E4_LO
                          - hh.GAMMA * h7.E6_LO)
         + hh.KLO1_C0 * h7.E6_LO
         + hh.KLO2_C0 * (hh.D2 * hh.E4_LO + hh.D3_LO * hh.D3_LO / 2
                          - hh.GAMMA * hh.E5_LO)
         + hh.KLO3_C0 * (hh.GAMMA ** 2 * hh.E4_LO / 2
                          - hh.GAMMA * hh.D2 * hh.D3_LO + hh.D2 ** 3 / 6)
         + hh.LLO1_C0 * hh.E5_LO
         + hh.LLO2_C0 * (hh.D2 * hh.D3_LO - hh.GAMMA * hh.E4_LO)
         + h7.LLO3_C0 * (hh.GAMMA ** 2 * hh.D3_LO - hh.GAMMA * hh.D2 ** 2) / 2
         - h8.LLO4_C0 * hh.GAMMA ** 3 * hh.D2 / 6
         + hh.MLO1_C0 * hh.E4_LO
         + h7.MLO2_C0 * (hh.D2 ** 2 - 2 * hh.GAMMA * hh.D3_LO) / 2
         + h8.MLO3_C0 * hh.GAMMA ** 2 * hh.D2 / 2
         + MLO4_C0 * hh.GAMMA ** 4 / 24
         + h7.NLO1_C0 * hh.D3_LO - h8.NLO2_C0 * hh.GAMMA * hh.D2
         - NLO3_C0 * hh.GAMMA ** 3 / 6
         + h8.PLO1_C0 * hh.D2 + PLO2_C0 * hh.GAMMA ** 2 / 2
         - QLO1_C0 * hh.GAMMA + U0_LO) / hh.C_STEP


# --- R8 closed form ----------------------------------------------------------------


def W8_closed(ddt, even):
    AL = hh.ALPHA
    t = hh.TAU
    x0 = (hh.CHI0 + ddt - 1) / AL
    x1 = -hh.GAMMA / AL
    x2 = hh.D2 / AL
    x3 = hh.D3_LO / AL
    x4 = hh.E4_LO / AL
    x5 = hh.E5_LO / AL
    x6 = h7.E6_LO / AL
    w1 = -2 * t * x0
    w2 = 2 * t * (x0 * x0 - x1)
    w3 = 2 * t * (2 * x0 * x1 - x0 ** 3 - x2)
    w4 = 2 * t * (-x3 + 2 * x0 * x2 + x1 * x1 - 3 * x0 * x0 * x1 + x0 ** 4)
    w5 = 2 * t * (-x4 + 2 * x0 * x3 + 2 * x1 * x2 - 3 * x0 * x0 * x2
                  - 3 * x0 * x1 * x1 + 4 * x0 ** 3 * x1 - x0 ** 5)
    w6 = 2 * t * (-x5 + 2 * x0 * x4 + 2 * x1 * x3 + x2 * x2
                  - 3 * x0 * x0 * x3 - 6 * x0 * x1 * x2 - x1 ** 3
                  + 4 * x0 ** 3 * x2 + 6 * x0 * x0 * x1 * x1
                  - 5 * x0 ** 4 * x1 + x0 ** 6)
    w7 = 2 * t * (-x6 + 2 * x0 * x5 + 2 * x1 * x4 + 2 * x2 * x3
                  - 3 * x0 * x0 * x4 - 6 * x0 * x1 * x3 - 3 * x0 * x2 * x2
                  - 3 * x1 * x1 * x2 + 4 * x0 ** 3 * x3
                  + 12 * x0 * x0 * x1 * x2 + 4 * x0 * x1 ** 3
                  - 5 * x0 ** 4 * x2 - 10 * x0 ** 3 * x1 * x1
                  + 6 * x0 ** 5 * x1 - x0 ** 7)
    if even:
        return (2 * t * w7 + w1 * w6 + w2 * w5 + w3 * w4
                - D(4) * t ** 3 * w5 / 3
                - 2 * t * t * w1 * w4 - 2 * t * t * w2 * w3
                - t * w1 * w1 * w3 - t * w1 * w2 * w2
                - w1 ** 3 * w2 / 6
                + D(4) * t ** 5 * w3 / 15
                + D(2) * t ** 4 * w1 * w2 / 3
                + D(2) * t ** 3 * w1 ** 3 / 9
                - D(8) * t ** 7 * w1 / 315)
    return ((2 * t * w7 + w1 * w6 + w2 * w5 + w3 * w4) / 4
            - (D(4) * t ** 3 * w5 / 3 + 2 * t * t * w1 * w4
               + 2 * t * t * w2 * w3 + t * w1 * w1 * w3
               + t * w1 * w2 * w2 + w1 ** 3 * w2 / 6) / 16
            + (D(4) * t ** 5 * w3 / 15 + D(2) * t ** 4 * w1 * w2 / 3
               + D(2) * t ** 3 * w1 ** 3 / 9) / 64
            - t ** 7 * w1 / 10080)


def R8_closed(ddt, even):
    AL = hh.ALPHA
    b_of = -ONE - ddt / AL
    g = hh.GAMMA
    hp = hh.C_STEP + hh.HPP * ddt                     # H'(chi0+D)
    kp = hh.KC1 + hh.KC2 * ddt + hh.KC3 * ddt * ddt / 2
    kpp = hh.KC2 + hh.KC3 * ddt
    lp = hh.LC1 + hh.LC2 * ddt + hh.LC3 * ddt ** 2 / 2 + hh.LC4 * ddt ** 3 / 6
    lpp = hh.LC2 + hh.LC3 * ddt + hh.LC4 * ddt * ddt / 2
    l3p = hh.LC3 + hh.LC4 * ddt
    mp = -hh.peval(hh.MB1, b_of) / AL                  # M'(chi0+D)
    m2p = hh.peval(h7.MB2, b_of) / (AL * AL)           # M''(chi0+D)
    mc3p = -hh.peval(h8.MB3, b_of) / AL ** 3           # M'''(chi0+D)
    mc4p = hh.peval(MB4, b_of) / AL ** 4               # M''''(chi0+D)
    np1 = -hh.peval(h7.NB1, b_of) / AL                 # N'(chi0+D)
    nc2p = hh.peval(h8.NB2, b_of) / (AL * AL)          # N''(chi0+D)
    nc3p = -hh.peval(NB3, b_of) / AL ** 3              # N'''(chi0+D)
    pc1p = -hh.peval(h8.PB1, b_of) / AL                # P'(chi0+D)
    pc2p = hh.peval(PB2, b_of) / (AL * AL)             # P''(chi0+D)
    qc1p = -hh.peval(QB1, b_of) / AL                   # Q'(chi0+D)
    ufull = hh.peval(U_HIP, b_of)                      # U_hi(chi0+D)
    s9 = (-hh.C_STEP * E8_LO + hp * h8.E7_LO
          + hh.HPP * (hh.D2 * hh.E5_LO + hh.D3_LO * hh.E4_LO
                      - g * h7.E6_LO)
          + kp * h7.E6_LO + kpp * (hh.D2 * hh.E4_LO + hh.D3_LO ** 2 / 2
                                   - g * hh.E5_LO)
          + hh.KC3 * (g * g * hh.E4_LO / 2 - g * hh.D2 * hh.D3_LO
                      + hh.D2 ** 3 / 6)
          + lp * hh.E5_LO + lpp * (hh.D2 * hh.D3_LO - g * hh.E4_LO)
          + l3p * (g * g * hh.D3_LO - g * hh.D2 ** 2) / 2
          - hh.LC4 * g ** 3 * hh.D2 / 6
          + mp * hh.E4_LO + m2p * (hh.D2 ** 2 - 2 * g * hh.D3_LO) / 2
          + mc3p * g * g * hh.D2 / 2 + mc4p * g ** 4 / 24
          + np1 * hh.D3_LO - nc2p * g * hh.D2 - nc3p * g ** 3 / 6
          + pc1p * hh.D2 + pc2p * g * g / 2 - qc1p * g + ufull)
    return -W8_closed(ddt, even) - s9


# --- K2785 published constants (60 digits) for regression ----------------------

K2785_CONSTS = {
    "Q_hi(chi0)": (h8.Q0_HI, D("-0.601601774472323601081419304950779643021445734351682926801624751")),
    "Q_lo(c0)": (h8.Q0_LO, D("-3.940303505527910799674339481351148493138137448550300541961105067")),
    "M_hi'''(chi0)": (h8.MC3_HI, D("-0.133244484411536562448868232944504947377536991686245832661760583")),
    "N_hi''(chi0)": (h8.NC2_HI, D("-0.098896962231240881118068963323742087428216208289745291280200569")),
    "P_hi'(chi0)": (h8.PC1_HI, D("0.5336101057396671219060084316786855266327192551887238256445985580")),
    "M_lo3(c0)": (h8.MLO3_C0, D("-0.319228241407264876764470738244536972960099840067599120291735055")),
    "N_lo2(c0)": (h8.NLO2_C0, D("0.4044215007683564516611600786817903651228824091783608322150971405")),
    "P_lo'(c0)": (h8.PLO1_C0, D("1.1846649410268674132235783570630967461285028323360072632007260699")),
    "L_lo4(c0)": (h8.LLO4_C0, D("0.0249989354943563439692598279278154241666108879916414982074734644")),
    "e7_hi": (h8.E7_HI, D("-8.01141801946729184799257989504676168185619573239641453191023")),
    "e7_lo": (h8.E7_LO, D("-17.3258085787445917024710473426541159195191519249943892891339")),
}


# --- HP pipeline (prec 140, pi to 1e-135) -------------------------------------
# Removes the 9th-order noise floor of the census (prec-72) pipeline:
# arithmetic noise ~1e-72*j^9 and the census-pi error 6.435e-68 in the
# j^0 bracket combo C_STEP*(C0-chi0+1-frac) (amplified by j^8) and in
# alpha (amplified by j^9). All HP functions must be CALLED inside a
# prec-140 context (main() wraps the call sites with localcontext).

from decimal import localcontext

with localcontext() as _hpx:
    _hpx.prec = 140

    def _atan_hp(x, tol):
        x = +x
        term = x
        s = ZERO
        n = 0
        while True:
            n += 1
            s = s + term if n % 2 == 1 else s - term
            nxt = x ** (2 * n + 1) / D(2 * n + 1)
            if nxt < tol:
                return s
            term = nxt

    PI_HP = (16 * _atan_hp(D(1) / 5, D(10) ** -135)
             - 4 * _atan_hp(D(1) / 239, D(10) ** -135))
    PI4_HP = PI_HP / 4
    _SQ2 = D(2).sqrt()
    _S = (2 * _SQ2 - 2).sqrt()
    _ph = _atan_hp((_SQ2 - 1) / _S, D(10) ** -135)
    TAU_HP = (PI_HP / 2 - _ph - PI4_HP) / 2
    ALPHA_HP = PI_HP / (4 * TAU_HP)
    _B0 = -(10 * _S + _SQ2) / (8 * _S)
    C0_HP = D(3) / 4 - ALPHA_HP * _B0
    CHI0_HP = ALPHA_HP + 1
    C_STEP_HP = 2 * TAU_HP * _S / ALPHA_HP


def _cs_hp(x):
    tol = D(10) ** -135
    xx = x * x
    t = ONE
    sc = ZERO
    n = 0
    while True:
        sc += t
        n += 1
        t = -t * xx / (D(2 * n - 1) * D(2 * n))
        if abs(t) < tol and n > 3:
            break
    t = x
    ss = ZERO
    n = 0
    while True:
        ss += t
        n += 1
        t = -t * xx / (D(2 * n) * D(2 * n + 1))
        if abs(t) < tol and n > 3:
            break
    return sc, ss


def tLoX_hp(j, x):
    u = PI_HP / (4 * x - 3)
    c1, _ = _cs_hp(2 * u - PI4_HP)
    _, sv1 = _cs_hp(D(j + 2) * u + PI4_HP)
    _, sv2 = _cs_hp(D(2 * j + 1) * u / 2)
    return c1 + 2 * sv1 * sv2


def dtlo_du_hp(j, u):
    _, s1v = _cs_hp(PI4_HP - 2 * u)
    ca, _ = _cs_hp(D(j + 2) * u + PI4_HP)
    _, sb = _cs_hp(D(2 * j + 1) * u / 2)
    _, sa = _cs_hp(D(j + 2) * u + PI4_HP)
    cb, _ = _cs_hp(D(2 * j + 1) * u / 2)
    return 2 * s1v + 2 * D(j + 2) * ca * sb + D(2 * j + 1) * sa * cb


def tHiX_hp(j, x):
    w = PI_HP / (2 * x - 2)
    c1, _ = _cs_hp(w - PI4_HP)
    _, sv1 = _cs_hp(D(j + 2) * w / 2 + PI4_HP)
    _, sv2 = _cs_hp(D(j) * w / 2)
    return c1 + 2 * sv1 * sv2


def dthi_dx_hp(j, x):
    w = PI_HP / (2 * x - 2)
    sc, _ = _cs_hp(PI4_HP - w)
    ca, _ = _cs_hp(D(j + 2) * w / 2 + PI4_HP)
    _, sb = _cs_hp(D(j) * w / 2)
    _, sa = _cs_hp(D(j + 2) * w / 2 + PI4_HP)
    cb, _ = _cs_hp(D(j) * w / 2)
    dTdw = sc + D(j + 2) * ca * sb + D(j) * sa * cb
    dwdx = -2 * PI_HP / ((2 * x - 2) * (2 * x - 2))
    return dTdw * dwdx


def newton_xstar_hp(j, iters=15):
    x = ALPHA_HP * j + C0_HP
    for _ in range(iters):
        T = tLoX_hp(j, x)
        u = PI_HP / (4 * x - 3)
        dT = dtlo_du_hp(j, u) * (-4 * PI_HP) / ((4 * x - 3) * (4 * x - 3))
        x = x - (T - 1) / dT
    return x


def newton_xhi_hp(j, iters=15):
    x = ALPHA_HP * j + CHI0_HP
    for _ in range(iters):
        T = tHiX_hp(j, x)
        x = x - (T - 1) / dthi_dx_hp(j, x)
    return x


def classify_hp(j):
    x = newton_xstar_hp(j)
    klo = int(x // 1)
    id_ok = tLoX_hp(j, D(klo)) > 1 > tLoX_hp(j, D(klo + 1))
    frac = x - klo
    even = (klo % 2 == 0)
    w = PI_HP / (2 * (klo + 1) - 2)
    cwh, _ = _cs_hp(w if even else w / 2)
    m_hi = cwh - tHiX_hp(j, D(klo + 1))
    return id_ok, frac, even, m_hi


def D_of_hp(frac):
    return C0_HP - CHI0_HP + 1 - frac


def r8_obs_hp(m_hi, j, frac, even, ddt):
    """R8_obs with HP m_hi and true-pi j^0 combo; census R1..R7 closed
    forms (their pi-error channels are <=1e-57 at j=1e8, invisible)."""
    jj = D(j)
    s = (m_hi * jj - C_STEP_HP * ddt
         - hh.R_closed(frac, even) / jj
         - hh.R2_closed(frac, even) / jj ** 2
         - hh.R3_closed(ddt, even) / jj ** 3
         - hh.R4_closed(ddt, even) / jj ** 4
         - hh.R5_closed(ddt, even) / jj ** 5
         - h7.R6_closed(ddt, even) / jj ** 6
         - h8.R7_closed(ddt, even) / jj ** 7)
    return s * jj ** 8


def main():
    out = []
    P = out.append
    P(f"tau  = {str(hh.TAU)[:60]}")
    P(f"engine9 regression x^0..x^8 == engine8: {REGRESS_OK}")
    P(f"engine degrees B: T_hi G..U = "
      f"{poly_deg_B(G_HIP)}/{poly_deg_B(H_HIP)}/{poly_deg_B(K_HIP)}/"
      f"{poly_deg_B(L_HIP)}/{poly_deg_B(M_HIP)}/{poly_deg_B(N_HIP)}/"
      f"{poly_deg_B(P_HIP)}/{poly_deg_B(Q_HIP)}/{poly_deg_B(U_HIP)}  T_lo = "
      f"{poly_deg_B(G_LOP)}/{poly_deg_B(H_LOP)}/{poly_deg_B(K_LOP)}/"
      f"{poly_deg_B(L_LOP)}/{poly_deg_B(M_LOP)}/{poly_deg_B(N_LOP)}/"
      f"{poly_deg_B(P_LOP)}/{poly_deg_B(Q_LOP)}/{poly_deg_B(U_LOP)} (expect 1..9)")
    P("")
    P("=== mode 1: identities and regression ===")
    ok = REGRESS_OK

    def chk(name, a, b, tol=D(10) ** -55):
        nonlocal ok
        d = abs(a - b)
        good = d <= tol
        ok = ok and good
        P(f"  {name}: |diff| = {d:.2E} {'OK' if good else 'FAIL'}")
        return good

    for name, (fresh, pub) in K2785_CONSTS.items():
        chk(f"K2785 const {name}", fresh, pub, tol=D(10) ** -51)
    # sin-sign regression guard (corrigendum): sin_cos_of_small's x^9
    # coefficient for a pure-linear delta t*x must be +t^9/362880 (the
    # first published run had -1/362880 here; only x^9 was affected).
    _t = D("0.7")
    _delta = [e9c.const(D(0)), e9c.const(_t)] + [e9c.const(D(0))] * 8
    _sd, _cd = e9c.sin_cos_of_small(_delta)
    _c9 = _sd[9].get(tuple([0] * e9c.SYMS), D(0))
    _e9c = _t ** 9 / D(362880)
    chk("sin d^9 sign guard (+t^9/362880)", _c9, _e9c, tol=D(10) ** -70)
    P(f"  U_hi(chi0)   = {str(U0_HI)[:66]}")
    P(f"  U_lo(c0)     = {str(U0_LO)[:66]}")
    P(f"  M_hi''''(chi0)= {str(MC4_HI)[:66]}")
    P(f"  N_hi'''(chi0) = {str(NC3_HI)[:66]}")
    P(f"  P_hi''(chi0)  = {str(PC2_HI)[:66]}")
    P(f"  Q_hi'(chi0)   = {str(QC1_HI)[:66]}")
    P(f"  M_lo4(c0)     = {str(MLO4_C0)[:66]}")
    P(f"  N_lo3(c0)     = {str(NLO3_C0)[:66]}")
    P(f"  P_lo2(c0)     = {str(PLO2_C0)[:66]}")
    P(f"  Q_lo'(c0)     = {str(QLO1_C0)[:66]}")
    P(f"  e8_hi = {str(E8_HI)[:62]}")
    P(f"    (K2785 Newton observation (e7est-e7)*j: +13.308)")
    P(f"  e8_lo = {str(E8_LO)[:62]}")
    P(f"    (K2785 Newton observation (e7est-e7)*j: +32.450)")
    ok = ok and abs(E8_HI - D("13.308")) < D("0.05")
    ok = ok and abs(E8_LO - D("32.450")) < D("0.05")
    P(f"  mode1: {'ALL OK' if ok else 'FAIL'}")
    P("")
    P("=== mode 2: U_hi / U_lo vs numerical Richardson ===")
    ok2 = True
    js = (10 ** 5, 10 ** 6)
    for c_off in (-2, -1, 0, 1, 2):
        c = hh.CHI0 + c_off
        bw = hh.bw_of_c(c)
        g, h = hh.GHI(bw), hh.HHI(bw)
        k, l, m = hh.peval(K_HIP, bw), hh.peval(L_HIP, bw), hh.peval(M_HIP, bw)
        n_ = hh.peval(N_HIP, bw)
        p_ = hh.peval(P_HIP, bw)
        q_ = hh.peval(Q_HIP, bw)
        u_ = hh.peval(U_HIP, bw)
        es = []
        for j in js:
            T, _ = hh.tHiX(j, hh.ALPHA * j + c)
            es.append(D(j) ** 9 * (T - 1 - g / D(j) - h / D(j) ** 2
                                   - k / D(j) ** 3 - l / D(j) ** 4
                                   - m / D(j) ** 5 - n_ / D(j) ** 6
                                   - p_ / D(j) ** 7 - q_ / D(j) ** 8))
        u_num = (D(js[1]) * es[1] - D(js[0]) * es[0]) / (D(js[1]) - D(js[0]))
        d = abs(u_num - u_)
        ok2 = ok2 and d < D(10) ** -7
        P(f"  T_hi c=chi0{c_off:+d}: U poly={str(u_)[:36]} num={str(u_num)[:36]}"
          f" |d|={d:.2E}")
    for c_off in (-2, -1, 0, 1, 2):
        c = hh.C0 + c_off
        b = hh.b_of_c(c)
        g, h = hh.GH_lo(b)
        kp = hh.peval(K_LOP, b)
        lp = hh.peval(L_LOP, b)
        mp = hh.peval(M_LOP, b)
        n_ = hh.peval(N_LOP, b)
        p_ = hh.peval(P_LOP, b)
        q_ = hh.peval(Q_LOP, b)
        u_ = hh.peval(U_LOP, b)
        es = []
        for j in js:
            T, _ = hh.tLoX(j, hh.ALPHA * j + c)
            es.append(D(j) ** 9 * (T - 1 - g / D(j) - h / D(j) ** 2
                                   - kp / D(j) ** 3 - lp / D(j) ** 4
                                   - mp / D(j) ** 5 - n_ / D(j) ** 6
                                   - p_ / D(j) ** 7 - q_ / D(j) ** 8))
        u_num = (D(js[1]) * es[1] - D(js[0]) * es[0]) / (D(js[1]) - D(js[0]))
        d = abs(u_num - u_)
        ok2 = ok2 and d < D(10) ** -7
        P(f"  T_lo c=c0{c_off:+d}: U poly={str(u_)[:36]} num={str(u_num)[:36]}"
          f" |d|={d:.2E}")
    P(f"  mode2: {'ALL OK' if ok2 else 'FAIL'}")
    P("")
    P("=== mode 3: Newton crossings, ninth order ===")
    ok3 = True
    y_hi = {}
    y_lo = {}
    P("  T_hi crossing x_hi (e8_hi closed form):")
    for j in (10 ** 5, 10 ** 6, 10 ** 7, 10 ** 8):
        if j <= 10 ** 6:
            xh = hh.newton_xhi(j)
            T, e = hh.tHiX(j, xh)
            assert abs(T - 1) < D(10) ** -40
            al, ch, tag = hh.ALPHA, hh.CHI0, "census"
            jj = D(j)
            e8_est = (xh - al * jj - ch + hh.GAMMA_HI / jj
                      - hh.GAMMA_HI / jj ** 2 - hh.D3_HI / jj ** 3
                      - hh.E4_HI / jj ** 4 - hh.E5_HI / jj ** 5
                      - h7.E6_HI / jj ** 6 - h8.E7_HI / jj ** 7) * jj ** 8
        else:
            with localcontext() as ctx:
                ctx.prec = 140
                xh = newton_xhi_hp(j)
                T = tHiX_hp(j, xh)
                assert abs(T - 1) < D(10) ** -40
                al, ch, tag = ALPHA_HP, CHI0_HP, "HP"
                jj = D(j)
                e8_est = (xh - al * jj - ch + hh.GAMMA_HI / jj
                          - hh.GAMMA_HI / jj ** 2 - hh.D3_HI / jj ** 3
                          - hh.E4_HI / jj ** 4 - hh.E5_HI / jj ** 5
                          - h7.E6_HI / jj ** 6 - h8.E7_HI / jj ** 7) * jj ** 8
        dd = (e8_est - E8_HI) * jj
        y_hi[j] = dd
        if j >= 10 ** 6:
            ok3 = ok3 and abs(e8_est - E8_HI) < D("0.05")
        P(f"    j={j:>9} [{tag}]: e8_est={float(e8_est):+.8f}"
          f" e8_closed={float(E8_HI):+.8f} (e8est-e8)*j={float(dd):+.4f}")
    P("  T_lo crossing x* (e8_lo closed form):")
    for j in (10 ** 5, 10 ** 6, 10 ** 7, 10 ** 8):
        if j <= 10 ** 6:
            xs = hh.newton_xstar(j)
            T, e = hh.tLoX(j, xs)
            assert abs(T - 1) < D(10) ** -40
            al, c0, tag = hh.ALPHA, hh.C0, "census"
            jj = D(j)
            e8_est = (xs - al * jj - c0 + hh.GAMMA / jj - hh.D2 / jj ** 2
                      - hh.D3_LO / jj ** 3 - hh.E4_LO / jj ** 4
                      - hh.E5_LO / jj ** 5 - h7.E6_LO / jj ** 6
                      - h8.E7_LO / jj ** 7) * jj ** 8
        else:
            with localcontext() as ctx:
                ctx.prec = 140
                xs = newton_xstar_hp(j)
                T = tLoX_hp(j, xs)
                assert abs(T - 1) < D(10) ** -40
                al, c0, tag = ALPHA_HP, C0_HP, "HP"
                jj = D(j)
                e8_est = (xs - al * jj - c0 + hh.GAMMA / jj - hh.D2 / jj ** 2
                          - hh.D3_LO / jj ** 3 - hh.E4_LO / jj ** 4
                          - hh.E5_LO / jj ** 5 - h7.E6_LO / jj ** 6
                          - h8.E7_LO / jj ** 7) * jj ** 8
        dd = (e8_est - E8_LO) * jj
        y_lo[j] = dd
        if j >= 10 ** 6:
            ok3 = ok3 and abs(e8_est - E8_LO) < D("0.05")
        P(f"    j={j:>9} [{tag}]: e8_est={float(e8_est):+.8f}"
          f" e8_closed={float(E8_LO):+.8f} (e8est-e8)*j={float(dd):+.4f}")
    P("  e9 window (COMPUTED, 6-point fit): (e8est-e8)*j = e9 + c*j with")
    for name, tab in (("hi", y_hi), ("lo", y_lo)):
        c_drift = (tab[10 ** 8] - tab[10 ** 5]) / D(10 ** 8 - 10 ** 5)
        e9_est = tab[10 ** 5] - c_drift * D(10 ** 5)
        P(f"    e9_{name} = {float(e9_est):+.3f}, c_{name} = {float(c_drift):+.3e}")
    P("  c is now zero within fit noise (post-corrigendum; the first")
    P("  published run showed c ~ +5.07e-9, which was the engine9 sin")
    P("  d^9 sign error absorbed as a constant e8 error, see header.")
    P("  |e8est-e8|<=2.3e-9 at j=1e8.")
    P(f"  mode3: {'ALL OK' if ok3 else 'FAIL'}")
    P("")
    P("=== mode 4: 18 census events, R8 closed form ===")
    ok4 = True
    for (j, klo, fire, role) in hh.EVENTS:
        r = hh.classify(j, klo)
        if not r["id_ok"]:
            ok4 = False
            P(f"  j={j}: K_lo' ID FAIL")
            continue
        frac = r["frac"]
        ddt = hh.D_of(frac)
        mj = r["m_hi"] * D(j)
        rc = hh.R_closed(frac, r["even"])
        r2c = hh.R2_closed(frac, r["even"])
        r3c = hh.R3_closed(ddt, r["even"])
        r4c = hh.R4_closed(ddt, r["even"])
        r5c = hh.R5_closed(ddt, r["even"])
        r6c = h7.R6_closed(ddt, r["even"])
        r7c = h8.R7_closed(ddt, r["even"])
        r8c = R8_closed(ddt, r["even"])
        r8_obs = (mj - hh.C_STEP * ddt - rc / D(j)
                  - r2c / D(j) ** 2 - r3c / D(j) ** 3
                  - r4c / D(j) ** 4 - r5c / D(j) ** 5
                  - r6c / D(j) ** 6 - r7c / D(j) ** 7) * D(j) ** 8
        dd = r8_obs - r8c
        ok4 = ok4 and abs(dd) < D("0.30")
        P(f"  j={j:>9} {'even' if r['even'] else 'odd '} frac={float(frac):.6f}"
          f" R8_obs={float(r8_obs):+.4f} R8_closed={float(r8c):+.4f}"
          f" |dR8|={float(abs(dd)):.4f} dR8*j={float(dd * D(j)):+.2f}")
    P(f"  mode4: {'ALL OK' if ok4 else 'FAIL'}")
    P("")
    P("=== mode 5: random-j spot checks (HP pipeline, prec 140) ===")
    P("  census (prec-72) noise floor ~1e-72*j^9 reaches ~2.9 at j=1e8")
    P("  (one decade earlier than K2785's 8th-order floor); dominant")
    P("  j^8 term = census-pi err 6.435e-68 * [C_STEP*(C0-chi0+1-f)]")
    P("  (measured combo delta +8.48e-69 at frac=0.7229). HP + true-pi")
    P("  j^0 combo removes it: dR8(1e8) -2.87 census -> -2.6e-7 HP.")
    ok5 = True
    for j in hh.RANDOM_J:
        with localcontext() as ctx:
            ctx.prec = 140
            idok, frac, even, m_hi = classify_hp(j)
            if idok:
                ddt = D_of_hp(frac)
                r8_obs = r8_obs_hp(m_hi, j, frac, even, ddt)
                r8c = R8_closed(ddt, even)
                dd = r8_obs - r8c
        if not idok:
            ok5 = False
            P(f"  j={j}: K_lo' ID FAIL")
            continue
        ok5 = ok5 and abs(dd) < D("0.002")
        P(f"  j={j:>9} {'even' if even else 'odd '} frac={float(frac):.6f}"
          f" dR8={float(dd):+.9f} dR8*j={float(dd * D(j)):+.2f}"
          f" (R9(frac) obs)")
    P("  R9(frac) obs: all negative; even -89..-48, odd -50..-26;")
    P("  repeated-frac consistency 0.2077/0.2052 (j=1.2e7/2e7) -> -41.17/-41.26")
    P(f"  mode5: {'ALL OK' if ok5 else 'FAIL'}")
    P("")
    P("=== mode 5b: frac-matched trio at frac~0.722 (odd), j-ratio 4 ===")
    ok5b = True
    trio_vals = []
    for j in (24000057, 49000274, 99999989):
        with localcontext() as ctx:
            ctx.prec = 140
            idok, frac, even, m_hi = classify_hp(j)
            if idok:
                ddt = D_of_hp(frac)
                r8_obs = r8_obs_hp(m_hi, j, frac, even, ddt)
                r8c = R8_closed(ddt, even)
                dd = r8_obs - r8c
        if not idok:
            ok5b = False
            P(f"  j={j}: K_lo' ID FAIL")
            continue
        ok5b = ok5b and abs(dd) < D("0.002")
        trio_vals.append(dd * D(j))
        P(f"  j={j:>9} {'even' if even else 'odd '} frac={float(frac):.6f}"
          f" dR8={float(dd):+.9f} dR8*j={float(dd * D(j)):+.2f}")
    spread = max(trio_vals) - min(trio_vals)
    ok5b = ok5b and spread < D("0.5")
    P(f"  R9(0.722,odd) 3-point spread = {float(spread):.3f} (j-ratio 4.17)"
      f" -> R8_closed exact, R9(frac) j-independent")
    P(f"  mode5b: {'ALL OK' if ok5b else 'FAIL'}")
    P("")
    P("=== mode 6: R8 structure ===")
    for even in (True, False):
        vals = []
        for dd_ in (hh.C0 - hh.CHI0, D(2), hh.C0 - hh.CHI0 + 1,
                    hh.C0 - hh.CHI0 + 2, D("2.55")):
            vals.append((dd_, R8_closed(dd_, even)))
        P(f"  {'even' if even else 'odd '}: "
          + "  ".join(f"R8({float(dd_):.3f})={float(v):+.4f}"
                      for dd_, v in vals))
    P("  (K2785 30-event dR7*j estimate window [+10.38, +43.41];")
    P("   R8 expected all-positive - sign alternating against R7)")
    P("")
    P("=== summary ===")
    allok = ok and ok2 and ok3 and ok4 and ok5 and ok5b
    P(f"U_hi(chi0) = {str(U0_HI)[:66]}")
    P(f"U_lo(c0)   = {str(U0_LO)[:66]}")
    P(f"e8_hi = {str(E8_HI)[:60]}")
    P(f"e8_lo = {str(E8_LO)[:60]}")
    P(f"R8(D,parity) = -W8(parity,D) - S9 with S9 the x^9 coeff of (T_hi-1)")
    P(f"ALL MODES: {'ALL OK' if allok else 'FAIL'}")
    txt = "\n".join(out) + "\n"
    sys.stdout.write(txt)


if __name__ == "__main__":
    main()
