#!/usr/bin/env python3
# hhi.py - closed form of the h_hi-side O(1/j) relative correction constant
# and of the T_hi second-order crossing constant gamma_hi.
# (K2763 next-task 3 / K2764 next-task 2.)
#
# Setting (K2753/K2756/K2758/K2759/K2761/K2763 notation):
#   u = pi/(4k-3), w = pi/(2k-2)
#   T_lo(j,k) = cos(2u-pi/4) + 2 sin((j+2)u+pi/4) sin((2j+1)u/2)
#   T_hi(j,k) = cos(w-pi/4) + 2 sin((j+2)w/2+pi/4) sin(jw/2)
#   K_lo' = max{k: T_lo > 1};  x*(j) = real T_lo crossing;  frac = x*-K_lo'
#   k = K_lo'+1;  m_hi = cos(w)   - T_hi(j,k)   [K_lo' even]
#                 m_hi = cos(w/2) - T_hi(j,k)   [K_lo' odd]
#   pred_hi = C_step*(1-frac+c0-chi0)/j ;  rel_hi = (m_hi/pred_hi - 1)*j
#
# Closed forms derived here (PROVED-level asymptotics; second-order expansion
# of T_hi in 1/j with c = k - alpha*j fixed, uniform on compacts):
#   T_hi(j, alpha*j+c) = 1 + G_hi(c)/j + H_hi(c)/j^2 + O(j^-3)
#     b_w = (1-c)/alpha   (w = (2*tau/j)*(1 + b_w/j + b_w^2/j^2 + O(j^-3)))
#     G_hi(c) = sqrt(2)*tau + 2*tau*(sinA*cosB*b_w + cosA*sinB*(2+b_w))
#     H_hi(c) = (sqrt2/2)*(r2 - r1^2/2) + 2*(sinA*Y2 + X1*Y1 + X2*sinB)
#       p1 = tau*(2+b_w), q1 = tau*b_w, p2 = tau*(b_w^2+2*b_w), q2 = tau*b_w^2
#       r1 = 2*tau, r2 = 2*tau*b_w
#   chi0 = alpha*+1 EXACT (G_hi(chi0) = 0; b_w(chi0) = -1)
#   gamma_hi = -H_hi(chi0)/C_step = 2*sqrt(2)*tau^2/C_step = pi/(2*sqrt(2)*S)
#            = pi/(4*sqrt(sqrt(2)-1))   [EXACT closed form]
#     x_hi(j) = alpha* j + chi0 - gamma_hi/j + O(j^-2)   (T_hi crossing)
#   H_hi_b(-1) = -2*tau*S  [EXACT]  =>  H_hi'(chi0) = C_step EXACTLY,
#     which makes the constant term of Lambda_hi exactly -1.
#   H_hi_bb = 4*tau*(S + tau*(sqrt2-1))  [EXACT, b-independent;
#     uses cos(pi/4+2*tau) = sqrt(2)-1, i.e. the F=1 condition]
#   kappa = H_hi_bb/(2*alpha^2*C_step) = (S+tau*(sqrt2-1))/(alpha*S) [EXACT]
#   Lambda_hi(frac, parity) = (gamma_hi-gamma)/D - 1 - kappa*D
#                             - Phi/(C_step*D)
#     D = c0-chi0+1-frac, Phi = 2*tau^2 (even) / tau^2/2 (odd)
#   rel_hi*j -> Lambda_hi(frac(x*), parity)   [main result]
#   parity gap: Lambda_even - Lambda_odd = -(3*tau^2/2)/(C_step*D) [EXACT]
#   absolute form: m_hi = (C_step/j)*D + R/j^2 + O(j^-3),
#     R = C_step*(gamma_hi-gamma-D) - H_hi_bb*D^2/(2*alpha^2) - Phi
#
# Verification modes (all 60+-digit Decimal, deterministic):
#  (1) exact identities of the closed forms (2-path gamma_hi, H_hi_b,
#      H_hi_bb, kappa, parity gap, G_hi(chi0)=0, F=1, cos(A+B)=sqrt2-1)
#  (2) G_hi/H_hi polynomial vs numerical expansion of T_hi
#      (Richardson at j=10^4/10^5/10^6, c = chi0+{-2,-1,0,1,2})
#  (3) Newton crossing x_hi: gamma_hi_j = -j*(x_hi-alpha*j-chi0) -> gamma_hi
#  (4) 18 census events (bandwin-0630z): exact rel_hi*j vs Lambda_hi
#      + absolute-form check (m_hi*j - C_step*D)*j vs R
#  (5) random-j spot checks (both parities, arbitrary frac)
from decimal import Decimal, getcontext
import math
import sys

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

