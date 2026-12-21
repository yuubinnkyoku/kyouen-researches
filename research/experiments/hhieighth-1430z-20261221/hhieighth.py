#!/usr/bin/env python3
# hhieighth.py - eighth-order expansion: Q_hi(c), Q_lo(c), crossing j^-8
# coefficients e7_hi, e7_lo, and R7 (the j^-7 coefficient of m_hi*j).
# (K2784 next-task 1 / K2763 next-task 1 sup-ladder extension.)
#
# New results derived here (PROVED-level asymptotics; same uniformity frame
# as K2778..K2784):
#   T_hi(j,aj+c) = 1+G/j+...+P_hi(c)/j^7+Q_hi(c)/j^8+O(j^-9)
#   T_lo(j,aj+c) = 1+G/j+...+P_lo(c)/j^7+Q_lo(c)/j^8+O(j^-9)
#   crossing eps = -Gam/j+d/j^2+e/j^3+f/j^4+g/j^5+h/j^6+k7/j^7+O(j^-8);
#   the j^-8 coefficient comparison of T-1 at c*+eps gives
#     G'k7 + H'h + H''(df+e^2/2-Gam*g) + K'g + K''(de-Gam*f)
#       + K'''(Gam^2*e-Gam*d^2)/2 + L'f + L''(d^2-2*Gam*e)/2
#       + L'''*Gam^2*d/2 + L''''*Gam^4/24 + M'e - M''*Gam*d
#       - M'''*Gam^3/6 + N'd + N''*Gam^2/2 - P'*Gam + Q = 0
#     (G' = -C_step; the j^-7 equation's unknown slot moves from h to k7,
#      each product term shifts one epsilon-index up, and the new
#      fourth-derivative terms L''''*Gam^4/24, M'''*Gam^3/6, N''*Gam^2/2,
#      -P'*Gam and the constant-slot Q enter.)
#   e7_hi = [C*e6_hi + H''*(g_hi*e4_hi + d3_hi^2/2 - g_hi*e5_hi)
#            + Kc1*e5_hi + Kc2*(g_hi*d3_hi - g_hi*e4_hi)
#            + Kc3*g_hi^2*(d3_hi - g_hi)/2 + Lc1*e4_hi
#            + Lc2*(g_hi^2 - 2*g_hi*d3_hi)/2 + Lc3*g_hi^3/2
#            + Lc4*g_hi^4/24 + M_hi'(chi0)*d3_hi - M_hi''(chi0)*g_hi^2
#            - M_hi'''(chi0)*g_hi^3/6 + N_hi'(chi0)*g_hi
#            + N_hi''(chi0)*g_hi^2/2 - P_hi'(chi0)*g_hi + Q_hi(chi0)]/C
#     [target: K2784 Newton observation (e6est-e6)*j -> -8.011]
#   e7_lo = [Hlo1*e6_lo + Hlo2*(D2*e4_lo + d3_lo^2/2 - g*e5_lo)
#            + Klo1*e5_lo + Klo2*(D2*d3_lo - g*e4_lo)
#            + Klo3*(g^2*d3_lo - g*D2^2)/2 + Llo1*e4_lo
#            + Llo2*(D2^2 - 2*g*d3_lo)/2 + Llo3*g^2*D2/2
#            + Llo4*g^4/24 + Mlo1*d3_lo - Mlo2*g*D2 - Mlo3*g^3/6
#            + Nlo1*D2 + Nlo2*g^2/2 - Plo1*g + Q_lo(c0)]/C
#     [target: -17.325]
#   R7 = j^-7 coefficient of m_hi*j = -W7(parity,D) - S8:
#     S8 = -C*e7_lo + H'(chi0+D)*e6_lo
#        + H''*(D2*e4_lo + d3_lo^2/2 - g*e5_lo)
#        + K'(chi0+D)*e5_lo + K''(chi0+D)*(D2*d3_lo - g*e4_lo)
#        + K'''*(g^2*d3_lo - g*D2^2)/2 + L'(chi0+D)*e4_lo
#        + L''(chi0+D)*(D2^2-2*g*d3_lo)/2 + L'''(chi0+D)*g^2*D2/2
#        + L''''*g^4/24 + M'(chi0+D)*d3_lo - M''(chi0+D)*g*D2
#        - M'''(chi0+D)*g^3/6 + N'(chi0+D)*D2 + N''(chi0+D)*g^2/2
#        - P'(chi0+D)*g + Q_hi(chi0+D)
#   W7_even = 2t*w6 + w1*w5 + w2*w4 + w3^2/2 - (4/3)t^3*w4
#             - 2t^2*w1*w3 - t^2*w2^2 - t*w1^2*w2 - w1^4/24
#             + (4/15)t^5*w2 + (1/3)t^4*w1^2 - (2/315)t^8
#   W7_odd  = t*w6/2 + w1*w5/4 + w2*w4/4 + w3^2/8 - (1/12)t^3*w4
#             - (1/8)t^2*w1*w3 - (1/16)t^2*w2^2 - (1/16)t*w1^2*w2
#             - w1^4/384 + (1/240)t^5*w2 + (1/192)t^4*w1^2 - t^8/40320
#   w6 = 2t*(-x5 + 2*x0*x4 + 2*x1*x3 + x2^2 - 3*x0^2*x3 - 6*x0*x1*x2
#            - x1^3 + 4*x0^3*x2 + 6*x0^2*x1^2 - 5*x0^4*x1 + x0^6)
#   (x5 = e5_lo/a* enters the cos side at 8th order; the tau^8 cos terms
#    - (2/315)t^8 even / -t^8/40320 odd belong to R7 now.)
#   Targets (K2784 COMPUTED observations): (e6est-e6)*j -> -8.011 (hi) /
#   -17.325 (lo); 30-event dR6*j in [-21.21, -5.39] (R7 all-negative).
#
# Modes (60+-digit Decimal, deterministic):
#  (1) engine8 regression (x^0..x^7 polys identical to engine7) + K2784
#      published constants + e7 vs Newton observations
#  (2) Q_hi / Q_lo polynomial vs numerical Richardson
#  (3) Newton crossings: e7_hi / e7_lo closed forms
#  (4) 18 census events: R7_obs vs R7 closed
#  (5) random-j spot checks: same
#  (6) R7 structure values
from decimal import Decimal, getcontext
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hhisixth as hh
import hhiseventh as h7
from engine7 import build_T_hi as _b7h
from engine7 import build_T_lo as _b7l
from engine8 import build_T_hi, build_T_lo, pdiff_B, poly_deg_B

