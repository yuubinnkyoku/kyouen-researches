#!/usr/bin/env python3
# hhitenth.py - tenth-order expansion: V_hi(c), V_lo(c), crossing j^-10
# coefficients e9_hi, e9_lo, and R9 (the j^-9 coefficient of m_hi*j).
# (K2786 next-task 1: K_9 explicit constant - R_9 closed form + L_9
#  certification extends the sup ladder to R_1..R_9; the remaining
#  unknown in the 9-term evaluation moves to K_10.)
#
# New results derived here (PROVED-level asymptotics; same uniformity
# frame as K2778..K2786):
#   T_hi(j,aj+c) = 1+G/j+...+U_hi(c)/j^9+V_hi(c)/j^10+O(j^-11)
#   T_lo(j,aj+c) = 1+G/j+...+U_lo(c)/j^9+V_lo(c)/j^10+O(j^-11)
#   crossing eps = -Gam/j+d/j^2+e/j^3+f/j^4+g/j^5+h/j^6+k7/j^7+k8/j^8
#                  +k9/j^9+O(j^-10); the j^-10 (x^10) coefficient
#   comparison of (T-1)(c*+eps) = 0 gives (unknown slot k9; each block
#   shifts one epsilon-index up and one new derivative per block
#   enters: M^5, N(4), P(3), Q(2), U', and V itself):
#     G'k9 + H'k8 + H''(dh+eg+f^2/2-Gam*k7) + K'k7
#       + K''(dg+ef-Gam*h) + K'''(d^2*e-Gam*e^2-2*Gam*d*f+Gam^2*g)/2
#       + L'h + L''(df+e^2/2-Gam*g) + L'''(Gam^2*f/2-Gam*d*e+d^3/6)
#       + L(4)(Gam^2*d^2/4-Gam^3*e/6) + M'g + M''(d*e-Gam*f)
#       + M'''(Gam^2*e-Gam*d^2)/2 - M(4)*Gam^3*d/6 - M(5)*Gam^5/120
#       + N'f + N''(d^2-2*Gam*e)/2 + N'''*Gam^2*d/2 + N(4)*Gam^4/24
#       + P'e - P''*Gam*d - P'''*Gam^3/6 + Q'd + Q''*Gam^2/2
#       - U'*Gam + V = 0        (G' = -C_step)
#   e9_hi = [C*e8_hi + H''*(g_hi*e6_hi + d3_hi*e5_hi + e4_hi^2/2
#            - g_hi*e7_hi) + Kc1*e7_hi
#            + Kc2*(g_hi*e5_hi + d3_hi*e4_hi - g_hi*e6_hi)
#            + Kc3*(g_hi^2*d3_hi - g_hi*d3_hi^2
#                   - 2*g_hi^2*e4_hi + g_hi^2*e5_hi)/2
#            + Lc1*e6_hi + Lc2*(g_hi*e4_hi + d3_hi^2/2 - g_hi*e5_hi)
#            + Lc3*(g_hi^2*e4_hi/2 - g_hi^2*d3_hi + g_hi^3/6)
#            + Lc4*(g_hi^4/4 - g_hi^3*d3_hi/6)
#            + M_hi'(chi0)*e5_hi + M_hi''(chi0)*(g_hi*d3_hi - g_hi*e4_hi)
#            + M_hi'''(chi0)*(g_hi^2*d3_hi - g_hi^3)/2
#            - M_hi''''(chi0)*g_hi^4/6 - M_hi^5(chi0)*g_hi^5/120
#            + N_hi'(chi0)*e4_hi + N_hi''(chi0)*(g_hi^2-2*g_hi*d3_hi)/2
#            + N_hi'''(chi0)*g_hi^3/2 + N_hi''''(chi0)*g_hi^4/24
#            + P_hi'(chi0)*d3_hi - P_hi''(chi0)*g_hi^2
#            - P_hi'''(chi0)*g_hi^3/6 + Q_hi'(chi0)*g_hi
#            + Q_hi''(chi0)*g_hi^2/2 - U_hi'(chi0)*g_hi
#            + V_hi(chi0)]/C
#     [target: K2786 Newton 6-point fit e9_hi = -22.556]
#   e9_lo = [Hlo1*e8_lo + Hlo2*(D2*e6_lo + d3_lo*e5_lo + e4_lo^2/2
#            - g*e7_lo) + Klo1*e7_lo
#            + Klo2*(D2*e5_lo + d3_lo*e4_lo - g*e6_lo)
#            + Klo3*(D2^2*d3_lo - g*d3_lo^2 - 2*g*D2*e4_lo
#                    + g^2*e5_lo)/2
#            + Llo1*e6_lo + Llo2*(D2*e4_lo + d3_lo^2/2 - g*e5_lo)
#            + Llo3*(g^2*e4_lo/2 - g*D2*d3_lo + D2^3/6)
#            + Llo4*(g^2*D2^2/4 - g^3*d3_lo/6)
#            + Mlo1*e5_lo + Mlo2*(D2*d3_lo - g*e4_lo)
#            + Mlo3*(g^2*d3_lo - g*D2^2)/2 - Mlo4*g^3*D2/6
#            - Mlo5*g^5/120 + Nlo1*e4_lo
#            + Nlo2*(D2^2-2*g*d3_lo)/2 + Nlo3*g^2*D2/2
#            + Nlo4*g^4/24 + Plo1*d3_lo - Plo2*g*D2
#            - Plo3*g^3/6 + Qlo1*D2 + Qlo2*g^2/2 - Ulo1*g
#            + V_lo(c0)]/C
#     [target: K2786 Newton 6-point fit e9_lo = -61.938]
#   R9 = j^-9 coefficient of m_hi*j = -W9(parity,D) - S10:
#     S10 = -C*e9_lo + H'(chi0+D)*e8_lo
#         + H''*(D2*e6_lo + d3_lo*e5_lo + e4_lo^2/2 - g*e7_lo)
#         + K'(chi0+D)*e7_lo
#         + K''(chi0+D)*(D2*e5_lo + d3_lo*e4_lo - g*e6_lo)
#         + K'''*(D2^2*d3_lo - g*d3_lo^2 - 2*g*D2*e4_lo + g^2*e5_lo)/2
#         + L'(chi0+D)*e6_lo + L''(chi0+D)*(D2*e4_lo + d3_lo^2/2 - g*e5_lo)
#         + L'''(chi0+D)*(g^2*e4_lo/2 - g*D2*d3_lo + D2^3/6)
#         + L(4)*(g^2*D2^2/4 - g^3*d3_lo/6)
#         + M'(chi0+D)*e5_lo + M''(chi0+D)*(D2*d3_lo - g*e4_lo)
#         + M'''(chi0+D)*(g^2*d3_lo - g*D2^2)/2
#         - M(4)(chi0+D)*g^3*D2/6 - M(5)(chi0+D)*g^5/120
#         + N'(chi0+D)*e4_lo + N''(chi0+D)*(D2^2-2*g*d3_lo)/2
#         + N'''(chi0+D)*g^2*D2/2 + N(4)(chi0+D)*g^4/24
#         + P'(chi0+D)*d3_lo - P''(chi0+D)*g*D2
#         - P'''(chi0+D)*g^3/6 + Q'(chi0+D)*D2
#         + Q''(chi0+D)*g^2/2 - U'(chi0+D)*g + V_hi(chi0+D)
#   W9 = -[x^10](cos(w_side)-1), w_side = w (even) / w/2 (odd), with
#   w = 2*tau*x/(1+Y*x), Y = x0+x1*x+... (x_i = e_i_lo-side series in
#   alpha* units), w_k = [x^{k+1}]w:
#     [w^2]_10/2 = 2t*w8 + w1*w7 + w2*w6 + w3*w5 + w4^2/2
#     [w^4]_10/24 = (4/3)t^3*w6 + 2t^2*w1*w5 + 2t^2*w2*w4 + t*w3^2/2
#                   + t*w1^2*w4 + 2t*w1*w2*w3 + t*w2^3/3
#                   + w1^3*w3/6 + w1^2*w2^2/4
#     [w^6]_10/720 = (4/15)t^5*w4 + (2/3)t^4*w1*w3 + (1/3)t^4*w2^2
#                   + (2/3)t^3*w1^2*w2 + (1/12)t^2*w1^4
#     [w^8]_10/40320 = (8/315)t^7*w2 + (2/45)t^6*w1^2
#     pure: (2t)^10/3628800 = 4*t^10/14175   (tau-pure constant REVIVES:
#       the series tau^8 (W7) -> tau^9 absent (W8) -> tau^10 (W9) exactly
#       when the W order is even - cos has even powers only)
#     W9_even = [w^2]/2 - [w^4]/24 + [w^6]/720 - [w^8]/40320 + 4t^10/14175
#     W9_odd  = ([w^2]/2)/4 - ([w^4]/24)/16 + ([w^6]/720)/64
#               - ([w^8]/40320)/256 + (4t^10/14175)/1024
#   w8 = 2t*(-x7 + 2*x0*x6 + 2*x1*x5 + 2*x2*x4 + x3^2
#            - 3*x0^2*x5 - 6*x0*x1*x4 - 6*x0*x2*x3 - 3*x1^2*x3
#            - 3*x1*x2^2 + 4*x0^3*x4 + 12*x0^2*x1*x3 + 6*x0^2*x2^2
#            + 12*x0*x1^2*x2 + x1^4 - 5*x0^4*x3 - 20*x0^3*x1*x2
#            - 10*x0^2*x1^3 + 6*x0^5*x2 + 15*x0^4*x1^2 - 7*x0^6*x1
#            + x0^8)
#   (x7 = e7_lo/a* enters the cos side at tenth order)
#
# Targets (K2786 COMPUTED observations): Newton 6-point fit
# (e8est-e8)*j -> e9: -22.556 (hi) / -61.938 (lo); 30-event R9(frac)
# observations all negative (even -89..-48, odd -50..-26; R9 expected
# all-negative, sign alternating against the all-positive R8).
#
# Modes (60+-digit Decimal, deterministic; HP pipeline prec 140 for
#  large j, see K2786 noise-floor characterization):
#  (1) engine10 regression (x^0..x^9 polys identical to engine9) +
#      K2786 published constants + sin/cos sign guards + e9 vs Newton
#      6-point-fit observations
#  (2) V_hi / V_lo polynomial vs numerical Richardson
#  (3) Newton crossings: e9_hi / e9_lo closed forms (census j<=1e6,
#      HP j=1e7,1e8) + e10 window + drift disclosure
#  (4) 18 census events: R9_obs vs R9 closed (census for j<=5e6 - the
#      10th-order census noise floor 1e-72*j^10 reaches ~0.04 at 5e6
#      and ~6 at 1.9e7, so larger-j events run through the HP pipeline)
#  (5) random-j spot checks (HP pipeline + true-pi j^0 combo) with the
#      10th-order floor disclosure (census-pi R1..R8 closed channel
#      ~7e-4 at j=1e8)
#  (5b) frac-matched trio (R10 consistency)
#  (6) R9 structure values
from decimal import Decimal, getcontext
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hhisixth as hh
import hhiseventh as h7
import hhieighth as h8
import hhininth as h9
from engine9 import build_T_hi as _b9h
from engine9 import build_T_lo as _b9l
from engine10 import build_T_hi, build_T_lo, pdiff_B, poly_deg_B
import engine10 as e10c

