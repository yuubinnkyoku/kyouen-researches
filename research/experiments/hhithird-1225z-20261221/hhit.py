#!/usr/bin/env python3
# hhit.py - T_hi third-order expansion K_hi(c), closed form of R2 (the j^-3
# coefficient of m_hi*j), and the proof-grade determination of d2_hi.
# (K2778 next-task 1 and 2.)
#
# Setting: identical to hhi.py (K2778). New results derived here:
#   T_hi(j, alpha*j+c) = 1 + G_hi/j + H_hi/j^2 + K_hi(c)/j^3 + O(j^-4)
#     (uniform on c-compacts; same argument as the second-order case)
#     K_hi(b_w) = mechanical cubic polynomial (engine.py, machine-derived):
#       K_hi = (r2/2)(2tB^2 - 4t^2B - 4t^3/3)
#            + 2(sA*t3 + a1*t2 + a2*t1 + a3*sB)
#       t1 = cB*tB,          t2 = cB*tB^2 - sB*t^2B^2/2,
#       t3 = cB*tB^3 - sB*t^2B^3 - cB*t^3B^3/6
#       a1 = cA*t(B+2),       a2 = cA*tB(B+2) - sA*t^2(B+2)^2/2,
#       a3 = cA*tB^2(B+2) - sA*t^2B(B+2)^2 - cA*t^3(B+2)^3/6
#   EXACT identity (product-to-sum, A-B = pi/4):
#     K_hi(chi0) = 4*sqrt2*tau^2      [K0]
#       grouping: t-coeff: r2t + 2t*sin(B-A) = 0 ; t^3-coeff:
#       -(2/3)r2t^3 - (4/3)t^3*sin(B-A) = 0 ; t^2-coeff: 2r2t^2+4t^2cos(A-B)
#   Crossing equation (T_hi(j,x_hi)=1, x_hi = aj+chi0-g_hi/j+d2/j^2+O(j^-3)):
#     j^-2: -G'g_hi + H_hi(chi0) = 0   [re-derives gamma_hi]
#     j^-3: G'd2 - H'(chi0)*g_hi + K0 = 0, G' = -C_step, H'(chi0) = C_step
#       =>  d2_hi = K0/C_step - gamma_hi = 2*gamma_hi - gamma_hi
#       =>  d2_hi = +gamma_hi EXACT  (self-similar crossing:
#           x_hi = alpha*j + chi0 - gamma_hi/j + gamma_hi/j^2 + O(j^-3))
#   R2 = j^-3 coefficient of m_hi*j (m_hi*j = C_step*D + R/j + R2/j^2+O(j^-3)):
#     R2(D,parity) = C_step*(D2 - 2*gamma_hi + gamma)
#                   + D*(H''*gamma - Kc1) - Kc2*D^2/2 - Kc3*D^3/6
#                   + c_tau*(chi0 + D - 1)/alpha*
#     H'' = H_hi_bb/alpha*^2 ; Kc1,Kc2,Kc3 = dK/dc at chi0 (-1/alpha* per B-deriv)
#     c_tau = 4*tau^2 (even) / tau^2 (odd)   [from Psi of (1-cos phi)*j]
#     parity gap: R2_even - R2_odd = 3*tau^2*(chi0+D-1)/alpha* EXACT
#       (at frac->1, D = c0-chi0: = 3*tau^2*(c0-1)/alpha* ~ +0.1336,
#        matching the K2778 observation +0.134)
#
# Modes (all 60+-digit Decimal, deterministic):
#  (1) exact identities: K0 = 4 sqrt2 tau^2 (engine poly vs grouped hand form
#      vs closed), d2_hi = gamma_hi, G linear in B (G''=0), K cubic in B,
#      H'' two forms, R2 parity gap two forms, K0 grouping via sin(B-A),
#      cos(A-B) = sqrt2/2
#  (2) K_hi polynomial vs numerical Richardson expansion of T_hi
#      (j=10^5/10^6 pair, c = chi0+{-2,-1,0,1,2}); G/H re-checked likewise
#  (3) Newton crossing x_hi: third-order check
#      x_hi = aj+chi0-g_hi/j+g_hi/j^2+d3/j^3 -> d3_hi estimate [COMPUTED]
#  (4) 18 census events: (m_hi*j - C_step*D - R/j)*j^2 vs R2 closed form
#      + rel-side dev*j - R2/(C_step*D) -> O(1/j)
#  (5) random-j spot checks: same
#  (6) R2 structure: values at D in {1.697..2.697}, linear fit vs K2778
#      observed fits (even ~0.31D-0.13, odd ~0.30D-0.24), parity gaps
from decimal import Decimal, getcontext
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engine import build_T_hi, SYMS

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
PHI_AB = PI / 2 - ph_v          # = pi/4 + 2*tau
TAU = (PHI_AB - PI4) / 2
ALPHA = PI / (4 * TAU)
A = PI4 + TAU
B = TAU
cosA, sinA, _ = cos_sin(A, TOL / 20)
cosB, sinB, _ = cos_sin(B, TOL / 20)
half = D(1) / 2

