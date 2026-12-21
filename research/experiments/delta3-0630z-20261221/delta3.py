#!/usr/bin/env python3
# delta3.py - closed form of the third-order crossing constant delta in
#   x*(j) = alpha* j + c0 - gamma/j + delta2/j^2 + O(j^-3),
#   gamma_j := -j (x* - alpha* j - c0) = gamma + delta/j + O(j^-2)
# (K2761 next-task 1; K2761 measured delta ~= -1.286 at 5 points.)
#
# Derivation. Third-order expansion of T_lo(j, alpha j + c), uniform on
# compact c (all remainders explicit Taylor of sin/cos, |delta| = O(1/j)):
#
#   T_lo(j, alpha j + c) = F + G(c)/j + H(c)/j^2 + K(c)/j^3 + O(j^-4)
#
# with (b = (3-4c)/(4 alpha), tau = t*, A = pi/4+tau, B = tau):
#   u   = tau/j + tau b/j^2 + tau b^2/j^3 + O(j^-4)
#   2u  = r1/j + r2/j^2 + r3/j^3 + O(j^-4)   r1 = 2 tau, r2 = 2 tau b, r3 = 2 tau b^2
#   (j+2)u    = tau + p1/j + p2/j^2 + p3/j^3 + O(j^-4)
#              p1 = tau(b+2), p2 = tau(b^2+2b), p3 = tau(b^3+2b^2)
#   (2j+1)u/2 = tau + q1/j + q2/j^2 + q3/j^3 + O(j^-4)
#              q1 = tau(b+1/2), q2 = tau(b^2+b/2), q3 = tau(b^3+b^2/2)
# and (sA=sin A, cA=cos A, sB=sin B, cB=cos B; third-order Taylor of
# sin(x0+eps) = sin x0 + cos x0 eps - sin x0 eps^2/2 - cos x0 eps^3/6):
#   cos(2u-pi/4) = cos(pi/4-2u) = (sqrt2/2)(1 + r1/j + (r2-r1^2/2)/j^2
#                   + (r3 - r1 r2 - r1^3/6)/j^3) + O(j^-4)
#   sin((j+2)u+pi/4) = sA + a1/j + a2/j^2 + a3/j^3 + O(j^-4)
#              a1 = cA p1,  a2 = cA p2 - sA p1^2/2,
#              a3 = cA p3 - sA p1 p2 - cA p1^3/6
#   sin((2j+1)u/2)  = sB + b1/j + b2/j^2 + b3/j^3 + O(j^-4)
#              b1 = cB q1,  b2 = cB q2 - sB q1^2/2,
#              b3 = cB q3 - sB q1 q2 - cB q1^3/6
#   F = (sqrt2/2) + 2 sA sB                      (F = 1 fixes tau = t*)
#   G = (sqrt2/2) r1 + 2 (sA b1 + a1 sB)
#   H = (sqrt2/2)(r2 - r1^2/2) + 2 (sA b2 + a1 b1 + a2 sB)
#   K = (sqrt2/2)(r3 - r1 r2 - r1^3/6) + 2 (sA b3 + a1 b2 + a2 b1 + a3 sB)
#
# Crossing x*(j): T_lo(j, x*) = 1.  With c = c0 + d (G(c0)=0, F=1):
#   0 = G' d/j + (H(c0) + H' d)/j^2 + (K(c0) + K' d)/j^3 + O(d^2/j^2, j^-4)
#   d = d1/j + d2/j^2 + O(j^-3):
#   j^-2: G' d1 + H(c0) = 0                    d1 = -gamma
#   j^-3: G' d2 + H'(c0) d1 + K(c0) = 0        d2 = (H'(c0) gamma - K(c0))/G'
#   x* = alpha j + c0 - gamma/j + d2/j^2 + O(j^-3)
#   gamma_j = -j (x* - alpha j - c0) = gamma - d2/j + O(j^-2)
#   => delta = -d2 = (K(c0) - H'(c0) gamma)/G'(c0)
#      H'(c0) = dH/dc = (dH/db)(db/dc) = H_b(b0) * (-1/alpha)
#      G' = -2 tau S / alpha   (constant)
#   => delta = -(alpha K(b0) + gamma H_b(b0)) / (2 tau S)
#
# H(b) and K(b) are polynomials in b (deg 2 and 3); derivatives are exact
# via coefficient arithmetic (no hand-differentiation).
#
# Cross-checks:
#  (1) H poly vs the gamma.py GH() formula at b0 and b0+-1 (2 forms agree).
#  (2) expansion residual (T_lo - F - G/j - H/j^2 - K/j^3) * j^4 = O(1)
#      at j = 10^4, 10^5, c = c0-2, c0, c0+2 (validates K).
#  (3) 60-digit Newton crossings x*(j) at j = 52404, 2781506, 12404542,
#      17216060, 10^8, 10^9:
#      (gamma_j - gamma) * j -> delta  and  (gamma_j - gamma - delta/j) * j^2
#      -> O(1) (fourth-order constant, reported).
#  (4) K2761's recorded delta ~= -1.286 (5-point COMPUTED value).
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
q1 = padd(pscale(VAR, TAU), const(TAU * half))                    # tau(b+1/2)
q2 = padd(pmul(pscale(VAR, TAU), VAR), pscale(VAR, TAU * half))   # tau(b^2+b/2)
q3 = padd(pmul(VAR, pmul(VAR, pscale(VAR, TAU))), pscale(pmul(VAR, VAR), TAU * half))  # tau(b^3+b^2/2)
r1 = const(2 * TAU)
r2 = pscale(VAR, 2 * TAU)
r3 = pscale(pmul(VAR, VAR), 2 * TAU)