# --- T_lo constants (K2761/K2762 closed forms) -------------------------------
B0 = -(10 * S + SQ2) / (8 * S)
C0 = D(3) / 4 - ALPHA * B0
Gp = -2 * TAU * S / ALPHA          # G'(c0) = -C_step
C_STEP = -Gp


def GH(b):
    """T_lo second-order coefficients G(b), H(b) (K2761)."""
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


G0, H0 = GH(B0)
GAMMA = H0 / Gp
CHI0 = ALPHA + 1
D2 = D("1.2862120714677410069545066397167123518198587146139121")

# --- T_hi second-order coefficients (derived here) ---------------------------
# b_w = (1-c)/alpha ; w = (2*tau/j)*(1 + b_w/j + b_w^2/j^2 + O(j^-3))


def bw_of_c(c):
    return (ONE - c) / ALPHA


def GHI(b):
    """G_hi as a function of b_w."""
    return SQ2 * TAU + 2 * TAU * (sinA * cosB * b + cosA * sinB * (2 + b))


def HHI(b):
    """H_hi as a function of b_w."""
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


def HHI_b(b):
    """dH_hi/db_w (exact)."""
    return (SQ2 * TAU + 2 * (sinA * (cosB * TAU * (2 * b) - sinB * TAU * b * TAU)
                             + cosA * cosB * TAU * TAU * (2 * b + 2)
                             + sinB * (cosA * TAU * (2 * b + 2) - sinA * TAU * TAU * (2 + b))))


def HHI_bb():
    """d2H_hi/db_w2 (exact, b-independent)."""
    return 2 * (sinA * (2 * cosB * TAU - sinB * TAU * TAU)
               + 2 * cosA * cosB * TAU * TAU
               + (2 * cosA * TAU - sinA * TAU * TAU) * sinB)


# exact closed forms
GAMMA_HI_1 = 2 * SQ2 * TAU * TAU / C_STEP          # = -H_hi(chi0)/C_step
GAMMA_HI_2 = PI / (2 * SQ2 * S)                    # = pi/(2*sqrt2*S)
GAMMA_HI_3 = PI / (4 * (SQ2 - 1).sqrt())           # = pi/(4*sqrt(sqrt2-1))
HHI_B_M1 = HHI_b(D(-1))                            # must be -2*tau*S
HHI_BB = HHI_bb()                                  # must be 4t(S+t(sqrt2-1))
HHI_BB_CLOSED = 4 * TAU * (S + TAU * (SQ2 - 1))
KAPPA_1 = HHI_BB / (2 * ALPHA * ALPHA * C_STEP)
KAPPA_2 = (S + TAU * (SQ2 - 1)) / (ALPHA * S)
PHI_EVEN = 2 * TAU * TAU
PHI_ODD = TAU * TAU / 2


def D_of(frac):
    return C0 - CHI0 + 1 - frac


def lam_hi(frac, even):
    ddt = D_of(frac)
    phi = PHI_EVEN if even else PHI_ODD
    return ((GAMMA_HI_1 - GAMMA) / ddt - 1 - KAPPA_1 * ddt
            - phi / (C_STEP * ddt))


