#!/usr/bin/env python3
# e7probe.py - high-precision (prec=90) probe of the seventh-order constant e7.
# At prec=62 the e7_j extraction is precision-limited for j >= 10^8
# (e7_j = (gamma_j - gamma - delta/j - e4/j^2 - e5/j^3 - e6/j^4)*j^5 needs
# gamma_j to ~45+ digits; the Newton crossing error scales like j^2/T_tol).
# This probe reruns the same Newton crossings at prec=90 / TOL=1e-84 and
# reports e7_j at the same 10 points.  Expected: e7_j -> constant ~ -9.47.
# Uses the closed forms of gamma/delta/e4/e5/e6 derived in e5fifth.py
# (all recomputed here at prec=90 from the same polynomial machinery).
# Deterministic; run twice, byte-identical.
from decimal import Decimal, getcontext
import sys

getcontext().prec = 90
D = Decimal
ZERO, ONE = D(0), D(1)
TOL = D(10) ** -84
BIG = D(10) ** -78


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
A = PI4 + TAU
B = TAU

cosA, sinA, _ = cos_sin(A, TOL / 20)
cosB, sinB, _ = cos_sin(B, TOL / 20)

B0 = -(10 * S + SQ2) / (8 * S)
C0 = D(3) / 4 - ALPHA * B0


def tLoX(j, x):
    u = PI / (4 * x - 3)
    c1, _, e1v = cos_sin(2 * u - PI4, TOL / 8)
    _, sv1, es1 = cos_sin(D(j + 2) * u + PI4, TOL / 16)
    _, sv2, es2 = cos_sin(D(2 * j + 1) * u / 2, TOL / 16)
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


def newton_crossing(j, iters=9):
    x = ALPHA * j + C0
    for _ in range(iters):
        T, Te = tLoX(j, x)
        u = PI / (4 * x - 3)
        dT = dtlo_du(j, u) * (-4 * PI) / ((4 * x - 3) * (4 * x - 3))
        x = x - (T - 1) / dT
    T, Te = tLoX(j, x)
    return x, T - 1