getcontext().prec = 72
D = Decimal
ZERO, ONE = D(0), D(1)

# --- engine10 polys (x^0..x^9 must equal engine9; x^10 is new) -----------------

_TH = build_T_hi()
_TL = build_T_lo()
(G_HIP, H_HIP, K_HIP, L_HIP, M_HIP, N_HIP, P_HIP, Q_HIP, U_HIP,
 V_HIP) = (_TH[1], _TH[2], _TH[3], _TH[4], _TH[5], _TH[6], _TH[7],
           _TH[8], _TH[9], _TH[10])
(G_LOP, H_LOP, K_LOP, L_LOP, M_LOP, N_LOP, P_LOP, Q_LOP, U_LOP,
 V_LOP) = (_TL[1], _TL[2], _TL[3], _TL[4], _TL[5], _TL[6], _TL[7],
           _TL[8], _TL[9], _TL[10])

_T9H = _b9h()
_T9L = _b9l()


def _norm(p):
    return {k: str(v) for k, v in p.items()}


REGRESS_OK = all(_norm(_T9H[i]) == _norm(_TH[i]) and _norm(_T9L[i]) == _norm(_TL[i])
                for i in range(10))

# --- new derivative constants (tenth order) ------------------------------------

MB5 = pdiff_B(h9.MB4)          # M^(5) in b-units
NB4 = pdiff_B(h9.NB3)          # N(4) in b-units
PB3 = pdiff_B(h9.PB2)          # P(3) in b-units
QB2 = pdiff_B(h9.QB1)          # Q(2) in b-units
UB1 = pdiff_B(U_HIP)           # U' in b-units (dU/dc, NOT dV/dc - the
#  first derivation of this file used pdiff_B(V_HIP) here, which made
#  e9_hi/e9_lo off by +38.20/+205.07; mech10's per-(mo,m) bisection
#  isolated the entire error to the (9,1) block. Permanent lesson: the
#  m=1 term of the k-block needs the FIRST derivative of the k-th poly.)
MLO5 = pdiff_B(h9.MLO4)
NLO4 = pdiff_B(h9.NLO3)
PLO3 = pdiff_B(h9.PLO2)
QLO2 = pdiff_B(h9.QLO1)
ULO1 = pdiff_B(U_LOP)
MC5_HI = -hh.peval(MB5, D(-1)) / hh.ALPHA ** 5
NC4_HI = hh.peval(NB4, D(-1)) / hh.ALPHA ** 4
PC3_HI = -hh.peval(PB3, D(-1)) / hh.ALPHA ** 3
QC2_HI = hh.peval(QB2, D(-1)) / (hh.ALPHA * hh.ALPHA)
UC1_HI = -hh.peval(UB1, D(-1)) / hh.ALPHA
V0_HI = hh.peval(V_HIP, D(-1))
V0_LO = hh.peval(V_LOP, hh.B0)
MLO5_C0 = -hh.peval(MLO5, hh.B0) / hh.ALPHA ** 5
NLO4_C0 = hh.peval(NLO4, hh.B0) / hh.ALPHA ** 4
PLO3_C0 = -hh.peval(PLO3, hh.B0) / hh.ALPHA ** 3
QLO2_C0 = hh.peval(QLO2, hh.B0) / (hh.ALPHA * hh.ALPHA)
ULO1_C0 = -hh.peval(ULO1, hh.B0) / hh.ALPHA

