#!/usr/bin/env python3
# e4fourth.py - closed form of the fourth-order crossing constant e4 in
#   x*(j) = alpha* j + c0 - gamma/j + d2/j^2 + d3/j^3 + O(j^-4),
#   gamma_j := -j (x* - alpha* j - c0) = gamma + delta/j + e4/j^2 + O(j^-3)
# (K2762 next-task 1; K2762 measured e4 ~= +1.9358 at 6 points.)
#
# Derivation. Fourth-order expansion of T_lo(j, alpha j + c), uniform on
# compact c (all remainders explicit Taylor of sin/cos, |eps| = O(1/j)):
#
#   T_lo(j, alpha j + c) = F + G(c)/j + H(c)/j^2 + K(c)/j^3 + L(c)/j^4 + O(j^-5)
#
# with (b = (3-4c)/(4 alpha), tau = t*, A = pi/4+tau, B = tau):
#   u   = tau/j + tau b/j^2 + tau b^2/j^3 + tau b^3/j^4 + O(j^-5)
#   2u  = r1/j + ... + r4/j^4   r1 = 2 tau, r2 = 2 tau b, r3 = 2 tau b^2,
#                               r4 = 2 tau b^3
#   (j+2)u    = tau + p1/j + ... + p4/j^4
#              p4 = tau(b^4+2b^3)
#   (2j+1)u/2 = tau + q1/j + ... + q4/j^4
#              q4 = tau(b^4+b^3/2)
# and (fourth-order Taylor of sin(x0+eps), cos(2u-pi/4) = (sqrt2/2)(cos2u+sin2u)):
#   a4 = cA p4 - sA(p1 p3 + p2^2/2) - cA p1^2 p2/2 + sA p1^4/24
#   b4 = cB q4 - sB(q1 q3 + q2^2/2) - cB q1^2 q2/2 + sB q1^4/24
#   cos(2u-pi/4) j^-4 coeff: (sqrt2/2)(r4 - r1 r3 - r2^2/2 - r1^2 r2/2 + r1^4/24)
#   L = (sqrt2/2)(r4 - r1 r3 - r2^2/2 - r1^2 r2/2 + r1^4/24)
#       + 2 (sA b4 + a1 b3 + a2 b2 + a3 b1 + a4 sB)
#
# Crossing x*(j): T_lo(j, x*) = 1.  With c = c0 + d (G(c0)=0, F=1) and
# d = d1/j + d2/j^2 + d3/j^3 + O(j^-4), using G linear in c (G''=0), H
# quadratic in c, K cubic in c, L quartic:
#   0 = G' d/j + (H(c0) + H' d + H'' d^2/2)/j^2
#       + (K(c0) + K' d + ...)/j^3 + (L(c0) + L' d + ...)/j^4 + O(j^-5)
#   j^-2: G' d1 + H(c0) = 0                    d1 = -gamma      [K2761]
#   j^-3: G' d2 + H'(c0) d1 + K(c0) = 0        d2 = -delta      [K2762]
#   j^-4: G' d3 + H'(c0) d2 + H''(c0) d1^2/2 + K'(c0) d1 + L(c0) = 0
#   => e4 := -d3 = (-H'(c0) delta + H''(c0) gamma^2/2 - K'(c0) gamma + L(c0))/G'
#      H''(c0) = H_bb(b0)/alpha^2,  K'(c0) = -K_b(b0)/alpha,  H'(c0) = -H_b(b0)/alpha
#      G' = -2 tau S/alpha (constant).  All b-derivatives exact via
#      polynomial coefficient arithmetic (no hand-differentiation).
#
# Cross-checks:
#  (1) L poly path vs the closed-form path at b0 and b0+-1 (2 forms agree);
#      G/H/K two-path regression (delta3 baseline).
#  (2) fourth-order residual (T_lo - F - G/j - H/j^2 - K/j^3 - L/j^4)*j^5
#      = O(1) at j = 10^4, 10^5, c = c0-2, c0, c0+2 (validates L).
#  (3) 60-digit Newton crossings x*(j) at j = 52404, 2781506, 12404542,
#      17216060, 10^8, 10^9: e4_j = (gamma_j-gamma-delta/j)*j^2 -> e4 closed
#      form; fifth-order constant e5_j = (...)*j^3 reported [COMPUTED].
#  (4) K2762's recorded e4 ~= +1.9358 (6-point COMPUTED value).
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
S = (2 * SQ2 - 2).sqrt()      # sin(pi/4 + 2 t*)
Cv = SQ2 - 1                 # cos(pi/4 + 2 t*)
ph_v, ph_e = atan_taylor(Cv / S, TOL / 40)
PHI = PI / 2 - ph_v
TAU = (PHI - PI4) / 2
ALPHA = PI / (4 * TAU)
A = PI4 + TAU
B = TAU