getcontext().prec = 72
D = Decimal
ZERO, ONE = D(0), D(1)

# --- engine8 polys (x^0..x^7 must equal engine7; x^8 is new) ------------------

_TH = build_T_hi()
_TL = build_T_lo()
G_HIP, H_HIP, K_HIP, L_HIP, M_HIP, N_HIP, P_HIP, Q_HIP = (
    _TH[1], _TH[2], _TH[3], _TH[4], _TH[5], _TH[6], _TH[7], _TH[8])
G_LOP, H_LOP, K_LOP, L_LOP, M_LOP, N_LOP, P_LOP, Q_LOP = (
    _TL[1], _TL[2], _TL[3], _TL[4], _TL[5], _TL[6], _TL[7], _TL[8])

_T7H = _b7h()
_T7L = _b7l()


def _norm(p):
    return {k: str(v) for k, v in p.items()}


REGRESS_OK = all(_norm(_T7H[i]) == _norm(_TH[i]) and _norm(_T7L[i]) == _norm(_TL[i])
                for i in range(8))

# --- new derivative constants (eighth order) ------------------------------------

MB3 = pdiff_B(h7.MB2)          # M''' in b-units
NB2 = pdiff_B(h7.NB1)          # N'' in b-units
PB1 = pdiff_B(h7.P_HIP)        # P' in b-units
MLO3 = pdiff_B(h7.MLO2)
NLO2 = pdiff_B(h7.NLO1)
PLO1 = pdiff_B(h7.P_LOP)
LLO4 = pdiff_B(h7.LLO3)
MC3_HI = -hh.peval(MB3, D(-1)) / hh.ALPHA ** 3
NC2_HI = hh.peval(NB2, D(-1)) / (hh.ALPHA * hh.ALPHA)
PC1_HI = -hh.peval(PB1, D(-1)) / hh.ALPHA
Q0_HI = hh.peval(Q_HIP, D(-1))
Q0_LO = hh.peval(Q_LOP, hh.B0)
MLO3_C0 = -hh.peval(MLO3, hh.B0) / hh.ALPHA ** 3
NLO2_C0 = hh.peval(NLO2, hh.B0) / (hh.ALPHA * hh.ALPHA)
PLO1_C0 = -hh.peval(PLO1, hh.B0) / hh.ALPHA
LLO4_C0 = hh.peval(LLO4, hh.B0) / hh.ALPHA ** 4