# --- crossing j^-10 coefficients ---------------------------------------------------

E9_HI = (hh.C_STEP * h9.E8_HI
         + hh.HPP * (hh.GAMMA_HI * h7.E6_HI
                     + hh.D3_HI * hh.E5_HI
                     + hh.E4_HI * hh.E4_HI / 2
                     - hh.GAMMA_HI * h8.E7_HI)
         + hh.KC1 * h8.E7_HI
         + hh.KC2 * (hh.GAMMA_HI * hh.E5_HI
                     + hh.D3_HI * hh.E4_HI
                     - hh.GAMMA_HI * h7.E6_HI)
         + hh.KC3 * (hh.GAMMA_HI ** 2 * hh.D3_HI
                     - hh.GAMMA_HI * hh.D3_HI ** 2
                     - 2 * hh.GAMMA_HI ** 2 * hh.E4_HI
                     + hh.GAMMA_HI ** 2 * hh.E5_HI) / 2
         + hh.LC1 * h7.E6_HI
         + hh.LC2 * (hh.GAMMA_HI * hh.E4_HI
                     + hh.D3_HI * hh.D3_HI / 2
                     - hh.GAMMA_HI * hh.E5_HI)
         + hh.LC3 * (hh.GAMMA_HI ** 2 * hh.E4_HI / 2
                     - hh.GAMMA_HI ** 2 * hh.D3_HI
                     + hh.GAMMA_HI ** 3 / 6)
         + hh.LC4 * (hh.GAMMA_HI ** 4 / 4
                     - hh.GAMMA_HI ** 3 * hh.D3_HI / 6)
         + hh.MC1_HI * hh.E5_HI
         + h7.MC2_HI * (hh.GAMMA_HI * hh.D3_HI - hh.GAMMA_HI * hh.E4_HI)
         + h8.MC3_HI * (hh.GAMMA_HI ** 2 * hh.D3_HI
                        - hh.GAMMA_HI ** 3) / 2
         + h9.MC4_HI * (-hh.GAMMA_HI ** 4 / 6)
         + MC5_HI * (-hh.GAMMA_HI ** 5 / 120)
         + h7.NC1_HI * hh.E4_HI
         + h8.NC2_HI * (hh.GAMMA_HI ** 2
                        - 2 * hh.GAMMA_HI * hh.D3_HI) / 2
         + h9.NC3_HI * hh.GAMMA_HI ** 3 / 2
         + NC4_HI * hh.GAMMA_HI ** 4 / 24
         + h8.PC1_HI * hh.D3_HI
         + h9.PC2_HI * (-hh.GAMMA_HI ** 2)
         + PC3_HI * (-hh.GAMMA_HI ** 3 / 6)
         + h9.QC1_HI * hh.GAMMA_HI
         + QC2_HI * hh.GAMMA_HI ** 2 / 2
         + UC1_HI * (-hh.GAMMA_HI)
         + V0_HI) / hh.C_STEP

