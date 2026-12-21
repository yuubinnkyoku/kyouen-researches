#!/usr/bin/env python3
# hhififth.py - fifth-order expansion: M_hi(c), M_lo(c), crossing j^-5
# coefficients e4_hi, e4_lo, and R4 (the j^-4 coefficient of m_hi*j).
# (K2780 next-task 1.)
#
# New results derived here (PROVED-level asymptotics; same uniformity frame
# as K2778/K2779/K2780):
#   T_hi(j,aj+c) = 1+G/j+H/j^2+K/j^3+L/j^4+M_hi(c)/j^5+O(j^-6)  [engine5]
#   T_lo(j,aj+c) = 1+G/j+H/j^2+K/j^3+L/j^4+M_lo(c)/j^5+O(j^-6)
#   crossing x = aj+c* - G/j + d/j^2 + e/j^3 + f/j^4 + O(j^-5):
#     j^-5 coeff: G'f + H'e - H''*G*d + K'*d + K''*G^2/2 - L'*G + M* = 0
#     f = (H'e - H''*G*d + K'*d + K''*G^2/2 - L'*G + M*)/C_step  (G'=-C_step)
#   e4_hi = (C*d3_hi - H''*g_hi^2 + Kc1*g_hi + Kc2*g_hi^2/2
#            - Lc1*g_hi + M_hi(chi0))/C_step      [target: Newton obs +2.117]
#   e4_lo = (Hlo1*d3_lo - Hlo2*g*D2 + Klo1*D2 + Klo2*g^2/2
#            - Llo1*g + M_lo(c0))/C_step          [target: Newton obs +3.130]
#   R4 = j^-4 coefficient of m_hi*j:
#     S5 = -C*e4_lo + H'(chi0+D)*d3_lo - H''*g*D2 + K'(chi0+D)*D2
#          + K''(chi0+D)*g^2/2 - L'(chi0+D)*g + M_hi(chi0+D)
#     R4(D,parity) = -Y(parity,D) - S5
#       Y_even = w1*w2 + 2*tau*w3 - (4/3)*tau^3*w1
#       Y_odd  = w1*w2/4 + tau*w3/2 - tau^3*w1/12
#       w1 = -2*tau*x0, w2 = 2*tau*(x0^2-x1), w3 = 2*tau*(2*x0*x1-x0^3-x2)
#       x0 = (chi0+D-1)/alpha*, x1 = -gamma/alpha*, x2 = D2/alpha*
#   Targets (K2780 COMPUTED observations): dR3*j -> R4:
#     (D=1.697373, even) +1.43, (odd) +0.81, (D=2.0, odd) +1.06,
#     (D=2.697, odd) +1.90, (D~2.55, even) +2.58
#
# Modes (60+-digit Decimal, deterministic):
#  (1) identities: engine5 regression vs published closed forms and K2780
#      constants, M values, e4 closed vs Newton observations
#  (2) M_hi / M_lo polynomial vs numerical Richardson
#  (3) Newton crossings: e4_hi / e4_lo closed forms
#  (4) 18 census events: R4_obs vs R4 closed
#  (5) random-j spot checks: same
#  (6) R4 structure values
from decimal import Decimal, getcontext
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engine5 import build_T_hi, build_T_lo, pdiff_B, poly_deg_B, SYMS

getcontext().prec = 72
D = Decimal
ZERO, ONE = D(0), D(1)
TOL = D(10) ** -66
BIG = D(10) ** -60


def atan_taylor(x, tol):
    x = +x
    term = x
    s = ZERO
    n = 0
    while True:
        n += 1
        s = s + term if n % 2 == 1 else s - term
        nxt = x ** (2 * n + 1) / D(2 * n + 1)
        if nxt < tol:
            return s, nxt
        term = nxt


def cos_sin(x, tol):
    x = +x
    t = ONE
    s_cos = ZERO
    n = 0
    xx = x * x
    while True:
        s_cos += t
        n += 1
        t = -t * xx / (D(2 * n - 1) * D(2 * n))
        if abs(t) < tol and n > 3:
            if abs(x) < D(2 * n - 3):
                break
    t = x
    s_sin = ZERO
    n = 0
    while True:
        s_sin += t
        n += 1
        t = -t * xx / (D(2 * n) * D(2 * n + 1))
        if abs(t) < tol and n > 3:
            if abs(x) < D(2 * n - 2):
                break
    return s_cos, s_sin, abs(t)


