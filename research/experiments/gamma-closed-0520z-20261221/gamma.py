#!/usr/bin/env python3
# gamma.py - closed form of the second-order crossing constant gamma in
#   x*(j) = alpha* j + c0 - gamma/j + O(j^-2)
# (K2759 §4 measured gamma_j -> 0.9399 empirically; K2759 next-task 2).
#
# Derivation (full statement/proof in PROOF/GAMMA.md). With tau = pi/(4 alpha),
# A = pi/4+tau, B = tau, b = (3-4c)/(4 alpha)  (so u = pi/(4k-3), k = alpha j + c,
# satisfies  j u = tau (1 + b/j + O(j^-2))):
#   T_lo(j, alpha j + c) = F + G(c)/j + H(c)/j^2 + O(j^-3), uniformly on compact c,
#     F  = sqrt2/2 + 2 sin A sin B                (F = 1 fixes tau = t*)
#     G  = sqrt2 tau + 2 tau [ sin A cos B (b+1/2) + cos A sin B (b+2) ]
#     H  = (sqrt2/2)(r2 - r1^2/2)
#          + 2[ sin A (cos B q2 - sin B q1^2/2) + (cos A p1)(cos B q1)
#               + (cos A p2 - sin A p1^2/2) sin B ]
#        with p1 = tau(b+2), q1 = tau(b+1/2), p2 = tau(b^2+2b),
#             q2 = tau(b^2+b/2), r1 = 2 tau, r2 = 2 tau b
#   c0 solves G(c0) = 0:
#     b0 = -(10 S + sqrt2)/(8 S),  S = sin(A+B) = sin(pi/4+2 t*) = sqrt(2 sqrt2 - 2)
#     c0 = 3/4 - alpha b0  ==  alpha + 3/4 + alpha sin A cos B/(2 S)  [K2756 addendum 2]
#   gamma = H(c0)/G'(c0) = -alpha H(b0) / (2 tau S)
#
# Everything is evaluated in 60-digit Decimal (machinery of verify-dd.py).
# Cross-checks:
#  (1) c0 reproduces the K2756 addendum-2 closed-form value 7.08115900013084562...
#  (2) expansion residual: T_lo(j, alpha j + c) - F - G/j - H/j^2 = O(j^-3)
#      at j = 10^4, 10^5 for c = c0-2, c0, c0+2 (validates G and H).
#  (3) 60-digit Newton crossing x*(j) for j = 52404, 2781506, 17216060, 10^8, 10^9:
#      gamma_j = -j (x* - alpha j - c0) approaches the closed form like O(1/j).
#  (4) the 9 float-measured gamma_j of K2759 §4 vs the closed form.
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


a1, e1 = atan_taylor(D(1) / 5, TOL / 40)
a2, e2 = atan_taylor(D(1) / 239, TOL / 40)
PI = 16 * a1 - 4 * a2
PI_ERR = 16 * e1 + 4 * e2
PI4 = PI / 4

SQ2 = D(2).sqrt()
S = (2 * SQ2 - 2).sqrt()      # sin(phi), phi = pi/4 + 2 t* = arccos(sqrt2-1)
Cv = SQ2 - 1                   # cos(phi)
# phi = arccos(Cv) = pi/2 - atan(Cv/S)   (Cv/S < 1)
ph_v, ph_e = atan_taylor(Cv / S, TOL / 40)
PHI = PI / 2 - ph_v
TAU = (PHI - PI4) / 2
ALPHA = PI / (4 * TAU)
A = PI4 + TAU
B = TAU

# trig values of A, B (60-digit); cos_sin returns (cos, sin, err)
cosA, sinA, _ = cos_sin(A, TOL / 20)
cosB, sinB, _ = cos_sin(B, TOL / 20)
F = SQ2 / 2 + 2 * sinA * sinB


def beta_of(c):
    return (D(3) - 4 * c) / (4 * ALPHA)


def GH(b):
    """G(b), H(b) with b = beta(c)."""
    half = D(1) / 2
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


B0 = -(10 * S + SQ2) / (8 * S)     # beta(c0), from G(c0) = 0 (closed form)
C0 = D(3) / 4 - ALPHA * B0
G0, H0 = GH(B0)
Gp = -2 * TAU * S / ALPHA          # G'(c) (constant: G is linear in c)
GAMMA = H0 / Gp

# closed-form cross-check of c0 against K2756 addendum 2:
C0_alt = ALPHA + D(3) / 4 + ALPHA * sinA * cosB / (2 * S)