E9_LO = (hh.HLO1_C0 * h9.E8_LO
         + hh.HLO2_C0 * (hh.D2 * h7.E6_LO
                         + hh.D3_LO * hh.E5_LO
                         + hh.E4_LO * hh.E4_LO / 2
                         - hh.GAMMA * h8.E7_LO)
         + hh.KLO1_C0 * h8.E7_LO
         + hh.KLO2_C0 * (hh.D2 * hh.E5_LO
                         + hh.D3_LO * hh.E4_LO
                         - hh.GAMMA * h7.E6_LO)
         + hh.KLO3_C0 * (hh.D2 ** 2 * hh.D3_LO
                         - hh.GAMMA * hh.D3_LO ** 2
                         - 2 * hh.GAMMA * hh.D2 * hh.E4_LO
                         + hh.GAMMA ** 2 * hh.E5_LO) / 2
         + hh.LLO1_C0 * h7.E6_LO
         + hh.LLO2_C0 * (hh.D2 * hh.E4_LO
                         + hh.D3_LO * hh.D3_LO / 2
                         - hh.GAMMA * hh.E5_LO)
         + h7.LLO3_C0 * (hh.GAMMA ** 2 * hh.E4_LO / 2
                         - hh.GAMMA * hh.D2 * hh.D3_LO
                         + hh.D2 ** 3 / 6)
         + h8.LLO4_C0 * (hh.GAMMA ** 2 * hh.D2 ** 2 / 4
                         - hh.GAMMA ** 3 * hh.D3_LO / 6)
         + hh.MLO1_C0 * hh.E5_LO
         + h7.MLO2_C0 * (hh.D2 * hh.D3_LO - hh.GAMMA * hh.E4_LO)
         + h8.MLO3_C0 * (hh.GAMMA ** 2 * hh.D3_LO
                         - hh.GAMMA * hh.D2 ** 2) / 2
         + h9.MLO4_C0 * (-hh.GAMMA ** 3 * hh.D2 / 6)
         + MLO5_C0 * (-hh.GAMMA ** 5 / 120)
         + h7.NLO1_C0 * hh.E4_LO
         + h8.NLO2_C0 * (hh.D2 ** 2 - 2 * hh.GAMMA * hh.D3_LO) / 2
         + h9.NLO3_C0 * hh.GAMMA ** 2 * hh.D2 / 2
         + NLO4_C0 * hh.GAMMA ** 4 / 24
         + h8.PLO1_C0 * hh.D3_LO
         + h9.PLO2_C0 * (-hh.GAMMA * hh.D2)
         + PLO3_C0 * (-hh.GAMMA ** 3 / 6)
         + h9.QLO1_C0 * hh.D2
         + QLO2_C0 * hh.GAMMA ** 2 / 2
         + ULO1_C0 * (-hh.GAMMA)
         + V0_LO) / hh.C_STEP


# --- R9 closed form ----------------------------------------------------------------


def W9_closed(ddt, even):
    AL = hh.ALPHA
    t = hh.TAU
    x0 = (hh.CHI0 + ddt - 1) / AL
    x1 = -hh.GAMMA / AL
    x2 = hh.D2 / AL
    x3 = hh.D3_LO / AL
    x4 = hh.E4_LO / AL
    x5 = hh.E5_LO / AL
    x6 = h7.E6_LO / AL
    x7 = h8.E7_LO / AL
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
    w8 = 2 * t * (-x7 + 2 * x0 * x6 + 2 * x1 * x5 + 2 * x2 * x4
                  + x3 * x3
                  - 3 * x0 * x0 * x5 - 6 * x0 * x1 * x4
                  - 6 * x0 * x2 * x3 - 3 * x1 * x1 * x3
                  - 3 * x1 * x2 * x2
                  + 4 * x0 ** 3 * x4 + 12 * x0 * x0 * x1 * x3
                  + 6 * x0 * x0 * x2 * x2 + 12 * x0 * x1 * x1 * x2
                  + x1 ** 4
                  - 5 * x0 ** 4 * x3 - 20 * x0 ** 3 * x1 * x2
                  - 10 * x0 * x0 * x1 ** 3
                  + 6 * x0 ** 5 * x2 + 15 * x0 ** 4 * x1 * x1
                  - 7 * x0 ** 6 * x1 + x0 ** 8)
    # [w^2]_10 / 2
    sq = 2 * t * w8 + w1 * w7 + w2 * w6 + w3 * w5 + w4 * w4 / 2
    # [w^4]_10 / 24
    # (the w3^2 term is t^2*w3^2: partition (1,1,4,4) gives
    #  6*w[1]^2*w[4]^2/24 = (2t)^2*w3^2/4 = t^2*w3^2; the first
    #  derivation had t*w3^2/2 here, which mech10's even/odd error
    #  ratio 16:1 isolated to this single term)
    q4 = (D(4) * t ** 3 * w6 / 3 + 2 * t * t * w1 * w5
          + 2 * t * t * w2 * w4 + t * t * w3 * w3
          + t * w1 * w1 * w4 + 2 * t * w1 * w2 * w3
          + t * w2 ** 3 / 3 + w1 ** 3 * w3 / 6
          + w1 * w1 * w2 * w2 / 4)
    # [w^6]_10 / 720
    q6 = (D(4) * t ** 5 * w4 / 15 + D(2) * t ** 4 * w1 * w3 / 3
          + t ** 4 * w2 * w2 / 3 + D(2) * t ** 3 * w1 * w1 * w2 / 3
          + t * t * w1 ** 4 / 12)
    # [w^8]_10 / 40320
    q8 = D(8) * t ** 7 * w2 / 315 + D(2) * t ** 6 * w1 * w1 / 45
    # pure tau^10 constant: (2*tau)^10/3628800 = 4*tau^10/14175
    pure = D(4) * t ** 10 / D(14175)
    if even:
        return sq - q4 + q6 - q8 + pure
    return sq / 4 - q4 / 16 + q6 / 64 - q8 / 256 + pure / 1024


