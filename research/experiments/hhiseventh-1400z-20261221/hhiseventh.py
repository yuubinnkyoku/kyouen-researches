#!/usr/bin/env python3
# hhiseventh.py - seventh-order expansion: P_hi(c), P_lo(c), crossing j^-7
# coefficients e6_hi, e6_lo, and R6 (the j^-6 coefficient of m_hi*j).
# (K2782 next-task 2 / K2783 next-task 2.)
#
# New results derived here (PROVED-level asymptotics; same uniformity frame
# as K2778/K2779/K2780/K2781/K2782):
#   T_hi(j,aj+c) = 1+G/j+H/j^2+K/j^3+L/j^4+M/j^5+N/j^6+P_hi(c)/j^7+O(j^-8)
#   T_lo(j,aj+c) = 1+G/j+H/j^2+K/j^3+L/j^4+M/j^5+N/j^6+P_lo(c)/j^7+O(j^-8)
#   crossing eps = -Gam/j+d/j^2+e/j^3+f/j^4+g/j^5+h/j^6+O(j^-7);
#   the j^-7 coefficient comparison of F = (T-1)*j at c*+eps gives
#     G'h + H'g + H''(d*e - Gam*f) + K'f + K''(d^2-2*Gam*e)/2
#         + K'''*Gam^2*d/2 + L'e - L''*Gam*d - L'''*Gam^3/6
#         + M'd + M''*Gam^2/2 - N'*Gam + P* = 0        (G' = -C_step)
#     h = [H'g + H''(d*e-Gam*f) + K'f + K''(d^2-2*Gam*e)/2 + K'''*Gam^2*d/2
#          + L'e - L''*Gam*d - L'''*Gam^3/6 + M'd + M''*Gam^2/2 - N'*Gam
#          + P*]/C_step
#   e6_hi = [C*e5_hi + H''*(g_hi*d3_hi - g_hi*e4_hi) + Kc1*e4_hi
#            + Kc2*(g_hi^2-2*g_hi*d3_hi)/2 + Kc3*g_hi^3/2 + Lc1*d3_hi
#            - Lc2*g_hi^2 - Lc3*g_hi^3/6 + M_hi'(chi0)*g_hi
#            + M_hi''(chi0)*g_hi^2/2 - N_hi'(chi0)*g_hi + P_hi(chi0)]/C
#     [target: K2782 Newton observation (e5est-e5)*j -> +4.948]
#   e6_lo = [Hlo1*e5_lo + Hlo2*(D2*d3_lo - g*e4_lo) + Klo1*e4_lo
#            + Klo2*(D2^2-2*g*d3_lo)/2 + Klo3*g^2*D2/2 + Llo1*d3_lo
#            - Llo2*g*D2 - Llo3*g^3/6 + Mlo1*D2 + Mlo2*g^2/2 - Nlo1*g
#            + P_lo(c0)]/C          [target: +9.472]
#   R6 = j^-6 coefficient of m_hi*j = x^7 coeff of (cos-side) - S7:
#     S7 = -C*e6_lo + H'(chi0+D)*e5_lo + H''*(D2*d3_lo - g*e4_lo)
#        + K'(chi0+D)*e4_lo + K''(chi0+D)*(D2^2-2*g*d3_lo)/2
#        + K'''*g^2*D2/2 + L'(chi0+D)*d3_lo - L''(chi0+D)*g*D2
#        - L'''(chi0+D)*g^3/6 + M'(chi0+D)*D2 + M''(chi0+D)*g^2/2
#        - N'(chi0+D)*g + P_hi(chi0+D)
#     R6(D,parity) = -W(parity,D) - S7
#       W_even = 2*t*w5 + w1*w4 + w2*w3 - (4/3)t^3*w3 - 2*t^2*w1*w2
#                - (1/3)t*w1^3 + (4/15)t^5*w1
#       W_odd  = t*w5/2 + w1*w4/4 + w2*w3/4 - (1/12)t^3*w3
#                - (1/8)t^2*w1*w2 - (1/48)t*w1^3 + (1/240)t^5*w1
#       w5 = 2*t*(-x4 + 2*x0*x3 + 2*x1*x2 - 3*x0^2*x2 - 3*x0*x1^2
#                 + 4*x0^3*x1 - x0^5)
#       (w1..w4 as in K2782; x0=(chi0+D-1)/a*, x1=-g/a*, x2=D2/a*,
#        x3=d3_lo/a*, x4=e4_lo/a*; the tau^8 cos terms belong to R7.)
#   Targets (K2782/K2783 COMPUTED observations): dR5*j -> R6:
#     +5.43 even / +2.80 odd at D=1.697; 30-event R6 in [+2.804, +10.430].
#
# Modes (60+-digit Decimal, deterministic):
#  (1) engine7 regression (x^0..x^6 polys identical to engine6) + K2782
#      published constants + e6 vs Newton observations
#  (2) P_hi / P_lo polynomial vs numerical Richardson
#  (3) Newton crossings: e6_hi / e6_lo closed forms
#  (4) 18 census events: R6_obs vs R6 closed
#  (5) random-j spot checks: same
#  (6) R6 structure values
from decimal import Decimal, getcontext
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hhisixth as hh
import engine6
from engine7 import build_T_hi, build_T_lo, pdiff_B, poly_deg_B