cosA, sinA, _ = cos_sin(A, TOL / 20)
cosB, sinB, _ = cos_sin(B, TOL / 20)
F = SQ2 / 2 + 2 * sinA * sinB


def beta_of(c):
    return (D(3) - 4 * c) / (4 * ALPHA)


# ---------- exact polynomial arithmetic (coeffs[i] = coeff of b^i) ----------
def padd(*ps):
    deg = max(len(p) for p in ps)
    out = [ZERO] * deg
    for p in ps:
        for i, ci in enumerate(p):
            out[i] += ci
    return out


def pmul(p, q):
    out = [ZERO] * (len(p) + len(q) - 1)
    for i, ci in enumerate(p):
        if ci == 0:
            continue
        for k, ck in enumerate(q):
            out[i + k] += ci * ck
    return out


def pscale(p, lam):
    return [lam * ci for ci in p]


def peval(p, b):
    r = ZERO
    for ci in reversed(p):
        r = r * b + ci
    return r


def pderiv(p):
    return [D(i) * p[i] for i in range(1, len(p))] or [ZERO]


def const(x):
    return [D(x)]


VAR = [ZERO, ONE]   # b

# ---------- expansion coefficients as polynomials in b ----------
half = D(1) / 2
p1 = padd(pscale(VAR, TAU), const(2 * TAU))                       # tau(b+2)
p2 = padd(pmul(pscale(VAR, TAU), VAR), pscale(VAR, 2 * TAU))      # tau(b^2+2b)
p3 = padd(pmul(VAR, pmul(VAR, pscale(VAR, TAU))), pscale(pmul(VAR, VAR), 2 * TAU))  # tau(b^3+2b^2)
p4 = padd(pmul(pscale(VAR, TAU), pmul(VAR, pmul(VAR, VAR))),      # tau(b^4+2b^3)
          pscale(pmul(VAR, pmul(VAR, VAR)), 2 * TAU))
q1 = padd(pscale(VAR, TAU), const(TAU * half))                    # tau(b+1/2)
q2 = padd(pmul(pscale(VAR, TAU), VAR), pscale(VAR, TAU * half))   # tau(b^2+b/2)
q3 = padd(pmul(VAR, pmul(VAR, pscale(VAR, TAU))), pscale(pmul(VAR, VAR), TAU * half))  # tau(b^3+b^2/2)
q4 = padd(pmul(pscale(VAR, TAU), pmul(VAR, pmul(VAR, VAR))),      # tau(b^4+b^3/2)
          pscale(pmul(VAR, pmul(VAR, VAR)), TAU * half))
r1 = const(2 * TAU)
r2 = pscale(VAR, 2 * TAU)
r3 = pscale(pmul(VAR, VAR), 2 * TAU)
r4 = pscale(pmul(VAR, pmul(VAR, VAR)), 2 * TAU)                   # 2 tau b^3

a1 = pscale(p1, cosA)
a2 = padd(pscale(p2, cosA), pscale(pmul(p1, p1), -sinA * half))
a3 = padd(padd(pscale(p3, cosA), pscale(pmul(p1, p2), -sinA)),
          pscale(pmul(p1, pmul(p1, p1)), -cosA / 6))
a4 = padd(padd(padd(pscale(p4, cosA),
                    pscale(padd(pmul(p1, p3), pscale(pmul(p2, p2), half)), -sinA)),
               pscale(pmul(pmul(p1, p1), p2), -cosA * half)),
          pscale(pmul(pmul(p1, pmul(p1, p1)), p1), sinA / 24))
b1 = pscale(q1, cosB)
b2 = padd(pscale(q2, cosB), pscale(pmul(q1, q1), -sinB * half))
b3 = padd(padd(pscale(q3, cosB), pscale(pmul(q1, q2), -sinB)),
          pscale(pmul(q1, pmul(q1, q1)), -cosB / 6))
b4 = padd(padd(padd(pscale(q4, cosB),
                    pscale(padd(pmul(q1, q3), pscale(pmul(q2, q2), half)), -sinB)),
               pscale(pmul(pmul(q1, q1), q2), -cosB * half)),
          pscale(pmul(q1, pmul(q1, pmul(q1, q1))), sinB / 24))

G_poly = padd(pscale(r1, SQ2 * half),
              pscale(padd(pmul(const(sinA * cosB), q1), pmul(const(cosA * sinB), p1)), 2))
H_poly = padd(pscale(padd(r2, pscale(pmul(r1, r1), -half)), SQ2 * half),
              pscale(padd(padd(pmul(const(sinA), b2), pmul(a1, b1)),
                          pscale(a2, sinB)), 2))