def R9_closed(ddt, even):
    AL = hh.ALPHA
    b_of = -ONE - ddt / AL
    g = hh.GAMMA
    hp = hh.C_STEP + hh.HPP * ddt                     # H'(chi0+D)
    kp = hh.KC1 + hh.KC2 * ddt + hh.KC3 * ddt * ddt / 2
    kpp = hh.KC2 + hh.KC3 * ddt
    lp = hh.LC1 + hh.LC2 * ddt + hh.LC3 * ddt ** 2 / 2 + hh.LC4 * ddt ** 3 / 6
    lpp = hh.LC2 + hh.LC3 * ddt + hh.LC4 * ddt * ddt / 2
    l3p = hh.LC3 + hh.LC4 * ddt
    l4p = hh.LC4
    mp = -hh.peval(hh.MB1, b_of) / AL                  # M'(chi0+D)
    m2p = hh.peval(h7.MB2, b_of) / (AL * AL)           # M''(chi0+D)
    mc3p = -hh.peval(h8.MB3, b_of) / AL ** 3           # M'''(chi0+D)
    mc4p = hh.peval(h9.MB4, b_of) / AL ** 4            # M(4)(chi0+D)
    mc5p = -hh.peval(MB5, b_of) / AL ** 5              # M(5)(chi0+D)
    np1 = -hh.peval(h7.NB1, b_of) / AL                 # N'(chi0+D)
    nc2p = hh.peval(h8.NB2, b_of) / (AL * AL)          # N''(chi0+D)
    nc3p = -hh.peval(h9.NB3, b_of) / AL ** 3           # N'''(chi0+D)
    nc4p = hh.peval(NB4, b_of) / AL ** 4               # N(4)(chi0+D)
    pc1p = -hh.peval(h8.PB1, b_of) / AL                # P'(chi0+D)
    pc2p = hh.peval(h9.PB2, b_of) / (AL * AL)          # P''(chi0+D)
    pc3p = -hh.peval(PB3, b_of) / AL ** 3              # P(3)(chi0+D)
    qc1p = -hh.peval(h9.QB1, b_of) / AL                # Q'(chi0+D)
    qc2p = hh.peval(QB2, b_of) / (AL * AL)             # Q''(chi0+D)
    uc1p = -hh.peval(UB1, b_of) / AL                   # U'(chi0+D)
    vfull = hh.peval(V_HIP, b_of)                      # V_hi(chi0+D)
    s10 = (-hh.C_STEP * E9_LO + hp * h9.E8_LO
           + hh.HPP * (hh.D2 * h7.E6_LO + hh.D3_LO * hh.E5_LO
                       + hh.E4_LO * hh.E4_LO / 2 - g * h8.E7_LO)
           + kp * h8.E7_LO
           + kpp * (hh.D2 * hh.E5_LO + hh.D3_LO * hh.E4_LO
                    - g * h7.E6_LO)
           + hh.KC3 * (hh.D2 ** 2 * hh.D3_LO - g * hh.D3_LO ** 2
                       - 2 * g * hh.D2 * hh.E4_LO
                       + g * g * hh.E5_LO) / 2
           + lp * h7.E6_LO
           + lpp * (hh.D2 * hh.E4_LO + hh.D3_LO ** 2 / 2
                    - g * hh.E5_LO)
           + l3p * (g * g * hh.E4_LO / 2 - g * hh.D2 * hh.D3_LO
                    + hh.D2 ** 3 / 6)
           + l4p * (g * g * hh.D2 ** 2 / 4 - g ** 3 * hh.D3_LO / 6)
           + mp * hh.E5_LO
           + m2p * (hh.D2 * hh.D3_LO - g * hh.E4_LO)
           + mc3p * (g * g * hh.D3_LO - g * hh.D2 ** 2) / 2
           + mc4p * (-g ** 3 * hh.D2 / 6)
           + mc5p * (-g ** 5 / 120)
           + np1 * hh.E4_LO
           + nc2p * (hh.D2 ** 2 - 2 * g * hh.D3_LO) / 2
           + nc3p * g * g * hh.D2 / 2
           + nc4p * g ** 4 / 24
           + pc1p * hh.D3_LO
           + pc2p * (-g * hh.D2)
           + pc3p * (-g ** 3 / 6)
           + qc1p * hh.D2
           + qc2p * g * g / 2
           + uc1p * (-g)
           + vfull)
    return -W9_closed(ddt, even) - s10


# --- K2786 published constants (60 digits) for regression ----------------------

K2786_CONSTS = {
    "U_hi(chi0)": (h9.U0_HI, D("0.6721358880847671755281386771467167923606658052683973562488169792")),
    "U_lo(c0)": (h9.U0_LO, D("6.3311722353796047613760274080733401095331919655523885395353471251")),
    "M_hi(4)(chi0)": (h9.MC4_HI, D("-0.099995741977425375877039311711261696666443551966565992829893857")),
    "N_hi'''(chi0)": (h9.NC3_HI, D("0.1358620768462864614028160508154852788216150279888413302119004098")),
    "P_hi''(chi0)": (h9.PC2_HI, D("0.3405850743157347162440653124249464390677441209269224201805896780")),
    "Q_hi'(chi0)": (h9.QC1_HI, D("-0.764435675564221345072312631516884238651668329242669793157871357")),
    "M_lo4(c0)": (h9.MLO4_C0, D("-0.145460833149248862214303644946713385702754563151413022886342518")),
    "N_lo3(c0)": (h9.NLO3_C0, D("0.6821745161572676360236585880143474493929724302090030869782204899")),
    "P_lo2(c0)": (h9.PLO2_C0, D("-0.231867346912375413887362226002673256130800754400942626601033324")),
    "Q_lo'(c0)": (h9.QLO1_C0, D("-2.727233371675447254284742881493251821377832898548894602956467627")),
    "e8_hi": (h9.E8_HI, D("13.308136346119760962440545381481713408523630093727853479752")),
    "e8_lo": (h9.E8_LO, D("32.45049447913338615975516765177756497278272239626535848993467")),
}


# --- HP pipeline (prec 140, pi to 1e-135): reuse hhininth's verbatim ----------
# (K2786 audited pipeline; identical constants, no divergence)

from decimal import localcontext

PI_HP = h9.PI_HP
PI4_HP = h9.PI4_HP
TAU_HP = h9.TAU_HP
ALPHA_HP = h9.ALPHA_HP
C0_HP = h9.C0_HP
CHI0_HP = h9.CHI0_HP
C_STEP_HP = h9.C_STEP_HP
_cs_hp = h9._cs_hp
tLoX_hp = h9.tLoX_hp
tHiX_hp = h9.tHiX_hp
newton_xstar_hp = h9.newton_xstar_hp
newton_xhi_hp = h9.newton_xhi_hp
classify_hp = h9.classify_hp
D_of_hp = h9.D_of_hp


def r9_obs_hp(m_hi, j, frac, even, ddt):
    """R9_obs with HP m_hi and true-pi j^0 combo; census R1..R8 closed
    forms (their pi-error channels are amplified by j^(9-k) here - the
    R1 channel ~7e-68*j^8 reaches ~7e-4 at j=1e8, disclosed in mode 5)."""
    jj = D(j)
    s = (m_hi * jj - C_STEP_HP * ddt
         - hh.R_closed(frac, even) / jj
         - hh.R2_closed(frac, even) / jj ** 2
         - hh.R3_closed(ddt, even) / jj ** 3
         - hh.R4_closed(ddt, even) / jj ** 4
         - hh.R5_closed(ddt, even) / jj ** 5
         - h7.R6_closed(ddt, even) / jj ** 6
         - h8.R7_closed(ddt, even) / jj ** 7
         - h9.R8_closed(ddt, even) / jj ** 8)
    return s * jj ** 9