getcontext().prec = 72
D = Decimal
ZERO, ONE = D(0), D(1)

# --- engine7 polys (x^0..x^6 must equal engine6; x^7 is new) ------------------

_TH = build_T_hi()
_TL = build_T_lo()
G_HIP, H_HIP, K_HIP, L_HIP, M_HIP, N_HIP, P_HIP = (
    _TH[1], _TH[2], _TH[3], _TH[4], _TH[5], _TH[6], _TH[7])
G_LOP, H_LOP, K_LOP, L_LOP, M_LOP, N_LOP, P_LOP = (
    _TL[1], _TL[2], _TL[3], _TL[4], _TL[5], _TL[6], _TL[7])

_T6H = engine6.build_T_hi()
_T6L = engine6.build_T_lo()


def _norm(p):
    return {k: str(v) for k, v in p.items()}


REGRESS_OK = all(_norm(_T6H[i]) == _norm(_TH[i]) and _norm(_T6L[i]) == _norm(_TL[i])
                for i in range(7))

# --- new derivative constants (seventh order) ----------------------------------

MB2 = pdiff_B(hh.MB1)          # M'' in b-units
NB1 = pdiff_B(hh.N_HIP)        # N' in b-units
MC2_HI = hh.peval(MB2, D(-1)) / (hh.ALPHA * hh.ALPHA)
NC1_HI = -hh.peval(NB1, D(-1)) / hh.ALPHA
P0_HI = hh.peval(P_HIP, D(-1))
P0_LO = hh.peval(P_LOP, hh.B0)
LLO3 = pdiff_B(hh.LLO2)
LLO3_C0 = -hh.peval(LLO3, hh.B0) / hh.ALPHA ** 3
MLO2 = pdiff_B(hh.MLO1)
MLO2_C0 = hh.peval(MLO2, hh.B0) / (hh.ALPHA * hh.ALPHA)
NLO1 = pdiff_B(hh.N_LOP)
NLO1_C0 = -hh.peval(NLO1, hh.B0) / hh.ALPHA

# --- crossing j^-7 coefficients ------------------------------------------------

E6_HI = (hh.C_STEP * hh.E5_HI
         + hh.HPP * (hh.GAMMA_HI * hh.D3_HI - hh.GAMMA_HI * hh.E4_HI)
         + hh.KC1 * hh.E4_HI
         + hh.KC2 * (hh.GAMMA_HI ** 2 - 2 * hh.GAMMA_HI * hh.D3_HI) / 2
         + hh.KC3 * hh.GAMMA_HI ** 3 / 2
         + hh.LC1 * hh.D3_HI - hh.LC2 * hh.GAMMA_HI ** 2
         - hh.LC3 * hh.GAMMA_HI ** 3 / 6
         + hh.MC1_HI * hh.GAMMA_HI + MC2_HI * hh.GAMMA_HI ** 2 / 2
         - NC1_HI * hh.GAMMA_HI + P0_HI) / hh.C_STEP

E6_LO = (hh.HLO1_C0 * hh.E5_LO
         + hh.HLO2_C0 * (hh.D2 * hh.D3_LO - hh.GAMMA * hh.E4_LO)
         + hh.KLO1_C0 * hh.E4_LO
         + hh.KLO2_C0 * (hh.D2 ** 2 - 2 * hh.GAMMA * hh.D3_LO) / 2
         + hh.KLO3_C0 * hh.GAMMA ** 2 * hh.D2 / 2
         + hh.LLO1_C0 * hh.D3_LO - hh.LLO2_C0 * hh.GAMMA * hh.D2
         - LLO3_C0 * hh.GAMMA ** 3 / 6
         + hh.MLO1_C0 * hh.D2 + MLO2_C0 * hh.GAMMA ** 2 / 2
         - NLO1_C0 * hh.GAMMA + P0_LO) / hh.C_STEP