K_poly = padd(pscale(padd(padd(r3, pscale(pmul(r1, r2), -1)),
                          pscale(pmul(r1, pmul(r1, r1)), -D(1) / 6)), SQ2 * half),
              pscale(padd(padd(padd(pmul(const(sinA), b3), pmul(a1, b2)),
                              pmul(a2, b1)), pscale(a3, sinB)), 2))
# cos(2u-pi/4) j^-4 coeff: r4 - r1 r3 - r2^2/2 - r1^2 r2/2 + r1^4/24
cos4 = padd(padd(padd(padd(r4, pscale(pmul(r1, r3), -1)),
                      pscale(pmul(r2, r2), -half)),
                 pscale(pmul(r2, pmul(r1, r1)), -half)),
            pscale(pmul(pmul(r1, pmul(r1, r1)), r1), D(1) / 24))
L_poly = padd(pscale(cos4, SQ2 * half),
              pscale(padd(padd(padd(padd(pmul(const(sinA), b4), pmul(a1, b3)),
                                    pmul(a2, b2)), pmul(a3, b1)),
                          pscale(a4, sinB)), 2))

B0 = -(10 * S + SQ2) / (8 * S)
C0 = D(3) / 4 - ALPHA * B0
G0 = peval(G_poly, B0)
H0 = peval(H_poly, B0)
K0 = peval(K_poly, B0)
L0 = peval(L_poly, B0)
Hb0 = peval(pderiv(H_poly), B0)          # dH/db at b0
Hbb0 = peval(pderiv(pderiv(H_poly)), B0) # d2H/db2 at b0
Kb0 = peval(pderiv(K_poly), B0)          # dK/db at b0
Lb0 = peval(pderiv(L_poly), B0)          # dL/db at b0 (reported)
Gp = -2 * TAU * S / ALPHA                # G'(c), constant
GAMMA = H0 / Gp
Hc0 = Hb0 * (D(-1) / ALPHA)              # H'(c0) = dH/db * db/dc
Hcc0 = Hbb0 / (ALPHA * ALPHA)            # H''(c0) = H_bb * (db/dc)^2
Kc0 = Kb0 * (D(-1) / ALPHA)              # K'(c0)
DELTA = (K0 - Hc0 * GAMMA) / Gp          # delta = (K(c0)-H'(c0)gamma)/G'(c0)
D2 = -DELTA                              # d2 (1/j^2 coeff in x*)
D1 = -GAMMA                              # d1
# e4 = -d3 = (H'd2 + H''d1^2/2 + K'd1 + L0)/G'
E4 = (Hc0 * D2 + Hcc0 * D1 * D1 * half + Kc0 * D1 + L0) / Gp


def GHL(b):
    """G(b), H(b), K(b), L(b) via the closed formulas (independent of poly path)."""
    p1v = TAU * (b + 2)
    q1v = TAU * (b + half)
    p2v = TAU * (b * b + 2 * b)
    q2v = TAU * (b * b + b * half)
    p3v = TAU * (b ** 3 + 2 * b * b)
    q3v = TAU * (b ** 3 + b * b * half)
    p4v = TAU * (b ** 4 + 2 * b ** 3)
    q4v = TAU * (b ** 4 + b ** 3 * half)
    r1v = 2 * TAU
    r2v = 2 * TAU * b
    r3v = 2 * TAU * b * b
    r4v = 2 * TAU * b ** 3
    X1 = cosA * p1v
    Y1 = cosB * q1v
    X2 = cosA * p2v - sinA * p1v * p1v * half
    Y2 = cosB * q2v - sinB * q1v * q1v * half
    X3 = cosA * p3v - sinA * p1v * p2v - cosA * p1v ** 3 / 6
    Y3 = cosB * q3v - sinB * q1v * q2v - cosB * q1v ** 3 / 6
    X4 = cosA * p4v - sinA * (p1v * p3v + p2v * p2v * half) - cosA * p1v * p1v * p2v * half + sinA * p1v ** 4 / 24
    Y4 = cosB * q4v - sinB * (q1v * q3v + q2v * q2v * half) - cosB * q1v * q1v * q2v * half + sinB * q1v ** 4 / 24
    G = SQ2 * half * r1v + 2 * (sinA * cosB * q1v + cosA * sinB * p1v)
    H = SQ2 * half * (r2v - r1v * r1v * half) + 2 * (sinA * Y2 + X1 * Y1 + X2 * sinB)
    K = SQ2 * half * (r3v - r1v * r2v - r1v ** 3 / 6) + 2 * (sinA * Y3 + X1 * Y2 + X2 * Y1 + X3 * sinB)
    L = SQ2 * half * (r4v - r1v * r3v - r2v * r2v * half - r1v * r1v * r2v * half + r1v ** 4 / 24) \
        + 2 * (sinA * Y4 + X1 * Y3 + X2 * Y2 + X3 * Y1 + X4 * sinB)
    return G, H, K, L