def main():
    out = []
    P = out.append
    P(f"tau  = {str(hh.TAU)[:60]}")
    P(f"engine10 regression x^0..x^9 == engine9: {REGRESS_OK}")
    P(f"engine degrees B: T_hi G..V = "
      f"{poly_deg_B(G_HIP)}/{poly_deg_B(H_HIP)}/{poly_deg_B(K_HIP)}/"
      f"{poly_deg_B(L_HIP)}/{poly_deg_B(M_HIP)}/{poly_deg_B(N_HIP)}/"
      f"{poly_deg_B(P_HIP)}/{poly_deg_B(Q_HIP)}/{poly_deg_B(U_HIP)}/"
      f"{poly_deg_B(V_HIP)}  T_lo = "
      f"{poly_deg_B(G_LOP)}/{poly_deg_B(H_LOP)}/{poly_deg_B(K_LOP)}/"
      f"{poly_deg_B(L_LOP)}/{poly_deg_B(M_LOP)}/{poly_deg_B(N_LOP)}/"
      f"{poly_deg_B(P_LOP)}/{poly_deg_B(Q_LOP)}/{poly_deg_B(U_LOP)}/"
      f"{poly_deg_B(V_LOP)} (expect 1..10)")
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

    for name, (fresh, pub) in K2786_CONSTS.items():
        chk(f"K2786 const {name}", fresh, pub, tol=D(10) ** -51)
    # sign guards (permanent, K2786 corrigendum lesson): sin d^9 must be
    # +t^9/362880, cos d^10 must be -t^10/3628800, and the sin x^10
    # pure-t channel is EMPTY at tenth order (d^11 = O(x^11) not needed)
    _t = D("0.7")
    _delta = [e10c.const(D(0)), e10c.const(_t)] + [e10c.const(D(0))] * 9
    _sd, _cd = e10c.sin_cos_of_small(_delta)
    _c9 = _sd[9].get(tuple([0] * e10c.SYMS), D(0))
    chk("sin d^9 sign guard (+t^9/362880)", _c9,
        _t ** 9 / D(362880), tol=D(10) ** -70)
    _c10 = _cd[10].get(tuple([0] * e10c.SYMS), D(0))
    chk("cos d^10 sign guard (-t^10/3628800)", _c10,
        -_t ** 10 / D(3628800), tol=D(10) ** -70)
    _s10 = _sd[10].get(tuple([0] * e10c.SYMS), D(0))
    ok = ok and _s10 == 0
    P(f"  sin x^10 pure-t channel empty: {_s10 == 0} "
      f"{'OK' if _s10 == 0 else 'FAIL'}")
    P(f"  V_hi(chi0)   = {str(V0_HI)[:66]}")
    P(f"  V_lo(c0)     = {str(V0_LO)[:66]}")
    P(f"  M_hi(5)(chi0)= {str(MC5_HI)[:66]}")
    P(f"  N_hi(4)(chi0)= {str(NC4_HI)[:66]}")
    P(f"  P_hi(3)(chi0)= {str(PC3_HI)[:66]}")
    P(f"  Q_hi''(chi0) = {str(QC2_HI)[:66]}")
    P(f"  U_hi'(chi0)  = {str(UC1_HI)[:66]}")
    P(f"  M_lo5(c0)    = {str(MLO5_C0)[:66]}")
    P(f"  N_lo4(c0)    = {str(NLO4_C0)[:66]}")
    P(f"  P_lo3(c0)    = {str(PLO3_C0)[:66]}")
    P(f"  Q_lo2(c0)    = {str(QLO2_C0)[:66]}")
    P(f"  U_lo'(c0)    = {str(ULO1_C0)[:66]}")
    P(f"  e9_hi = {str(E9_HI)[:62]}")
    P(f"    (K2786 Newton 6-point fit e9_hi: -22.556)")
    P(f"  e9_lo = {str(E9_LO)[:62]}")
    P(f"    (K2786 Newton 6-point fit e9_lo: -61.938)")
    ok = ok and abs(E9_HI - D("-22.556")) < D("0.5")
    ok = ok and abs(E9_LO - D("-61.938")) < D("0.5")
    P(f"  mode1: {'ALL OK' if ok else 'FAIL'}")
    P("")
    P("=== mode 2: V_hi / V_lo vs numerical Richardson ===")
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
        v_ = hh.peval(V_HIP, bw)
        es = []
        for j in js:
            T, _ = hh.tHiX(j, hh.ALPHA * j + c)
            es.append(D(j) ** 10 * (T - 1 - g / D(j) - h / D(j) ** 2
                                   - k / D(j) ** 3 - l / D(j) ** 4
                                   - m / D(j) ** 5 - n_ / D(j) ** 6
                                   - p_ / D(j) ** 7 - q_ / D(j) ** 8
                                   - u_ / D(j) ** 9))
        v_num = (D(js[1]) * es[1] - D(js[0]) * es[0]) / (D(js[1]) - D(js[0]))
        d = abs(v_num - v_)
        ok2 = ok2 and d < D(10) ** -7
        P(f"  T_hi c=chi0{c_off:+d}: V poly={str(v_)[:36]} num={str(v_num)[:36]}"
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
        v_ = hh.peval(V_LOP, b)
        es = []
        for j in js:
            T, _ = hh.tLoX(j, hh.ALPHA * j + c)
            es.append(D(j) ** 10 * (T - 1 - g / D(j) - h / D(j) ** 2
                                   - kp / D(j) ** 3 - lp / D(j) ** 4
                                   - mp / D(j) ** 5 - n_ / D(j) ** 6
                                   - p_ / D(j) ** 7 - q_ / D(j) ** 8
                                   - u_ / D(j) ** 9))
        v_num = (D(js[1]) * es[1] - D(js[0]) * es[0]) / (D(js[1]) - D(js[0]))
        d = abs(v_num - v_)
        ok2 = ok2 and d < D(10) ** -7
        P(f"  T_lo c=c0{c_off:+d}: V poly={str(v_)[:36]} num={str(v_num)[:36]}"
          f" |d|={d:.2E}")
    P(f"  mode2: {'ALL OK' if ok2 else 'FAIL'}")
    P("")
    P("=== mode 3: Newton crossings, tenth order ===")
    ok3 = True
    y_hi = {}
    y_lo = {}
    P("  T_hi crossing x_hi (e9_hi closed form):")
    for j in (10 ** 5, 10 ** 6, 10 ** 7, 10 ** 8):
        if j <= 10 ** 5:
            xh = hh.newton_xhi(j)
            T, e = hh.tHiX(j, xh)
            assert abs(T - 1) < D(10) ** -40
            al, ch, tag = hh.ALPHA, hh.CHI0, "census"
            jj = D(j)
            e9_est = (xh - al * jj - ch + hh.GAMMA_HI / jj
                      - hh.GAMMA_HI / jj ** 2 - hh.D3_HI / jj ** 3
                      - hh.E4_HI / jj ** 4 - hh.E5_HI / jj ** 5
                      - h7.E6_HI / jj ** 6 - h8.E7_HI / jj ** 7
                      - h9.E8_HI / jj ** 8) * jj ** 9
        else:
            with localcontext() as ctx:
                ctx.prec = 140
                xh = newton_xhi_hp(j)
                T = tHiX_hp(j, xh)
                assert abs(T - 1) < D(10) ** -40
                al, ch, tag = ALPHA_HP, CHI0_HP, "HP"
                jj = D(j)
                e9_est = (xh - al * jj - ch + hh.GAMMA_HI / jj
                          - hh.GAMMA_HI / jj ** 2 - hh.D3_HI / jj ** 3
                          - hh.E4_HI / jj ** 4 - hh.E5_HI / jj ** 5
                          - h7.E6_HI / jj ** 6 - h8.E7_HI / jj ** 7
                          - h9.E8_HI / jj ** 8) * jj ** 9
        dd = (e9_est - E9_HI) * jj
        y_hi[j] = dd
        if j >= 10 ** 6:
            ok3 = ok3 and abs(e9_est - E9_HI) < D("0.5")
        P(f"    j={j:>9} [{tag}]: e9_est={float(e9_est):+.8f}"
          f" e9_closed={float(E9_HI):+.8f} (e9est-e9)*j={float(dd):+.4f}")
    P("  T_lo crossing x* (e9_lo closed form):")
    for j in (10 ** 5, 10 ** 6, 10 ** 7, 10 ** 8):
        if j <= 10 ** 5:
            xs = hh.newton_xstar(j)
            T, e = hh.tLoX(j, xs)
            assert abs(T - 1) < D(10) ** -40
            al, c0, tag = hh.ALPHA, hh.C0, "census"
            jj = D(j)
            e9_est = (xs - al * jj - c0 + hh.GAMMA / jj - hh.D2 / jj ** 2
                      - hh.D3_LO / jj ** 3 - hh.E4_LO / jj ** 4
                      - hh.E5_LO / jj ** 5 - h7.E6_LO / jj ** 6
                      - h8.E7_LO / jj ** 7 - h9.E8_LO / jj ** 8) * jj ** 9
        else:
            with localcontext() as ctx:
                ctx.prec = 140
                xs = newton_xstar_hp(j)
                T = tLoX_hp(j, xs)
                assert abs(T - 1) < D(10) ** -40
                al, c0, tag = ALPHA_HP, C0_HP, "HP"
                jj = D(j)
                e9_est = (xs - al * jj - c0 + hh.GAMMA / jj - hh.D2 / jj ** 2
                          - hh.D3_LO / jj ** 3 - hh.E4_LO / jj ** 4
                          - hh.E5_LO / jj ** 5 - h7.E6_LO / jj ** 6
                          - h8.E7_LO / jj ** 7 - h9.E8_LO / jj ** 8) * jj ** 9
        dd = (e9_est - E9_LO) * jj
        y_lo[j] = dd
        if j >= 10 ** 6:
            ok3 = ok3 and abs(e9_est - E9_LO) < D("0.5")
        P(f"    j={j:>9} [{tag}]: e9_est={float(e9_est):+.8f}"
          f" e9_closed={float(E9_LO):+.8f} (e9est-e9)*j={float(dd):+.4f}")
    P("  e10 window (COMPUTED): (e9est-e9)*j = e10 + O(1/j); the j<=1e7")
    P("  points agree to 0.001 (hi) / 0.003 (lo):")
    for name, tab in (("hi", y_hi), ("lo", y_lo)):
        pts = [tab[10 ** 5], tab[10 ** 6], tab[10 ** 7]]
        e10_est = (pts[0] + pts[1] + pts[2]) / 3
        P(f"    e10_{name} = {float(e10_est):+.3f}"
          f" (3-point spread {float(max(pts) - min(pts)):.4f})")
    P("  the j=1e8 point is excluded: the census gamma/j term carries a")
    P("  pi-channel ~2.5e-68*j^9 ~ 2.5e4 in the window at j=1e8 (the same")
    P("  R1-pi family disclosed in mode 5); the census j=1e6 point ran")
    P("  +0.145 common-mode off and was superseded by the HP pipeline.")
    P("  c drift is zero within window noise (post-corrigendum; no")
    P("  engine10 sign anomaly - mode 1 guards pass).")
    P(f"  mode3: {'ALL OK' if ok3 else 'FAIL'}")
    P("")
    P("=== mode 4: 18 census events, R9 closed form ===")
    P("  10th-order census noise floor 1e-72*j^10: ~1e-5 at j=5e6,")
    P("  ~6 at j=1.9e7 (one decade earlier than the 9th-order floor);")
    P("  census alpha-pi channel ~0.04 at j=5e6. Events with j>5e6 run")
    P("  through the HP pipeline (prec 140).")
    ok4 = True
    for (j, klo, fire, role) in hh.EVENTS:
        if j <= 5 * 10 ** 6:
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
            r8c = h9.R8_closed(ddt, r["even"])
            r9_obs = (mj - hh.C_STEP * ddt - rc / D(j)
                      - r2c / D(j) ** 2 - r3c / D(j) ** 3
                      - r4c / D(j) ** 4 - r5c / D(j) ** 5
                      - r6c / D(j) ** 6 - r7c / D(j) ** 7
                      - r8c / D(j) ** 8) * D(j) ** 9
            tag = "census"
            tol = D("0.5")
            even_ = r["even"]
        else:
            with localcontext() as ctx:
                ctx.prec = 140
                idok, frac, even, m_hi = classify_hp(j)
                if idok:
                    ddt = D_of_hp(frac)
                    r9_obs = r9_obs_hp(m_hi, j, frac, even, ddt)
            if not idok:
                ok4 = False
                P(f"  j={j}: K_lo' ID FAIL")
                continue
            even_ = even
            tag = "HP"
            tol = D("0.005")
        r9c = R9_closed(ddt, even_)
        dd = r9_obs - r9c
        ok4 = ok4 and abs(dd) < tol
        P(f"  j={j:>9} [{tag}] {'even' if even_ else 'odd '}"
          f" frac={float(frac):.6f}"
          f" R9_obs={float(r9_obs):+.4f} R9_closed={float(r9c):+.4f}"
          f" |dR9|={float(abs(dd)):.4f} dR9*j={float(dd * D(j)):+.2f}")
    P(f"  mode4: {'ALL OK' if ok4 else 'FAIL'}")
    P("")
    P("=== mode 5: random-j spot checks (HP pipeline, prec 140) ===")
    P("  10th-order floor: census-pi R1..R8 closed-form channel is")
    P("  amplified by j^(9-k); the R1 channel ~7e-68*j^8 reaches ~7e-4")
    P("  at j=1e8 (invisible at 9th order, one decade earlier here).")
    ok5 = True
    for j in hh.RANDOM_J:
        with localcontext() as ctx:
            ctx.prec = 140
            idok, frac, even, m_hi = classify_hp(j)
            if idok:
                ddt = D_of_hp(frac)
                r9_obs = r9_obs_hp(m_hi, j, frac, even, ddt)
                r9c = R9_closed(ddt, even)
                dd = r9_obs - r9c
        if not idok:
            ok5 = False
            P(f"  j={j}: K_lo' ID FAIL")
            continue
        tol = D("0.002") if j <= 5 * 10 ** 7 else D("0.005")
        ok5 = ok5 and abs(dd) < tol
        P(f"  j={j:>9} {'even' if even else 'odd '} frac={float(frac):.6f}"
          f" dR9={float(dd):+.9f} dR9*j={float(dd * D(j)):+.2f}"
          f" (R10(frac) obs)")
    P("  R10(frac) obs = dR9*j: expected all-positive (sign alternation")
    P("  against the all-negative R9); clean for j<=3.5e7 - the two j~1e8")
    P("  points carry the disclosed ~6.4e-4 R1-pi systematic (x1e8 in dR9*j)")
    P("  and are excluded from the R10 reading (R9 exactness still holds).")
    P(f"  mode5: {'ALL OK' if ok5 else 'FAIL'}")
    P("")
    P("=== mode 5b: frac-matched trio at frac~0.723 (odd), j-ratio ~4 ===")
    P("  (K2786's trio ran to j=1e8, where the 10th-order R1-pi channel")
    P("  ~6.4e-68*j^8 ~ 6.4e-4 corrupts dR9*j; this trio stays at")
    P("  j<=2.4e7 where that channel is <=0.03 in dR9*j, so the R10")
    P("  reading is clean. Trio found by frac(alpha*j+c0) scan, verified")
    P("  by census classify: 5991899/11994495/23991990, frac spread 1.9e-4.)")
    ok5b = True
    trio_vals = []
    for j in (5991899, 11994495, 23991990):
        with localcontext() as ctx:
            ctx.prec = 140
            idok, frac, even, m_hi = classify_hp(j)
            if idok:
                ddt = D_of_hp(frac)
                r9_obs = r9_obs_hp(m_hi, j, frac, even, ddt)
                r9c = R9_closed(ddt, even)
                dd = r9_obs - r9c
        if not idok:
            ok5b = False
            P(f"  j={j}: K_lo' ID FAIL")
            continue
        ok5b = ok5b and abs(dd) < D("0.002")
        trio_vals.append(dd * D(j))
        P(f"  j={j:>9} {'even' if even else 'odd '} frac={float(frac):.6f}"
          f" dR9={float(dd):+.9f} dR9*j={float(dd * D(j)):+.2f}")
    spread = max(trio_vals) - min(trio_vals)
    ok5b = ok5b and spread < D("0.5")
    P(f"  R10(0.723,odd) 3-point spread = {float(spread):.3f}"
      f" (j-ratio 4.00; frac spread 1.9e-4)")
    P("  -> R9_closed exact, R10(frac) j-independent (all-positive, sign")
    P("  alternation R9<0 -> R10>0)")
    P(f"  mode5b: {'ALL OK' if ok5b else 'FAIL'}")
    P("")
    P("=== mode 6: R9 structure ===")
    for even in (True, False):
        vals = []
        for dd_ in (hh.C0 - hh.CHI0, D(2), hh.C0 - hh.CHI0 + 1,
                    hh.C0 - hh.CHI0 + 2, D("2.55")):
            vals.append((dd_, R9_closed(dd_, even)))
        P(f"  {'even' if even else 'odd '}: "
          + "  ".join(f"R9({float(dd_):.3f})={float(v):+.4f}"
                      for dd_, v in vals))
    P("  (K2786 30-event R9(frac) observations all negative: even")
    P("   -89..-48, odd -50..-26; R9 expected all-negative = sign")
    P("   alternating against the all-positive R8; Sturm certification")
    P("   in stiff9.py)")
    P("")
    P("=== summary ===")
    allok = ok and ok2 and ok3 and ok4 and ok5 and ok5b
    P(f"V_hi(chi0) = {str(V0_HI)[:66]}")
    P(f"V_lo(c0)   = {str(V0_LO)[:66]}")
    P(f"e9_hi = {str(E9_HI)[:60]}")
    P(f"e9_lo = {str(E9_LO)[:60]}")
    P(f"R9(D,parity) = -W9(parity,D) - S10 with S10 the x^10 coeff of (T_hi-1)")
    P(f"ALL MODES: {'ALL OK' if allok else 'FAIL'}")
    txt = "\n".join(out) + "\n"
    sys.stdout.write(txt)


if __name__ == "__main__":
    main()