B0 = -(10 * S + SQ2) / (8 * S)
C0 = D(3) / 4 - ALPHA * B0
Gp = -2 * TAU * S / ALPHA          # G'(c0) = -C_step
C_STEP = -Gp
GAMMA = None  # set below
CHI0 = ALPHA + 1
D2 = D("1.2862120714677410069545066397167123518198587146139121")


def bw_of_c(c):
    return (ONE - c) / ALPHA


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
# gamma (T_lo) from K2761 closed form
G0_, H0_ = None, None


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


G0_, H0_ = GH_lo(B0)
GAMMA = H0_ / Gp

# --- engine polys -> numeric coefficient functions ---------------------------
_T = build_T_hi()
G_POLY, H_POLY, K_POLY = _T[1], _T[2], _T[3]

VALS = [sinA, cosA, sinB, cosB, SQ2, TAU]  # index 6 = b, filled at eval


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


def pdiff_B(poly):
    out = {}
    for k, v in poly.items():
        if k[6] >= 1:
            nk = k[:6] + (k[6] - 1,)
            out[nk] = out.get(nk, ZERO) + v * k[6]
    return out


def poly_deg_B(poly):
    return max((k[6] for k in poly), default=0)


def KHI(b):
    return peval(K_POLY, b)


def GHI_eng(b):
    return peval(G_POLY, b)


def HHI_eng(b):
    return peval(H_POLY, b)



def KHI_hand(b):
    """Hand-derived t/a form of K_hi(b_w) (PROOF section 1)."""
    t1 = cosB * TAU * b
    t2 = cosB * TAU * b * b - sinB * TAU * TAU * b * b * half
    t3 = cosB * TAU * b ** 3 - sinB * TAU * TAU * b ** 3 \
        - cosB * TAU ** 3 * b ** 3 / 6
    a1 = cosA * TAU * (b + 2)
    a2 = cosA * TAU * b * (b + 2) - sinA * TAU * TAU * (b + 2) ** 2 * half
    a3 = cosA * TAU * b * b * (b + 2) - sinA * TAU * TAU * b * (b + 2) ** 2 \
        - cosA * TAU ** 3 * (b + 2) ** 3 / 6
    return (SQ2 * half) * (2 * TAU * b * b - 4 * TAU * TAU * b
                           - 4 * TAU ** 3 / 3) \
        + 2 * (sinA * t3 + a1 * t2 + a2 * t1 + a3 * sinB)


KB1 = pdiff_B(K_POLY)
KB2 = pdiff_B(KB1)
KB3 = pdiff_B(KB2)

K0 = KHI(D(-1))
KB1_M1 = peval(KB1, D(-1))
KB2_M1 = peval(KB2, D(-1))
KB3_M1 = peval(KB3, D(-1))
KC1 = -KB1_M1 / ALPHA          # dK/dc at chi0
KC2 = KB2_M1 / (ALPHA * ALPHA)
KC3 = -KB3_M1 / (ALPHA ** 3)

HH_BB = HHI_bb()
HPP = HH_BB / (ALPHA * ALPHA)   # H''(c), constant

D2_HI = K0 / C_STEP - GAMMA_HI  # = +gamma_hi if K0 = 4 sqrt2 tau^2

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