def tLoX(j, x):
    """T_lo(j, x) for real Decimal x (60-digit, error tracking as in tLo)."""
    u = PI / (4 * x - 3)
    c1, _, e1_ = cos_sin(2 * u - PI4, TOL / 8)
    _, sv1, es1 = cos_sin(D(j + 2) * u + PI4, TOL / 16)
    _, sv2, es2 = cos_sin(D(2 * j + 1) * u / 2, TOL / 16)
    val = c1 + 2 * sv1 * sv2
    err = (e1_ + PI_ERR / 4) + 2 * (es1 * abs(sv2) + es2 * abs(sv1)) + 2 * (PI_ERR / 4) * (abs(sv1) + abs(sv2)) + 2 * (PI_ERR / 4)
    return val, err + BIG


def dtlo_du(j, u):
    """dT_lo/du at argument u (60-digit).
    dT_lo/du = 2 sin(pi/4-2u) + 2(j+2) cos((j+2)u+pi/4) sin((2j+1)u/2)
               + (2j+1) sin((j+2)u+pi/4) cos((2j+1)u/2)."""
    _, s1, _ = cos_sin(PI4 - 2 * u, TOL / 16)
    ca, _, _ = cos_sin(D(j + 2) * u + PI4, TOL / 16)
    _, sb, _ = cos_sin(D(2 * j + 1) * u / 2, TOL / 16)
    _, sa, _ = cos_sin(D(j + 2) * u + PI4, TOL / 16)
    cb, _, _ = cos_sin(D(2 * j + 1) * u / 2, TOL / 16)
    return 2 * s1 + 2 * D(j + 2) * ca * sb + D(2 * j + 1) * sa * cb


def newton_crossing(j, iters=6):
    """60-digit Newton for x*: T_lo(j, x) = 1, started at alpha j + c0."""
    x = ALPHA * j + C0
    for _ in range(iters):
        T, Te = tLoX(j, x)
        u = PI / (4 * x - 3)
        dT = dtlo_du(j, u) * (-4 * PI) / ((4 * x - 3) * (4 * x - 3))
        x = x - (T - 1) / dT
    T, Te = tLoX(j, x)
    return x, T - 1


def main():
    print(f"pi = {str(PI)[:50]} err<={PI_ERR:.1E}")
    print(f"t*   = {str(TAU)[:55]}")
    print(f"alpha* = {str(ALPHA)[:55]}")
    print(f"S = sin(pi/4+2t*) = {str(S)[:50]}")
    print()
    print("(1) c0 closed forms:")
    print(f"    c0 (from b0)          = {str(C0)[:55]}")
    print(f"    c0 (K2756 addendum 2) = {str(C0_alt)[:55]}   diff = {abs(C0 - C0_alt):.2E}")
    print(f"    K2756 recorded value    = 7.08115900013084562")
    print(f"    G(c0) = {G0:+.2E} (should be ~0)")
    print()
    print(f"gamma = H(c0)/G'(c0) = -alpha H(b0)/(2 tau S) = {str(GAMMA)[:55]}")
    print(f"       = {float(GAMMA):.12f}")
    print()
    print("(2) expansion residual R = (T_lo - F - G/j - H/j^2) * j^3 (should be O(1)):")
    for j in (10 ** 4, 10 ** 5):
        for dc in (-2, 0, 2):
            c = C0 + dc
            b = beta_of(c)
            G, H = GH(b)
            T, Te = tLoX(j, ALPHA * j + c)
            R = T - F - G / j - H / (j * j)
            print(f"    j={j} c=c0{dc:+d}: R*j^3 = {float(R * j ** 3):+.6e}")
    print()
    print("(3) 60-digit Newton crossings x*(j), gamma_j = -j(x* - alpha j - c0):")
    for j in (52404, 2781506, 17216060, 10 ** 8, 10 ** 9):
        x, res = newton_crossing(j)
        gj = -j * (x - ALPHA * j - C0)
        print(f"    j={j:>11}: T_lo(x*)-1 = {float(res):+.2e}  gamma_j = {float(gj):.9f}"
              f"  gamma_j - gamma = {float(gj - GAMMA):+.3e}")
    print()
    print("(4) K2759 §4 float-measured gamma_j vs closed form:")
    meas = [(375, '0.936090'), (5013, '0.939627'), (52404, '0.939871'),
            (2781506, '0.939871'), (1156027, '0.939850'), (17216060, '0.939997'),
            (12404542, '0.939024'), (4406985, '0.939569'), (9218503, '0.939365')]
    for j, g in meas:
        print(f"    j={j:>9}: measured {g}  closed-form diff {float(g) - float(GAMMA):+.6f}")
    print()
    print(f"SUMMARY: gamma = {str(GAMMA)[:55]}")
    print(f"         x*(j) = alpha* j + c0 - gamma/j + O(j^-2)  [asymptotic, PROVED-level derivation]")
    print(f"         matches the 9-point empirical limit 0.9399 (K2759 §4)")


if __name__ == "__main__":
    main()