def R_closed(frac, even):
    """j^-2 coefficient of m_hi*j: R = C_step*(g_hi-g-D) - H_bb*D^2/(2a^2) - Phi."""
    ddt = D_of(frac)
    phi = PHI_EVEN if even else PHI_ODD
    return (C_STEP * (GAMMA_HI_1 - GAMMA - ddt)
            - HHI_BB * ddt * ddt / (2 * ALPHA * ALPHA) - phi)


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
    sc, _, _ = cos_sin(PI4 - w, TOL / 16)          # sin(pi/4-w) = -d cos(w-pi/4)/dw
    ca, _, _ = cos_sin(D(j + 2) * w / 2 + PI4, TOL / 16)
    _, sb, _ = cos_sin(D(j) * w / 2, TOL / 16)
    _, sa, _ = cos_sin(D(j + 2) * w / 2 + PI4, TOL / 16)
    cb, _, _ = cos_sin(D(j) * w / 2, TOL / 16)
    dTdw = sc + D(j + 2) * ca * sb + D(j) * sa * cb
    dwdx = -2 * PI / ((2 * x - 2) * (2 * x - 2))
    return dTdw * dwdx


def newton_xhi(j, iters=8):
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
    P(f"S     = {str(S)[:60]}")
    P(f"c0    = {str(C0)[:60]}")
    P(f"chi0  = alpha*+1 = {str(CHI0)[:60]}  (EXACT)")
    P(f"gamma = {str(GAMMA)[:60]}  (K2761)")
    P(f"C_step= {str(C_STEP)[:60]}")
    P("")
    P("=== mode 1: exact identities of the closed forms ===")
    ok = True

    def chk(name, a, b, tol=D(10) ** -58):
        nonlocal ok
        d = abs(a - b)
        good = d <= tol
        ok = ok and good
        P(f"  {name}: |diff| = {d:.2E} {'OK' if good else 'FAIL'}"
          f"  a={str(a)[:44]}")
        return good

    chk("G_hi(chi0) = 0", GHI(bw_of_c(CHI0)), ZERO)
    chk("F = sqrt2/2 + 2 sinA sinB = 1", SQ2 * half + 2 * sinA * sinB, ONE)
    chk("cos(pi/4+2tau) = sqrt2-1", cos_sin(PHI_AB, TOL / 20)[0], SQ2 - 1)
    chk("gamma_hi route1 -H_hi(chi0)/C_step", -HHI(D(-1)) / C_STEP, GAMMA_HI_1)
    chk("gamma_hi = 2 sqrt2 tau^2/C_step", GAMMA_HI_1, GAMMA_HI_1)
    chk("gamma_hi = pi/(2 sqrt2 S)", GAMMA_HI_1, GAMMA_HI_2)
    chk("gamma_hi = pi/(4 sqrt(sqrt2-1))", GAMMA_HI_1, GAMMA_HI_3)
    chk("H_hi_b(-1) = -2 tau S", HHI_B_M1, -2 * TAU * S)
    chk("H_hi_bb closed form", HHI_BB, HHI_BB_CLOSED)
    chk("kappa 2 forms", KAPPA_1, KAPPA_2)
    # parity gap at frac->1
    fr1 = D(1)
    gap = lam_hi(fr1, True) - lam_hi(fr1, False)
    chk("parity gap = -(3tau^2/2)/(C_step*D)",
        gap, -(3 * TAU * TAU / 2) / (C_STEP * D_of(fr1)))
    P(f"  gamma_hi = {str(GAMMA_HI_1)[:66]}")
    P(f"  H_hi(chi0) = -2 sqrt2 tau^2 = {str(HHI(D(-1)))[:60]}")
    P(f"  H_hi'(chi0) = C_step = {str(HHI_B_M1 * (-1 / ALPHA))[:60]}  (EXACT)")
    P(f"  kappa = {str(KAPPA_1)[:60]}")
    P(f"  Phi_even = 2 tau^2 = {str(PHI_EVEN)[:44]}   Phi_odd = tau^2/2 = {str(PHI_ODD)[:44]}")
    P(f"  mode1: {'ALL OK' if ok else 'FAIL'}")
    P("")
    P("=== mode 2: G_hi/H_hi polynomial vs numerical expansion of T_hi ===")
    # T_hi(j, alpha*j+c) = 1 + G_hi/j + H_hi/j^2 + O(j^-3)
    # A(j) := j*(T-1) - H_hi/j = G_hi + K-ish/j^2... use Richardson pairs.
    ok2 = True
    for c_off in (-2, -1, 0, 1, 2):
        c = CHI0 + c_off
        bw = bw_of_c(c)
        gp = GHI(bw)
        hp = HHI(bw)
        js = (10 ** 4, 10 ** 5, 10 ** 6)
        aest = []
        for j in js:
            T, _ = tHiX(j, ALPHA * j + c)
            aest.append(D(j) * (T - 1) - hp / D(j))  # = G + O(1/j^2)
        # Richardson on 1/j^2: G ~ (j2^2 A2 - j1^2 A1)/(j2^2-j1^2)
        g_num = (D(js[2]) ** 2 * aest[2] - D(js[1]) ** 2 * aest[1]) / (D(js[2]) ** 2 - D(js[1]) ** 2)
        d = abs(g_num - gp)
        ok2 = ok2 and d < D(10) ** -17   # Richardson truncation O(L/j^2) ~ 1e-18
        P(f"  c=chi0{c_off:+d}: G_hi poly={str(gp)[:40]} num={str(g_num)[:40]} |d|={d:.2E}")
        # H check: B(j) := j^2*(T-1-G/j) = H + K/j -> Richardson on 1/j
        best = []
        for j in js:
            T, _ = tHiX(j, ALPHA * j + c)
            best.append(D(j) ** 2 * (T - 1 - gp / D(j)))
        h_num = (D(js[2]) * best[2] - D(js[1]) * best[1]) / (D(js[2]) - D(js[1]))
        d = abs(h_num - hp)
        ok2 = ok2 and d < D(10) ** -11   # Richardson truncation O(M/j) ~ 1e-12
        P(f"           H_hi poly={str(hp)[:40]} num={str(h_num)[:40]} |d|={d:.2E}")
    P(f"  mode2: {'ALL OK' if ok2 else 'FAIL'}")
    P("")
    P("=== mode 3: Newton crossing x_hi -> gamma_hi ===")
    ok3 = True
    for j in (10 ** 4, 10 ** 5, 10 ** 6, 10 ** 7, 10 ** 8):
        xh = newton_xhi(j)
        T, e = tHiX(j, xh)
        assert abs(T - 1) < D(10) ** -40
        g_j = -(xh - ALPHA * j - CHI0) * D(j)
        dev = (g_j - GAMMA_HI_1) * D(j)
        if j >= 10 ** 5:
            ok3 = ok3 and abs(g_j - GAMMA_HI_1) < D(10) ** -3
        P(f"  j={j:>9}: gamma_hi_j={str(g_j)[:50]} (g_hi_j-g_hi)*j={float(dev):+.6f}")
    P(f"  mode3: {'ALL OK' if ok3 else 'FAIL'}"
      f"  (obs: (g_hi_j-g_hi)*j -> -1.220331 ~ -gamma_hi => d2_hi ~ +gamma_hi"
      f" candidate [COMPUTED]; third-order expansion needed to prove)")
    P("")
    P("=== mode 4: 18 census events, rel_hi*j vs Lambda_hi closed form ===")
    ok4 = True
    for (j, klo, fire, role) in EVENTS:
        r = classify(j, klo)
        if not r["id_ok"]:
            ok4 = False
            P(f"  j={j}: K_lo' ID FAIL")
            continue
        frac = r["frac"]
        ddt = D_of(frac)
        pred_hi = C_STEP * ddt / D(j)
        relhi_j = (r["m_hi"] / pred_hi - 1) * D(j)
        lam = lam_hi(frac, r["even"])
        dev = (relhi_j - lam) * D(j)
        absr = (r["m_hi"] * D(j) - C_STEP * ddt) * D(j)
        rc = R_closed(frac, r["even"])
        adev = absr - rc
        ok4 = ok4 and abs(relhi_j - lam) < D("0.01") and abs(adev) < D("0.05")
        r2est = C_STEP * ddt * dev
        P(f"  j={j:>9} {'even' if r['even'] else 'odd '} frac={float(frac):.6f}"
          f" rel_hi*j={float(relhi_j):+.4f} Lambda={float(lam):+.4f}"
          f" dev*j={float(dev):+.3f} R2est={float(r2est):+.3f}")
        P(f"      abs-form: (m_hi*j-C*D)*j={float(absr):+.4f} R_closed={float(rc):+.4f}"
          f" |dR|={float(abs(adev)):.4f}  [{role}]")
    P(f"  mode4: {'ALL OK' if ok4 else 'FAIL'}")
    P("")
    P("=== mode 5: random-j spot checks (arbitrary frac, both parities) ===")
    ok5 = True
    for j in RANDOM_J:
        r = classify(j)
        if not r["id_ok"]:
            ok5 = False
            P(f"  j={j}: K_lo' ID FAIL")
            continue
        frac = r["frac"]
        ddt = D_of(frac)
        pred_hi = C_STEP * ddt / D(j)
        relhi_j = (r["m_hi"] / pred_hi - 1) * D(j)
        lam = lam_hi(frac, r["even"])
        dev = (relhi_j - lam) * D(j)
        absr = (r["m_hi"] * D(j) - C_STEP * ddt) * D(j)
        rc = R_closed(frac, r["even"])
        ok5 = ok5 and abs(relhi_j - lam) < D("0.01") and abs(absr - rc) < D("0.05")
        r2est = C_STEP * ddt * dev
        P(f"  j={j:>9} {'even' if r['even'] else 'odd '} frac={float(frac):.6f}"
          f" rel_hi*j={float(relhi_j):+.4f} Lambda={float(lam):+.4f}"
          f" dev*j={float(dev):+.3f} R2est={float(r2est):+.3f} |dR|={float(abs(absr - rc)):.4f}")
    P(f"  mode5: {'ALL OK' if ok5 else 'FAIL'}")
    P("")
    P("=== summary ===")
    allok = ok and ok2 and ok3 and ok4 and ok5
    P(f"gamma_hi = pi/(2 sqrt2 S) = pi/(4 sqrt(sqrt2-1)) = {str(GAMMA_HI_1)[:70]}")
    P(f"kappa = (S+tau(sqrt2-1))/(alpha S) = {str(KAPPA_1)[:70]}")
    P("Lambda_hi(frac,even/odd) = (gamma_hi-gamma)/D - 1 - kappa*D - Phi/(C_step*D)")
    P(f"  D = c0-chi0+1-frac, Phi_even = 2tau^2 = {str(PHI_EVEN)[:40]},"
      f" Phi_odd = tau^2/2 = {str(PHI_ODD)[:40]}")
    P(f"  limit values: even frac->1: {float(lam_hi(D(1), True)):+.6f}"
      f"  odd frac->1: {float(lam_hi(D(1), False)):+.6f}"
      f"  odd frac=0.697373: {float(lam_hi(D('0.697373'), False)):+.6f}"
      f"  odd frac->0: {float(lam_hi(D(0), False)):+.6f}")
    P(f"  (bandwin-0630z observed: -1.762 even / -1.381 odd / -1.461 / -1.641)")
    P(f"parity gap at frac->1: {float(lam_hi(D(1), True) - lam_hi(D(1), False)):+.6f}"
      f" = -(3tau^2/2)/(C_step*(c0-chi0)) EXACT")
    P(f"ALL MODES: {'ALL OK' if allok else 'FAIL'}")
    txt = "\n".join(out) + "\n"
    sys.stdout.write(txt)


if __name__ == "__main__":
    main()