# --- crossing j^-8 coefficients ---------------------------------------------------

E7_HI = (hh.C_STEP * h7.E6_HI
         + hh.HPP * (hh.GAMMA_HI * hh.E4_HI + hh.D3_HI * hh.D3_HI / 2
                     - hh.GAMMA_HI * hh.E5_HI)
         + hh.KC1 * hh.E5_HI
         + hh.KC2 * (hh.GAMMA_HI * hh.D3_HI - hh.GAMMA_HI * hh.E4_HI)
         + hh.KC3 * hh.GAMMA_HI ** 2 * (hh.D3_HI - hh.GAMMA_HI) / 2
         + hh.LC1 * hh.E4_HI
         + hh.LC2 * (hh.GAMMA_HI ** 2 - 2 * hh.GAMMA_HI * hh.D3_HI) / 2
         + hh.LC3 * hh.GAMMA_HI ** 3 / 2
         + hh.LC4 * hh.GAMMA_HI ** 4 / 24
         + hh.MC1_HI * hh.D3_HI - h7.MC2_HI * hh.GAMMA_HI ** 2
         - MC3_HI * hh.GAMMA_HI ** 3 / 6
         + h7.NC1_HI * hh.GAMMA_HI + NC2_HI * hh.GAMMA_HI ** 2 / 2
         - PC1_HI * hh.GAMMA_HI + Q0_HI) / hh.C_STEP

E7_LO = (hh.HLO1_C0 * h7.E6_LO
         + hh.HLO2_C0 * (hh.D2 * hh.E4_LO + hh.D3_LO * hh.D3_LO / 2
                          - hh.GAMMA * hh.E5_LO)
         + hh.KLO1_C0 * hh.E5_LO
         + hh.KLO2_C0 * (hh.D2 * hh.D3_LO - hh.GAMMA * hh.E4_LO)
         + hh.KLO3_C0 * (hh.GAMMA ** 2 * hh.D3_LO - hh.GAMMA * hh.D2 ** 2) / 2
         + hh.LLO1_C0 * hh.E4_LO
         + hh.LLO2_C0 * (hh.D2 ** 2 - 2 * hh.GAMMA * hh.D3_LO) / 2
         + h7.LLO3_C0 * hh.GAMMA ** 2 * hh.D2 / 2
         + LLO4_C0 * hh.GAMMA ** 4 / 24
         + hh.MLO1_C0 * hh.D3_LO - h7.MLO2_C0 * hh.GAMMA * hh.D2
         - MLO3_C0 * hh.GAMMA ** 3 / 6
         + h7.NLO1_C0 * hh.D2 + NLO2_C0 * hh.GAMMA ** 2 / 2
         - PLO1_C0 * hh.GAMMA + Q0_LO) / hh.C_STEP


# --- R7 closed form ----------------------------------------------------------------


def W7_closed(ddt, even):
    AL = hh.ALPHA
    t = hh.TAU
    x0 = (hh.CHI0 + ddt - 1) / AL
    x1 = -hh.GAMMA / AL
    x2 = hh.D2 / AL
    x3 = hh.D3_LO / AL
    x4 = hh.E4_LO / AL
    x5 = hh.E5_LO / AL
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
    if even:
        return (2 * t * w6 + w1 * w5 + w2 * w4 + w3 * w3 / 2
                - D(4) * t ** 3 * w4 / 3 - 2 * t * t * w1 * w3
                - t * t * w2 * w2 - t * w1 * w1 * w2 - w1 ** 4 / 24
                + D(4) * t ** 5 * w2 / 15 + t ** 4 * w1 * w1 / 3
                - D(2) * t ** 8 / 315)
    return (t * w6 / 2 + w1 * w5 / 4 + w2 * w4 / 4 + w3 * w3 / 8
            - t ** 3 * w4 / 12 - t * t * w1 * w3 / 8
            - t * t * w2 * w2 / 16 - t * w1 * w1 * w2 / 16 - w1 ** 4 / 384
            + t ** 5 * w2 / 240 + t ** 4 * w1 * w1 / 192
            - t ** 8 / 40320)