# --- exact evaluators (from hhi.py) ------------------------------------------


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


def newton_xstar(j, iters=8):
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


def newton_xhi(j, iters=10):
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


def main():
    out = []
    P = out.append
    P(f"pi = {str(PI)[:60]} err<={PI_ERR:.1E}")
    P(f"tau  = {str(TAU)[:60]}")
    P(f"alpha*= {str(ALPHA)[:60]}")
    P(f"c0    = {str(C0)[:60]}   chi0 = {str(CHI0)[:60]}")
    P(f"gamma = {str(GAMMA)[:60]}  (K2761)")
    P(f"gamma_hi = {str(GAMMA_HI)[:60]}  (K2778)")
    P(f"C_step= {str(C_STEP)[:60]}   D2(T_lo) = {str(D2)[:50]}")
    P(f"engine polys: deg_B G={poly_deg_B(G_POLY)} H={poly_deg_B(H_POLY)}"
      f" K={poly_deg_B(K_POLY)} (expect 1, 2, 3)")
    P("")
    P("=== mode 1: exact identities ===")
    ok = True

    def chk(name, a, b, tol=D(10) ** -58):
        nonlocal ok
        d = abs(a - b)
        good = d <= tol
        ok = ok and good
        P(f"  {name}: |diff| = {d:.2E} {'OK' if good else 'FAIL'}"
          f"  a={str(a)[:44]}")
        return good

    # K0 three paths
    K0_CLOSED = 4 * SQ2 * TAU * TAU
    chk("K_hi(chi0) = 4 sqrt2 tau^2 [engine poly]", K0, K0_CLOSED)
    # hand t/a form vs engine poly at 7 b values
    dh_max = ZERO
    for boff in (-3, -2, -1, 0, 1, 2, 3):
        bv = D(boff)
        dh = abs(KHI_hand(bv) - KHI(bv))
        dh_max = max(dh_max, dh)
    chk("K_hi hand t/a form == engine poly (b=-3..3)", dh_max, ZERO,
        tol=D(10) ** -68)
    # grouped hand form: t: r2t + 2t*sin(B-A); t^2: 2r2t^2 + 4t^2cos(A-B);
    #   t^3: -(2/3)r2t^3 - (4/3)t^3*sin(B-A); sin(B-A) = -sqrt2/2, cos(A-B)=sqrt2/2
    sinBA = sinB * cosA - cosB * sinA     # sin(B-A) = -sqrt2/2
    cosAB = cosA * cosB + sinA * sinB     # cos(A-B) = sqrt2/2
    chk("sin(B-A) = -sqrt2/2", sinBA, -SQ2 / 2)
    chk("cos(A-B) = sqrt2/2", cosAB, SQ2 / 2)
    K0_grouped = (SQ2 * TAU + 2 * TAU * sinBA
                  + 2 * SQ2 * TAU * TAU + 4 * TAU * TAU * cosAB
                  - (2 * SQ2 / 3) * TAU ** 3 - (4 * TAU ** 3 / 3) * sinBA)
    chk("K0 grouped hand form = 4 sqrt2 tau^2", K0_grouped, K0_CLOSED)
    # d2_hi
    chk("d2_hi = K0/C_step - gamma_hi", D2_HI, K0 / C_STEP - GAMMA_HI)
    chk("d2_hi = +gamma_hi (EXACT)", D2_HI, GAMMA_HI)
    # G linear in B => G''(c) = 0
    chk("G'' in B = 0 (G linear)", peval(pdiff_B(pdiff_B(G_POLY)), D(1)),
        ZERO, tol=D(10) ** -80)
    # H'' two forms
    chk("H''(c) = H_bb/alpha^2 closed", HPP,
        4 * TAU * (S + TAU * (SQ2 - 1)) / (ALPHA * ALPHA))
    P(f"  K_hi(chi0) = {str(K0)[:62]}")
    P(f"  d2_hi = {str(D2_HI)[:62]}  = gamma_hi EXACT")
    P(f"  Kc1 = dK/dc(chi0) = {str(KC1)[:58]}")
    P(f"  Kc2 = {str(KC2)[:58]}   Kc3 = {str(KC3)[:58]}")
    P(f"  H''(c) = {str(HPP)[:58]}")
    # R2 parity gap
    fr1 = D(1)
    gap = R2_closed(fr1, True) - R2_closed(fr1, False)
    chk("R2 parity gap = 3tau^2(chi0+D-1)/alpha*",
        gap, 3 * TAU * TAU * (CHI0 + D_of(fr1) - 1) / ALPHA)
    chk("R2 parity gap at frac->1 = 3tau^2(c0-1)/alpha*",
        gap, 3 * TAU * TAU * (C0 - 1) / ALPHA)
    P(f"  R2 parity gap at frac->1 = {float(gap):+.6f} (K2778 obs ~ +0.134)")
    P(f"  mode1: {'ALL OK' if ok else 'FAIL'}")
    P("")
    P("=== mode 2: K_hi polynomial vs numerical Richardson of T_hi ===")
    ok2 = True
    for c_off in (-2, -1, 0, 1, 2):
        c = CHI0 + c_off
        bw = bw_of_c(c)
        gp = GHI(bw)
        hp = HHI(bw)
        kp = KHI(bw)
        # sanity: engine G/H vs published closed forms
        dg = abs(GHI_eng(bw) - gp)
        dh = abs(HHI_eng(bw) - hp)
        ok2 = ok2 and dg < D(10) ** -60 and dh < D(10) ** -60
        # numeric K: C(j) = j^3 (T - 1 - G/j - H/j^2) = K + L/j + M/j^2
        js = (10 ** 5, 10 ** 6)
        cs = []
        for j in js:
            T, _ = tHiX(j, ALPHA * j + c)
            cs.append(D(j) ** 3 * (T - 1 - gp / D(j) - hp / D(j) ** 2))
        k_num = (D(js[1]) * cs[1] - D(js[0]) * cs[0]) / (D(js[1]) - D(js[0]))
        d = abs(k_num - kp)
        ok2 = ok2 and d < D(10) ** -9   # Richardson trunc ~ M/(j1*j2) ~ 1e-10
        P(f"  c=chi0{c_off:+d}: engG-pubG={dg:.1E} engH-pubH={dh:.1E}")
        P(f"           K_hi poly={str(kp)[:40]} num={str(k_num)[:40]} |d|={d:.2E}")
    P(f"  mode2: {'ALL OK' if ok2 else 'FAIL'}")
    P("")
    P("=== mode 3: Newton crossing x_hi, third-order structure ===")
    ok3 = True
    for j in (10 ** 4, 10 ** 5, 10 ** 6, 10 ** 7, 10 ** 8):
        xh = newton_xhi(j)
        T, e = tHiX(j, xh)
        assert abs(T - 1) < D(10) ** -40
        g_j = -(xh - ALPHA * j - CHI0) * D(j)
        # third-order: x_hi = aj+chi0-g/j+g/j^2+d3/j^3
        d3_est = (xh - ALPHA * j - CHI0 + GAMMA_HI / D(j)
                  - GAMMA_HI / D(j) ** 2) * D(j) ** 3
        dev2 = (g_j - GAMMA_HI + GAMMA_HI / D(j)) * D(j) ** 2
        if j >= 10 ** 5:
            ok3 = ok3 and abs(g_j - GAMMA_HI + GAMMA_HI / D(j)) < D(10) ** -3
        P(f"  j={j:>9}: g_hi_j={str(g_j)[:46]}"
          f" (g_j-g_hi+g_hi/j)*j^2={float(dev2):+.4f} d3_est={float(d3_est):+.4f}")
    P(f"  mode3: {'ALL OK' if ok3 else 'FAIL'}"
      f"  (x_hi = aj+chi0-g_hi/j+g_hi/j^2+d3_hi/j^3; d3_hi = COMPUTED next)")
    P("")
    P("=== mode 4: 18 census events, R2 closed form ===")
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
        r2_obs = (mj - C_STEP * ddt - rc / D(j)) * D(j) ** 2
        dd = r2_obs - r2c
        # rel-side: dev*j - R2/(C_step*D) -> O(1/j)
        pred_hi = C_STEP * ddt / D(j)
        relhi_j = (r["m_hi"] / pred_hi - 1) * D(j)
        lam = ((GAMMA_HI - GAMMA) / ddt - 1
               - (HH_BB / (2 * ALPHA * ALPHA * C_STEP)) * ddt
               - (PHI_EVEN if r["even"] else PHI_ODD) / (C_STEP * ddt))
        devj = (relhi_j - lam) * D(j)
        dd_rel = (devj - r2c / (C_STEP * ddt)) * D(j)
        ok4 = ok4 and abs(dd) < D("0.5") and abs(devj - r2c / (C_STEP * ddt)) < D("0.5")
        P(f"  j={j:>9} {'even' if r['even'] else 'odd '} frac={float(frac):.6f}"
          f" R2_obs={float(r2_obs):+.4f} R2_closed={float(r2c):+.4f}"
          f" |dR2|={float(abs(dd)):.4f} dR2*j={float(dd * D(j)):+.2f}")
        P(f"      rel-side: dev*j={float(devj):+.4f} R2/(C*D)={float(r2c / (C_STEP * ddt)):+.4f}"
          f" diff*j={float(dd_rel):+.2f}  [{role}]")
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
        r2_obs = (mj - C_STEP * ddt - rc / D(j)) * D(j) ** 2
        dd = r2_obs - r2c
        ok5 = ok5 and abs(dd) < D("0.5")
        P(f"  j={j:>9} {'even' if r['even'] else 'odd '} frac={float(frac):.6f}"
          f" R2_obs={float(r2_obs):+.4f} R2_closed={float(r2c):+.4f}"
          f" |dR2|={float(abs(dd)):.4f} dR2*j={float(dd * D(j)):+.2f}")
    P(f"  mode5: {'ALL OK' if ok5 else 'FAIL'}")
    P("")
    P("=== mode 6: R2 structure vs K2778 observed fits ===")
    for even in (True, False):
        vals = []
        for dfl in ("1.697", "1.9", "2.2", "2.4", "2.697"):
            dd = D(dfl)
            frac = C0 - CHI0 + 1 - dd
            vals.append((dd, R2_closed(frac, even)))
        lo, hi = vals[0][1], vals[-1][1]
        slope = (hi - lo) / (D("2.697") - D("1.697"))
        inter = lo - slope * D("1.697")
        P(f"  {'even' if even else 'odd '}: R2(1.697)={float(lo):+.4f}"
          f" R2(2.697)={float(hi):+.4f} chord slope={float(slope):+.4f}"
          f" intercept={float(inter):+.4f}")
        for (dd, v) in vals:
            P(f"      D={dd}: R2={float(v):+.5f}")
    P("  (K2778 observed fits: even ~0.31D-0.13, odd ~0.30D-0.24,"
      " parity gap at frac->1 ~ +0.134)")
    P("")
    P("=== summary ===")
    allok = ok and ok2 and ok3 and ok4 and ok5
    P(f"K_hi(chi0) = 4*sqrt2*tau^2 = {str(K0)[:66]}  EXACT")
    P(f"d2_hi = +gamma_hi = {str(D2_HI)[:66]}  EXACT (crossing self-similar:"
      f" x_hi = aj+chi0-g_hi/j+g_hi/j^2+O(j^-3))")
    P("R2(D,parity) = C_step*(D2-2g_hi+g) + D*(H''*g - Kc1) - Kc2*D^2/2"
      " - Kc3*D^3/6 + c_tau*(chi0+D-1)/alpha*")
    P(f"  Kc1={str(KC1)[:52]}")
    P(f"  Kc2={str(KC2)[:52]}")
    P(f"  Kc3={str(KC3)[:52]}")
    P(f"  c_tau even=4tau^2={str(CT_EVEN)[:44]} odd=tau^2={str(CT_ODD)[:44]}")
    P(f"  parity gap R2e-R2o = 3tau^2(chi0+D-1)/alpha* EXACT")
    P(f"ALL MODES: {'ALL OK' if allok else 'FAIL'}")
    txt = "\n".join(out) + "\n"
    sys.stdout.write(txt)


if __name__ == "__main__":
    main()