a1_, e1_ = atan_taylor(D(1) / 5, TOL / 40)
a2_, e2_ = atan_taylor(D(1) / 239, TOL / 40)
PI = 16 * a1_ - 4 * a2_
PI_ERR = 16 * e1_ + 4 * e2_
PI4 = PI / 4

SQ2 = D(2).sqrt()
S = (2 * SQ2 - 2).sqrt()
Cv = SQ2 - 1
ph_v, ph_e = atan_taylor(Cv / S, TOL / 40)
PHI_AB = PI / 2 - ph_v
TAU = (PHI_AB - PI4) / 2
ALPHA = PI / (4 * TAU)
A = PI4 + TAU
B = TAU
cosA, sinA, _ = cos_sin(A, TOL / 20)
cosB, sinB, _ = cos_sin(B, TOL / 20)
half = D(1) / 2

B0 = -(10 * S + SQ2) / (8 * S)
C0 = D(3) / 4 - ALPHA * B0
Gp = -2 * TAU * S / ALPHA
C_STEP = -Gp
CHI0 = ALPHA + 1
D2 = D("1.286212071467741006954506639716712351819858714613912137645123")


def bw_of_c(c):
    return (ONE - c) / ALPHA


def b_of_c(c):
    return (D(3) - 4 * c) / (4 * ALPHA)


# --- published closed forms (K2761/K2778) for cross-checks -------------------

def GH_lo(b):
    p1 = TAU * (b + 2)
    q1 = TAU * (b + half)
    p2 = TAU * (b * b + 2 * b)
    q2 = TAU * (b * b + b * half)
    r1 = 2 * TAU
    r2 = 2 * TAU * b
    X1 = cosA * p1
    Y1 = cosB * q1
    X2 = cosA * p2 - sinA * p1 * p1 * half
    Y2 = cosB * q2 - sinB * q1 * q1 * half
    G = SQ2 * half * r1 + 2 * (sinA * cosB * q1 + cosA * sinB * p1)
    H = SQ2 * half * (r2 - r1 * r1 * half) + 2 * (sinA * Y2 + X1 * Y1 + X2 * sinB)
    return G, H


def GHI(b):
    return SQ2 * TAU + 2 * TAU * (sinA * cosB * b + cosA * sinB * (2 + b))


def HHI(b):
    p1 = TAU * (2 + b)
    q1 = TAU * b
    p2 = TAU * (b * b + 2 * b)
    q2 = TAU * b * b
    r1 = 2 * TAU
    r2 = 2 * TAU * b
    X1 = cosA * p1
    Y1 = cosB * q1
    X2 = cosA * p2 - sinA * p1 * p1 * half
    Y2 = cosB * q2 - sinB * q1 * q1 * half
    return SQ2 * half * (r2 - r1 * r1 * half) + 2 * (sinA * Y2 + X1 * Y1 + X2 * sinB)


def HHI_bb():
    return 2 * (sinA * (2 * cosB * TAU - sinB * TAU * TAU)
               + 2 * cosA * cosB * TAU * TAU
               + (2 * cosA * TAU - sinA * TAU * TAU) * sinB)


GAMMA_HI = 2 * SQ2 * TAU * TAU / C_STEP
G0_, H0_ = GH_lo(B0)
GAMMA = H0_ / Gp
HH_BB = HHI_bb()
HPP = HH_BB / (ALPHA * ALPHA)

# --- engine polys ------------------------------------------------------------

_TH = build_T_hi()
_TL = build_T_lo()
G_HIP, H_HIP, K_HIP, L_HIP, M_HIP = _TH[1], _TH[2], _TH[3], _TH[4], _TH[5]
G_LOP, H_LOP, K_LOP, L_LOP, M_LOP = _TL[1], _TL[2], _TL[3], _TL[4], _TL[5]