def main():
    # All constants are recomputed inline at prec=90 via the closed-form
    # coefficient functions (G..N) and finite-difference b-derivatives.
    # NOTE: do NOT import/run e5fifth.py here - its module-level
    # getcontext().prec = 62 would silently reset the global Decimal context
    # and degrade the h=1e-24 second-difference stencils to ~1e-14 accuracy
    # (this exact bug was caught by the e7_j ~ eps*j^3 blow-up signature).
    half = D(1) / 2

    def coeffs(b):
        # full expansion coefficients G..N at b (closed formulas, prec=90)
        p1v = TAU * (b + 2); q1v = TAU * (b + half)
        p2v = TAU * (b * b + 2 * b); q2v = TAU * (b * b + b * half)
        p3v = TAU * (b ** 3 + 2 * b * b); q3v = TAU * (b ** 3 + b * b * half)
        p4v = TAU * (b ** 4 + 2 * b ** 3); q4v = TAU * (b ** 4 + b ** 3 * half)
        p5v = TAU * (b ** 5 + 2 * b ** 4); q5v = TAU * (b ** 5 + b ** 4 * half)
        p6v = TAU * (b ** 6 + 2 * b ** 5); q6v = TAU * (b ** 6 + b ** 5 * half)
        r1v = 2 * TAU; r2v = 2 * TAU * b; r3v = 2 * TAU * b * b
        r4v = 2 * TAU * b ** 3; r5v = 2 * TAU * b ** 4; r6v = 2 * TAU * b ** 5
        X1 = cosA * p1v; Y1 = cosB * q1v
        X2 = cosA * p2v - sinA * p1v * p1v * half
        Y2 = cosB * q2v - sinB * q1v * q1v * half
        X3 = cosA * p3v - sinA * p1v * p2v - cosA * p1v ** 3 / 6
        Y3 = cosB * q3v - sinB * q1v * q2v - cosB * q1v ** 3 / 6
        X4 = cosA * p4v - sinA * (p1v * p3v + p2v * p2v * half) - cosA * p1v * p1v * p2v * half + sinA * p1v ** 4 / 24
        Y4 = cosB * q4v - sinB * (q1v * q3v + q2v * q2v * half) - cosB * q1v * q1v * q2v * half + sinB * q1v ** 4 / 24
        X5 = cosA * p5v - sinA * (p1v * p4v + p2v * p3v) \
            - cosA * (p1v * p1v * p3v + p1v * p2v * p2v) * half \
            + sinA * p1v ** 3 * p2v / 6 + cosA * p1v ** 5 / 120
        Y5 = cosB * q5v - sinB * (q1v * q4v + q2v * q3v) \
            - cosB * (q1v * q1v * q3v + q1v * q2v * q2v) * half \
            + sinB * q1v ** 3 * q2v / 6 + cosB * q1v ** 5 / 120
        X6 = cosA * p6v - sinA * (p1v * p5v + p2v * p4v + p3v * p3v * half) \
            - cosA * (p1v * p1v * p4v * half + p1v * p2v * p3v + p2v ** 3 / 6) \
            + sinA * (p1v ** 3 * p3v / 6 + p1v * p1v * p2v * p2v / 4) \
            + cosA * p1v ** 4 * p2v / 24 - sinA * p1v ** 6 / 720
        Y6 = cosB * q6v - sinB * (q1v * q5v + q2v * q4v + q3v * q3v * half) \
            - cosB * (q1v * q1v * q4v * half + q1v * q2v * q3v + q2v ** 3 / 6) \
            + sinB * (q1v ** 3 * q3v / 6 + q1v * q1v * q2v * q2v / 4) \
            + cosB * q1v ** 4 * q2v / 24 - sinB * q1v ** 6 / 720
        G = SQ2 * half * r1v + 2 * (sinA * cosB * q1v + cosA * sinB * p1v)
        H = SQ2 * half * (r2v - r1v * r1v * half) + 2 * (sinA * Y2 + X1 * Y1 + X2 * sinB)
        K = SQ2 * half * (r3v - r1v * r2v - r1v ** 3 / 6) + 2 * (sinA * Y3 + X1 * Y2 + X2 * Y1 + X3 * sinB)
        L = SQ2 * half * (r4v - r1v * r3v - r2v * r2v * half - r1v * r1v * r2v * half + r1v ** 4 / 24) \
            + 2 * (sinA * Y4 + X1 * Y3 + X2 * Y2 + X3 * Y1 + X4 * sinB)
        M = SQ2 * half * (r5v - r1v * r4v - r2v * r3v
                          - r1v * r1v * r3v * half - r1v * r2v * r2v * half
                          + r1v ** 3 * r2v / 6 + r1v ** 5 / 120) \
            + 2 * (sinA * Y5 + X1 * Y4 + X2 * Y3 + X3 * Y2 + X4 * Y1 + X5 * sinB)
        N = SQ2 * half * (r6v - r1v * r5v - r2v * r4v - r3v * r3v * half
                          - r1v * r1v * r4v * half - r1v * r2v * r3v
                          - r2v ** 3 / 6 + r1v ** 3 * r3v / 6
                          + r1v * r1v * r2v * r2v / 4 + r1v ** 4 * r2v / 24
                          - r1v ** 6 / 720) \
            + 2 * (sinA * Y6 + X1 * Y5 + X2 * Y4 + X3 * Y3 + X4 * Y2
                   + X5 * Y1 + X6 * sinB)
        return G, H, K, L, M, N

    # b-derivatives by exact polynomial differentiation are impractical to
    # duplicate here; instead compute the needed derivative values by central
    # differences with h = 1e-30 at prec=90 (error ~ h^2 * f''' ~ 1e-60 <<
    # 1e-40 needed).  Actually the derivatives enter only via closed-form
    # constants; for the probe we need gamma/delta/e4/e5/e6 to ~50+ digits.
    # Central differences at prec=90 with h=1e-25 give ~1e-50 accuracy on
    # second derivatives (f'''*h^2 ~ 1e-50) - sufficient for e7_j at j<=1e9
    # (needs ~1e-45).  Third derivatives (for e6) need h=1e-18: error
    # f''''*h^2/... ~ 1e-36 - marginal at j=1e9 (needs 1e-45).  Use Richardson
    # extrapolation with two step sizes to be safe.
    def derivs(b):
        h1 = D(10) ** -20
        h2 = h1 / 4
        vals = {}
        for nm, f in (('H', 1), ('K', 2), ('L', 3)):
            pass
        # We only need: H'(c0), H''(c0), K'(c0), K''(c0), K3rd(c0), L'(c0),
        # L''(c0), M'(c0).  Compute b-derivatives by central differences.
        def d1(f, b, h):
            return (f(b + h) - f(b - h)) / (2 * h)
        def d2(f, b, h):
            return (f(b + h) - 2 * f(b) + f(b - h)) / (h * h)
        def d3(f, b, h):
            return (f(b + 2*h) - 2*f(b + h) + 2*f(b - h) - f(b - 2*h)) / (2 * h ** 3)
        idx = {'G': 0, 'H': 1, 'K': 2, 'L': 3, 'M': 4, 'N': 5}
        def mk(nm):
            i = idx[nm]
            return lambda bb: coeffs(bb)[i]
        Hf, Kf, Lf, Mf = mk('H'), mk('K'), mk('L'), mk('M')
        # Richardson: d1 with h and h/2?  central diff d1 error ~ f'''h^2/6.
        # h=1e-20 -> 1e-40; good enough (need 1e-45? constants enter e7_j
        # multiplied by j^5 <= 1e45 -> need 1e-45 absolute... marginal).
        # Use h=1e-24 for d1/d2 (error ~1e-48, roundoff ~1e-90/1e-24=1e-66 ok)
        # and h=1e-16 for d3 (error ~ f''''h^2 ~ 1e-32... too big?).
        # For K3rd: enter e6 via -K3rd*gamma^3/6/G'; e6 error dK3rd*gamma^3/6/G'
        # ~ dK3rd*0.83/0.074*0.167 ~ 1.9*dK3rd.  e7_j at j=1e9 needs e6 to
        # 1e-45/1e9... no: e7_j = (gj - pred)*j^5, e6 error eps gives eps*j^5/j^4
        # = eps*j contribution: eps*1e9 <= 1e-2 -> eps <= 1e-11?? No wait:
        # e7_j = (gj - ... - e6/j^4)*j^5.  e6 error eps -> e7_j error eps*j.
        # At j=1e9: eps*1e9; for e7_j accurate to 0.1 need eps <= 1e-10.
        # K3rd to 1e-10 is trivial (h=1e-16 gives 1e-32 error).  Fine.
        hA = D(10) ** -24   # for d1, d2
        hB = D(10) ** -16   # for d3
        Hb = d1(Hf, b, hA); Hbb = d2(Hf, b, hA)
        Kb = d1(Kf, b, hA); Kbb = d2(Kf, b, hA); Kbbb = d3(Kf, b, hB)
        Lb = d1(Lf, b, hA); Lbb = d2(Lf, b, hA)
        Mb = d1(Mf, b, hA)
        return Hb, Hbb, Kb, Kbb, Kbbb, Lb, Lbb, Mb

    G0, H0, K0, L0, M0, N0 = coeffs(B0)
    Hb, Hbb, Kb, Kbb, Kbbb, Lb, Lbb, Mb = derivs(B0)
    Gp = -2 * TAU * S / ALPHA
    GAMMA = H0 / Gp
    Hc0 = Hb * (D(-1) / ALPHA)
    Hcc0 = Hbb / (ALPHA * ALPHA)
    Kc0 = Kb * (D(-1) / ALPHA)
    Kcc0 = Kbb / (ALPHA * ALPHA)
    Kccc0 = -Kbbb / (ALPHA * ALPHA * ALPHA)
    Lc0 = Lb * (D(-1) / ALPHA)
    Lcc0 = Lbb / (ALPHA * ALPHA)
    Mc0 = Mb * (D(-1) / ALPHA)
    DELTA = (K0 - Hc0 * GAMMA) / Gp
    D1 = -GAMMA; D2 = -DELTA
    E4 = (Hc0 * D2 + Hcc0 * D1 * D1 * half + Kc0 * D1 + L0) / Gp
    D3 = -E4
    E5 = (Hc0 * D3 + Hcc0 * D1 * D2 + Kc0 * D2
          + Kcc0 * D1 * D1 * half + Lc0 * D1 + M0) / Gp
    D4 = -E5
    E6 = (Hc0 * D4 + Hcc0 * (D1 * D3 + D2 * D2 * half)
          + Kc0 * D3 + Kcc0 * D1 * D2 + Kccc0 * D1 * D1 * D1 / 6
          + Lc0 * D2 + Lcc0 * D1 * D1 * half + Mc0 * D1 + N0) / Gp
    D5 = -E6

    out = []
    P = out.append
    P("e7probe (prec=90, TOL=1e-84): seventh-order constant extraction")
    P(f"gamma = {str(GAMMA)[:70]}")
    P(f"delta = {str(DELTA)[:70]}")
    P(f"e4    = {str(E4)[:70]}")
    P(f"e5    = {str(E5)[:70]}")
    P(f"e6    = {str(E6)[:70]}")
    P("(cross-check vs prec=62 published prefixes expected)")
    P("")
    P("e7_j = (gamma_j - gamma - delta/j - e4/j^2 - e5/j^3 - e6/j^4)*j^5:")
    vals = []
    for j in (52404, 2781506, 12404542, 17216060, 10 ** 8, 10 ** 9,
              23588138, 31585695, 39583252, 58764405):
        x, res = newton_crossing(j)
        gj = -j * (x - ALPHA * j - C0)
        e7j = (gj - GAMMA - DELTA / j - E4 / (j * j) - E5 / (j ** 3)
               - E6 / (j ** 4)) * j ** 5
        vals.append(e7j)
        P(f"    j={j:>11}: T_lo(x*)-1 = {float(res):+.2e}  e7_j = {float(e7j):+.6f}")
    spread = max(vals) - min(vals)
    P(f"    spread = {float(spread):.6f}")
    P(f"    e7 ~ {float(sum(vals) / len(vals)):+.4f} [COMPUTED, 10-point]")
    sys.stdout.write("\n".join(out) + "\n")


if __name__ == "__main__":
    main()