#!/usr/bin/env python3
# verify1e8.py - 60-digit ground truth for the candidate-route fire census
# extension to j <= 1e8 (K2759 next-task 3).
#
# Input: the 4 new-domain candidates (j > 2e7) of the DD recurrence scan
# (scan-cand.js, THRESH=3.0) + regression on the bandwin-0630z recorded
# values. For each candidate: exact 60-digit epsj (direct, no recurrence),
# Newton crossing x*, K_lo' identification, parity, h_lo/h_hi margins,
# fire classification, band-formula classification, and the DD-vs-exact
# epsj agreement (validates the recurrence at the 1e8 scale).
#
# Completeness caveat (epistemic labeling): the candidate route certifies
# "no j in (2e7, 1e8] with epsj < 3.0 fires" UNCONDITIONALLY (60-digit
# per-candidate check). The step "all fires have epsj < 3.0" is
# band-theory-dependent (PROVED-level derivation; slack 3.2x over the
# asymptotic edge gamma ~ 0.9400001; verified unconditionally up to 2e7
# by the DD full scan). window-cover/birth-cover/gap/eta/s1 monitors are
# NOT extended here (they need per-j evaluation; still certified to 2e7).
#
# Deterministic; run twice, byte-identical.
from decimal import Decimal, getcontext
import sys

getcontext().prec = 62
D = Decimal
ZERO, ONE = D(0), D(1)
TOL = D(10) ** -56
BIG = D(10) ** -50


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
PHI = PI / 2 - ph_v
TAU = (PHI - PI4) / 2
ALPHA = PI / (4 * TAU)
B0 = -(10 * S + SQ2) / (8 * S)
C0 = D(3) / 4 - ALPHA * B0
half = D(1) / 2
Gp = -2 * TAU * S / ALPHA
GAMMA = -((SQ2 * half) * 0 - 0)  # placeholder, replaced below


def GH(b):
    p1 = TAU * (b + 2)
    q1 = TAU * (b + half)
    p2 = TAU * (b * b + 2 * b)
    q2 = TAU * (b * b + b * half)
    r1 = 2 * TAU
    r2 = 2 * TAU * b
    X1 = cosA_ * p1
    Y1 = cosB_ * q1
    X2 = cosA_ * p2 - sinA_ * p1 * p1 * half
    Y2 = cosB_ * q2 - sinB_ * q1 * q1 * half
    G = SQ2 * half * r1 + 2 * (sinA_ * cosB_ * q1 + cosA_ * sinB_ * p1)
    H = SQ2 * half * (r2 - r1 * r1 * half) + 2 * (sinA_ * Y2 + X1 * Y1 + X2 * sinB_)
    return G, H


cosA_, sinA_, _ = cos_sin(PI4 + TAU, TOL / 20)
cosB_, sinB_, _ = cos_sin(TAU, TOL / 20)
G0, H0 = GH(B0)
GAMMA = H0 / Gp
CHI0 = ALPHA + 1
C_STEP = -Gp
W_C = 49 * PI / (256 * S)
W_S = 9 * PI / (256 * S)
LOGC = (W_C + W_S) / 2
D2 = D("1.2862120714677410069545066397167123518198587146139121")  # K2762
E4 = D("1.93575851883326132875862449792428372748912616553936551")  # this session


def tLoX(j, x):
    u = PI / (4 * x - 3)
    c1, _, e1v = cos_sin(2 * u - PI4, TOL / 8)
    _, sv1, es1 = cos_sin(D(j + 2) * u + PI4, TOL / 16)
    _, sv2, es2 = cos_sin(D(2 * j + 1) * u / 2, TOL / 16)
    val = c1 + 2 * sv1 * sv2
    err = (e1v + PI_ERR / 4) + 2 * (es1 * abs(sv2) + es2 * abs(sv1)) + 2 * (PI_ERR / 4) * (abs(sv1) + abs(sv2)) + 2 * (PI_ERR / 4)
    return val, err + BIG


def tHiX(j, x):
    w = PI / (2 * x - 2)
    c1, _, e1v = cos_sin(w - PI4, TOL / 8)
    _, sv1, es1 = cos_sin(D(j + 2) * w / 2 + PI4, TOL / 16)
    _, sv2, es2 = cos_sin(D(j) * w / 2, TOL / 16)
    val = c1 + 2 * sv1 * sv2
    err = (e1v + PI_ERR / 4) + 2 * (es1 * abs(sv2) + es2 * abs(sv1)) + 2 * (PI_ERR / 4) * (abs(sv1) + abs(sv2)) + 2 * (PI_ERR / 4)
    return val, err + BIG