VALS = [sinA, cosA, sinB, cosB, SQ2, TAU]


def peval(poly, b):
    if not poly:
        return ZERO
    vals = VALS + [b]
    tot = ZERO
    for k, v in poly.items():
        t = v
        for i in range(SYMS):
            e = k[i]
            if e:
                t = t * vals[i] ** e
        tot += t
    return tot


KB1 = pdiff_B(K_HIP)
KB2 = pdiff_B(KB1)
KB3 = pdiff_B(KB2)
LB1 = pdiff_B(L_HIP)
LB2 = pdiff_B(LB1)
LB3 = pdiff_B(LB2)
LB4 = pdiff_B(LB3)
MB1 = pdiff_B(M_HIP)
KLO1 = pdiff_B(K_LOP)
KLO2 = pdiff_B(KLO1)
HLO1 = pdiff_B(H_LOP)
HLO2 = pdiff_B(HLO1)
LLO1 = pdiff_B(L_LOP)

K0 = peval(K_HIP, D(-1))
KC1 = -peval(KB1, D(-1)) / ALPHA
KC2 = peval(KB2, D(-1)) / (ALPHA * ALPHA)
KC3 = -peval(KB3, D(-1)) / (ALPHA ** 3)
L0_HI = peval(L_HIP, D(-1))
LC1 = -peval(LB1, D(-1)) / ALPHA
LC2 = peval(LB2, D(-1)) / (ALPHA * ALPHA)
LC3 = -peval(LB3, D(-1)) / (ALPHA ** 3)
LC4 = peval(LB4, D(-1)) / (ALPHA ** 4)
M0_HI = peval(M_HIP, D(-1))

GAMMA_ = None
HLO1_C0 = -peval(HLO1, B0) / ALPHA
HLO2_C0 = peval(HLO2, B0) / (ALPHA * ALPHA)
KLO1_C0 = -peval(KLO1, B0) / ALPHA
KLO2_C0 = peval(KLO2, B0) / (ALPHA * ALPHA)
LLO1_C0 = -peval(LLO1, B0) / ALPHA
KLO_C0 = peval(K_LOP, B0)
L0_LO = peval(L_LOP, B0)
M0_LO = peval(M_LOP, B0)

D2_HI = K0 / C_STEP - GAMMA_HI          # = gamma_hi (K2779)
D3_HI = (C_STEP * D2_HI + HPP * GAMMA_HI ** 2 * half
         - KC1 * GAMMA_HI + L0_HI) / C_STEP
D3_LO = (HLO1_C0 * D2 + HLO2_C0 * GAMMA ** 2 * half
         - KLO1_C0 * GAMMA + L0_LO) / C_STEP
# j^-5 crossing: f = (H'e - H''*G*d + K'*d + K''*G^2/2 - L'*G + M*)/C_step
E4_HI = (C_STEP * D3_HI - HPP * GAMMA_HI ** 2
         + KC1 * GAMMA_HI + KC2 * GAMMA_HI ** 2 * half
         - LC1 * GAMMA_HI + M0_HI) / C_STEP
E4_LO = (HLO1_C0 * D3_LO - HLO2_C0 * GAMMA * D2
         + KLO1_C0 * D2 + KLO2_C0 * GAMMA ** 2 * half
         - LLO1_C0 * GAMMA + M0_LO) / C_STEP

PHI_EVEN = 2 * TAU * TAU
PHI_ODD = TAU * TAU / 2
CT_EVEN = 4 * TAU * TAU
CT_ODD = TAU * TAU


def D_of(frac):
    return C0 - CHI0 + 1 - frac


def R_closed(frac, even):
    ddt = D_of(frac)
    phi = PHI_EVEN if even else PHI_ODD
    return (C_STEP * (GAMMA_HI - GAMMA - ddt)
            - HH_BB * ddt * ddt / (2 * ALPHA * ALPHA) - phi)


def R2_closed(frac, even):
    ddt = D_of(frac)
    ct = CT_EVEN if even else CT_ODD
    return (C_STEP * (D2 - 2 * GAMMA_HI + GAMMA)
            + ddt * (HPP * GAMMA - KC1)
            - KC2 * ddt * ddt * half
            - KC3 * ddt * ddt * ddt / 6
            + ct * (CHI0 + ddt - 1) / ALPHA)