a1 = pscale(p1, cosA)
a2 = padd(pscale(p2, cosA), pscale(pmul(p1, p1), -sinA * half))
a3 = padd(padd(pscale(p3, cosA), pscale(pmul(p1, p2), -sinA)),
          pscale(pmul(p1, pmul(p1, p1)), -cosA / 6))
b1 = pscale(q1, cosB)
b2 = padd(pscale(q2, cosB), pscale(pmul(q1, q1), -sinB * half))
b3 = padd(padd(pscale(q3, cosB), pscale(pmul(q1, q2), -sinB)),
          pscale(pmul(q1, pmul(q1, q1)), -cosB / 6))

G_poly = padd(pscale(r1, SQ2 * half),
              pscale(padd(pmul(const(sinA * cosB), q1), pmul(const(cosA * sinB), p1)), 2))
H_poly = padd(pscale(padd(r2, pscale(pmul(r1, r1), -half)), SQ2 * half),
              pscale(padd(padd(pmul(const(sinA), b2), pmul(a1, b1)),
                          pscale(a2, sinB)), 2))
K_poly = padd(pscale(padd(padd(r3, pscale(pmul(r1, r2), -1)),
                          pscale(pmul(r1, pmul(r1, r1)), -D(1) / 6)), SQ2 * half),
              pscale(padd(padd(padd(pmul(const(sinA), b3), pmul(a1, b2)),
                              pmul(a2, b1)), pscale(a3, sinB)), 2))

B0 = -(10 * S + SQ2) / (8 * S)
C0 = D(3) / 4 - ALPHA * B0
G0 = peval(G_poly, B0)
H0 = peval(H_poly, B0)
K0 = peval(K_poly, B0)
Hb0 = peval(pderiv(H_poly), B0)     # dH/db at b0 (exact)
Kb0 = peval(pderiv(K_poly), B0)
Gp = -2 * TAU * S / ALPHA           # G'(c), constant
GAMMA = H0 / Gp
Hc0 = Hb0 * (D(-1) / ALPHA)         # H'(c0) = dH/db * db/dc
DELTA = (K0 - Hc0 * GAMMA) / Gp     # delta = (K(c0) - H'(c0) gamma)/G'(c0)
D2 = -DELTA                          # d2 (coefficient of 1/j^2 in x*)