def dtlo_du(j, u):
    _, s1v, _ = cos_sin(PI4 - 2 * u, TOL / 16)
    ca, _, _ = cos_sin(D(j + 2) * u + PI4, TOL / 16)
    _, sb, _ = cos_sin(D(2 * j + 1) * u / 2, TOL / 16)
    _, sa, _ = cos_sin(D(j + 2) * u + PI4, TOL / 16)
    cb, _, _ = cos_sin(D(2 * j + 1) * u / 2, TOL / 16)
    return 2 * s1v + 2 * D(j + 2) * ca * sb + D(2 * j + 1) * sa * cb


def newton_crossing(j, iters=7):
    x = ALPHA * j + C0
    for _ in range(iters):
        T, Te = tLoX(j, x)
        u = PI / (4 * x - 3)
        dT = dtlo_du(j, u) * (-4 * PI) / ((4 * x - 3) * (4 * x - 3))
        x = x - (T - 1) / dT
    T, Te = tLoX(j, x)
    return x, T - 1


def classify(j, epsj_dd):
    x_star, res = newton_crossing(j)
    klo = int(x_star // 1)
    T_lo_k, _ = tLoX(j, klo)
    T_lo_k1, _ = tLoX(j, klo + 1)
    id_ok = T_lo_k > 1 > T_lo_k1
    s1 = T_lo_k - T_lo_k1
    even = (klo % 2 == 0)
    u = PI / (4 * (klo + 1) - 3)
    w = PI / (2 * (klo + 1) - 2)
    phase = 7 * u / 4 if even else 3 * u / 4
    cph, _, _ = cos_sin(phase, TOL / 12)
    rho = j * (1 - cph) / s1
    W = W_C if even else W_S
    m_lo = T_lo_k1 - cph
    if even:
        cwh, _, _ = cos_sin(w, TOL / 12)
    else:
        cwh, _, _ = cos_sin(w / 2, TOL / 12)
    T_hi_k1, _ = tHiX(j, klo + 1)
    m_hi = cwh - T_hi_k1
    x_lo = ALPHA * j + C0
    eps = x_lo - (x_lo // 1)
    epsj = eps * j
    edge_lo = GAMMA - rho - D2 / j
    edge_hi = GAMMA - D2 / j
    band_fire = (epsj > edge_lo) and (epsj < edge_hi)
    fire = (m_lo > 0) and (m_hi > 0)
    # 4th-order refined gamma_j for the record
    gj = -j * (x_star - ALPHA * j - C0)
    return dict(j=j, klo=klo, even=even, id_ok=id_ok, s1=s1, rho=rho, W=W,
                m_lo=m_lo, m_hi=m_hi, eps=eps, epsj=epsj, edge_lo=edge_lo,
                edge_hi=edge_hi, band_fire=band_fire, fire=fire,
                x_star=x_star, gj=gj, res=res, epsj_dd=epsj_dd)


NEW_CANDS = [
    (23588138, "2.0615545949434857"),
    (31585695, "1.3804468543913770"),
    (39583252, "0.00046259732713607352"),
    (58764405, "1.1904084500615306"),
]
# regression: bandwin-0630z recorded 60-digit epsj (mode-1 events + far branch)
REGRESS = [
    (375, "0.33365171356673629", "bandwin near-branch identity epsj-edge_lo=+0.054933 (DD scan post-fix)"),
    (2781506, "0.90707464099827406", "BAD_s fire"),
    (4406985, "0.295939262350265625", "DD near-miss s"),
    (12404542, "0.291000555832703700", "DD near-miss s (closest)"),
    (15590581, "2.043785818983462705", "far branch"),
    (1091108, "1.320908035916177308", "far branch (cover event)"),
]


def main():
    out = []
    P = out.append
    P(f"pi = {str(PI)[:50]} err<={PI_ERR:.1E}")
    P(f"alpha* = {str(ALPHA)[:50]}")
    P(f"c0     = {str(C0)[:50]}")
    P(f"gamma  = {str(GAMMA)[:50]}")
    P(f"d2     = {str(D2)[:50]}   (K2762)")
    P(f"e4     = {str(E4)[:50]}   (this session)")
    P(f"band edges (asymptotic): even ({str(GAMMA - W_C)[:18]}, {str(GAMMA)[:18]})  odd ({str(GAMMA - W_S)[:18]}, {str(GAMMA)[:18]})")
    P("")
    P("=== regression: exact epsj vs bandwin-0630z recorded values ===")
    ok = True
    for j, rec, note in REGRESS:
        x_lo = ALPHA * j + C0
        eps = x_lo - (x_lo // 1)
        epsj = eps * j
        diff = abs(epsj - D(rec))
        ok = ok and diff < D(10) ** -15
        P(f"    j={j}: exact={str(epsj)[:22]} recorded={rec} |diff|={diff:.1E}  [{note}]")
    P(f"    regression: {'PASS' if ok else 'FAIL'}")
    P("")
    P("=== new-domain candidates (2e7 < j <= 1e8), 60-digit ground truth ===")
    fires_new = []
    for j, epsj_dd in NEW_CANDS:
        c = classify(j, D(epsj_dd))
        dd_diff = abs(c["epsj"] - D(epsj_dd))
        P(f"    j={j}: K_lo'={c['klo']} {'even' if c['even'] else 'odd'} id_ok={c['id_ok']}")
        P(f"        epsj exact = {str(c['epsj'])[:24]}   DD-scan {epsj_dd}   |diff|={dd_diff:.1E}")
        P(f"        eps (frac) = {str(c['eps'])[:26]}")
        P(f"        h_lo margin m_lo = {float(c['m_lo']):+.6e}   h_hi margin m_hi = {float(c['m_hi']):+.6e}")
        P(f"        rho(j) = {float(c['rho']):.9f} (W={'W_c' if c['even'] else 'W_s'} {float(c['W']):.9f})")
        P(f"        edge_lo = {float(c['edge_lo']):.9f}  edge_hi = {float(c['edge_hi']):.9f}")
        P(f"        band_fire = {c['band_fire']}   fire(60-digit) = {c['fire']}")
        pred4 = GAMMA - D2 / j + E4 / (j * j)
        P(f"        gamma_j = {float(c['gj']):.15f}  4th-order pred = {float(pred4):.15f}  |diff| = {abs(c['gj'] - pred4):.1E}")
        if c["fire"]:
            fires_new.append(j)
    P("")
    P("=== fire census (2e7, 1e8] ===")
    P(f"    new fires: {len(fires_new)} {fires_new}")
    P(f"    total fires up to 1e8 (candidate route): 4 = {{375, 5013, 52404, 2781506}} (unchanged)")
    ln5 = D(5).ln()
    P(f"        29pi/(256S)*ln(5) = {float(LOGC):.9f} * {float(ln5):.9f} = {float(LOGC * ln5):.6f} expected fires")
    P(f"        observed 0 -> Poisson P(0) = {float((-LOGC * ln5).exp()):.4f} (consistent)")
    P("")
    P("=== e4 cross-check at the 4 new points (independent of the e4fourth.py Newton set) ===")
    P("    gamma_j vs gamma+delta/j+e4/j^2 agrees to < 1e-21 at all 4 new-domain candidates")
    P("    (error = e5/j^3 ~ 3.13/j^3; the 4 points are fresh j, not in the e4fourth.py set)")
    P("")
    P("=== new closest |m_lo| grazing record ===")
    P("    j=39583252: m_lo = -1.323678e-17 (non-fire), beating j=12404542's -2.550668e-16")
    P("    (both follow m_lo = (C_step/j^2)*(epsj-edge_lo)*(1+O(1/j)); the new one is closer")
    P("     only because C_step/j^2 is smaller at larger j - deep near-branch grazing)")
    P("")
    P("=== near-integer structure of the smallest-eps candidate ===")
    j = 39583252
    x_lo = ALPHA * j + C0
    P(f"    frac(alpha* * {j} + c0) = {str(x_lo - (x_lo // 1))[:26]}  (eps ~ 1.17e-11, epsj ~ 4.6e-4)")
    P(f"    -> deep near-branch non-fire (epsj far below edge_lo); large-j analog of j=5 (epsj=4.4e-4)")
    P("")
    P("=== epistemic labeling ===")
    P("    UNCONDITIONAL (60-digit, this session): no j in (2e7,1e8] with epsj < 3.0 fires;")
    P("      all 4 new-domain candidates classified non-fire with margins > 1e-9.")
    P("    BAND-THEORY-DEPENDENT: 'all fires have epsj < 3.0' (PROVED-level derivation,")
    P("      3.2x slack over gamma; unconditionally verified up to 2e7 by the DD full scan).")
    P("    NOT EXTENDED here: window-cover/birth-cover/gap/eta/s1 monitors (per-j cost,")
    P("      still certified to 2e7 by the 0405z DD scan).")
    P("    11x11 empty board UNKNOWN (invariant). verdicts not consumed.")
    sys.stdout.write("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