def X_closed(ddt, even):
    x0 = (CHI0 + ddt - 1) / ALPHA
    x1 = -GAMMA / ALPHA
    w1 = -2 * TAU * x0
    w2 = 2 * TAU * (x0 * x0 - x1)
    if even:
        return w1 * w1 * half + 2 * TAU * w2 - 2 * TAU ** 4 / 3
    return w1 * w1 / 8 + TAU * w2 * half - TAU ** 4 / 24


def R3_closed(ddt, even):
    lfull = peval(L_HIP, -ONE - ddt / ALPHA)
    a4 = (C_STEP * D3_LO
          - (C_STEP + HPP * ddt) * D2
          - HPP * GAMMA ** 2 * half
          + (KC1 + KC2 * ddt + KC3 * ddt * ddt * half) * GAMMA
          - lfull)
    return a4 - X_closed(ddt, even)


def Y_closed(ddt, even):
    x0 = (CHI0 + ddt - 1) / ALPHA
    x1 = -GAMMA / ALPHA
    x2 = D2 / ALPHA
    w1 = -2 * TAU * x0
    w2 = 2 * TAU * (x0 * x0 - x1)
    w3 = 2 * TAU * (2 * x0 * x1 - x0 ** 3 - x2)
    if even:
        return w1 * w2 + 2 * TAU * w3 - D(4) * TAU ** 3 * w1 / 3
    return w1 * w2 / 4 + TAU * w3 * half - TAU ** 3 * w1 / 12


def R4_closed(ddt, even):
    mfull = peval(M_HIP, -ONE - ddt / ALPHA)
    hp = C_STEP + HPP * ddt                    # H'(chi0+D)
    kp = KC1 + KC2 * ddt + KC3 * ddt * ddt / 2  # K'(chi0+D)
    kpp = KC2 + KC3 * ddt                      # K''(chi0+D)
    lp = LC1 + LC2 * ddt + LC3 * ddt ** 2 / 2 + LC4 * ddt ** 3 / 6  # L'(chi0+D)
    s5 = (-C_STEP * E4_LO + hp * D3_LO - HPP * GAMMA * D2
          + kp * D2 + kpp * GAMMA ** 2 * half
          - lp * GAMMA + mfull)
    return -Y_closed(ddt, even) - s5


# --- exact evaluators ---------------------------------------------------------


def tLoX(j, x):
    u = PI / (4 * x - 3)
    c1, _, e1v = cos_sin(2 * u - PI4, TOL / 8)
    _, sv1, es1 = cos_sin(D(j + 2) * u + PI4, TOL / 16)
    _, sv2, es2 = cos_sin(D(2 * j + 1) * u / 2, TOL / 16)
    val = c1 + 2 * sv1 * sv2
    err = (e1v + PI_ERR / 4) + 2 * (es1 * abs(sv2) + es2 * abs(sv1)) \
        + 2 * (PI_ERR / 4) * (abs(sv1) + abs(sv2)) + 2 * (PI_ERR / 4)
    return val, err + BIG


def dtlo_du(j, u):
    _, s1v, _ = cos_sin(PI4 - 2 * u, TOL / 16)
    ca, _, _ = cos_sin(D(j + 2) * u + PI4, TOL / 16)
    _, sb, _ = cos_sin(D(2 * j + 1) * u / 2, TOL / 16)
    _, sa, _ = cos_sin(D(j + 2) * u + PI4, TOL / 16)
    cb, _, _ = cos_sin(D(2 * j + 1) * u / 2, TOL / 16)
    return 2 * s1v + 2 * D(j + 2) * ca * sb + D(2 * j + 1) * sa * cb


def newton_xstar(j, iters=10):
    x = ALPHA * j + C0
    for _ in range(iters):
        T, _ = tLoX(j, x)
        u = PI / (4 * x - 3)
        dT = dtlo_du(j, u) * (-4 * PI) / ((4 * x - 3) * (4 * x - 3))
        x = x - (T - 1) / dT
    return x