# --- R6 closed form --------------------------------------------------------------


def W_closed(ddt, even):
    AL = hh.ALPHA
    t = hh.TAU
    x0 = (hh.CHI0 + ddt - 1) / AL
    x1 = -hh.GAMMA / AL
    x2 = hh.D2 / AL
    x3 = hh.D3_LO / AL
    x4 = hh.E4_LO / AL
    w1 = -2 * t * x0
    w2 = 2 * t * (x0 * x0 - x1)
    w3 = 2 * t * (2 * x0 * x1 - x0 ** 3 - x2)
    w4 = 2 * t * (-x3 + 2 * x0 * x2 + x1 * x1 - 3 * x0 * x0 * x1 + x0 ** 4)
    w5 = 2 * t * (-x4 + 2 * x0 * x3 + 2 * x1 * x2 - 3 * x0 * x0 * x2
                  - 3 * x0 * x1 * x1 + 4 * x0 ** 3 * x1 - x0 ** 5)
    if even:
        return (2 * t * w5 + w1 * w4 + w2 * w3
                - D(4) * t ** 3 * w3 / 3 - 2 * t * t * w1 * w2
                - t * w1 ** 3 / 3 + D(4) * t ** 5 * w1 / 15)
    return (t * w5 / 2 + w1 * w4 / 4 + w2 * w3 / 4
            - t ** 3 * w3 / 12 - t * t * w1 * w2 / 8
            - t * w1 ** 3 / 48 + t ** 5 * w1 / 240)


def R6_closed(ddt, even):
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
    m2p = hh.peval(MB2, b_of) / (AL * AL)              # M''(chi0+D)
    np1 = -hh.peval(NB1, b_of) / AL                    # N'(chi0+D)
    pfull = hh.peval(P_HIP, b_of)                      # P_hi(chi0+D)
    s7 = (-hh.C_STEP * E6_LO + hp * hh.E5_LO
          + hh.HPP * (hh.D2 * hh.D3_LO - g * hh.E4_LO)
          + kp * hh.E4_LO + kpp * (hh.D2 ** 2 - 2 * g * hh.D3_LO) / 2
          + hh.KC3 * g * g * hh.D2 / 2
          + lp * hh.D3_LO - lpp * g * hh.D2 - l3p * g ** 3 / 6
          + mp * hh.D2 + m2p * g * g / 2 - np1 * g + pfull)
    return -W_closed(ddt, even) - s7


# --- K2782 published constants (60 digits) for regression ----------------------

K2782_CONSTS = {
    "N_hi(chi0)": (hh.N0_HI, D("-0.444227949377084188893585792012006855943213794752697895418115165")),
    "N_lo(c0)": (hh.N0_LO, D("-1.415009595767355453252988594576376585863522199616030309834948519")),
    "M_hi'(chi0)": (hh.MC1_HI, D("0.1732359544387871316085648939944978818352913581893278251087100462")),
    "K_lo3(c0)": (hh.KLO3_C0, D("-0.026518017260569817542076255695351972903303496522119391654845125")),
    "L_lo2(c0)": (hh.LLO2_C0, D("0.2150951088062635426165523826670752951103794206240799941322293937")),
    "M_lo'(c0)": (hh.MLO1_C0, D("0.0366824331153151109611931317613396862424322231139971371617796694")),
    "e5_hi": (hh.E5_HI, D("-3.16173487970241534058225651568642060701514029786291943080822")),
    "e5_lo": (hh.E5_LO, D("-5.33786813822061014871079799263873245415174504251404361598728")),
}