def tLoX(j, x):
    """T_lo(j, x) for real Decimal x (60-digit)."""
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


def newton_crossing(j, iters=7):
    x = ALPHA * j + C0
    for _ in range(iters):
        T, Te = tLoX(j, x)
        u = PI / (4 * x - 3)
        dT = dtlo_du(j, u) * (-4 * PI) / ((4 * x - 3) * (4 * x - 3))
        x = x - (T - 1) / dT
    T, Te = tLoX(j, x)
    return x, T - 1


def main():
    out = []
    P = out.append
    P(f"pi = {str(PI)[:50]} err<={PI_ERR:.1E}")
    P(f"t*     = {str(TAU)[:55]}")
    P(f"alpha* = {str(ALPHA)[:55]}")
    P(f"S      = {str(S)[:50]}")
    P(f"c0     = {str(C0)[:55]}")
    P(f"gamma  = {str(GAMMA)[:55]}   (K2761)")
    P(f"delta  = {str(DELTA)[:55]}   (K2762)")
    P("")
    P("(1) polynomial path vs closed-form path (G, H, K, L at b0, b0+-1):")
    ok = True
    for db in (-1, 0, 1):
        b = B0 + db
        Gf, Hf, Kf, Lf = GHL(b)
        Gp_, Hp_, Kp_, Lp_ = peval(G_poly, b), peval(H_poly, b), peval(K_poly, b), peval(L_poly, b)
        d1 = abs(Gf - Gp_)
        d2 = abs(Hf - Hp_)
        d3 = abs(Kf - Kp_)
        d4 = abs(Lf - Lp_)
        ok = ok and max(d1, d2, d3, d4) < D(10) ** -58
        P(f"    b0{db:+d}: |G diff|={d1:.1E} |H diff|={d2:.1E} |K diff|={d3:.1E} |L diff|={d4:.1E}")
    P(f"    two-path agreement: {'PASS' if ok else 'FAIL'}")
    P(f"    G(c0) = {G0:+.2E} (should be ~0)")
    P("")
    P("(2) fourth-order residual R5 = (T_lo - F - G/j - H/j^2 - K/j^3 - L/j^4)*j^5 (O(1) expected):")
    for j in (10 ** 4, 10 ** 5):
        for dc in (-2, 0, 2):
            c = C0 + dc
            b = beta_of(c)
            G, H, K, L = GHL(b)
            T, Te = tLoX(j, ALPHA * j + c)
            R = (T - F - G / j - H / (j * j) - K / (j ** 3) - L / (j ** 4)) * j ** 5
            P(f"    j={j} c=c0{dc:+d}: R5 = {float(R):+.6e}")
    P("")
    P("(3) closed-form e4:")
    P(f"    L(c0)    = {str(L0)[:55]}")
    P(f"    H'(c0)   = {str(Hc0)[:55]}")
    P(f"    H''(c0)  = {str(Hcc0)[:55]}   (= H_bb(b0)/alpha^2)")
    P(f"    K'(c0)   = {str(Kc0)[:55]}")
    P(f"    e4 = (-H'(c0)*delta + H''(c0)*gamma^2/2 - K'(c0)*gamma + L(c0))/G'(c0)")
    P(f"       = {str(E4)[:55]}")
    P(f"       = {float(E4):.12f}")
    P(f"    K2762 recorded: e4 ~= +1.9358 (6-point COMPUTED)")
    P("")
    P("(4) 60-digit Newton crossings: gamma_j = gamma + delta/j + e4/j^2 + e5/j^3:")
    for j in (52404, 2781506, 12404542, 17216060, 10 ** 8, 10 ** 9):
        x, res = newton_crossing(j)
        gj = -j * (x - ALPHA * j - C0)
        e4j = (gj - GAMMA - DELTA / j) * j * j
        e5j = (gj - GAMMA - DELTA / j - E4 / (j * j)) * j ** 3
        P(f"    j={j:>11}: T_lo(x*)-1 = {float(res):+.2e}  gamma_j = {float(gj):.12f}"
          f"  e4_j = {float(e4j):+.6f}  e5_j = {float(e5j):+.4f}")
    P("")
    P("(5) convergence of e4_j to the closed form (error ~ e5/j):")
    P(f"    e4 closed form = {float(E4):.9f}")
    P("")
    P(f"SUMMARY: e4 = {str(E4)[:55]}")
    P(f"  x*(j) = alpha* j + c0 - gamma/j + d2/j^2 + d3/j^3 + O(j^-4),")
    P(f"  d2 = -delta = {float(D2):.12f},  d3 = -e4 = {float(-E4):.12f}")
    P(f"  gamma_j = gamma + delta/j + e4/j^2 + O(j^-3)  [PROVED-level derivation, 60-digit]")
    sys.stdout.write("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