def tHiX(j, x):
    w = PI / (2 * x - 2)
    c1, _, e1v = cos_sin(w - PI4, TOL / 8)
    _, sv1, es1 = cos_sin(D(j + 2) * w / 2 + PI4, TOL / 16)
    _, sv2, es2 = cos_sin(D(j) * w / 2, TOL / 16)
    val = c1 + 2 * sv1 * sv2
    err = (e1v + PI_ERR / 4) + 2 * (es1 * abs(sv2) + es2 * abs(sv1)) \
        + 2 * (PI_ERR / 4) * (abs(sv1) + abs(sv2)) + 2 * (PI_ERR / 4)
    return val, err + BIG


def dthi_dx(j, x):
    w = PI / (2 * x - 2)
    sc, _, _ = cos_sin(PI4 - w, TOL / 16)
    ca, _, _ = cos_sin(D(j + 2) * w / 2 + PI4, TOL / 16)
    _, sb, _ = cos_sin(D(j) * w / 2, TOL / 16)
    _, sa, _ = cos_sin(D(j + 2) * w / 2 + PI4, TOL / 16)
    cb, _, _ = cos_sin(D(j) * w / 2, TOL / 16)
    dTdw = sc + D(j + 2) * ca * sb + D(j) * sa * cb
    dwdx = -2 * PI / ((2 * x - 2) * (2 * x - 2))
    return dTdw * dwdx


def newton_xhi(j, iters=12):
    x = ALPHA * j + CHI0
    for _ in range(iters):
        T, _ = tHiX(j, x)
        x = x - (T - 1) / dthi_dx(j, x)
    return x


EVENTS = [
    (375, 1650, True, "BAD_c fire"),
    (5013, 21982, True, "BAD_c fire"),
    (52404, 229734, True, "BAD_c fire"),
    (2781506, 12193533, True, "BAD_s fire"),
    (1156027, 5067781, False, "s-grazing"),
    (958766, 4203031, False, "sLo min@1e6"),
    (4406985, 19319285, False, "DD near-miss s"),
    (9218503, 40411950, False, "DD near-miss c"),
    (12404542, 54378863, False, "DD near-miss s (closest)"),
    (17216060, 75471528, False, "DD near-miss c"),
    (19997561, 87665033, False, "window-cover min@2e7"),
    (1999974, 8767464, False, "window-cover min@2e6"),
    (19181152, 84086071, False, "birth-cover min@2e7 (gap1)"),
    (554, 2435, False, "cover min@j<=1000 (gap1)"),
    (1091108, 4783191, False, "K_lo' grazing (gap1)"),
    (1560559, 6841163, False, "K_hi grazing (gap1)"),
    (982, 4311, False, "step-block min c-odd"),
    (995, 4368, False, "step-block min s-even"),
]

RANDOM_J = [123457, 1000003, 2500009, 4000099, 7777781, 12345679,
            20000003, 33333331, 51000013, 99999989, 77777777, 31415927]