def R7_closed(ddt, even):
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
    mc3p = -hh.peval(MB3, b_of) / AL ** 3              # M'''(chi0+D)
    np1 = -hh.peval(h7.NB1, b_of) / AL                 # N'(chi0+D)
    nc2p = hh.peval(NB2, b_of) / (AL * AL)             # N''(chi0+D)
    pc1p = -hh.peval(PB1, b_of) / AL                   # P'(chi0+D)
    qfull = hh.peval(Q_HIP, b_of)                      # Q_hi(chi0+D)
    s8 = (-hh.C_STEP * E7_LO + hp * h7.E6_LO
          + hh.HPP * (hh.D2 * hh.E4_LO + hh.D3_LO * hh.D3_LO / 2
                      - g * hh.E5_LO)
          + kp * hh.E5_LO + kpp * (hh.D2 * hh.D3_LO - g * hh.E4_LO)
          + hh.KC3 * (g * g * hh.D3_LO - g * hh.D2 ** 2) / 2
          + lp * hh.E4_LO + lpp * (hh.D2 ** 2 - 2 * g * hh.D3_LO) / 2
          + l3p * g * g * hh.D2 / 2 + hh.LC4 * g ** 4 / 24
          + mp * hh.D3_LO - m2p * g * hh.D2 - mc3p * g ** 3 / 6
          + np1 * hh.D2 + nc2p * g * g / 2 - pc1p * g + qfull)
    return -W7_closed(ddt, even) - s8


# --- K2784 published constants (60 digits) for regression ----------------------

K2784_CONSTS = {
    "P_hi(chi0)": (h7.P0_HI, D("0.5253225122635479592382179634188513231214837033883062268283779477")),
    "P_lo(c0)": (h7.P0_LO, D("2.3971800567928914733610125475005711935121840256285252704631011151")),
    "M_hi''(chi0)": (h7.MC2_HI, D("-0.033454263633944600881247909757497024062013683129295999592937414")),
    "N_hi'(chi0)": (h7.NC1_HI, D("-0.335369342277039816471455614431790445446854014983294120339174092")),
    "L_lo3(c0)": (h7.LLO3_C0, D("0.1162160529369840146808747818758222234037435662277014645622810380")),
    "M_lo2(c0)": (h7.MLO2_C0, D("-0.338264694288013684648375029870003247167453611151567206640290674")),
    "N_lo'(c0)": (h7.NLO1_C0, D("-0.399567145867340657496624768202177438724794326886878761327614851")),
    "e6_hi": (h7.E6_HI, D("4.948274891920456549382067705188372461000347323130490785852543")),
    "e6_lo": (h7.E6_LO, D("9.472127500279982554967859060418285814060094692605124242576788")),
}