def main():
    out = []
    P = out.append
    P(f"tau  = {str(hh.TAU)[:60]}")
    P(f"engine7 regression x^0..x^6 == engine6: {REGRESS_OK}")
    P(f"engine degrees B: T_hi G/H/K/L/M/N/P = "
      f"{poly_deg_B(G_HIP)}/{poly_deg_B(H_HIP)}/{poly_deg_B(K_HIP)}/"
      f"{poly_deg_B(L_HIP)}/{poly_deg_B(M_HIP)}/{poly_deg_B(N_HIP)}/"
      f"{poly_deg_B(P_HIP)}  T_lo = {poly_deg_B(G_LOP)}/{poly_deg_B(H_LOP)}/"
      f"{poly_deg_B(K_LOP)}/{poly_deg_B(L_LOP)}/{poly_deg_B(M_LOP)}/"
      f"{poly_deg_B(N_LOP)}/{poly_deg_B(P_LOP)} (expect 1/2/3/4/5/6/7)")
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

    for name, (fresh, pub) in K2782_CONSTS.items():
        chk(f"K2782 const {name}", fresh, pub, tol=D(10) ** -51)
    P(f"  P_hi(chi0)  = {str(P0_HI)[:66]}")
    P(f"  P_lo(c0)    = {str(P0_LO)[:66]}")
    P(f"  M_hi''(chi0)= {str(MC2_HI)[:66]}")
    P(f"  N_hi'(chi0) = {str(NC1_HI)[:66]}")
    P(f"  L_lo3(c0)   = {str(LLO3_C0)[:66]}")
    P(f"  M_lo2(c0)   = {str(MLO2_C0)[:66]}")
    P(f"  N_lo'(c0)   = {str(NLO1_C0)[:66]}")
    P(f"  e6_hi = {str(E6_HI)[:62]}")
    P(f"    (K2782 Newton observation (e5est-e5)*j: +4.948)")
    P(f"  e6_lo = {str(E6_LO)[:62]}")
    P(f"    (K2782 Newton observation (e5est-e5)*j: +9.472)")
    ok = ok and abs(E6_HI - D("4.948")) < D("0.05")
    ok = ok and abs(E6_LO - D("9.472")) < D("0.05")
    P(f"  mode1: {'ALL OK' if ok else 'FAIL'}")
    P("")
    P("=== mode 2: P_hi / P_lo vs numerical Richardson ===")
    ok2 = True
    js = (10 ** 5, 10 ** 6)
    for c_off in (-2, -1, 0, 1, 2):
        c = hh.CHI0 + c_off
        bw = hh.bw_of_c(c)
        g, h = hh.GHI(bw), hh.HHI(bw)
        k, l, m = hh.peval(K_HIP, bw), hh.peval(L_HIP, bw), hh.peval(M_HIP, bw)
        n_ = hh.peval(N_HIP, bw)
        p_ = hh.peval(P_HIP, bw)
        es = []
        for j in js:
            T, _ = hh.tHiX(j, hh.ALPHA * j + c)
            es.append(D(j) ** 7 * (T - 1 - g / D(j) - h / D(j) ** 2
                                   - k / D(j) ** 3 - l / D(j) ** 4
                                   - m / D(j) ** 5 - n_ / D(j) ** 6))
        p_num = (D(js[1]) * es[1] - D(js[0]) * es[0]) / (D(js[1]) - D(js[0]))
        d = abs(p_num - p_)
        ok2 = ok2 and d < D(10) ** -7
        P(f"  T_hi c=chi0{c_off:+d}: P poly={str(p_)[:36]} num={str(p_num)[:36]}"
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
        es = []
        for j in js:
            T, _ = hh.tLoX(j, hh.ALPHA * j + c)
            es.append(D(j) ** 7 * (T - 1 - g / D(j) - h / D(j) ** 2
                                   - kp / D(j) ** 3 - lp / D(j) ** 4
                                   - mp / D(j) ** 5 - n_ / D(j) ** 6))
        p_num = (D(js[1]) * es[1] - D(js[0]) * es[0]) / (D(js[1]) - D(js[0]))
        d = abs(p_num - p_)
        ok2 = ok2 and d < D(10) ** -7
        P(f"  T_lo c=c0{c_off:+d}: P poly={str(p_)[:36]} num={str(p_num)[:36]}"
          f" |d|={d:.2E}")
    P(f"  mode2: {'ALL OK' if ok2 else 'FAIL'}")
    P("")
    P("=== mode 3: Newton crossings, seventh order ===")
    ok3 = True
    P("  T_hi crossing x_hi (e6_hi closed form):")
    for j in (10 ** 5, 10 ** 6, 10 ** 7, 10 ** 8):
        xh = hh.newton_xhi(j)
        T, e = hh.tHiX(j, xh)
        assert abs(T - 1) < D(10) ** -40
        e6_est = (xh - hh.ALPHA * j - hh.CHI0 + hh.GAMMA_HI / D(j)
                  - hh.GAMMA_HI / D(j) ** 2 - hh.D3_HI / D(j) ** 3
                  - hh.E4_HI / D(j) ** 4 - hh.E5_HI / D(j) ** 5) * D(j) ** 6
        dd = (e6_est - E6_HI) * D(j)
        if j >= 10 ** 6:
            ok3 = ok3 and abs(e6_est - E6_HI) < D("0.01")
        P(f"    j={j:>9}: e6_est={float(e6_est):+.6f} e6_closed={float(E6_HI):+.6f}"
          f" (e6est-e6)*j={float(dd):+.3f}")
    P("  T_lo crossing x* (e6_lo closed form):")
    for j in (10 ** 5, 10 ** 6, 10 ** 7, 10 ** 8):
        xs = hh.newton_xstar(j)
        T, e = hh.tLoX(j, xs)
        assert abs(T - 1) < D(10) ** -40
        e6_est = (xs - hh.ALPHA * j - hh.C0 + hh.GAMMA / D(j) - hh.D2 / D(j) ** 2
                  - hh.D3_LO / D(j) ** 3 - hh.E4_LO / D(j) ** 4
                  - hh.E5_LO / D(j) ** 5) * D(j) ** 6
        dd = (e6_est - E6_LO) * D(j)
        if j >= 10 ** 6:
            ok3 = ok3 and abs(e6_est - E6_LO) < D("0.01")
        P(f"    j={j:>9}: e6_est={float(e6_est):+.6f} e6_closed={float(E6_LO):+.6f}"
          f" (e6est-e6)*j={float(dd):+.3f}")
    P(f"  mode3: {'ALL OK' if ok3 else 'FAIL'}")
    P("")
    P("=== mode 4: 18 census events, R6 closed form ===")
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
        r6c = R6_closed(ddt, r["even"])
        r6_obs = (mj - hh.C_STEP * ddt - rc / D(j)
                  - r2c / D(j) ** 2 - r3c / D(j) ** 3
                  - r4c / D(j) ** 4 - r5c / D(j) ** 5) * D(j) ** 6
        dd = r6_obs - r6c
        ok4 = ok4 and abs(dd) < D("0.30")
        P(f"  j={j:>9} {'even' if r['even'] else 'odd '} frac={float(frac):.6f}"
          f" R6_obs={float(r6_obs):+.4f} R6_closed={float(r6c):+.4f}"
          f" |dR6|={float(abs(dd)):.4f} dR6*j={float(dd * D(j)):+.2f}")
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
        r6c = R6_closed(ddt, r["even"])
        r6_obs = (mj - hh.C_STEP * ddt - rc / D(j)
                  - r2c / D(j) ** 2 - r3c / D(j) ** 3
                  - r4c / D(j) ** 4 - r5c / D(j) ** 5) * D(j) ** 6
        dd = r6_obs - r6c
        ok5 = ok5 and abs(dd) < D("0.30")
        P(f"  j={j:>9} {'even' if r['even'] else 'odd '} frac={float(frac):.6f}"
          f" R6_obs={float(r6_obs):+.4f} R6_closed={float(r6c):+.4f}"
          f" |dR6|={float(abs(dd)):.4f} dR6*j={float(dd * D(j)):+.2f}")
    P(f"  mode5: {'ALL OK' if ok5 else 'FAIL'}")
    P("")
    P("=== mode 6: R6 structure ===")
    for even in (True, False):
        vals = []
        for dd_ in (hh.C0 - hh.CHI0, D(2), hh.C0 - hh.CHI0 + 1,
                    hh.C0 - hh.CHI0 + 2, D("2.55")):
            vals.append((dd_, R6_closed(dd_, even)))
        P(f"  {'even' if even else 'odd '}: "
          + "  ".join(f"R6({float(dd_):.3f})={float(v):+.4f}"
                      for dd_, v in vals))
    P("  (K2782 dR5*j targets at D=1.697: +5.43 even / +2.80 odd;")
    P("   K2783 30-event R6 estimate window [+2.804, +10.430])")
    P("")
    P("=== summary ===")
    allok = ok and ok2 and ok3 and ok4 and ok5
    P(f"P_hi(chi0) = {str(P0_HI)[:66]}")
    P(f"P_lo(c0)   = {str(P0_LO)[:66]}")
    P(f"e6_hi = {str(E6_HI)[:60]}")
    P(f"e6_lo = {str(E6_LO)[:60]}")
    P(f"R6(D,parity) = -W(parity,D) - S7 with S7 the x^7 coeff of (T_hi-1)*j")
    P(f"ALL MODES: {'ALL OK' if allok else 'FAIL'}")
    txt = "\n".join(out) + "\n"
    sys.stdout.write(txt)


if __name__ == "__main__":
    main()