def classify(j, klo=None):
    x_star = newton_xstar(j)
    if klo is None:
        klo = int(x_star // 1)
    T_lo_k, _ = tLoX(j, klo)
    T_lo_k1, _ = tLoX(j, klo + 1)
    id_ok = T_lo_k > 1 > T_lo_k1
    even = (klo % 2 == 0)
    frac = x_star - klo
    w = PI / (2 * (klo + 1) - 2)
    if even:
        cwh, _, _ = cos_sin(w, TOL / 12)
    else:
        cwh, _, _ = cos_sin(w / 2, TOL / 12)
    T_hi_k1, _ = tHiX(j, klo + 1)
    m_hi = cwh - T_hi_k1
    return dict(j=j, klo=klo, even=even, frac=frac, m_hi=m_hi,
                id_ok=id_ok, x_star=x_star)


# K2780 published constants (60 digits) for regression
K2780_CONSTS = {
    "L_hi(chi0)": (L0_HI, D("-0.271391138884695789734656337492536397221350050013269475633348")),
    "L_lo(c0)": (L0_LO, D("-0.423543549678933929161852162510076732467593988108860841458021")),
    "Lc1": (LC1, D("-0.04986324905030930549435540129395550830497766889570741530292")),
    "Lc2": (LC2, D("0.081780982834880722629915423075933796780714665795387665326982")),
    "Lc3": (LC3, D("0.079554051781709452626228767086055918709910489566358174964535")),
    "Lc4": (LC4, D("0.024998935494356343969259827927815424166610887991641498207473")),
    "H_lo'(c0)": (HLO1_C0, D("0.109800225257775981649206141440388034424536033769094530516003")),
    "H_lo''(c0)": (HLO2_C0, D("0.036708708463197286204801722818279770382605622506531832714374")),
    "K_lo'(c0)": (KLO1_C0, D("-0.12989710620276926849522370469690152185999913388473311125896")),
    "d3_hi": (D3_HI, D("-1.519284955759937685686552657734898908172735001943124086562")),
    "d3_lo": (D3_LO, D("-1.935758518833261328758624497924283727489126165539365570779")),
}


def main():
    out = []
    P = out.append
    P(f"tau  = {str(TAU)[:60]}")
    P(f"engine degrees B: T_hi G/H/K/L/M = "
      f"{poly_deg_B(G_HIP)}/{poly_deg_B(H_HIP)}/{poly_deg_B(K_HIP)}/"
      f"{poly_deg_B(L_HIP)}/{poly_deg_B(M_HIP)}"
      f"  T_lo = {poly_deg_B(G_LOP)}/{poly_deg_B(H_LOP)}/{poly_deg_B(K_LOP)}/"
      f"{poly_deg_B(L_LOP)}/{poly_deg_B(M_LOP)} (expect 1/2/3/4/5)")
    P("")
    P("=== mode 1: identities and regression ===")
    ok = True

    def chk(name, a, b, tol=D(10) ** -58):
        nonlocal ok
        d = abs(a - b)
        good = d <= tol
        ok = ok and good
        P(f"  {name}: |diff| = {d:.2E} {'OK' if good else 'FAIL'}")
        return good

    dmax_hi = ZERO
    dmax_lo = ZERO
    for boff in (-2, -1, 0, 1, 2):
        b = D(boff)
        dmax_hi = max(dmax_hi, abs(peval(G_HIP, b) - GHI(b)),
                      abs(peval(H_HIP, b) - HHI(b)))
        glo, hlo = GH_lo(b)
        dmax_lo = max(dmax_lo, abs(peval(G_LOP, b) - glo),
                      abs(peval(H_LOP, b) - hlo))
    chk("engine5 G/H == published closed (b=-2..2, both sides)",
        max(dmax_hi, dmax_lo), ZERO, tol=D(10) ** -68)
    for name, (fresh, pub) in K2780_CONSTS.items():
        # d3_lo published value inherits the 52-digit D2 truncation
        # (~5.6e-53); fresh value uses the 66-digit D2 and is more precise
        tol = D(10) ** -51 if name == "d3_lo" else D(10) ** -55
        chk(f"K2780 const {name}", fresh, pub, tol=tol)
    P(f"  d3_lo refined (66-digit D2) = {str(D3_LO)[:66]}")
    P(f"  (K2780 published: -1.935758518833261328758624497924283727489"
      f"126165539365570779, delta ~ 5.6e-53 = inherited 52-digit D2 error)")
    P(f"  M_hi(chi0) = {str(M0_HI)[:66]}")
    P(f"  M_lo(c0)   = {str(M0_LO)[:66]}")
    P(f"  K_lo''(c0) = {str(KLO2_C0)[:66]}")
    P(f"  L_lo'(c0)  = {str(LLO1_C0)[:66]}")
    P(f"  e4_hi = {str(E4_HI)[:62]}")
    P(f"    (K2780 Newton observation: +2.117)")
    P(f"  e4_lo = {str(E4_LO)[:62]}")
    P(f"    (K2780 Newton observation: +3.130)")
    ok = ok and abs(E4_HI - D("2.117")) < D("0.01")
    ok = ok and abs(E4_LO - D("3.130")) < D("0.01")
    P(f"  mode1: {'ALL OK' if ok else 'FAIL'}")
    P("")
    P("=== mode 2: M_hi / M_lo vs numerical Richardson ===")
    ok2 = True
    js = (10 ** 5, 10 ** 6)
    for c_off in (-2, -1, 0, 1, 2):
        c = CHI0 + c_off
        bw = bw_of_c(c)
        g, h, k, l = GHI(bw), HHI(bw), peval(K_HIP, bw), peval(L_HIP, bw)
        mp = peval(M_HIP, bw)
        es = []
        for j in js:
            T, _ = tHiX(j, ALPHA * j + c)
            es.append(D(j) ** 5 * (T - 1 - g / D(j) - h / D(j) ** 2
                                  - k / D(j) ** 3 - l / D(j) ** 4))
        m_num = (D(js[1]) * es[1] - D(js[0]) * es[0]) / (D(js[1]) - D(js[0]))
        d = abs(m_num - mp)
        ok2 = ok2 and d < D(10) ** -8
        P(f"  T_hi c=chi0{c_off:+d}: M poly={str(mp)[:36]} num={str(m_num)[:36]}"
          f" |d|={d:.2E}")
    for c_off in (-2, -1, 0, 1, 2):
        c = C0 + c_off
        b = b_of_c(c)
        g, h = GH_lo(b)
        kp = peval(K_LOP, b)
        lp = peval(L_LOP, b)
        mp = peval(M_LOP, b)
        es = []
        for j in js:
            T, _ = tLoX(j, ALPHA * j + c)
            es.append(D(j) ** 5 * (T - 1 - g / D(j) - h / D(j) ** 2
                                    - kp / D(j) ** 3 - lp / D(j) ** 4))
        m_num = (D(js[1]) * es[1] - D(js[0]) * es[0]) / (D(js[1]) - D(js[0]))
        d = abs(m_num - mp)
        ok2 = ok2 and d < D(10) ** -8
        P(f"  T_lo c=c0{c_off:+d}: M poly={str(mp)[:36]} num={str(m_num)[:36]}"
          f" |d|={d:.2E}")
    P(f"  mode2: {'ALL OK' if ok2 else 'FAIL'}")
    P("")
    P("=== mode 3: Newton crossings, fifth-order ===")
    ok3 = True
    P("  T_hi crossing x_hi (e4_hi closed form):")
    for j in (10 ** 5, 10 ** 6, 10 ** 7, 10 ** 8):
        xh = newton_xhi(j)
        T, e = tHiX(j, xh)
        assert abs(T - 1) < D(10) ** -40
        e4_est = (xh - ALPHA * j - CHI0 + GAMMA_HI / D(j)
                  - GAMMA_HI / D(j) ** 2 - D3_HI / D(j) ** 3) * D(j) ** 4
        dd = (e4_est - E4_HI) * D(j)
        if j >= 10 ** 6:
            ok3 = ok3 and abs(e4_est - E4_HI) < D("0.001")
        P(f"    j={j:>9}: e4_est={float(e4_est):+.6f} e4_closed={float(E4_HI):+.6f}"
          f" (e4est-e4)*j={float(dd):+.3f}")
    P("  T_lo crossing x* (e4_lo closed form):")
    for j in (10 ** 5, 10 ** 6, 10 ** 7, 10 ** 8):
        xs = newton_xstar(j)
        T, e = tLoX(j, xs)
        assert abs(T - 1) < D(10) ** -40
        e4_est = (xs - ALPHA * j - C0 + GAMMA / D(j) - D2 / D(j) ** 2
                  - D3_LO / D(j) ** 3) * D(j) ** 4
        dd = (e4_est - E4_LO) * D(j)
        if j >= 10 ** 6:
            ok3 = ok3 and abs(e4_est - E4_LO) < D("0.001")
        P(f"    j={j:>9}: e4_est={float(e4_est):+.6f} e4_closed={float(E4_LO):+.6f}"
          f" (e4est-e4)*j={float(dd):+.3f}")
    P(f"  mode3: {'ALL OK' if ok3 else 'FAIL'}")
    P("")
    P("=== mode 4: 18 census events, R4 closed form ===")
    ok4 = True
    for (j, klo, fire, role) in EVENTS:
        r = classify(j, klo)
        if not r["id_ok"]:
            ok4 = False
            P(f"  j={j}: K_lo' ID FAIL")
            continue
        frac = r["frac"]
        ddt = D_of(frac)
        mj = r["m_hi"] * D(j)
        rc = R_closed(frac, r["even"])
        r2c = R2_closed(frac, r["even"])
        r3c = R3_closed(ddt, r["even"])
        r4c = R4_closed(ddt, r["even"])
        r4_obs = (mj - C_STEP * ddt - rc / D(j)
                  - r2c / D(j) ** 2 - r3c / D(j) ** 3) * D(j) ** 4
        dd = r4_obs - r4c
        ok4 = ok4 and abs(dd) < D("0.06")
        P(f"  j={j:>9} {'even' if r['even'] else 'odd '} frac={float(frac):.6f}"
          f" R4_obs={float(r4_obs):+.4f} R4_closed={float(r4c):+.4f}"
          f" |dR4|={float(abs(dd)):.4f} dR4*j={float(dd * D(j)):+.2f}")
    P(f"  mode4: {'ALL OK' if ok4 else 'FAIL'}")
    P("")
    P("=== mode 5: random-j spot checks ===")
    ok5 = True
    for j in RANDOM_J:
        r = classify(j)
        if not r["id_ok"]:
            ok5 = False
            P(f"  j={j}: K_lo' ID FAIL")
            continue
        frac = r["frac"]
        ddt = D_of(frac)
        mj = r["m_hi"] * D(j)
        rc = R_closed(frac, r["even"])
        r2c = R2_closed(frac, r["even"])
        r3c = R3_closed(ddt, r["even"])
        r4c = R4_closed(ddt, r["even"])
        r4_obs = (mj - C_STEP * ddt - rc / D(j)
                  - r2c / D(j) ** 2 - r3c / D(j) ** 3) * D(j) ** 4
        dd = r4_obs - r4c
        ok5 = ok5 and abs(dd) < D("0.06")
        P(f"  j={j:>9} {'even' if r['even'] else 'odd '} frac={float(frac):.6f}"
          f" R4_obs={float(r4_obs):+.4f} R4_closed={float(r4c):+.4f}"
          f" |dR4|={float(abs(dd)):.4f} dR4*j={float(dd * D(j)):+.2f}")
    P(f"  mode5: {'ALL OK' if ok5 else 'FAIL'}")
    P("")
    P("=== mode 6: R4 structure ===")
    for even in (True, False):
        vals = []
        for dd_ in (C0 - CHI0, D(2), C0 - CHI0 + 1):
            vals.append((dd_, R4_closed(dd_, even)))
        P(f"  {'even' if even else 'odd '}: "
          + "  ".join(f"R4({float(dd_):.3f})={float(v):+.4f}" for dd_, v in vals))
    P("")
    P("=== summary ===")
    allok = ok and ok2 and ok3 and ok4 and ok5
    P(f"M_hi(chi0) = {str(M0_HI)[:66]}")
    P(f"M_lo(c0)   = {str(M0_LO)[:66]}")
    P(f"e4_hi = (C*d3hi - H''g_hi^2 + Kc1*g_hi + Kc2*g_hi^2/2 - Lc1*g_hi"
      f" + M0hi)/C = {str(E4_HI)[:60]}")
    P(f"e4_lo = (Hlo1*d3lo - Hlo2*g*D2 + Klo1*D2 + Klo2*g^2/2 - Llo1*g"
      f" + M0lo)/C = {str(E4_LO)[:60]}")
    P(f"R4(D,parity) = C*e4_lo - H'(chi0+D)*d3_lo + H''*g*D2 - K'(chi0+D)*D2"
      f" - K''(chi0+D)*g^2/2 + L'(chi0+D)*g - M_hi(chi0+D) - Y(parity,D)")
    P(f"ALL MODES: {'ALL OK' if allok else 'FAIL'}")
    txt = "\n".join(out) + "\n"
    sys.stdout.write(txt)


if __name__ == "__main__":
    main()