def main():
    out = []
    P = out.append
    P(f"tau  = {str(hh.TAU)[:60]}")
    P(f"engine8 regression x^0..x^7 == engine7: {REGRESS_OK}")
    P(f"engine degrees B: T_hi G..Q = "
      f"{poly_deg_B(G_HIP)}/{poly_deg_B(H_HIP)}/{poly_deg_B(K_HIP)}/"
      f"{poly_deg_B(L_HIP)}/{poly_deg_B(M_HIP)}/{poly_deg_B(N_HIP)}/"
      f"{poly_deg_B(P_HIP)}/{poly_deg_B(Q_HIP)}  T_lo = "
      f"{poly_deg_B(G_LOP)}/{poly_deg_B(H_LOP)}/{poly_deg_B(K_LOP)}/"
      f"{poly_deg_B(L_LOP)}/{poly_deg_B(M_LOP)}/{poly_deg_B(N_LOP)}/"
      f"{poly_deg_B(P_LOP)}/{poly_deg_B(Q_LOP)} (expect 1..8)")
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

    for name, (fresh, pub) in K2784_CONSTS.items():
        chk(f"K2784 const {name}", fresh, pub, tol=D(10) ** -51)
    P(f"  Q_hi(chi0)  = {str(Q0_HI)[:66]}")
    P(f"  Q_lo(c0)    = {str(Q0_LO)[:66]}")
    P(f"  M_hi'''(chi0)= {str(MC3_HI)[:66]}")
    P(f"  N_hi''(chi0)= {str(NC2_HI)[:66]}")
    P(f"  P_hi'(chi0) = {str(PC1_HI)[:66]}")
    P(f"  M_lo3(c0)   = {str(MLO3_C0)[:66]}")
    P(f"  N_lo2(c0)   = {str(NLO2_C0)[:66]}")
    P(f"  P_lo'(c0)   = {str(PLO1_C0)[:66]}")
    P(f"  L_lo4(c0)   = {str(LLO4_C0)[:66]}")
    P(f"  e7_hi = {str(E7_HI)[:62]}")
    P(f"    (K2784 Newton observation (e6est-e6)*j: -8.011)")
    P(f"  e7_lo = {str(E7_LO)[:62]}")
    P(f"    (K2784 Newton observation (e6est-e6)*j: -17.325)")
    ok = ok and abs(E7_HI - D("-8.011")) < D("0.05")
    ok = ok and abs(E7_LO - D("-17.325")) < D("0.05")
    P(f"  mode1: {'ALL OK' if ok else 'FAIL'}")
    P("")
    P("=== mode 2: Q_hi / Q_lo vs numerical Richardson ===")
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
        es = []
        for j in js:
            T, _ = hh.tHiX(j, hh.ALPHA * j + c)
            es.append(D(j) ** 8 * (T - 1 - g / D(j) - h / D(j) ** 2
                                   - k / D(j) ** 3 - l / D(j) ** 4
                                   - m / D(j) ** 5 - n_ / D(j) ** 6
                                   - p_ / D(j) ** 7))
        q_num = (D(js[1]) * es[1] - D(js[0]) * es[0]) / (D(js[1]) - D(js[0]))
        d = abs(q_num - q_)
        ok2 = ok2 and d < D(10) ** -7
        P(f"  T_hi c=chi0{c_off:+d}: Q poly={str(q_)[:36]} num={str(q_num)[:36]}"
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
        es = []
        for j in js:
            T, _ = hh.tLoX(j, hh.ALPHA * j + c)
            es.append(D(j) ** 8 * (T - 1 - g / D(j) - h / D(j) ** 2
                                   - kp / D(j) ** 3 - lp / D(j) ** 4
                                   - mp / D(j) ** 5 - n_ / D(j) ** 6
                                   - p_ / D(j) ** 7))
        q_num = (D(js[1]) * es[1] - D(js[0]) * es[0]) / (D(js[1]) - D(js[0]))
        d = abs(q_num - q_)
        ok2 = ok2 and d < D(10) ** -7
        P(f"  T_lo c=c0{c_off:+d}: Q poly={str(q_)[:36]} num={str(q_num)[:36]}"
          f" |d|={d:.2E}")
    P(f"  mode2: {'ALL OK' if ok2 else 'FAIL'}")
    P("")
    P("=== mode 3: Newton crossings, eighth order ===")
    ok3 = True
    P("  T_hi crossing x_hi (e7_hi closed form):")
    for j in (10 ** 5, 10 ** 6, 10 ** 7, 10 ** 8):
        xh = hh.newton_xhi(j)
        T, e = hh.tHiX(j, xh)
        assert abs(T - 1) < D(10) ** -40
        e7_est = (xh - hh.ALPHA * j - hh.CHI0 + hh.GAMMA_HI / D(j)
                  - hh.GAMMA_HI / D(j) ** 2 - hh.D3_HI / D(j) ** 3
                  - hh.E4_HI / D(j) ** 4 - hh.E5_HI / D(j) ** 5
                  - h7.E6_HI / D(j) ** 6) * D(j) ** 7
        dd = (e7_est - E7_HI) * D(j)
        if j >= 10 ** 6:
            ok3 = ok3 and abs(e7_est - E7_HI) < D("0.05")
        P(f"    j={j:>9}: e7_est={float(e7_est):+.6f} e7_closed={float(E7_HI):+.6f}"
          f" (e7est-e7)*j={float(dd):+.3f}")
    P("  T_lo crossing x* (e7_lo closed form):")
    for j in (10 ** 5, 10 ** 6, 10 ** 7, 10 ** 8):
        xs = hh.newton_xstar(j)
        T, e = hh.tLoX(j, xs)
        assert abs(T - 1) < D(10) ** -40
        e7_est = (xs - hh.ALPHA * j - hh.C0 + hh.GAMMA / D(j) - hh.D2 / D(j) ** 2
                  - hh.D3_LO / D(j) ** 3 - hh.E4_LO / D(j) ** 4
                  - hh.E5_LO / D(j) ** 5 - h7.E6_LO / D(j) ** 6) * D(j) ** 7
        dd = (e7_est - E7_LO) * D(j)
        if j >= 10 ** 6:
            ok3 = ok3 and abs(e7_est - E7_LO) < D("0.05")
        P(f"    j={j:>9}: e7_est={float(e7_est):+.6f} e7_closed={float(E7_LO):+.6f}"
          f" (e7est-e7)*j={float(dd):+.3f}")
    P(f"  mode3: {'ALL OK' if ok3 else 'FAIL'}")
    P("")
    P("=== mode 4: 18 census events, R7 closed form ===")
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
        r7c = R7_closed(ddt, r["even"])
        r7_obs = (mj - hh.C_STEP * ddt - rc / D(j)
                  - r2c / D(j) ** 2 - r3c / D(j) ** 3
                  - r4c / D(j) ** 4 - r5c / D(j) ** 5
                  - r6c / D(j) ** 6) * D(j) ** 7
        dd = r7_obs - r7c
        ok4 = ok4 and abs(dd) < D("0.30")
        P(f"  j={j:>9} {'even' if r['even'] else 'odd '} frac={float(frac):.6f}"
          f" R7_obs={float(r7_obs):+.4f} R7_closed={float(r7c):+.4f}"
          f" |dR7|={float(abs(dd)):.4f} dR7*j={float(dd * D(j)):+.2f}")
    P(f"  mode4: {'ALL OK' if ok4 else 'FAIL'}")
    P("")
    P("=== mode 5: random-j spot checks ===")
    ok5 = True
    for j in hh.RANDOM_J:
        r = hh.classify(j)
        if not r["id_ok"]:
            ok5 = False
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
        r7c = R7_closed(ddt, r["even"])
        r7_obs = (mj - hh.C_STEP * ddt - rc / D(j)
                  - r2c / D(j) ** 2 - r3c / D(j) ** 3
                  - r4c / D(j) ** 4 - r5c / D(j) ** 5
                  - r6c / D(j) ** 6) * D(j) ** 7
        dd = r7_obs - r7c
        ok5 = ok5 and abs(dd) < D("0.30")
        P(f"  j={j:>9} {'even' if r['even'] else 'odd '} frac={float(frac):.6f}"
          f" R7_obs={float(r7_obs):+.4f} R7_closed={float(r7c):+.4f}"
          f" |dR7|={float(abs(dd)):.4f} dR7*j={float(dd * D(j)):+.2f}")
    P(f"  mode5: {'ALL OK' if ok5 else 'FAIL'}")
    P("")
    P("=== mode 6: R7 structure ===")
    for even in (True, False):
        vals = []
        for dd_ in (hh.C0 - hh.CHI0, D(2), hh.C0 - hh.CHI0 + 1,
                    hh.C0 - hh.CHI0 + 2, D("2.55")):
            vals.append((dd_, R7_closed(dd_, even)))
        P(f"  {'even' if even else 'odd '}: "
          + "  ".join(f"R7({float(dd_):.3f})={float(v):+.4f}"
                      for dd_, v in vals))
    P("  (K2784 30-event dR6*j estimate window [-21.21, -5.39];")
    P("   R7 expected all-negative)")
    P("")
    P("=== summary ===")
    allok = ok and ok2 and ok3 and ok4 and ok5
    P(f"Q_hi(chi0) = {str(Q0_HI)[:66]}")
    P(f"Q_lo(c0)   = {str(Q0_LO)[:66]}")
    P(f"e7_hi = {str(E7_HI)[:60]}")
    P(f"e7_lo = {str(E7_LO)[:60]}")
    P(f"R7(D,parity) = -W7(parity,D) - S8 with S8 the x^8 coeff of (T_hi-1)")
    P(f"ALL MODES: {'ALL OK' if allok else 'FAIL'}")
    txt = "\n".join(out) + "\n"
    sys.stdout.write(txt)


if __name__ == "__main__":
    main()