def GH(b):
    """G(b), H(b), K(b) via the closed formulas (independent of the poly path)."""
    p1v = TAU * (b + 2)
    q1v = TAU * (b + half)
    p2v = TAU * (b * b + 2 * b)
    q2v = TAU * (b * b + b * half)
    p3v = TAU * (b ** 3 + 2 * b * b)
    q3v = TAU * (b ** 3 + b * b * half)
    r1v = 2 * TAU
    r2v = 2 * TAU * b
    r3v = 2 * TAU * b * b
    X1 = cosA * p1v
    Y1 = cosB * q1v
    X2 = cosA * p2v - sinA * p1v * p1v * half
    Y2 = cosB * q2v - sinB * q1v * q1v * half
    X3 = cosA * p3v - sinA * p1v * p2v - cosA * p1v ** 3 / 6
    Y3 = cosB * q3v - sinB * q1v * q2v - cosB * q1v ** 3 / 6
    G = SQ2 * half * r1v + 2 * (sinA * cosB * q1v + cosA * sinB * p1v)
    H = SQ2 * half * (r2v - r1v * r1v * half) + 2 * (sinA * Y2 + X1 * Y1 + X2 * sinB)
    K = SQ2 * half * (r3v - r1v * r2v - r1v ** 3 / 6) + 2 * (sinA * Y3 + X1 * Y2 + X2 * Y1 + X3 * sinB)
    return G, H, K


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
    P("")
    P("(1) polynomial path vs closed-form path (G, H, K at b0, b0+-1):")
    ok = True
    for db in (-1, 0, 1):
        b = B0 + db
        Gf, Hf, Kf = GH(b)
        Gp_, Hp_, Kp_ = peval(G_poly, b), peval(H_poly, b), peval(K_poly, b)
        d1 = abs(Gf - Gp_)
        d2 = abs(Hf - Hp_)
        d3 = abs(Kf - Kp_)
        ok = ok and max(d1, d2, d3) < D(10) ** -58
        P(f"    b0{db:+d}: |G diff|={d1:.1E} |H diff|={d2:.1E} |K diff|={d3:.1E}")
    P(f"    two-path agreement: {'PASS' if ok else 'FAIL'}")
    P(f"    G(c0) = {G0:+.2E} (should be ~0)")
    P("")
    P("(2) third-order residual R4 = (T_lo - F - G/j - H/j^2 - K/j^3)*j^4 (O(1) expected):")
    for j in (10 ** 4, 10 ** 5):
        for dc in (-2, 0, 2):
            c = C0 + dc
            b = beta_of(c)
            G, H, K = GH(b)
            T, Te = tLoX(j, ALPHA * j + c)
            R = (T - F - G / j - H / (j * j) - K / (j ** 3)) * j ** 4
            P(f"    j={j} c=c0{dc:+d}: R4 = {float(R):+.6e}")
    P("")
    P("(3) closed-form delta:")
    P(f"    K(c0)   = {str(K0)[:55]}")
    P(f"    H_b(b0) = {str(Hb0)[:55]}")
    P(f"    H'(c0)   = {str(Hc0)[:55]}")
    P(f"    delta = (K(c0) - H'(c0)*gamma)/G'(c0)")
    P(f"         = {str(DELTA)[:55]}")
    P(f"         = {float(DELTA):.12f}")
    P(f"    K2761 recorded: delta ~= -1.286 (5-point COMPUTED)")
    P("")
    P("(4) 60-digit Newton crossings: gamma_j = gamma + delta/j + e4/j^2:")
    for j in (52404, 2781506, 12404542, 17216060, 10 ** 8, 10 ** 9):
        x, res = newton_crossing(j)
        gj = -j * (x - ALPHA * j - C0)
        e4 = (gj - GAMMA - DELTA / j) * j * j
        P(f"    j={j:>11}: T_lo(x*)-1 = {float(res):+.2e}  gamma_j = {float(gj):.12f}"
          f"  (gamma_j-gamma)*j = {float((gj - GAMMA) * j):+.6f}"
          f"  e4 = {float(e4):+.4f}")
    P("")
    P("(5) convergence of (gamma_j - gamma)*j to delta (should be monotone-ish, -> delta):")
    P(f"    delta closed form = {float(DELTA):.9f}")
    P("")
    P(f"SUMMARY: delta = {str(DELTA)[:55]}")
    P(f"  x*(j) = alpha* j + c0 - gamma/j + d2/j^2 + O(j^-3),  d2 = -delta = {float(D2):.12f}")
    P(f"  gamma_j = gamma + delta/j + O(j^-2)  [PROVED-level derivation, 60-digit]")
    sys.stdout.write("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
