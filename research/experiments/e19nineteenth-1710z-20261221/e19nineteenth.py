#!/usr/bin/env python3
# e19nineteenth.py - closed form of the nineteenth-order crossing constant e19
#   in x*(j) = alpha* j + c0 - gamma/j + d2/j^2 + ... + d18/j^18 + O(j^-19),
#   gamma_j := -j (x* - alpha* j - c0)
#            = gamma + delta/j + e4/j^2 + ... + e18/j^16 + e19/j^17 + O(j^-18)
# (K2788 next-task 1: e19 ~= -33483 (prec130 e19_j 3-point trend; K2789
#  3rd independent estimate -33482.85); closed form derived and 60-digit
#  verified here.)
# Extends e18eighteenth.py (K2788 kit: e18 closed form) to nineteenth order.
# NOTE 1: N^(7)(c0) = 0 IDENTICALLY continues (N is degree 6 in b).
#  P^(8)(c0) = 0 IDENTICALLY continues (P is degree 7 in b; from n=15).
# NOTE 2: Q^(8)(c0) enters a FOURTH time (r=8 at pos=8: d-multisets
#  (1^7,4) -> d1^7*d4/5040, (1^6,2,3) -> d1^6*d2*d3/720 and
#  (1^5,2^3) -> d1^5*d2^3/720; the constant Q8th(c0) is REUSED from
#  n=16 -- no new Q-derivative ever appears).
#  R^(9)(c0) enters a SECOND time (r=9 at pos=9: d-multiset (1^8,2) ->
#  d1^8*d2/40320; the constant from n=18 is REUSED; no new R-derivative
#  ever appears -- the R TOP derivative entered at n=18).
#  First alive: S9th (S deg 10: r <= min(10, 9) = 9), T8th, U7th,
#  V6th, W5th, X4th, Y3rd, Z'', J'; E(c0) is the new constant
#  (position 19, degree-19 poly in b; identifier E0 does not collide
#  with any name in e18eighteenth.py (verified by grep: E0 unused;
#  standalone E is unused -- only E4..E18 crossing-constant
#  identifiers exist, and published displays write those lowercase
#  e4..e18, so E(c0) is unambiguous; of the other single letters
#  A..F: A (angle pi/4+tau), B (tau alias), C0 (the c0 constant),
#  D (the Decimal constructor) and F (the residual constant) are
#  taken; I, O were excluded from the letter sequence from the start
#  (1/0-confusable))).
# NOTE 3: the 19th-order Taylor-composition coefficients (a19/b19/cos19,
#  X19/Y19/E) AND the full 489-term e19 equation are machine-generated
#  from composition/multiset tables by build_e19.py; the generator
#  reproduces the published E18 equation exactly under random Fraction
#  evaluation (wall (a)), dbg_a19.py re-derives the composition
#  coefficients independently by float64 truncated-series multiplication,
#  and dbg_eq19.py re-derives the e19 equation by per-letter Decimal
#  convolution of the d-array (route (b)).
#
# Derivation. Fifth-order expansion of T_lo(j, alpha j + c), uniform on
# compact c (all remainders explicit Taylor of sin/cos, |eps| = O(1/j)):
#
#   T_lo(j, alpha j + c) = F + G(c)/j + H(c)/j^2 + K(c)/j^3 + L(c)/j^4
#                          + M(c)/j^5 + O(j^-6)
#
# with (b = (3-4c)/(4 alpha), tau = t*, A = pi/4+tau, B = tau):
#   u   = tau/j + tau b/j^2 + tau b^2/j^3 + tau b^3/j^4 + tau b^4/j^5 + O(j^-6)
#   2u  = r1/j + ... + r5/j^5   r5 = 2 tau b^4
#   (j+2)u    = tau + p1/j + ... + p5/j^5   p5 = tau(b^5+2b^4)
#   (2j+1)u/2 = tau + q1/j + ... + q5/j^5   q5 = tau(b^5+b^4/2)
# and (fifth-order Taylor of sin(x0+eps), cos(2u-pi/4) = (sqrt2/2)(cos2u+sin2u),
# cos R + sin R = 1 + R - R^2/2 - R^3/6 + R^4/24 + R^5/120 + O(R^6)):
#   a5 = cA p5 - sA(p1 p4 + p2 p3) - cA(p1^2 p3 + p1 p2^2)/2
#        + sA p1^3 p2/6 + cA p1^5/120
#   b5 = cB q5 - sB(q1 q4 + q2 q3) - cB(q1^2 q3 + q1 q2^2)/2
#        + sB q1^3 q2/6 + cB q1^5/120
#   cos(2u-pi/4) j^-5 coeff:
#     (sqrt2/2)(r5 - r1 r4 - r2 r3 - r1^2 r3/2 - r1 r2^2/2 + r1^3 r2/6 + r1^5/120)
#   M = (sqrt2/2)(r5 - r1 r4 - r2 r3 - r1^2 r3/2 - r1 r2^2/2 + r1^3 r2/6
#                 + r1^5/120)
#       + 2 (sA b5 + a1 b4 + a2 b3 + a3 b2 + a4 b1 + a5 sB)
#
# Crossing x*(j): T_lo(j, x*) = 1.  With c = c0 + d (G(c0)=0, F=1) and
# d = d1/j + d2/j^2 + d3/j^3 + d4/j^4 + O(j^-5), using G linear in c (G''=0),
# H quadratic in c, K cubic in c, L quartic in c, M quintic in c:
#   0 = G' d/j + (H(c0) + H' d + H'' d^2/2)/j^2
#       + (K(c0) + K' d + K'' d^2/2 + ...)/j^3
#       + (L(c0) + L' d + ...)/j^4 + (M(c0) + ...)/j^5 + O(j^-6)
#   j^-2: G' d1 + H(c0) = 0                    d1 = -gamma      [K2761]
#   j^-3: G' d2 + H'(c0) d1 + K(c0) = 0        d2 = -delta      [K2762]
#   j^-4: G' d3 + H'(c0) d2 + H''(c0) d1^2/2 + K'(c0) d1 + L(c0) = 0
#                                               d3 = -e4        [K2764]
#   j^-5: G' d4 + H'(c0) d3 + H''(c0) d1 d2 + K'(c0) d2
#         + K''(c0) d1^2/2 + L'(c0) d1 + M(c0) = 0
#   => e5 := -d4 = (-H'(c0) e4 + H''(c0) gamma delta - K'(c0) delta
#                   + K''(c0) gamma^2/2 - L'(c0) gamma + M(c0))/G'(c0)
#      K''(c0) = K_bb(b0)/alpha^2,  L'(c0) = -L_b(b0)/alpha
#      (first appearance of K'' and L' in the ladder; H'' d1 d2 is the first
#       cross-term between two lower-order d's)
#      G' = -2 tau S/alpha (constant).  All b-derivatives exact via
#      polynomial coefficient arithmetic (no hand-differentiation).
#
# Cross-checks:
#  (1) M poly path vs the closed-form path at b0 and b0+-1 (2 forms agree);
#      G/H/K/L two-path regression (e4fourth baseline).
#  (2) regression against K2764 published 60-digit values:
#      L(c0), H'(c0), H''(c0), K'(c0), e4.
#  (3) fifth-order residual (T_lo - F - G/j - H/j^2 - K/j^3 - L/j^4
#      - M/j^5)*j^6 = O(1) at j = 10^4, 10^5, c = c0-2, c0, c0+2
#      (validates M).
#  (4) 60-digit Newton crossings x*(j) at j = 52404, 2781506, 12404542,
#      17216060, 10^8, 10^9 (K2764 set) + the four 10^8-scan candidates
#      23588138, 31585695, 39583252, 58764405 (K2764 verify1e8 set):
#      e5_j = (gamma_j-gamma-delta/j-e4/j^2)*j^3 -> e5 closed form
#      (error ~ e6/j^2), and e6_j = (...)*j^4 reported [COMPUTED].
#  (5) K2764's recorded e5 ~= -3.1301 (6-point COMPUTED value).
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
p5 = padd(pmul(pscale(VAR, TAU), pmul(VAR, pmul(VAR, pmul(VAR, VAR)))),   # tau(b^5+2b^4)
          pscale(pmul(VAR, pmul(VAR, pmul(VAR, VAR))), 2 * TAU))
q1 = padd(pscale(VAR, TAU), const(TAU * half))                    # tau(b+1/2)
q2 = padd(pmul(pscale(VAR, TAU), VAR), pscale(VAR, TAU * half))   # tau(b^2+b/2)
q3 = padd(pmul(VAR, pmul(VAR, pscale(VAR, TAU))), pscale(pmul(VAR, VAR), TAU * half))  # tau(b^3+b^2/2)
q4 = padd(pmul(pscale(VAR, TAU), pmul(VAR, pmul(VAR, VAR))),      # tau(b^4+b^3/2)
          pscale(pmul(VAR, pmul(VAR, VAR)), TAU * half))
q5 = padd(pmul(pscale(VAR, TAU), pmul(VAR, pmul(VAR, pmul(VAR, VAR)))),   # tau(b^5+b^4/2)
          pscale(pmul(VAR, pmul(VAR, pmul(VAR, VAR))), TAU * half))
r1 = const(2 * TAU)
r2 = pscale(VAR, 2 * TAU)
r3 = pscale(pmul(VAR, VAR), 2 * TAU)
r4 = pscale(pmul(VAR, pmul(VAR, VAR)), 2 * TAU)                   # 2 tau b^3
r5 = pscale(pmul(VAR, pmul(VAR, pmul(VAR, VAR))), 2 * TAU)        # 2 tau b^4

a1 = pscale(p1, cosA)
a2 = padd(pscale(p2, cosA), pscale(pmul(p1, p1), -sinA * half))
a3 = padd(padd(pscale(p3, cosA), pscale(pmul(p1, p2), -sinA)),
          pscale(pmul(p1, pmul(p1, p1)), -cosA / 6))
a4 = padd(padd(padd(pscale(p4, cosA),
                    pscale(padd(pmul(p1, p3), pscale(pmul(p2, p2), half)), -sinA)),
               pscale(pmul(pmul(p1, p1), p2), -cosA * half)),
          pscale(pmul(pmul(p1, pmul(p1, p1)), p1), sinA / 24))
# a5 = cA p5 - sA(p1p4+p2p3) - cA(p1^2 p3 + p1 p2^2)/2 + sA p1^3 p2/6 + cA p1^5/120
a5 = padd(padd(padd(padd(pscale(p5, cosA),
                        pscale(padd(pmul(p1, p4), pmul(p2, p3)), -sinA)),
                   pscale(padd(pmul(pmul(p1, p1), p3),
                               pmul(p1, pmul(p2, p2))), -cosA * half)),
              pscale(pmul(pmul(pmul(p1, p1), p1), p2), sinA / 6)),
         pscale(pmul(pmul(pmul(p1, pmul(p1, p1)), p1), p1), cosA / 120))
b1 = pscale(q1, cosB)
b2 = padd(pscale(q2, cosB), pscale(pmul(q1, q1), -sinB * half))
b3 = padd(padd(pscale(q3, cosB), pscale(pmul(q1, q2), -sinB)),
          pscale(pmul(q1, pmul(q1, q1)), -cosB / 6))
b4 = padd(padd(padd(pscale(q4, cosB),
                    pscale(padd(pmul(q1, q3), pscale(pmul(q2, q2), half)), -sinB)),
               pscale(pmul(pmul(q1, q1), q2), -cosB * half)),
          pscale(pmul(q1, pmul(q1, pmul(q1, q1))), sinB / 24))
b5 = padd(padd(padd(padd(pscale(q5, cosB),
                        pscale(padd(pmul(q1, q4), pmul(q2, q3)), -sinB)),
                   pscale(padd(pmul(pmul(q1, q1), q3),
                               pmul(q1, pmul(q2, q2))), -cosB * half)),
              pscale(pmul(pmul(pmul(q1, q1), q1), q2), sinB / 6)),
         pscale(pmul(pmul(pmul(q1, pmul(q1, q1)), q1), q1), cosB / 120))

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
# cos(2u-pi/4) j^-5 coeff:
#   r5 - r1 r4 - r2 r3 - r1^2 r3/2 - r1 r2^2/2 + r1^3 r2/6 + r1^5/120
cos5 = padd(padd(padd(padd(padd(padd(r5, pscale(pmul(r1, r4), -1)),
                              pscale(pmul(r2, r3), -1)),
                     pscale(pmul(pmul(r1, r1), r3), -half)),
                pscale(pmul(r1, pmul(r2, r2)), -half)),
           pscale(pmul(pmul(pmul(r1, r1), r1), r2), D(1) / 6)),
      pscale(pmul(pmul(pmul(r1, pmul(r1, r1)), r1), r1), D(1) / 120))
M_poly = padd(pscale(cos5, SQ2 * half),
              pscale(padd(padd(padd(padd(padd(pmul(const(sinA), b5),
                                             pmul(a1, b4)),
                                       pmul(a2, b3)), pmul(a3, b2)),
                                pmul(a4, b1)), pscale(a5, sinB)), 2))
# ---------- sixth order (for e6) ----------
p6 = padd(pmul(pscale(VAR, TAU), pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, VAR))))),   # tau(b^6+2b^5)
          pscale(pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, VAR)))), 2 * TAU))
q6 = padd(pmul(pscale(VAR, TAU), pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, VAR))))),   # tau(b^6+b^5/2)
          pscale(pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, VAR)))), TAU * half))
r6 = pscale(pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, VAR)))), 2 * TAU)        # 2 tau b^5
# convention (see p6): pmul(pscale(VAR,TAU), b^(k-1) chain) = tau*b^k;
# both parts use the b^(k-1) = b^6 chain for p7/q7 = tau(b^7+2b^6) etc.
p7 = padd(pmul(pscale(VAR, TAU), pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, VAR)))))),   # tau(b^7+2b^6)
          pscale(pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, VAR))))), 2 * TAU))
q7 = padd(pmul(pscale(VAR, TAU), pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, VAR)))))),   # tau(b^7+b^6/2)
          pscale(pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, VAR))))), TAU * half))
r7 = pscale(pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, VAR))))), 2 * TAU)        # 2 tau b^6
# a6 = cA p6 - sA(p1p5+p2p4+p3^2/2) - cA(p1^2p4/2+p1p2p3+p2^3/6)
#      + sA(p1^3p3/6+p1^2p2^2/4) + cA p1^4 p2/24 - sA p1^6/720
a6 = padd(padd(padd(padd(padd(pscale(p6, cosA),
    pscale(padd(padd(pmul(p1, p5), pmul(p2, p4)), pscale(pmul(p3, p3), half)), -sinA)),
    pscale(padd(padd(pscale(pmul(pmul(p1, p1), p4), half), pmul(p1, pmul(p2, p3))), pscale(pmul(p2, pmul(p2, p2)), D(1) / 6)), -cosA)),
    pscale(padd(pscale(pmul(pmul(pmul(p1, p1), p1), p3), D(1) / 6), pscale(pmul(pmul(p1, p1), pmul(p2, p2)), D(1) / 4)), sinA)),
    pscale(pmul(pmul(pmul(pmul(p1, p1), p1), p1), p2), cosA / 24)),
    pscale(pmul(pmul(pmul(pmul(pmul(p1, p1), p1), p1), p1), p1), -sinA / 720))
b6 = padd(padd(padd(padd(padd(pscale(q6, cosB),
    pscale(padd(padd(pmul(q1, q5), pmul(q2, q4)), pscale(pmul(q3, q3), half)), -sinB)),
    pscale(padd(padd(pscale(pmul(pmul(q1, q1), q4), half), pmul(q1, pmul(q2, q3))), pscale(pmul(q2, pmul(q2, q2)), D(1) / 6)), -cosB)),
    pscale(padd(pscale(pmul(pmul(pmul(q1, q1), q1), q3), D(1) / 6), pscale(pmul(pmul(q1, q1), pmul(q2, q2)), D(1) / 4)), sinB)),
    pscale(pmul(pmul(pmul(pmul(q1, q1), q1), q1), q2), cosB / 24)),
    pscale(pmul(pmul(pmul(pmul(pmul(q1, q1), q1), q1), q1), q1), -sinB / 720))
# cos(2u-pi/4) j^-6 coeff:
#   r6 - r1r5 - r2r4 - r3^2/2 - r1^2r4/2 - r1r2r3 - r2^3/6
#   + r1^3r3/6 + r1^2r2^2/4 + r1^4r2/24 - r1^6/720
cos6 = padd(padd(padd(padd(padd(padd(padd(padd(padd(padd(r6,
                     pscale(pmul(r1, r5), -1)),
                pscale(pmul(r2, r4), -1)),
           pscale(pmul(r3, r3), -half)),
      pscale(pmul(pmul(r1, r1), r4), -half)),
   pscale(pmul(r1, pmul(r2, r3)), -1)),
  pscale(pmul(r2, pmul(r2, r2)), -D(1) / 6)),
  pscale(pmul(pmul(pmul(r1, r1), r1), r3), D(1) / 6)),
  pscale(pmul(pmul(r1, r1), pmul(r2, r2)), D(1) / 4)),
  pscale(pmul(pmul(pmul(pmul(r1, r1), r1), r1), r2), D(1) / 24)),
  pscale(pmul(pmul(pmul(pmul(pmul(r1, r1), r1), r1), r1), r1), -D(1) / 720))
N_poly = padd(pscale(cos6, SQ2 * half),
              pscale(padd(padd(padd(padd(padd(padd(pmul(const(sinA), b6),
                                              pmul(a1, b5)),
                                        pmul(a2, b4)), pmul(a3, b3)),
                                 pmul(a4, b2)), pmul(a5, b1)),
                          pscale(a6, sinB)), 2))

# ---------- seventh order (for e7) ----------
# a7 = sA[-(p1p6+p2p5+p3p4) + p1^3p4/6 + p1^2p2p3/2 + p1p2^3/6 - p1^5p2/120]
#      + cA[p7 - p1^2p5/2 - p1p2p4 - p1p3^2/2 - p2^2p3/2 + p1^4p3/24
#            + p1^3p2^2/12 - p1^7/5040]
# (padd is variadic: flat call, one term per line, power chains explicit)
a7 = padd(
    pscale(p7, cosA),
    pscale(padd(padd(pmul(p1, p6), pmul(p2, p5)), pmul(p3, p4)), -sinA),
    pscale(pmul(pmul(pmul(p1, p1), p1), p4), sinA / 6),
    pscale(pmul(pmul(p1, p1), pmul(p2, p3)), sinA * half),
    pscale(pmul(p1, pmul(pmul(p2, p2), p2)), sinA / 6),
    pscale(pmul(pmul(pmul(pmul(pmul(p1, p1), p1), p1), p1), p2), -sinA / 120),
    pscale(pmul(pmul(p1, p1), p5), -cosA * half),
    pscale(pmul(pmul(p1, p2), p4), -cosA),
    pscale(pmul(p1, pmul(p3, p3)), -cosA * half),
    pscale(pmul(pmul(p2, p2), p3), -cosA * half),
    pscale(pmul(pmul(pmul(pmul(p1, p1), p1), p1), p3), cosA / 24),
    pscale(pmul(pmul(pmul(p1, p1), p1), pmul(p2, p2)), cosA / 12),
    pscale(pmul(pmul(pmul(pmul(pmul(pmul(p1, p1), p1), p1), p1), p1), p1),
           -cosA / 5040))
b7 = padd(
    pscale(q7, cosB),
    pscale(padd(padd(pmul(q1, q6), pmul(q2, q5)), pmul(q3, q4)), -sinB),
    pscale(pmul(pmul(pmul(q1, q1), q1), q4), sinB / 6),
    pscale(pmul(pmul(q1, q1), pmul(q2, q3)), sinB * half),
    pscale(pmul(q1, pmul(pmul(q2, q2), q2)), sinB / 6),
    pscale(pmul(pmul(pmul(pmul(pmul(q1, q1), q1), q1), q1), q2), -sinB / 120),
    pscale(pmul(pmul(q1, q1), q5), -cosB * half),
    pscale(pmul(pmul(q1, q2), q4), -cosB),
    pscale(pmul(q1, pmul(q3, q3)), -cosB * half),
    pscale(pmul(pmul(q2, q2), q3), -cosB * half),
    pscale(pmul(pmul(pmul(pmul(q1, q1), q1), q1), q3), cosB / 24),
    pscale(pmul(pmul(pmul(q1, q1), q1), pmul(q2, q2)), cosB / 12),
    pscale(pmul(pmul(pmul(pmul(pmul(pmul(q1, q1), q1), q1), q1), q1), q1),
           -cosB / 5040))
# cos(2u-pi/4) j^-7 coeff:
#   r7 - r1r6 - r2r5 - r3r4 - r1^2r5/2 - r1r2r4 - r1r3^2/2 - r2^2r3/2
#   + r1^3r4/6 + r1^2r2r3/2 + r1r2^3/6 + r1^4r3/24 + r1^3r2^2/12
#   - r1^5r2/120 - r1^7/5040
cos7 = padd(
    r7,
    pscale(pmul(r1, r6), -1),
    pscale(pmul(r2, r5), -1),
    pscale(pmul(r3, r4), -1),
    pscale(pmul(pmul(r1, r1), r5), -half),
    pscale(pmul(pmul(r1, r2), r4), -1),
    pscale(pmul(r1, pmul(r3, r3)), -half),
    pscale(pmul(pmul(r2, r2), r3), -half),
    pscale(pmul(pmul(pmul(r1, r1), r1), r4), D(1) / 6),
    pscale(pmul(pmul(r1, r1), pmul(r2, r3)), half),
    pscale(pmul(r1, pmul(pmul(r2, r2), r2)), D(1) / 6),
    pscale(pmul(pmul(pmul(pmul(r1, r1), r1), r1), r3), D(1) / 24),
    pscale(pmul(pmul(pmul(r1, r1), r1), pmul(r2, r2)), D(1) / 12),
    pscale(pmul(pmul(pmul(pmul(pmul(r1, r1), r1), r1), r1), r2), -D(1) / 120),
    pscale(pmul(pmul(pmul(pmul(pmul(pmul(r1, r1), r1), r1), r1), r1), r1),
           -D(1) / 5040))
P_poly = padd(pscale(cos7, SQ2 * half),
              pscale(padd(padd(padd(padd(padd(padd(padd(pmul(const(sinA), b7),
                                              pmul(a1, b6)),
                                        pmul(a2, b5)), pmul(a3, b4)),
                                 pmul(a4, b3)), pmul(a5, b2)),
                          pmul(a6, b1)), pscale(a7, sinB)), 2))

# ---------- eighth order (for e8) ----------
# p_k convention: both parts use the b^(k-1) chain (K2766 lesson).
p8 = padd(pmul(pscale(VAR, TAU), pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, VAR))))))),   # tau(b^8+2b^7)
          pscale(pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, VAR)))))), 2 * TAU))
q8 = padd(pmul(pscale(VAR, TAU), pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, VAR))))))),   # tau(b^8+b^7/2)
          pscale(pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, VAR)))))), TAU * half))
r8 = pscale(pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, VAR)))))), 2 * TAU)        # 2 tau b^7
# named power polys (explicit pmul chains, two-path checked)
p1_2 = pmul(p1, p1); p1_3 = pmul(p1_2, p1); p1_4 = pmul(p1_3, p1)
p1_5 = pmul(p1_4, p1); p1_6 = pmul(p1_5, p1)
p2_2 = pmul(p2, p2); p2_3 = pmul(p2_2, p2); p2_4 = pmul(p2_2, p2_2)
p3_2 = pmul(p3, p3)
q1_2 = pmul(q1, q1); q1_3 = pmul(q1_2, q1); q1_4 = pmul(q1_3, q1)
q1_5 = pmul(q1_4, q1); q1_6 = pmul(q1_5, q1)
q2_2 = pmul(q2, q2); q2_3 = pmul(q2_2, q2); q2_4 = pmul(q2_2, q2_2)
q3_2 = pmul(q3, q3)
r1_2 = pmul(r1, r1); r1_3 = pmul(r1_2, r1); r1_4 = pmul(r1_3, r1)
r1_5 = pmul(r1_4, r1); r1_6 = pmul(r1_5, r1)
r2_2 = pmul(r2, r2); r2_3 = pmul(r2_2, r2); r2_4 = pmul(r2_2, r2_2)
r3_2 = pmul(r3, r3)
# a8 = sA[-(p1p7+p2p6+p3p5+p4^2/2) + p1^3p5/6 + p1^2p2p4/2 + p1^2p3^2/4
#          + p1p2^2p3/2 + p2^4/24 - p1^5p3/120 - p1^4p2^2/48 + p1^8/40320]
#      + cA[p8 - p1^2p6/2 - p1p2p5 - p1p3p4 - p2^2p4/2 - p2p3^2/2
#            + p1^4p4/24 + p1^3p2p3/6 + p1^2p2^3/12 - p1^6p2/720]
a8 = padd(
    pscale(p8, cosA),
    pscale(padd(padd(padd(pmul(p1, p7), pmul(p2, p6)), pmul(p3, p5)),
                pscale(pmul(p4, p4), half)), -sinA),
    pscale(pmul(p1_3, p5), sinA / 6),
    pscale(pmul(p1_2, pmul(p2, p4)), sinA * half),
    pscale(pmul(p1_2, p3_2), sinA / 4),
    pscale(pmul(p1, pmul(p2_2, p3)), sinA * half),
    pscale(p2_4, sinA / 24),
    pscale(pmul(p1_5, p3), -sinA / 120),
    pscale(pmul(p1_4, p2_2), -sinA / 48),
    pscale(pmul(p1_4, p1_4), sinA / 40320),
    pscale(pmul(p1_2, p6), -cosA * half),
    pscale(pmul(pmul(p1, p2), p5), -cosA),
    pscale(pmul(pmul(p1, p3), p4), -cosA),
    pscale(pmul(p2_2, p4), -cosA * half),
    pscale(pmul(p2, p3_2), -cosA * half),
    pscale(pmul(p1_4, p4), cosA / 24),
    pscale(pmul(p1_3, pmul(p2, p3)), cosA / 6),
    pscale(pmul(p1_2, p2_3), cosA / 12),
    pscale(pmul(p1_6, p2), -cosA / 720))
b8 = padd(
    pscale(q8, cosB),
    pscale(padd(padd(padd(pmul(q1, q7), pmul(q2, q6)), pmul(q3, q5)),
                pscale(pmul(q4, q4), half)), -sinB),
    pscale(pmul(q1_3, q5), sinB / 6),
    pscale(pmul(q1_2, pmul(q2, q4)), sinB * half),
    pscale(pmul(q1_2, q3_2), sinB / 4),
    pscale(pmul(q1, pmul(q2_2, q3)), sinB * half),
    pscale(q2_4, sinB / 24),
    pscale(pmul(q1_5, q3), -sinB / 120),
    pscale(pmul(q1_4, q2_2), -sinB / 48),
    pscale(pmul(q1_4, q1_4), sinB / 40320),
    pscale(pmul(q1_2, q6), -cosB * half),
    pscale(pmul(pmul(q1, q2), q5), -cosB),
    pscale(pmul(pmul(q1, q3), q4), -cosB),
    pscale(pmul(q2_2, q4), -cosB * half),
    pscale(pmul(q2, q3_2), -cosB * half),
    pscale(pmul(q1_4, q4), cosB / 24),
    pscale(pmul(q1_3, pmul(q2, q3)), cosB / 6),
    pscale(pmul(q1_2, q2_3), cosB / 12),
    pscale(pmul(q1_6, q2), -cosB / 720))
# cos(2u-pi/4) j^-8 coeff:
#   r8 - r1r7 - r2r6 - r3r5 - r4^2/2 - r1^2r6/2 - r1r2r5 - r1r3r4
#   - r2^2r4/2 - r2r3^2/2 + r1^3r5/6 + r1^2r2r4/2 + r1^2r3^2/4
#   + r1r2^2r3/2 + r2^4/24 + r1^4r4/24 + r1^3r2r3/6 + r1^2r2^3/12
#   - r1^5r3/120 - r1^4r2^2/48 - r1^6r2/720 + r1^8/40320
cos8 = padd(
    r8,
    pscale(pmul(r1, r7), -1),
    pscale(pmul(r2, r6), -1),
    pscale(pmul(r3, r5), -1),
    pscale(pmul(r4, r4), -half),
    pscale(pmul(r1_2, r6), -half),
    pscale(pmul(pmul(r1, r2), r5), -1),
    pscale(pmul(pmul(r1, r3), r4), -1),
    pscale(pmul(r2_2, r4), -half),
    pscale(pmul(r2, r3_2), -half),
    pscale(pmul(r1_3, r5), D(1) / 6),
    pscale(pmul(r1_2, pmul(r2, r4)), half),
    pscale(pmul(r1_2, r3_2), D(1) / 4),
    pscale(pmul(r1, pmul(r2_2, r3)), half),
    pscale(r2_4, D(1) / 24),
    pscale(pmul(r1_4, r4), D(1) / 24),
    pscale(pmul(r1_3, pmul(r2, r3)), D(1) / 6),
    pscale(pmul(r1_2, r2_3), D(1) / 12),
    pscale(pmul(r1_5, r3), -D(1) / 120),
    pscale(pmul(r1_4, r2_2), -D(1) / 48),
    pscale(pmul(r1_6, r2), -D(1) / 720),
    pscale(pmul(r1_4, r1_4), D(1) / 40320))
Q_poly = padd(pscale(cos8, SQ2 * half),
              pscale(padd(pmul(const(sinA), b8), pmul(a1, b7),
                          pmul(a2, b6), pmul(a3, b5), pmul(a4, b4),
                          pmul(a5, b3), pmul(a6, b2), pmul(a7, b1),
                          pscale(a8, sinB)), 2))

# ---------- ninth order (for e9) ----------
p9 = padd(pmul(pscale(VAR, TAU), pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, VAR)))))))),   # tau(b^9+2b^8)
          pscale(pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, VAR))))))), 2 * TAU))
q9 = padd(pmul(pscale(VAR, TAU), pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, VAR)))))))),   # tau(b^9+b^8/2)
          pscale(pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, VAR))))))), TAU * half))
r9 = pscale(pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, VAR))))))), 2 * TAU)        # 2 tau b^8
# additional named power polys
p1_7 = pmul(p1_6, p1); p1_9 = pmul(p1_5, p1_4)
p2_5 = pmul(p2_4, p2); p3_3 = pmul(p3_2, p3); p4_2 = pmul(p4, p4)
q1_7 = pmul(q1_6, q1); q1_9 = pmul(q1_5, q1_4)
q2_5 = pmul(q2_4, q2); q3_3 = pmul(q3_2, q3); q4_2 = pmul(q4, q4)
r1_7 = pmul(r1_6, r1); r1_9 = pmul(r1_5, r1_4)
r2_5 = pmul(r2_4, r2); r3_3 = pmul(r3_2, r3); r4_2 = pmul(r4, r4)
# a9 = sA[-(p1p8+p2p7+p3p6+p4p5) + p1^3p6/6 + p1^2p2p5/2 + p1^2p3p4/2
#          + p1p2^2p4/2 + p1p2p3^2/2 + p2^3p3/6 - p1^5p4/120
#          - p1^4p2p3/24 - p1^3p2^3/36 + p1^7p2/5040]
#      + cA[p9 - p1^2p7/2 - p1p2p6 - p1p3p5 - p1p4^2/2 - p2^2p5/2
#            - p2p3p4 - p3^3/6 + p1^4p5/24 + p1^3p2p4/6 + p1^3p3^2/12
#            + p1^2p2^2p3/4 + p1p2^4/24 - p1^6p3/720 - p1^5p2^2/240
#            + p1^9/362880]
a9 = padd(
    pscale(p9, cosA),
    pscale(pmul(p1, p8), -sinA),
    pscale(pmul(p2, p7), -sinA),
    pscale(pmul(p3, p6), -sinA),
    pscale(pmul(p4, p5), -sinA),
    pscale(pmul(p1_3, p6), sinA / 6),
    pscale(pmul(p1_2, pmul(p2, p5)), sinA * half),
    pscale(pmul(p1_2, pmul(p3, p4)), sinA * half),
    pscale(pmul(p1, pmul(p2_2, p4)), sinA * half),
    pscale(pmul(p1, pmul(p2, p3_2)), sinA * half),
    pscale(pmul(p2_3, p3), sinA / 6),
    pscale(pmul(p1_5, p4), -sinA / 120),
    pscale(pmul(p1_4, pmul(p2, p3)), -sinA / 24),
    pscale(pmul(p1_3, p2_3), -sinA / 36),
    pscale(pmul(p1_7, p2), sinA / 5040),
    pscale(pmul(p1_2, p7), -cosA * half),
    pscale(pmul(pmul(p1, p2), p6), -cosA),
    pscale(pmul(pmul(p1, p3), p5), -cosA),
    pscale(pmul(p1, p4_2), -cosA * half),
    pscale(pmul(p2_2, p5), -cosA * half),
    pscale(pmul(pmul(p2, p3), p4), -cosA),
    pscale(p3_3, -cosA / 6),
    pscale(pmul(p1_4, p5), cosA / 24),
    pscale(pmul(p1_3, pmul(p2, p4)), cosA / 6),
    pscale(pmul(p1_3, p3_2), cosA / 12),
    pscale(pmul(p1_2, pmul(p2_2, p3)), cosA / 4),
    pscale(pmul(p1, p2_4), cosA / 24),
    pscale(pmul(p1_6, p3), -cosA / 720),
    pscale(pmul(p1_5, p2_2), -cosA / 240),
    pscale(p1_9, cosA / 362880))
b9 = padd(
    pscale(q9, cosB),
    pscale(pmul(q1, q8), -sinB),
    pscale(pmul(q2, q7), -sinB),
    pscale(pmul(q3, q6), -sinB),
    pscale(pmul(q4, q5), -sinB),
    pscale(pmul(q1_3, q6), sinB / 6),
    pscale(pmul(q1_2, pmul(q2, q5)), sinB * half),
    pscale(pmul(q1_2, pmul(q3, q4)), sinB * half),
    pscale(pmul(q1, pmul(q2_2, q4)), sinB * half),
    pscale(pmul(q1, pmul(q2, q3_2)), sinB * half),
    pscale(pmul(q2_3, q3), sinB / 6),
    pscale(pmul(q1_5, q4), -sinB / 120),
    pscale(pmul(q1_4, pmul(q2, q3)), -sinB / 24),
    pscale(pmul(q1_3, q2_3), -sinB / 36),
    pscale(pmul(q1_7, q2), sinB / 5040),
    pscale(pmul(q1_2, q7), -cosB * half),
    pscale(pmul(pmul(q1, q2), q6), -cosB),
    pscale(pmul(pmul(q1, q3), q5), -cosB),
    pscale(pmul(q1, q4_2), -cosB * half),
    pscale(pmul(q2_2, q5), -cosB * half),
    pscale(pmul(pmul(q2, q3), q4), -cosB),
    pscale(q3_3, -cosB / 6),
    pscale(pmul(q1_4, q5), cosB / 24),
    pscale(pmul(q1_3, pmul(q2, q4)), cosB / 6),
    pscale(pmul(q1_3, q3_2), cosB / 12),
    pscale(pmul(q1_2, pmul(q2_2, q3)), cosB / 4),
    pscale(pmul(q1, q2_4), cosB / 24),
    pscale(pmul(q1_6, q3), -cosB / 720),
    pscale(pmul(q1_5, q2_2), -cosB / 240),
    pscale(q1_9, cosB / 362880))
# cos(2u-pi/4) j^-9 coeff = [cos R + sin R]_9:
#   r9 - r1r8 - r2r7 - r3r6 - r4r5 - r1^2r7/2 - r1r2r6 - r1r3r5
#   - r1r4^2/2 - r2^2r5/2 - r2r3r4 - r3^3/6 + r1^3r6/6
#   + r1^2r2r5/2 + r1^2r3r4/2 + r1r2^2r4/2 + r1r2r3^2/2 + r2^3r3/6
#   + r1^4r5/24 + r1^3r2r4/6 + r1^3r3^2/12 + r1^2r2^2r3/4 + r1r2^4/24
#   - r1^5r4/120 - r1^4r2r3/24 - r1^3r2^3/36 - r1^6r3/720
#   - r1^5r2^2/240 + r1^7r2/5040 + r1^9/362880
cos9 = padd(
    r9,
    pscale(pmul(r1, r8), -1),
    pscale(pmul(r2, r7), -1),
    pscale(pmul(r3, r6), -1),
    pscale(pmul(r4, r5), -1),
    pscale(pmul(r1_2, r7), -half),
    pscale(pmul(pmul(r1, r2), r6), -1),
    pscale(pmul(pmul(r1, r3), r5), -1),
    pscale(pmul(r1, r4_2), -half),
    pscale(pmul(r2_2, r5), -half),
    pscale(pmul(pmul(r2, r3), r4), -1),
    pscale(r3_3, -D(1) / 6),
    pscale(pmul(r1_3, r6), D(1) / 6),
    pscale(pmul(r1_2, pmul(r2, r5)), half),
    pscale(pmul(r1_2, pmul(r3, r4)), half),
    pscale(pmul(r1, pmul(r2_2, r4)), half),
    pscale(pmul(r1, pmul(r2, r3_2)), half),
    pscale(pmul(r2_3, r3), D(1) / 6),
    pscale(pmul(r1_4, r5), D(1) / 24),
    pscale(pmul(r1_3, pmul(r2, r4)), D(1) / 6),
    pscale(pmul(r1_3, r3_2), D(1) / 12),
    pscale(pmul(r1_2, pmul(r2_2, r3)), D(1) / 4),
    pscale(pmul(r1, r2_4), D(1) / 24),
    pscale(pmul(r1_5, r4), -D(1) / 120),
    pscale(pmul(r1_4, pmul(r2, r3)), -D(1) / 24),
    pscale(pmul(r1_3, r2_3), -D(1) / 36),
    pscale(pmul(r1_6, r3), -D(1) / 720),
    pscale(pmul(r1_5, r2_2), -D(1) / 240),
    pscale(pmul(r1_7, r2), D(1) / 5040),
    pscale(r1_9, D(1) / 362880))
R_poly = padd(pscale(cos9, SQ2 * half),
              pscale(padd(pmul(const(sinA), b9), pmul(a1, b8),
                          pmul(a2, b7), pmul(a3, b6), pmul(a4, b5),
                          pmul(a5, b4), pmul(a6, b3), pmul(a7, b2),
                          pmul(a8, b1), pscale(a9, sinB)), 2))

# ---------- tenth order (for e10) ----------
p10 = padd(pmul(pscale(VAR, TAU), pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, VAR))))))))),   # tau(b^10+2b^9)
          pscale(pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, VAR)))))))), 2 * TAU))
q10 = padd(pmul(pscale(VAR, TAU), pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, VAR))))))))),   # tau(b^10+b^9/2)
          pscale(pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, VAR)))))))), TAU * half))
r10 = pscale(pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, VAR)))))))), 2 * TAU)        # 2 tau b^9
# additional named power polys (10th order needs p1^8, p1^10 and 5^2)
p1_8 = pmul(p1_7, p1); p1_10 = pmul(p1_9, p1); p5_2 = pmul(p5, p5)
q1_8 = pmul(q1_7, q1); q1_10 = pmul(q1_9, q1); q5_2 = pmul(q5, q5)
r1_8 = pmul(r1_7, r1); r1_10 = pmul(r1_9, r1); r5_2 = pmul(r5, r5)
# a10/b10/cos10 machine-generated from the composition table
# (multiset coefficient = perms/m!; [sin X]_10 = sum_{m odd}
# (-1)^((m-1)/2)[X^m]_10/m!, [cos X]_10 = sum_{m even} (-1)^(m/2)[X^m]_10/m!):
a10 = padd(
    pscale(p10, cosA),   # [sin X]_10 m=1
    pscale(pmul(p1, p9), sinA * D(-1)),
    pscale(pmul(p2, p8), sinA * D(-1)),
    pscale(pmul(p3, p7), sinA * D(-1)),
    pscale(pmul(p4, p6), sinA * D(-1)),
    pscale(p5_2, sinA * D(-1) / D(2)),
    pscale(pmul(p1_3, p7), sinA * D(1) / D(6)),
    pscale(pmul(p1_2, pmul(p2, p6)), sinA * D(1) / D(2)),
    pscale(pmul(p1_2, pmul(p3, p5)), sinA * D(1) / D(2)),
    pscale(pmul(p1_2, p4_2), sinA * D(1) / D(4)),
    pscale(pmul(p1, pmul(p2_2, p5)), sinA * D(1) / D(2)),
    pscale(pmul(p1, pmul(p2, pmul(p3, p4))), sinA * D(1)),
    pscale(pmul(p1, p3_3), sinA * D(1) / D(6)),
    pscale(pmul(p2_3, p4), sinA * D(1) / D(6)),
    pscale(pmul(p2_2, p3_2), sinA * D(1) / D(4)),
    pscale(pmul(p1_5, p5), sinA * D(-1) / D(120)),
    pscale(pmul(p1_4, pmul(p2, p4)), sinA * D(-1) / D(24)),
    pscale(pmul(p1_4, p3_2), sinA * D(-1) / D(48)),
    pscale(pmul(p1_3, pmul(p2_2, p3)), sinA * D(-1) / D(12)),
    pscale(pmul(p1_2, p2_4), sinA * D(-1) / D(48)),
    pscale(pmul(p1_7, p3), sinA * D(1) / D(5040)),
    pscale(pmul(p1_6, p2_2), sinA * D(1) / D(1440)),
    pscale(p1_10, sinA * D(-1) / D(3628800)),
    pscale(pmul(p1_2, p8), cosA * D(-1) / D(2)),
    pscale(pmul(p1, pmul(p2, p7)), cosA * D(-1)),
    pscale(pmul(p1, pmul(p3, p6)), cosA * D(-1)),
    pscale(pmul(p1, pmul(p4, p5)), cosA * D(-1)),
    pscale(pmul(p2_2, p6), cosA * D(-1) / D(2)),
    pscale(pmul(p2, pmul(p3, p5)), cosA * D(-1)),
    pscale(pmul(p2, p4_2), cosA * D(-1) / D(2)),
    pscale(pmul(p3_2, p4), cosA * D(-1) / D(2)),
    pscale(pmul(p1_4, p6), cosA * D(1) / D(24)),
    pscale(pmul(p1_3, pmul(p2, p5)), cosA * D(1) / D(6)),
    pscale(pmul(p1_3, pmul(p3, p4)), cosA * D(1) / D(6)),
    pscale(pmul(p1_2, pmul(p2_2, p4)), cosA * D(1) / D(4)),
    pscale(pmul(p1_2, pmul(p2, p3_2)), cosA * D(1) / D(4)),
    pscale(pmul(p1, pmul(p2_3, p3)), cosA * D(1) / D(6)),
    pscale(p2_5, cosA * D(1) / D(120)),
    pscale(pmul(p1_6, p4), cosA * D(-1) / D(720)),
    pscale(pmul(p1_5, pmul(p2, p3)), cosA * D(-1) / D(120)),
    pscale(pmul(p1_4, p2_3), cosA * D(-1) / D(144)),
    pscale(pmul(p1_8, p2), cosA * D(1) / D(40320)),
)
b10 = padd(
    pscale(q10, cosB),   # [sin X]_10 m=1
    pscale(pmul(q1, q9), sinB * D(-1)),
    pscale(pmul(q2, q8), sinB * D(-1)),
    pscale(pmul(q3, q7), sinB * D(-1)),
    pscale(pmul(q4, q6), sinB * D(-1)),
    pscale(q5_2, sinB * D(-1) / D(2)),
    pscale(pmul(q1_3, q7), sinB * D(1) / D(6)),
    pscale(pmul(q1_2, pmul(q2, q6)), sinB * D(1) / D(2)),
    pscale(pmul(q1_2, pmul(q3, q5)), sinB * D(1) / D(2)),
    pscale(pmul(q1_2, q4_2), sinB * D(1) / D(4)),
    pscale(pmul(q1, pmul(q2_2, q5)), sinB * D(1) / D(2)),
    pscale(pmul(q1, pmul(q2, pmul(q3, q4))), sinB * D(1)),
    pscale(pmul(q1, q3_3), sinB * D(1) / D(6)),
    pscale(pmul(q2_3, q4), sinB * D(1) / D(6)),
    pscale(pmul(q2_2, q3_2), sinB * D(1) / D(4)),
    pscale(pmul(q1_5, q5), sinB * D(-1) / D(120)),
    pscale(pmul(q1_4, pmul(q2, q4)), sinB * D(-1) / D(24)),
    pscale(pmul(q1_4, q3_2), sinB * D(-1) / D(48)),
    pscale(pmul(q1_3, pmul(q2_2, q3)), sinB * D(-1) / D(12)),
    pscale(pmul(q1_2, q2_4), sinB * D(-1) / D(48)),
    pscale(pmul(q1_7, q3), sinB * D(1) / D(5040)),
    pscale(pmul(q1_6, q2_2), sinB * D(1) / D(1440)),
    pscale(q1_10, sinB * D(-1) / D(3628800)),
    pscale(pmul(q1_2, q8), cosB * D(-1) / D(2)),
    pscale(pmul(q1, pmul(q2, q7)), cosB * D(-1)),
    pscale(pmul(q1, pmul(q3, q6)), cosB * D(-1)),
    pscale(pmul(q1, pmul(q4, q5)), cosB * D(-1)),
    pscale(pmul(q2_2, q6), cosB * D(-1) / D(2)),
    pscale(pmul(q2, pmul(q3, q5)), cosB * D(-1)),
    pscale(pmul(q2, q4_2), cosB * D(-1) / D(2)),
    pscale(pmul(q3_2, q4), cosB * D(-1) / D(2)),
    pscale(pmul(q1_4, q6), cosB * D(1) / D(24)),
    pscale(pmul(q1_3, pmul(q2, q5)), cosB * D(1) / D(6)),
    pscale(pmul(q1_3, pmul(q3, q4)), cosB * D(1) / D(6)),
    pscale(pmul(q1_2, pmul(q2_2, q4)), cosB * D(1) / D(4)),
    pscale(pmul(q1_2, pmul(q2, q3_2)), cosB * D(1) / D(4)),
    pscale(pmul(q1, pmul(q2_3, q3)), cosB * D(1) / D(6)),
    pscale(q2_5, cosB * D(1) / D(120)),
    pscale(pmul(q1_6, q4), cosB * D(-1) / D(720)),
    pscale(pmul(q1_5, pmul(q2, q3)), cosB * D(-1) / D(120)),
    pscale(pmul(q1_4, q2_3), cosB * D(-1) / D(144)),
    pscale(pmul(q1_8, q2), cosB * D(1) / D(40320)),
)
cos10 = padd(
    r10,   # [sin R]_10 m=1
    pscale(pmul(r1, r9), D(-1)),
    pscale(pmul(r2, r8), D(-1)),
    pscale(pmul(r3, r7), D(-1)),
    pscale(pmul(r4, r6), D(-1)),
    pscale(r5_2, D(-1) / D(2)),
    pscale(pmul(r1_3, r7), D(1) / D(6)),
    pscale(pmul(r1_2, pmul(r2, r6)), D(1) / D(2)),
    pscale(pmul(r1_2, pmul(r3, r5)), D(1) / D(2)),
    pscale(pmul(r1_2, r4_2), D(1) / D(4)),
    pscale(pmul(r1, pmul(r2_2, r5)), D(1) / D(2)),
    pscale(pmul(r1, pmul(r2, pmul(r3, r4))), D(1)),
    pscale(pmul(r1, r3_3), D(1) / D(6)),
    pscale(pmul(r2_3, r4), D(1) / D(6)),
    pscale(pmul(r2_2, r3_2), D(1) / D(4)),
    pscale(pmul(r1_5, r5), D(-1) / D(120)),
    pscale(pmul(r1_4, pmul(r2, r4)), D(-1) / D(24)),
    pscale(pmul(r1_4, r3_2), D(-1) / D(48)),
    pscale(pmul(r1_3, pmul(r2_2, r3)), D(-1) / D(12)),
    pscale(pmul(r1_2, r2_4), D(-1) / D(48)),
    pscale(pmul(r1_7, r3), D(1) / D(5040)),
    pscale(pmul(r1_6, r2_2), D(1) / D(1440)),
    pscale(r1_10, D(-1) / D(3628800)),
    pscale(pmul(r1_2, r8), D(-1) / D(2)),
    pscale(pmul(r1, pmul(r2, r7)), D(-1)),
    pscale(pmul(r1, pmul(r3, r6)), D(-1)),
    pscale(pmul(r1, pmul(r4, r5)), D(-1)),
    pscale(pmul(r2_2, r6), D(-1) / D(2)),
    pscale(pmul(r2, pmul(r3, r5)), D(-1)),
    pscale(pmul(r2, r4_2), D(-1) / D(2)),
    pscale(pmul(r3_2, r4), D(-1) / D(2)),
    pscale(pmul(r1_4, r6), D(1) / D(24)),
    pscale(pmul(r1_3, pmul(r2, r5)), D(1) / D(6)),
    pscale(pmul(r1_3, pmul(r3, r4)), D(1) / D(6)),
    pscale(pmul(r1_2, pmul(r2_2, r4)), D(1) / D(4)),
    pscale(pmul(r1_2, pmul(r2, r3_2)), D(1) / D(4)),
    pscale(pmul(r1, pmul(r2_3, r3)), D(1) / D(6)),
    pscale(r2_5, D(1) / D(120)),
    pscale(pmul(r1_6, r4), D(-1) / D(720)),
    pscale(pmul(r1_5, pmul(r2, r3)), D(-1) / D(120)),
    pscale(pmul(r1_4, r2_3), D(-1) / D(144)),
    pscale(pmul(r1_8, r2), D(1) / D(40320)),
)
S_poly = padd(pscale(cos10, SQ2 * half),
              pscale(padd(pmul(const(sinA), b10), pmul(a1, b9),
                          pmul(a2, b8), pmul(a3, b7), pmul(a4, b6),
                          pmul(a5, b5), pmul(a6, b4), pmul(a7, b3),
                          pmul(a8, b2), pmul(a9, b1),
                          pscale(a10, sinB)), 2))

# ---------- eleventh order (for e11) ----------
p11 = padd(pmul(pscale(VAR, TAU), pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, VAR)))))))))),   # tau(b^11+2b^10)
          pscale(pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, VAR))))))))), 2 * TAU))
q11 = padd(pmul(pscale(VAR, TAU), pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, VAR)))))))))),   # tau(b^11+b^10/2)
          pscale(pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, VAR))))))))), TAU * half))
r11 = pscale(pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, VAR))))))))), 2 * TAU)        # 2 tau b^10
# additional named power polys (11th order needs only p1^11; all other
# groups p2..p10, p2_2..p2_5, p3_2, p3_3, p4_2, p5_2 already exist)
p1_11 = pmul(p1_10, p1); q1_11 = pmul(q1_10, q1); r1_11 = pmul(r1_10, r1)
# a11/b11/cos11 machine-generated from the composition table
# (multiset coefficient = perms/m!; [sin X]_11 = sum_{m odd}
# (-1)^((m-1)/2)[X^m]_11/m!, [cos X]_11 = sum_{m even} (-1)^(m/2)[X^m]_11/m!):
a11 = padd(
    pscale(p11, cosA),   # [sin X]_11 m=1
    pscale(pmul(p1, p10), sinA * D(-1)),
    pscale(pmul(p2, p9), sinA * D(-1)),
    pscale(pmul(p3, p8), sinA * D(-1)),
    pscale(pmul(p4, p7), sinA * D(-1)),
    pscale(pmul(p5, p6), sinA * D(-1)),
    pscale(pmul(p1_3, p8), sinA * D(1) / D(6)),
    pscale(pmul(p1_2, pmul(p2, p7)), sinA * D(1) / D(2)),
    pscale(pmul(p1_2, pmul(p3, p6)), sinA * D(1) / D(2)),
    pscale(pmul(p1_2, pmul(p4, p5)), sinA * D(1) / D(2)),
    pscale(pmul(p1, pmul(p2_2, p6)), sinA * D(1) / D(2)),
    pscale(pmul(p1, pmul(p2, pmul(p3, p5))), sinA * D(1)),
    pscale(pmul(p1, pmul(p2, p4_2)), sinA * D(1) / D(2)),
    pscale(pmul(p1, pmul(p3_2, p4)), sinA * D(1) / D(2)),
    pscale(pmul(p2_3, p5), sinA * D(1) / D(6)),
    pscale(pmul(p2_2, pmul(p3, p4)), sinA * D(1) / D(2)),
    pscale(pmul(p2, p3_3), sinA * D(1) / D(6)),
    pscale(pmul(p1_5, p6), sinA * D(-1) / D(120)),
    pscale(pmul(p1_4, pmul(p2, p5)), sinA * D(-1) / D(24)),
    pscale(pmul(p1_4, pmul(p3, p4)), sinA * D(-1) / D(24)),
    pscale(pmul(p1_3, pmul(p2_2, p4)), sinA * D(-1) / D(12)),
    pscale(pmul(p1_3, pmul(p2, p3_2)), sinA * D(-1) / D(12)),
    pscale(pmul(p1_2, pmul(p2_3, p3)), sinA * D(-1) / D(12)),
    pscale(pmul(p1, p2_5), sinA * D(-1) / D(120)),
    pscale(pmul(p1_7, p4), sinA * D(1) / D(5040)),
    pscale(pmul(p1_6, pmul(p2, p3)), sinA * D(1) / D(720)),
    pscale(pmul(p1_5, p2_3), sinA * D(1) / D(720)),
    pscale(pmul(p1_9, p2), sinA * D(-1) / D(362880)),
    pscale(pmul(p1_2, p9), cosA * D(-1) / D(2)),
    pscale(pmul(p1, pmul(p2, p8)), cosA * D(-1)),
    pscale(pmul(p1, pmul(p3, p7)), cosA * D(-1)),
    pscale(pmul(p1, pmul(p4, p6)), cosA * D(-1)),
    pscale(pmul(p1, p5_2), cosA * D(-1) / D(2)),
    pscale(pmul(p2_2, p7), cosA * D(-1) / D(2)),
    pscale(pmul(p2, pmul(p3, p6)), cosA * D(-1)),
    pscale(pmul(p2, pmul(p4, p5)), cosA * D(-1)),
    pscale(pmul(p3_2, p5), cosA * D(-1) / D(2)),
    pscale(pmul(p3, p4_2), cosA * D(-1) / D(2)),
    pscale(pmul(p1_4, p7), cosA * D(1) / D(24)),
    pscale(pmul(p1_3, pmul(p2, p6)), cosA * D(1) / D(6)),
    pscale(pmul(p1_3, pmul(p3, p5)), cosA * D(1) / D(6)),
    pscale(pmul(p1_3, p4_2), cosA * D(1) / D(12)),
    pscale(pmul(p1_2, pmul(p2_2, p5)), cosA * D(1) / D(4)),
    pscale(pmul(p1_2, pmul(p2, pmul(p3, p4))), cosA * D(1) / D(2)),
    pscale(pmul(p1_2, p3_3), cosA * D(1) / D(12)),
    pscale(pmul(p1, pmul(p2_3, p4)), cosA * D(1) / D(6)),
    pscale(pmul(p1, pmul(p2_2, p3_2)), cosA * D(1) / D(4)),
    pscale(pmul(p2_4, p3), cosA * D(1) / D(24)),
    pscale(pmul(p1_6, p5), cosA * D(-1) / D(720)),
    pscale(pmul(p1_5, pmul(p2, p4)), cosA * D(-1) / D(120)),
    pscale(pmul(p1_5, p3_2), cosA * D(-1) / D(240)),
    pscale(pmul(p1_4, pmul(p2_2, p3)), cosA * D(-1) / D(48)),
    pscale(pmul(p1_3, p2_4), cosA * D(-1) / D(144)),
    pscale(pmul(p1_8, p3), cosA * D(1) / D(40320)),
    pscale(pmul(p1_7, p2_2), cosA * D(1) / D(10080)),
    pscale(p1_11, cosA * D(-1) / D(39916800)),
)
b11 = padd(
    pscale(q11, cosB),   # [sin X]_11 m=1
    pscale(pmul(q1, q10), sinB * D(-1)),
    pscale(pmul(q2, q9), sinB * D(-1)),
    pscale(pmul(q3, q8), sinB * D(-1)),
    pscale(pmul(q4, q7), sinB * D(-1)),
    pscale(pmul(q5, q6), sinB * D(-1)),
    pscale(pmul(q1_3, q8), sinB * D(1) / D(6)),
    pscale(pmul(q1_2, pmul(q2, q7)), sinB * D(1) / D(2)),
    pscale(pmul(q1_2, pmul(q3, q6)), sinB * D(1) / D(2)),
    pscale(pmul(q1_2, pmul(q4, q5)), sinB * D(1) / D(2)),
    pscale(pmul(q1, pmul(q2_2, q6)), sinB * D(1) / D(2)),
    pscale(pmul(q1, pmul(q2, pmul(q3, q5))), sinB * D(1)),
    pscale(pmul(q1, pmul(q2, q4_2)), sinB * D(1) / D(2)),
    pscale(pmul(q1, pmul(q3_2, q4)), sinB * D(1) / D(2)),
    pscale(pmul(q2_3, q5), sinB * D(1) / D(6)),
    pscale(pmul(q2_2, pmul(q3, q4)), sinB * D(1) / D(2)),
    pscale(pmul(q2, q3_3), sinB * D(1) / D(6)),
    pscale(pmul(q1_5, q6), sinB * D(-1) / D(120)),
    pscale(pmul(q1_4, pmul(q2, q5)), sinB * D(-1) / D(24)),
    pscale(pmul(q1_4, pmul(q3, q4)), sinB * D(-1) / D(24)),
    pscale(pmul(q1_3, pmul(q2_2, q4)), sinB * D(-1) / D(12)),
    pscale(pmul(q1_3, pmul(q2, q3_2)), sinB * D(-1) / D(12)),
    pscale(pmul(q1_2, pmul(q2_3, q3)), sinB * D(-1) / D(12)),
    pscale(pmul(q1, q2_5), sinB * D(-1) / D(120)),
    pscale(pmul(q1_7, q4), sinB * D(1) / D(5040)),
    pscale(pmul(q1_6, pmul(q2, q3)), sinB * D(1) / D(720)),
    pscale(pmul(q1_5, q2_3), sinB * D(1) / D(720)),
    pscale(pmul(q1_9, q2), sinB * D(-1) / D(362880)),
    pscale(pmul(q1_2, q9), cosB * D(-1) / D(2)),
    pscale(pmul(q1, pmul(q2, q8)), cosB * D(-1)),
    pscale(pmul(q1, pmul(q3, q7)), cosB * D(-1)),
    pscale(pmul(q1, pmul(q4, q6)), cosB * D(-1)),
    pscale(pmul(q1, q5_2), cosB * D(-1) / D(2)),
    pscale(pmul(q2_2, q7), cosB * D(-1) / D(2)),
    pscale(pmul(q2, pmul(q3, q6)), cosB * D(-1)),
    pscale(pmul(q2, pmul(q4, q5)), cosB * D(-1)),
    pscale(pmul(q3_2, q5), cosB * D(-1) / D(2)),
    pscale(pmul(q3, q4_2), cosB * D(-1) / D(2)),
    pscale(pmul(q1_4, q7), cosB * D(1) / D(24)),
    pscale(pmul(q1_3, pmul(q2, q6)), cosB * D(1) / D(6)),
    pscale(pmul(q1_3, pmul(q3, q5)), cosB * D(1) / D(6)),
    pscale(pmul(q1_3, q4_2), cosB * D(1) / D(12)),
    pscale(pmul(q1_2, pmul(q2_2, q5)), cosB * D(1) / D(4)),
    pscale(pmul(q1_2, pmul(q2, pmul(q3, q4))), cosB * D(1) / D(2)),
    pscale(pmul(q1_2, q3_3), cosB * D(1) / D(12)),
    pscale(pmul(q1, pmul(q2_3, q4)), cosB * D(1) / D(6)),
    pscale(pmul(q1, pmul(q2_2, q3_2)), cosB * D(1) / D(4)),
    pscale(pmul(q2_4, q3), cosB * D(1) / D(24)),
    pscale(pmul(q1_6, q5), cosB * D(-1) / D(720)),
    pscale(pmul(q1_5, pmul(q2, q4)), cosB * D(-1) / D(120)),
    pscale(pmul(q1_5, q3_2), cosB * D(-1) / D(240)),
    pscale(pmul(q1_4, pmul(q2_2, q3)), cosB * D(-1) / D(48)),
    pscale(pmul(q1_3, q2_4), cosB * D(-1) / D(144)),
    pscale(pmul(q1_8, q3), cosB * D(1) / D(40320)),
    pscale(pmul(q1_7, q2_2), cosB * D(1) / D(10080)),
    pscale(q1_11, cosB * D(-1) / D(39916800)),
)
cos11 = padd(
    r11,   # [sin R]_11 m=1
    pscale(pmul(r1, r10), D(-1)),
    pscale(pmul(r2, r9), D(-1)),
    pscale(pmul(r3, r8), D(-1)),
    pscale(pmul(r4, r7), D(-1)),
    pscale(pmul(r5, r6), D(-1)),
    pscale(pmul(r1_3, r8), D(1) / D(6)),
    pscale(pmul(r1_2, pmul(r2, r7)), D(1) / D(2)),
    pscale(pmul(r1_2, pmul(r3, r6)), D(1) / D(2)),
    pscale(pmul(r1_2, pmul(r4, r5)), D(1) / D(2)),
    pscale(pmul(r1, pmul(r2_2, r6)), D(1) / D(2)),
    pscale(pmul(r1, pmul(r2, pmul(r3, r5))), D(1)),
    pscale(pmul(r1, pmul(r2, r4_2)), D(1) / D(2)),
    pscale(pmul(r1, pmul(r3_2, r4)), D(1) / D(2)),
    pscale(pmul(r2_3, r5), D(1) / D(6)),
    pscale(pmul(r2_2, pmul(r3, r4)), D(1) / D(2)),
    pscale(pmul(r2, r3_3), D(1) / D(6)),
    pscale(pmul(r1_5, r6), D(-1) / D(120)),
    pscale(pmul(r1_4, pmul(r2, r5)), D(-1) / D(24)),
    pscale(pmul(r1_4, pmul(r3, r4)), D(-1) / D(24)),
    pscale(pmul(r1_3, pmul(r2_2, r4)), D(-1) / D(12)),
    pscale(pmul(r1_3, pmul(r2, r3_2)), D(-1) / D(12)),
    pscale(pmul(r1_2, pmul(r2_3, r3)), D(-1) / D(12)),
    pscale(pmul(r1, r2_5), D(-1) / D(120)),
    pscale(pmul(r1_7, r4), D(1) / D(5040)),
    pscale(pmul(r1_6, pmul(r2, r3)), D(1) / D(720)),
    pscale(pmul(r1_5, r2_3), D(1) / D(720)),
    pscale(pmul(r1_9, r2), D(-1) / D(362880)),
    pscale(pmul(r1_2, r9), D(-1) / D(2)),
    pscale(pmul(r1, pmul(r2, r8)), D(-1)),
    pscale(pmul(r1, pmul(r3, r7)), D(-1)),
    pscale(pmul(r1, pmul(r4, r6)), D(-1)),
    pscale(pmul(r1, r5_2), D(-1) / D(2)),
    pscale(pmul(r2_2, r7), D(-1) / D(2)),
    pscale(pmul(r2, pmul(r3, r6)), D(-1)),
    pscale(pmul(r2, pmul(r4, r5)), D(-1)),
    pscale(pmul(r3_2, r5), D(-1) / D(2)),
    pscale(pmul(r3, r4_2), D(-1) / D(2)),
    pscale(pmul(r1_4, r7), D(1) / D(24)),
    pscale(pmul(r1_3, pmul(r2, r6)), D(1) / D(6)),
    pscale(pmul(r1_3, pmul(r3, r5)), D(1) / D(6)),
    pscale(pmul(r1_3, r4_2), D(1) / D(12)),
    pscale(pmul(r1_2, pmul(r2_2, r5)), D(1) / D(4)),
    pscale(pmul(r1_2, pmul(r2, pmul(r3, r4))), D(1) / D(2)),
    pscale(pmul(r1_2, r3_3), D(1) / D(12)),
    pscale(pmul(r1, pmul(r2_3, r4)), D(1) / D(6)),
    pscale(pmul(r1, pmul(r2_2, r3_2)), D(1) / D(4)),
    pscale(pmul(r2_4, r3), D(1) / D(24)),
    pscale(pmul(r1_6, r5), D(-1) / D(720)),
    pscale(pmul(r1_5, pmul(r2, r4)), D(-1) / D(120)),
    pscale(pmul(r1_5, r3_2), D(-1) / D(240)),
    pscale(pmul(r1_4, pmul(r2_2, r3)), D(-1) / D(48)),
    pscale(pmul(r1_3, r2_4), D(-1) / D(144)),
    pscale(pmul(r1_8, r3), D(1) / D(40320)),
    pscale(pmul(r1_7, r2_2), D(1) / D(10080)),
    pscale(r1_11, D(-1) / D(39916800)),
)
T_poly = padd(pscale(cos11, SQ2 * half),
              pscale(padd(pmul(const(sinA), b11), pmul(a1, b10),
                          pmul(a2, b9), pmul(a3, b8), pmul(a4, b7),
                          pmul(a5, b6), pmul(a6, b5), pmul(a7, b4),
                          pmul(a8, b3), pmul(a9, b2), pmul(a10, b1),
                          pscale(a11, sinB)), 2))

# ---------- twelfth order (for e12) ----------
p12 = padd(pmul(pscale(VAR, TAU), pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, VAR))))))))))),   # tau(b^12+2b^11)
          pscale(pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, VAR)))))))))), 2 * TAU))
q12 = padd(pmul(pscale(VAR, TAU), pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, VAR))))))))))),   # tau(b^12+b^11/2)
          pscale(pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, VAR)))))))))), TAU * half))
r12 = pscale(pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, VAR)))))))))), 2 * TAU)        # 2 tau b^11
# additional named power polys (12th order needs p6^2, p4^3, p3^4, p2^6,
# p1^12; all others already exist)
p6_2 = pmul(p6, p6); p4_3 = pmul(p4_2, p4); p3_4 = pmul(p3_3, p3)
p2_6 = pmul(p2_5, p2); p1_12 = pmul(p1_11, p1)
q6_2 = pmul(q6, q6); q4_3 = pmul(q4_2, q4); q3_4 = pmul(q3_3, q3)
q2_6 = pmul(q2_5, q2); q1_12 = pmul(q1_11, q1)
r6_2 = pmul(r6, r6); r4_3 = pmul(r4_2, r4); r3_4 = pmul(r3_3, r3)
r2_6 = pmul(r2_5, r2); r1_12 = pmul(r1_11, r1)
# a12/b12/cos12 machine-generated from the composition table
# (multiset coefficient = perms/m!; [sin X]_12 = sum_{m odd}
# (-1)^((m-1)/2)[X^m]_12/m!, [cos X]_12 = sum_{m even} (-1)^(m/2)[X^m]_12/m!):
a12 = padd(
    pscale(p12, cosA),   # [sin X]_12 m=1
    pscale(pmul(p1, p11), sinA * D(-1)),
    pscale(pmul(p2, p10), sinA * D(-1)),
    pscale(pmul(p3, p9), sinA * D(-1)),
    pscale(pmul(p4, p8), sinA * D(-1)),
    pscale(pmul(p5, p7), sinA * D(-1)),
    pscale(p6_2, sinA * D(-1) / D(2)),
    pscale(pmul(p1_3, p9), sinA * D(1) / D(6)),
    pscale(pmul(p1_2, pmul(p2, p8)), sinA * D(1) / D(2)),
    pscale(pmul(p1_2, pmul(p3, p7)), sinA * D(1) / D(2)),
    pscale(pmul(p1_2, pmul(p4, p6)), sinA * D(1) / D(2)),
    pscale(pmul(p1_2, p5_2), sinA * D(1) / D(4)),
    pscale(pmul(p1, pmul(p2_2, p7)), sinA * D(1) / D(2)),
    pscale(pmul(p1, pmul(p2, pmul(p3, p6))), sinA * D(1)),
    pscale(pmul(p1, pmul(p2, pmul(p4, p5))), sinA * D(1)),
    pscale(pmul(p1, pmul(p3_2, p5)), sinA * D(1) / D(2)),
    pscale(pmul(p1, pmul(p3, p4_2)), sinA * D(1) / D(2)),
    pscale(pmul(p2_3, p6), sinA * D(1) / D(6)),
    pscale(pmul(p2_2, pmul(p3, p5)), sinA * D(1) / D(2)),
    pscale(pmul(p2_2, p4_2), sinA * D(1) / D(4)),
    pscale(pmul(p2, pmul(p3_2, p4)), sinA * D(1) / D(2)),
    pscale(p3_4, sinA * D(1) / D(24)),
    pscale(pmul(p1_5, p7), sinA * D(-1) / D(120)),
    pscale(pmul(p1_4, pmul(p2, p6)), sinA * D(-1) / D(24)),
    pscale(pmul(p1_4, pmul(p3, p5)), sinA * D(-1) / D(24)),
    pscale(pmul(p1_4, p4_2), sinA * D(-1) / D(48)),
    pscale(pmul(p1_3, pmul(p2_2, p5)), sinA * D(-1) / D(12)),
    pscale(pmul(p1_3, pmul(p2, pmul(p3, p4))), sinA * D(-1) / D(6)),
    pscale(pmul(p1_3, p3_3), sinA * D(-1) / D(36)),
    pscale(pmul(p1_2, pmul(p2_3, p4)), sinA * D(-1) / D(12)),
    pscale(pmul(p1_2, pmul(p2_2, p3_2)), sinA * D(-1) / D(8)),
    pscale(pmul(p1, pmul(p2_4, p3)), sinA * D(-1) / D(24)),
    pscale(p2_6, sinA * D(-1) / D(720)),
    pscale(pmul(p1_7, p5), sinA * D(1) / D(5040)),
    pscale(pmul(p1_6, pmul(p2, p4)), sinA * D(1) / D(720)),
    pscale(pmul(p1_6, p3_2), sinA * D(1) / D(1440)),
    pscale(pmul(p1_5, pmul(p2_2, p3)), sinA * D(1) / D(240)),
    pscale(pmul(p1_4, p2_4), sinA * D(1) / D(576)),
    pscale(pmul(p1_9, p3), sinA * D(-1) / D(362880)),
    pscale(pmul(p1_8, p2_2), sinA * D(-1) / D(80640)),
    pscale(p1_12, sinA * D(1) / D(479001600)),
    pscale(pmul(p1_2, p10), cosA * D(-1) / D(2)),
    pscale(pmul(p1, pmul(p2, p9)), cosA * D(-1)),
    pscale(pmul(p1, pmul(p3, p8)), cosA * D(-1)),
    pscale(pmul(p1, pmul(p4, p7)), cosA * D(-1)),
    pscale(pmul(p1, pmul(p5, p6)), cosA * D(-1)),
    pscale(pmul(p2_2, p8), cosA * D(-1) / D(2)),
    pscale(pmul(p2, pmul(p3, p7)), cosA * D(-1)),
    pscale(pmul(p2, pmul(p4, p6)), cosA * D(-1)),
    pscale(pmul(p2, p5_2), cosA * D(-1) / D(2)),
    pscale(pmul(p3_2, p6), cosA * D(-1) / D(2)),
    pscale(pmul(p3, pmul(p4, p5)), cosA * D(-1)),
    pscale(p4_3, cosA * D(-1) / D(6)),
    pscale(pmul(p1_4, p8), cosA * D(1) / D(24)),
    pscale(pmul(p1_3, pmul(p2, p7)), cosA * D(1) / D(6)),
    pscale(pmul(p1_3, pmul(p3, p6)), cosA * D(1) / D(6)),
    pscale(pmul(p1_3, pmul(p4, p5)), cosA * D(1) / D(6)),
    pscale(pmul(p1_2, pmul(p2_2, p6)), cosA * D(1) / D(4)),
    pscale(pmul(p1_2, pmul(p2, pmul(p3, p5))), cosA * D(1) / D(2)),
    pscale(pmul(p1_2, pmul(p2, p4_2)), cosA * D(1) / D(4)),
    pscale(pmul(p1_2, pmul(p3_2, p4)), cosA * D(1) / D(4)),
    pscale(pmul(p1, pmul(p2_3, p5)), cosA * D(1) / D(6)),
    pscale(pmul(p1, pmul(p2_2, pmul(p3, p4))), cosA * D(1) / D(2)),
    pscale(pmul(p1, pmul(p2, p3_3)), cosA * D(1) / D(6)),
    pscale(pmul(p2_4, p4), cosA * D(1) / D(24)),
    pscale(pmul(p2_3, p3_2), cosA * D(1) / D(12)),
    pscale(pmul(p1_6, p6), cosA * D(-1) / D(720)),
    pscale(pmul(p1_5, pmul(p2, p5)), cosA * D(-1) / D(120)),
    pscale(pmul(p1_5, pmul(p3, p4)), cosA * D(-1) / D(120)),
    pscale(pmul(p1_4, pmul(p2_2, p4)), cosA * D(-1) / D(48)),
    pscale(pmul(p1_4, pmul(p2, p3_2)), cosA * D(-1) / D(48)),
    pscale(pmul(p1_3, pmul(p2_3, p3)), cosA * D(-1) / D(36)),
    pscale(pmul(p1_2, p2_5), cosA * D(-1) / D(240)),
    pscale(pmul(p1_8, p4), cosA * D(1) / D(40320)),
    pscale(pmul(p1_7, pmul(p2, p3)), cosA * D(1) / D(5040)),
    pscale(pmul(p1_6, p2_3), cosA * D(1) / D(4320)),
    pscale(pmul(p1_10, p2), cosA * D(-1) / D(3628800)),
)
b12 = padd(
    pscale(q12, cosB),   # [sin X]_12 m=1
    pscale(pmul(q1, q11), sinB * D(-1)),
    pscale(pmul(q2, q10), sinB * D(-1)),
    pscale(pmul(q3, q9), sinB * D(-1)),
    pscale(pmul(q4, q8), sinB * D(-1)),
    pscale(pmul(q5, q7), sinB * D(-1)),
    pscale(q6_2, sinB * D(-1) / D(2)),
    pscale(pmul(q1_3, q9), sinB * D(1) / D(6)),
    pscale(pmul(q1_2, pmul(q2, q8)), sinB * D(1) / D(2)),
    pscale(pmul(q1_2, pmul(q3, q7)), sinB * D(1) / D(2)),
    pscale(pmul(q1_2, pmul(q4, q6)), sinB * D(1) / D(2)),
    pscale(pmul(q1_2, q5_2), sinB * D(1) / D(4)),
    pscale(pmul(q1, pmul(q2_2, q7)), sinB * D(1) / D(2)),
    pscale(pmul(q1, pmul(q2, pmul(q3, q6))), sinB * D(1)),
    pscale(pmul(q1, pmul(q2, pmul(q4, q5))), sinB * D(1)),
    pscale(pmul(q1, pmul(q3_2, q5)), sinB * D(1) / D(2)),
    pscale(pmul(q1, pmul(q3, q4_2)), sinB * D(1) / D(2)),
    pscale(pmul(q2_3, q6), sinB * D(1) / D(6)),
    pscale(pmul(q2_2, pmul(q3, q5)), sinB * D(1) / D(2)),
    pscale(pmul(q2_2, q4_2), sinB * D(1) / D(4)),
    pscale(pmul(q2, pmul(q3_2, q4)), sinB * D(1) / D(2)),
    pscale(q3_4, sinB * D(1) / D(24)),
    pscale(pmul(q1_5, q7), sinB * D(-1) / D(120)),
    pscale(pmul(q1_4, pmul(q2, q6)), sinB * D(-1) / D(24)),
    pscale(pmul(q1_4, pmul(q3, q5)), sinB * D(-1) / D(24)),
    pscale(pmul(q1_4, q4_2), sinB * D(-1) / D(48)),
    pscale(pmul(q1_3, pmul(q2_2, q5)), sinB * D(-1) / D(12)),
    pscale(pmul(q1_3, pmul(q2, pmul(q3, q4))), sinB * D(-1) / D(6)),
    pscale(pmul(q1_3, q3_3), sinB * D(-1) / D(36)),
    pscale(pmul(q1_2, pmul(q2_3, q4)), sinB * D(-1) / D(12)),
    pscale(pmul(q1_2, pmul(q2_2, q3_2)), sinB * D(-1) / D(8)),
    pscale(pmul(q1, pmul(q2_4, q3)), sinB * D(-1) / D(24)),
    pscale(q2_6, sinB * D(-1) / D(720)),
    pscale(pmul(q1_7, q5), sinB * D(1) / D(5040)),
    pscale(pmul(q1_6, pmul(q2, q4)), sinB * D(1) / D(720)),
    pscale(pmul(q1_6, q3_2), sinB * D(1) / D(1440)),
    pscale(pmul(q1_5, pmul(q2_2, q3)), sinB * D(1) / D(240)),
    pscale(pmul(q1_4, q2_4), sinB * D(1) / D(576)),
    pscale(pmul(q1_9, q3), sinB * D(-1) / D(362880)),
    pscale(pmul(q1_8, q2_2), sinB * D(-1) / D(80640)),
    pscale(q1_12, sinB * D(1) / D(479001600)),
    pscale(pmul(q1_2, q10), cosB * D(-1) / D(2)),
    pscale(pmul(q1, pmul(q2, q9)), cosB * D(-1)),
    pscale(pmul(q1, pmul(q3, q8)), cosB * D(-1)),
    pscale(pmul(q1, pmul(q4, q7)), cosB * D(-1)),
    pscale(pmul(q1, pmul(q5, q6)), cosB * D(-1)),
    pscale(pmul(q2_2, q8), cosB * D(-1) / D(2)),
    pscale(pmul(q2, pmul(q3, q7)), cosB * D(-1)),
    pscale(pmul(q2, pmul(q4, q6)), cosB * D(-1)),
    pscale(pmul(q2, q5_2), cosB * D(-1) / D(2)),
    pscale(pmul(q3_2, q6), cosB * D(-1) / D(2)),
    pscale(pmul(q3, pmul(q4, q5)), cosB * D(-1)),
    pscale(q4_3, cosB * D(-1) / D(6)),
    pscale(pmul(q1_4, q8), cosB * D(1) / D(24)),
    pscale(pmul(q1_3, pmul(q2, q7)), cosB * D(1) / D(6)),
    pscale(pmul(q1_3, pmul(q3, q6)), cosB * D(1) / D(6)),
    pscale(pmul(q1_3, pmul(q4, q5)), cosB * D(1) / D(6)),
    pscale(pmul(q1_2, pmul(q2_2, q6)), cosB * D(1) / D(4)),
    pscale(pmul(q1_2, pmul(q2, pmul(q3, q5))), cosB * D(1) / D(2)),
    pscale(pmul(q1_2, pmul(q2, q4_2)), cosB * D(1) / D(4)),
    pscale(pmul(q1_2, pmul(q3_2, q4)), cosB * D(1) / D(4)),
    pscale(pmul(q1, pmul(q2_3, q5)), cosB * D(1) / D(6)),
    pscale(pmul(q1, pmul(q2_2, pmul(q3, q4))), cosB * D(1) / D(2)),
    pscale(pmul(q1, pmul(q2, q3_3)), cosB * D(1) / D(6)),
    pscale(pmul(q2_4, q4), cosB * D(1) / D(24)),
    pscale(pmul(q2_3, q3_2), cosB * D(1) / D(12)),
    pscale(pmul(q1_6, q6), cosB * D(-1) / D(720)),
    pscale(pmul(q1_5, pmul(q2, q5)), cosB * D(-1) / D(120)),
    pscale(pmul(q1_5, pmul(q3, q4)), cosB * D(-1) / D(120)),
    pscale(pmul(q1_4, pmul(q2_2, q4)), cosB * D(-1) / D(48)),
    pscale(pmul(q1_4, pmul(q2, q3_2)), cosB * D(-1) / D(48)),
    pscale(pmul(q1_3, pmul(q2_3, q3)), cosB * D(-1) / D(36)),
    pscale(pmul(q1_2, q2_5), cosB * D(-1) / D(240)),
    pscale(pmul(q1_8, q4), cosB * D(1) / D(40320)),
    pscale(pmul(q1_7, pmul(q2, q3)), cosB * D(1) / D(5040)),
    pscale(pmul(q1_6, q2_3), cosB * D(1) / D(4320)),
    pscale(pmul(q1_10, q2), cosB * D(-1) / D(3628800)),
)
cos12 = padd(
    r12,   # [sin R]_12 m=1
    pscale(pmul(r1, r11), D(-1)),
    pscale(pmul(r2, r10), D(-1)),
    pscale(pmul(r3, r9), D(-1)),
    pscale(pmul(r4, r8), D(-1)),
    pscale(pmul(r5, r7), D(-1)),
    pscale(r6_2, D(-1) / D(2)),
    pscale(pmul(r1_3, r9), D(1) / D(6)),
    pscale(pmul(r1_2, pmul(r2, r8)), D(1) / D(2)),
    pscale(pmul(r1_2, pmul(r3, r7)), D(1) / D(2)),
    pscale(pmul(r1_2, pmul(r4, r6)), D(1) / D(2)),
    pscale(pmul(r1_2, r5_2), D(1) / D(4)),
    pscale(pmul(r1, pmul(r2_2, r7)), D(1) / D(2)),
    pscale(pmul(r1, pmul(r2, pmul(r3, r6))), D(1)),
    pscale(pmul(r1, pmul(r2, pmul(r4, r5))), D(1)),
    pscale(pmul(r1, pmul(r3_2, r5)), D(1) / D(2)),
    pscale(pmul(r1, pmul(r3, r4_2)), D(1) / D(2)),
    pscale(pmul(r2_3, r6), D(1) / D(6)),
    pscale(pmul(r2_2, pmul(r3, r5)), D(1) / D(2)),
    pscale(pmul(r2_2, r4_2), D(1) / D(4)),
    pscale(pmul(r2, pmul(r3_2, r4)), D(1) / D(2)),
    pscale(r3_4, D(1) / D(24)),
    pscale(pmul(r1_5, r7), D(-1) / D(120)),
    pscale(pmul(r1_4, pmul(r2, r6)), D(-1) / D(24)),
    pscale(pmul(r1_4, pmul(r3, r5)), D(-1) / D(24)),
    pscale(pmul(r1_4, r4_2), D(-1) / D(48)),
    pscale(pmul(r1_3, pmul(r2_2, r5)), D(-1) / D(12)),
    pscale(pmul(r1_3, pmul(r2, pmul(r3, r4))), D(-1) / D(6)),
    pscale(pmul(r1_3, r3_3), D(-1) / D(36)),
    pscale(pmul(r1_2, pmul(r2_3, r4)), D(-1) / D(12)),
    pscale(pmul(r1_2, pmul(r2_2, r3_2)), D(-1) / D(8)),
    pscale(pmul(r1, pmul(r2_4, r3)), D(-1) / D(24)),
    pscale(r2_6, D(-1) / D(720)),
    pscale(pmul(r1_7, r5), D(1) / D(5040)),
    pscale(pmul(r1_6, pmul(r2, r4)), D(1) / D(720)),
    pscale(pmul(r1_6, r3_2), D(1) / D(1440)),
    pscale(pmul(r1_5, pmul(r2_2, r3)), D(1) / D(240)),
    pscale(pmul(r1_4, r2_4), D(1) / D(576)),
    pscale(pmul(r1_9, r3), D(-1) / D(362880)),
    pscale(pmul(r1_8, r2_2), D(-1) / D(80640)),
    pscale(r1_12, D(1) / D(479001600)),
    pscale(pmul(r1_2, r10), D(-1) / D(2)),
    pscale(pmul(r1, pmul(r2, r9)), D(-1)),
    pscale(pmul(r1, pmul(r3, r8)), D(-1)),
    pscale(pmul(r1, pmul(r4, r7)), D(-1)),
    pscale(pmul(r1, pmul(r5, r6)), D(-1)),
    pscale(pmul(r2_2, r8), D(-1) / D(2)),
    pscale(pmul(r2, pmul(r3, r7)), D(-1)),
    pscale(pmul(r2, pmul(r4, r6)), D(-1)),
    pscale(pmul(r2, r5_2), D(-1) / D(2)),
    pscale(pmul(r3_2, r6), D(-1) / D(2)),
    pscale(pmul(r3, pmul(r4, r5)), D(-1)),
    pscale(r4_3, D(-1) / D(6)),
    pscale(pmul(r1_4, r8), D(1) / D(24)),
    pscale(pmul(r1_3, pmul(r2, r7)), D(1) / D(6)),
    pscale(pmul(r1_3, pmul(r3, r6)), D(1) / D(6)),
    pscale(pmul(r1_3, pmul(r4, r5)), D(1) / D(6)),
    pscale(pmul(r1_2, pmul(r2_2, r6)), D(1) / D(4)),
    pscale(pmul(r1_2, pmul(r2, pmul(r3, r5))), D(1) / D(2)),
    pscale(pmul(r1_2, pmul(r2, r4_2)), D(1) / D(4)),
    pscale(pmul(r1_2, pmul(r3_2, r4)), D(1) / D(4)),
    pscale(pmul(r1, pmul(r2_3, r5)), D(1) / D(6)),
    pscale(pmul(r1, pmul(r2_2, pmul(r3, r4))), D(1) / D(2)),
    pscale(pmul(r1, pmul(r2, r3_3)), D(1) / D(6)),
    pscale(pmul(r2_4, r4), D(1) / D(24)),
    pscale(pmul(r2_3, r3_2), D(1) / D(12)),
    pscale(pmul(r1_6, r6), D(-1) / D(720)),
    pscale(pmul(r1_5, pmul(r2, r5)), D(-1) / D(120)),
    pscale(pmul(r1_5, pmul(r3, r4)), D(-1) / D(120)),
    pscale(pmul(r1_4, pmul(r2_2, r4)), D(-1) / D(48)),
    pscale(pmul(r1_4, pmul(r2, r3_2)), D(-1) / D(48)),
    pscale(pmul(r1_3, pmul(r2_3, r3)), D(-1) / D(36)),
    pscale(pmul(r1_2, r2_5), D(-1) / D(240)),
    pscale(pmul(r1_8, r4), D(1) / D(40320)),
    pscale(pmul(r1_7, pmul(r2, r3)), D(1) / D(5040)),
    pscale(pmul(r1_6, r2_3), D(1) / D(4320)),
    pscale(pmul(r1_10, r2), D(-1) / D(3628800)),
)
U_poly = padd(pscale(cos12, SQ2 * half),
              pscale(padd(pmul(const(sinA), b12), pmul(a1, b11),
                          pmul(a2, b10), pmul(a3, b9), pmul(a4, b8),
                          pmul(a5, b7), pmul(a6, b6), pmul(a7, b5),
                          pmul(a8, b4), pmul(a9, b3), pmul(a10, b2),
                          pmul(a11, b1),
                          pscale(a12, sinB)), 2))

# ---------- thirteenth order (for e13) ----------
p13 = padd(pmul(pscale(VAR, TAU), pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, VAR)))))))))))),   # tau(b^13+2b^12)
          pscale(pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, VAR))))))))))), 2 * TAU))
q13 = padd(pmul(pscale(VAR, TAU), pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, VAR)))))))))))),   # tau(b^13+b^12/2)
          pscale(pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, VAR))))))))))), TAU * half))
r13 = pscale(pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, VAR))))))))))), 2 * TAU)        # 2 tau b^12
# additional named power polys (13th order needs only p1^13; all other
# repeated-power names already exist from the 10th..12th-order blocks)
p1_13 = pmul(p1_12, p1)
q1_13 = pmul(q1_12, q1)
r1_13 = pmul(r1_12, r1)
# a13/b13/cos13 machine-generated from the composition table
# (multiset coefficient = perms/m! = 1/prod(cnt!); [sin X]_13 =
# sum_{m odd} (-1)^((m-1)/2)[X^m]_13/m!, [cos X]_13 likewise m even):
a13 = padd(
    pscale(p13, cosA),   # [sin X]_13 m=1
    pscale(pmul(p1, p12), sinA * D(-1)),
    pscale(pmul(p2, p11), sinA * D(-1)),
    pscale(pmul(p3, p10), sinA * D(-1)),
    pscale(pmul(p4, p9), sinA * D(-1)),
    pscale(pmul(p5, p8), sinA * D(-1)),
    pscale(pmul(p6, p7), sinA * D(-1)),
    pscale(pmul(p1_3, p10), sinA * D(1) / D(6)),
    pscale(pmul(p1_2, pmul(p2, p9)), sinA * D(1) / D(2)),
    pscale(pmul(p1_2, pmul(p3, p8)), sinA * D(1) / D(2)),
    pscale(pmul(p1_2, pmul(p4, p7)), sinA * D(1) / D(2)),
    pscale(pmul(p1_2, pmul(p5, p6)), sinA * D(1) / D(2)),
    pscale(pmul(p1, pmul(p2_2, p8)), sinA * D(1) / D(2)),
    pscale(pmul(p1, pmul(p2, pmul(p3, p7))), sinA * D(1)),
    pscale(pmul(p1, pmul(p2, pmul(p4, p6))), sinA * D(1)),
    pscale(pmul(p1, pmul(p2, p5_2)), sinA * D(1) / D(2)),
    pscale(pmul(p1, pmul(p3_2, p6)), sinA * D(1) / D(2)),
    pscale(pmul(p1, pmul(p3, pmul(p4, p5))), sinA * D(1)),
    pscale(pmul(p1, p4_3), sinA * D(1) / D(6)),
    pscale(pmul(p2_3, p7), sinA * D(1) / D(6)),
    pscale(pmul(p2_2, pmul(p3, p6)), sinA * D(1) / D(2)),
    pscale(pmul(p2_2, pmul(p4, p5)), sinA * D(1) / D(2)),
    pscale(pmul(p2, pmul(p3_2, p5)), sinA * D(1) / D(2)),
    pscale(pmul(p2, pmul(p3, p4_2)), sinA * D(1) / D(2)),
    pscale(pmul(p3_3, p4), sinA * D(1) / D(6)),
    pscale(pmul(p1_5, p8), sinA * D(-1) / D(120)),
    pscale(pmul(p1_4, pmul(p2, p7)), sinA * D(-1) / D(24)),
    pscale(pmul(p1_4, pmul(p3, p6)), sinA * D(-1) / D(24)),
    pscale(pmul(p1_4, pmul(p4, p5)), sinA * D(-1) / D(24)),
    pscale(pmul(p1_3, pmul(p2_2, p6)), sinA * D(-1) / D(12)),
    pscale(pmul(p1_3, pmul(p2, pmul(p3, p5))), sinA * D(-1) / D(6)),
    pscale(pmul(p1_3, pmul(p2, p4_2)), sinA * D(-1) / D(12)),
    pscale(pmul(p1_3, pmul(p3_2, p4)), sinA * D(-1) / D(12)),
    pscale(pmul(p1_2, pmul(p2_3, p5)), sinA * D(-1) / D(12)),
    pscale(pmul(p1_2, pmul(p2_2, pmul(p3, p4))), sinA * D(-1) / D(4)),
    pscale(pmul(p1_2, pmul(p2, p3_3)), sinA * D(-1) / D(12)),
    pscale(pmul(p1, pmul(p2_4, p4)), sinA * D(-1) / D(24)),
    pscale(pmul(p1, pmul(p2_3, p3_2)), sinA * D(-1) / D(12)),
    pscale(pmul(p2_5, p3), sinA * D(-1) / D(120)),
    pscale(pmul(p1_7, p6), sinA * D(1) / D(5040)),
    pscale(pmul(p1_6, pmul(p2, p5)), sinA * D(1) / D(720)),
    pscale(pmul(p1_6, pmul(p3, p4)), sinA * D(1) / D(720)),
    pscale(pmul(p1_5, pmul(p2_2, p4)), sinA * D(1) / D(240)),
    pscale(pmul(p1_5, pmul(p2, p3_2)), sinA * D(1) / D(240)),
    pscale(pmul(p1_4, pmul(p2_3, p3)), sinA * D(1) / D(144)),
    pscale(pmul(p1_3, p2_5), sinA * D(1) / D(720)),
    pscale(pmul(p1_9, p4), sinA * D(-1) / D(362880)),
    pscale(pmul(p1_8, pmul(p2, p3)), sinA * D(-1) / D(40320)),
    pscale(pmul(p1_7, p2_3), sinA * D(-1) / D(30240)),
    pscale(pmul(p1_11, p2), sinA * D(1) / D(39916800)),
    pscale(pmul(p1_2, p11), cosA * D(-1) / D(2)),
    pscale(pmul(p1, pmul(p2, p10)), cosA * D(-1)),
    pscale(pmul(p1, pmul(p3, p9)), cosA * D(-1)),
    pscale(pmul(p1, pmul(p4, p8)), cosA * D(-1)),
    pscale(pmul(p1, pmul(p5, p7)), cosA * D(-1)),
    pscale(pmul(p1, p6_2), cosA * D(-1) / D(2)),
    pscale(pmul(p2_2, p9), cosA * D(-1) / D(2)),
    pscale(pmul(p2, pmul(p3, p8)), cosA * D(-1)),
    pscale(pmul(p2, pmul(p4, p7)), cosA * D(-1)),
    pscale(pmul(p2, pmul(p5, p6)), cosA * D(-1)),
    pscale(pmul(p3_2, p7), cosA * D(-1) / D(2)),
    pscale(pmul(p3, pmul(p4, p6)), cosA * D(-1)),
    pscale(pmul(p3, p5_2), cosA * D(-1) / D(2)),
    pscale(pmul(p4_2, p5), cosA * D(-1) / D(2)),
    pscale(pmul(p1_4, p9), cosA * D(1) / D(24)),
    pscale(pmul(p1_3, pmul(p2, p8)), cosA * D(1) / D(6)),
    pscale(pmul(p1_3, pmul(p3, p7)), cosA * D(1) / D(6)),
    pscale(pmul(p1_3, pmul(p4, p6)), cosA * D(1) / D(6)),
    pscale(pmul(p1_3, p5_2), cosA * D(1) / D(12)),
    pscale(pmul(p1_2, pmul(p2_2, p7)), cosA * D(1) / D(4)),
    pscale(pmul(p1_2, pmul(p2, pmul(p3, p6))), cosA * D(1) / D(2)),
    pscale(pmul(p1_2, pmul(p2, pmul(p4, p5))), cosA * D(1) / D(2)),
    pscale(pmul(p1_2, pmul(p3_2, p5)), cosA * D(1) / D(4)),
    pscale(pmul(p1_2, pmul(p3, p4_2)), cosA * D(1) / D(4)),
    pscale(pmul(p1, pmul(p2_3, p6)), cosA * D(1) / D(6)),
    pscale(pmul(p1, pmul(p2_2, pmul(p3, p5))), cosA * D(1) / D(2)),
    pscale(pmul(p1, pmul(p2_2, p4_2)), cosA * D(1) / D(4)),
    pscale(pmul(p1, pmul(p2, pmul(p3_2, p4))), cosA * D(1) / D(2)),
    pscale(pmul(p1, p3_4), cosA * D(1) / D(24)),
    pscale(pmul(p2_4, p5), cosA * D(1) / D(24)),
    pscale(pmul(p2_3, pmul(p3, p4)), cosA * D(1) / D(6)),
    pscale(pmul(p2_2, p3_3), cosA * D(1) / D(12)),
    pscale(pmul(p1_6, p7), cosA * D(-1) / D(720)),
    pscale(pmul(p1_5, pmul(p2, p6)), cosA * D(-1) / D(120)),
    pscale(pmul(p1_5, pmul(p3, p5)), cosA * D(-1) / D(120)),
    pscale(pmul(p1_5, p4_2), cosA * D(-1) / D(240)),
    pscale(pmul(p1_4, pmul(p2_2, p5)), cosA * D(-1) / D(48)),
    pscale(pmul(p1_4, pmul(p2, pmul(p3, p4))), cosA * D(-1) / D(24)),
    pscale(pmul(p1_4, p3_3), cosA * D(-1) / D(144)),
    pscale(pmul(p1_3, pmul(p2_3, p4)), cosA * D(-1) / D(36)),
    pscale(pmul(p1_3, pmul(p2_2, p3_2)), cosA * D(-1) / D(24)),
    pscale(pmul(p1_2, pmul(p2_4, p3)), cosA * D(-1) / D(48)),
    pscale(pmul(p1, p2_6), cosA * D(-1) / D(720)),
    pscale(pmul(p1_8, p5), cosA * D(1) / D(40320)),
    pscale(pmul(p1_7, pmul(p2, p4)), cosA * D(1) / D(5040)),
    pscale(pmul(p1_7, p3_2), cosA * D(1) / D(10080)),
    pscale(pmul(p1_6, pmul(p2_2, p3)), cosA * D(1) / D(1440)),
    pscale(pmul(p1_5, p2_4), cosA * D(1) / D(2880)),
    pscale(pmul(p1_10, p3), cosA * D(-1) / D(3628800)),
    pscale(pmul(p1_9, p2_2), cosA * D(-1) / D(725760)),
    pscale(p1_13, cosA * D(1) / D(6227020800)),
)
b13 = padd(
    pscale(q13, cosB),   # [sin X]_13 m=1
    pscale(pmul(q1, q12), sinB * D(-1)),
    pscale(pmul(q2, q11), sinB * D(-1)),
    pscale(pmul(q3, q10), sinB * D(-1)),
    pscale(pmul(q4, q9), sinB * D(-1)),
    pscale(pmul(q5, q8), sinB * D(-1)),
    pscale(pmul(q6, q7), sinB * D(-1)),
    pscale(pmul(q1_3, q10), sinB * D(1) / D(6)),
    pscale(pmul(q1_2, pmul(q2, q9)), sinB * D(1) / D(2)),
    pscale(pmul(q1_2, pmul(q3, q8)), sinB * D(1) / D(2)),
    pscale(pmul(q1_2, pmul(q4, q7)), sinB * D(1) / D(2)),
    pscale(pmul(q1_2, pmul(q5, q6)), sinB * D(1) / D(2)),
    pscale(pmul(q1, pmul(q2_2, q8)), sinB * D(1) / D(2)),
    pscale(pmul(q1, pmul(q2, pmul(q3, q7))), sinB * D(1)),
    pscale(pmul(q1, pmul(q2, pmul(q4, q6))), sinB * D(1)),
    pscale(pmul(q1, pmul(q2, q5_2)), sinB * D(1) / D(2)),
    pscale(pmul(q1, pmul(q3_2, q6)), sinB * D(1) / D(2)),
    pscale(pmul(q1, pmul(q3, pmul(q4, q5))), sinB * D(1)),
    pscale(pmul(q1, q4_3), sinB * D(1) / D(6)),
    pscale(pmul(q2_3, q7), sinB * D(1) / D(6)),
    pscale(pmul(q2_2, pmul(q3, q6)), sinB * D(1) / D(2)),
    pscale(pmul(q2_2, pmul(q4, q5)), sinB * D(1) / D(2)),
    pscale(pmul(q2, pmul(q3_2, q5)), sinB * D(1) / D(2)),
    pscale(pmul(q2, pmul(q3, q4_2)), sinB * D(1) / D(2)),
    pscale(pmul(q3_3, q4), sinB * D(1) / D(6)),
    pscale(pmul(q1_5, q8), sinB * D(-1) / D(120)),
    pscale(pmul(q1_4, pmul(q2, q7)), sinB * D(-1) / D(24)),
    pscale(pmul(q1_4, pmul(q3, q6)), sinB * D(-1) / D(24)),
    pscale(pmul(q1_4, pmul(q4, q5)), sinB * D(-1) / D(24)),
    pscale(pmul(q1_3, pmul(q2_2, q6)), sinB * D(-1) / D(12)),
    pscale(pmul(q1_3, pmul(q2, pmul(q3, q5))), sinB * D(-1) / D(6)),
    pscale(pmul(q1_3, pmul(q2, q4_2)), sinB * D(-1) / D(12)),
    pscale(pmul(q1_3, pmul(q3_2, q4)), sinB * D(-1) / D(12)),
    pscale(pmul(q1_2, pmul(q2_3, q5)), sinB * D(-1) / D(12)),
    pscale(pmul(q1_2, pmul(q2_2, pmul(q3, q4))), sinB * D(-1) / D(4)),
    pscale(pmul(q1_2, pmul(q2, q3_3)), sinB * D(-1) / D(12)),
    pscale(pmul(q1, pmul(q2_4, q4)), sinB * D(-1) / D(24)),
    pscale(pmul(q1, pmul(q2_3, q3_2)), sinB * D(-1) / D(12)),
    pscale(pmul(q2_5, q3), sinB * D(-1) / D(120)),
    pscale(pmul(q1_7, q6), sinB * D(1) / D(5040)),
    pscale(pmul(q1_6, pmul(q2, q5)), sinB * D(1) / D(720)),
    pscale(pmul(q1_6, pmul(q3, q4)), sinB * D(1) / D(720)),
    pscale(pmul(q1_5, pmul(q2_2, q4)), sinB * D(1) / D(240)),
    pscale(pmul(q1_5, pmul(q2, q3_2)), sinB * D(1) / D(240)),
    pscale(pmul(q1_4, pmul(q2_3, q3)), sinB * D(1) / D(144)),
    pscale(pmul(q1_3, q2_5), sinB * D(1) / D(720)),
    pscale(pmul(q1_9, q4), sinB * D(-1) / D(362880)),
    pscale(pmul(q1_8, pmul(q2, q3)), sinB * D(-1) / D(40320)),
    pscale(pmul(q1_7, q2_3), sinB * D(-1) / D(30240)),
    pscale(pmul(q1_11, q2), sinB * D(1) / D(39916800)),
    pscale(pmul(q1_2, q11), cosB * D(-1) / D(2)),
    pscale(pmul(q1, pmul(q2, q10)), cosB * D(-1)),
    pscale(pmul(q1, pmul(q3, q9)), cosB * D(-1)),
    pscale(pmul(q1, pmul(q4, q8)), cosB * D(-1)),
    pscale(pmul(q1, pmul(q5, q7)), cosB * D(-1)),
    pscale(pmul(q1, q6_2), cosB * D(-1) / D(2)),
    pscale(pmul(q2_2, q9), cosB * D(-1) / D(2)),
    pscale(pmul(q2, pmul(q3, q8)), cosB * D(-1)),
    pscale(pmul(q2, pmul(q4, q7)), cosB * D(-1)),
    pscale(pmul(q2, pmul(q5, q6)), cosB * D(-1)),
    pscale(pmul(q3_2, q7), cosB * D(-1) / D(2)),
    pscale(pmul(q3, pmul(q4, q6)), cosB * D(-1)),
    pscale(pmul(q3, q5_2), cosB * D(-1) / D(2)),
    pscale(pmul(q4_2, q5), cosB * D(-1) / D(2)),
    pscale(pmul(q1_4, q9), cosB * D(1) / D(24)),
    pscale(pmul(q1_3, pmul(q2, q8)), cosB * D(1) / D(6)),
    pscale(pmul(q1_3, pmul(q3, q7)), cosB * D(1) / D(6)),
    pscale(pmul(q1_3, pmul(q4, q6)), cosB * D(1) / D(6)),
    pscale(pmul(q1_3, q5_2), cosB * D(1) / D(12)),
    pscale(pmul(q1_2, pmul(q2_2, q7)), cosB * D(1) / D(4)),
    pscale(pmul(q1_2, pmul(q2, pmul(q3, q6))), cosB * D(1) / D(2)),
    pscale(pmul(q1_2, pmul(q2, pmul(q4, q5))), cosB * D(1) / D(2)),
    pscale(pmul(q1_2, pmul(q3_2, q5)), cosB * D(1) / D(4)),
    pscale(pmul(q1_2, pmul(q3, q4_2)), cosB * D(1) / D(4)),
    pscale(pmul(q1, pmul(q2_3, q6)), cosB * D(1) / D(6)),
    pscale(pmul(q1, pmul(q2_2, pmul(q3, q5))), cosB * D(1) / D(2)),
    pscale(pmul(q1, pmul(q2_2, q4_2)), cosB * D(1) / D(4)),
    pscale(pmul(q1, pmul(q2, pmul(q3_2, q4))), cosB * D(1) / D(2)),
    pscale(pmul(q1, q3_4), cosB * D(1) / D(24)),
    pscale(pmul(q2_4, q5), cosB * D(1) / D(24)),
    pscale(pmul(q2_3, pmul(q3, q4)), cosB * D(1) / D(6)),
    pscale(pmul(q2_2, q3_3), cosB * D(1) / D(12)),
    pscale(pmul(q1_6, q7), cosB * D(-1) / D(720)),
    pscale(pmul(q1_5, pmul(q2, q6)), cosB * D(-1) / D(120)),
    pscale(pmul(q1_5, pmul(q3, q5)), cosB * D(-1) / D(120)),
    pscale(pmul(q1_5, q4_2), cosB * D(-1) / D(240)),
    pscale(pmul(q1_4, pmul(q2_2, q5)), cosB * D(-1) / D(48)),
    pscale(pmul(q1_4, pmul(q2, pmul(q3, q4))), cosB * D(-1) / D(24)),
    pscale(pmul(q1_4, q3_3), cosB * D(-1) / D(144)),
    pscale(pmul(q1_3, pmul(q2_3, q4)), cosB * D(-1) / D(36)),
    pscale(pmul(q1_3, pmul(q2_2, q3_2)), cosB * D(-1) / D(24)),
    pscale(pmul(q1_2, pmul(q2_4, q3)), cosB * D(-1) / D(48)),
    pscale(pmul(q1, q2_6), cosB * D(-1) / D(720)),
    pscale(pmul(q1_8, q5), cosB * D(1) / D(40320)),
    pscale(pmul(q1_7, pmul(q2, q4)), cosB * D(1) / D(5040)),
    pscale(pmul(q1_7, q3_2), cosB * D(1) / D(10080)),
    pscale(pmul(q1_6, pmul(q2_2, q3)), cosB * D(1) / D(1440)),
    pscale(pmul(q1_5, q2_4), cosB * D(1) / D(2880)),
    pscale(pmul(q1_10, q3), cosB * D(-1) / D(3628800)),
    pscale(pmul(q1_9, q2_2), cosB * D(-1) / D(725760)),
    pscale(q1_13, cosB * D(1) / D(6227020800)),
)
cos13 = padd(
    r13,   # [sin R]_13 m=1
    pscale(pmul(r1, r12), D(-1)),
    pscale(pmul(r2, r11), D(-1)),
    pscale(pmul(r3, r10), D(-1)),
    pscale(pmul(r4, r9), D(-1)),
    pscale(pmul(r5, r8), D(-1)),
    pscale(pmul(r6, r7), D(-1)),
    pscale(pmul(r1_3, r10), D(1) / D(6)),
    pscale(pmul(r1_2, pmul(r2, r9)), D(1) / D(2)),
    pscale(pmul(r1_2, pmul(r3, r8)), D(1) / D(2)),
    pscale(pmul(r1_2, pmul(r4, r7)), D(1) / D(2)),
    pscale(pmul(r1_2, pmul(r5, r6)), D(1) / D(2)),
    pscale(pmul(r1, pmul(r2_2, r8)), D(1) / D(2)),
    pscale(pmul(r1, pmul(r2, pmul(r3, r7))), D(1)),
    pscale(pmul(r1, pmul(r2, pmul(r4, r6))), D(1)),
    pscale(pmul(r1, pmul(r2, r5_2)), D(1) / D(2)),
    pscale(pmul(r1, pmul(r3_2, r6)), D(1) / D(2)),
    pscale(pmul(r1, pmul(r3, pmul(r4, r5))), D(1)),
    pscale(pmul(r1, r4_3), D(1) / D(6)),
    pscale(pmul(r2_3, r7), D(1) / D(6)),
    pscale(pmul(r2_2, pmul(r3, r6)), D(1) / D(2)),
    pscale(pmul(r2_2, pmul(r4, r5)), D(1) / D(2)),
    pscale(pmul(r2, pmul(r3_2, r5)), D(1) / D(2)),
    pscale(pmul(r2, pmul(r3, r4_2)), D(1) / D(2)),
    pscale(pmul(r3_3, r4), D(1) / D(6)),
    pscale(pmul(r1_5, r8), D(-1) / D(120)),
    pscale(pmul(r1_4, pmul(r2, r7)), D(-1) / D(24)),
    pscale(pmul(r1_4, pmul(r3, r6)), D(-1) / D(24)),
    pscale(pmul(r1_4, pmul(r4, r5)), D(-1) / D(24)),
    pscale(pmul(r1_3, pmul(r2_2, r6)), D(-1) / D(12)),
    pscale(pmul(r1_3, pmul(r2, pmul(r3, r5))), D(-1) / D(6)),
    pscale(pmul(r1_3, pmul(r2, r4_2)), D(-1) / D(12)),
    pscale(pmul(r1_3, pmul(r3_2, r4)), D(-1) / D(12)),
    pscale(pmul(r1_2, pmul(r2_3, r5)), D(-1) / D(12)),
    pscale(pmul(r1_2, pmul(r2_2, pmul(r3, r4))), D(-1) / D(4)),
    pscale(pmul(r1_2, pmul(r2, r3_3)), D(-1) / D(12)),
    pscale(pmul(r1, pmul(r2_4, r4)), D(-1) / D(24)),
    pscale(pmul(r1, pmul(r2_3, r3_2)), D(-1) / D(12)),
    pscale(pmul(r2_5, r3), D(-1) / D(120)),
    pscale(pmul(r1_7, r6), D(1) / D(5040)),
    pscale(pmul(r1_6, pmul(r2, r5)), D(1) / D(720)),
    pscale(pmul(r1_6, pmul(r3, r4)), D(1) / D(720)),
    pscale(pmul(r1_5, pmul(r2_2, r4)), D(1) / D(240)),
    pscale(pmul(r1_5, pmul(r2, r3_2)), D(1) / D(240)),
    pscale(pmul(r1_4, pmul(r2_3, r3)), D(1) / D(144)),
    pscale(pmul(r1_3, r2_5), D(1) / D(720)),
    pscale(pmul(r1_9, r4), D(-1) / D(362880)),
    pscale(pmul(r1_8, pmul(r2, r3)), D(-1) / D(40320)),
    pscale(pmul(r1_7, r2_3), D(-1) / D(30240)),
    pscale(pmul(r1_11, r2), D(1) / D(39916800)),
    pscale(pmul(r1_2, r11), D(-1) / D(2)),
    pscale(pmul(r1, pmul(r2, r10)), D(-1)),
    pscale(pmul(r1, pmul(r3, r9)), D(-1)),
    pscale(pmul(r1, pmul(r4, r8)), D(-1)),
    pscale(pmul(r1, pmul(r5, r7)), D(-1)),
    pscale(pmul(r1, r6_2), D(-1) / D(2)),
    pscale(pmul(r2_2, r9), D(-1) / D(2)),
    pscale(pmul(r2, pmul(r3, r8)), D(-1)),
    pscale(pmul(r2, pmul(r4, r7)), D(-1)),
    pscale(pmul(r2, pmul(r5, r6)), D(-1)),
    pscale(pmul(r3_2, r7), D(-1) / D(2)),
    pscale(pmul(r3, pmul(r4, r6)), D(-1)),
    pscale(pmul(r3, r5_2), D(-1) / D(2)),
    pscale(pmul(r4_2, r5), D(-1) / D(2)),
    pscale(pmul(r1_4, r9), D(1) / D(24)),
    pscale(pmul(r1_3, pmul(r2, r8)), D(1) / D(6)),
    pscale(pmul(r1_3, pmul(r3, r7)), D(1) / D(6)),
    pscale(pmul(r1_3, pmul(r4, r6)), D(1) / D(6)),
    pscale(pmul(r1_3, r5_2), D(1) / D(12)),
    pscale(pmul(r1_2, pmul(r2_2, r7)), D(1) / D(4)),
    pscale(pmul(r1_2, pmul(r2, pmul(r3, r6))), D(1) / D(2)),
    pscale(pmul(r1_2, pmul(r2, pmul(r4, r5))), D(1) / D(2)),
    pscale(pmul(r1_2, pmul(r3_2, r5)), D(1) / D(4)),
    pscale(pmul(r1_2, pmul(r3, r4_2)), D(1) / D(4)),
    pscale(pmul(r1, pmul(r2_3, r6)), D(1) / D(6)),
    pscale(pmul(r1, pmul(r2_2, pmul(r3, r5))), D(1) / D(2)),
    pscale(pmul(r1, pmul(r2_2, r4_2)), D(1) / D(4)),
    pscale(pmul(r1, pmul(r2, pmul(r3_2, r4))), D(1) / D(2)),
    pscale(pmul(r1, r3_4), D(1) / D(24)),
    pscale(pmul(r2_4, r5), D(1) / D(24)),
    pscale(pmul(r2_3, pmul(r3, r4)), D(1) / D(6)),
    pscale(pmul(r2_2, r3_3), D(1) / D(12)),
    pscale(pmul(r1_6, r7), D(-1) / D(720)),
    pscale(pmul(r1_5, pmul(r2, r6)), D(-1) / D(120)),
    pscale(pmul(r1_5, pmul(r3, r5)), D(-1) / D(120)),
    pscale(pmul(r1_5, r4_2), D(-1) / D(240)),
    pscale(pmul(r1_4, pmul(r2_2, r5)), D(-1) / D(48)),
    pscale(pmul(r1_4, pmul(r2, pmul(r3, r4))), D(-1) / D(24)),
    pscale(pmul(r1_4, r3_3), D(-1) / D(144)),
    pscale(pmul(r1_3, pmul(r2_3, r4)), D(-1) / D(36)),
    pscale(pmul(r1_3, pmul(r2_2, r3_2)), D(-1) / D(24)),
    pscale(pmul(r1_2, pmul(r2_4, r3)), D(-1) / D(48)),
    pscale(pmul(r1, r2_6), D(-1) / D(720)),
    pscale(pmul(r1_8, r5), D(1) / D(40320)),
    pscale(pmul(r1_7, pmul(r2, r4)), D(1) / D(5040)),
    pscale(pmul(r1_7, r3_2), D(1) / D(10080)),
    pscale(pmul(r1_6, pmul(r2_2, r3)), D(1) / D(1440)),
    pscale(pmul(r1_5, r2_4), D(1) / D(2880)),
    pscale(pmul(r1_10, r3), D(-1) / D(3628800)),
    pscale(pmul(r1_9, r2_2), D(-1) / D(725760)),
    pscale(r1_13, D(1) / D(6227020800)),
)
V_poly = padd(pscale(cos13, SQ2 * half),
              pscale(padd(pmul(const(sinA), b13), pmul(a1, b12),
                          pmul(a2, b11), pmul(a3, b10), pmul(a4, b9),
                          pmul(a5, b8), pmul(a6, b7), pmul(a7, b6),
                          pmul(a8, b5), pmul(a9, b4), pmul(a10, b3),
                          pmul(a11, b2), pmul(a12, b1),
                          pscale(a13, sinB)), 2))

# ---------- fourteenth order (for e14) ----------
p14 = padd(pmul(pscale(VAR, TAU), pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, VAR))))))))))))),   # tau(b^14+2b^13)
          pscale(pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, VAR)))))))))))), 2 * TAU))
q14 = padd(pmul(pscale(VAR, TAU), pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, VAR))))))))))))),   # tau(b^14+b^13/2)
          pscale(pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, VAR)))))))))))), TAU * half))
r14 = pscale(pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, VAR)))))))))))), 2 * TAU)        # 2 tau b^13
# additional named power polys (14th order needs p7^2, p2^7, p1^14;
# 14 = 7+7 = 2*7 = 1*14 uniform partitions, unlike prime 13)
p7_2 = pmul(p7, p7); p2_7 = pmul(p2_6, p2); p1_14 = pmul(p1_13, p1)
q7_2 = pmul(q7, q7); q2_7 = pmul(q2_6, q2); q1_14 = pmul(q1_13, q1)
r7_2 = pmul(r7, r7); r2_7 = pmul(r2_6, r2); r1_14 = pmul(r1_13, r1)
# a14/b14/cos14 machine-generated from the composition table
# (multiset coefficient = perms/m! = 1/prod(cnt!); [sin X]_14 =
# sum_{m odd} (-1)^((m-1)/2)[X^m]_14/m!, [cos X]_14 likewise m even):
a14 = padd(
    pscale(p14, cosA),   # [sin X]_14 m=1
    pscale(pmul(p1, p13), sinA * D(-1)),
    pscale(pmul(p2, p12), sinA * D(-1)),
    pscale(pmul(p3, p11), sinA * D(-1)),
    pscale(pmul(p4, p10), sinA * D(-1)),
    pscale(pmul(p5, p9), sinA * D(-1)),
    pscale(pmul(p6, p8), sinA * D(-1)),
    pscale(p7_2, sinA * D(-1) / D(2)),
    pscale(pmul(p1_3, p11), sinA * D(1) / D(6)),
    pscale(pmul(p1_2, pmul(p2, p10)), sinA * D(1) / D(2)),
    pscale(pmul(p1_2, pmul(p3, p9)), sinA * D(1) / D(2)),
    pscale(pmul(p1_2, pmul(p4, p8)), sinA * D(1) / D(2)),
    pscale(pmul(p1_2, pmul(p5, p7)), sinA * D(1) / D(2)),
    pscale(pmul(p1_2, p6_2), sinA * D(1) / D(4)),
    pscale(pmul(p1, pmul(p2_2, p9)), sinA * D(1) / D(2)),
    pscale(pmul(p1, pmul(p2, pmul(p3, p8))), sinA * D(1)),
    pscale(pmul(p1, pmul(p2, pmul(p4, p7))), sinA * D(1)),
    pscale(pmul(p1, pmul(p2, pmul(p5, p6))), sinA * D(1)),
    pscale(pmul(p1, pmul(p3_2, p7)), sinA * D(1) / D(2)),
    pscale(pmul(p1, pmul(p3, pmul(p4, p6))), sinA * D(1)),
    pscale(pmul(p1, pmul(p3, p5_2)), sinA * D(1) / D(2)),
    pscale(pmul(p1, pmul(p4_2, p5)), sinA * D(1) / D(2)),
    pscale(pmul(p2_3, p8), sinA * D(1) / D(6)),
    pscale(pmul(p2_2, pmul(p3, p7)), sinA * D(1) / D(2)),
    pscale(pmul(p2_2, pmul(p4, p6)), sinA * D(1) / D(2)),
    pscale(pmul(p2_2, p5_2), sinA * D(1) / D(4)),
    pscale(pmul(p2, pmul(p3_2, p6)), sinA * D(1) / D(2)),
    pscale(pmul(p2, pmul(p3, pmul(p4, p5))), sinA * D(1)),
    pscale(pmul(p2, p4_3), sinA * D(1) / D(6)),
    pscale(pmul(p3_3, p5), sinA * D(1) / D(6)),
    pscale(pmul(p3_2, p4_2), sinA * D(1) / D(4)),
    pscale(pmul(p1_5, p9), sinA * D(-1) / D(120)),
    pscale(pmul(p1_4, pmul(p2, p8)), sinA * D(-1) / D(24)),
    pscale(pmul(p1_4, pmul(p3, p7)), sinA * D(-1) / D(24)),
    pscale(pmul(p1_4, pmul(p4, p6)), sinA * D(-1) / D(24)),
    pscale(pmul(p1_4, p5_2), sinA * D(-1) / D(48)),
    pscale(pmul(p1_3, pmul(p2_2, p7)), sinA * D(-1) / D(12)),
    pscale(pmul(p1_3, pmul(p2, pmul(p3, p6))), sinA * D(-1) / D(6)),
    pscale(pmul(p1_3, pmul(p2, pmul(p4, p5))), sinA * D(-1) / D(6)),
    pscale(pmul(p1_3, pmul(p3_2, p5)), sinA * D(-1) / D(12)),
    pscale(pmul(p1_3, pmul(p3, p4_2)), sinA * D(-1) / D(12)),
    pscale(pmul(p1_2, pmul(p2_3, p6)), sinA * D(-1) / D(12)),
    pscale(pmul(p1_2, pmul(p2_2, pmul(p3, p5))), sinA * D(-1) / D(4)),
    pscale(pmul(p1_2, pmul(p2_2, p4_2)), sinA * D(-1) / D(8)),
    pscale(pmul(p1_2, pmul(p2, pmul(p3_2, p4))), sinA * D(-1) / D(4)),
    pscale(pmul(p1_2, p3_4), sinA * D(-1) / D(48)),
    pscale(pmul(p1, pmul(p2_4, p5)), sinA * D(-1) / D(24)),
    pscale(pmul(p1, pmul(p2_3, pmul(p3, p4))), sinA * D(-1) / D(6)),
    pscale(pmul(p1, pmul(p2_2, p3_3)), sinA * D(-1) / D(12)),
    pscale(pmul(p2_5, p4), sinA * D(-1) / D(120)),
    pscale(pmul(p2_4, p3_2), sinA * D(-1) / D(48)),
    pscale(pmul(p1_7, p7), sinA * D(1) / D(5040)),
    pscale(pmul(p1_6, pmul(p2, p6)), sinA * D(1) / D(720)),
    pscale(pmul(p1_6, pmul(p3, p5)), sinA * D(1) / D(720)),
    pscale(pmul(p1_6, p4_2), sinA * D(1) / D(1440)),
    pscale(pmul(p1_5, pmul(p2_2, p5)), sinA * D(1) / D(240)),
    pscale(pmul(p1_5, pmul(p2, pmul(p3, p4))), sinA * D(1) / D(120)),
    pscale(pmul(p1_5, p3_3), sinA * D(1) / D(720)),
    pscale(pmul(p1_4, pmul(p2_3, p4)), sinA * D(1) / D(144)),
    pscale(pmul(p1_4, pmul(p2_2, p3_2)), sinA * D(1) / D(96)),
    pscale(pmul(p1_3, pmul(p2_4, p3)), sinA * D(1) / D(144)),
    pscale(pmul(p1_2, p2_6), sinA * D(1) / D(1440)),
    pscale(pmul(p1_9, p5), sinA * D(-1) / D(362880)),
    pscale(pmul(p1_8, pmul(p2, p4)), sinA * D(-1) / D(40320)),
    pscale(pmul(p1_8, p3_2), sinA * D(-1) / D(80640)),
    pscale(pmul(p1_7, pmul(p2_2, p3)), sinA * D(-1) / D(10080)),
    pscale(pmul(p1_6, p2_4), sinA * D(-1) / D(17280)),
    pscale(pmul(p1_11, p3), sinA * D(1) / D(39916800)),
    pscale(pmul(p1_10, p2_2), sinA * D(1) / D(7257600)),
    pscale(p1_14, sinA * D(-1) / D(87178291200)),
    pscale(pmul(p1_2, p12), cosA * D(-1) / D(2)),
    pscale(pmul(p1, pmul(p2, p11)), cosA * D(-1)),
    pscale(pmul(p1, pmul(p3, p10)), cosA * D(-1)),
    pscale(pmul(p1, pmul(p4, p9)), cosA * D(-1)),
    pscale(pmul(p1, pmul(p5, p8)), cosA * D(-1)),
    pscale(pmul(p1, pmul(p6, p7)), cosA * D(-1)),
    pscale(pmul(p2_2, p10), cosA * D(-1) / D(2)),
    pscale(pmul(p2, pmul(p3, p9)), cosA * D(-1)),
    pscale(pmul(p2, pmul(p4, p8)), cosA * D(-1)),
    pscale(pmul(p2, pmul(p5, p7)), cosA * D(-1)),
    pscale(pmul(p2, p6_2), cosA * D(-1) / D(2)),
    pscale(pmul(p3_2, p8), cosA * D(-1) / D(2)),
    pscale(pmul(p3, pmul(p4, p7)), cosA * D(-1)),
    pscale(pmul(p3, pmul(p5, p6)), cosA * D(-1)),
    pscale(pmul(p4_2, p6), cosA * D(-1) / D(2)),
    pscale(pmul(p4, p5_2), cosA * D(-1) / D(2)),
    pscale(pmul(p1_4, p10), cosA * D(1) / D(24)),
    pscale(pmul(p1_3, pmul(p2, p9)), cosA * D(1) / D(6)),
    pscale(pmul(p1_3, pmul(p3, p8)), cosA * D(1) / D(6)),
    pscale(pmul(p1_3, pmul(p4, p7)), cosA * D(1) / D(6)),
    pscale(pmul(p1_3, pmul(p5, p6)), cosA * D(1) / D(6)),
    pscale(pmul(p1_2, pmul(p2_2, p8)), cosA * D(1) / D(4)),
    pscale(pmul(p1_2, pmul(p2, pmul(p3, p7))), cosA * D(1) / D(2)),
    pscale(pmul(p1_2, pmul(p2, pmul(p4, p6))), cosA * D(1) / D(2)),
    pscale(pmul(p1_2, pmul(p2, p5_2)), cosA * D(1) / D(4)),
    pscale(pmul(p1_2, pmul(p3_2, p6)), cosA * D(1) / D(4)),
    pscale(pmul(p1_2, pmul(p3, pmul(p4, p5))), cosA * D(1) / D(2)),
    pscale(pmul(p1_2, p4_3), cosA * D(1) / D(12)),
    pscale(pmul(p1, pmul(p2_3, p7)), cosA * D(1) / D(6)),
    pscale(pmul(p1, pmul(p2_2, pmul(p3, p6))), cosA * D(1) / D(2)),
    pscale(pmul(p1, pmul(p2_2, pmul(p4, p5))), cosA * D(1) / D(2)),
    pscale(pmul(p1, pmul(p2, pmul(p3_2, p5))), cosA * D(1) / D(2)),
    pscale(pmul(p1, pmul(p2, pmul(p3, p4_2))), cosA * D(1) / D(2)),
    pscale(pmul(p1, pmul(p3_3, p4)), cosA * D(1) / D(6)),
    pscale(pmul(p2_4, p6), cosA * D(1) / D(24)),
    pscale(pmul(p2_3, pmul(p3, p5)), cosA * D(1) / D(6)),
    pscale(pmul(p2_3, p4_2), cosA * D(1) / D(12)),
    pscale(pmul(p2_2, pmul(p3_2, p4)), cosA * D(1) / D(4)),
    pscale(pmul(p2, p3_4), cosA * D(1) / D(24)),
    pscale(pmul(p1_6, p8), cosA * D(-1) / D(720)),
    pscale(pmul(p1_5, pmul(p2, p7)), cosA * D(-1) / D(120)),
    pscale(pmul(p1_5, pmul(p3, p6)), cosA * D(-1) / D(120)),
    pscale(pmul(p1_5, pmul(p4, p5)), cosA * D(-1) / D(120)),
    pscale(pmul(p1_4, pmul(p2_2, p6)), cosA * D(-1) / D(48)),
    pscale(pmul(p1_4, pmul(p2, pmul(p3, p5))), cosA * D(-1) / D(24)),
    pscale(pmul(p1_4, pmul(p2, p4_2)), cosA * D(-1) / D(48)),
    pscale(pmul(p1_4, pmul(p3_2, p4)), cosA * D(-1) / D(48)),
    pscale(pmul(p1_3, pmul(p2_3, p5)), cosA * D(-1) / D(36)),
    pscale(pmul(p1_3, pmul(p2_2, pmul(p3, p4))), cosA * D(-1) / D(12)),
    pscale(pmul(p1_3, pmul(p2, p3_3)), cosA * D(-1) / D(36)),
    pscale(pmul(p1_2, pmul(p2_4, p4)), cosA * D(-1) / D(48)),
    pscale(pmul(p1_2, pmul(p2_3, p3_2)), cosA * D(-1) / D(24)),
    pscale(pmul(p1, pmul(p2_5, p3)), cosA * D(-1) / D(120)),
    pscale(p2_7, cosA * D(-1) / D(5040)),
    pscale(pmul(p1_8, p6), cosA * D(1) / D(40320)),
    pscale(pmul(p1_7, pmul(p2, p5)), cosA * D(1) / D(5040)),
    pscale(pmul(p1_7, pmul(p3, p4)), cosA * D(1) / D(5040)),
    pscale(pmul(p1_6, pmul(p2_2, p4)), cosA * D(1) / D(1440)),
    pscale(pmul(p1_6, pmul(p2, p3_2)), cosA * D(1) / D(1440)),
    pscale(pmul(p1_5, pmul(p2_3, p3)), cosA * D(1) / D(720)),
    pscale(pmul(p1_4, p2_5), cosA * D(1) / D(2880)),
    pscale(pmul(p1_10, p4), cosA * D(-1) / D(3628800)),
    pscale(pmul(p1_9, pmul(p2, p3)), cosA * D(-1) / D(362880)),
    pscale(pmul(p1_8, p2_3), cosA * D(-1) / D(241920)),
    pscale(pmul(p1_12, p2), cosA * D(1) / D(479001600)),
)
b14 = padd(
    pscale(q14, cosB),   # [sin X]_14 m=1
    pscale(pmul(q1, q13), sinB * D(-1)),
    pscale(pmul(q2, q12), sinB * D(-1)),
    pscale(pmul(q3, q11), sinB * D(-1)),
    pscale(pmul(q4, q10), sinB * D(-1)),
    pscale(pmul(q5, q9), sinB * D(-1)),
    pscale(pmul(q6, q8), sinB * D(-1)),
    pscale(q7_2, sinB * D(-1) / D(2)),
    pscale(pmul(q1_3, q11), sinB * D(1) / D(6)),
    pscale(pmul(q1_2, pmul(q2, q10)), sinB * D(1) / D(2)),
    pscale(pmul(q1_2, pmul(q3, q9)), sinB * D(1) / D(2)),
    pscale(pmul(q1_2, pmul(q4, q8)), sinB * D(1) / D(2)),
    pscale(pmul(q1_2, pmul(q5, q7)), sinB * D(1) / D(2)),
    pscale(pmul(q1_2, q6_2), sinB * D(1) / D(4)),
    pscale(pmul(q1, pmul(q2_2, q9)), sinB * D(1) / D(2)),
    pscale(pmul(q1, pmul(q2, pmul(q3, q8))), sinB * D(1)),
    pscale(pmul(q1, pmul(q2, pmul(q4, q7))), sinB * D(1)),
    pscale(pmul(q1, pmul(q2, pmul(q5, q6))), sinB * D(1)),
    pscale(pmul(q1, pmul(q3_2, q7)), sinB * D(1) / D(2)),
    pscale(pmul(q1, pmul(q3, pmul(q4, q6))), sinB * D(1)),
    pscale(pmul(q1, pmul(q3, q5_2)), sinB * D(1) / D(2)),
    pscale(pmul(q1, pmul(q4_2, q5)), sinB * D(1) / D(2)),
    pscale(pmul(q2_3, q8), sinB * D(1) / D(6)),
    pscale(pmul(q2_2, pmul(q3, q7)), sinB * D(1) / D(2)),
    pscale(pmul(q2_2, pmul(q4, q6)), sinB * D(1) / D(2)),
    pscale(pmul(q2_2, q5_2), sinB * D(1) / D(4)),
    pscale(pmul(q2, pmul(q3_2, q6)), sinB * D(1) / D(2)),
    pscale(pmul(q2, pmul(q3, pmul(q4, q5))), sinB * D(1)),
    pscale(pmul(q2, q4_3), sinB * D(1) / D(6)),
    pscale(pmul(q3_3, q5), sinB * D(1) / D(6)),
    pscale(pmul(q3_2, q4_2), sinB * D(1) / D(4)),
    pscale(pmul(q1_5, q9), sinB * D(-1) / D(120)),
    pscale(pmul(q1_4, pmul(q2, q8)), sinB * D(-1) / D(24)),
    pscale(pmul(q1_4, pmul(q3, q7)), sinB * D(-1) / D(24)),
    pscale(pmul(q1_4, pmul(q4, q6)), sinB * D(-1) / D(24)),
    pscale(pmul(q1_4, q5_2), sinB * D(-1) / D(48)),
    pscale(pmul(q1_3, pmul(q2_2, q7)), sinB * D(-1) / D(12)),
    pscale(pmul(q1_3, pmul(q2, pmul(q3, q6))), sinB * D(-1) / D(6)),
    pscale(pmul(q1_3, pmul(q2, pmul(q4, q5))), sinB * D(-1) / D(6)),
    pscale(pmul(q1_3, pmul(q3_2, q5)), sinB * D(-1) / D(12)),
    pscale(pmul(q1_3, pmul(q3, q4_2)), sinB * D(-1) / D(12)),
    pscale(pmul(q1_2, pmul(q2_3, q6)), sinB * D(-1) / D(12)),
    pscale(pmul(q1_2, pmul(q2_2, pmul(q3, q5))), sinB * D(-1) / D(4)),
    pscale(pmul(q1_2, pmul(q2_2, q4_2)), sinB * D(-1) / D(8)),
    pscale(pmul(q1_2, pmul(q2, pmul(q3_2, q4))), sinB * D(-1) / D(4)),
    pscale(pmul(q1_2, q3_4), sinB * D(-1) / D(48)),
    pscale(pmul(q1, pmul(q2_4, q5)), sinB * D(-1) / D(24)),
    pscale(pmul(q1, pmul(q2_3, pmul(q3, q4))), sinB * D(-1) / D(6)),
    pscale(pmul(q1, pmul(q2_2, q3_3)), sinB * D(-1) / D(12)),
    pscale(pmul(q2_5, q4), sinB * D(-1) / D(120)),
    pscale(pmul(q2_4, q3_2), sinB * D(-1) / D(48)),
    pscale(pmul(q1_7, q7), sinB * D(1) / D(5040)),
    pscale(pmul(q1_6, pmul(q2, q6)), sinB * D(1) / D(720)),
    pscale(pmul(q1_6, pmul(q3, q5)), sinB * D(1) / D(720)),
    pscale(pmul(q1_6, q4_2), sinB * D(1) / D(1440)),
    pscale(pmul(q1_5, pmul(q2_2, q5)), sinB * D(1) / D(240)),
    pscale(pmul(q1_5, pmul(q2, pmul(q3, q4))), sinB * D(1) / D(120)),
    pscale(pmul(q1_5, q3_3), sinB * D(1) / D(720)),
    pscale(pmul(q1_4, pmul(q2_3, q4)), sinB * D(1) / D(144)),
    pscale(pmul(q1_4, pmul(q2_2, q3_2)), sinB * D(1) / D(96)),
    pscale(pmul(q1_3, pmul(q2_4, q3)), sinB * D(1) / D(144)),
    pscale(pmul(q1_2, q2_6), sinB * D(1) / D(1440)),
    pscale(pmul(q1_9, q5), sinB * D(-1) / D(362880)),
    pscale(pmul(q1_8, pmul(q2, q4)), sinB * D(-1) / D(40320)),
    pscale(pmul(q1_8, q3_2), sinB * D(-1) / D(80640)),
    pscale(pmul(q1_7, pmul(q2_2, q3)), sinB * D(-1) / D(10080)),
    pscale(pmul(q1_6, q2_4), sinB * D(-1) / D(17280)),
    pscale(pmul(q1_11, q3), sinB * D(1) / D(39916800)),
    pscale(pmul(q1_10, q2_2), sinB * D(1) / D(7257600)),
    pscale(q1_14, sinB * D(-1) / D(87178291200)),
    pscale(pmul(q1_2, q12), cosB * D(-1) / D(2)),
    pscale(pmul(q1, pmul(q2, q11)), cosB * D(-1)),
    pscale(pmul(q1, pmul(q3, q10)), cosB * D(-1)),
    pscale(pmul(q1, pmul(q4, q9)), cosB * D(-1)),
    pscale(pmul(q1, pmul(q5, q8)), cosB * D(-1)),
    pscale(pmul(q1, pmul(q6, q7)), cosB * D(-1)),
    pscale(pmul(q2_2, q10), cosB * D(-1) / D(2)),
    pscale(pmul(q2, pmul(q3, q9)), cosB * D(-1)),
    pscale(pmul(q2, pmul(q4, q8)), cosB * D(-1)),
    pscale(pmul(q2, pmul(q5, q7)), cosB * D(-1)),
    pscale(pmul(q2, q6_2), cosB * D(-1) / D(2)),
    pscale(pmul(q3_2, q8), cosB * D(-1) / D(2)),
    pscale(pmul(q3, pmul(q4, q7)), cosB * D(-1)),
    pscale(pmul(q3, pmul(q5, q6)), cosB * D(-1)),
    pscale(pmul(q4_2, q6), cosB * D(-1) / D(2)),
    pscale(pmul(q4, q5_2), cosB * D(-1) / D(2)),
    pscale(pmul(q1_4, q10), cosB * D(1) / D(24)),
    pscale(pmul(q1_3, pmul(q2, q9)), cosB * D(1) / D(6)),
    pscale(pmul(q1_3, pmul(q3, q8)), cosB * D(1) / D(6)),
    pscale(pmul(q1_3, pmul(q4, q7)), cosB * D(1) / D(6)),
    pscale(pmul(q1_3, pmul(q5, q6)), cosB * D(1) / D(6)),
    pscale(pmul(q1_2, pmul(q2_2, q8)), cosB * D(1) / D(4)),
    pscale(pmul(q1_2, pmul(q2, pmul(q3, q7))), cosB * D(1) / D(2)),
    pscale(pmul(q1_2, pmul(q2, pmul(q4, q6))), cosB * D(1) / D(2)),
    pscale(pmul(q1_2, pmul(q2, q5_2)), cosB * D(1) / D(4)),
    pscale(pmul(q1_2, pmul(q3_2, q6)), cosB * D(1) / D(4)),
    pscale(pmul(q1_2, pmul(q3, pmul(q4, q5))), cosB * D(1) / D(2)),
    pscale(pmul(q1_2, q4_3), cosB * D(1) / D(12)),
    pscale(pmul(q1, pmul(q2_3, q7)), cosB * D(1) / D(6)),
    pscale(pmul(q1, pmul(q2_2, pmul(q3, q6))), cosB * D(1) / D(2)),
    pscale(pmul(q1, pmul(q2_2, pmul(q4, q5))), cosB * D(1) / D(2)),
    pscale(pmul(q1, pmul(q2, pmul(q3_2, q5))), cosB * D(1) / D(2)),
    pscale(pmul(q1, pmul(q2, pmul(q3, q4_2))), cosB * D(1) / D(2)),
    pscale(pmul(q1, pmul(q3_3, q4)), cosB * D(1) / D(6)),
    pscale(pmul(q2_4, q6), cosB * D(1) / D(24)),
    pscale(pmul(q2_3, pmul(q3, q5)), cosB * D(1) / D(6)),
    pscale(pmul(q2_3, q4_2), cosB * D(1) / D(12)),
    pscale(pmul(q2_2, pmul(q3_2, q4)), cosB * D(1) / D(4)),
    pscale(pmul(q2, q3_4), cosB * D(1) / D(24)),
    pscale(pmul(q1_6, q8), cosB * D(-1) / D(720)),
    pscale(pmul(q1_5, pmul(q2, q7)), cosB * D(-1) / D(120)),
    pscale(pmul(q1_5, pmul(q3, q6)), cosB * D(-1) / D(120)),
    pscale(pmul(q1_5, pmul(q4, q5)), cosB * D(-1) / D(120)),
    pscale(pmul(q1_4, pmul(q2_2, q6)), cosB * D(-1) / D(48)),
    pscale(pmul(q1_4, pmul(q2, pmul(q3, q5))), cosB * D(-1) / D(24)),
    pscale(pmul(q1_4, pmul(q2, q4_2)), cosB * D(-1) / D(48)),
    pscale(pmul(q1_4, pmul(q3_2, q4)), cosB * D(-1) / D(48)),
    pscale(pmul(q1_3, pmul(q2_3, q5)), cosB * D(-1) / D(36)),
    pscale(pmul(q1_3, pmul(q2_2, pmul(q3, q4))), cosB * D(-1) / D(12)),
    pscale(pmul(q1_3, pmul(q2, q3_3)), cosB * D(-1) / D(36)),
    pscale(pmul(q1_2, pmul(q2_4, q4)), cosB * D(-1) / D(48)),
    pscale(pmul(q1_2, pmul(q2_3, q3_2)), cosB * D(-1) / D(24)),
    pscale(pmul(q1, pmul(q2_5, q3)), cosB * D(-1) / D(120)),
    pscale(q2_7, cosB * D(-1) / D(5040)),
    pscale(pmul(q1_8, q6), cosB * D(1) / D(40320)),
    pscale(pmul(q1_7, pmul(q2, q5)), cosB * D(1) / D(5040)),
    pscale(pmul(q1_7, pmul(q3, q4)), cosB * D(1) / D(5040)),
    pscale(pmul(q1_6, pmul(q2_2, q4)), cosB * D(1) / D(1440)),
    pscale(pmul(q1_6, pmul(q2, q3_2)), cosB * D(1) / D(1440)),
    pscale(pmul(q1_5, pmul(q2_3, q3)), cosB * D(1) / D(720)),
    pscale(pmul(q1_4, q2_5), cosB * D(1) / D(2880)),
    pscale(pmul(q1_10, q4), cosB * D(-1) / D(3628800)),
    pscale(pmul(q1_9, pmul(q2, q3)), cosB * D(-1) / D(362880)),
    pscale(pmul(q1_8, q2_3), cosB * D(-1) / D(241920)),
    pscale(pmul(q1_12, q2), cosB * D(1) / D(479001600)),
)
cos14 = padd(
    r14,   # [sin R]_14 m=1
    pscale(pmul(r1, r13), D(-1)),
    pscale(pmul(r2, r12), D(-1)),
    pscale(pmul(r3, r11), D(-1)),
    pscale(pmul(r4, r10), D(-1)),
    pscale(pmul(r5, r9), D(-1)),
    pscale(pmul(r6, r8), D(-1)),
    pscale(r7_2, D(-1) / D(2)),
    pscale(pmul(r1_3, r11), D(1) / D(6)),
    pscale(pmul(r1_2, pmul(r2, r10)), D(1) / D(2)),
    pscale(pmul(r1_2, pmul(r3, r9)), D(1) / D(2)),
    pscale(pmul(r1_2, pmul(r4, r8)), D(1) / D(2)),
    pscale(pmul(r1_2, pmul(r5, r7)), D(1) / D(2)),
    pscale(pmul(r1_2, r6_2), D(1) / D(4)),
    pscale(pmul(r1, pmul(r2_2, r9)), D(1) / D(2)),
    pscale(pmul(r1, pmul(r2, pmul(r3, r8))), D(1)),
    pscale(pmul(r1, pmul(r2, pmul(r4, r7))), D(1)),
    pscale(pmul(r1, pmul(r2, pmul(r5, r6))), D(1)),
    pscale(pmul(r1, pmul(r3_2, r7)), D(1) / D(2)),
    pscale(pmul(r1, pmul(r3, pmul(r4, r6))), D(1)),
    pscale(pmul(r1, pmul(r3, r5_2)), D(1) / D(2)),
    pscale(pmul(r1, pmul(r4_2, r5)), D(1) / D(2)),
    pscale(pmul(r2_3, r8), D(1) / D(6)),
    pscale(pmul(r2_2, pmul(r3, r7)), D(1) / D(2)),
    pscale(pmul(r2_2, pmul(r4, r6)), D(1) / D(2)),
    pscale(pmul(r2_2, r5_2), D(1) / D(4)),
    pscale(pmul(r2, pmul(r3_2, r6)), D(1) / D(2)),
    pscale(pmul(r2, pmul(r3, pmul(r4, r5))), D(1)),
    pscale(pmul(r2, r4_3), D(1) / D(6)),
    pscale(pmul(r3_3, r5), D(1) / D(6)),
    pscale(pmul(r3_2, r4_2), D(1) / D(4)),
    pscale(pmul(r1_5, r9), D(-1) / D(120)),
    pscale(pmul(r1_4, pmul(r2, r8)), D(-1) / D(24)),
    pscale(pmul(r1_4, pmul(r3, r7)), D(-1) / D(24)),
    pscale(pmul(r1_4, pmul(r4, r6)), D(-1) / D(24)),
    pscale(pmul(r1_4, r5_2), D(-1) / D(48)),
    pscale(pmul(r1_3, pmul(r2_2, r7)), D(-1) / D(12)),
    pscale(pmul(r1_3, pmul(r2, pmul(r3, r6))), D(-1) / D(6)),
    pscale(pmul(r1_3, pmul(r2, pmul(r4, r5))), D(-1) / D(6)),
    pscale(pmul(r1_3, pmul(r3_2, r5)), D(-1) / D(12)),
    pscale(pmul(r1_3, pmul(r3, r4_2)), D(-1) / D(12)),
    pscale(pmul(r1_2, pmul(r2_3, r6)), D(-1) / D(12)),
    pscale(pmul(r1_2, pmul(r2_2, pmul(r3, r5))), D(-1) / D(4)),
    pscale(pmul(r1_2, pmul(r2_2, r4_2)), D(-1) / D(8)),
    pscale(pmul(r1_2, pmul(r2, pmul(r3_2, r4))), D(-1) / D(4)),
    pscale(pmul(r1_2, r3_4), D(-1) / D(48)),
    pscale(pmul(r1, pmul(r2_4, r5)), D(-1) / D(24)),
    pscale(pmul(r1, pmul(r2_3, pmul(r3, r4))), D(-1) / D(6)),
    pscale(pmul(r1, pmul(r2_2, r3_3)), D(-1) / D(12)),
    pscale(pmul(r2_5, r4), D(-1) / D(120)),
    pscale(pmul(r2_4, r3_2), D(-1) / D(48)),
    pscale(pmul(r1_7, r7), D(1) / D(5040)),
    pscale(pmul(r1_6, pmul(r2, r6)), D(1) / D(720)),
    pscale(pmul(r1_6, pmul(r3, r5)), D(1) / D(720)),
    pscale(pmul(r1_6, r4_2), D(1) / D(1440)),
    pscale(pmul(r1_5, pmul(r2_2, r5)), D(1) / D(240)),
    pscale(pmul(r1_5, pmul(r2, pmul(r3, r4))), D(1) / D(120)),
    pscale(pmul(r1_5, r3_3), D(1) / D(720)),
    pscale(pmul(r1_4, pmul(r2_3, r4)), D(1) / D(144)),
    pscale(pmul(r1_4, pmul(r2_2, r3_2)), D(1) / D(96)),
    pscale(pmul(r1_3, pmul(r2_4, r3)), D(1) / D(144)),
    pscale(pmul(r1_2, r2_6), D(1) / D(1440)),
    pscale(pmul(r1_9, r5), D(-1) / D(362880)),
    pscale(pmul(r1_8, pmul(r2, r4)), D(-1) / D(40320)),
    pscale(pmul(r1_8, r3_2), D(-1) / D(80640)),
    pscale(pmul(r1_7, pmul(r2_2, r3)), D(-1) / D(10080)),
    pscale(pmul(r1_6, r2_4), D(-1) / D(17280)),
    pscale(pmul(r1_11, r3), D(1) / D(39916800)),
    pscale(pmul(r1_10, r2_2), D(1) / D(7257600)),
    pscale(r1_14, D(-1) / D(87178291200)),
    pscale(pmul(r1_2, r12), D(-1) / D(2)),
    pscale(pmul(r1, pmul(r2, r11)), D(-1)),
    pscale(pmul(r1, pmul(r3, r10)), D(-1)),
    pscale(pmul(r1, pmul(r4, r9)), D(-1)),
    pscale(pmul(r1, pmul(r5, r8)), D(-1)),
    pscale(pmul(r1, pmul(r6, r7)), D(-1)),
    pscale(pmul(r2_2, r10), D(-1) / D(2)),
    pscale(pmul(r2, pmul(r3, r9)), D(-1)),
    pscale(pmul(r2, pmul(r4, r8)), D(-1)),
    pscale(pmul(r2, pmul(r5, r7)), D(-1)),
    pscale(pmul(r2, r6_2), D(-1) / D(2)),
    pscale(pmul(r3_2, r8), D(-1) / D(2)),
    pscale(pmul(r3, pmul(r4, r7)), D(-1)),
    pscale(pmul(r3, pmul(r5, r6)), D(-1)),
    pscale(pmul(r4_2, r6), D(-1) / D(2)),
    pscale(pmul(r4, r5_2), D(-1) / D(2)),
    pscale(pmul(r1_4, r10), D(1) / D(24)),
    pscale(pmul(r1_3, pmul(r2, r9)), D(1) / D(6)),
    pscale(pmul(r1_3, pmul(r3, r8)), D(1) / D(6)),
    pscale(pmul(r1_3, pmul(r4, r7)), D(1) / D(6)),
    pscale(pmul(r1_3, pmul(r5, r6)), D(1) / D(6)),
    pscale(pmul(r1_2, pmul(r2_2, r8)), D(1) / D(4)),
    pscale(pmul(r1_2, pmul(r2, pmul(r3, r7))), D(1) / D(2)),
    pscale(pmul(r1_2, pmul(r2, pmul(r4, r6))), D(1) / D(2)),
    pscale(pmul(r1_2, pmul(r2, r5_2)), D(1) / D(4)),
    pscale(pmul(r1_2, pmul(r3_2, r6)), D(1) / D(4)),
    pscale(pmul(r1_2, pmul(r3, pmul(r4, r5))), D(1) / D(2)),
    pscale(pmul(r1_2, r4_3), D(1) / D(12)),
    pscale(pmul(r1, pmul(r2_3, r7)), D(1) / D(6)),
    pscale(pmul(r1, pmul(r2_2, pmul(r3, r6))), D(1) / D(2)),
    pscale(pmul(r1, pmul(r2_2, pmul(r4, r5))), D(1) / D(2)),
    pscale(pmul(r1, pmul(r2, pmul(r3_2, r5))), D(1) / D(2)),
    pscale(pmul(r1, pmul(r2, pmul(r3, r4_2))), D(1) / D(2)),
    pscale(pmul(r1, pmul(r3_3, r4)), D(1) / D(6)),
    pscale(pmul(r2_4, r6), D(1) / D(24)),
    pscale(pmul(r2_3, pmul(r3, r5)), D(1) / D(6)),
    pscale(pmul(r2_3, r4_2), D(1) / D(12)),
    pscale(pmul(r2_2, pmul(r3_2, r4)), D(1) / D(4)),
    pscale(pmul(r2, r3_4), D(1) / D(24)),
    pscale(pmul(r1_6, r8), D(-1) / D(720)),
    pscale(pmul(r1_5, pmul(r2, r7)), D(-1) / D(120)),
    pscale(pmul(r1_5, pmul(r3, r6)), D(-1) / D(120)),
    pscale(pmul(r1_5, pmul(r4, r5)), D(-1) / D(120)),
    pscale(pmul(r1_4, pmul(r2_2, r6)), D(-1) / D(48)),
    pscale(pmul(r1_4, pmul(r2, pmul(r3, r5))), D(-1) / D(24)),
    pscale(pmul(r1_4, pmul(r2, r4_2)), D(-1) / D(48)),
    pscale(pmul(r1_4, pmul(r3_2, r4)), D(-1) / D(48)),
    pscale(pmul(r1_3, pmul(r2_3, r5)), D(-1) / D(36)),
    pscale(pmul(r1_3, pmul(r2_2, pmul(r3, r4))), D(-1) / D(12)),
    pscale(pmul(r1_3, pmul(r2, r3_3)), D(-1) / D(36)),
    pscale(pmul(r1_2, pmul(r2_4, r4)), D(-1) / D(48)),
    pscale(pmul(r1_2, pmul(r2_3, r3_2)), D(-1) / D(24)),
    pscale(pmul(r1, pmul(r2_5, r3)), D(-1) / D(120)),
    pscale(r2_7, D(-1) / D(5040)),
    pscale(pmul(r1_8, r6), D(1) / D(40320)),
    pscale(pmul(r1_7, pmul(r2, r5)), D(1) / D(5040)),
    pscale(pmul(r1_7, pmul(r3, r4)), D(1) / D(5040)),
    pscale(pmul(r1_6, pmul(r2_2, r4)), D(1) / D(1440)),
    pscale(pmul(r1_6, pmul(r2, r3_2)), D(1) / D(1440)),
    pscale(pmul(r1_5, pmul(r2_3, r3)), D(1) / D(720)),
    pscale(pmul(r1_4, r2_5), D(1) / D(2880)),
    pscale(pmul(r1_10, r4), D(-1) / D(3628800)),
    pscale(pmul(r1_9, pmul(r2, r3)), D(-1) / D(362880)),
    pscale(pmul(r1_8, r2_3), D(-1) / D(241920)),
    pscale(pmul(r1_12, r2), D(1) / D(479001600)),
)
W_poly = padd(pscale(cos14, SQ2 * half),
              pscale(padd(pmul(const(sinA), b14), pmul(a1, b13),
                          pmul(a2, b12), pmul(a3, b11), pmul(a4, b10),
                          pmul(a5, b9), pmul(a6, b8), pmul(a7, b7),
                          pmul(a8, b6), pmul(a9, b5), pmul(a10, b4),
                          pmul(a11, b3), pmul(a12, b2), pmul(a13, b1),
                          pscale(a14, sinB)), 2))

# ---------- fifteenth order (for e15) ----------
p15 = padd(pmul(pscale(VAR, TAU), pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, VAR)))))))))))))),   # tau(b^15+2b^14)
          pscale(pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, VAR))))))))))))), 2 * TAU))
q15 = padd(pmul(pscale(VAR, TAU), pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, VAR)))))))))))))),   # tau(b^15+b^14/2)
          pscale(pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, VAR))))))))))))), TAU * half))
r15 = pscale(pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, VAR))))))))))))), 2 * TAU)        # 2 tau b^14
# additional named power polys (15th order needs p5^3, p3^5, p1^15;
# 15 = 5+5+5 = 3+3+3+3+3 = 1*15 uniform partitions, 15 = 3*5)
p5_3 = pmul(p5_2, p5); p3_5 = pmul(p3_4, p3); p1_15 = pmul(p1_14, p1)
q5_3 = pmul(q5_2, q5); q3_5 = pmul(q3_4, q3); q1_15 = pmul(q1_14, q1)
r5_3 = pmul(r5_2, r5); r3_5 = pmul(r3_4, r3); r1_15 = pmul(r1_14, r1)
# a15/b15/cos15 machine-generated from the composition table
# (multiset coefficient = perms/m! = 1/prod(cnt!); [sin X]_15 =
# sum_{m odd} (-1)^((m-1)/2)[X^m]_15/m!, [cos X]_15 likewise m even):
a15 = padd(
    pscale(p15, cosA),   # [sin X]_15 m=1
    pscale(pmul(p1, p14), sinA * D(-1)),
    pscale(pmul(p2, p13), sinA * D(-1)),
    pscale(pmul(p3, p12), sinA * D(-1)),
    pscale(pmul(p4, p11), sinA * D(-1)),
    pscale(pmul(p5, p10), sinA * D(-1)),
    pscale(pmul(p6, p9), sinA * D(-1)),
    pscale(pmul(p7, p8), sinA * D(-1)),
    pscale(pmul(p1_3, p12), sinA * D(1) / D(6)),
    pscale(pmul(p1_2, pmul(p2, p11)), sinA * D(1) / D(2)),
    pscale(pmul(p1_2, pmul(p3, p10)), sinA * D(1) / D(2)),
    pscale(pmul(p1_2, pmul(p4, p9)), sinA * D(1) / D(2)),
    pscale(pmul(p1_2, pmul(p5, p8)), sinA * D(1) / D(2)),
    pscale(pmul(p1_2, pmul(p6, p7)), sinA * D(1) / D(2)),
    pscale(pmul(p1, pmul(p2_2, p10)), sinA * D(1) / D(2)),
    pscale(pmul(p1, pmul(p2, pmul(p3, p9))), sinA * D(1)),
    pscale(pmul(p1, pmul(p2, pmul(p4, p8))), sinA * D(1)),
    pscale(pmul(p1, pmul(p2, pmul(p5, p7))), sinA * D(1)),
    pscale(pmul(p1, pmul(p2, p6_2)), sinA * D(1) / D(2)),
    pscale(pmul(p1, pmul(p3_2, p8)), sinA * D(1) / D(2)),
    pscale(pmul(p1, pmul(p3, pmul(p4, p7))), sinA * D(1)),
    pscale(pmul(p1, pmul(p3, pmul(p5, p6))), sinA * D(1)),
    pscale(pmul(p1, pmul(p4_2, p6)), sinA * D(1) / D(2)),
    pscale(pmul(p1, pmul(p4, p5_2)), sinA * D(1) / D(2)),
    pscale(pmul(p2_3, p9), sinA * D(1) / D(6)),
    pscale(pmul(p2_2, pmul(p3, p8)), sinA * D(1) / D(2)),
    pscale(pmul(p2_2, pmul(p4, p7)), sinA * D(1) / D(2)),
    pscale(pmul(p2_2, pmul(p5, p6)), sinA * D(1) / D(2)),
    pscale(pmul(p2, pmul(p3_2, p7)), sinA * D(1) / D(2)),
    pscale(pmul(p2, pmul(p3, pmul(p4, p6))), sinA * D(1)),
    pscale(pmul(p2, pmul(p3, p5_2)), sinA * D(1) / D(2)),
    pscale(pmul(p2, pmul(p4_2, p5)), sinA * D(1) / D(2)),
    pscale(pmul(p3_3, p6), sinA * D(1) / D(6)),
    pscale(pmul(p3_2, pmul(p4, p5)), sinA * D(1) / D(2)),
    pscale(pmul(p3, p4_3), sinA * D(1) / D(6)),
    pscale(pmul(p1_5, p10), sinA * D(-1) / D(120)),
    pscale(pmul(p1_4, pmul(p2, p9)), sinA * D(-1) / D(24)),
    pscale(pmul(p1_4, pmul(p3, p8)), sinA * D(-1) / D(24)),
    pscale(pmul(p1_4, pmul(p4, p7)), sinA * D(-1) / D(24)),
    pscale(pmul(p1_4, pmul(p5, p6)), sinA * D(-1) / D(24)),
    pscale(pmul(p1_3, pmul(p2_2, p8)), sinA * D(-1) / D(12)),
    pscale(pmul(p1_3, pmul(p2, pmul(p3, p7))), sinA * D(-1) / D(6)),
    pscale(pmul(p1_3, pmul(p2, pmul(p4, p6))), sinA * D(-1) / D(6)),
    pscale(pmul(p1_3, pmul(p2, p5_2)), sinA * D(-1) / D(12)),
    pscale(pmul(p1_3, pmul(p3_2, p6)), sinA * D(-1) / D(12)),
    pscale(pmul(p1_3, pmul(p3, pmul(p4, p5))), sinA * D(-1) / D(6)),
    pscale(pmul(p1_3, p4_3), sinA * D(-1) / D(36)),
    pscale(pmul(p1_2, pmul(p2_3, p7)), sinA * D(-1) / D(12)),
    pscale(pmul(p1_2, pmul(p2_2, pmul(p3, p6))), sinA * D(-1) / D(4)),
    pscale(pmul(p1_2, pmul(p2_2, pmul(p4, p5))), sinA * D(-1) / D(4)),
    pscale(pmul(p1_2, pmul(p2, pmul(p3_2, p5))), sinA * D(-1) / D(4)),
    pscale(pmul(p1_2, pmul(p2, pmul(p3, p4_2))), sinA * D(-1) / D(4)),
    pscale(pmul(p1_2, pmul(p3_3, p4)), sinA * D(-1) / D(12)),
    pscale(pmul(p1, pmul(p2_4, p6)), sinA * D(-1) / D(24)),
    pscale(pmul(p1, pmul(p2_3, pmul(p3, p5))), sinA * D(-1) / D(6)),
    pscale(pmul(p1, pmul(p2_3, p4_2)), sinA * D(-1) / D(12)),
    pscale(pmul(p1, pmul(p2_2, pmul(p3_2, p4))), sinA * D(-1) / D(4)),
    pscale(pmul(p1, pmul(p2, p3_4)), sinA * D(-1) / D(24)),
    pscale(pmul(p2_5, p5), sinA * D(-1) / D(120)),
    pscale(pmul(p2_4, pmul(p3, p4)), sinA * D(-1) / D(24)),
    pscale(pmul(p2_3, p3_3), sinA * D(-1) / D(36)),
    pscale(pmul(p1_7, p8), sinA * D(1) / D(5040)),
    pscale(pmul(p1_6, pmul(p2, p7)), sinA * D(1) / D(720)),
    pscale(pmul(p1_6, pmul(p3, p6)), sinA * D(1) / D(720)),
    pscale(pmul(p1_6, pmul(p4, p5)), sinA * D(1) / D(720)),
    pscale(pmul(p1_5, pmul(p2_2, p6)), sinA * D(1) / D(240)),
    pscale(pmul(p1_5, pmul(p2, pmul(p3, p5))), sinA * D(1) / D(120)),
    pscale(pmul(p1_5, pmul(p2, p4_2)), sinA * D(1) / D(240)),
    pscale(pmul(p1_5, pmul(p3_2, p4)), sinA * D(1) / D(240)),
    pscale(pmul(p1_4, pmul(p2_3, p5)), sinA * D(1) / D(144)),
    pscale(pmul(p1_4, pmul(p2_2, pmul(p3, p4))), sinA * D(1) / D(48)),
    pscale(pmul(p1_4, pmul(p2, p3_3)), sinA * D(1) / D(144)),
    pscale(pmul(p1_3, pmul(p2_4, p4)), sinA * D(1) / D(144)),
    pscale(pmul(p1_3, pmul(p2_3, p3_2)), sinA * D(1) / D(72)),
    pscale(pmul(p1_2, pmul(p2_5, p3)), sinA * D(1) / D(240)),
    pscale(pmul(p1, p2_7), sinA * D(1) / D(5040)),
    pscale(pmul(p1_9, p6), sinA * D(-1) / D(362880)),
    pscale(pmul(p1_8, pmul(p2, p5)), sinA * D(-1) / D(40320)),
    pscale(pmul(p1_8, pmul(p3, p4)), sinA * D(-1) / D(40320)),
    pscale(pmul(p1_7, pmul(p2_2, p4)), sinA * D(-1) / D(10080)),
    pscale(pmul(p1_7, pmul(p2, p3_2)), sinA * D(-1) / D(10080)),
    pscale(pmul(p1_6, pmul(p2_3, p3)), sinA * D(-1) / D(4320)),
    pscale(pmul(p1_5, p2_5), sinA * D(-1) / D(14400)),
    pscale(pmul(p1_11, p4), sinA * D(1) / D(39916800)),
    pscale(pmul(p1_10, pmul(p2, p3)), sinA * D(1) / D(3628800)),
    pscale(pmul(p1_9, p2_3), sinA * D(1) / D(2177280)),
    pscale(pmul(p1_13, p2), sinA * D(-1) / D(6227020800)),
    pscale(pmul(p1_2, p13), cosA * D(-1) / D(2)),
    pscale(pmul(p1, pmul(p2, p12)), cosA * D(-1)),
    pscale(pmul(p1, pmul(p3, p11)), cosA * D(-1)),
    pscale(pmul(p1, pmul(p4, p10)), cosA * D(-1)),
    pscale(pmul(p1, pmul(p5, p9)), cosA * D(-1)),
    pscale(pmul(p1, pmul(p6, p8)), cosA * D(-1)),
    pscale(pmul(p1, p7_2), cosA * D(-1) / D(2)),
    pscale(pmul(p2_2, p11), cosA * D(-1) / D(2)),
    pscale(pmul(p2, pmul(p3, p10)), cosA * D(-1)),
    pscale(pmul(p2, pmul(p4, p9)), cosA * D(-1)),
    pscale(pmul(p2, pmul(p5, p8)), cosA * D(-1)),
    pscale(pmul(p2, pmul(p6, p7)), cosA * D(-1)),
    pscale(pmul(p3_2, p9), cosA * D(-1) / D(2)),
    pscale(pmul(p3, pmul(p4, p8)), cosA * D(-1)),
    pscale(pmul(p3, pmul(p5, p7)), cosA * D(-1)),
    pscale(pmul(p3, p6_2), cosA * D(-1) / D(2)),
    pscale(pmul(p4_2, p7), cosA * D(-1) / D(2)),
    pscale(pmul(p4, pmul(p5, p6)), cosA * D(-1)),
    pscale(p5_3, cosA * D(-1) / D(6)),
    pscale(pmul(p1_4, p11), cosA * D(1) / D(24)),
    pscale(pmul(p1_3, pmul(p2, p10)), cosA * D(1) / D(6)),
    pscale(pmul(p1_3, pmul(p3, p9)), cosA * D(1) / D(6)),
    pscale(pmul(p1_3, pmul(p4, p8)), cosA * D(1) / D(6)),
    pscale(pmul(p1_3, pmul(p5, p7)), cosA * D(1) / D(6)),
    pscale(pmul(p1_3, p6_2), cosA * D(1) / D(12)),
    pscale(pmul(p1_2, pmul(p2_2, p9)), cosA * D(1) / D(4)),
    pscale(pmul(p1_2, pmul(p2, pmul(p3, p8))), cosA * D(1) / D(2)),
    pscale(pmul(p1_2, pmul(p2, pmul(p4, p7))), cosA * D(1) / D(2)),
    pscale(pmul(p1_2, pmul(p2, pmul(p5, p6))), cosA * D(1) / D(2)),
    pscale(pmul(p1_2, pmul(p3_2, p7)), cosA * D(1) / D(4)),
    pscale(pmul(p1_2, pmul(p3, pmul(p4, p6))), cosA * D(1) / D(2)),
    pscale(pmul(p1_2, pmul(p3, p5_2)), cosA * D(1) / D(4)),
    pscale(pmul(p1_2, pmul(p4_2, p5)), cosA * D(1) / D(4)),
    pscale(pmul(p1, pmul(p2_3, p8)), cosA * D(1) / D(6)),
    pscale(pmul(p1, pmul(p2_2, pmul(p3, p7))), cosA * D(1) / D(2)),
    pscale(pmul(p1, pmul(p2_2, pmul(p4, p6))), cosA * D(1) / D(2)),
    pscale(pmul(p1, pmul(p2_2, p5_2)), cosA * D(1) / D(4)),
    pscale(pmul(p1, pmul(p2, pmul(p3_2, p6))), cosA * D(1) / D(2)),
    pscale(pmul(p1, pmul(p2, pmul(p3, pmul(p4, p5)))), cosA * D(1)),
    pscale(pmul(p1, pmul(p2, p4_3)), cosA * D(1) / D(6)),
    pscale(pmul(p1, pmul(p3_3, p5)), cosA * D(1) / D(6)),
    pscale(pmul(p1, pmul(p3_2, p4_2)), cosA * D(1) / D(4)),
    pscale(pmul(p2_4, p7), cosA * D(1) / D(24)),
    pscale(pmul(p2_3, pmul(p3, p6)), cosA * D(1) / D(6)),
    pscale(pmul(p2_3, pmul(p4, p5)), cosA * D(1) / D(6)),
    pscale(pmul(p2_2, pmul(p3_2, p5)), cosA * D(1) / D(4)),
    pscale(pmul(p2_2, pmul(p3, p4_2)), cosA * D(1) / D(4)),
    pscale(pmul(p2, pmul(p3_3, p4)), cosA * D(1) / D(6)),
    pscale(p3_5, cosA * D(1) / D(120)),
    pscale(pmul(p1_6, p9), cosA * D(-1) / D(720)),
    pscale(pmul(p1_5, pmul(p2, p8)), cosA * D(-1) / D(120)),
    pscale(pmul(p1_5, pmul(p3, p7)), cosA * D(-1) / D(120)),
    pscale(pmul(p1_5, pmul(p4, p6)), cosA * D(-1) / D(120)),
    pscale(pmul(p1_5, p5_2), cosA * D(-1) / D(240)),
    pscale(pmul(p1_4, pmul(p2_2, p7)), cosA * D(-1) / D(48)),
    pscale(pmul(p1_4, pmul(p2, pmul(p3, p6))), cosA * D(-1) / D(24)),
    pscale(pmul(p1_4, pmul(p2, pmul(p4, p5))), cosA * D(-1) / D(24)),
    pscale(pmul(p1_4, pmul(p3_2, p5)), cosA * D(-1) / D(48)),
    pscale(pmul(p1_4, pmul(p3, p4_2)), cosA * D(-1) / D(48)),
    pscale(pmul(p1_3, pmul(p2_3, p6)), cosA * D(-1) / D(36)),
    pscale(pmul(p1_3, pmul(p2_2, pmul(p3, p5))), cosA * D(-1) / D(12)),
    pscale(pmul(p1_3, pmul(p2_2, p4_2)), cosA * D(-1) / D(24)),
    pscale(pmul(p1_3, pmul(p2, pmul(p3_2, p4))), cosA * D(-1) / D(12)),
    pscale(pmul(p1_3, p3_4), cosA * D(-1) / D(144)),
    pscale(pmul(p1_2, pmul(p2_4, p5)), cosA * D(-1) / D(48)),
    pscale(pmul(p1_2, pmul(p2_3, pmul(p3, p4))), cosA * D(-1) / D(12)),
    pscale(pmul(p1_2, pmul(p2_2, p3_3)), cosA * D(-1) / D(24)),
    pscale(pmul(p1, pmul(p2_5, p4)), cosA * D(-1) / D(120)),
    pscale(pmul(p1, pmul(p2_4, p3_2)), cosA * D(-1) / D(48)),
    pscale(pmul(p2_6, p3), cosA * D(-1) / D(720)),
    pscale(pmul(p1_8, p7), cosA * D(1) / D(40320)),
    pscale(pmul(p1_7, pmul(p2, p6)), cosA * D(1) / D(5040)),
    pscale(pmul(p1_7, pmul(p3, p5)), cosA * D(1) / D(5040)),
    pscale(pmul(p1_7, p4_2), cosA * D(1) / D(10080)),
    pscale(pmul(p1_6, pmul(p2_2, p5)), cosA * D(1) / D(1440)),
    pscale(pmul(p1_6, pmul(p2, pmul(p3, p4))), cosA * D(1) / D(720)),
    pscale(pmul(p1_6, p3_3), cosA * D(1) / D(4320)),
    pscale(pmul(p1_5, pmul(p2_3, p4)), cosA * D(1) / D(720)),
    pscale(pmul(p1_5, pmul(p2_2, p3_2)), cosA * D(1) / D(480)),
    pscale(pmul(p1_4, pmul(p2_4, p3)), cosA * D(1) / D(576)),
    pscale(pmul(p1_3, p2_6), cosA * D(1) / D(4320)),
    pscale(pmul(p1_10, p5), cosA * D(-1) / D(3628800)),
    pscale(pmul(p1_9, pmul(p2, p4)), cosA * D(-1) / D(362880)),
    pscale(pmul(p1_9, p3_2), cosA * D(-1) / D(725760)),
    pscale(pmul(p1_8, pmul(p2_2, p3)), cosA * D(-1) / D(80640)),
    pscale(pmul(p1_7, p2_4), cosA * D(-1) / D(120960)),
    pscale(pmul(p1_12, p3), cosA * D(1) / D(479001600)),
    pscale(pmul(p1_11, p2_2), cosA * D(1) / D(79833600)),
    pscale(p1_15, cosA * D(-1) / D(1307674368000)),
)
b15 = padd(
    pscale(q15, cosB),   # [sin X]_15 m=1
    pscale(pmul(q1, q14), sinB * D(-1)),
    pscale(pmul(q2, q13), sinB * D(-1)),
    pscale(pmul(q3, q12), sinB * D(-1)),
    pscale(pmul(q4, q11), sinB * D(-1)),
    pscale(pmul(q5, q10), sinB * D(-1)),
    pscale(pmul(q6, q9), sinB * D(-1)),
    pscale(pmul(q7, q8), sinB * D(-1)),
    pscale(pmul(q1_3, q12), sinB * D(1) / D(6)),
    pscale(pmul(q1_2, pmul(q2, q11)), sinB * D(1) / D(2)),
    pscale(pmul(q1_2, pmul(q3, q10)), sinB * D(1) / D(2)),
    pscale(pmul(q1_2, pmul(q4, q9)), sinB * D(1) / D(2)),
    pscale(pmul(q1_2, pmul(q5, q8)), sinB * D(1) / D(2)),
    pscale(pmul(q1_2, pmul(q6, q7)), sinB * D(1) / D(2)),
    pscale(pmul(q1, pmul(q2_2, q10)), sinB * D(1) / D(2)),
    pscale(pmul(q1, pmul(q2, pmul(q3, q9))), sinB * D(1)),
    pscale(pmul(q1, pmul(q2, pmul(q4, q8))), sinB * D(1)),
    pscale(pmul(q1, pmul(q2, pmul(q5, q7))), sinB * D(1)),
    pscale(pmul(q1, pmul(q2, q6_2)), sinB * D(1) / D(2)),
    pscale(pmul(q1, pmul(q3_2, q8)), sinB * D(1) / D(2)),
    pscale(pmul(q1, pmul(q3, pmul(q4, q7))), sinB * D(1)),
    pscale(pmul(q1, pmul(q3, pmul(q5, q6))), sinB * D(1)),
    pscale(pmul(q1, pmul(q4_2, q6)), sinB * D(1) / D(2)),
    pscale(pmul(q1, pmul(q4, q5_2)), sinB * D(1) / D(2)),
    pscale(pmul(q2_3, q9), sinB * D(1) / D(6)),
    pscale(pmul(q2_2, pmul(q3, q8)), sinB * D(1) / D(2)),
    pscale(pmul(q2_2, pmul(q4, q7)), sinB * D(1) / D(2)),
    pscale(pmul(q2_2, pmul(q5, q6)), sinB * D(1) / D(2)),
    pscale(pmul(q2, pmul(q3_2, q7)), sinB * D(1) / D(2)),
    pscale(pmul(q2, pmul(q3, pmul(q4, q6))), sinB * D(1)),
    pscale(pmul(q2, pmul(q3, q5_2)), sinB * D(1) / D(2)),
    pscale(pmul(q2, pmul(q4_2, q5)), sinB * D(1) / D(2)),
    pscale(pmul(q3_3, q6), sinB * D(1) / D(6)),
    pscale(pmul(q3_2, pmul(q4, q5)), sinB * D(1) / D(2)),
    pscale(pmul(q3, q4_3), sinB * D(1) / D(6)),
    pscale(pmul(q1_5, q10), sinB * D(-1) / D(120)),
    pscale(pmul(q1_4, pmul(q2, q9)), sinB * D(-1) / D(24)),
    pscale(pmul(q1_4, pmul(q3, q8)), sinB * D(-1) / D(24)),
    pscale(pmul(q1_4, pmul(q4, q7)), sinB * D(-1) / D(24)),
    pscale(pmul(q1_4, pmul(q5, q6)), sinB * D(-1) / D(24)),
    pscale(pmul(q1_3, pmul(q2_2, q8)), sinB * D(-1) / D(12)),
    pscale(pmul(q1_3, pmul(q2, pmul(q3, q7))), sinB * D(-1) / D(6)),
    pscale(pmul(q1_3, pmul(q2, pmul(q4, q6))), sinB * D(-1) / D(6)),
    pscale(pmul(q1_3, pmul(q2, q5_2)), sinB * D(-1) / D(12)),
    pscale(pmul(q1_3, pmul(q3_2, q6)), sinB * D(-1) / D(12)),
    pscale(pmul(q1_3, pmul(q3, pmul(q4, q5))), sinB * D(-1) / D(6)),
    pscale(pmul(q1_3, q4_3), sinB * D(-1) / D(36)),
    pscale(pmul(q1_2, pmul(q2_3, q7)), sinB * D(-1) / D(12)),
    pscale(pmul(q1_2, pmul(q2_2, pmul(q3, q6))), sinB * D(-1) / D(4)),
    pscale(pmul(q1_2, pmul(q2_2, pmul(q4, q5))), sinB * D(-1) / D(4)),
    pscale(pmul(q1_2, pmul(q2, pmul(q3_2, q5))), sinB * D(-1) / D(4)),
    pscale(pmul(q1_2, pmul(q2, pmul(q3, q4_2))), sinB * D(-1) / D(4)),
    pscale(pmul(q1_2, pmul(q3_3, q4)), sinB * D(-1) / D(12)),
    pscale(pmul(q1, pmul(q2_4, q6)), sinB * D(-1) / D(24)),
    pscale(pmul(q1, pmul(q2_3, pmul(q3, q5))), sinB * D(-1) / D(6)),
    pscale(pmul(q1, pmul(q2_3, q4_2)), sinB * D(-1) / D(12)),
    pscale(pmul(q1, pmul(q2_2, pmul(q3_2, q4))), sinB * D(-1) / D(4)),
    pscale(pmul(q1, pmul(q2, q3_4)), sinB * D(-1) / D(24)),
    pscale(pmul(q2_5, q5), sinB * D(-1) / D(120)),
    pscale(pmul(q2_4, pmul(q3, q4)), sinB * D(-1) / D(24)),
    pscale(pmul(q2_3, q3_3), sinB * D(-1) / D(36)),
    pscale(pmul(q1_7, q8), sinB * D(1) / D(5040)),
    pscale(pmul(q1_6, pmul(q2, q7)), sinB * D(1) / D(720)),
    pscale(pmul(q1_6, pmul(q3, q6)), sinB * D(1) / D(720)),
    pscale(pmul(q1_6, pmul(q4, q5)), sinB * D(1) / D(720)),
    pscale(pmul(q1_5, pmul(q2_2, q6)), sinB * D(1) / D(240)),
    pscale(pmul(q1_5, pmul(q2, pmul(q3, q5))), sinB * D(1) / D(120)),
    pscale(pmul(q1_5, pmul(q2, q4_2)), sinB * D(1) / D(240)),
    pscale(pmul(q1_5, pmul(q3_2, q4)), sinB * D(1) / D(240)),
    pscale(pmul(q1_4, pmul(q2_3, q5)), sinB * D(1) / D(144)),
    pscale(pmul(q1_4, pmul(q2_2, pmul(q3, q4))), sinB * D(1) / D(48)),
    pscale(pmul(q1_4, pmul(q2, q3_3)), sinB * D(1) / D(144)),
    pscale(pmul(q1_3, pmul(q2_4, q4)), sinB * D(1) / D(144)),
    pscale(pmul(q1_3, pmul(q2_3, q3_2)), sinB * D(1) / D(72)),
    pscale(pmul(q1_2, pmul(q2_5, q3)), sinB * D(1) / D(240)),
    pscale(pmul(q1, q2_7), sinB * D(1) / D(5040)),
    pscale(pmul(q1_9, q6), sinB * D(-1) / D(362880)),
    pscale(pmul(q1_8, pmul(q2, q5)), sinB * D(-1) / D(40320)),
    pscale(pmul(q1_8, pmul(q3, q4)), sinB * D(-1) / D(40320)),
    pscale(pmul(q1_7, pmul(q2_2, q4)), sinB * D(-1) / D(10080)),
    pscale(pmul(q1_7, pmul(q2, q3_2)), sinB * D(-1) / D(10080)),
    pscale(pmul(q1_6, pmul(q2_3, q3)), sinB * D(-1) / D(4320)),
    pscale(pmul(q1_5, q2_5), sinB * D(-1) / D(14400)),
    pscale(pmul(q1_11, q4), sinB * D(1) / D(39916800)),
    pscale(pmul(q1_10, pmul(q2, q3)), sinB * D(1) / D(3628800)),
    pscale(pmul(q1_9, q2_3), sinB * D(1) / D(2177280)),
    pscale(pmul(q1_13, q2), sinB * D(-1) / D(6227020800)),
    pscale(pmul(q1_2, q13), cosB * D(-1) / D(2)),
    pscale(pmul(q1, pmul(q2, q12)), cosB * D(-1)),
    pscale(pmul(q1, pmul(q3, q11)), cosB * D(-1)),
    pscale(pmul(q1, pmul(q4, q10)), cosB * D(-1)),
    pscale(pmul(q1, pmul(q5, q9)), cosB * D(-1)),
    pscale(pmul(q1, pmul(q6, q8)), cosB * D(-1)),
    pscale(pmul(q1, q7_2), cosB * D(-1) / D(2)),
    pscale(pmul(q2_2, q11), cosB * D(-1) / D(2)),
    pscale(pmul(q2, pmul(q3, q10)), cosB * D(-1)),
    pscale(pmul(q2, pmul(q4, q9)), cosB * D(-1)),
    pscale(pmul(q2, pmul(q5, q8)), cosB * D(-1)),
    pscale(pmul(q2, pmul(q6, q7)), cosB * D(-1)),
    pscale(pmul(q3_2, q9), cosB * D(-1) / D(2)),
    pscale(pmul(q3, pmul(q4, q8)), cosB * D(-1)),
    pscale(pmul(q3, pmul(q5, q7)), cosB * D(-1)),
    pscale(pmul(q3, q6_2), cosB * D(-1) / D(2)),
    pscale(pmul(q4_2, q7), cosB * D(-1) / D(2)),
    pscale(pmul(q4, pmul(q5, q6)), cosB * D(-1)),
    pscale(q5_3, cosB * D(-1) / D(6)),
    pscale(pmul(q1_4, q11), cosB * D(1) / D(24)),
    pscale(pmul(q1_3, pmul(q2, q10)), cosB * D(1) / D(6)),
    pscale(pmul(q1_3, pmul(q3, q9)), cosB * D(1) / D(6)),
    pscale(pmul(q1_3, pmul(q4, q8)), cosB * D(1) / D(6)),
    pscale(pmul(q1_3, pmul(q5, q7)), cosB * D(1) / D(6)),
    pscale(pmul(q1_3, q6_2), cosB * D(1) / D(12)),
    pscale(pmul(q1_2, pmul(q2_2, q9)), cosB * D(1) / D(4)),
    pscale(pmul(q1_2, pmul(q2, pmul(q3, q8))), cosB * D(1) / D(2)),
    pscale(pmul(q1_2, pmul(q2, pmul(q4, q7))), cosB * D(1) / D(2)),
    pscale(pmul(q1_2, pmul(q2, pmul(q5, q6))), cosB * D(1) / D(2)),
    pscale(pmul(q1_2, pmul(q3_2, q7)), cosB * D(1) / D(4)),
    pscale(pmul(q1_2, pmul(q3, pmul(q4, q6))), cosB * D(1) / D(2)),
    pscale(pmul(q1_2, pmul(q3, q5_2)), cosB * D(1) / D(4)),
    pscale(pmul(q1_2, pmul(q4_2, q5)), cosB * D(1) / D(4)),
    pscale(pmul(q1, pmul(q2_3, q8)), cosB * D(1) / D(6)),
    pscale(pmul(q1, pmul(q2_2, pmul(q3, q7))), cosB * D(1) / D(2)),
    pscale(pmul(q1, pmul(q2_2, pmul(q4, q6))), cosB * D(1) / D(2)),
    pscale(pmul(q1, pmul(q2_2, q5_2)), cosB * D(1) / D(4)),
    pscale(pmul(q1, pmul(q2, pmul(q3_2, q6))), cosB * D(1) / D(2)),
    pscale(pmul(q1, pmul(q2, pmul(q3, pmul(q4, q5)))), cosB * D(1)),
    pscale(pmul(q1, pmul(q2, q4_3)), cosB * D(1) / D(6)),
    pscale(pmul(q1, pmul(q3_3, q5)), cosB * D(1) / D(6)),
    pscale(pmul(q1, pmul(q3_2, q4_2)), cosB * D(1) / D(4)),
    pscale(pmul(q2_4, q7), cosB * D(1) / D(24)),
    pscale(pmul(q2_3, pmul(q3, q6)), cosB * D(1) / D(6)),
    pscale(pmul(q2_3, pmul(q4, q5)), cosB * D(1) / D(6)),
    pscale(pmul(q2_2, pmul(q3_2, q5)), cosB * D(1) / D(4)),
    pscale(pmul(q2_2, pmul(q3, q4_2)), cosB * D(1) / D(4)),
    pscale(pmul(q2, pmul(q3_3, q4)), cosB * D(1) / D(6)),
    pscale(q3_5, cosB * D(1) / D(120)),
    pscale(pmul(q1_6, q9), cosB * D(-1) / D(720)),
    pscale(pmul(q1_5, pmul(q2, q8)), cosB * D(-1) / D(120)),
    pscale(pmul(q1_5, pmul(q3, q7)), cosB * D(-1) / D(120)),
    pscale(pmul(q1_5, pmul(q4, q6)), cosB * D(-1) / D(120)),
    pscale(pmul(q1_5, q5_2), cosB * D(-1) / D(240)),
    pscale(pmul(q1_4, pmul(q2_2, q7)), cosB * D(-1) / D(48)),
    pscale(pmul(q1_4, pmul(q2, pmul(q3, q6))), cosB * D(-1) / D(24)),
    pscale(pmul(q1_4, pmul(q2, pmul(q4, q5))), cosB * D(-1) / D(24)),
    pscale(pmul(q1_4, pmul(q3_2, q5)), cosB * D(-1) / D(48)),
    pscale(pmul(q1_4, pmul(q3, q4_2)), cosB * D(-1) / D(48)),
    pscale(pmul(q1_3, pmul(q2_3, q6)), cosB * D(-1) / D(36)),
    pscale(pmul(q1_3, pmul(q2_2, pmul(q3, q5))), cosB * D(-1) / D(12)),
    pscale(pmul(q1_3, pmul(q2_2, q4_2)), cosB * D(-1) / D(24)),
    pscale(pmul(q1_3, pmul(q2, pmul(q3_2, q4))), cosB * D(-1) / D(12)),
    pscale(pmul(q1_3, q3_4), cosB * D(-1) / D(144)),
    pscale(pmul(q1_2, pmul(q2_4, q5)), cosB * D(-1) / D(48)),
    pscale(pmul(q1_2, pmul(q2_3, pmul(q3, q4))), cosB * D(-1) / D(12)),
    pscale(pmul(q1_2, pmul(q2_2, q3_3)), cosB * D(-1) / D(24)),
    pscale(pmul(q1, pmul(q2_5, q4)), cosB * D(-1) / D(120)),
    pscale(pmul(q1, pmul(q2_4, q3_2)), cosB * D(-1) / D(48)),
    pscale(pmul(q2_6, q3), cosB * D(-1) / D(720)),
    pscale(pmul(q1_8, q7), cosB * D(1) / D(40320)),
    pscale(pmul(q1_7, pmul(q2, q6)), cosB * D(1) / D(5040)),
    pscale(pmul(q1_7, pmul(q3, q5)), cosB * D(1) / D(5040)),
    pscale(pmul(q1_7, q4_2), cosB * D(1) / D(10080)),
    pscale(pmul(q1_6, pmul(q2_2, q5)), cosB * D(1) / D(1440)),
    pscale(pmul(q1_6, pmul(q2, pmul(q3, q4))), cosB * D(1) / D(720)),
    pscale(pmul(q1_6, q3_3), cosB * D(1) / D(4320)),
    pscale(pmul(q1_5, pmul(q2_3, q4)), cosB * D(1) / D(720)),
    pscale(pmul(q1_5, pmul(q2_2, q3_2)), cosB * D(1) / D(480)),
    pscale(pmul(q1_4, pmul(q2_4, q3)), cosB * D(1) / D(576)),
    pscale(pmul(q1_3, q2_6), cosB * D(1) / D(4320)),
    pscale(pmul(q1_10, q5), cosB * D(-1) / D(3628800)),
    pscale(pmul(q1_9, pmul(q2, q4)), cosB * D(-1) / D(362880)),
    pscale(pmul(q1_9, q3_2), cosB * D(-1) / D(725760)),
    pscale(pmul(q1_8, pmul(q2_2, q3)), cosB * D(-1) / D(80640)),
    pscale(pmul(q1_7, q2_4), cosB * D(-1) / D(120960)),
    pscale(pmul(q1_12, q3), cosB * D(1) / D(479001600)),
    pscale(pmul(q1_11, q2_2), cosB * D(1) / D(79833600)),
    pscale(q1_15, cosB * D(-1) / D(1307674368000)),
)
cos15 = padd(
    r15,   # [sin R]_15 m=1
    pscale(pmul(r1, r14), D(-1)),
    pscale(pmul(r2, r13), D(-1)),
    pscale(pmul(r3, r12), D(-1)),
    pscale(pmul(r4, r11), D(-1)),
    pscale(pmul(r5, r10), D(-1)),
    pscale(pmul(r6, r9), D(-1)),
    pscale(pmul(r7, r8), D(-1)),
    pscale(pmul(r1_3, r12), D(1) / D(6)),
    pscale(pmul(r1_2, pmul(r2, r11)), D(1) / D(2)),
    pscale(pmul(r1_2, pmul(r3, r10)), D(1) / D(2)),
    pscale(pmul(r1_2, pmul(r4, r9)), D(1) / D(2)),
    pscale(pmul(r1_2, pmul(r5, r8)), D(1) / D(2)),
    pscale(pmul(r1_2, pmul(r6, r7)), D(1) / D(2)),
    pscale(pmul(r1, pmul(r2_2, r10)), D(1) / D(2)),
    pscale(pmul(r1, pmul(r2, pmul(r3, r9))), D(1)),
    pscale(pmul(r1, pmul(r2, pmul(r4, r8))), D(1)),
    pscale(pmul(r1, pmul(r2, pmul(r5, r7))), D(1)),
    pscale(pmul(r1, pmul(r2, r6_2)), D(1) / D(2)),
    pscale(pmul(r1, pmul(r3_2, r8)), D(1) / D(2)),
    pscale(pmul(r1, pmul(r3, pmul(r4, r7))), D(1)),
    pscale(pmul(r1, pmul(r3, pmul(r5, r6))), D(1)),
    pscale(pmul(r1, pmul(r4_2, r6)), D(1) / D(2)),
    pscale(pmul(r1, pmul(r4, r5_2)), D(1) / D(2)),
    pscale(pmul(r2_3, r9), D(1) / D(6)),
    pscale(pmul(r2_2, pmul(r3, r8)), D(1) / D(2)),
    pscale(pmul(r2_2, pmul(r4, r7)), D(1) / D(2)),
    pscale(pmul(r2_2, pmul(r5, r6)), D(1) / D(2)),
    pscale(pmul(r2, pmul(r3_2, r7)), D(1) / D(2)),
    pscale(pmul(r2, pmul(r3, pmul(r4, r6))), D(1)),
    pscale(pmul(r2, pmul(r3, r5_2)), D(1) / D(2)),
    pscale(pmul(r2, pmul(r4_2, r5)), D(1) / D(2)),
    pscale(pmul(r3_3, r6), D(1) / D(6)),
    pscale(pmul(r3_2, pmul(r4, r5)), D(1) / D(2)),
    pscale(pmul(r3, r4_3), D(1) / D(6)),
    pscale(pmul(r1_5, r10), D(-1) / D(120)),
    pscale(pmul(r1_4, pmul(r2, r9)), D(-1) / D(24)),
    pscale(pmul(r1_4, pmul(r3, r8)), D(-1) / D(24)),
    pscale(pmul(r1_4, pmul(r4, r7)), D(-1) / D(24)),
    pscale(pmul(r1_4, pmul(r5, r6)), D(-1) / D(24)),
    pscale(pmul(r1_3, pmul(r2_2, r8)), D(-1) / D(12)),
    pscale(pmul(r1_3, pmul(r2, pmul(r3, r7))), D(-1) / D(6)),
    pscale(pmul(r1_3, pmul(r2, pmul(r4, r6))), D(-1) / D(6)),
    pscale(pmul(r1_3, pmul(r2, r5_2)), D(-1) / D(12)),
    pscale(pmul(r1_3, pmul(r3_2, r6)), D(-1) / D(12)),
    pscale(pmul(r1_3, pmul(r3, pmul(r4, r5))), D(-1) / D(6)),
    pscale(pmul(r1_3, r4_3), D(-1) / D(36)),
    pscale(pmul(r1_2, pmul(r2_3, r7)), D(-1) / D(12)),
    pscale(pmul(r1_2, pmul(r2_2, pmul(r3, r6))), D(-1) / D(4)),
    pscale(pmul(r1_2, pmul(r2_2, pmul(r4, r5))), D(-1) / D(4)),
    pscale(pmul(r1_2, pmul(r2, pmul(r3_2, r5))), D(-1) / D(4)),
    pscale(pmul(r1_2, pmul(r2, pmul(r3, r4_2))), D(-1) / D(4)),
    pscale(pmul(r1_2, pmul(r3_3, r4)), D(-1) / D(12)),
    pscale(pmul(r1, pmul(r2_4, r6)), D(-1) / D(24)),
    pscale(pmul(r1, pmul(r2_3, pmul(r3, r5))), D(-1) / D(6)),
    pscale(pmul(r1, pmul(r2_3, r4_2)), D(-1) / D(12)),
    pscale(pmul(r1, pmul(r2_2, pmul(r3_2, r4))), D(-1) / D(4)),
    pscale(pmul(r1, pmul(r2, r3_4)), D(-1) / D(24)),
    pscale(pmul(r2_5, r5), D(-1) / D(120)),
    pscale(pmul(r2_4, pmul(r3, r4)), D(-1) / D(24)),
    pscale(pmul(r2_3, r3_3), D(-1) / D(36)),
    pscale(pmul(r1_7, r8), D(1) / D(5040)),
    pscale(pmul(r1_6, pmul(r2, r7)), D(1) / D(720)),
    pscale(pmul(r1_6, pmul(r3, r6)), D(1) / D(720)),
    pscale(pmul(r1_6, pmul(r4, r5)), D(1) / D(720)),
    pscale(pmul(r1_5, pmul(r2_2, r6)), D(1) / D(240)),
    pscale(pmul(r1_5, pmul(r2, pmul(r3, r5))), D(1) / D(120)),
    pscale(pmul(r1_5, pmul(r2, r4_2)), D(1) / D(240)),
    pscale(pmul(r1_5, pmul(r3_2, r4)), D(1) / D(240)),
    pscale(pmul(r1_4, pmul(r2_3, r5)), D(1) / D(144)),
    pscale(pmul(r1_4, pmul(r2_2, pmul(r3, r4))), D(1) / D(48)),
    pscale(pmul(r1_4, pmul(r2, r3_3)), D(1) / D(144)),
    pscale(pmul(r1_3, pmul(r2_4, r4)), D(1) / D(144)),
    pscale(pmul(r1_3, pmul(r2_3, r3_2)), D(1) / D(72)),
    pscale(pmul(r1_2, pmul(r2_5, r3)), D(1) / D(240)),
    pscale(pmul(r1, r2_7), D(1) / D(5040)),
    pscale(pmul(r1_9, r6), D(-1) / D(362880)),
    pscale(pmul(r1_8, pmul(r2, r5)), D(-1) / D(40320)),
    pscale(pmul(r1_8, pmul(r3, r4)), D(-1) / D(40320)),
    pscale(pmul(r1_7, pmul(r2_2, r4)), D(-1) / D(10080)),
    pscale(pmul(r1_7, pmul(r2, r3_2)), D(-1) / D(10080)),
    pscale(pmul(r1_6, pmul(r2_3, r3)), D(-1) / D(4320)),
    pscale(pmul(r1_5, r2_5), D(-1) / D(14400)),
    pscale(pmul(r1_11, r4), D(1) / D(39916800)),
    pscale(pmul(r1_10, pmul(r2, r3)), D(1) / D(3628800)),
    pscale(pmul(r1_9, r2_3), D(1) / D(2177280)),
    pscale(pmul(r1_13, r2), D(-1) / D(6227020800)),
    pscale(pmul(r1_2, r13), D(-1) / D(2)),
    pscale(pmul(r1, pmul(r2, r12)), D(-1)),
    pscale(pmul(r1, pmul(r3, r11)), D(-1)),
    pscale(pmul(r1, pmul(r4, r10)), D(-1)),
    pscale(pmul(r1, pmul(r5, r9)), D(-1)),
    pscale(pmul(r1, pmul(r6, r8)), D(-1)),
    pscale(pmul(r1, r7_2), D(-1) / D(2)),
    pscale(pmul(r2_2, r11), D(-1) / D(2)),
    pscale(pmul(r2, pmul(r3, r10)), D(-1)),
    pscale(pmul(r2, pmul(r4, r9)), D(-1)),
    pscale(pmul(r2, pmul(r5, r8)), D(-1)),
    pscale(pmul(r2, pmul(r6, r7)), D(-1)),
    pscale(pmul(r3_2, r9), D(-1) / D(2)),
    pscale(pmul(r3, pmul(r4, r8)), D(-1)),
    pscale(pmul(r3, pmul(r5, r7)), D(-1)),
    pscale(pmul(r3, r6_2), D(-1) / D(2)),
    pscale(pmul(r4_2, r7), D(-1) / D(2)),
    pscale(pmul(r4, pmul(r5, r6)), D(-1)),
    pscale(r5_3, D(-1) / D(6)),
    pscale(pmul(r1_4, r11), D(1) / D(24)),
    pscale(pmul(r1_3, pmul(r2, r10)), D(1) / D(6)),
    pscale(pmul(r1_3, pmul(r3, r9)), D(1) / D(6)),
    pscale(pmul(r1_3, pmul(r4, r8)), D(1) / D(6)),
    pscale(pmul(r1_3, pmul(r5, r7)), D(1) / D(6)),
    pscale(pmul(r1_3, r6_2), D(1) / D(12)),
    pscale(pmul(r1_2, pmul(r2_2, r9)), D(1) / D(4)),
    pscale(pmul(r1_2, pmul(r2, pmul(r3, r8))), D(1) / D(2)),
    pscale(pmul(r1_2, pmul(r2, pmul(r4, r7))), D(1) / D(2)),
    pscale(pmul(r1_2, pmul(r2, pmul(r5, r6))), D(1) / D(2)),
    pscale(pmul(r1_2, pmul(r3_2, r7)), D(1) / D(4)),
    pscale(pmul(r1_2, pmul(r3, pmul(r4, r6))), D(1) / D(2)),
    pscale(pmul(r1_2, pmul(r3, r5_2)), D(1) / D(4)),
    pscale(pmul(r1_2, pmul(r4_2, r5)), D(1) / D(4)),
    pscale(pmul(r1, pmul(r2_3, r8)), D(1) / D(6)),
    pscale(pmul(r1, pmul(r2_2, pmul(r3, r7))), D(1) / D(2)),
    pscale(pmul(r1, pmul(r2_2, pmul(r4, r6))), D(1) / D(2)),
    pscale(pmul(r1, pmul(r2_2, r5_2)), D(1) / D(4)),
    pscale(pmul(r1, pmul(r2, pmul(r3_2, r6))), D(1) / D(2)),
    pscale(pmul(r1, pmul(r2, pmul(r3, pmul(r4, r5)))), D(1)),
    pscale(pmul(r1, pmul(r2, r4_3)), D(1) / D(6)),
    pscale(pmul(r1, pmul(r3_3, r5)), D(1) / D(6)),
    pscale(pmul(r1, pmul(r3_2, r4_2)), D(1) / D(4)),
    pscale(pmul(r2_4, r7), D(1) / D(24)),
    pscale(pmul(r2_3, pmul(r3, r6)), D(1) / D(6)),
    pscale(pmul(r2_3, pmul(r4, r5)), D(1) / D(6)),
    pscale(pmul(r2_2, pmul(r3_2, r5)), D(1) / D(4)),
    pscale(pmul(r2_2, pmul(r3, r4_2)), D(1) / D(4)),
    pscale(pmul(r2, pmul(r3_3, r4)), D(1) / D(6)),
    pscale(r3_5, D(1) / D(120)),
    pscale(pmul(r1_6, r9), D(-1) / D(720)),
    pscale(pmul(r1_5, pmul(r2, r8)), D(-1) / D(120)),
    pscale(pmul(r1_5, pmul(r3, r7)), D(-1) / D(120)),
    pscale(pmul(r1_5, pmul(r4, r6)), D(-1) / D(120)),
    pscale(pmul(r1_5, r5_2), D(-1) / D(240)),
    pscale(pmul(r1_4, pmul(r2_2, r7)), D(-1) / D(48)),
    pscale(pmul(r1_4, pmul(r2, pmul(r3, r6))), D(-1) / D(24)),
    pscale(pmul(r1_4, pmul(r2, pmul(r4, r5))), D(-1) / D(24)),
    pscale(pmul(r1_4, pmul(r3_2, r5)), D(-1) / D(48)),
    pscale(pmul(r1_4, pmul(r3, r4_2)), D(-1) / D(48)),
    pscale(pmul(r1_3, pmul(r2_3, r6)), D(-1) / D(36)),
    pscale(pmul(r1_3, pmul(r2_2, pmul(r3, r5))), D(-1) / D(12)),
    pscale(pmul(r1_3, pmul(r2_2, r4_2)), D(-1) / D(24)),
    pscale(pmul(r1_3, pmul(r2, pmul(r3_2, r4))), D(-1) / D(12)),
    pscale(pmul(r1_3, r3_4), D(-1) / D(144)),
    pscale(pmul(r1_2, pmul(r2_4, r5)), D(-1) / D(48)),
    pscale(pmul(r1_2, pmul(r2_3, pmul(r3, r4))), D(-1) / D(12)),
    pscale(pmul(r1_2, pmul(r2_2, r3_3)), D(-1) / D(24)),
    pscale(pmul(r1, pmul(r2_5, r4)), D(-1) / D(120)),
    pscale(pmul(r1, pmul(r2_4, r3_2)), D(-1) / D(48)),
    pscale(pmul(r2_6, r3), D(-1) / D(720)),
    pscale(pmul(r1_8, r7), D(1) / D(40320)),
    pscale(pmul(r1_7, pmul(r2, r6)), D(1) / D(5040)),
    pscale(pmul(r1_7, pmul(r3, r5)), D(1) / D(5040)),
    pscale(pmul(r1_7, r4_2), D(1) / D(10080)),
    pscale(pmul(r1_6, pmul(r2_2, r5)), D(1) / D(1440)),
    pscale(pmul(r1_6, pmul(r2, pmul(r3, r4))), D(1) / D(720)),
    pscale(pmul(r1_6, r3_3), D(1) / D(4320)),
    pscale(pmul(r1_5, pmul(r2_3, r4)), D(1) / D(720)),
    pscale(pmul(r1_5, pmul(r2_2, r3_2)), D(1) / D(480)),
    pscale(pmul(r1_4, pmul(r2_4, r3)), D(1) / D(576)),
    pscale(pmul(r1_3, r2_6), D(1) / D(4320)),
    pscale(pmul(r1_10, r5), D(-1) / D(3628800)),
    pscale(pmul(r1_9, pmul(r2, r4)), D(-1) / D(362880)),
    pscale(pmul(r1_9, r3_2), D(-1) / D(725760)),
    pscale(pmul(r1_8, pmul(r2_2, r3)), D(-1) / D(80640)),
    pscale(pmul(r1_7, r2_4), D(-1) / D(120960)),
    pscale(pmul(r1_12, r3), D(1) / D(479001600)),
    pscale(pmul(r1_11, r2_2), D(1) / D(79833600)),
    pscale(r1_15, D(-1) / D(1307674368000)),
)
X_poly = padd(pscale(cos15, SQ2 * half),
              pscale(padd(pmul(const(sinA), b15), pmul(a1, b14),
                          pmul(a2, b13), pmul(a3, b12), pmul(a4, b11),
                          pmul(a5, b10), pmul(a6, b9), pmul(a7, b8),
                          pmul(a8, b7), pmul(a9, b6), pmul(a10, b5),
                          pmul(a11, b4), pmul(a12, b3), pmul(a13, b2),
                          pmul(a14, b1), pscale(a15, sinB)), 2))

# ---------- sixteenth order (for e16) ----------
p16 = padd(pmul(pscale(VAR, TAU), pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, VAR))))))))))))))),   # tau(b^16+2b^15)
          pscale(pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, VAR)))))))))))))), 2 * TAU))
q16 = padd(pmul(pscale(VAR, TAU), pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, VAR))))))))))))))),   # tau(b^16+b^15/2)
          pscale(pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, VAR)))))))))))))), TAU * half))
r16 = pscale(pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, VAR)))))))))))))), 2 * TAU)        # 2 tau b^15
# additional named power polys (16th order needs p1^16, p2^8, p4^4, p8^2;
# 16 = 1*16 = 2*8 = 4+4+4+4 = 8+8 uniform partitions, 16 = 2^4)
p1_16 = pmul(p1_15, p1); p2_8 = pmul(p2_7, p2); p4_4 = pmul(p4_3, p4)
p8_2 = pmul(p8, p8)
q1_16 = pmul(q1_15, q1); q2_8 = pmul(q2_7, q2); q4_4 = pmul(q4_3, q4)
q8_2 = pmul(q8, q8)
r1_16 = pmul(r1_15, r1); r2_8 = pmul(r2_7, r2); r4_4 = pmul(r4_3, r4)
r8_2 = pmul(r8, r8)
# a16/b16/cos16 machine-generated from the composition table
# (multiset coefficient = perms/m! = 1/prod(cnt!); [sin X]_16 =
# sum_{m odd} (-1)^((m-1)/2)[X^m]_16/m!, [cos X]_16 likewise m even):
a16 = padd(
    pscale(p16, cosA),   # [sin X]_16 m=1
    pscale(pmul(p1, p15), sinA * D(-1)),
    pscale(pmul(p2, p14), sinA * D(-1)),
    pscale(pmul(p3, p13), sinA * D(-1)),
    pscale(pmul(p4, p12), sinA * D(-1)),
    pscale(pmul(p5, p11), sinA * D(-1)),
    pscale(pmul(p6, p10), sinA * D(-1)),
    pscale(pmul(p7, p9), sinA * D(-1)),
    pscale(p8_2, sinA * D(-1) / D(2)),
    pscale(pmul(p1_3, p13), sinA * D(1) / D(6)),
    pscale(pmul(p1_2, pmul(p2, p12)), sinA * D(1) / D(2)),
    pscale(pmul(p1_2, pmul(p3, p11)), sinA * D(1) / D(2)),
    pscale(pmul(p1_2, pmul(p4, p10)), sinA * D(1) / D(2)),
    pscale(pmul(p1_2, pmul(p5, p9)), sinA * D(1) / D(2)),
    pscale(pmul(p1_2, pmul(p6, p8)), sinA * D(1) / D(2)),
    pscale(pmul(p1_2, p7_2), sinA * D(1) / D(4)),
    pscale(pmul(p1, pmul(p2_2, p11)), sinA * D(1) / D(2)),
    pscale(pmul(p1, pmul(p2, pmul(p3, p10))), sinA * D(1)),
    pscale(pmul(p1, pmul(p2, pmul(p4, p9))), sinA * D(1)),
    pscale(pmul(p1, pmul(p2, pmul(p5, p8))), sinA * D(1)),
    pscale(pmul(p1, pmul(p2, pmul(p6, p7))), sinA * D(1)),
    pscale(pmul(p1, pmul(p3_2, p9)), sinA * D(1) / D(2)),
    pscale(pmul(p1, pmul(p3, pmul(p4, p8))), sinA * D(1)),
    pscale(pmul(p1, pmul(p3, pmul(p5, p7))), sinA * D(1)),
    pscale(pmul(p1, pmul(p3, p6_2)), sinA * D(1) / D(2)),
    pscale(pmul(p1, pmul(p4_2, p7)), sinA * D(1) / D(2)),
    pscale(pmul(p1, pmul(p4, pmul(p5, p6))), sinA * D(1)),
    pscale(pmul(p1, p5_3), sinA * D(1) / D(6)),
    pscale(pmul(p2_3, p10), sinA * D(1) / D(6)),
    pscale(pmul(p2_2, pmul(p3, p9)), sinA * D(1) / D(2)),
    pscale(pmul(p2_2, pmul(p4, p8)), sinA * D(1) / D(2)),
    pscale(pmul(p2_2, pmul(p5, p7)), sinA * D(1) / D(2)),
    pscale(pmul(p2_2, p6_2), sinA * D(1) / D(4)),
    pscale(pmul(p2, pmul(p3_2, p8)), sinA * D(1) / D(2)),
    pscale(pmul(p2, pmul(p3, pmul(p4, p7))), sinA * D(1)),
    pscale(pmul(p2, pmul(p3, pmul(p5, p6))), sinA * D(1)),
    pscale(pmul(p2, pmul(p4_2, p6)), sinA * D(1) / D(2)),
    pscale(pmul(p2, pmul(p4, p5_2)), sinA * D(1) / D(2)),
    pscale(pmul(p3_3, p7), sinA * D(1) / D(6)),
    pscale(pmul(p3_2, pmul(p4, p6)), sinA * D(1) / D(2)),
    pscale(pmul(p3_2, p5_2), sinA * D(1) / D(4)),
    pscale(pmul(p3, pmul(p4_2, p5)), sinA * D(1) / D(2)),
    pscale(p4_4, sinA * D(1) / D(24)),
    pscale(pmul(p1_5, p11), sinA * D(-1) / D(120)),
    pscale(pmul(p1_4, pmul(p2, p10)), sinA * D(-1) / D(24)),
    pscale(pmul(p1_4, pmul(p3, p9)), sinA * D(-1) / D(24)),
    pscale(pmul(p1_4, pmul(p4, p8)), sinA * D(-1) / D(24)),
    pscale(pmul(p1_4, pmul(p5, p7)), sinA * D(-1) / D(24)),
    pscale(pmul(p1_4, p6_2), sinA * D(-1) / D(48)),
    pscale(pmul(p1_3, pmul(p2_2, p9)), sinA * D(-1) / D(12)),
    pscale(pmul(p1_3, pmul(p2, pmul(p3, p8))), sinA * D(-1) / D(6)),
    pscale(pmul(p1_3, pmul(p2, pmul(p4, p7))), sinA * D(-1) / D(6)),
    pscale(pmul(p1_3, pmul(p2, pmul(p5, p6))), sinA * D(-1) / D(6)),
    pscale(pmul(p1_3, pmul(p3_2, p7)), sinA * D(-1) / D(12)),
    pscale(pmul(p1_3, pmul(p3, pmul(p4, p6))), sinA * D(-1) / D(6)),
    pscale(pmul(p1_3, pmul(p3, p5_2)), sinA * D(-1) / D(12)),
    pscale(pmul(p1_3, pmul(p4_2, p5)), sinA * D(-1) / D(12)),
    pscale(pmul(p1_2, pmul(p2_3, p8)), sinA * D(-1) / D(12)),
    pscale(pmul(p1_2, pmul(p2_2, pmul(p3, p7))), sinA * D(-1) / D(4)),
    pscale(pmul(p1_2, pmul(p2_2, pmul(p4, p6))), sinA * D(-1) / D(4)),
    pscale(pmul(p1_2, pmul(p2_2, p5_2)), sinA * D(-1) / D(8)),
    pscale(pmul(p1_2, pmul(p2, pmul(p3_2, p6))), sinA * D(-1) / D(4)),
    pscale(pmul(p1_2, pmul(p2, pmul(p3, pmul(p4, p5)))), sinA * D(-1) / D(2)),
    pscale(pmul(p1_2, pmul(p2, p4_3)), sinA * D(-1) / D(12)),
    pscale(pmul(p1_2, pmul(p3_3, p5)), sinA * D(-1) / D(12)),
    pscale(pmul(p1_2, pmul(p3_2, p4_2)), sinA * D(-1) / D(8)),
    pscale(pmul(p1, pmul(p2_4, p7)), sinA * D(-1) / D(24)),
    pscale(pmul(p1, pmul(p2_3, pmul(p3, p6))), sinA * D(-1) / D(6)),
    pscale(pmul(p1, pmul(p2_3, pmul(p4, p5))), sinA * D(-1) / D(6)),
    pscale(pmul(p1, pmul(p2_2, pmul(p3_2, p5))), sinA * D(-1) / D(4)),
    pscale(pmul(p1, pmul(p2_2, pmul(p3, p4_2))), sinA * D(-1) / D(4)),
    pscale(pmul(p1, pmul(p2, pmul(p3_3, p4))), sinA * D(-1) / D(6)),
    pscale(pmul(p1, p3_5), sinA * D(-1) / D(120)),
    pscale(pmul(p2_5, p6), sinA * D(-1) / D(120)),
    pscale(pmul(p2_4, pmul(p3, p5)), sinA * D(-1) / D(24)),
    pscale(pmul(p2_4, p4_2), sinA * D(-1) / D(48)),
    pscale(pmul(p2_3, pmul(p3_2, p4)), sinA * D(-1) / D(12)),
    pscale(pmul(p2_2, p3_4), sinA * D(-1) / D(48)),
    pscale(pmul(p1_7, p9), sinA * D(1) / D(5040)),
    pscale(pmul(p1_6, pmul(p2, p8)), sinA * D(1) / D(720)),
    pscale(pmul(p1_6, pmul(p3, p7)), sinA * D(1) / D(720)),
    pscale(pmul(p1_6, pmul(p4, p6)), sinA * D(1) / D(720)),
    pscale(pmul(p1_6, p5_2), sinA * D(1) / D(1440)),
    pscale(pmul(p1_5, pmul(p2_2, p7)), sinA * D(1) / D(240)),
    pscale(pmul(p1_5, pmul(p2, pmul(p3, p6))), sinA * D(1) / D(120)),
    pscale(pmul(p1_5, pmul(p2, pmul(p4, p5))), sinA * D(1) / D(120)),
    pscale(pmul(p1_5, pmul(p3_2, p5)), sinA * D(1) / D(240)),
    pscale(pmul(p1_5, pmul(p3, p4_2)), sinA * D(1) / D(240)),
    pscale(pmul(p1_4, pmul(p2_3, p6)), sinA * D(1) / D(144)),
    pscale(pmul(p1_4, pmul(p2_2, pmul(p3, p5))), sinA * D(1) / D(48)),
    pscale(pmul(p1_4, pmul(p2_2, p4_2)), sinA * D(1) / D(96)),
    pscale(pmul(p1_4, pmul(p2, pmul(p3_2, p4))), sinA * D(1) / D(48)),
    pscale(pmul(p1_4, p3_4), sinA * D(1) / D(576)),
    pscale(pmul(p1_3, pmul(p2_4, p5)), sinA * D(1) / D(144)),
    pscale(pmul(p1_3, pmul(p2_3, pmul(p3, p4))), sinA * D(1) / D(36)),
    pscale(pmul(p1_3, pmul(p2_2, p3_3)), sinA * D(1) / D(72)),
    pscale(pmul(p1_2, pmul(p2_5, p4)), sinA * D(1) / D(240)),
    pscale(pmul(p1_2, pmul(p2_4, p3_2)), sinA * D(1) / D(96)),
    pscale(pmul(p1, pmul(p2_6, p3)), sinA * D(1) / D(720)),
    pscale(p2_8, sinA * D(1) / D(40320)),
    pscale(pmul(p1_9, p7), sinA * D(-1) / D(362880)),
    pscale(pmul(p1_8, pmul(p2, p6)), sinA * D(-1) / D(40320)),
    pscale(pmul(p1_8, pmul(p3, p5)), sinA * D(-1) / D(40320)),
    pscale(pmul(p1_8, p4_2), sinA * D(-1) / D(80640)),
    pscale(pmul(p1_7, pmul(p2_2, p5)), sinA * D(-1) / D(10080)),
    pscale(pmul(p1_7, pmul(p2, pmul(p3, p4))), sinA * D(-1) / D(5040)),
    pscale(pmul(p1_7, p3_3), sinA * D(-1) / D(30240)),
    pscale(pmul(p1_6, pmul(p2_3, p4)), sinA * D(-1) / D(4320)),
    pscale(pmul(p1_6, pmul(p2_2, p3_2)), sinA * D(-1) / D(2880)),
    pscale(pmul(p1_5, pmul(p2_4, p3)), sinA * D(-1) / D(2880)),
    pscale(pmul(p1_4, p2_6), sinA * D(-1) / D(17280)),
    pscale(pmul(p1_11, p5), sinA * D(1) / D(39916800)),
    pscale(pmul(p1_10, pmul(p2, p4)), sinA * D(1) / D(3628800)),
    pscale(pmul(p1_10, p3_2), sinA * D(1) / D(7257600)),
    pscale(pmul(p1_9, pmul(p2_2, p3)), sinA * D(1) / D(725760)),
    pscale(pmul(p1_8, p2_4), sinA * D(1) / D(967680)),
    pscale(pmul(p1_13, p3), sinA * D(-1) / D(6227020800)),
    pscale(pmul(p1_12, p2_2), sinA * D(-1) / D(958003200)),
    pscale(p1_16, sinA * D(1) / D(20922789888000)),
    pscale(pmul(p1_2, p14), cosA * D(-1) / D(2)),
    pscale(pmul(p1, pmul(p2, p13)), cosA * D(-1)),
    pscale(pmul(p1, pmul(p3, p12)), cosA * D(-1)),
    pscale(pmul(p1, pmul(p4, p11)), cosA * D(-1)),
    pscale(pmul(p1, pmul(p5, p10)), cosA * D(-1)),
    pscale(pmul(p1, pmul(p6, p9)), cosA * D(-1)),
    pscale(pmul(p1, pmul(p7, p8)), cosA * D(-1)),
    pscale(pmul(p2_2, p12), cosA * D(-1) / D(2)),
    pscale(pmul(p2, pmul(p3, p11)), cosA * D(-1)),
    pscale(pmul(p2, pmul(p4, p10)), cosA * D(-1)),
    pscale(pmul(p2, pmul(p5, p9)), cosA * D(-1)),
    pscale(pmul(p2, pmul(p6, p8)), cosA * D(-1)),
    pscale(pmul(p2, p7_2), cosA * D(-1) / D(2)),
    pscale(pmul(p3_2, p10), cosA * D(-1) / D(2)),
    pscale(pmul(p3, pmul(p4, p9)), cosA * D(-1)),
    pscale(pmul(p3, pmul(p5, p8)), cosA * D(-1)),
    pscale(pmul(p3, pmul(p6, p7)), cosA * D(-1)),
    pscale(pmul(p4_2, p8), cosA * D(-1) / D(2)),
    pscale(pmul(p4, pmul(p5, p7)), cosA * D(-1)),
    pscale(pmul(p4, p6_2), cosA * D(-1) / D(2)),
    pscale(pmul(p5_2, p6), cosA * D(-1) / D(2)),
    pscale(pmul(p1_4, p12), cosA * D(1) / D(24)),
    pscale(pmul(p1_3, pmul(p2, p11)), cosA * D(1) / D(6)),
    pscale(pmul(p1_3, pmul(p3, p10)), cosA * D(1) / D(6)),
    pscale(pmul(p1_3, pmul(p4, p9)), cosA * D(1) / D(6)),
    pscale(pmul(p1_3, pmul(p5, p8)), cosA * D(1) / D(6)),
    pscale(pmul(p1_3, pmul(p6, p7)), cosA * D(1) / D(6)),
    pscale(pmul(p1_2, pmul(p2_2, p10)), cosA * D(1) / D(4)),
    pscale(pmul(p1_2, pmul(p2, pmul(p3, p9))), cosA * D(1) / D(2)),
    pscale(pmul(p1_2, pmul(p2, pmul(p4, p8))), cosA * D(1) / D(2)),
    pscale(pmul(p1_2, pmul(p2, pmul(p5, p7))), cosA * D(1) / D(2)),
    pscale(pmul(p1_2, pmul(p2, p6_2)), cosA * D(1) / D(4)),
    pscale(pmul(p1_2, pmul(p3_2, p8)), cosA * D(1) / D(4)),
    pscale(pmul(p1_2, pmul(p3, pmul(p4, p7))), cosA * D(1) / D(2)),
    pscale(pmul(p1_2, pmul(p3, pmul(p5, p6))), cosA * D(1) / D(2)),
    pscale(pmul(p1_2, pmul(p4_2, p6)), cosA * D(1) / D(4)),
    pscale(pmul(p1_2, pmul(p4, p5_2)), cosA * D(1) / D(4)),
    pscale(pmul(p1, pmul(p2_3, p9)), cosA * D(1) / D(6)),
    pscale(pmul(p1, pmul(p2_2, pmul(p3, p8))), cosA * D(1) / D(2)),
    pscale(pmul(p1, pmul(p2_2, pmul(p4, p7))), cosA * D(1) / D(2)),
    pscale(pmul(p1, pmul(p2_2, pmul(p5, p6))), cosA * D(1) / D(2)),
    pscale(pmul(p1, pmul(p2, pmul(p3_2, p7))), cosA * D(1) / D(2)),
    pscale(pmul(p1, pmul(p2, pmul(p3, pmul(p4, p6)))), cosA * D(1)),
    pscale(pmul(p1, pmul(p2, pmul(p3, p5_2))), cosA * D(1) / D(2)),
    pscale(pmul(p1, pmul(p2, pmul(p4_2, p5))), cosA * D(1) / D(2)),
    pscale(pmul(p1, pmul(p3_3, p6)), cosA * D(1) / D(6)),
    pscale(pmul(p1, pmul(p3_2, pmul(p4, p5))), cosA * D(1) / D(2)),
    pscale(pmul(p1, pmul(p3, p4_3)), cosA * D(1) / D(6)),
    pscale(pmul(p2_4, p8), cosA * D(1) / D(24)),
    pscale(pmul(p2_3, pmul(p3, p7)), cosA * D(1) / D(6)),
    pscale(pmul(p2_3, pmul(p4, p6)), cosA * D(1) / D(6)),
    pscale(pmul(p2_3, p5_2), cosA * D(1) / D(12)),
    pscale(pmul(p2_2, pmul(p3_2, p6)), cosA * D(1) / D(4)),
    pscale(pmul(p2_2, pmul(p3, pmul(p4, p5))), cosA * D(1) / D(2)),
    pscale(pmul(p2_2, p4_3), cosA * D(1) / D(12)),
    pscale(pmul(p2, pmul(p3_3, p5)), cosA * D(1) / D(6)),
    pscale(pmul(p2, pmul(p3_2, p4_2)), cosA * D(1) / D(4)),
    pscale(pmul(p3_4, p4), cosA * D(1) / D(24)),
    pscale(pmul(p1_6, p10), cosA * D(-1) / D(720)),
    pscale(pmul(p1_5, pmul(p2, p9)), cosA * D(-1) / D(120)),
    pscale(pmul(p1_5, pmul(p3, p8)), cosA * D(-1) / D(120)),
    pscale(pmul(p1_5, pmul(p4, p7)), cosA * D(-1) / D(120)),
    pscale(pmul(p1_5, pmul(p5, p6)), cosA * D(-1) / D(120)),
    pscale(pmul(p1_4, pmul(p2_2, p8)), cosA * D(-1) / D(48)),
    pscale(pmul(p1_4, pmul(p2, pmul(p3, p7))), cosA * D(-1) / D(24)),
    pscale(pmul(p1_4, pmul(p2, pmul(p4, p6))), cosA * D(-1) / D(24)),
    pscale(pmul(p1_4, pmul(p2, p5_2)), cosA * D(-1) / D(48)),
    pscale(pmul(p1_4, pmul(p3_2, p6)), cosA * D(-1) / D(48)),
    pscale(pmul(p1_4, pmul(p3, pmul(p4, p5))), cosA * D(-1) / D(24)),
    pscale(pmul(p1_4, p4_3), cosA * D(-1) / D(144)),
    pscale(pmul(p1_3, pmul(p2_3, p7)), cosA * D(-1) / D(36)),
    pscale(pmul(p1_3, pmul(p2_2, pmul(p3, p6))), cosA * D(-1) / D(12)),
    pscale(pmul(p1_3, pmul(p2_2, pmul(p4, p5))), cosA * D(-1) / D(12)),
    pscale(pmul(p1_3, pmul(p2, pmul(p3_2, p5))), cosA * D(-1) / D(12)),
    pscale(pmul(p1_3, pmul(p2, pmul(p3, p4_2))), cosA * D(-1) / D(12)),
    pscale(pmul(p1_3, pmul(p3_3, p4)), cosA * D(-1) / D(36)),
    pscale(pmul(p1_2, pmul(p2_4, p6)), cosA * D(-1) / D(48)),
    pscale(pmul(p1_2, pmul(p2_3, pmul(p3, p5))), cosA * D(-1) / D(12)),
    pscale(pmul(p1_2, pmul(p2_3, p4_2)), cosA * D(-1) / D(24)),
    pscale(pmul(p1_2, pmul(p2_2, pmul(p3_2, p4))), cosA * D(-1) / D(8)),
    pscale(pmul(p1_2, pmul(p2, p3_4)), cosA * D(-1) / D(48)),
    pscale(pmul(p1, pmul(p2_5, p5)), cosA * D(-1) / D(120)),
    pscale(pmul(p1, pmul(p2_4, pmul(p3, p4))), cosA * D(-1) / D(24)),
    pscale(pmul(p1, pmul(p2_3, p3_3)), cosA * D(-1) / D(36)),
    pscale(pmul(p2_6, p4), cosA * D(-1) / D(720)),
    pscale(pmul(p2_5, p3_2), cosA * D(-1) / D(240)),
    pscale(pmul(p1_8, p8), cosA * D(1) / D(40320)),
    pscale(pmul(p1_7, pmul(p2, p7)), cosA * D(1) / D(5040)),
    pscale(pmul(p1_7, pmul(p3, p6)), cosA * D(1) / D(5040)),
    pscale(pmul(p1_7, pmul(p4, p5)), cosA * D(1) / D(5040)),
    pscale(pmul(p1_6, pmul(p2_2, p6)), cosA * D(1) / D(1440)),
    pscale(pmul(p1_6, pmul(p2, pmul(p3, p5))), cosA * D(1) / D(720)),
    pscale(pmul(p1_6, pmul(p2, p4_2)), cosA * D(1) / D(1440)),
    pscale(pmul(p1_6, pmul(p3_2, p4)), cosA * D(1) / D(1440)),
    pscale(pmul(p1_5, pmul(p2_3, p5)), cosA * D(1) / D(720)),
    pscale(pmul(p1_5, pmul(p2_2, pmul(p3, p4))), cosA * D(1) / D(240)),
    pscale(pmul(p1_5, pmul(p2, p3_3)), cosA * D(1) / D(720)),
    pscale(pmul(p1_4, pmul(p2_4, p4)), cosA * D(1) / D(576)),
    pscale(pmul(p1_4, pmul(p2_3, p3_2)), cosA * D(1) / D(288)),
    pscale(pmul(p1_3, pmul(p2_5, p3)), cosA * D(1) / D(720)),
    pscale(pmul(p1_2, p2_7), cosA * D(1) / D(10080)),
    pscale(pmul(p1_10, p6), cosA * D(-1) / D(3628800)),
    pscale(pmul(p1_9, pmul(p2, p5)), cosA * D(-1) / D(362880)),
    pscale(pmul(p1_9, pmul(p3, p4)), cosA * D(-1) / D(362880)),
    pscale(pmul(p1_8, pmul(p2_2, p4)), cosA * D(-1) / D(80640)),
    pscale(pmul(p1_8, pmul(p2, p3_2)), cosA * D(-1) / D(80640)),
    pscale(pmul(p1_7, pmul(p2_3, p3)), cosA * D(-1) / D(30240)),
    pscale(pmul(p1_6, p2_5), cosA * D(-1) / D(86400)),
    pscale(pmul(p1_12, p4), cosA * D(1) / D(479001600)),
    pscale(pmul(p1_11, pmul(p2, p3)), cosA * D(1) / D(39916800)),
    pscale(pmul(p1_10, p2_3), cosA * D(1) / D(21772800)),
    pscale(pmul(p1_14, p2), cosA * D(-1) / D(87178291200)),
)
b16 = padd(
    pscale(q16, cosB),   # [sin X]_16 m=1
    pscale(pmul(q1, q15), sinB * D(-1)),
    pscale(pmul(q2, q14), sinB * D(-1)),
    pscale(pmul(q3, q13), sinB * D(-1)),
    pscale(pmul(q4, q12), sinB * D(-1)),
    pscale(pmul(q5, q11), sinB * D(-1)),
    pscale(pmul(q6, q10), sinB * D(-1)),
    pscale(pmul(q7, q9), sinB * D(-1)),
    pscale(q8_2, sinB * D(-1) / D(2)),
    pscale(pmul(q1_3, q13), sinB * D(1) / D(6)),
    pscale(pmul(q1_2, pmul(q2, q12)), sinB * D(1) / D(2)),
    pscale(pmul(q1_2, pmul(q3, q11)), sinB * D(1) / D(2)),
    pscale(pmul(q1_2, pmul(q4, q10)), sinB * D(1) / D(2)),
    pscale(pmul(q1_2, pmul(q5, q9)), sinB * D(1) / D(2)),
    pscale(pmul(q1_2, pmul(q6, q8)), sinB * D(1) / D(2)),
    pscale(pmul(q1_2, q7_2), sinB * D(1) / D(4)),
    pscale(pmul(q1, pmul(q2_2, q11)), sinB * D(1) / D(2)),
    pscale(pmul(q1, pmul(q2, pmul(q3, q10))), sinB * D(1)),
    pscale(pmul(q1, pmul(q2, pmul(q4, q9))), sinB * D(1)),
    pscale(pmul(q1, pmul(q2, pmul(q5, q8))), sinB * D(1)),
    pscale(pmul(q1, pmul(q2, pmul(q6, q7))), sinB * D(1)),
    pscale(pmul(q1, pmul(q3_2, q9)), sinB * D(1) / D(2)),
    pscale(pmul(q1, pmul(q3, pmul(q4, q8))), sinB * D(1)),
    pscale(pmul(q1, pmul(q3, pmul(q5, q7))), sinB * D(1)),
    pscale(pmul(q1, pmul(q3, q6_2)), sinB * D(1) / D(2)),
    pscale(pmul(q1, pmul(q4_2, q7)), sinB * D(1) / D(2)),
    pscale(pmul(q1, pmul(q4, pmul(q5, q6))), sinB * D(1)),
    pscale(pmul(q1, q5_3), sinB * D(1) / D(6)),
    pscale(pmul(q2_3, q10), sinB * D(1) / D(6)),
    pscale(pmul(q2_2, pmul(q3, q9)), sinB * D(1) / D(2)),
    pscale(pmul(q2_2, pmul(q4, q8)), sinB * D(1) / D(2)),
    pscale(pmul(q2_2, pmul(q5, q7)), sinB * D(1) / D(2)),
    pscale(pmul(q2_2, q6_2), sinB * D(1) / D(4)),
    pscale(pmul(q2, pmul(q3_2, q8)), sinB * D(1) / D(2)),
    pscale(pmul(q2, pmul(q3, pmul(q4, q7))), sinB * D(1)),
    pscale(pmul(q2, pmul(q3, pmul(q5, q6))), sinB * D(1)),
    pscale(pmul(q2, pmul(q4_2, q6)), sinB * D(1) / D(2)),
    pscale(pmul(q2, pmul(q4, q5_2)), sinB * D(1) / D(2)),
    pscale(pmul(q3_3, q7), sinB * D(1) / D(6)),
    pscale(pmul(q3_2, pmul(q4, q6)), sinB * D(1) / D(2)),
    pscale(pmul(q3_2, q5_2), sinB * D(1) / D(4)),
    pscale(pmul(q3, pmul(q4_2, q5)), sinB * D(1) / D(2)),
    pscale(q4_4, sinB * D(1) / D(24)),
    pscale(pmul(q1_5, q11), sinB * D(-1) / D(120)),
    pscale(pmul(q1_4, pmul(q2, q10)), sinB * D(-1) / D(24)),
    pscale(pmul(q1_4, pmul(q3, q9)), sinB * D(-1) / D(24)),
    pscale(pmul(q1_4, pmul(q4, q8)), sinB * D(-1) / D(24)),
    pscale(pmul(q1_4, pmul(q5, q7)), sinB * D(-1) / D(24)),
    pscale(pmul(q1_4, q6_2), sinB * D(-1) / D(48)),
    pscale(pmul(q1_3, pmul(q2_2, q9)), sinB * D(-1) / D(12)),
    pscale(pmul(q1_3, pmul(q2, pmul(q3, q8))), sinB * D(-1) / D(6)),
    pscale(pmul(q1_3, pmul(q2, pmul(q4, q7))), sinB * D(-1) / D(6)),
    pscale(pmul(q1_3, pmul(q2, pmul(q5, q6))), sinB * D(-1) / D(6)),
    pscale(pmul(q1_3, pmul(q3_2, q7)), sinB * D(-1) / D(12)),
    pscale(pmul(q1_3, pmul(q3, pmul(q4, q6))), sinB * D(-1) / D(6)),
    pscale(pmul(q1_3, pmul(q3, q5_2)), sinB * D(-1) / D(12)),
    pscale(pmul(q1_3, pmul(q4_2, q5)), sinB * D(-1) / D(12)),
    pscale(pmul(q1_2, pmul(q2_3, q8)), sinB * D(-1) / D(12)),
    pscale(pmul(q1_2, pmul(q2_2, pmul(q3, q7))), sinB * D(-1) / D(4)),
    pscale(pmul(q1_2, pmul(q2_2, pmul(q4, q6))), sinB * D(-1) / D(4)),
    pscale(pmul(q1_2, pmul(q2_2, q5_2)), sinB * D(-1) / D(8)),
    pscale(pmul(q1_2, pmul(q2, pmul(q3_2, q6))), sinB * D(-1) / D(4)),
    pscale(pmul(q1_2, pmul(q2, pmul(q3, pmul(q4, q5)))), sinB * D(-1) / D(2)),
    pscale(pmul(q1_2, pmul(q2, q4_3)), sinB * D(-1) / D(12)),
    pscale(pmul(q1_2, pmul(q3_3, q5)), sinB * D(-1) / D(12)),
    pscale(pmul(q1_2, pmul(q3_2, q4_2)), sinB * D(-1) / D(8)),
    pscale(pmul(q1, pmul(q2_4, q7)), sinB * D(-1) / D(24)),
    pscale(pmul(q1, pmul(q2_3, pmul(q3, q6))), sinB * D(-1) / D(6)),
    pscale(pmul(q1, pmul(q2_3, pmul(q4, q5))), sinB * D(-1) / D(6)),
    pscale(pmul(q1, pmul(q2_2, pmul(q3_2, q5))), sinB * D(-1) / D(4)),
    pscale(pmul(q1, pmul(q2_2, pmul(q3, q4_2))), sinB * D(-1) / D(4)),
    pscale(pmul(q1, pmul(q2, pmul(q3_3, q4))), sinB * D(-1) / D(6)),
    pscale(pmul(q1, q3_5), sinB * D(-1) / D(120)),
    pscale(pmul(q2_5, q6), sinB * D(-1) / D(120)),
    pscale(pmul(q2_4, pmul(q3, q5)), sinB * D(-1) / D(24)),
    pscale(pmul(q2_4, q4_2), sinB * D(-1) / D(48)),
    pscale(pmul(q2_3, pmul(q3_2, q4)), sinB * D(-1) / D(12)),
    pscale(pmul(q2_2, q3_4), sinB * D(-1) / D(48)),
    pscale(pmul(q1_7, q9), sinB * D(1) / D(5040)),
    pscale(pmul(q1_6, pmul(q2, q8)), sinB * D(1) / D(720)),
    pscale(pmul(q1_6, pmul(q3, q7)), sinB * D(1) / D(720)),
    pscale(pmul(q1_6, pmul(q4, q6)), sinB * D(1) / D(720)),
    pscale(pmul(q1_6, q5_2), sinB * D(1) / D(1440)),
    pscale(pmul(q1_5, pmul(q2_2, q7)), sinB * D(1) / D(240)),
    pscale(pmul(q1_5, pmul(q2, pmul(q3, q6))), sinB * D(1) / D(120)),
    pscale(pmul(q1_5, pmul(q2, pmul(q4, q5))), sinB * D(1) / D(120)),
    pscale(pmul(q1_5, pmul(q3_2, q5)), sinB * D(1) / D(240)),
    pscale(pmul(q1_5, pmul(q3, q4_2)), sinB * D(1) / D(240)),
    pscale(pmul(q1_4, pmul(q2_3, q6)), sinB * D(1) / D(144)),
    pscale(pmul(q1_4, pmul(q2_2, pmul(q3, q5))), sinB * D(1) / D(48)),
    pscale(pmul(q1_4, pmul(q2_2, q4_2)), sinB * D(1) / D(96)),
    pscale(pmul(q1_4, pmul(q2, pmul(q3_2, q4))), sinB * D(1) / D(48)),
    pscale(pmul(q1_4, q3_4), sinB * D(1) / D(576)),
    pscale(pmul(q1_3, pmul(q2_4, q5)), sinB * D(1) / D(144)),
    pscale(pmul(q1_3, pmul(q2_3, pmul(q3, q4))), sinB * D(1) / D(36)),
    pscale(pmul(q1_3, pmul(q2_2, q3_3)), sinB * D(1) / D(72)),
    pscale(pmul(q1_2, pmul(q2_5, q4)), sinB * D(1) / D(240)),
    pscale(pmul(q1_2, pmul(q2_4, q3_2)), sinB * D(1) / D(96)),
    pscale(pmul(q1, pmul(q2_6, q3)), sinB * D(1) / D(720)),
    pscale(q2_8, sinB * D(1) / D(40320)),
    pscale(pmul(q1_9, q7), sinB * D(-1) / D(362880)),
    pscale(pmul(q1_8, pmul(q2, q6)), sinB * D(-1) / D(40320)),
    pscale(pmul(q1_8, pmul(q3, q5)), sinB * D(-1) / D(40320)),
    pscale(pmul(q1_8, q4_2), sinB * D(-1) / D(80640)),
    pscale(pmul(q1_7, pmul(q2_2, q5)), sinB * D(-1) / D(10080)),
    pscale(pmul(q1_7, pmul(q2, pmul(q3, q4))), sinB * D(-1) / D(5040)),
    pscale(pmul(q1_7, q3_3), sinB * D(-1) / D(30240)),
    pscale(pmul(q1_6, pmul(q2_3, q4)), sinB * D(-1) / D(4320)),
    pscale(pmul(q1_6, pmul(q2_2, q3_2)), sinB * D(-1) / D(2880)),
    pscale(pmul(q1_5, pmul(q2_4, q3)), sinB * D(-1) / D(2880)),
    pscale(pmul(q1_4, q2_6), sinB * D(-1) / D(17280)),
    pscale(pmul(q1_11, q5), sinB * D(1) / D(39916800)),
    pscale(pmul(q1_10, pmul(q2, q4)), sinB * D(1) / D(3628800)),
    pscale(pmul(q1_10, q3_2), sinB * D(1) / D(7257600)),
    pscale(pmul(q1_9, pmul(q2_2, q3)), sinB * D(1) / D(725760)),
    pscale(pmul(q1_8, q2_4), sinB * D(1) / D(967680)),
    pscale(pmul(q1_13, q3), sinB * D(-1) / D(6227020800)),
    pscale(pmul(q1_12, q2_2), sinB * D(-1) / D(958003200)),
    pscale(q1_16, sinB * D(1) / D(20922789888000)),
    pscale(pmul(q1_2, q14), cosB * D(-1) / D(2)),
    pscale(pmul(q1, pmul(q2, q13)), cosB * D(-1)),
    pscale(pmul(q1, pmul(q3, q12)), cosB * D(-1)),
    pscale(pmul(q1, pmul(q4, q11)), cosB * D(-1)),
    pscale(pmul(q1, pmul(q5, q10)), cosB * D(-1)),
    pscale(pmul(q1, pmul(q6, q9)), cosB * D(-1)),
    pscale(pmul(q1, pmul(q7, q8)), cosB * D(-1)),
    pscale(pmul(q2_2, q12), cosB * D(-1) / D(2)),
    pscale(pmul(q2, pmul(q3, q11)), cosB * D(-1)),
    pscale(pmul(q2, pmul(q4, q10)), cosB * D(-1)),
    pscale(pmul(q2, pmul(q5, q9)), cosB * D(-1)),
    pscale(pmul(q2, pmul(q6, q8)), cosB * D(-1)),
    pscale(pmul(q2, q7_2), cosB * D(-1) / D(2)),
    pscale(pmul(q3_2, q10), cosB * D(-1) / D(2)),
    pscale(pmul(q3, pmul(q4, q9)), cosB * D(-1)),
    pscale(pmul(q3, pmul(q5, q8)), cosB * D(-1)),
    pscale(pmul(q3, pmul(q6, q7)), cosB * D(-1)),
    pscale(pmul(q4_2, q8), cosB * D(-1) / D(2)),
    pscale(pmul(q4, pmul(q5, q7)), cosB * D(-1)),
    pscale(pmul(q4, q6_2), cosB * D(-1) / D(2)),
    pscale(pmul(q5_2, q6), cosB * D(-1) / D(2)),
    pscale(pmul(q1_4, q12), cosB * D(1) / D(24)),
    pscale(pmul(q1_3, pmul(q2, q11)), cosB * D(1) / D(6)),
    pscale(pmul(q1_3, pmul(q3, q10)), cosB * D(1) / D(6)),
    pscale(pmul(q1_3, pmul(q4, q9)), cosB * D(1) / D(6)),
    pscale(pmul(q1_3, pmul(q5, q8)), cosB * D(1) / D(6)),
    pscale(pmul(q1_3, pmul(q6, q7)), cosB * D(1) / D(6)),
    pscale(pmul(q1_2, pmul(q2_2, q10)), cosB * D(1) / D(4)),
    pscale(pmul(q1_2, pmul(q2, pmul(q3, q9))), cosB * D(1) / D(2)),
    pscale(pmul(q1_2, pmul(q2, pmul(q4, q8))), cosB * D(1) / D(2)),
    pscale(pmul(q1_2, pmul(q2, pmul(q5, q7))), cosB * D(1) / D(2)),
    pscale(pmul(q1_2, pmul(q2, q6_2)), cosB * D(1) / D(4)),
    pscale(pmul(q1_2, pmul(q3_2, q8)), cosB * D(1) / D(4)),
    pscale(pmul(q1_2, pmul(q3, pmul(q4, q7))), cosB * D(1) / D(2)),
    pscale(pmul(q1_2, pmul(q3, pmul(q5, q6))), cosB * D(1) / D(2)),
    pscale(pmul(q1_2, pmul(q4_2, q6)), cosB * D(1) / D(4)),
    pscale(pmul(q1_2, pmul(q4, q5_2)), cosB * D(1) / D(4)),
    pscale(pmul(q1, pmul(q2_3, q9)), cosB * D(1) / D(6)),
    pscale(pmul(q1, pmul(q2_2, pmul(q3, q8))), cosB * D(1) / D(2)),
    pscale(pmul(q1, pmul(q2_2, pmul(q4, q7))), cosB * D(1) / D(2)),
    pscale(pmul(q1, pmul(q2_2, pmul(q5, q6))), cosB * D(1) / D(2)),
    pscale(pmul(q1, pmul(q2, pmul(q3_2, q7))), cosB * D(1) / D(2)),
    pscale(pmul(q1, pmul(q2, pmul(q3, pmul(q4, q6)))), cosB * D(1)),
    pscale(pmul(q1, pmul(q2, pmul(q3, q5_2))), cosB * D(1) / D(2)),
    pscale(pmul(q1, pmul(q2, pmul(q4_2, q5))), cosB * D(1) / D(2)),
    pscale(pmul(q1, pmul(q3_3, q6)), cosB * D(1) / D(6)),
    pscale(pmul(q1, pmul(q3_2, pmul(q4, q5))), cosB * D(1) / D(2)),
    pscale(pmul(q1, pmul(q3, q4_3)), cosB * D(1) / D(6)),
    pscale(pmul(q2_4, q8), cosB * D(1) / D(24)),
    pscale(pmul(q2_3, pmul(q3, q7)), cosB * D(1) / D(6)),
    pscale(pmul(q2_3, pmul(q4, q6)), cosB * D(1) / D(6)),
    pscale(pmul(q2_3, q5_2), cosB * D(1) / D(12)),
    pscale(pmul(q2_2, pmul(q3_2, q6)), cosB * D(1) / D(4)),
    pscale(pmul(q2_2, pmul(q3, pmul(q4, q5))), cosB * D(1) / D(2)),
    pscale(pmul(q2_2, q4_3), cosB * D(1) / D(12)),
    pscale(pmul(q2, pmul(q3_3, q5)), cosB * D(1) / D(6)),
    pscale(pmul(q2, pmul(q3_2, q4_2)), cosB * D(1) / D(4)),
    pscale(pmul(q3_4, q4), cosB * D(1) / D(24)),
    pscale(pmul(q1_6, q10), cosB * D(-1) / D(720)),
    pscale(pmul(q1_5, pmul(q2, q9)), cosB * D(-1) / D(120)),
    pscale(pmul(q1_5, pmul(q3, q8)), cosB * D(-1) / D(120)),
    pscale(pmul(q1_5, pmul(q4, q7)), cosB * D(-1) / D(120)),
    pscale(pmul(q1_5, pmul(q5, q6)), cosB * D(-1) / D(120)),
    pscale(pmul(q1_4, pmul(q2_2, q8)), cosB * D(-1) / D(48)),
    pscale(pmul(q1_4, pmul(q2, pmul(q3, q7))), cosB * D(-1) / D(24)),
    pscale(pmul(q1_4, pmul(q2, pmul(q4, q6))), cosB * D(-1) / D(24)),
    pscale(pmul(q1_4, pmul(q2, q5_2)), cosB * D(-1) / D(48)),
    pscale(pmul(q1_4, pmul(q3_2, q6)), cosB * D(-1) / D(48)),
    pscale(pmul(q1_4, pmul(q3, pmul(q4, q5))), cosB * D(-1) / D(24)),
    pscale(pmul(q1_4, q4_3), cosB * D(-1) / D(144)),
    pscale(pmul(q1_3, pmul(q2_3, q7)), cosB * D(-1) / D(36)),
    pscale(pmul(q1_3, pmul(q2_2, pmul(q3, q6))), cosB * D(-1) / D(12)),
    pscale(pmul(q1_3, pmul(q2_2, pmul(q4, q5))), cosB * D(-1) / D(12)),
    pscale(pmul(q1_3, pmul(q2, pmul(q3_2, q5))), cosB * D(-1) / D(12)),
    pscale(pmul(q1_3, pmul(q2, pmul(q3, q4_2))), cosB * D(-1) / D(12)),
    pscale(pmul(q1_3, pmul(q3_3, q4)), cosB * D(-1) / D(36)),
    pscale(pmul(q1_2, pmul(q2_4, q6)), cosB * D(-1) / D(48)),
    pscale(pmul(q1_2, pmul(q2_3, pmul(q3, q5))), cosB * D(-1) / D(12)),
    pscale(pmul(q1_2, pmul(q2_3, q4_2)), cosB * D(-1) / D(24)),
    pscale(pmul(q1_2, pmul(q2_2, pmul(q3_2, q4))), cosB * D(-1) / D(8)),
    pscale(pmul(q1_2, pmul(q2, q3_4)), cosB * D(-1) / D(48)),
    pscale(pmul(q1, pmul(q2_5, q5)), cosB * D(-1) / D(120)),
    pscale(pmul(q1, pmul(q2_4, pmul(q3, q4))), cosB * D(-1) / D(24)),
    pscale(pmul(q1, pmul(q2_3, q3_3)), cosB * D(-1) / D(36)),
    pscale(pmul(q2_6, q4), cosB * D(-1) / D(720)),
    pscale(pmul(q2_5, q3_2), cosB * D(-1) / D(240)),
    pscale(pmul(q1_8, q8), cosB * D(1) / D(40320)),
    pscale(pmul(q1_7, pmul(q2, q7)), cosB * D(1) / D(5040)),
    pscale(pmul(q1_7, pmul(q3, q6)), cosB * D(1) / D(5040)),
    pscale(pmul(q1_7, pmul(q4, q5)), cosB * D(1) / D(5040)),
    pscale(pmul(q1_6, pmul(q2_2, q6)), cosB * D(1) / D(1440)),
    pscale(pmul(q1_6, pmul(q2, pmul(q3, q5))), cosB * D(1) / D(720)),
    pscale(pmul(q1_6, pmul(q2, q4_2)), cosB * D(1) / D(1440)),
    pscale(pmul(q1_6, pmul(q3_2, q4)), cosB * D(1) / D(1440)),
    pscale(pmul(q1_5, pmul(q2_3, q5)), cosB * D(1) / D(720)),
    pscale(pmul(q1_5, pmul(q2_2, pmul(q3, q4))), cosB * D(1) / D(240)),
    pscale(pmul(q1_5, pmul(q2, q3_3)), cosB * D(1) / D(720)),
    pscale(pmul(q1_4, pmul(q2_4, q4)), cosB * D(1) / D(576)),
    pscale(pmul(q1_4, pmul(q2_3, q3_2)), cosB * D(1) / D(288)),
    pscale(pmul(q1_3, pmul(q2_5, q3)), cosB * D(1) / D(720)),
    pscale(pmul(q1_2, q2_7), cosB * D(1) / D(10080)),
    pscale(pmul(q1_10, q6), cosB * D(-1) / D(3628800)),
    pscale(pmul(q1_9, pmul(q2, q5)), cosB * D(-1) / D(362880)),
    pscale(pmul(q1_9, pmul(q3, q4)), cosB * D(-1) / D(362880)),
    pscale(pmul(q1_8, pmul(q2_2, q4)), cosB * D(-1) / D(80640)),
    pscale(pmul(q1_8, pmul(q2, q3_2)), cosB * D(-1) / D(80640)),
    pscale(pmul(q1_7, pmul(q2_3, q3)), cosB * D(-1) / D(30240)),
    pscale(pmul(q1_6, q2_5), cosB * D(-1) / D(86400)),
    pscale(pmul(q1_12, q4), cosB * D(1) / D(479001600)),
    pscale(pmul(q1_11, pmul(q2, q3)), cosB * D(1) / D(39916800)),
    pscale(pmul(q1_10, q2_3), cosB * D(1) / D(21772800)),
    pscale(pmul(q1_14, q2), cosB * D(-1) / D(87178291200)),
)
cos16 = padd(
    r16,   # [sin R]_16 m=1
    pscale(pmul(r1, r15), D(-1)),
    pscale(pmul(r2, r14), D(-1)),
    pscale(pmul(r3, r13), D(-1)),
    pscale(pmul(r4, r12), D(-1)),
    pscale(pmul(r5, r11), D(-1)),
    pscale(pmul(r6, r10), D(-1)),
    pscale(pmul(r7, r9), D(-1)),
    pscale(r8_2, D(-1) / D(2)),
    pscale(pmul(r1_3, r13), D(1) / D(6)),
    pscale(pmul(r1_2, pmul(r2, r12)), D(1) / D(2)),
    pscale(pmul(r1_2, pmul(r3, r11)), D(1) / D(2)),
    pscale(pmul(r1_2, pmul(r4, r10)), D(1) / D(2)),
    pscale(pmul(r1_2, pmul(r5, r9)), D(1) / D(2)),
    pscale(pmul(r1_2, pmul(r6, r8)), D(1) / D(2)),
    pscale(pmul(r1_2, r7_2), D(1) / D(4)),
    pscale(pmul(r1, pmul(r2_2, r11)), D(1) / D(2)),
    pscale(pmul(r1, pmul(r2, pmul(r3, r10))), D(1)),
    pscale(pmul(r1, pmul(r2, pmul(r4, r9))), D(1)),
    pscale(pmul(r1, pmul(r2, pmul(r5, r8))), D(1)),
    pscale(pmul(r1, pmul(r2, pmul(r6, r7))), D(1)),
    pscale(pmul(r1, pmul(r3_2, r9)), D(1) / D(2)),
    pscale(pmul(r1, pmul(r3, pmul(r4, r8))), D(1)),
    pscale(pmul(r1, pmul(r3, pmul(r5, r7))), D(1)),
    pscale(pmul(r1, pmul(r3, r6_2)), D(1) / D(2)),
    pscale(pmul(r1, pmul(r4_2, r7)), D(1) / D(2)),
    pscale(pmul(r1, pmul(r4, pmul(r5, r6))), D(1)),
    pscale(pmul(r1, r5_3), D(1) / D(6)),
    pscale(pmul(r2_3, r10), D(1) / D(6)),
    pscale(pmul(r2_2, pmul(r3, r9)), D(1) / D(2)),
    pscale(pmul(r2_2, pmul(r4, r8)), D(1) / D(2)),
    pscale(pmul(r2_2, pmul(r5, r7)), D(1) / D(2)),
    pscale(pmul(r2_2, r6_2), D(1) / D(4)),
    pscale(pmul(r2, pmul(r3_2, r8)), D(1) / D(2)),
    pscale(pmul(r2, pmul(r3, pmul(r4, r7))), D(1)),
    pscale(pmul(r2, pmul(r3, pmul(r5, r6))), D(1)),
    pscale(pmul(r2, pmul(r4_2, r6)), D(1) / D(2)),
    pscale(pmul(r2, pmul(r4, r5_2)), D(1) / D(2)),
    pscale(pmul(r3_3, r7), D(1) / D(6)),
    pscale(pmul(r3_2, pmul(r4, r6)), D(1) / D(2)),
    pscale(pmul(r3_2, r5_2), D(1) / D(4)),
    pscale(pmul(r3, pmul(r4_2, r5)), D(1) / D(2)),
    pscale(r4_4, D(1) / D(24)),
    pscale(pmul(r1_5, r11), D(-1) / D(120)),
    pscale(pmul(r1_4, pmul(r2, r10)), D(-1) / D(24)),
    pscale(pmul(r1_4, pmul(r3, r9)), D(-1) / D(24)),
    pscale(pmul(r1_4, pmul(r4, r8)), D(-1) / D(24)),
    pscale(pmul(r1_4, pmul(r5, r7)), D(-1) / D(24)),
    pscale(pmul(r1_4, r6_2), D(-1) / D(48)),
    pscale(pmul(r1_3, pmul(r2_2, r9)), D(-1) / D(12)),
    pscale(pmul(r1_3, pmul(r2, pmul(r3, r8))), D(-1) / D(6)),
    pscale(pmul(r1_3, pmul(r2, pmul(r4, r7))), D(-1) / D(6)),
    pscale(pmul(r1_3, pmul(r2, pmul(r5, r6))), D(-1) / D(6)),
    pscale(pmul(r1_3, pmul(r3_2, r7)), D(-1) / D(12)),
    pscale(pmul(r1_3, pmul(r3, pmul(r4, r6))), D(-1) / D(6)),
    pscale(pmul(r1_3, pmul(r3, r5_2)), D(-1) / D(12)),
    pscale(pmul(r1_3, pmul(r4_2, r5)), D(-1) / D(12)),
    pscale(pmul(r1_2, pmul(r2_3, r8)), D(-1) / D(12)),
    pscale(pmul(r1_2, pmul(r2_2, pmul(r3, r7))), D(-1) / D(4)),
    pscale(pmul(r1_2, pmul(r2_2, pmul(r4, r6))), D(-1) / D(4)),
    pscale(pmul(r1_2, pmul(r2_2, r5_2)), D(-1) / D(8)),
    pscale(pmul(r1_2, pmul(r2, pmul(r3_2, r6))), D(-1) / D(4)),
    pscale(pmul(r1_2, pmul(r2, pmul(r3, pmul(r4, r5)))), D(-1) / D(2)),
    pscale(pmul(r1_2, pmul(r2, r4_3)), D(-1) / D(12)),
    pscale(pmul(r1_2, pmul(r3_3, r5)), D(-1) / D(12)),
    pscale(pmul(r1_2, pmul(r3_2, r4_2)), D(-1) / D(8)),
    pscale(pmul(r1, pmul(r2_4, r7)), D(-1) / D(24)),
    pscale(pmul(r1, pmul(r2_3, pmul(r3, r6))), D(-1) / D(6)),
    pscale(pmul(r1, pmul(r2_3, pmul(r4, r5))), D(-1) / D(6)),
    pscale(pmul(r1, pmul(r2_2, pmul(r3_2, r5))), D(-1) / D(4)),
    pscale(pmul(r1, pmul(r2_2, pmul(r3, r4_2))), D(-1) / D(4)),
    pscale(pmul(r1, pmul(r2, pmul(r3_3, r4))), D(-1) / D(6)),
    pscale(pmul(r1, r3_5), D(-1) / D(120)),
    pscale(pmul(r2_5, r6), D(-1) / D(120)),
    pscale(pmul(r2_4, pmul(r3, r5)), D(-1) / D(24)),
    pscale(pmul(r2_4, r4_2), D(-1) / D(48)),
    pscale(pmul(r2_3, pmul(r3_2, r4)), D(-1) / D(12)),
    pscale(pmul(r2_2, r3_4), D(-1) / D(48)),
    pscale(pmul(r1_7, r9), D(1) / D(5040)),
    pscale(pmul(r1_6, pmul(r2, r8)), D(1) / D(720)),
    pscale(pmul(r1_6, pmul(r3, r7)), D(1) / D(720)),
    pscale(pmul(r1_6, pmul(r4, r6)), D(1) / D(720)),
    pscale(pmul(r1_6, r5_2), D(1) / D(1440)),
    pscale(pmul(r1_5, pmul(r2_2, r7)), D(1) / D(240)),
    pscale(pmul(r1_5, pmul(r2, pmul(r3, r6))), D(1) / D(120)),
    pscale(pmul(r1_5, pmul(r2, pmul(r4, r5))), D(1) / D(120)),
    pscale(pmul(r1_5, pmul(r3_2, r5)), D(1) / D(240)),
    pscale(pmul(r1_5, pmul(r3, r4_2)), D(1) / D(240)),
    pscale(pmul(r1_4, pmul(r2_3, r6)), D(1) / D(144)),
    pscale(pmul(r1_4, pmul(r2_2, pmul(r3, r5))), D(1) / D(48)),
    pscale(pmul(r1_4, pmul(r2_2, r4_2)), D(1) / D(96)),
    pscale(pmul(r1_4, pmul(r2, pmul(r3_2, r4))), D(1) / D(48)),
    pscale(pmul(r1_4, r3_4), D(1) / D(576)),
    pscale(pmul(r1_3, pmul(r2_4, r5)), D(1) / D(144)),
    pscale(pmul(r1_3, pmul(r2_3, pmul(r3, r4))), D(1) / D(36)),
    pscale(pmul(r1_3, pmul(r2_2, r3_3)), D(1) / D(72)),
    pscale(pmul(r1_2, pmul(r2_5, r4)), D(1) / D(240)),
    pscale(pmul(r1_2, pmul(r2_4, r3_2)), D(1) / D(96)),
    pscale(pmul(r1, pmul(r2_6, r3)), D(1) / D(720)),
    pscale(r2_8, D(1) / D(40320)),
    pscale(pmul(r1_9, r7), D(-1) / D(362880)),
    pscale(pmul(r1_8, pmul(r2, r6)), D(-1) / D(40320)),
    pscale(pmul(r1_8, pmul(r3, r5)), D(-1) / D(40320)),
    pscale(pmul(r1_8, r4_2), D(-1) / D(80640)),
    pscale(pmul(r1_7, pmul(r2_2, r5)), D(-1) / D(10080)),
    pscale(pmul(r1_7, pmul(r2, pmul(r3, r4))), D(-1) / D(5040)),
    pscale(pmul(r1_7, r3_3), D(-1) / D(30240)),
    pscale(pmul(r1_6, pmul(r2_3, r4)), D(-1) / D(4320)),
    pscale(pmul(r1_6, pmul(r2_2, r3_2)), D(-1) / D(2880)),
    pscale(pmul(r1_5, pmul(r2_4, r3)), D(-1) / D(2880)),
    pscale(pmul(r1_4, r2_6), D(-1) / D(17280)),
    pscale(pmul(r1_11, r5), D(1) / D(39916800)),
    pscale(pmul(r1_10, pmul(r2, r4)), D(1) / D(3628800)),
    pscale(pmul(r1_10, r3_2), D(1) / D(7257600)),
    pscale(pmul(r1_9, pmul(r2_2, r3)), D(1) / D(725760)),
    pscale(pmul(r1_8, r2_4), D(1) / D(967680)),
    pscale(pmul(r1_13, r3), D(-1) / D(6227020800)),
    pscale(pmul(r1_12, r2_2), D(-1) / D(958003200)),
    pscale(r1_16, D(1) / D(20922789888000)),
    pscale(pmul(r1_2, r14), D(-1) / D(2)),
    pscale(pmul(r1, pmul(r2, r13)), D(-1)),
    pscale(pmul(r1, pmul(r3, r12)), D(-1)),
    pscale(pmul(r1, pmul(r4, r11)), D(-1)),
    pscale(pmul(r1, pmul(r5, r10)), D(-1)),
    pscale(pmul(r1, pmul(r6, r9)), D(-1)),
    pscale(pmul(r1, pmul(r7, r8)), D(-1)),
    pscale(pmul(r2_2, r12), D(-1) / D(2)),
    pscale(pmul(r2, pmul(r3, r11)), D(-1)),
    pscale(pmul(r2, pmul(r4, r10)), D(-1)),
    pscale(pmul(r2, pmul(r5, r9)), D(-1)),
    pscale(pmul(r2, pmul(r6, r8)), D(-1)),
    pscale(pmul(r2, r7_2), D(-1) / D(2)),
    pscale(pmul(r3_2, r10), D(-1) / D(2)),
    pscale(pmul(r3, pmul(r4, r9)), D(-1)),
    pscale(pmul(r3, pmul(r5, r8)), D(-1)),
    pscale(pmul(r3, pmul(r6, r7)), D(-1)),
    pscale(pmul(r4_2, r8), D(-1) / D(2)),
    pscale(pmul(r4, pmul(r5, r7)), D(-1)),
    pscale(pmul(r4, r6_2), D(-1) / D(2)),
    pscale(pmul(r5_2, r6), D(-1) / D(2)),
    pscale(pmul(r1_4, r12), D(1) / D(24)),
    pscale(pmul(r1_3, pmul(r2, r11)), D(1) / D(6)),
    pscale(pmul(r1_3, pmul(r3, r10)), D(1) / D(6)),
    pscale(pmul(r1_3, pmul(r4, r9)), D(1) / D(6)),
    pscale(pmul(r1_3, pmul(r5, r8)), D(1) / D(6)),
    pscale(pmul(r1_3, pmul(r6, r7)), D(1) / D(6)),
    pscale(pmul(r1_2, pmul(r2_2, r10)), D(1) / D(4)),
    pscale(pmul(r1_2, pmul(r2, pmul(r3, r9))), D(1) / D(2)),
    pscale(pmul(r1_2, pmul(r2, pmul(r4, r8))), D(1) / D(2)),
    pscale(pmul(r1_2, pmul(r2, pmul(r5, r7))), D(1) / D(2)),
    pscale(pmul(r1_2, pmul(r2, r6_2)), D(1) / D(4)),
    pscale(pmul(r1_2, pmul(r3_2, r8)), D(1) / D(4)),
    pscale(pmul(r1_2, pmul(r3, pmul(r4, r7))), D(1) / D(2)),
    pscale(pmul(r1_2, pmul(r3, pmul(r5, r6))), D(1) / D(2)),
    pscale(pmul(r1_2, pmul(r4_2, r6)), D(1) / D(4)),
    pscale(pmul(r1_2, pmul(r4, r5_2)), D(1) / D(4)),
    pscale(pmul(r1, pmul(r2_3, r9)), D(1) / D(6)),
    pscale(pmul(r1, pmul(r2_2, pmul(r3, r8))), D(1) / D(2)),
    pscale(pmul(r1, pmul(r2_2, pmul(r4, r7))), D(1) / D(2)),
    pscale(pmul(r1, pmul(r2_2, pmul(r5, r6))), D(1) / D(2)),
    pscale(pmul(r1, pmul(r2, pmul(r3_2, r7))), D(1) / D(2)),
    pscale(pmul(r1, pmul(r2, pmul(r3, pmul(r4, r6)))), D(1)),
    pscale(pmul(r1, pmul(r2, pmul(r3, r5_2))), D(1) / D(2)),
    pscale(pmul(r1, pmul(r2, pmul(r4_2, r5))), D(1) / D(2)),
    pscale(pmul(r1, pmul(r3_3, r6)), D(1) / D(6)),
    pscale(pmul(r1, pmul(r3_2, pmul(r4, r5))), D(1) / D(2)),
    pscale(pmul(r1, pmul(r3, r4_3)), D(1) / D(6)),
    pscale(pmul(r2_4, r8), D(1) / D(24)),
    pscale(pmul(r2_3, pmul(r3, r7)), D(1) / D(6)),
    pscale(pmul(r2_3, pmul(r4, r6)), D(1) / D(6)),
    pscale(pmul(r2_3, r5_2), D(1) / D(12)),
    pscale(pmul(r2_2, pmul(r3_2, r6)), D(1) / D(4)),
    pscale(pmul(r2_2, pmul(r3, pmul(r4, r5))), D(1) / D(2)),
    pscale(pmul(r2_2, r4_3), D(1) / D(12)),
    pscale(pmul(r2, pmul(r3_3, r5)), D(1) / D(6)),
    pscale(pmul(r2, pmul(r3_2, r4_2)), D(1) / D(4)),
    pscale(pmul(r3_4, r4), D(1) / D(24)),
    pscale(pmul(r1_6, r10), D(-1) / D(720)),
    pscale(pmul(r1_5, pmul(r2, r9)), D(-1) / D(120)),
    pscale(pmul(r1_5, pmul(r3, r8)), D(-1) / D(120)),
    pscale(pmul(r1_5, pmul(r4, r7)), D(-1) / D(120)),
    pscale(pmul(r1_5, pmul(r5, r6)), D(-1) / D(120)),
    pscale(pmul(r1_4, pmul(r2_2, r8)), D(-1) / D(48)),
    pscale(pmul(r1_4, pmul(r2, pmul(r3, r7))), D(-1) / D(24)),
    pscale(pmul(r1_4, pmul(r2, pmul(r4, r6))), D(-1) / D(24)),
    pscale(pmul(r1_4, pmul(r2, r5_2)), D(-1) / D(48)),
    pscale(pmul(r1_4, pmul(r3_2, r6)), D(-1) / D(48)),
    pscale(pmul(r1_4, pmul(r3, pmul(r4, r5))), D(-1) / D(24)),
    pscale(pmul(r1_4, r4_3), D(-1) / D(144)),
    pscale(pmul(r1_3, pmul(r2_3, r7)), D(-1) / D(36)),
    pscale(pmul(r1_3, pmul(r2_2, pmul(r3, r6))), D(-1) / D(12)),
    pscale(pmul(r1_3, pmul(r2_2, pmul(r4, r5))), D(-1) / D(12)),
    pscale(pmul(r1_3, pmul(r2, pmul(r3_2, r5))), D(-1) / D(12)),
    pscale(pmul(r1_3, pmul(r2, pmul(r3, r4_2))), D(-1) / D(12)),
    pscale(pmul(r1_3, pmul(r3_3, r4)), D(-1) / D(36)),
    pscale(pmul(r1_2, pmul(r2_4, r6)), D(-1) / D(48)),
    pscale(pmul(r1_2, pmul(r2_3, pmul(r3, r5))), D(-1) / D(12)),
    pscale(pmul(r1_2, pmul(r2_3, r4_2)), D(-1) / D(24)),
    pscale(pmul(r1_2, pmul(r2_2, pmul(r3_2, r4))), D(-1) / D(8)),
    pscale(pmul(r1_2, pmul(r2, r3_4)), D(-1) / D(48)),
    pscale(pmul(r1, pmul(r2_5, r5)), D(-1) / D(120)),
    pscale(pmul(r1, pmul(r2_4, pmul(r3, r4))), D(-1) / D(24)),
    pscale(pmul(r1, pmul(r2_3, r3_3)), D(-1) / D(36)),
    pscale(pmul(r2_6, r4), D(-1) / D(720)),
    pscale(pmul(r2_5, r3_2), D(-1) / D(240)),
    pscale(pmul(r1_8, r8), D(1) / D(40320)),
    pscale(pmul(r1_7, pmul(r2, r7)), D(1) / D(5040)),
    pscale(pmul(r1_7, pmul(r3, r6)), D(1) / D(5040)),
    pscale(pmul(r1_7, pmul(r4, r5)), D(1) / D(5040)),
    pscale(pmul(r1_6, pmul(r2_2, r6)), D(1) / D(1440)),
    pscale(pmul(r1_6, pmul(r2, pmul(r3, r5))), D(1) / D(720)),
    pscale(pmul(r1_6, pmul(r2, r4_2)), D(1) / D(1440)),
    pscale(pmul(r1_6, pmul(r3_2, r4)), D(1) / D(1440)),
    pscale(pmul(r1_5, pmul(r2_3, r5)), D(1) / D(720)),
    pscale(pmul(r1_5, pmul(r2_2, pmul(r3, r4))), D(1) / D(240)),
    pscale(pmul(r1_5, pmul(r2, r3_3)), D(1) / D(720)),
    pscale(pmul(r1_4, pmul(r2_4, r4)), D(1) / D(576)),
    pscale(pmul(r1_4, pmul(r2_3, r3_2)), D(1) / D(288)),
    pscale(pmul(r1_3, pmul(r2_5, r3)), D(1) / D(720)),
    pscale(pmul(r1_2, r2_7), D(1) / D(10080)),
    pscale(pmul(r1_10, r6), D(-1) / D(3628800)),
    pscale(pmul(r1_9, pmul(r2, r5)), D(-1) / D(362880)),
    pscale(pmul(r1_9, pmul(r3, r4)), D(-1) / D(362880)),
    pscale(pmul(r1_8, pmul(r2_2, r4)), D(-1) / D(80640)),
    pscale(pmul(r1_8, pmul(r2, r3_2)), D(-1) / D(80640)),
    pscale(pmul(r1_7, pmul(r2_3, r3)), D(-1) / D(30240)),
    pscale(pmul(r1_6, r2_5), D(-1) / D(86400)),
    pscale(pmul(r1_12, r4), D(1) / D(479001600)),
    pscale(pmul(r1_11, pmul(r2, r3)), D(1) / D(39916800)),
    pscale(pmul(r1_10, r2_3), D(1) / D(21772800)),
    pscale(pmul(r1_14, r2), D(-1) / D(87178291200)),
)
Y_poly = padd(pscale(cos16, SQ2 * half),
              pscale(padd(pmul(const(sinA), b16), pmul(a1, b15),
                          pmul(a2, b14), pmul(a3, b13), pmul(a4, b12),
                          pmul(a5, b11), pmul(a6, b10), pmul(a7, b9),
                          pmul(a8, b8), pmul(a9, b7), pmul(a10, b6),
                          pmul(a11, b5), pmul(a12, b4), pmul(a13, b3),
                          pmul(a14, b2), pmul(a15, b1), pscale(a16, sinB)), 2))

# ---------- seventeenth order (for e17) ----------
p17 = padd(pmul(pscale(VAR, TAU), pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, VAR)))))))))))))))),   # tau(b^17+2b^16)
          pscale(pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, VAR))))))))))))))), 2 * TAU))
q17 = padd(pmul(pscale(VAR, TAU), pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, VAR)))))))))))))))),   # tau(b^17+b^16/2)
          pscale(pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, VAR))))))))))))))), TAU * half))
r17 = pscale(pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, VAR))))))))))))))), 2 * TAU)        # 2 tau b^16
# additional named power polys (17th order needs only p1^17: 17 is prime,
# the sole uniform partition of 17 is 1x17; all other (v,c) with v*c <= 17
# already exist from orders 2..16)
p1_17 = pmul(p1_16, p1)
q1_17 = pmul(q1_16, q1)
r1_17 = pmul(r1_16, r1)
# a17/b17/cos17 machine-generated from the composition table
# (multiset coefficient = perms/m! = 1/prod(cnt!); [sin X]_17 =
# sum_{m odd} (-1)^((m-1)/2)[X^m]_17/m!, [cos X]_17 likewise m even):
a17 = padd(
    pscale(p17, cosA),   # [sin X]_17 m=1
    pscale(pmul(p1, p16), sinA * D(-1)),
    pscale(pmul(p2, p15), sinA * D(-1)),
    pscale(pmul(p3, p14), sinA * D(-1)),
    pscale(pmul(p4, p13), sinA * D(-1)),
    pscale(pmul(p5, p12), sinA * D(-1)),
    pscale(pmul(p6, p11), sinA * D(-1)),
    pscale(pmul(p7, p10), sinA * D(-1)),
    pscale(pmul(p8, p9), sinA * D(-1)),
    pscale(pmul(p1_3, p14), sinA * D(1) / D(6)),
    pscale(pmul(p1_2, pmul(p2, p13)), sinA * D(1) / D(2)),
    pscale(pmul(p1_2, pmul(p3, p12)), sinA * D(1) / D(2)),
    pscale(pmul(p1_2, pmul(p4, p11)), sinA * D(1) / D(2)),
    pscale(pmul(p1_2, pmul(p5, p10)), sinA * D(1) / D(2)),
    pscale(pmul(p1_2, pmul(p6, p9)), sinA * D(1) / D(2)),
    pscale(pmul(p1_2, pmul(p7, p8)), sinA * D(1) / D(2)),
    pscale(pmul(p1, pmul(p2_2, p12)), sinA * D(1) / D(2)),
    pscale(pmul(p1, pmul(p2, pmul(p3, p11))), sinA * D(1)),
    pscale(pmul(p1, pmul(p2, pmul(p4, p10))), sinA * D(1)),
    pscale(pmul(p1, pmul(p2, pmul(p5, p9))), sinA * D(1)),
    pscale(pmul(p1, pmul(p2, pmul(p6, p8))), sinA * D(1)),
    pscale(pmul(p1, pmul(p2, p7_2)), sinA * D(1) / D(2)),
    pscale(pmul(p1, pmul(p3_2, p10)), sinA * D(1) / D(2)),
    pscale(pmul(p1, pmul(p3, pmul(p4, p9))), sinA * D(1)),
    pscale(pmul(p1, pmul(p3, pmul(p5, p8))), sinA * D(1)),
    pscale(pmul(p1, pmul(p3, pmul(p6, p7))), sinA * D(1)),
    pscale(pmul(p1, pmul(p4_2, p8)), sinA * D(1) / D(2)),
    pscale(pmul(p1, pmul(p4, pmul(p5, p7))), sinA * D(1)),
    pscale(pmul(p1, pmul(p4, p6_2)), sinA * D(1) / D(2)),
    pscale(pmul(p1, pmul(p5_2, p6)), sinA * D(1) / D(2)),
    pscale(pmul(p2_3, p11), sinA * D(1) / D(6)),
    pscale(pmul(p2_2, pmul(p3, p10)), sinA * D(1) / D(2)),
    pscale(pmul(p2_2, pmul(p4, p9)), sinA * D(1) / D(2)),
    pscale(pmul(p2_2, pmul(p5, p8)), sinA * D(1) / D(2)),
    pscale(pmul(p2_2, pmul(p6, p7)), sinA * D(1) / D(2)),
    pscale(pmul(p2, pmul(p3_2, p9)), sinA * D(1) / D(2)),
    pscale(pmul(p2, pmul(p3, pmul(p4, p8))), sinA * D(1)),
    pscale(pmul(p2, pmul(p3, pmul(p5, p7))), sinA * D(1)),
    pscale(pmul(p2, pmul(p3, p6_2)), sinA * D(1) / D(2)),
    pscale(pmul(p2, pmul(p4_2, p7)), sinA * D(1) / D(2)),
    pscale(pmul(p2, pmul(p4, pmul(p5, p6))), sinA * D(1)),
    pscale(pmul(p2, p5_3), sinA * D(1) / D(6)),
    pscale(pmul(p3_3, p8), sinA * D(1) / D(6)),
    pscale(pmul(p3_2, pmul(p4, p7)), sinA * D(1) / D(2)),
    pscale(pmul(p3_2, pmul(p5, p6)), sinA * D(1) / D(2)),
    pscale(pmul(p3, pmul(p4_2, p6)), sinA * D(1) / D(2)),
    pscale(pmul(p3, pmul(p4, p5_2)), sinA * D(1) / D(2)),
    pscale(pmul(p4_3, p5), sinA * D(1) / D(6)),
    pscale(pmul(p1_5, p12), sinA * D(-1) / D(120)),
    pscale(pmul(p1_4, pmul(p2, p11)), sinA * D(-1) / D(24)),
    pscale(pmul(p1_4, pmul(p3, p10)), sinA * D(-1) / D(24)),
    pscale(pmul(p1_4, pmul(p4, p9)), sinA * D(-1) / D(24)),
    pscale(pmul(p1_4, pmul(p5, p8)), sinA * D(-1) / D(24)),
    pscale(pmul(p1_4, pmul(p6, p7)), sinA * D(-1) / D(24)),
    pscale(pmul(p1_3, pmul(p2_2, p10)), sinA * D(-1) / D(12)),
    pscale(pmul(p1_3, pmul(p2, pmul(p3, p9))), sinA * D(-1) / D(6)),
    pscale(pmul(p1_3, pmul(p2, pmul(p4, p8))), sinA * D(-1) / D(6)),
    pscale(pmul(p1_3, pmul(p2, pmul(p5, p7))), sinA * D(-1) / D(6)),
    pscale(pmul(p1_3, pmul(p2, p6_2)), sinA * D(-1) / D(12)),
    pscale(pmul(p1_3, pmul(p3_2, p8)), sinA * D(-1) / D(12)),
    pscale(pmul(p1_3, pmul(p3, pmul(p4, p7))), sinA * D(-1) / D(6)),
    pscale(pmul(p1_3, pmul(p3, pmul(p5, p6))), sinA * D(-1) / D(6)),
    pscale(pmul(p1_3, pmul(p4_2, p6)), sinA * D(-1) / D(12)),
    pscale(pmul(p1_3, pmul(p4, p5_2)), sinA * D(-1) / D(12)),
    pscale(pmul(p1_2, pmul(p2_3, p9)), sinA * D(-1) / D(12)),
    pscale(pmul(p1_2, pmul(p2_2, pmul(p3, p8))), sinA * D(-1) / D(4)),
    pscale(pmul(p1_2, pmul(p2_2, pmul(p4, p7))), sinA * D(-1) / D(4)),
    pscale(pmul(p1_2, pmul(p2_2, pmul(p5, p6))), sinA * D(-1) / D(4)),
    pscale(pmul(p1_2, pmul(p2, pmul(p3_2, p7))), sinA * D(-1) / D(4)),
    pscale(pmul(p1_2, pmul(p2, pmul(p3, pmul(p4, p6)))), sinA * D(-1) / D(2)),
    pscale(pmul(p1_2, pmul(p2, pmul(p3, p5_2))), sinA * D(-1) / D(4)),
    pscale(pmul(p1_2, pmul(p2, pmul(p4_2, p5))), sinA * D(-1) / D(4)),
    pscale(pmul(p1_2, pmul(p3_3, p6)), sinA * D(-1) / D(12)),
    pscale(pmul(p1_2, pmul(p3_2, pmul(p4, p5))), sinA * D(-1) / D(4)),
    pscale(pmul(p1_2, pmul(p3, p4_3)), sinA * D(-1) / D(12)),
    pscale(pmul(p1, pmul(p2_4, p8)), sinA * D(-1) / D(24)),
    pscale(pmul(p1, pmul(p2_3, pmul(p3, p7))), sinA * D(-1) / D(6)),
    pscale(pmul(p1, pmul(p2_3, pmul(p4, p6))), sinA * D(-1) / D(6)),
    pscale(pmul(p1, pmul(p2_3, p5_2)), sinA * D(-1) / D(12)),
    pscale(pmul(p1, pmul(p2_2, pmul(p3_2, p6))), sinA * D(-1) / D(4)),
    pscale(pmul(p1, pmul(p2_2, pmul(p3, pmul(p4, p5)))), sinA * D(-1) / D(2)),
    pscale(pmul(p1, pmul(p2_2, p4_3)), sinA * D(-1) / D(12)),
    pscale(pmul(p1, pmul(p2, pmul(p3_3, p5))), sinA * D(-1) / D(6)),
    pscale(pmul(p1, pmul(p2, pmul(p3_2, p4_2))), sinA * D(-1) / D(4)),
    pscale(pmul(p1, pmul(p3_4, p4)), sinA * D(-1) / D(24)),
    pscale(pmul(p2_5, p7), sinA * D(-1) / D(120)),
    pscale(pmul(p2_4, pmul(p3, p6)), sinA * D(-1) / D(24)),
    pscale(pmul(p2_4, pmul(p4, p5)), sinA * D(-1) / D(24)),
    pscale(pmul(p2_3, pmul(p3_2, p5)), sinA * D(-1) / D(12)),
    pscale(pmul(p2_3, pmul(p3, p4_2)), sinA * D(-1) / D(12)),
    pscale(pmul(p2_2, pmul(p3_3, p4)), sinA * D(-1) / D(12)),
    pscale(pmul(p2, p3_5), sinA * D(-1) / D(120)),
    pscale(pmul(p1_7, p10), sinA * D(1) / D(5040)),
    pscale(pmul(p1_6, pmul(p2, p9)), sinA * D(1) / D(720)),
    pscale(pmul(p1_6, pmul(p3, p8)), sinA * D(1) / D(720)),
    pscale(pmul(p1_6, pmul(p4, p7)), sinA * D(1) / D(720)),
    pscale(pmul(p1_6, pmul(p5, p6)), sinA * D(1) / D(720)),
    pscale(pmul(p1_5, pmul(p2_2, p8)), sinA * D(1) / D(240)),
    pscale(pmul(p1_5, pmul(p2, pmul(p3, p7))), sinA * D(1) / D(120)),
    pscale(pmul(p1_5, pmul(p2, pmul(p4, p6))), sinA * D(1) / D(120)),
    pscale(pmul(p1_5, pmul(p2, p5_2)), sinA * D(1) / D(240)),
    pscale(pmul(p1_5, pmul(p3_2, p6)), sinA * D(1) / D(240)),
    pscale(pmul(p1_5, pmul(p3, pmul(p4, p5))), sinA * D(1) / D(120)),
    pscale(pmul(p1_5, p4_3), sinA * D(1) / D(720)),
    pscale(pmul(p1_4, pmul(p2_3, p7)), sinA * D(1) / D(144)),
    pscale(pmul(p1_4, pmul(p2_2, pmul(p3, p6))), sinA * D(1) / D(48)),
    pscale(pmul(p1_4, pmul(p2_2, pmul(p4, p5))), sinA * D(1) / D(48)),
    pscale(pmul(p1_4, pmul(p2, pmul(p3_2, p5))), sinA * D(1) / D(48)),
    pscale(pmul(p1_4, pmul(p2, pmul(p3, p4_2))), sinA * D(1) / D(48)),
    pscale(pmul(p1_4, pmul(p3_3, p4)), sinA * D(1) / D(144)),
    pscale(pmul(p1_3, pmul(p2_4, p6)), sinA * D(1) / D(144)),
    pscale(pmul(p1_3, pmul(p2_3, pmul(p3, p5))), sinA * D(1) / D(36)),
    pscale(pmul(p1_3, pmul(p2_3, p4_2)), sinA * D(1) / D(72)),
    pscale(pmul(p1_3, pmul(p2_2, pmul(p3_2, p4))), sinA * D(1) / D(24)),
    pscale(pmul(p1_3, pmul(p2, p3_4)), sinA * D(1) / D(144)),
    pscale(pmul(p1_2, pmul(p2_5, p5)), sinA * D(1) / D(240)),
    pscale(pmul(p1_2, pmul(p2_4, pmul(p3, p4))), sinA * D(1) / D(48)),
    pscale(pmul(p1_2, pmul(p2_3, p3_3)), sinA * D(1) / D(72)),
    pscale(pmul(p1, pmul(p2_6, p4)), sinA * D(1) / D(720)),
    pscale(pmul(p1, pmul(p2_5, p3_2)), sinA * D(1) / D(240)),
    pscale(pmul(p2_7, p3), sinA * D(1) / D(5040)),
    pscale(pmul(p1_9, p8), sinA * D(-1) / D(362880)),
    pscale(pmul(p1_8, pmul(p2, p7)), sinA * D(-1) / D(40320)),
    pscale(pmul(p1_8, pmul(p3, p6)), sinA * D(-1) / D(40320)),
    pscale(pmul(p1_8, pmul(p4, p5)), sinA * D(-1) / D(40320)),
    pscale(pmul(p1_7, pmul(p2_2, p6)), sinA * D(-1) / D(10080)),
    pscale(pmul(p1_7, pmul(p2, pmul(p3, p5))), sinA * D(-1) / D(5040)),
    pscale(pmul(p1_7, pmul(p2, p4_2)), sinA * D(-1) / D(10080)),
    pscale(pmul(p1_7, pmul(p3_2, p4)), sinA * D(-1) / D(10080)),
    pscale(pmul(p1_6, pmul(p2_3, p5)), sinA * D(-1) / D(4320)),
    pscale(pmul(p1_6, pmul(p2_2, pmul(p3, p4))), sinA * D(-1) / D(1440)),
    pscale(pmul(p1_6, pmul(p2, p3_3)), sinA * D(-1) / D(4320)),
    pscale(pmul(p1_5, pmul(p2_4, p4)), sinA * D(-1) / D(2880)),
    pscale(pmul(p1_5, pmul(p2_3, p3_2)), sinA * D(-1) / D(1440)),
    pscale(pmul(p1_4, pmul(p2_5, p3)), sinA * D(-1) / D(2880)),
    pscale(pmul(p1_3, p2_7), sinA * D(-1) / D(30240)),
    pscale(pmul(p1_11, p6), sinA * D(1) / D(39916800)),
    pscale(pmul(p1_10, pmul(p2, p5)), sinA * D(1) / D(3628800)),
    pscale(pmul(p1_10, pmul(p3, p4)), sinA * D(1) / D(3628800)),
    pscale(pmul(p1_9, pmul(p2_2, p4)), sinA * D(1) / D(725760)),
    pscale(pmul(p1_9, pmul(p2, p3_2)), sinA * D(1) / D(725760)),
    pscale(pmul(p1_8, pmul(p2_3, p3)), sinA * D(1) / D(241920)),
    pscale(pmul(p1_7, p2_5), sinA * D(1) / D(604800)),
    pscale(pmul(p1_13, p4), sinA * D(-1) / D(6227020800)),
    pscale(pmul(p1_12, pmul(p2, p3)), sinA * D(-1) / D(479001600)),
    pscale(pmul(p1_11, p2_3), sinA * D(-1) / D(239500800)),
    pscale(pmul(p1_15, p2), sinA * D(1) / D(1307674368000)),
    pscale(pmul(p1_2, p15), cosA * D(-1) / D(2)),
    pscale(pmul(p1, pmul(p2, p14)), cosA * D(-1)),
    pscale(pmul(p1, pmul(p3, p13)), cosA * D(-1)),
    pscale(pmul(p1, pmul(p4, p12)), cosA * D(-1)),
    pscale(pmul(p1, pmul(p5, p11)), cosA * D(-1)),
    pscale(pmul(p1, pmul(p6, p10)), cosA * D(-1)),
    pscale(pmul(p1, pmul(p7, p9)), cosA * D(-1)),
    pscale(pmul(p1, p8_2), cosA * D(-1) / D(2)),
    pscale(pmul(p2_2, p13), cosA * D(-1) / D(2)),
    pscale(pmul(p2, pmul(p3, p12)), cosA * D(-1)),
    pscale(pmul(p2, pmul(p4, p11)), cosA * D(-1)),
    pscale(pmul(p2, pmul(p5, p10)), cosA * D(-1)),
    pscale(pmul(p2, pmul(p6, p9)), cosA * D(-1)),
    pscale(pmul(p2, pmul(p7, p8)), cosA * D(-1)),
    pscale(pmul(p3_2, p11), cosA * D(-1) / D(2)),
    pscale(pmul(p3, pmul(p4, p10)), cosA * D(-1)),
    pscale(pmul(p3, pmul(p5, p9)), cosA * D(-1)),
    pscale(pmul(p3, pmul(p6, p8)), cosA * D(-1)),
    pscale(pmul(p3, p7_2), cosA * D(-1) / D(2)),
    pscale(pmul(p4_2, p9), cosA * D(-1) / D(2)),
    pscale(pmul(p4, pmul(p5, p8)), cosA * D(-1)),
    pscale(pmul(p4, pmul(p6, p7)), cosA * D(-1)),
    pscale(pmul(p5_2, p7), cosA * D(-1) / D(2)),
    pscale(pmul(p5, p6_2), cosA * D(-1) / D(2)),
    pscale(pmul(p1_4, p13), cosA * D(1) / D(24)),
    pscale(pmul(p1_3, pmul(p2, p12)), cosA * D(1) / D(6)),
    pscale(pmul(p1_3, pmul(p3, p11)), cosA * D(1) / D(6)),
    pscale(pmul(p1_3, pmul(p4, p10)), cosA * D(1) / D(6)),
    pscale(pmul(p1_3, pmul(p5, p9)), cosA * D(1) / D(6)),
    pscale(pmul(p1_3, pmul(p6, p8)), cosA * D(1) / D(6)),
    pscale(pmul(p1_3, p7_2), cosA * D(1) / D(12)),
    pscale(pmul(p1_2, pmul(p2_2, p11)), cosA * D(1) / D(4)),
    pscale(pmul(p1_2, pmul(p2, pmul(p3, p10))), cosA * D(1) / D(2)),
    pscale(pmul(p1_2, pmul(p2, pmul(p4, p9))), cosA * D(1) / D(2)),
    pscale(pmul(p1_2, pmul(p2, pmul(p5, p8))), cosA * D(1) / D(2)),
    pscale(pmul(p1_2, pmul(p2, pmul(p6, p7))), cosA * D(1) / D(2)),
    pscale(pmul(p1_2, pmul(p3_2, p9)), cosA * D(1) / D(4)),
    pscale(pmul(p1_2, pmul(p3, pmul(p4, p8))), cosA * D(1) / D(2)),
    pscale(pmul(p1_2, pmul(p3, pmul(p5, p7))), cosA * D(1) / D(2)),
    pscale(pmul(p1_2, pmul(p3, p6_2)), cosA * D(1) / D(4)),
    pscale(pmul(p1_2, pmul(p4_2, p7)), cosA * D(1) / D(4)),
    pscale(pmul(p1_2, pmul(p4, pmul(p5, p6))), cosA * D(1) / D(2)),
    pscale(pmul(p1_2, p5_3), cosA * D(1) / D(12)),
    pscale(pmul(p1, pmul(p2_3, p10)), cosA * D(1) / D(6)),
    pscale(pmul(p1, pmul(p2_2, pmul(p3, p9))), cosA * D(1) / D(2)),
    pscale(pmul(p1, pmul(p2_2, pmul(p4, p8))), cosA * D(1) / D(2)),
    pscale(pmul(p1, pmul(p2_2, pmul(p5, p7))), cosA * D(1) / D(2)),
    pscale(pmul(p1, pmul(p2_2, p6_2)), cosA * D(1) / D(4)),
    pscale(pmul(p1, pmul(p2, pmul(p3_2, p8))), cosA * D(1) / D(2)),
    pscale(pmul(p1, pmul(p2, pmul(p3, pmul(p4, p7)))), cosA * D(1)),
    pscale(pmul(p1, pmul(p2, pmul(p3, pmul(p5, p6)))), cosA * D(1)),
    pscale(pmul(p1, pmul(p2, pmul(p4_2, p6))), cosA * D(1) / D(2)),
    pscale(pmul(p1, pmul(p2, pmul(p4, p5_2))), cosA * D(1) / D(2)),
    pscale(pmul(p1, pmul(p3_3, p7)), cosA * D(1) / D(6)),
    pscale(pmul(p1, pmul(p3_2, pmul(p4, p6))), cosA * D(1) / D(2)),
    pscale(pmul(p1, pmul(p3_2, p5_2)), cosA * D(1) / D(4)),
    pscale(pmul(p1, pmul(p3, pmul(p4_2, p5))), cosA * D(1) / D(2)),
    pscale(pmul(p1, p4_4), cosA * D(1) / D(24)),
    pscale(pmul(p2_4, p9), cosA * D(1) / D(24)),
    pscale(pmul(p2_3, pmul(p3, p8)), cosA * D(1) / D(6)),
    pscale(pmul(p2_3, pmul(p4, p7)), cosA * D(1) / D(6)),
    pscale(pmul(p2_3, pmul(p5, p6)), cosA * D(1) / D(6)),
    pscale(pmul(p2_2, pmul(p3_2, p7)), cosA * D(1) / D(4)),
    pscale(pmul(p2_2, pmul(p3, pmul(p4, p6))), cosA * D(1) / D(2)),
    pscale(pmul(p2_2, pmul(p3, p5_2)), cosA * D(1) / D(4)),
    pscale(pmul(p2_2, pmul(p4_2, p5)), cosA * D(1) / D(4)),
    pscale(pmul(p2, pmul(p3_3, p6)), cosA * D(1) / D(6)),
    pscale(pmul(p2, pmul(p3_2, pmul(p4, p5))), cosA * D(1) / D(2)),
    pscale(pmul(p2, pmul(p3, p4_3)), cosA * D(1) / D(6)),
    pscale(pmul(p3_4, p5), cosA * D(1) / D(24)),
    pscale(pmul(p3_3, p4_2), cosA * D(1) / D(12)),
    pscale(pmul(p1_6, p11), cosA * D(-1) / D(720)),
    pscale(pmul(p1_5, pmul(p2, p10)), cosA * D(-1) / D(120)),
    pscale(pmul(p1_5, pmul(p3, p9)), cosA * D(-1) / D(120)),
    pscale(pmul(p1_5, pmul(p4, p8)), cosA * D(-1) / D(120)),
    pscale(pmul(p1_5, pmul(p5, p7)), cosA * D(-1) / D(120)),
    pscale(pmul(p1_5, p6_2), cosA * D(-1) / D(240)),
    pscale(pmul(p1_4, pmul(p2_2, p9)), cosA * D(-1) / D(48)),
    pscale(pmul(p1_4, pmul(p2, pmul(p3, p8))), cosA * D(-1) / D(24)),
    pscale(pmul(p1_4, pmul(p2, pmul(p4, p7))), cosA * D(-1) / D(24)),
    pscale(pmul(p1_4, pmul(p2, pmul(p5, p6))), cosA * D(-1) / D(24)),
    pscale(pmul(p1_4, pmul(p3_2, p7)), cosA * D(-1) / D(48)),
    pscale(pmul(p1_4, pmul(p3, pmul(p4, p6))), cosA * D(-1) / D(24)),
    pscale(pmul(p1_4, pmul(p3, p5_2)), cosA * D(-1) / D(48)),
    pscale(pmul(p1_4, pmul(p4_2, p5)), cosA * D(-1) / D(48)),
    pscale(pmul(p1_3, pmul(p2_3, p8)), cosA * D(-1) / D(36)),
    pscale(pmul(p1_3, pmul(p2_2, pmul(p3, p7))), cosA * D(-1) / D(12)),
    pscale(pmul(p1_3, pmul(p2_2, pmul(p4, p6))), cosA * D(-1) / D(12)),
    pscale(pmul(p1_3, pmul(p2_2, p5_2)), cosA * D(-1) / D(24)),
    pscale(pmul(p1_3, pmul(p2, pmul(p3_2, p6))), cosA * D(-1) / D(12)),
    pscale(pmul(p1_3, pmul(p2, pmul(p3, pmul(p4, p5)))), cosA * D(-1) / D(6)),
    pscale(pmul(p1_3, pmul(p2, p4_3)), cosA * D(-1) / D(36)),
    pscale(pmul(p1_3, pmul(p3_3, p5)), cosA * D(-1) / D(36)),
    pscale(pmul(p1_3, pmul(p3_2, p4_2)), cosA * D(-1) / D(24)),
    pscale(pmul(p1_2, pmul(p2_4, p7)), cosA * D(-1) / D(48)),
    pscale(pmul(p1_2, pmul(p2_3, pmul(p3, p6))), cosA * D(-1) / D(12)),
    pscale(pmul(p1_2, pmul(p2_3, pmul(p4, p5))), cosA * D(-1) / D(12)),
    pscale(pmul(p1_2, pmul(p2_2, pmul(p3_2, p5))), cosA * D(-1) / D(8)),
    pscale(pmul(p1_2, pmul(p2_2, pmul(p3, p4_2))), cosA * D(-1) / D(8)),
    pscale(pmul(p1_2, pmul(p2, pmul(p3_3, p4))), cosA * D(-1) / D(12)),
    pscale(pmul(p1_2, p3_5), cosA * D(-1) / D(240)),
    pscale(pmul(p1, pmul(p2_5, p6)), cosA * D(-1) / D(120)),
    pscale(pmul(p1, pmul(p2_4, pmul(p3, p5))), cosA * D(-1) / D(24)),
    pscale(pmul(p1, pmul(p2_4, p4_2)), cosA * D(-1) / D(48)),
    pscale(pmul(p1, pmul(p2_3, pmul(p3_2, p4))), cosA * D(-1) / D(12)),
    pscale(pmul(p1, pmul(p2_2, p3_4)), cosA * D(-1) / D(48)),
    pscale(pmul(p2_6, p5), cosA * D(-1) / D(720)),
    pscale(pmul(p2_5, pmul(p3, p4)), cosA * D(-1) / D(120)),
    pscale(pmul(p2_4, p3_3), cosA * D(-1) / D(144)),
    pscale(pmul(p1_8, p9), cosA * D(1) / D(40320)),
    pscale(pmul(p1_7, pmul(p2, p8)), cosA * D(1) / D(5040)),
    pscale(pmul(p1_7, pmul(p3, p7)), cosA * D(1) / D(5040)),
    pscale(pmul(p1_7, pmul(p4, p6)), cosA * D(1) / D(5040)),
    pscale(pmul(p1_7, p5_2), cosA * D(1) / D(10080)),
    pscale(pmul(p1_6, pmul(p2_2, p7)), cosA * D(1) / D(1440)),
    pscale(pmul(p1_6, pmul(p2, pmul(p3, p6))), cosA * D(1) / D(720)),
    pscale(pmul(p1_6, pmul(p2, pmul(p4, p5))), cosA * D(1) / D(720)),
    pscale(pmul(p1_6, pmul(p3_2, p5)), cosA * D(1) / D(1440)),
    pscale(pmul(p1_6, pmul(p3, p4_2)), cosA * D(1) / D(1440)),
    pscale(pmul(p1_5, pmul(p2_3, p6)), cosA * D(1) / D(720)),
    pscale(pmul(p1_5, pmul(p2_2, pmul(p3, p5))), cosA * D(1) / D(240)),
    pscale(pmul(p1_5, pmul(p2_2, p4_2)), cosA * D(1) / D(480)),
    pscale(pmul(p1_5, pmul(p2, pmul(p3_2, p4))), cosA * D(1) / D(240)),
    pscale(pmul(p1_5, p3_4), cosA * D(1) / D(2880)),
    pscale(pmul(p1_4, pmul(p2_4, p5)), cosA * D(1) / D(576)),
    pscale(pmul(p1_4, pmul(p2_3, pmul(p3, p4))), cosA * D(1) / D(144)),
    pscale(pmul(p1_4, pmul(p2_2, p3_3)), cosA * D(1) / D(288)),
    pscale(pmul(p1_3, pmul(p2_5, p4)), cosA * D(1) / D(720)),
    pscale(pmul(p1_3, pmul(p2_4, p3_2)), cosA * D(1) / D(288)),
    pscale(pmul(p1_2, pmul(p2_6, p3)), cosA * D(1) / D(1440)),
    pscale(pmul(p1, p2_8), cosA * D(1) / D(40320)),
    pscale(pmul(p1_10, p7), cosA * D(-1) / D(3628800)),
    pscale(pmul(p1_9, pmul(p2, p6)), cosA * D(-1) / D(362880)),
    pscale(pmul(p1_9, pmul(p3, p5)), cosA * D(-1) / D(362880)),
    pscale(pmul(p1_9, p4_2), cosA * D(-1) / D(725760)),
    pscale(pmul(p1_8, pmul(p2_2, p5)), cosA * D(-1) / D(80640)),
    pscale(pmul(p1_8, pmul(p2, pmul(p3, p4))), cosA * D(-1) / D(40320)),
    pscale(pmul(p1_8, p3_3), cosA * D(-1) / D(241920)),
    pscale(pmul(p1_7, pmul(p2_3, p4)), cosA * D(-1) / D(30240)),
    pscale(pmul(p1_7, pmul(p2_2, p3_2)), cosA * D(-1) / D(20160)),
    pscale(pmul(p1_6, pmul(p2_4, p3)), cosA * D(-1) / D(17280)),
    pscale(pmul(p1_5, p2_6), cosA * D(-1) / D(86400)),
    pscale(pmul(p1_12, p5), cosA * D(1) / D(479001600)),
    pscale(pmul(p1_11, pmul(p2, p4)), cosA * D(1) / D(39916800)),
    pscale(pmul(p1_11, p3_2), cosA * D(1) / D(79833600)),
    pscale(pmul(p1_10, pmul(p2_2, p3)), cosA * D(1) / D(7257600)),
    pscale(pmul(p1_9, p2_4), cosA * D(1) / D(8709120)),
    pscale(pmul(p1_14, p3), cosA * D(-1) / D(87178291200)),
    pscale(pmul(p1_13, p2_2), cosA * D(-1) / D(12454041600)),
    pscale(p1_17, cosA * D(1) / D(355687428096000)),
)
b17 = padd(
    pscale(q17, cosB),   # [sin X]_17 m=1
    pscale(pmul(q1, q16), sinB * D(-1)),
    pscale(pmul(q2, q15), sinB * D(-1)),
    pscale(pmul(q3, q14), sinB * D(-1)),
    pscale(pmul(q4, q13), sinB * D(-1)),
    pscale(pmul(q5, q12), sinB * D(-1)),
    pscale(pmul(q6, q11), sinB * D(-1)),
    pscale(pmul(q7, q10), sinB * D(-1)),
    pscale(pmul(q8, q9), sinB * D(-1)),
    pscale(pmul(q1_3, q14), sinB * D(1) / D(6)),
    pscale(pmul(q1_2, pmul(q2, q13)), sinB * D(1) / D(2)),
    pscale(pmul(q1_2, pmul(q3, q12)), sinB * D(1) / D(2)),
    pscale(pmul(q1_2, pmul(q4, q11)), sinB * D(1) / D(2)),
    pscale(pmul(q1_2, pmul(q5, q10)), sinB * D(1) / D(2)),
    pscale(pmul(q1_2, pmul(q6, q9)), sinB * D(1) / D(2)),
    pscale(pmul(q1_2, pmul(q7, q8)), sinB * D(1) / D(2)),
    pscale(pmul(q1, pmul(q2_2, q12)), sinB * D(1) / D(2)),
    pscale(pmul(q1, pmul(q2, pmul(q3, q11))), sinB * D(1)),
    pscale(pmul(q1, pmul(q2, pmul(q4, q10))), sinB * D(1)),
    pscale(pmul(q1, pmul(q2, pmul(q5, q9))), sinB * D(1)),
    pscale(pmul(q1, pmul(q2, pmul(q6, q8))), sinB * D(1)),
    pscale(pmul(q1, pmul(q2, q7_2)), sinB * D(1) / D(2)),
    pscale(pmul(q1, pmul(q3_2, q10)), sinB * D(1) / D(2)),
    pscale(pmul(q1, pmul(q3, pmul(q4, q9))), sinB * D(1)),
    pscale(pmul(q1, pmul(q3, pmul(q5, q8))), sinB * D(1)),
    pscale(pmul(q1, pmul(q3, pmul(q6, q7))), sinB * D(1)),
    pscale(pmul(q1, pmul(q4_2, q8)), sinB * D(1) / D(2)),
    pscale(pmul(q1, pmul(q4, pmul(q5, q7))), sinB * D(1)),
    pscale(pmul(q1, pmul(q4, q6_2)), sinB * D(1) / D(2)),
    pscale(pmul(q1, pmul(q5_2, q6)), sinB * D(1) / D(2)),
    pscale(pmul(q2_3, q11), sinB * D(1) / D(6)),
    pscale(pmul(q2_2, pmul(q3, q10)), sinB * D(1) / D(2)),
    pscale(pmul(q2_2, pmul(q4, q9)), sinB * D(1) / D(2)),
    pscale(pmul(q2_2, pmul(q5, q8)), sinB * D(1) / D(2)),
    pscale(pmul(q2_2, pmul(q6, q7)), sinB * D(1) / D(2)),
    pscale(pmul(q2, pmul(q3_2, q9)), sinB * D(1) / D(2)),
    pscale(pmul(q2, pmul(q3, pmul(q4, q8))), sinB * D(1)),
    pscale(pmul(q2, pmul(q3, pmul(q5, q7))), sinB * D(1)),
    pscale(pmul(q2, pmul(q3, q6_2)), sinB * D(1) / D(2)),
    pscale(pmul(q2, pmul(q4_2, q7)), sinB * D(1) / D(2)),
    pscale(pmul(q2, pmul(q4, pmul(q5, q6))), sinB * D(1)),
    pscale(pmul(q2, q5_3), sinB * D(1) / D(6)),
    pscale(pmul(q3_3, q8), sinB * D(1) / D(6)),
    pscale(pmul(q3_2, pmul(q4, q7)), sinB * D(1) / D(2)),
    pscale(pmul(q3_2, pmul(q5, q6)), sinB * D(1) / D(2)),
    pscale(pmul(q3, pmul(q4_2, q6)), sinB * D(1) / D(2)),
    pscale(pmul(q3, pmul(q4, q5_2)), sinB * D(1) / D(2)),
    pscale(pmul(q4_3, q5), sinB * D(1) / D(6)),
    pscale(pmul(q1_5, q12), sinB * D(-1) / D(120)),
    pscale(pmul(q1_4, pmul(q2, q11)), sinB * D(-1) / D(24)),
    pscale(pmul(q1_4, pmul(q3, q10)), sinB * D(-1) / D(24)),
    pscale(pmul(q1_4, pmul(q4, q9)), sinB * D(-1) / D(24)),
    pscale(pmul(q1_4, pmul(q5, q8)), sinB * D(-1) / D(24)),
    pscale(pmul(q1_4, pmul(q6, q7)), sinB * D(-1) / D(24)),
    pscale(pmul(q1_3, pmul(q2_2, q10)), sinB * D(-1) / D(12)),
    pscale(pmul(q1_3, pmul(q2, pmul(q3, q9))), sinB * D(-1) / D(6)),
    pscale(pmul(q1_3, pmul(q2, pmul(q4, q8))), sinB * D(-1) / D(6)),
    pscale(pmul(q1_3, pmul(q2, pmul(q5, q7))), sinB * D(-1) / D(6)),
    pscale(pmul(q1_3, pmul(q2, q6_2)), sinB * D(-1) / D(12)),
    pscale(pmul(q1_3, pmul(q3_2, q8)), sinB * D(-1) / D(12)),
    pscale(pmul(q1_3, pmul(q3, pmul(q4, q7))), sinB * D(-1) / D(6)),
    pscale(pmul(q1_3, pmul(q3, pmul(q5, q6))), sinB * D(-1) / D(6)),
    pscale(pmul(q1_3, pmul(q4_2, q6)), sinB * D(-1) / D(12)),
    pscale(pmul(q1_3, pmul(q4, q5_2)), sinB * D(-1) / D(12)),
    pscale(pmul(q1_2, pmul(q2_3, q9)), sinB * D(-1) / D(12)),
    pscale(pmul(q1_2, pmul(q2_2, pmul(q3, q8))), sinB * D(-1) / D(4)),
    pscale(pmul(q1_2, pmul(q2_2, pmul(q4, q7))), sinB * D(-1) / D(4)),
    pscale(pmul(q1_2, pmul(q2_2, pmul(q5, q6))), sinB * D(-1) / D(4)),
    pscale(pmul(q1_2, pmul(q2, pmul(q3_2, q7))), sinB * D(-1) / D(4)),
    pscale(pmul(q1_2, pmul(q2, pmul(q3, pmul(q4, q6)))), sinB * D(-1) / D(2)),
    pscale(pmul(q1_2, pmul(q2, pmul(q3, q5_2))), sinB * D(-1) / D(4)),
    pscale(pmul(q1_2, pmul(q2, pmul(q4_2, q5))), sinB * D(-1) / D(4)),
    pscale(pmul(q1_2, pmul(q3_3, q6)), sinB * D(-1) / D(12)),
    pscale(pmul(q1_2, pmul(q3_2, pmul(q4, q5))), sinB * D(-1) / D(4)),
    pscale(pmul(q1_2, pmul(q3, q4_3)), sinB * D(-1) / D(12)),
    pscale(pmul(q1, pmul(q2_4, q8)), sinB * D(-1) / D(24)),
    pscale(pmul(q1, pmul(q2_3, pmul(q3, q7))), sinB * D(-1) / D(6)),
    pscale(pmul(q1, pmul(q2_3, pmul(q4, q6))), sinB * D(-1) / D(6)),
    pscale(pmul(q1, pmul(q2_3, q5_2)), sinB * D(-1) / D(12)),
    pscale(pmul(q1, pmul(q2_2, pmul(q3_2, q6))), sinB * D(-1) / D(4)),
    pscale(pmul(q1, pmul(q2_2, pmul(q3, pmul(q4, q5)))), sinB * D(-1) / D(2)),
    pscale(pmul(q1, pmul(q2_2, q4_3)), sinB * D(-1) / D(12)),
    pscale(pmul(q1, pmul(q2, pmul(q3_3, q5))), sinB * D(-1) / D(6)),
    pscale(pmul(q1, pmul(q2, pmul(q3_2, q4_2))), sinB * D(-1) / D(4)),
    pscale(pmul(q1, pmul(q3_4, q4)), sinB * D(-1) / D(24)),
    pscale(pmul(q2_5, q7), sinB * D(-1) / D(120)),
    pscale(pmul(q2_4, pmul(q3, q6)), sinB * D(-1) / D(24)),
    pscale(pmul(q2_4, pmul(q4, q5)), sinB * D(-1) / D(24)),
    pscale(pmul(q2_3, pmul(q3_2, q5)), sinB * D(-1) / D(12)),
    pscale(pmul(q2_3, pmul(q3, q4_2)), sinB * D(-1) / D(12)),
    pscale(pmul(q2_2, pmul(q3_3, q4)), sinB * D(-1) / D(12)),
    pscale(pmul(q2, q3_5), sinB * D(-1) / D(120)),
    pscale(pmul(q1_7, q10), sinB * D(1) / D(5040)),
    pscale(pmul(q1_6, pmul(q2, q9)), sinB * D(1) / D(720)),
    pscale(pmul(q1_6, pmul(q3, q8)), sinB * D(1) / D(720)),
    pscale(pmul(q1_6, pmul(q4, q7)), sinB * D(1) / D(720)),
    pscale(pmul(q1_6, pmul(q5, q6)), sinB * D(1) / D(720)),
    pscale(pmul(q1_5, pmul(q2_2, q8)), sinB * D(1) / D(240)),
    pscale(pmul(q1_5, pmul(q2, pmul(q3, q7))), sinB * D(1) / D(120)),
    pscale(pmul(q1_5, pmul(q2, pmul(q4, q6))), sinB * D(1) / D(120)),
    pscale(pmul(q1_5, pmul(q2, q5_2)), sinB * D(1) / D(240)),
    pscale(pmul(q1_5, pmul(q3_2, q6)), sinB * D(1) / D(240)),
    pscale(pmul(q1_5, pmul(q3, pmul(q4, q5))), sinB * D(1) / D(120)),
    pscale(pmul(q1_5, q4_3), sinB * D(1) / D(720)),
    pscale(pmul(q1_4, pmul(q2_3, q7)), sinB * D(1) / D(144)),
    pscale(pmul(q1_4, pmul(q2_2, pmul(q3, q6))), sinB * D(1) / D(48)),
    pscale(pmul(q1_4, pmul(q2_2, pmul(q4, q5))), sinB * D(1) / D(48)),
    pscale(pmul(q1_4, pmul(q2, pmul(q3_2, q5))), sinB * D(1) / D(48)),
    pscale(pmul(q1_4, pmul(q2, pmul(q3, q4_2))), sinB * D(1) / D(48)),
    pscale(pmul(q1_4, pmul(q3_3, q4)), sinB * D(1) / D(144)),
    pscale(pmul(q1_3, pmul(q2_4, q6)), sinB * D(1) / D(144)),
    pscale(pmul(q1_3, pmul(q2_3, pmul(q3, q5))), sinB * D(1) / D(36)),
    pscale(pmul(q1_3, pmul(q2_3, q4_2)), sinB * D(1) / D(72)),
    pscale(pmul(q1_3, pmul(q2_2, pmul(q3_2, q4))), sinB * D(1) / D(24)),
    pscale(pmul(q1_3, pmul(q2, q3_4)), sinB * D(1) / D(144)),
    pscale(pmul(q1_2, pmul(q2_5, q5)), sinB * D(1) / D(240)),
    pscale(pmul(q1_2, pmul(q2_4, pmul(q3, q4))), sinB * D(1) / D(48)),
    pscale(pmul(q1_2, pmul(q2_3, q3_3)), sinB * D(1) / D(72)),
    pscale(pmul(q1, pmul(q2_6, q4)), sinB * D(1) / D(720)),
    pscale(pmul(q1, pmul(q2_5, q3_2)), sinB * D(1) / D(240)),
    pscale(pmul(q2_7, q3), sinB * D(1) / D(5040)),
    pscale(pmul(q1_9, q8), sinB * D(-1) / D(362880)),
    pscale(pmul(q1_8, pmul(q2, q7)), sinB * D(-1) / D(40320)),
    pscale(pmul(q1_8, pmul(q3, q6)), sinB * D(-1) / D(40320)),
    pscale(pmul(q1_8, pmul(q4, q5)), sinB * D(-1) / D(40320)),
    pscale(pmul(q1_7, pmul(q2_2, q6)), sinB * D(-1) / D(10080)),
    pscale(pmul(q1_7, pmul(q2, pmul(q3, q5))), sinB * D(-1) / D(5040)),
    pscale(pmul(q1_7, pmul(q2, q4_2)), sinB * D(-1) / D(10080)),
    pscale(pmul(q1_7, pmul(q3_2, q4)), sinB * D(-1) / D(10080)),
    pscale(pmul(q1_6, pmul(q2_3, q5)), sinB * D(-1) / D(4320)),
    pscale(pmul(q1_6, pmul(q2_2, pmul(q3, q4))), sinB * D(-1) / D(1440)),
    pscale(pmul(q1_6, pmul(q2, q3_3)), sinB * D(-1) / D(4320)),
    pscale(pmul(q1_5, pmul(q2_4, q4)), sinB * D(-1) / D(2880)),
    pscale(pmul(q1_5, pmul(q2_3, q3_2)), sinB * D(-1) / D(1440)),
    pscale(pmul(q1_4, pmul(q2_5, q3)), sinB * D(-1) / D(2880)),
    pscale(pmul(q1_3, q2_7), sinB * D(-1) / D(30240)),
    pscale(pmul(q1_11, q6), sinB * D(1) / D(39916800)),
    pscale(pmul(q1_10, pmul(q2, q5)), sinB * D(1) / D(3628800)),
    pscale(pmul(q1_10, pmul(q3, q4)), sinB * D(1) / D(3628800)),
    pscale(pmul(q1_9, pmul(q2_2, q4)), sinB * D(1) / D(725760)),
    pscale(pmul(q1_9, pmul(q2, q3_2)), sinB * D(1) / D(725760)),
    pscale(pmul(q1_8, pmul(q2_3, q3)), sinB * D(1) / D(241920)),
    pscale(pmul(q1_7, q2_5), sinB * D(1) / D(604800)),
    pscale(pmul(q1_13, q4), sinB * D(-1) / D(6227020800)),
    pscale(pmul(q1_12, pmul(q2, q3)), sinB * D(-1) / D(479001600)),
    pscale(pmul(q1_11, q2_3), sinB * D(-1) / D(239500800)),
    pscale(pmul(q1_15, q2), sinB * D(1) / D(1307674368000)),
    pscale(pmul(q1_2, q15), cosB * D(-1) / D(2)),
    pscale(pmul(q1, pmul(q2, q14)), cosB * D(-1)),
    pscale(pmul(q1, pmul(q3, q13)), cosB * D(-1)),
    pscale(pmul(q1, pmul(q4, q12)), cosB * D(-1)),
    pscale(pmul(q1, pmul(q5, q11)), cosB * D(-1)),
    pscale(pmul(q1, pmul(q6, q10)), cosB * D(-1)),
    pscale(pmul(q1, pmul(q7, q9)), cosB * D(-1)),
    pscale(pmul(q1, q8_2), cosB * D(-1) / D(2)),
    pscale(pmul(q2_2, q13), cosB * D(-1) / D(2)),
    pscale(pmul(q2, pmul(q3, q12)), cosB * D(-1)),
    pscale(pmul(q2, pmul(q4, q11)), cosB * D(-1)),
    pscale(pmul(q2, pmul(q5, q10)), cosB * D(-1)),
    pscale(pmul(q2, pmul(q6, q9)), cosB * D(-1)),
    pscale(pmul(q2, pmul(q7, q8)), cosB * D(-1)),
    pscale(pmul(q3_2, q11), cosB * D(-1) / D(2)),
    pscale(pmul(q3, pmul(q4, q10)), cosB * D(-1)),
    pscale(pmul(q3, pmul(q5, q9)), cosB * D(-1)),
    pscale(pmul(q3, pmul(q6, q8)), cosB * D(-1)),
    pscale(pmul(q3, q7_2), cosB * D(-1) / D(2)),
    pscale(pmul(q4_2, q9), cosB * D(-1) / D(2)),
    pscale(pmul(q4, pmul(q5, q8)), cosB * D(-1)),
    pscale(pmul(q4, pmul(q6, q7)), cosB * D(-1)),
    pscale(pmul(q5_2, q7), cosB * D(-1) / D(2)),
    pscale(pmul(q5, q6_2), cosB * D(-1) / D(2)),
    pscale(pmul(q1_4, q13), cosB * D(1) / D(24)),
    pscale(pmul(q1_3, pmul(q2, q12)), cosB * D(1) / D(6)),
    pscale(pmul(q1_3, pmul(q3, q11)), cosB * D(1) / D(6)),
    pscale(pmul(q1_3, pmul(q4, q10)), cosB * D(1) / D(6)),
    pscale(pmul(q1_3, pmul(q5, q9)), cosB * D(1) / D(6)),
    pscale(pmul(q1_3, pmul(q6, q8)), cosB * D(1) / D(6)),
    pscale(pmul(q1_3, q7_2), cosB * D(1) / D(12)),
    pscale(pmul(q1_2, pmul(q2_2, q11)), cosB * D(1) / D(4)),
    pscale(pmul(q1_2, pmul(q2, pmul(q3, q10))), cosB * D(1) / D(2)),
    pscale(pmul(q1_2, pmul(q2, pmul(q4, q9))), cosB * D(1) / D(2)),
    pscale(pmul(q1_2, pmul(q2, pmul(q5, q8))), cosB * D(1) / D(2)),
    pscale(pmul(q1_2, pmul(q2, pmul(q6, q7))), cosB * D(1) / D(2)),
    pscale(pmul(q1_2, pmul(q3_2, q9)), cosB * D(1) / D(4)),
    pscale(pmul(q1_2, pmul(q3, pmul(q4, q8))), cosB * D(1) / D(2)),
    pscale(pmul(q1_2, pmul(q3, pmul(q5, q7))), cosB * D(1) / D(2)),
    pscale(pmul(q1_2, pmul(q3, q6_2)), cosB * D(1) / D(4)),
    pscale(pmul(q1_2, pmul(q4_2, q7)), cosB * D(1) / D(4)),
    pscale(pmul(q1_2, pmul(q4, pmul(q5, q6))), cosB * D(1) / D(2)),
    pscale(pmul(q1_2, q5_3), cosB * D(1) / D(12)),
    pscale(pmul(q1, pmul(q2_3, q10)), cosB * D(1) / D(6)),
    pscale(pmul(q1, pmul(q2_2, pmul(q3, q9))), cosB * D(1) / D(2)),
    pscale(pmul(q1, pmul(q2_2, pmul(q4, q8))), cosB * D(1) / D(2)),
    pscale(pmul(q1, pmul(q2_2, pmul(q5, q7))), cosB * D(1) / D(2)),
    pscale(pmul(q1, pmul(q2_2, q6_2)), cosB * D(1) / D(4)),
    pscale(pmul(q1, pmul(q2, pmul(q3_2, q8))), cosB * D(1) / D(2)),
    pscale(pmul(q1, pmul(q2, pmul(q3, pmul(q4, q7)))), cosB * D(1)),
    pscale(pmul(q1, pmul(q2, pmul(q3, pmul(q5, q6)))), cosB * D(1)),
    pscale(pmul(q1, pmul(q2, pmul(q4_2, q6))), cosB * D(1) / D(2)),
    pscale(pmul(q1, pmul(q2, pmul(q4, q5_2))), cosB * D(1) / D(2)),
    pscale(pmul(q1, pmul(q3_3, q7)), cosB * D(1) / D(6)),
    pscale(pmul(q1, pmul(q3_2, pmul(q4, q6))), cosB * D(1) / D(2)),
    pscale(pmul(q1, pmul(q3_2, q5_2)), cosB * D(1) / D(4)),
    pscale(pmul(q1, pmul(q3, pmul(q4_2, q5))), cosB * D(1) / D(2)),
    pscale(pmul(q1, q4_4), cosB * D(1) / D(24)),
    pscale(pmul(q2_4, q9), cosB * D(1) / D(24)),
    pscale(pmul(q2_3, pmul(q3, q8)), cosB * D(1) / D(6)),
    pscale(pmul(q2_3, pmul(q4, q7)), cosB * D(1) / D(6)),
    pscale(pmul(q2_3, pmul(q5, q6)), cosB * D(1) / D(6)),
    pscale(pmul(q2_2, pmul(q3_2, q7)), cosB * D(1) / D(4)),
    pscale(pmul(q2_2, pmul(q3, pmul(q4, q6))), cosB * D(1) / D(2)),
    pscale(pmul(q2_2, pmul(q3, q5_2)), cosB * D(1) / D(4)),
    pscale(pmul(q2_2, pmul(q4_2, q5)), cosB * D(1) / D(4)),
    pscale(pmul(q2, pmul(q3_3, q6)), cosB * D(1) / D(6)),
    pscale(pmul(q2, pmul(q3_2, pmul(q4, q5))), cosB * D(1) / D(2)),
    pscale(pmul(q2, pmul(q3, q4_3)), cosB * D(1) / D(6)),
    pscale(pmul(q3_4, q5), cosB * D(1) / D(24)),
    pscale(pmul(q3_3, q4_2), cosB * D(1) / D(12)),
    pscale(pmul(q1_6, q11), cosB * D(-1) / D(720)),
    pscale(pmul(q1_5, pmul(q2, q10)), cosB * D(-1) / D(120)),
    pscale(pmul(q1_5, pmul(q3, q9)), cosB * D(-1) / D(120)),
    pscale(pmul(q1_5, pmul(q4, q8)), cosB * D(-1) / D(120)),
    pscale(pmul(q1_5, pmul(q5, q7)), cosB * D(-1) / D(120)),
    pscale(pmul(q1_5, q6_2), cosB * D(-1) / D(240)),
    pscale(pmul(q1_4, pmul(q2_2, q9)), cosB * D(-1) / D(48)),
    pscale(pmul(q1_4, pmul(q2, pmul(q3, q8))), cosB * D(-1) / D(24)),
    pscale(pmul(q1_4, pmul(q2, pmul(q4, q7))), cosB * D(-1) / D(24)),
    pscale(pmul(q1_4, pmul(q2, pmul(q5, q6))), cosB * D(-1) / D(24)),
    pscale(pmul(q1_4, pmul(q3_2, q7)), cosB * D(-1) / D(48)),
    pscale(pmul(q1_4, pmul(q3, pmul(q4, q6))), cosB * D(-1) / D(24)),
    pscale(pmul(q1_4, pmul(q3, q5_2)), cosB * D(-1) / D(48)),
    pscale(pmul(q1_4, pmul(q4_2, q5)), cosB * D(-1) / D(48)),
    pscale(pmul(q1_3, pmul(q2_3, q8)), cosB * D(-1) / D(36)),
    pscale(pmul(q1_3, pmul(q2_2, pmul(q3, q7))), cosB * D(-1) / D(12)),
    pscale(pmul(q1_3, pmul(q2_2, pmul(q4, q6))), cosB * D(-1) / D(12)),
    pscale(pmul(q1_3, pmul(q2_2, q5_2)), cosB * D(-1) / D(24)),
    pscale(pmul(q1_3, pmul(q2, pmul(q3_2, q6))), cosB * D(-1) / D(12)),
    pscale(pmul(q1_3, pmul(q2, pmul(q3, pmul(q4, q5)))), cosB * D(-1) / D(6)),
    pscale(pmul(q1_3, pmul(q2, q4_3)), cosB * D(-1) / D(36)),
    pscale(pmul(q1_3, pmul(q3_3, q5)), cosB * D(-1) / D(36)),
    pscale(pmul(q1_3, pmul(q3_2, q4_2)), cosB * D(-1) / D(24)),
    pscale(pmul(q1_2, pmul(q2_4, q7)), cosB * D(-1) / D(48)),
    pscale(pmul(q1_2, pmul(q2_3, pmul(q3, q6))), cosB * D(-1) / D(12)),
    pscale(pmul(q1_2, pmul(q2_3, pmul(q4, q5))), cosB * D(-1) / D(12)),
    pscale(pmul(q1_2, pmul(q2_2, pmul(q3_2, q5))), cosB * D(-1) / D(8)),
    pscale(pmul(q1_2, pmul(q2_2, pmul(q3, q4_2))), cosB * D(-1) / D(8)),
    pscale(pmul(q1_2, pmul(q2, pmul(q3_3, q4))), cosB * D(-1) / D(12)),
    pscale(pmul(q1_2, q3_5), cosB * D(-1) / D(240)),
    pscale(pmul(q1, pmul(q2_5, q6)), cosB * D(-1) / D(120)),
    pscale(pmul(q1, pmul(q2_4, pmul(q3, q5))), cosB * D(-1) / D(24)),
    pscale(pmul(q1, pmul(q2_4, q4_2)), cosB * D(-1) / D(48)),
    pscale(pmul(q1, pmul(q2_3, pmul(q3_2, q4))), cosB * D(-1) / D(12)),
    pscale(pmul(q1, pmul(q2_2, q3_4)), cosB * D(-1) / D(48)),
    pscale(pmul(q2_6, q5), cosB * D(-1) / D(720)),
    pscale(pmul(q2_5, pmul(q3, q4)), cosB * D(-1) / D(120)),
    pscale(pmul(q2_4, q3_3), cosB * D(-1) / D(144)),
    pscale(pmul(q1_8, q9), cosB * D(1) / D(40320)),
    pscale(pmul(q1_7, pmul(q2, q8)), cosB * D(1) / D(5040)),
    pscale(pmul(q1_7, pmul(q3, q7)), cosB * D(1) / D(5040)),
    pscale(pmul(q1_7, pmul(q4, q6)), cosB * D(1) / D(5040)),
    pscale(pmul(q1_7, q5_2), cosB * D(1) / D(10080)),
    pscale(pmul(q1_6, pmul(q2_2, q7)), cosB * D(1) / D(1440)),
    pscale(pmul(q1_6, pmul(q2, pmul(q3, q6))), cosB * D(1) / D(720)),
    pscale(pmul(q1_6, pmul(q2, pmul(q4, q5))), cosB * D(1) / D(720)),
    pscale(pmul(q1_6, pmul(q3_2, q5)), cosB * D(1) / D(1440)),
    pscale(pmul(q1_6, pmul(q3, q4_2)), cosB * D(1) / D(1440)),
    pscale(pmul(q1_5, pmul(q2_3, q6)), cosB * D(1) / D(720)),
    pscale(pmul(q1_5, pmul(q2_2, pmul(q3, q5))), cosB * D(1) / D(240)),
    pscale(pmul(q1_5, pmul(q2_2, q4_2)), cosB * D(1) / D(480)),
    pscale(pmul(q1_5, pmul(q2, pmul(q3_2, q4))), cosB * D(1) / D(240)),
    pscale(pmul(q1_5, q3_4), cosB * D(1) / D(2880)),
    pscale(pmul(q1_4, pmul(q2_4, q5)), cosB * D(1) / D(576)),
    pscale(pmul(q1_4, pmul(q2_3, pmul(q3, q4))), cosB * D(1) / D(144)),
    pscale(pmul(q1_4, pmul(q2_2, q3_3)), cosB * D(1) / D(288)),
    pscale(pmul(q1_3, pmul(q2_5, q4)), cosB * D(1) / D(720)),
    pscale(pmul(q1_3, pmul(q2_4, q3_2)), cosB * D(1) / D(288)),
    pscale(pmul(q1_2, pmul(q2_6, q3)), cosB * D(1) / D(1440)),
    pscale(pmul(q1, q2_8), cosB * D(1) / D(40320)),
    pscale(pmul(q1_10, q7), cosB * D(-1) / D(3628800)),
    pscale(pmul(q1_9, pmul(q2, q6)), cosB * D(-1) / D(362880)),
    pscale(pmul(q1_9, pmul(q3, q5)), cosB * D(-1) / D(362880)),
    pscale(pmul(q1_9, q4_2), cosB * D(-1) / D(725760)),
    pscale(pmul(q1_8, pmul(q2_2, q5)), cosB * D(-1) / D(80640)),
    pscale(pmul(q1_8, pmul(q2, pmul(q3, q4))), cosB * D(-1) / D(40320)),
    pscale(pmul(q1_8, q3_3), cosB * D(-1) / D(241920)),
    pscale(pmul(q1_7, pmul(q2_3, q4)), cosB * D(-1) / D(30240)),
    pscale(pmul(q1_7, pmul(q2_2, q3_2)), cosB * D(-1) / D(20160)),
    pscale(pmul(q1_6, pmul(q2_4, q3)), cosB * D(-1) / D(17280)),
    pscale(pmul(q1_5, q2_6), cosB * D(-1) / D(86400)),
    pscale(pmul(q1_12, q5), cosB * D(1) / D(479001600)),
    pscale(pmul(q1_11, pmul(q2, q4)), cosB * D(1) / D(39916800)),
    pscale(pmul(q1_11, q3_2), cosB * D(1) / D(79833600)),
    pscale(pmul(q1_10, pmul(q2_2, q3)), cosB * D(1) / D(7257600)),
    pscale(pmul(q1_9, q2_4), cosB * D(1) / D(8709120)),
    pscale(pmul(q1_14, q3), cosB * D(-1) / D(87178291200)),
    pscale(pmul(q1_13, q2_2), cosB * D(-1) / D(12454041600)),
    pscale(q1_17, cosB * D(1) / D(355687428096000)),
)
cos17 = padd(
    r17,   # [sin R]_17 m=1
    pscale(pmul(r1, r16), D(-1)),
    pscale(pmul(r2, r15), D(-1)),
    pscale(pmul(r3, r14), D(-1)),
    pscale(pmul(r4, r13), D(-1)),
    pscale(pmul(r5, r12), D(-1)),
    pscale(pmul(r6, r11), D(-1)),
    pscale(pmul(r7, r10), D(-1)),
    pscale(pmul(r8, r9), D(-1)),
    pscale(pmul(r1_3, r14), D(1) / D(6)),
    pscale(pmul(r1_2, pmul(r2, r13)), D(1) / D(2)),
    pscale(pmul(r1_2, pmul(r3, r12)), D(1) / D(2)),
    pscale(pmul(r1_2, pmul(r4, r11)), D(1) / D(2)),
    pscale(pmul(r1_2, pmul(r5, r10)), D(1) / D(2)),
    pscale(pmul(r1_2, pmul(r6, r9)), D(1) / D(2)),
    pscale(pmul(r1_2, pmul(r7, r8)), D(1) / D(2)),
    pscale(pmul(r1, pmul(r2_2, r12)), D(1) / D(2)),
    pscale(pmul(r1, pmul(r2, pmul(r3, r11))), D(1)),
    pscale(pmul(r1, pmul(r2, pmul(r4, r10))), D(1)),
    pscale(pmul(r1, pmul(r2, pmul(r5, r9))), D(1)),
    pscale(pmul(r1, pmul(r2, pmul(r6, r8))), D(1)),
    pscale(pmul(r1, pmul(r2, r7_2)), D(1) / D(2)),
    pscale(pmul(r1, pmul(r3_2, r10)), D(1) / D(2)),
    pscale(pmul(r1, pmul(r3, pmul(r4, r9))), D(1)),
    pscale(pmul(r1, pmul(r3, pmul(r5, r8))), D(1)),
    pscale(pmul(r1, pmul(r3, pmul(r6, r7))), D(1)),
    pscale(pmul(r1, pmul(r4_2, r8)), D(1) / D(2)),
    pscale(pmul(r1, pmul(r4, pmul(r5, r7))), D(1)),
    pscale(pmul(r1, pmul(r4, r6_2)), D(1) / D(2)),
    pscale(pmul(r1, pmul(r5_2, r6)), D(1) / D(2)),
    pscale(pmul(r2_3, r11), D(1) / D(6)),
    pscale(pmul(r2_2, pmul(r3, r10)), D(1) / D(2)),
    pscale(pmul(r2_2, pmul(r4, r9)), D(1) / D(2)),
    pscale(pmul(r2_2, pmul(r5, r8)), D(1) / D(2)),
    pscale(pmul(r2_2, pmul(r6, r7)), D(1) / D(2)),
    pscale(pmul(r2, pmul(r3_2, r9)), D(1) / D(2)),
    pscale(pmul(r2, pmul(r3, pmul(r4, r8))), D(1)),
    pscale(pmul(r2, pmul(r3, pmul(r5, r7))), D(1)),
    pscale(pmul(r2, pmul(r3, r6_2)), D(1) / D(2)),
    pscale(pmul(r2, pmul(r4_2, r7)), D(1) / D(2)),
    pscale(pmul(r2, pmul(r4, pmul(r5, r6))), D(1)),
    pscale(pmul(r2, r5_3), D(1) / D(6)),
    pscale(pmul(r3_3, r8), D(1) / D(6)),
    pscale(pmul(r3_2, pmul(r4, r7)), D(1) / D(2)),
    pscale(pmul(r3_2, pmul(r5, r6)), D(1) / D(2)),
    pscale(pmul(r3, pmul(r4_2, r6)), D(1) / D(2)),
    pscale(pmul(r3, pmul(r4, r5_2)), D(1) / D(2)),
    pscale(pmul(r4_3, r5), D(1) / D(6)),
    pscale(pmul(r1_5, r12), D(-1) / D(120)),
    pscale(pmul(r1_4, pmul(r2, r11)), D(-1) / D(24)),
    pscale(pmul(r1_4, pmul(r3, r10)), D(-1) / D(24)),
    pscale(pmul(r1_4, pmul(r4, r9)), D(-1) / D(24)),
    pscale(pmul(r1_4, pmul(r5, r8)), D(-1) / D(24)),
    pscale(pmul(r1_4, pmul(r6, r7)), D(-1) / D(24)),
    pscale(pmul(r1_3, pmul(r2_2, r10)), D(-1) / D(12)),
    pscale(pmul(r1_3, pmul(r2, pmul(r3, r9))), D(-1) / D(6)),
    pscale(pmul(r1_3, pmul(r2, pmul(r4, r8))), D(-1) / D(6)),
    pscale(pmul(r1_3, pmul(r2, pmul(r5, r7))), D(-1) / D(6)),
    pscale(pmul(r1_3, pmul(r2, r6_2)), D(-1) / D(12)),
    pscale(pmul(r1_3, pmul(r3_2, r8)), D(-1) / D(12)),
    pscale(pmul(r1_3, pmul(r3, pmul(r4, r7))), D(-1) / D(6)),
    pscale(pmul(r1_3, pmul(r3, pmul(r5, r6))), D(-1) / D(6)),
    pscale(pmul(r1_3, pmul(r4_2, r6)), D(-1) / D(12)),
    pscale(pmul(r1_3, pmul(r4, r5_2)), D(-1) / D(12)),
    pscale(pmul(r1_2, pmul(r2_3, r9)), D(-1) / D(12)),
    pscale(pmul(r1_2, pmul(r2_2, pmul(r3, r8))), D(-1) / D(4)),
    pscale(pmul(r1_2, pmul(r2_2, pmul(r4, r7))), D(-1) / D(4)),
    pscale(pmul(r1_2, pmul(r2_2, pmul(r5, r6))), D(-1) / D(4)),
    pscale(pmul(r1_2, pmul(r2, pmul(r3_2, r7))), D(-1) / D(4)),
    pscale(pmul(r1_2, pmul(r2, pmul(r3, pmul(r4, r6)))), D(-1) / D(2)),
    pscale(pmul(r1_2, pmul(r2, pmul(r3, r5_2))), D(-1) / D(4)),
    pscale(pmul(r1_2, pmul(r2, pmul(r4_2, r5))), D(-1) / D(4)),
    pscale(pmul(r1_2, pmul(r3_3, r6)), D(-1) / D(12)),
    pscale(pmul(r1_2, pmul(r3_2, pmul(r4, r5))), D(-1) / D(4)),
    pscale(pmul(r1_2, pmul(r3, r4_3)), D(-1) / D(12)),
    pscale(pmul(r1, pmul(r2_4, r8)), D(-1) / D(24)),
    pscale(pmul(r1, pmul(r2_3, pmul(r3, r7))), D(-1) / D(6)),
    pscale(pmul(r1, pmul(r2_3, pmul(r4, r6))), D(-1) / D(6)),
    pscale(pmul(r1, pmul(r2_3, r5_2)), D(-1) / D(12)),
    pscale(pmul(r1, pmul(r2_2, pmul(r3_2, r6))), D(-1) / D(4)),
    pscale(pmul(r1, pmul(r2_2, pmul(r3, pmul(r4, r5)))), D(-1) / D(2)),
    pscale(pmul(r1, pmul(r2_2, r4_3)), D(-1) / D(12)),
    pscale(pmul(r1, pmul(r2, pmul(r3_3, r5))), D(-1) / D(6)),
    pscale(pmul(r1, pmul(r2, pmul(r3_2, r4_2))), D(-1) / D(4)),
    pscale(pmul(r1, pmul(r3_4, r4)), D(-1) / D(24)),
    pscale(pmul(r2_5, r7), D(-1) / D(120)),
    pscale(pmul(r2_4, pmul(r3, r6)), D(-1) / D(24)),
    pscale(pmul(r2_4, pmul(r4, r5)), D(-1) / D(24)),
    pscale(pmul(r2_3, pmul(r3_2, r5)), D(-1) / D(12)),
    pscale(pmul(r2_3, pmul(r3, r4_2)), D(-1) / D(12)),
    pscale(pmul(r2_2, pmul(r3_3, r4)), D(-1) / D(12)),
    pscale(pmul(r2, r3_5), D(-1) / D(120)),
    pscale(pmul(r1_7, r10), D(1) / D(5040)),
    pscale(pmul(r1_6, pmul(r2, r9)), D(1) / D(720)),
    pscale(pmul(r1_6, pmul(r3, r8)), D(1) / D(720)),
    pscale(pmul(r1_6, pmul(r4, r7)), D(1) / D(720)),
    pscale(pmul(r1_6, pmul(r5, r6)), D(1) / D(720)),
    pscale(pmul(r1_5, pmul(r2_2, r8)), D(1) / D(240)),
    pscale(pmul(r1_5, pmul(r2, pmul(r3, r7))), D(1) / D(120)),
    pscale(pmul(r1_5, pmul(r2, pmul(r4, r6))), D(1) / D(120)),
    pscale(pmul(r1_5, pmul(r2, r5_2)), D(1) / D(240)),
    pscale(pmul(r1_5, pmul(r3_2, r6)), D(1) / D(240)),
    pscale(pmul(r1_5, pmul(r3, pmul(r4, r5))), D(1) / D(120)),
    pscale(pmul(r1_5, r4_3), D(1) / D(720)),
    pscale(pmul(r1_4, pmul(r2_3, r7)), D(1) / D(144)),
    pscale(pmul(r1_4, pmul(r2_2, pmul(r3, r6))), D(1) / D(48)),
    pscale(pmul(r1_4, pmul(r2_2, pmul(r4, r5))), D(1) / D(48)),
    pscale(pmul(r1_4, pmul(r2, pmul(r3_2, r5))), D(1) / D(48)),
    pscale(pmul(r1_4, pmul(r2, pmul(r3, r4_2))), D(1) / D(48)),
    pscale(pmul(r1_4, pmul(r3_3, r4)), D(1) / D(144)),
    pscale(pmul(r1_3, pmul(r2_4, r6)), D(1) / D(144)),
    pscale(pmul(r1_3, pmul(r2_3, pmul(r3, r5))), D(1) / D(36)),
    pscale(pmul(r1_3, pmul(r2_3, r4_2)), D(1) / D(72)),
    pscale(pmul(r1_3, pmul(r2_2, pmul(r3_2, r4))), D(1) / D(24)),
    pscale(pmul(r1_3, pmul(r2, r3_4)), D(1) / D(144)),
    pscale(pmul(r1_2, pmul(r2_5, r5)), D(1) / D(240)),
    pscale(pmul(r1_2, pmul(r2_4, pmul(r3, r4))), D(1) / D(48)),
    pscale(pmul(r1_2, pmul(r2_3, r3_3)), D(1) / D(72)),
    pscale(pmul(r1, pmul(r2_6, r4)), D(1) / D(720)),
    pscale(pmul(r1, pmul(r2_5, r3_2)), D(1) / D(240)),
    pscale(pmul(r2_7, r3), D(1) / D(5040)),
    pscale(pmul(r1_9, r8), D(-1) / D(362880)),
    pscale(pmul(r1_8, pmul(r2, r7)), D(-1) / D(40320)),
    pscale(pmul(r1_8, pmul(r3, r6)), D(-1) / D(40320)),
    pscale(pmul(r1_8, pmul(r4, r5)), D(-1) / D(40320)),
    pscale(pmul(r1_7, pmul(r2_2, r6)), D(-1) / D(10080)),
    pscale(pmul(r1_7, pmul(r2, pmul(r3, r5))), D(-1) / D(5040)),
    pscale(pmul(r1_7, pmul(r2, r4_2)), D(-1) / D(10080)),
    pscale(pmul(r1_7, pmul(r3_2, r4)), D(-1) / D(10080)),
    pscale(pmul(r1_6, pmul(r2_3, r5)), D(-1) / D(4320)),
    pscale(pmul(r1_6, pmul(r2_2, pmul(r3, r4))), D(-1) / D(1440)),
    pscale(pmul(r1_6, pmul(r2, r3_3)), D(-1) / D(4320)),
    pscale(pmul(r1_5, pmul(r2_4, r4)), D(-1) / D(2880)),
    pscale(pmul(r1_5, pmul(r2_3, r3_2)), D(-1) / D(1440)),
    pscale(pmul(r1_4, pmul(r2_5, r3)), D(-1) / D(2880)),
    pscale(pmul(r1_3, r2_7), D(-1) / D(30240)),
    pscale(pmul(r1_11, r6), D(1) / D(39916800)),
    pscale(pmul(r1_10, pmul(r2, r5)), D(1) / D(3628800)),
    pscale(pmul(r1_10, pmul(r3, r4)), D(1) / D(3628800)),
    pscale(pmul(r1_9, pmul(r2_2, r4)), D(1) / D(725760)),
    pscale(pmul(r1_9, pmul(r2, r3_2)), D(1) / D(725760)),
    pscale(pmul(r1_8, pmul(r2_3, r3)), D(1) / D(241920)),
    pscale(pmul(r1_7, r2_5), D(1) / D(604800)),
    pscale(pmul(r1_13, r4), D(-1) / D(6227020800)),
    pscale(pmul(r1_12, pmul(r2, r3)), D(-1) / D(479001600)),
    pscale(pmul(r1_11, r2_3), D(-1) / D(239500800)),
    pscale(pmul(r1_15, r2), D(1) / D(1307674368000)),
    pscale(pmul(r1_2, r15), D(-1) / D(2)),
    pscale(pmul(r1, pmul(r2, r14)), D(-1)),
    pscale(pmul(r1, pmul(r3, r13)), D(-1)),
    pscale(pmul(r1, pmul(r4, r12)), D(-1)),
    pscale(pmul(r1, pmul(r5, r11)), D(-1)),
    pscale(pmul(r1, pmul(r6, r10)), D(-1)),
    pscale(pmul(r1, pmul(r7, r9)), D(-1)),
    pscale(pmul(r1, r8_2), D(-1) / D(2)),
    pscale(pmul(r2_2, r13), D(-1) / D(2)),
    pscale(pmul(r2, pmul(r3, r12)), D(-1)),
    pscale(pmul(r2, pmul(r4, r11)), D(-1)),
    pscale(pmul(r2, pmul(r5, r10)), D(-1)),
    pscale(pmul(r2, pmul(r6, r9)), D(-1)),
    pscale(pmul(r2, pmul(r7, r8)), D(-1)),
    pscale(pmul(r3_2, r11), D(-1) / D(2)),
    pscale(pmul(r3, pmul(r4, r10)), D(-1)),
    pscale(pmul(r3, pmul(r5, r9)), D(-1)),
    pscale(pmul(r3, pmul(r6, r8)), D(-1)),
    pscale(pmul(r3, r7_2), D(-1) / D(2)),
    pscale(pmul(r4_2, r9), D(-1) / D(2)),
    pscale(pmul(r4, pmul(r5, r8)), D(-1)),
    pscale(pmul(r4, pmul(r6, r7)), D(-1)),
    pscale(pmul(r5_2, r7), D(-1) / D(2)),
    pscale(pmul(r5, r6_2), D(-1) / D(2)),
    pscale(pmul(r1_4, r13), D(1) / D(24)),
    pscale(pmul(r1_3, pmul(r2, r12)), D(1) / D(6)),
    pscale(pmul(r1_3, pmul(r3, r11)), D(1) / D(6)),
    pscale(pmul(r1_3, pmul(r4, r10)), D(1) / D(6)),
    pscale(pmul(r1_3, pmul(r5, r9)), D(1) / D(6)),
    pscale(pmul(r1_3, pmul(r6, r8)), D(1) / D(6)),
    pscale(pmul(r1_3, r7_2), D(1) / D(12)),
    pscale(pmul(r1_2, pmul(r2_2, r11)), D(1) / D(4)),
    pscale(pmul(r1_2, pmul(r2, pmul(r3, r10))), D(1) / D(2)),
    pscale(pmul(r1_2, pmul(r2, pmul(r4, r9))), D(1) / D(2)),
    pscale(pmul(r1_2, pmul(r2, pmul(r5, r8))), D(1) / D(2)),
    pscale(pmul(r1_2, pmul(r2, pmul(r6, r7))), D(1) / D(2)),
    pscale(pmul(r1_2, pmul(r3_2, r9)), D(1) / D(4)),
    pscale(pmul(r1_2, pmul(r3, pmul(r4, r8))), D(1) / D(2)),
    pscale(pmul(r1_2, pmul(r3, pmul(r5, r7))), D(1) / D(2)),
    pscale(pmul(r1_2, pmul(r3, r6_2)), D(1) / D(4)),
    pscale(pmul(r1_2, pmul(r4_2, r7)), D(1) / D(4)),
    pscale(pmul(r1_2, pmul(r4, pmul(r5, r6))), D(1) / D(2)),
    pscale(pmul(r1_2, r5_3), D(1) / D(12)),
    pscale(pmul(r1, pmul(r2_3, r10)), D(1) / D(6)),
    pscale(pmul(r1, pmul(r2_2, pmul(r3, r9))), D(1) / D(2)),
    pscale(pmul(r1, pmul(r2_2, pmul(r4, r8))), D(1) / D(2)),
    pscale(pmul(r1, pmul(r2_2, pmul(r5, r7))), D(1) / D(2)),
    pscale(pmul(r1, pmul(r2_2, r6_2)), D(1) / D(4)),
    pscale(pmul(r1, pmul(r2, pmul(r3_2, r8))), D(1) / D(2)),
    pscale(pmul(r1, pmul(r2, pmul(r3, pmul(r4, r7)))), D(1)),
    pscale(pmul(r1, pmul(r2, pmul(r3, pmul(r5, r6)))), D(1)),
    pscale(pmul(r1, pmul(r2, pmul(r4_2, r6))), D(1) / D(2)),
    pscale(pmul(r1, pmul(r2, pmul(r4, r5_2))), D(1) / D(2)),
    pscale(pmul(r1, pmul(r3_3, r7)), D(1) / D(6)),
    pscale(pmul(r1, pmul(r3_2, pmul(r4, r6))), D(1) / D(2)),
    pscale(pmul(r1, pmul(r3_2, r5_2)), D(1) / D(4)),
    pscale(pmul(r1, pmul(r3, pmul(r4_2, r5))), D(1) / D(2)),
    pscale(pmul(r1, r4_4), D(1) / D(24)),
    pscale(pmul(r2_4, r9), D(1) / D(24)),
    pscale(pmul(r2_3, pmul(r3, r8)), D(1) / D(6)),
    pscale(pmul(r2_3, pmul(r4, r7)), D(1) / D(6)),
    pscale(pmul(r2_3, pmul(r5, r6)), D(1) / D(6)),
    pscale(pmul(r2_2, pmul(r3_2, r7)), D(1) / D(4)),
    pscale(pmul(r2_2, pmul(r3, pmul(r4, r6))), D(1) / D(2)),
    pscale(pmul(r2_2, pmul(r3, r5_2)), D(1) / D(4)),
    pscale(pmul(r2_2, pmul(r4_2, r5)), D(1) / D(4)),
    pscale(pmul(r2, pmul(r3_3, r6)), D(1) / D(6)),
    pscale(pmul(r2, pmul(r3_2, pmul(r4, r5))), D(1) / D(2)),
    pscale(pmul(r2, pmul(r3, r4_3)), D(1) / D(6)),
    pscale(pmul(r3_4, r5), D(1) / D(24)),
    pscale(pmul(r3_3, r4_2), D(1) / D(12)),
    pscale(pmul(r1_6, r11), D(-1) / D(720)),
    pscale(pmul(r1_5, pmul(r2, r10)), D(-1) / D(120)),
    pscale(pmul(r1_5, pmul(r3, r9)), D(-1) / D(120)),
    pscale(pmul(r1_5, pmul(r4, r8)), D(-1) / D(120)),
    pscale(pmul(r1_5, pmul(r5, r7)), D(-1) / D(120)),
    pscale(pmul(r1_5, r6_2), D(-1) / D(240)),
    pscale(pmul(r1_4, pmul(r2_2, r9)), D(-1) / D(48)),
    pscale(pmul(r1_4, pmul(r2, pmul(r3, r8))), D(-1) / D(24)),
    pscale(pmul(r1_4, pmul(r2, pmul(r4, r7))), D(-1) / D(24)),
    pscale(pmul(r1_4, pmul(r2, pmul(r5, r6))), D(-1) / D(24)),
    pscale(pmul(r1_4, pmul(r3_2, r7)), D(-1) / D(48)),
    pscale(pmul(r1_4, pmul(r3, pmul(r4, r6))), D(-1) / D(24)),
    pscale(pmul(r1_4, pmul(r3, r5_2)), D(-1) / D(48)),
    pscale(pmul(r1_4, pmul(r4_2, r5)), D(-1) / D(48)),
    pscale(pmul(r1_3, pmul(r2_3, r8)), D(-1) / D(36)),
    pscale(pmul(r1_3, pmul(r2_2, pmul(r3, r7))), D(-1) / D(12)),
    pscale(pmul(r1_3, pmul(r2_2, pmul(r4, r6))), D(-1) / D(12)),
    pscale(pmul(r1_3, pmul(r2_2, r5_2)), D(-1) / D(24)),
    pscale(pmul(r1_3, pmul(r2, pmul(r3_2, r6))), D(-1) / D(12)),
    pscale(pmul(r1_3, pmul(r2, pmul(r3, pmul(r4, r5)))), D(-1) / D(6)),
    pscale(pmul(r1_3, pmul(r2, r4_3)), D(-1) / D(36)),
    pscale(pmul(r1_3, pmul(r3_3, r5)), D(-1) / D(36)),
    pscale(pmul(r1_3, pmul(r3_2, r4_2)), D(-1) / D(24)),
    pscale(pmul(r1_2, pmul(r2_4, r7)), D(-1) / D(48)),
    pscale(pmul(r1_2, pmul(r2_3, pmul(r3, r6))), D(-1) / D(12)),
    pscale(pmul(r1_2, pmul(r2_3, pmul(r4, r5))), D(-1) / D(12)),
    pscale(pmul(r1_2, pmul(r2_2, pmul(r3_2, r5))), D(-1) / D(8)),
    pscale(pmul(r1_2, pmul(r2_2, pmul(r3, r4_2))), D(-1) / D(8)),
    pscale(pmul(r1_2, pmul(r2, pmul(r3_3, r4))), D(-1) / D(12)),
    pscale(pmul(r1_2, r3_5), D(-1) / D(240)),
    pscale(pmul(r1, pmul(r2_5, r6)), D(-1) / D(120)),
    pscale(pmul(r1, pmul(r2_4, pmul(r3, r5))), D(-1) / D(24)),
    pscale(pmul(r1, pmul(r2_4, r4_2)), D(-1) / D(48)),
    pscale(pmul(r1, pmul(r2_3, pmul(r3_2, r4))), D(-1) / D(12)),
    pscale(pmul(r1, pmul(r2_2, r3_4)), D(-1) / D(48)),
    pscale(pmul(r2_6, r5), D(-1) / D(720)),
    pscale(pmul(r2_5, pmul(r3, r4)), D(-1) / D(120)),
    pscale(pmul(r2_4, r3_3), D(-1) / D(144)),
    pscale(pmul(r1_8, r9), D(1) / D(40320)),
    pscale(pmul(r1_7, pmul(r2, r8)), D(1) / D(5040)),
    pscale(pmul(r1_7, pmul(r3, r7)), D(1) / D(5040)),
    pscale(pmul(r1_7, pmul(r4, r6)), D(1) / D(5040)),
    pscale(pmul(r1_7, r5_2), D(1) / D(10080)),
    pscale(pmul(r1_6, pmul(r2_2, r7)), D(1) / D(1440)),
    pscale(pmul(r1_6, pmul(r2, pmul(r3, r6))), D(1) / D(720)),
    pscale(pmul(r1_6, pmul(r2, pmul(r4, r5))), D(1) / D(720)),
    pscale(pmul(r1_6, pmul(r3_2, r5)), D(1) / D(1440)),
    pscale(pmul(r1_6, pmul(r3, r4_2)), D(1) / D(1440)),
    pscale(pmul(r1_5, pmul(r2_3, r6)), D(1) / D(720)),
    pscale(pmul(r1_5, pmul(r2_2, pmul(r3, r5))), D(1) / D(240)),
    pscale(pmul(r1_5, pmul(r2_2, r4_2)), D(1) / D(480)),
    pscale(pmul(r1_5, pmul(r2, pmul(r3_2, r4))), D(1) / D(240)),
    pscale(pmul(r1_5, r3_4), D(1) / D(2880)),
    pscale(pmul(r1_4, pmul(r2_4, r5)), D(1) / D(576)),
    pscale(pmul(r1_4, pmul(r2_3, pmul(r3, r4))), D(1) / D(144)),
    pscale(pmul(r1_4, pmul(r2_2, r3_3)), D(1) / D(288)),
    pscale(pmul(r1_3, pmul(r2_5, r4)), D(1) / D(720)),
    pscale(pmul(r1_3, pmul(r2_4, r3_2)), D(1) / D(288)),
    pscale(pmul(r1_2, pmul(r2_6, r3)), D(1) / D(1440)),
    pscale(pmul(r1, r2_8), D(1) / D(40320)),
    pscale(pmul(r1_10, r7), D(-1) / D(3628800)),
    pscale(pmul(r1_9, pmul(r2, r6)), D(-1) / D(362880)),
    pscale(pmul(r1_9, pmul(r3, r5)), D(-1) / D(362880)),
    pscale(pmul(r1_9, r4_2), D(-1) / D(725760)),
    pscale(pmul(r1_8, pmul(r2_2, r5)), D(-1) / D(80640)),
    pscale(pmul(r1_8, pmul(r2, pmul(r3, r4))), D(-1) / D(40320)),
    pscale(pmul(r1_8, r3_3), D(-1) / D(241920)),
    pscale(pmul(r1_7, pmul(r2_3, r4)), D(-1) / D(30240)),
    pscale(pmul(r1_7, pmul(r2_2, r3_2)), D(-1) / D(20160)),
    pscale(pmul(r1_6, pmul(r2_4, r3)), D(-1) / D(17280)),
    pscale(pmul(r1_5, r2_6), D(-1) / D(86400)),
    pscale(pmul(r1_12, r5), D(1) / D(479001600)),
    pscale(pmul(r1_11, pmul(r2, r4)), D(1) / D(39916800)),
    pscale(pmul(r1_11, r3_2), D(1) / D(79833600)),
    pscale(pmul(r1_10, pmul(r2_2, r3)), D(1) / D(7257600)),
    pscale(pmul(r1_9, r2_4), D(1) / D(8709120)),
    pscale(pmul(r1_14, r3), D(-1) / D(87178291200)),
    pscale(pmul(r1_13, r2_2), D(-1) / D(12454041600)),
    pscale(r1_17, D(1) / D(355687428096000)),
)
Z_poly = padd(pscale(cos17, SQ2 * half),
              pscale(padd(pmul(const(sinA), b17), pmul(a1, b16),
                          pmul(a2, b15), pmul(a3, b14), pmul(a4, b13),
                          pmul(a5, b12), pmul(a6, b11), pmul(a7, b10),
                          pmul(a8, b9), pmul(a9, b8), pmul(a10, b7),
                          pmul(a11, b6), pmul(a12, b5), pmul(a13, b4),
                          pmul(a14, b3), pmul(a15, b2),
                          pmul(a16, b1), pscale(a17, sinB)), 2))

# ---------- eighteenth order (for e18) ----------
p18 = padd(pmul(pscale(VAR, TAU), pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, VAR))))))))))))))))),   # tau(b^18+2b^17)
          pscale(pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, VAR)))))))))))))))), 2 * TAU))
q18 = padd(pmul(pscale(VAR, TAU), pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, VAR))))))))))))))))),   # tau(b^18+b^17/2)
          pscale(pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, VAR)))))))))))))))), TAU * half))
r18 = pscale(pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, VAR)))))))))))))))), 2 * TAU)        # 2 tau b^17
# additional named power polys (18th order needs p1^18, p2^9, p3^6, p6^3,
# p9^2; 18 = 1*18 = 2*9 = 3*6 = 6*3 = 9*2 uniform partitions, 18 = 2*3^2;
# all other (v,c) with v*c <= 17 already exist from orders 2..17)
p1_18 = pmul(p1_17, p1); p2_9 = pmul(p2_8, p2); p3_6 = pmul(p3_5, p3)
p6_3 = pmul(p6_2, p6); p9_2 = pmul(p9, p9)
q1_18 = pmul(q1_17, q1); q2_9 = pmul(q2_8, q2); q3_6 = pmul(q3_5, q3)
q6_3 = pmul(q6_2, q6); q9_2 = pmul(q9, q9)
r1_18 = pmul(r1_17, r1); r2_9 = pmul(r2_8, r2); r3_6 = pmul(r3_5, r3)
r6_3 = pmul(r6_2, r6); r9_2 = pmul(r9, r9)
# a18/b18/cos18 machine-generated from the composition table
# (multiset coefficient = perms/m! = 1/prod(cnt!); [sin X]_18 =
# sum_{m odd} (-1)^((m-1)/2)[X^m]_18/m!, [cos X]_18 likewise m even):
a18 = padd(
    pscale(p18, cosA),   # [sin X]_18 m=1
    pscale(pmul(p1, p17), sinA * D(-1)),
    pscale(pmul(p2, p16), sinA * D(-1)),
    pscale(pmul(p3, p15), sinA * D(-1)),
    pscale(pmul(p4, p14), sinA * D(-1)),
    pscale(pmul(p5, p13), sinA * D(-1)),
    pscale(pmul(p6, p12), sinA * D(-1)),
    pscale(pmul(p7, p11), sinA * D(-1)),
    pscale(pmul(p8, p10), sinA * D(-1)),
    pscale(p9_2, sinA * D(-1) / D(2)),
    pscale(pmul(p1_3, p15), sinA * D(1) / D(6)),
    pscale(pmul(p1_2, pmul(p2, p14)), sinA * D(1) / D(2)),
    pscale(pmul(p1_2, pmul(p3, p13)), sinA * D(1) / D(2)),
    pscale(pmul(p1_2, pmul(p4, p12)), sinA * D(1) / D(2)),
    pscale(pmul(p1_2, pmul(p5, p11)), sinA * D(1) / D(2)),
    pscale(pmul(p1_2, pmul(p6, p10)), sinA * D(1) / D(2)),
    pscale(pmul(p1_2, pmul(p7, p9)), sinA * D(1) / D(2)),
    pscale(pmul(p1_2, p8_2), sinA * D(1) / D(4)),
    pscale(pmul(p1, pmul(p2_2, p13)), sinA * D(1) / D(2)),
    pscale(pmul(p1, pmul(p2, pmul(p3, p12))), sinA * D(1)),
    pscale(pmul(p1, pmul(p2, pmul(p4, p11))), sinA * D(1)),
    pscale(pmul(p1, pmul(p2, pmul(p5, p10))), sinA * D(1)),
    pscale(pmul(p1, pmul(p2, pmul(p6, p9))), sinA * D(1)),
    pscale(pmul(p1, pmul(p2, pmul(p7, p8))), sinA * D(1)),
    pscale(pmul(p1, pmul(p3_2, p11)), sinA * D(1) / D(2)),
    pscale(pmul(p1, pmul(p3, pmul(p4, p10))), sinA * D(1)),
    pscale(pmul(p1, pmul(p3, pmul(p5, p9))), sinA * D(1)),
    pscale(pmul(p1, pmul(p3, pmul(p6, p8))), sinA * D(1)),
    pscale(pmul(p1, pmul(p3, p7_2)), sinA * D(1) / D(2)),
    pscale(pmul(p1, pmul(p4_2, p9)), sinA * D(1) / D(2)),
    pscale(pmul(p1, pmul(p4, pmul(p5, p8))), sinA * D(1)),
    pscale(pmul(p1, pmul(p4, pmul(p6, p7))), sinA * D(1)),
    pscale(pmul(p1, pmul(p5_2, p7)), sinA * D(1) / D(2)),
    pscale(pmul(p1, pmul(p5, p6_2)), sinA * D(1) / D(2)),
    pscale(pmul(p2_3, p12), sinA * D(1) / D(6)),
    pscale(pmul(p2_2, pmul(p3, p11)), sinA * D(1) / D(2)),
    pscale(pmul(p2_2, pmul(p4, p10)), sinA * D(1) / D(2)),
    pscale(pmul(p2_2, pmul(p5, p9)), sinA * D(1) / D(2)),
    pscale(pmul(p2_2, pmul(p6, p8)), sinA * D(1) / D(2)),
    pscale(pmul(p2_2, p7_2), sinA * D(1) / D(4)),
    pscale(pmul(p2, pmul(p3_2, p10)), sinA * D(1) / D(2)),
    pscale(pmul(p2, pmul(p3, pmul(p4, p9))), sinA * D(1)),
    pscale(pmul(p2, pmul(p3, pmul(p5, p8))), sinA * D(1)),
    pscale(pmul(p2, pmul(p3, pmul(p6, p7))), sinA * D(1)),
    pscale(pmul(p2, pmul(p4_2, p8)), sinA * D(1) / D(2)),
    pscale(pmul(p2, pmul(p4, pmul(p5, p7))), sinA * D(1)),
    pscale(pmul(p2, pmul(p4, p6_2)), sinA * D(1) / D(2)),
    pscale(pmul(p2, pmul(p5_2, p6)), sinA * D(1) / D(2)),
    pscale(pmul(p3_3, p9), sinA * D(1) / D(6)),
    pscale(pmul(p3_2, pmul(p4, p8)), sinA * D(1) / D(2)),
    pscale(pmul(p3_2, pmul(p5, p7)), sinA * D(1) / D(2)),
    pscale(pmul(p3_2, p6_2), sinA * D(1) / D(4)),
    pscale(pmul(p3, pmul(p4_2, p7)), sinA * D(1) / D(2)),
    pscale(pmul(p3, pmul(p4, pmul(p5, p6))), sinA * D(1)),
    pscale(pmul(p3, p5_3), sinA * D(1) / D(6)),
    pscale(pmul(p4_3, p6), sinA * D(1) / D(6)),
    pscale(pmul(p4_2, p5_2), sinA * D(1) / D(4)),
    pscale(pmul(p1_5, p13), sinA * D(-1) / D(120)),
    pscale(pmul(p1_4, pmul(p2, p12)), sinA * D(-1) / D(24)),
    pscale(pmul(p1_4, pmul(p3, p11)), sinA * D(-1) / D(24)),
    pscale(pmul(p1_4, pmul(p4, p10)), sinA * D(-1) / D(24)),
    pscale(pmul(p1_4, pmul(p5, p9)), sinA * D(-1) / D(24)),
    pscale(pmul(p1_4, pmul(p6, p8)), sinA * D(-1) / D(24)),
    pscale(pmul(p1_4, p7_2), sinA * D(-1) / D(48)),
    pscale(pmul(p1_3, pmul(p2_2, p11)), sinA * D(-1) / D(12)),
    pscale(pmul(p1_3, pmul(p2, pmul(p3, p10))), sinA * D(-1) / D(6)),
    pscale(pmul(p1_3, pmul(p2, pmul(p4, p9))), sinA * D(-1) / D(6)),
    pscale(pmul(p1_3, pmul(p2, pmul(p5, p8))), sinA * D(-1) / D(6)),
    pscale(pmul(p1_3, pmul(p2, pmul(p6, p7))), sinA * D(-1) / D(6)),
    pscale(pmul(p1_3, pmul(p3_2, p9)), sinA * D(-1) / D(12)),
    pscale(pmul(p1_3, pmul(p3, pmul(p4, p8))), sinA * D(-1) / D(6)),
    pscale(pmul(p1_3, pmul(p3, pmul(p5, p7))), sinA * D(-1) / D(6)),
    pscale(pmul(p1_3, pmul(p3, p6_2)), sinA * D(-1) / D(12)),
    pscale(pmul(p1_3, pmul(p4_2, p7)), sinA * D(-1) / D(12)),
    pscale(pmul(p1_3, pmul(p4, pmul(p5, p6))), sinA * D(-1) / D(6)),
    pscale(pmul(p1_3, p5_3), sinA * D(-1) / D(36)),
    pscale(pmul(p1_2, pmul(p2_3, p10)), sinA * D(-1) / D(12)),
    pscale(pmul(p1_2, pmul(p2_2, pmul(p3, p9))), sinA * D(-1) / D(4)),
    pscale(pmul(p1_2, pmul(p2_2, pmul(p4, p8))), sinA * D(-1) / D(4)),
    pscale(pmul(p1_2, pmul(p2_2, pmul(p5, p7))), sinA * D(-1) / D(4)),
    pscale(pmul(p1_2, pmul(p2_2, p6_2)), sinA * D(-1) / D(8)),
    pscale(pmul(p1_2, pmul(p2, pmul(p3_2, p8))), sinA * D(-1) / D(4)),
    pscale(pmul(p1_2, pmul(p2, pmul(p3, pmul(p4, p7)))), sinA * D(-1) / D(2)),
    pscale(pmul(p1_2, pmul(p2, pmul(p3, pmul(p5, p6)))), sinA * D(-1) / D(2)),
    pscale(pmul(p1_2, pmul(p2, pmul(p4_2, p6))), sinA * D(-1) / D(4)),
    pscale(pmul(p1_2, pmul(p2, pmul(p4, p5_2))), sinA * D(-1) / D(4)),
    pscale(pmul(p1_2, pmul(p3_3, p7)), sinA * D(-1) / D(12)),
    pscale(pmul(p1_2, pmul(p3_2, pmul(p4, p6))), sinA * D(-1) / D(4)),
    pscale(pmul(p1_2, pmul(p3_2, p5_2)), sinA * D(-1) / D(8)),
    pscale(pmul(p1_2, pmul(p3, pmul(p4_2, p5))), sinA * D(-1) / D(4)),
    pscale(pmul(p1_2, p4_4), sinA * D(-1) / D(48)),
    pscale(pmul(p1, pmul(p2_4, p9)), sinA * D(-1) / D(24)),
    pscale(pmul(p1, pmul(p2_3, pmul(p3, p8))), sinA * D(-1) / D(6)),
    pscale(pmul(p1, pmul(p2_3, pmul(p4, p7))), sinA * D(-1) / D(6)),
    pscale(pmul(p1, pmul(p2_3, pmul(p5, p6))), sinA * D(-1) / D(6)),
    pscale(pmul(p1, pmul(p2_2, pmul(p3_2, p7))), sinA * D(-1) / D(4)),
    pscale(pmul(p1, pmul(p2_2, pmul(p3, pmul(p4, p6)))), sinA * D(-1) / D(2)),
    pscale(pmul(p1, pmul(p2_2, pmul(p3, p5_2))), sinA * D(-1) / D(4)),
    pscale(pmul(p1, pmul(p2_2, pmul(p4_2, p5))), sinA * D(-1) / D(4)),
    pscale(pmul(p1, pmul(p2, pmul(p3_3, p6))), sinA * D(-1) / D(6)),
    pscale(pmul(p1, pmul(p2, pmul(p3_2, pmul(p4, p5)))), sinA * D(-1) / D(2)),
    pscale(pmul(p1, pmul(p2, pmul(p3, p4_3))), sinA * D(-1) / D(6)),
    pscale(pmul(p1, pmul(p3_4, p5)), sinA * D(-1) / D(24)),
    pscale(pmul(p1, pmul(p3_3, p4_2)), sinA * D(-1) / D(12)),
    pscale(pmul(p2_5, p8), sinA * D(-1) / D(120)),
    pscale(pmul(p2_4, pmul(p3, p7)), sinA * D(-1) / D(24)),
    pscale(pmul(p2_4, pmul(p4, p6)), sinA * D(-1) / D(24)),
    pscale(pmul(p2_4, p5_2), sinA * D(-1) / D(48)),
    pscale(pmul(p2_3, pmul(p3_2, p6)), sinA * D(-1) / D(12)),
    pscale(pmul(p2_3, pmul(p3, pmul(p4, p5))), sinA * D(-1) / D(6)),
    pscale(pmul(p2_3, p4_3), sinA * D(-1) / D(36)),
    pscale(pmul(p2_2, pmul(p3_3, p5)), sinA * D(-1) / D(12)),
    pscale(pmul(p2_2, pmul(p3_2, p4_2)), sinA * D(-1) / D(8)),
    pscale(pmul(p2, pmul(p3_4, p4)), sinA * D(-1) / D(24)),
    pscale(p3_6, sinA * D(-1) / D(720)),
    pscale(pmul(p1_7, p11), sinA * D(1) / D(5040)),
    pscale(pmul(p1_6, pmul(p2, p10)), sinA * D(1) / D(720)),
    pscale(pmul(p1_6, pmul(p3, p9)), sinA * D(1) / D(720)),
    pscale(pmul(p1_6, pmul(p4, p8)), sinA * D(1) / D(720)),
    pscale(pmul(p1_6, pmul(p5, p7)), sinA * D(1) / D(720)),
    pscale(pmul(p1_6, p6_2), sinA * D(1) / D(1440)),
    pscale(pmul(p1_5, pmul(p2_2, p9)), sinA * D(1) / D(240)),
    pscale(pmul(p1_5, pmul(p2, pmul(p3, p8))), sinA * D(1) / D(120)),
    pscale(pmul(p1_5, pmul(p2, pmul(p4, p7))), sinA * D(1) / D(120)),
    pscale(pmul(p1_5, pmul(p2, pmul(p5, p6))), sinA * D(1) / D(120)),
    pscale(pmul(p1_5, pmul(p3_2, p7)), sinA * D(1) / D(240)),
    pscale(pmul(p1_5, pmul(p3, pmul(p4, p6))), sinA * D(1) / D(120)),
    pscale(pmul(p1_5, pmul(p3, p5_2)), sinA * D(1) / D(240)),
    pscale(pmul(p1_5, pmul(p4_2, p5)), sinA * D(1) / D(240)),
    pscale(pmul(p1_4, pmul(p2_3, p8)), sinA * D(1) / D(144)),
    pscale(pmul(p1_4, pmul(p2_2, pmul(p3, p7))), sinA * D(1) / D(48)),
    pscale(pmul(p1_4, pmul(p2_2, pmul(p4, p6))), sinA * D(1) / D(48)),
    pscale(pmul(p1_4, pmul(p2_2, p5_2)), sinA * D(1) / D(96)),
    pscale(pmul(p1_4, pmul(p2, pmul(p3_2, p6))), sinA * D(1) / D(48)),
    pscale(pmul(p1_4, pmul(p2, pmul(p3, pmul(p4, p5)))), sinA * D(1) / D(24)),
    pscale(pmul(p1_4, pmul(p2, p4_3)), sinA * D(1) / D(144)),
    pscale(pmul(p1_4, pmul(p3_3, p5)), sinA * D(1) / D(144)),
    pscale(pmul(p1_4, pmul(p3_2, p4_2)), sinA * D(1) / D(96)),
    pscale(pmul(p1_3, pmul(p2_4, p7)), sinA * D(1) / D(144)),
    pscale(pmul(p1_3, pmul(p2_3, pmul(p3, p6))), sinA * D(1) / D(36)),
    pscale(pmul(p1_3, pmul(p2_3, pmul(p4, p5))), sinA * D(1) / D(36)),
    pscale(pmul(p1_3, pmul(p2_2, pmul(p3_2, p5))), sinA * D(1) / D(24)),
    pscale(pmul(p1_3, pmul(p2_2, pmul(p3, p4_2))), sinA * D(1) / D(24)),
    pscale(pmul(p1_3, pmul(p2, pmul(p3_3, p4))), sinA * D(1) / D(36)),
    pscale(pmul(p1_3, p3_5), sinA * D(1) / D(720)),
    pscale(pmul(p1_2, pmul(p2_5, p6)), sinA * D(1) / D(240)),
    pscale(pmul(p1_2, pmul(p2_4, pmul(p3, p5))), sinA * D(1) / D(48)),
    pscale(pmul(p1_2, pmul(p2_4, p4_2)), sinA * D(1) / D(96)),
    pscale(pmul(p1_2, pmul(p2_3, pmul(p3_2, p4))), sinA * D(1) / D(24)),
    pscale(pmul(p1_2, pmul(p2_2, p3_4)), sinA * D(1) / D(96)),
    pscale(pmul(p1, pmul(p2_6, p5)), sinA * D(1) / D(720)),
    pscale(pmul(p1, pmul(p2_5, pmul(p3, p4))), sinA * D(1) / D(120)),
    pscale(pmul(p1, pmul(p2_4, p3_3)), sinA * D(1) / D(144)),
    pscale(pmul(p2_7, p4), sinA * D(1) / D(5040)),
    pscale(pmul(p2_6, p3_2), sinA * D(1) / D(1440)),
    pscale(pmul(p1_9, p9), sinA * D(-1) / D(362880)),
    pscale(pmul(p1_8, pmul(p2, p8)), sinA * D(-1) / D(40320)),
    pscale(pmul(p1_8, pmul(p3, p7)), sinA * D(-1) / D(40320)),
    pscale(pmul(p1_8, pmul(p4, p6)), sinA * D(-1) / D(40320)),
    pscale(pmul(p1_8, p5_2), sinA * D(-1) / D(80640)),
    pscale(pmul(p1_7, pmul(p2_2, p7)), sinA * D(-1) / D(10080)),
    pscale(pmul(p1_7, pmul(p2, pmul(p3, p6))), sinA * D(-1) / D(5040)),
    pscale(pmul(p1_7, pmul(p2, pmul(p4, p5))), sinA * D(-1) / D(5040)),
    pscale(pmul(p1_7, pmul(p3_2, p5)), sinA * D(-1) / D(10080)),
    pscale(pmul(p1_7, pmul(p3, p4_2)), sinA * D(-1) / D(10080)),
    pscale(pmul(p1_6, pmul(p2_3, p6)), sinA * D(-1) / D(4320)),
    pscale(pmul(p1_6, pmul(p2_2, pmul(p3, p5))), sinA * D(-1) / D(1440)),
    pscale(pmul(p1_6, pmul(p2_2, p4_2)), sinA * D(-1) / D(2880)),
    pscale(pmul(p1_6, pmul(p2, pmul(p3_2, p4))), sinA * D(-1) / D(1440)),
    pscale(pmul(p1_6, p3_4), sinA * D(-1) / D(17280)),
    pscale(pmul(p1_5, pmul(p2_4, p5)), sinA * D(-1) / D(2880)),
    pscale(pmul(p1_5, pmul(p2_3, pmul(p3, p4))), sinA * D(-1) / D(720)),
    pscale(pmul(p1_5, pmul(p2_2, p3_3)), sinA * D(-1) / D(1440)),
    pscale(pmul(p1_4, pmul(p2_5, p4)), sinA * D(-1) / D(2880)),
    pscale(pmul(p1_4, pmul(p2_4, p3_2)), sinA * D(-1) / D(1152)),
    pscale(pmul(p1_3, pmul(p2_6, p3)), sinA * D(-1) / D(4320)),
    pscale(pmul(p1_2, p2_8), sinA * D(-1) / D(80640)),
    pscale(pmul(p1_11, p7), sinA * D(1) / D(39916800)),
    pscale(pmul(p1_10, pmul(p2, p6)), sinA * D(1) / D(3628800)),
    pscale(pmul(p1_10, pmul(p3, p5)), sinA * D(1) / D(3628800)),
    pscale(pmul(p1_10, p4_2), sinA * D(1) / D(7257600)),
    pscale(pmul(p1_9, pmul(p2_2, p5)), sinA * D(1) / D(725760)),
    pscale(pmul(p1_9, pmul(p2, pmul(p3, p4))), sinA * D(1) / D(362880)),
    pscale(pmul(p1_9, p3_3), sinA * D(1) / D(2177280)),
    pscale(pmul(p1_8, pmul(p2_3, p4)), sinA * D(1) / D(241920)),
    pscale(pmul(p1_8, pmul(p2_2, p3_2)), sinA * D(1) / D(161280)),
    pscale(pmul(p1_7, pmul(p2_4, p3)), sinA * D(1) / D(120960)),
    pscale(pmul(p1_6, p2_6), sinA * D(1) / D(518400)),
    pscale(pmul(p1_13, p5), sinA * D(-1) / D(6227020800)),
    pscale(pmul(p1_12, pmul(p2, p4)), sinA * D(-1) / D(479001600)),
    pscale(pmul(p1_12, p3_2), sinA * D(-1) / D(958003200)),
    pscale(pmul(p1_11, pmul(p2_2, p3)), sinA * D(-1) / D(79833600)),
    pscale(pmul(p1_10, p2_4), sinA * D(-1) / D(87091200)),
    pscale(pmul(p1_15, p3), sinA * D(1) / D(1307674368000)),
    pscale(pmul(p1_14, p2_2), sinA * D(1) / D(174356582400)),
    pscale(p1_18, sinA * D(-1) / D(6402373705728000)),
    pscale(pmul(p1_2, p16), cosA * D(-1) / D(2)),
    pscale(pmul(p1, pmul(p2, p15)), cosA * D(-1)),
    pscale(pmul(p1, pmul(p3, p14)), cosA * D(-1)),
    pscale(pmul(p1, pmul(p4, p13)), cosA * D(-1)),
    pscale(pmul(p1, pmul(p5, p12)), cosA * D(-1)),
    pscale(pmul(p1, pmul(p6, p11)), cosA * D(-1)),
    pscale(pmul(p1, pmul(p7, p10)), cosA * D(-1)),
    pscale(pmul(p1, pmul(p8, p9)), cosA * D(-1)),
    pscale(pmul(p2_2, p14), cosA * D(-1) / D(2)),
    pscale(pmul(p2, pmul(p3, p13)), cosA * D(-1)),
    pscale(pmul(p2, pmul(p4, p12)), cosA * D(-1)),
    pscale(pmul(p2, pmul(p5, p11)), cosA * D(-1)),
    pscale(pmul(p2, pmul(p6, p10)), cosA * D(-1)),
    pscale(pmul(p2, pmul(p7, p9)), cosA * D(-1)),
    pscale(pmul(p2, p8_2), cosA * D(-1) / D(2)),
    pscale(pmul(p3_2, p12), cosA * D(-1) / D(2)),
    pscale(pmul(p3, pmul(p4, p11)), cosA * D(-1)),
    pscale(pmul(p3, pmul(p5, p10)), cosA * D(-1)),
    pscale(pmul(p3, pmul(p6, p9)), cosA * D(-1)),
    pscale(pmul(p3, pmul(p7, p8)), cosA * D(-1)),
    pscale(pmul(p4_2, p10), cosA * D(-1) / D(2)),
    pscale(pmul(p4, pmul(p5, p9)), cosA * D(-1)),
    pscale(pmul(p4, pmul(p6, p8)), cosA * D(-1)),
    pscale(pmul(p4, p7_2), cosA * D(-1) / D(2)),
    pscale(pmul(p5_2, p8), cosA * D(-1) / D(2)),
    pscale(pmul(p5, pmul(p6, p7)), cosA * D(-1)),
    pscale(p6_3, cosA * D(-1) / D(6)),
    pscale(pmul(p1_4, p14), cosA * D(1) / D(24)),
    pscale(pmul(p1_3, pmul(p2, p13)), cosA * D(1) / D(6)),
    pscale(pmul(p1_3, pmul(p3, p12)), cosA * D(1) / D(6)),
    pscale(pmul(p1_3, pmul(p4, p11)), cosA * D(1) / D(6)),
    pscale(pmul(p1_3, pmul(p5, p10)), cosA * D(1) / D(6)),
    pscale(pmul(p1_3, pmul(p6, p9)), cosA * D(1) / D(6)),
    pscale(pmul(p1_3, pmul(p7, p8)), cosA * D(1) / D(6)),
    pscale(pmul(p1_2, pmul(p2_2, p12)), cosA * D(1) / D(4)),
    pscale(pmul(p1_2, pmul(p2, pmul(p3, p11))), cosA * D(1) / D(2)),
    pscale(pmul(p1_2, pmul(p2, pmul(p4, p10))), cosA * D(1) / D(2)),
    pscale(pmul(p1_2, pmul(p2, pmul(p5, p9))), cosA * D(1) / D(2)),
    pscale(pmul(p1_2, pmul(p2, pmul(p6, p8))), cosA * D(1) / D(2)),
    pscale(pmul(p1_2, pmul(p2, p7_2)), cosA * D(1) / D(4)),
    pscale(pmul(p1_2, pmul(p3_2, p10)), cosA * D(1) / D(4)),
    pscale(pmul(p1_2, pmul(p3, pmul(p4, p9))), cosA * D(1) / D(2)),
    pscale(pmul(p1_2, pmul(p3, pmul(p5, p8))), cosA * D(1) / D(2)),
    pscale(pmul(p1_2, pmul(p3, pmul(p6, p7))), cosA * D(1) / D(2)),
    pscale(pmul(p1_2, pmul(p4_2, p8)), cosA * D(1) / D(4)),
    pscale(pmul(p1_2, pmul(p4, pmul(p5, p7))), cosA * D(1) / D(2)),
    pscale(pmul(p1_2, pmul(p4, p6_2)), cosA * D(1) / D(4)),
    pscale(pmul(p1_2, pmul(p5_2, p6)), cosA * D(1) / D(4)),
    pscale(pmul(p1, pmul(p2_3, p11)), cosA * D(1) / D(6)),
    pscale(pmul(p1, pmul(p2_2, pmul(p3, p10))), cosA * D(1) / D(2)),
    pscale(pmul(p1, pmul(p2_2, pmul(p4, p9))), cosA * D(1) / D(2)),
    pscale(pmul(p1, pmul(p2_2, pmul(p5, p8))), cosA * D(1) / D(2)),
    pscale(pmul(p1, pmul(p2_2, pmul(p6, p7))), cosA * D(1) / D(2)),
    pscale(pmul(p1, pmul(p2, pmul(p3_2, p9))), cosA * D(1) / D(2)),
    pscale(pmul(p1, pmul(p2, pmul(p3, pmul(p4, p8)))), cosA * D(1)),
    pscale(pmul(p1, pmul(p2, pmul(p3, pmul(p5, p7)))), cosA * D(1)),
    pscale(pmul(p1, pmul(p2, pmul(p3, p6_2))), cosA * D(1) / D(2)),
    pscale(pmul(p1, pmul(p2, pmul(p4_2, p7))), cosA * D(1) / D(2)),
    pscale(pmul(p1, pmul(p2, pmul(p4, pmul(p5, p6)))), cosA * D(1)),
    pscale(pmul(p1, pmul(p2, p5_3)), cosA * D(1) / D(6)),
    pscale(pmul(p1, pmul(p3_3, p8)), cosA * D(1) / D(6)),
    pscale(pmul(p1, pmul(p3_2, pmul(p4, p7))), cosA * D(1) / D(2)),
    pscale(pmul(p1, pmul(p3_2, pmul(p5, p6))), cosA * D(1) / D(2)),
    pscale(pmul(p1, pmul(p3, pmul(p4_2, p6))), cosA * D(1) / D(2)),
    pscale(pmul(p1, pmul(p3, pmul(p4, p5_2))), cosA * D(1) / D(2)),
    pscale(pmul(p1, pmul(p4_3, p5)), cosA * D(1) / D(6)),
    pscale(pmul(p2_4, p10), cosA * D(1) / D(24)),
    pscale(pmul(p2_3, pmul(p3, p9)), cosA * D(1) / D(6)),
    pscale(pmul(p2_3, pmul(p4, p8)), cosA * D(1) / D(6)),
    pscale(pmul(p2_3, pmul(p5, p7)), cosA * D(1) / D(6)),
    pscale(pmul(p2_3, p6_2), cosA * D(1) / D(12)),
    pscale(pmul(p2_2, pmul(p3_2, p8)), cosA * D(1) / D(4)),
    pscale(pmul(p2_2, pmul(p3, pmul(p4, p7))), cosA * D(1) / D(2)),
    pscale(pmul(p2_2, pmul(p3, pmul(p5, p6))), cosA * D(1) / D(2)),
    pscale(pmul(p2_2, pmul(p4_2, p6)), cosA * D(1) / D(4)),
    pscale(pmul(p2_2, pmul(p4, p5_2)), cosA * D(1) / D(4)),
    pscale(pmul(p2, pmul(p3_3, p7)), cosA * D(1) / D(6)),
    pscale(pmul(p2, pmul(p3_2, pmul(p4, p6))), cosA * D(1) / D(2)),
    pscale(pmul(p2, pmul(p3_2, p5_2)), cosA * D(1) / D(4)),
    pscale(pmul(p2, pmul(p3, pmul(p4_2, p5))), cosA * D(1) / D(2)),
    pscale(pmul(p2, p4_4), cosA * D(1) / D(24)),
    pscale(pmul(p3_4, p6), cosA * D(1) / D(24)),
    pscale(pmul(p3_3, pmul(p4, p5)), cosA * D(1) / D(6)),
    pscale(pmul(p3_2, p4_3), cosA * D(1) / D(12)),
    pscale(pmul(p1_6, p12), cosA * D(-1) / D(720)),
    pscale(pmul(p1_5, pmul(p2, p11)), cosA * D(-1) / D(120)),
    pscale(pmul(p1_5, pmul(p3, p10)), cosA * D(-1) / D(120)),
    pscale(pmul(p1_5, pmul(p4, p9)), cosA * D(-1) / D(120)),
    pscale(pmul(p1_5, pmul(p5, p8)), cosA * D(-1) / D(120)),
    pscale(pmul(p1_5, pmul(p6, p7)), cosA * D(-1) / D(120)),
    pscale(pmul(p1_4, pmul(p2_2, p10)), cosA * D(-1) / D(48)),
    pscale(pmul(p1_4, pmul(p2, pmul(p3, p9))), cosA * D(-1) / D(24)),
    pscale(pmul(p1_4, pmul(p2, pmul(p4, p8))), cosA * D(-1) / D(24)),
    pscale(pmul(p1_4, pmul(p2, pmul(p5, p7))), cosA * D(-1) / D(24)),
    pscale(pmul(p1_4, pmul(p2, p6_2)), cosA * D(-1) / D(48)),
    pscale(pmul(p1_4, pmul(p3_2, p8)), cosA * D(-1) / D(48)),
    pscale(pmul(p1_4, pmul(p3, pmul(p4, p7))), cosA * D(-1) / D(24)),
    pscale(pmul(p1_4, pmul(p3, pmul(p5, p6))), cosA * D(-1) / D(24)),
    pscale(pmul(p1_4, pmul(p4_2, p6)), cosA * D(-1) / D(48)),
    pscale(pmul(p1_4, pmul(p4, p5_2)), cosA * D(-1) / D(48)),
    pscale(pmul(p1_3, pmul(p2_3, p9)), cosA * D(-1) / D(36)),
    pscale(pmul(p1_3, pmul(p2_2, pmul(p3, p8))), cosA * D(-1) / D(12)),
    pscale(pmul(p1_3, pmul(p2_2, pmul(p4, p7))), cosA * D(-1) / D(12)),
    pscale(pmul(p1_3, pmul(p2_2, pmul(p5, p6))), cosA * D(-1) / D(12)),
    pscale(pmul(p1_3, pmul(p2, pmul(p3_2, p7))), cosA * D(-1) / D(12)),
    pscale(pmul(p1_3, pmul(p2, pmul(p3, pmul(p4, p6)))), cosA * D(-1) / D(6)),
    pscale(pmul(p1_3, pmul(p2, pmul(p3, p5_2))), cosA * D(-1) / D(12)),
    pscale(pmul(p1_3, pmul(p2, pmul(p4_2, p5))), cosA * D(-1) / D(12)),
    pscale(pmul(p1_3, pmul(p3_3, p6)), cosA * D(-1) / D(36)),
    pscale(pmul(p1_3, pmul(p3_2, pmul(p4, p5))), cosA * D(-1) / D(12)),
    pscale(pmul(p1_3, pmul(p3, p4_3)), cosA * D(-1) / D(36)),
    pscale(pmul(p1_2, pmul(p2_4, p8)), cosA * D(-1) / D(48)),
    pscale(pmul(p1_2, pmul(p2_3, pmul(p3, p7))), cosA * D(-1) / D(12)),
    pscale(pmul(p1_2, pmul(p2_3, pmul(p4, p6))), cosA * D(-1) / D(12)),
    pscale(pmul(p1_2, pmul(p2_3, p5_2)), cosA * D(-1) / D(24)),
    pscale(pmul(p1_2, pmul(p2_2, pmul(p3_2, p6))), cosA * D(-1) / D(8)),
    pscale(pmul(p1_2, pmul(p2_2, pmul(p3, pmul(p4, p5)))), cosA * D(-1) / D(4)),
    pscale(pmul(p1_2, pmul(p2_2, p4_3)), cosA * D(-1) / D(24)),
    pscale(pmul(p1_2, pmul(p2, pmul(p3_3, p5))), cosA * D(-1) / D(12)),
    pscale(pmul(p1_2, pmul(p2, pmul(p3_2, p4_2))), cosA * D(-1) / D(8)),
    pscale(pmul(p1_2, pmul(p3_4, p4)), cosA * D(-1) / D(48)),
    pscale(pmul(p1, pmul(p2_5, p7)), cosA * D(-1) / D(120)),
    pscale(pmul(p1, pmul(p2_4, pmul(p3, p6))), cosA * D(-1) / D(24)),
    pscale(pmul(p1, pmul(p2_4, pmul(p4, p5))), cosA * D(-1) / D(24)),
    pscale(pmul(p1, pmul(p2_3, pmul(p3_2, p5))), cosA * D(-1) / D(12)),
    pscale(pmul(p1, pmul(p2_3, pmul(p3, p4_2))), cosA * D(-1) / D(12)),
    pscale(pmul(p1, pmul(p2_2, pmul(p3_3, p4))), cosA * D(-1) / D(12)),
    pscale(pmul(p1, pmul(p2, p3_5)), cosA * D(-1) / D(120)),
    pscale(pmul(p2_6, p6), cosA * D(-1) / D(720)),
    pscale(pmul(p2_5, pmul(p3, p5)), cosA * D(-1) / D(120)),
    pscale(pmul(p2_5, p4_2), cosA * D(-1) / D(240)),
    pscale(pmul(p2_4, pmul(p3_2, p4)), cosA * D(-1) / D(48)),
    pscale(pmul(p2_3, p3_4), cosA * D(-1) / D(144)),
    pscale(pmul(p1_8, p10), cosA * D(1) / D(40320)),
    pscale(pmul(p1_7, pmul(p2, p9)), cosA * D(1) / D(5040)),
    pscale(pmul(p1_7, pmul(p3, p8)), cosA * D(1) / D(5040)),
    pscale(pmul(p1_7, pmul(p4, p7)), cosA * D(1) / D(5040)),
    pscale(pmul(p1_7, pmul(p5, p6)), cosA * D(1) / D(5040)),
    pscale(pmul(p1_6, pmul(p2_2, p8)), cosA * D(1) / D(1440)),
    pscale(pmul(p1_6, pmul(p2, pmul(p3, p7))), cosA * D(1) / D(720)),
    pscale(pmul(p1_6, pmul(p2, pmul(p4, p6))), cosA * D(1) / D(720)),
    pscale(pmul(p1_6, pmul(p2, p5_2)), cosA * D(1) / D(1440)),
    pscale(pmul(p1_6, pmul(p3_2, p6)), cosA * D(1) / D(1440)),
    pscale(pmul(p1_6, pmul(p3, pmul(p4, p5))), cosA * D(1) / D(720)),
    pscale(pmul(p1_6, p4_3), cosA * D(1) / D(4320)),
    pscale(pmul(p1_5, pmul(p2_3, p7)), cosA * D(1) / D(720)),
    pscale(pmul(p1_5, pmul(p2_2, pmul(p3, p6))), cosA * D(1) / D(240)),
    pscale(pmul(p1_5, pmul(p2_2, pmul(p4, p5))), cosA * D(1) / D(240)),
    pscale(pmul(p1_5, pmul(p2, pmul(p3_2, p5))), cosA * D(1) / D(240)),
    pscale(pmul(p1_5, pmul(p2, pmul(p3, p4_2))), cosA * D(1) / D(240)),
    pscale(pmul(p1_5, pmul(p3_3, p4)), cosA * D(1) / D(720)),
    pscale(pmul(p1_4, pmul(p2_4, p6)), cosA * D(1) / D(576)),
    pscale(pmul(p1_4, pmul(p2_3, pmul(p3, p5))), cosA * D(1) / D(144)),
    pscale(pmul(p1_4, pmul(p2_3, p4_2)), cosA * D(1) / D(288)),
    pscale(pmul(p1_4, pmul(p2_2, pmul(p3_2, p4))), cosA * D(1) / D(96)),
    pscale(pmul(p1_4, pmul(p2, p3_4)), cosA * D(1) / D(576)),
    pscale(pmul(p1_3, pmul(p2_5, p5)), cosA * D(1) / D(720)),
    pscale(pmul(p1_3, pmul(p2_4, pmul(p3, p4))), cosA * D(1) / D(144)),
    pscale(pmul(p1_3, pmul(p2_3, p3_3)), cosA * D(1) / D(216)),
    pscale(pmul(p1_2, pmul(p2_6, p4)), cosA * D(1) / D(1440)),
    pscale(pmul(p1_2, pmul(p2_5, p3_2)), cosA * D(1) / D(480)),
    pscale(pmul(p1, pmul(p2_7, p3)), cosA * D(1) / D(5040)),
    pscale(p2_9, cosA * D(1) / D(362880)),
    pscale(pmul(p1_10, p8), cosA * D(-1) / D(3628800)),
    pscale(pmul(p1_9, pmul(p2, p7)), cosA * D(-1) / D(362880)),
    pscale(pmul(p1_9, pmul(p3, p6)), cosA * D(-1) / D(362880)),
    pscale(pmul(p1_9, pmul(p4, p5)), cosA * D(-1) / D(362880)),
    pscale(pmul(p1_8, pmul(p2_2, p6)), cosA * D(-1) / D(80640)),
    pscale(pmul(p1_8, pmul(p2, pmul(p3, p5))), cosA * D(-1) / D(40320)),
    pscale(pmul(p1_8, pmul(p2, p4_2)), cosA * D(-1) / D(80640)),
    pscale(pmul(p1_8, pmul(p3_2, p4)), cosA * D(-1) / D(80640)),
    pscale(pmul(p1_7, pmul(p2_3, p5)), cosA * D(-1) / D(30240)),
    pscale(pmul(p1_7, pmul(p2_2, pmul(p3, p4))), cosA * D(-1) / D(10080)),
    pscale(pmul(p1_7, pmul(p2, p3_3)), cosA * D(-1) / D(30240)),
    pscale(pmul(p1_6, pmul(p2_4, p4)), cosA * D(-1) / D(17280)),
    pscale(pmul(p1_6, pmul(p2_3, p3_2)), cosA * D(-1) / D(8640)),
    pscale(pmul(p1_5, pmul(p2_5, p3)), cosA * D(-1) / D(14400)),
    pscale(pmul(p1_4, p2_7), cosA * D(-1) / D(120960)),
    pscale(pmul(p1_12, p6), cosA * D(1) / D(479001600)),
    pscale(pmul(p1_11, pmul(p2, p5)), cosA * D(1) / D(39916800)),
    pscale(pmul(p1_11, pmul(p3, p4)), cosA * D(1) / D(39916800)),
    pscale(pmul(p1_10, pmul(p2_2, p4)), cosA * D(1) / D(7257600)),
    pscale(pmul(p1_10, pmul(p2, p3_2)), cosA * D(1) / D(7257600)),
    pscale(pmul(p1_9, pmul(p2_3, p3)), cosA * D(1) / D(2177280)),
    pscale(pmul(p1_8, p2_5), cosA * D(1) / D(4838400)),
    pscale(pmul(p1_14, p4), cosA * D(-1) / D(87178291200)),
    pscale(pmul(p1_13, pmul(p2, p3)), cosA * D(-1) / D(6227020800)),
    pscale(pmul(p1_12, p2_3), cosA * D(-1) / D(2874009600)),
    pscale(pmul(p1_16, p2), cosA * D(1) / D(20922789888000)),
)
b18 = padd(
    pscale(q18, cosB),   # [sin X]_18 m=1
    pscale(pmul(q1, q17), sinB * D(-1)),
    pscale(pmul(q2, q16), sinB * D(-1)),
    pscale(pmul(q3, q15), sinB * D(-1)),
    pscale(pmul(q4, q14), sinB * D(-1)),
    pscale(pmul(q5, q13), sinB * D(-1)),
    pscale(pmul(q6, q12), sinB * D(-1)),
    pscale(pmul(q7, q11), sinB * D(-1)),
    pscale(pmul(q8, q10), sinB * D(-1)),
    pscale(q9_2, sinB * D(-1) / D(2)),
    pscale(pmul(q1_3, q15), sinB * D(1) / D(6)),
    pscale(pmul(q1_2, pmul(q2, q14)), sinB * D(1) / D(2)),
    pscale(pmul(q1_2, pmul(q3, q13)), sinB * D(1) / D(2)),
    pscale(pmul(q1_2, pmul(q4, q12)), sinB * D(1) / D(2)),
    pscale(pmul(q1_2, pmul(q5, q11)), sinB * D(1) / D(2)),
    pscale(pmul(q1_2, pmul(q6, q10)), sinB * D(1) / D(2)),
    pscale(pmul(q1_2, pmul(q7, q9)), sinB * D(1) / D(2)),
    pscale(pmul(q1_2, q8_2), sinB * D(1) / D(4)),
    pscale(pmul(q1, pmul(q2_2, q13)), sinB * D(1) / D(2)),
    pscale(pmul(q1, pmul(q2, pmul(q3, q12))), sinB * D(1)),
    pscale(pmul(q1, pmul(q2, pmul(q4, q11))), sinB * D(1)),
    pscale(pmul(q1, pmul(q2, pmul(q5, q10))), sinB * D(1)),
    pscale(pmul(q1, pmul(q2, pmul(q6, q9))), sinB * D(1)),
    pscale(pmul(q1, pmul(q2, pmul(q7, q8))), sinB * D(1)),
    pscale(pmul(q1, pmul(q3_2, q11)), sinB * D(1) / D(2)),
    pscale(pmul(q1, pmul(q3, pmul(q4, q10))), sinB * D(1)),
    pscale(pmul(q1, pmul(q3, pmul(q5, q9))), sinB * D(1)),
    pscale(pmul(q1, pmul(q3, pmul(q6, q8))), sinB * D(1)),
    pscale(pmul(q1, pmul(q3, q7_2)), sinB * D(1) / D(2)),
    pscale(pmul(q1, pmul(q4_2, q9)), sinB * D(1) / D(2)),
    pscale(pmul(q1, pmul(q4, pmul(q5, q8))), sinB * D(1)),
    pscale(pmul(q1, pmul(q4, pmul(q6, q7))), sinB * D(1)),
    pscale(pmul(q1, pmul(q5_2, q7)), sinB * D(1) / D(2)),
    pscale(pmul(q1, pmul(q5, q6_2)), sinB * D(1) / D(2)),
    pscale(pmul(q2_3, q12), sinB * D(1) / D(6)),
    pscale(pmul(q2_2, pmul(q3, q11)), sinB * D(1) / D(2)),
    pscale(pmul(q2_2, pmul(q4, q10)), sinB * D(1) / D(2)),
    pscale(pmul(q2_2, pmul(q5, q9)), sinB * D(1) / D(2)),
    pscale(pmul(q2_2, pmul(q6, q8)), sinB * D(1) / D(2)),
    pscale(pmul(q2_2, q7_2), sinB * D(1) / D(4)),
    pscale(pmul(q2, pmul(q3_2, q10)), sinB * D(1) / D(2)),
    pscale(pmul(q2, pmul(q3, pmul(q4, q9))), sinB * D(1)),
    pscale(pmul(q2, pmul(q3, pmul(q5, q8))), sinB * D(1)),
    pscale(pmul(q2, pmul(q3, pmul(q6, q7))), sinB * D(1)),
    pscale(pmul(q2, pmul(q4_2, q8)), sinB * D(1) / D(2)),
    pscale(pmul(q2, pmul(q4, pmul(q5, q7))), sinB * D(1)),
    pscale(pmul(q2, pmul(q4, q6_2)), sinB * D(1) / D(2)),
    pscale(pmul(q2, pmul(q5_2, q6)), sinB * D(1) / D(2)),
    pscale(pmul(q3_3, q9), sinB * D(1) / D(6)),
    pscale(pmul(q3_2, pmul(q4, q8)), sinB * D(1) / D(2)),
    pscale(pmul(q3_2, pmul(q5, q7)), sinB * D(1) / D(2)),
    pscale(pmul(q3_2, q6_2), sinB * D(1) / D(4)),
    pscale(pmul(q3, pmul(q4_2, q7)), sinB * D(1) / D(2)),
    pscale(pmul(q3, pmul(q4, pmul(q5, q6))), sinB * D(1)),
    pscale(pmul(q3, q5_3), sinB * D(1) / D(6)),
    pscale(pmul(q4_3, q6), sinB * D(1) / D(6)),
    pscale(pmul(q4_2, q5_2), sinB * D(1) / D(4)),
    pscale(pmul(q1_5, q13), sinB * D(-1) / D(120)),
    pscale(pmul(q1_4, pmul(q2, q12)), sinB * D(-1) / D(24)),
    pscale(pmul(q1_4, pmul(q3, q11)), sinB * D(-1) / D(24)),
    pscale(pmul(q1_4, pmul(q4, q10)), sinB * D(-1) / D(24)),
    pscale(pmul(q1_4, pmul(q5, q9)), sinB * D(-1) / D(24)),
    pscale(pmul(q1_4, pmul(q6, q8)), sinB * D(-1) / D(24)),
    pscale(pmul(q1_4, q7_2), sinB * D(-1) / D(48)),
    pscale(pmul(q1_3, pmul(q2_2, q11)), sinB * D(-1) / D(12)),
    pscale(pmul(q1_3, pmul(q2, pmul(q3, q10))), sinB * D(-1) / D(6)),
    pscale(pmul(q1_3, pmul(q2, pmul(q4, q9))), sinB * D(-1) / D(6)),
    pscale(pmul(q1_3, pmul(q2, pmul(q5, q8))), sinB * D(-1) / D(6)),
    pscale(pmul(q1_3, pmul(q2, pmul(q6, q7))), sinB * D(-1) / D(6)),
    pscale(pmul(q1_3, pmul(q3_2, q9)), sinB * D(-1) / D(12)),
    pscale(pmul(q1_3, pmul(q3, pmul(q4, q8))), sinB * D(-1) / D(6)),
    pscale(pmul(q1_3, pmul(q3, pmul(q5, q7))), sinB * D(-1) / D(6)),
    pscale(pmul(q1_3, pmul(q3, q6_2)), sinB * D(-1) / D(12)),
    pscale(pmul(q1_3, pmul(q4_2, q7)), sinB * D(-1) / D(12)),
    pscale(pmul(q1_3, pmul(q4, pmul(q5, q6))), sinB * D(-1) / D(6)),
    pscale(pmul(q1_3, q5_3), sinB * D(-1) / D(36)),
    pscale(pmul(q1_2, pmul(q2_3, q10)), sinB * D(-1) / D(12)),
    pscale(pmul(q1_2, pmul(q2_2, pmul(q3, q9))), sinB * D(-1) / D(4)),
    pscale(pmul(q1_2, pmul(q2_2, pmul(q4, q8))), sinB * D(-1) / D(4)),
    pscale(pmul(q1_2, pmul(q2_2, pmul(q5, q7))), sinB * D(-1) / D(4)),
    pscale(pmul(q1_2, pmul(q2_2, q6_2)), sinB * D(-1) / D(8)),
    pscale(pmul(q1_2, pmul(q2, pmul(q3_2, q8))), sinB * D(-1) / D(4)),
    pscale(pmul(q1_2, pmul(q2, pmul(q3, pmul(q4, q7)))), sinB * D(-1) / D(2)),
    pscale(pmul(q1_2, pmul(q2, pmul(q3, pmul(q5, q6)))), sinB * D(-1) / D(2)),
    pscale(pmul(q1_2, pmul(q2, pmul(q4_2, q6))), sinB * D(-1) / D(4)),
    pscale(pmul(q1_2, pmul(q2, pmul(q4, q5_2))), sinB * D(-1) / D(4)),
    pscale(pmul(q1_2, pmul(q3_3, q7)), sinB * D(-1) / D(12)),
    pscale(pmul(q1_2, pmul(q3_2, pmul(q4, q6))), sinB * D(-1) / D(4)),
    pscale(pmul(q1_2, pmul(q3_2, q5_2)), sinB * D(-1) / D(8)),
    pscale(pmul(q1_2, pmul(q3, pmul(q4_2, q5))), sinB * D(-1) / D(4)),
    pscale(pmul(q1_2, q4_4), sinB * D(-1) / D(48)),
    pscale(pmul(q1, pmul(q2_4, q9)), sinB * D(-1) / D(24)),
    pscale(pmul(q1, pmul(q2_3, pmul(q3, q8))), sinB * D(-1) / D(6)),
    pscale(pmul(q1, pmul(q2_3, pmul(q4, q7))), sinB * D(-1) / D(6)),
    pscale(pmul(q1, pmul(q2_3, pmul(q5, q6))), sinB * D(-1) / D(6)),
    pscale(pmul(q1, pmul(q2_2, pmul(q3_2, q7))), sinB * D(-1) / D(4)),
    pscale(pmul(q1, pmul(q2_2, pmul(q3, pmul(q4, q6)))), sinB * D(-1) / D(2)),
    pscale(pmul(q1, pmul(q2_2, pmul(q3, q5_2))), sinB * D(-1) / D(4)),
    pscale(pmul(q1, pmul(q2_2, pmul(q4_2, q5))), sinB * D(-1) / D(4)),
    pscale(pmul(q1, pmul(q2, pmul(q3_3, q6))), sinB * D(-1) / D(6)),
    pscale(pmul(q1, pmul(q2, pmul(q3_2, pmul(q4, q5)))), sinB * D(-1) / D(2)),
    pscale(pmul(q1, pmul(q2, pmul(q3, q4_3))), sinB * D(-1) / D(6)),
    pscale(pmul(q1, pmul(q3_4, q5)), sinB * D(-1) / D(24)),
    pscale(pmul(q1, pmul(q3_3, q4_2)), sinB * D(-1) / D(12)),
    pscale(pmul(q2_5, q8), sinB * D(-1) / D(120)),
    pscale(pmul(q2_4, pmul(q3, q7)), sinB * D(-1) / D(24)),
    pscale(pmul(q2_4, pmul(q4, q6)), sinB * D(-1) / D(24)),
    pscale(pmul(q2_4, q5_2), sinB * D(-1) / D(48)),
    pscale(pmul(q2_3, pmul(q3_2, q6)), sinB * D(-1) / D(12)),
    pscale(pmul(q2_3, pmul(q3, pmul(q4, q5))), sinB * D(-1) / D(6)),
    pscale(pmul(q2_3, q4_3), sinB * D(-1) / D(36)),
    pscale(pmul(q2_2, pmul(q3_3, q5)), sinB * D(-1) / D(12)),
    pscale(pmul(q2_2, pmul(q3_2, q4_2)), sinB * D(-1) / D(8)),
    pscale(pmul(q2, pmul(q3_4, q4)), sinB * D(-1) / D(24)),
    pscale(q3_6, sinB * D(-1) / D(720)),
    pscale(pmul(q1_7, q11), sinB * D(1) / D(5040)),
    pscale(pmul(q1_6, pmul(q2, q10)), sinB * D(1) / D(720)),
    pscale(pmul(q1_6, pmul(q3, q9)), sinB * D(1) / D(720)),
    pscale(pmul(q1_6, pmul(q4, q8)), sinB * D(1) / D(720)),
    pscale(pmul(q1_6, pmul(q5, q7)), sinB * D(1) / D(720)),
    pscale(pmul(q1_6, q6_2), sinB * D(1) / D(1440)),
    pscale(pmul(q1_5, pmul(q2_2, q9)), sinB * D(1) / D(240)),
    pscale(pmul(q1_5, pmul(q2, pmul(q3, q8))), sinB * D(1) / D(120)),
    pscale(pmul(q1_5, pmul(q2, pmul(q4, q7))), sinB * D(1) / D(120)),
    pscale(pmul(q1_5, pmul(q2, pmul(q5, q6))), sinB * D(1) / D(120)),
    pscale(pmul(q1_5, pmul(q3_2, q7)), sinB * D(1) / D(240)),
    pscale(pmul(q1_5, pmul(q3, pmul(q4, q6))), sinB * D(1) / D(120)),
    pscale(pmul(q1_5, pmul(q3, q5_2)), sinB * D(1) / D(240)),
    pscale(pmul(q1_5, pmul(q4_2, q5)), sinB * D(1) / D(240)),
    pscale(pmul(q1_4, pmul(q2_3, q8)), sinB * D(1) / D(144)),
    pscale(pmul(q1_4, pmul(q2_2, pmul(q3, q7))), sinB * D(1) / D(48)),
    pscale(pmul(q1_4, pmul(q2_2, pmul(q4, q6))), sinB * D(1) / D(48)),
    pscale(pmul(q1_4, pmul(q2_2, q5_2)), sinB * D(1) / D(96)),
    pscale(pmul(q1_4, pmul(q2, pmul(q3_2, q6))), sinB * D(1) / D(48)),
    pscale(pmul(q1_4, pmul(q2, pmul(q3, pmul(q4, q5)))), sinB * D(1) / D(24)),
    pscale(pmul(q1_4, pmul(q2, q4_3)), sinB * D(1) / D(144)),
    pscale(pmul(q1_4, pmul(q3_3, q5)), sinB * D(1) / D(144)),
    pscale(pmul(q1_4, pmul(q3_2, q4_2)), sinB * D(1) / D(96)),
    pscale(pmul(q1_3, pmul(q2_4, q7)), sinB * D(1) / D(144)),
    pscale(pmul(q1_3, pmul(q2_3, pmul(q3, q6))), sinB * D(1) / D(36)),
    pscale(pmul(q1_3, pmul(q2_3, pmul(q4, q5))), sinB * D(1) / D(36)),
    pscale(pmul(q1_3, pmul(q2_2, pmul(q3_2, q5))), sinB * D(1) / D(24)),
    pscale(pmul(q1_3, pmul(q2_2, pmul(q3, q4_2))), sinB * D(1) / D(24)),
    pscale(pmul(q1_3, pmul(q2, pmul(q3_3, q4))), sinB * D(1) / D(36)),
    pscale(pmul(q1_3, q3_5), sinB * D(1) / D(720)),
    pscale(pmul(q1_2, pmul(q2_5, q6)), sinB * D(1) / D(240)),
    pscale(pmul(q1_2, pmul(q2_4, pmul(q3, q5))), sinB * D(1) / D(48)),
    pscale(pmul(q1_2, pmul(q2_4, q4_2)), sinB * D(1) / D(96)),
    pscale(pmul(q1_2, pmul(q2_3, pmul(q3_2, q4))), sinB * D(1) / D(24)),
    pscale(pmul(q1_2, pmul(q2_2, q3_4)), sinB * D(1) / D(96)),
    pscale(pmul(q1, pmul(q2_6, q5)), sinB * D(1) / D(720)),
    pscale(pmul(q1, pmul(q2_5, pmul(q3, q4))), sinB * D(1) / D(120)),
    pscale(pmul(q1, pmul(q2_4, q3_3)), sinB * D(1) / D(144)),
    pscale(pmul(q2_7, q4), sinB * D(1) / D(5040)),
    pscale(pmul(q2_6, q3_2), sinB * D(1) / D(1440)),
    pscale(pmul(q1_9, q9), sinB * D(-1) / D(362880)),
    pscale(pmul(q1_8, pmul(q2, q8)), sinB * D(-1) / D(40320)),
    pscale(pmul(q1_8, pmul(q3, q7)), sinB * D(-1) / D(40320)),
    pscale(pmul(q1_8, pmul(q4, q6)), sinB * D(-1) / D(40320)),
    pscale(pmul(q1_8, q5_2), sinB * D(-1) / D(80640)),
    pscale(pmul(q1_7, pmul(q2_2, q7)), sinB * D(-1) / D(10080)),
    pscale(pmul(q1_7, pmul(q2, pmul(q3, q6))), sinB * D(-1) / D(5040)),
    pscale(pmul(q1_7, pmul(q2, pmul(q4, q5))), sinB * D(-1) / D(5040)),
    pscale(pmul(q1_7, pmul(q3_2, q5)), sinB * D(-1) / D(10080)),
    pscale(pmul(q1_7, pmul(q3, q4_2)), sinB * D(-1) / D(10080)),
    pscale(pmul(q1_6, pmul(q2_3, q6)), sinB * D(-1) / D(4320)),
    pscale(pmul(q1_6, pmul(q2_2, pmul(q3, q5))), sinB * D(-1) / D(1440)),
    pscale(pmul(q1_6, pmul(q2_2, q4_2)), sinB * D(-1) / D(2880)),
    pscale(pmul(q1_6, pmul(q2, pmul(q3_2, q4))), sinB * D(-1) / D(1440)),
    pscale(pmul(q1_6, q3_4), sinB * D(-1) / D(17280)),
    pscale(pmul(q1_5, pmul(q2_4, q5)), sinB * D(-1) / D(2880)),
    pscale(pmul(q1_5, pmul(q2_3, pmul(q3, q4))), sinB * D(-1) / D(720)),
    pscale(pmul(q1_5, pmul(q2_2, q3_3)), sinB * D(-1) / D(1440)),
    pscale(pmul(q1_4, pmul(q2_5, q4)), sinB * D(-1) / D(2880)),
    pscale(pmul(q1_4, pmul(q2_4, q3_2)), sinB * D(-1) / D(1152)),
    pscale(pmul(q1_3, pmul(q2_6, q3)), sinB * D(-1) / D(4320)),
    pscale(pmul(q1_2, q2_8), sinB * D(-1) / D(80640)),
    pscale(pmul(q1_11, q7), sinB * D(1) / D(39916800)),
    pscale(pmul(q1_10, pmul(q2, q6)), sinB * D(1) / D(3628800)),
    pscale(pmul(q1_10, pmul(q3, q5)), sinB * D(1) / D(3628800)),
    pscale(pmul(q1_10, q4_2), sinB * D(1) / D(7257600)),
    pscale(pmul(q1_9, pmul(q2_2, q5)), sinB * D(1) / D(725760)),
    pscale(pmul(q1_9, pmul(q2, pmul(q3, q4))), sinB * D(1) / D(362880)),
    pscale(pmul(q1_9, q3_3), sinB * D(1) / D(2177280)),
    pscale(pmul(q1_8, pmul(q2_3, q4)), sinB * D(1) / D(241920)),
    pscale(pmul(q1_8, pmul(q2_2, q3_2)), sinB * D(1) / D(161280)),
    pscale(pmul(q1_7, pmul(q2_4, q3)), sinB * D(1) / D(120960)),
    pscale(pmul(q1_6, q2_6), sinB * D(1) / D(518400)),
    pscale(pmul(q1_13, q5), sinB * D(-1) / D(6227020800)),
    pscale(pmul(q1_12, pmul(q2, q4)), sinB * D(-1) / D(479001600)),
    pscale(pmul(q1_12, q3_2), sinB * D(-1) / D(958003200)),
    pscale(pmul(q1_11, pmul(q2_2, q3)), sinB * D(-1) / D(79833600)),
    pscale(pmul(q1_10, q2_4), sinB * D(-1) / D(87091200)),
    pscale(pmul(q1_15, q3), sinB * D(1) / D(1307674368000)),
    pscale(pmul(q1_14, q2_2), sinB * D(1) / D(174356582400)),
    pscale(q1_18, sinB * D(-1) / D(6402373705728000)),
    pscale(pmul(q1_2, q16), cosB * D(-1) / D(2)),
    pscale(pmul(q1, pmul(q2, q15)), cosB * D(-1)),
    pscale(pmul(q1, pmul(q3, q14)), cosB * D(-1)),
    pscale(pmul(q1, pmul(q4, q13)), cosB * D(-1)),
    pscale(pmul(q1, pmul(q5, q12)), cosB * D(-1)),
    pscale(pmul(q1, pmul(q6, q11)), cosB * D(-1)),
    pscale(pmul(q1, pmul(q7, q10)), cosB * D(-1)),
    pscale(pmul(q1, pmul(q8, q9)), cosB * D(-1)),
    pscale(pmul(q2_2, q14), cosB * D(-1) / D(2)),
    pscale(pmul(q2, pmul(q3, q13)), cosB * D(-1)),
    pscale(pmul(q2, pmul(q4, q12)), cosB * D(-1)),
    pscale(pmul(q2, pmul(q5, q11)), cosB * D(-1)),
    pscale(pmul(q2, pmul(q6, q10)), cosB * D(-1)),
    pscale(pmul(q2, pmul(q7, q9)), cosB * D(-1)),
    pscale(pmul(q2, q8_2), cosB * D(-1) / D(2)),
    pscale(pmul(q3_2, q12), cosB * D(-1) / D(2)),
    pscale(pmul(q3, pmul(q4, q11)), cosB * D(-1)),
    pscale(pmul(q3, pmul(q5, q10)), cosB * D(-1)),
    pscale(pmul(q3, pmul(q6, q9)), cosB * D(-1)),
    pscale(pmul(q3, pmul(q7, q8)), cosB * D(-1)),
    pscale(pmul(q4_2, q10), cosB * D(-1) / D(2)),
    pscale(pmul(q4, pmul(q5, q9)), cosB * D(-1)),
    pscale(pmul(q4, pmul(q6, q8)), cosB * D(-1)),
    pscale(pmul(q4, q7_2), cosB * D(-1) / D(2)),
    pscale(pmul(q5_2, q8), cosB * D(-1) / D(2)),
    pscale(pmul(q5, pmul(q6, q7)), cosB * D(-1)),
    pscale(q6_3, cosB * D(-1) / D(6)),
    pscale(pmul(q1_4, q14), cosB * D(1) / D(24)),
    pscale(pmul(q1_3, pmul(q2, q13)), cosB * D(1) / D(6)),
    pscale(pmul(q1_3, pmul(q3, q12)), cosB * D(1) / D(6)),
    pscale(pmul(q1_3, pmul(q4, q11)), cosB * D(1) / D(6)),
    pscale(pmul(q1_3, pmul(q5, q10)), cosB * D(1) / D(6)),
    pscale(pmul(q1_3, pmul(q6, q9)), cosB * D(1) / D(6)),
    pscale(pmul(q1_3, pmul(q7, q8)), cosB * D(1) / D(6)),
    pscale(pmul(q1_2, pmul(q2_2, q12)), cosB * D(1) / D(4)),
    pscale(pmul(q1_2, pmul(q2, pmul(q3, q11))), cosB * D(1) / D(2)),
    pscale(pmul(q1_2, pmul(q2, pmul(q4, q10))), cosB * D(1) / D(2)),
    pscale(pmul(q1_2, pmul(q2, pmul(q5, q9))), cosB * D(1) / D(2)),
    pscale(pmul(q1_2, pmul(q2, pmul(q6, q8))), cosB * D(1) / D(2)),
    pscale(pmul(q1_2, pmul(q2, q7_2)), cosB * D(1) / D(4)),
    pscale(pmul(q1_2, pmul(q3_2, q10)), cosB * D(1) / D(4)),
    pscale(pmul(q1_2, pmul(q3, pmul(q4, q9))), cosB * D(1) / D(2)),
    pscale(pmul(q1_2, pmul(q3, pmul(q5, q8))), cosB * D(1) / D(2)),
    pscale(pmul(q1_2, pmul(q3, pmul(q6, q7))), cosB * D(1) / D(2)),
    pscale(pmul(q1_2, pmul(q4_2, q8)), cosB * D(1) / D(4)),
    pscale(pmul(q1_2, pmul(q4, pmul(q5, q7))), cosB * D(1) / D(2)),
    pscale(pmul(q1_2, pmul(q4, q6_2)), cosB * D(1) / D(4)),
    pscale(pmul(q1_2, pmul(q5_2, q6)), cosB * D(1) / D(4)),
    pscale(pmul(q1, pmul(q2_3, q11)), cosB * D(1) / D(6)),
    pscale(pmul(q1, pmul(q2_2, pmul(q3, q10))), cosB * D(1) / D(2)),
    pscale(pmul(q1, pmul(q2_2, pmul(q4, q9))), cosB * D(1) / D(2)),
    pscale(pmul(q1, pmul(q2_2, pmul(q5, q8))), cosB * D(1) / D(2)),
    pscale(pmul(q1, pmul(q2_2, pmul(q6, q7))), cosB * D(1) / D(2)),
    pscale(pmul(q1, pmul(q2, pmul(q3_2, q9))), cosB * D(1) / D(2)),
    pscale(pmul(q1, pmul(q2, pmul(q3, pmul(q4, q8)))), cosB * D(1)),
    pscale(pmul(q1, pmul(q2, pmul(q3, pmul(q5, q7)))), cosB * D(1)),
    pscale(pmul(q1, pmul(q2, pmul(q3, q6_2))), cosB * D(1) / D(2)),
    pscale(pmul(q1, pmul(q2, pmul(q4_2, q7))), cosB * D(1) / D(2)),
    pscale(pmul(q1, pmul(q2, pmul(q4, pmul(q5, q6)))), cosB * D(1)),
    pscale(pmul(q1, pmul(q2, q5_3)), cosB * D(1) / D(6)),
    pscale(pmul(q1, pmul(q3_3, q8)), cosB * D(1) / D(6)),
    pscale(pmul(q1, pmul(q3_2, pmul(q4, q7))), cosB * D(1) / D(2)),
    pscale(pmul(q1, pmul(q3_2, pmul(q5, q6))), cosB * D(1) / D(2)),
    pscale(pmul(q1, pmul(q3, pmul(q4_2, q6))), cosB * D(1) / D(2)),
    pscale(pmul(q1, pmul(q3, pmul(q4, q5_2))), cosB * D(1) / D(2)),
    pscale(pmul(q1, pmul(q4_3, q5)), cosB * D(1) / D(6)),
    pscale(pmul(q2_4, q10), cosB * D(1) / D(24)),
    pscale(pmul(q2_3, pmul(q3, q9)), cosB * D(1) / D(6)),
    pscale(pmul(q2_3, pmul(q4, q8)), cosB * D(1) / D(6)),
    pscale(pmul(q2_3, pmul(q5, q7)), cosB * D(1) / D(6)),
    pscale(pmul(q2_3, q6_2), cosB * D(1) / D(12)),
    pscale(pmul(q2_2, pmul(q3_2, q8)), cosB * D(1) / D(4)),
    pscale(pmul(q2_2, pmul(q3, pmul(q4, q7))), cosB * D(1) / D(2)),
    pscale(pmul(q2_2, pmul(q3, pmul(q5, q6))), cosB * D(1) / D(2)),
    pscale(pmul(q2_2, pmul(q4_2, q6)), cosB * D(1) / D(4)),
    pscale(pmul(q2_2, pmul(q4, q5_2)), cosB * D(1) / D(4)),
    pscale(pmul(q2, pmul(q3_3, q7)), cosB * D(1) / D(6)),
    pscale(pmul(q2, pmul(q3_2, pmul(q4, q6))), cosB * D(1) / D(2)),
    pscale(pmul(q2, pmul(q3_2, q5_2)), cosB * D(1) / D(4)),
    pscale(pmul(q2, pmul(q3, pmul(q4_2, q5))), cosB * D(1) / D(2)),
    pscale(pmul(q2, q4_4), cosB * D(1) / D(24)),
    pscale(pmul(q3_4, q6), cosB * D(1) / D(24)),
    pscale(pmul(q3_3, pmul(q4, q5)), cosB * D(1) / D(6)),
    pscale(pmul(q3_2, q4_3), cosB * D(1) / D(12)),
    pscale(pmul(q1_6, q12), cosB * D(-1) / D(720)),
    pscale(pmul(q1_5, pmul(q2, q11)), cosB * D(-1) / D(120)),
    pscale(pmul(q1_5, pmul(q3, q10)), cosB * D(-1) / D(120)),
    pscale(pmul(q1_5, pmul(q4, q9)), cosB * D(-1) / D(120)),
    pscale(pmul(q1_5, pmul(q5, q8)), cosB * D(-1) / D(120)),
    pscale(pmul(q1_5, pmul(q6, q7)), cosB * D(-1) / D(120)),
    pscale(pmul(q1_4, pmul(q2_2, q10)), cosB * D(-1) / D(48)),
    pscale(pmul(q1_4, pmul(q2, pmul(q3, q9))), cosB * D(-1) / D(24)),
    pscale(pmul(q1_4, pmul(q2, pmul(q4, q8))), cosB * D(-1) / D(24)),
    pscale(pmul(q1_4, pmul(q2, pmul(q5, q7))), cosB * D(-1) / D(24)),
    pscale(pmul(q1_4, pmul(q2, q6_2)), cosB * D(-1) / D(48)),
    pscale(pmul(q1_4, pmul(q3_2, q8)), cosB * D(-1) / D(48)),
    pscale(pmul(q1_4, pmul(q3, pmul(q4, q7))), cosB * D(-1) / D(24)),
    pscale(pmul(q1_4, pmul(q3, pmul(q5, q6))), cosB * D(-1) / D(24)),
    pscale(pmul(q1_4, pmul(q4_2, q6)), cosB * D(-1) / D(48)),
    pscale(pmul(q1_4, pmul(q4, q5_2)), cosB * D(-1) / D(48)),
    pscale(pmul(q1_3, pmul(q2_3, q9)), cosB * D(-1) / D(36)),
    pscale(pmul(q1_3, pmul(q2_2, pmul(q3, q8))), cosB * D(-1) / D(12)),
    pscale(pmul(q1_3, pmul(q2_2, pmul(q4, q7))), cosB * D(-1) / D(12)),
    pscale(pmul(q1_3, pmul(q2_2, pmul(q5, q6))), cosB * D(-1) / D(12)),
    pscale(pmul(q1_3, pmul(q2, pmul(q3_2, q7))), cosB * D(-1) / D(12)),
    pscale(pmul(q1_3, pmul(q2, pmul(q3, pmul(q4, q6)))), cosB * D(-1) / D(6)),
    pscale(pmul(q1_3, pmul(q2, pmul(q3, q5_2))), cosB * D(-1) / D(12)),
    pscale(pmul(q1_3, pmul(q2, pmul(q4_2, q5))), cosB * D(-1) / D(12)),
    pscale(pmul(q1_3, pmul(q3_3, q6)), cosB * D(-1) / D(36)),
    pscale(pmul(q1_3, pmul(q3_2, pmul(q4, q5))), cosB * D(-1) / D(12)),
    pscale(pmul(q1_3, pmul(q3, q4_3)), cosB * D(-1) / D(36)),
    pscale(pmul(q1_2, pmul(q2_4, q8)), cosB * D(-1) / D(48)),
    pscale(pmul(q1_2, pmul(q2_3, pmul(q3, q7))), cosB * D(-1) / D(12)),
    pscale(pmul(q1_2, pmul(q2_3, pmul(q4, q6))), cosB * D(-1) / D(12)),
    pscale(pmul(q1_2, pmul(q2_3, q5_2)), cosB * D(-1) / D(24)),
    pscale(pmul(q1_2, pmul(q2_2, pmul(q3_2, q6))), cosB * D(-1) / D(8)),
    pscale(pmul(q1_2, pmul(q2_2, pmul(q3, pmul(q4, q5)))), cosB * D(-1) / D(4)),
    pscale(pmul(q1_2, pmul(q2_2, q4_3)), cosB * D(-1) / D(24)),
    pscale(pmul(q1_2, pmul(q2, pmul(q3_3, q5))), cosB * D(-1) / D(12)),
    pscale(pmul(q1_2, pmul(q2, pmul(q3_2, q4_2))), cosB * D(-1) / D(8)),
    pscale(pmul(q1_2, pmul(q3_4, q4)), cosB * D(-1) / D(48)),
    pscale(pmul(q1, pmul(q2_5, q7)), cosB * D(-1) / D(120)),
    pscale(pmul(q1, pmul(q2_4, pmul(q3, q6))), cosB * D(-1) / D(24)),
    pscale(pmul(q1, pmul(q2_4, pmul(q4, q5))), cosB * D(-1) / D(24)),
    pscale(pmul(q1, pmul(q2_3, pmul(q3_2, q5))), cosB * D(-1) / D(12)),
    pscale(pmul(q1, pmul(q2_3, pmul(q3, q4_2))), cosB * D(-1) / D(12)),
    pscale(pmul(q1, pmul(q2_2, pmul(q3_3, q4))), cosB * D(-1) / D(12)),
    pscale(pmul(q1, pmul(q2, q3_5)), cosB * D(-1) / D(120)),
    pscale(pmul(q2_6, q6), cosB * D(-1) / D(720)),
    pscale(pmul(q2_5, pmul(q3, q5)), cosB * D(-1) / D(120)),
    pscale(pmul(q2_5, q4_2), cosB * D(-1) / D(240)),
    pscale(pmul(q2_4, pmul(q3_2, q4)), cosB * D(-1) / D(48)),
    pscale(pmul(q2_3, q3_4), cosB * D(-1) / D(144)),
    pscale(pmul(q1_8, q10), cosB * D(1) / D(40320)),
    pscale(pmul(q1_7, pmul(q2, q9)), cosB * D(1) / D(5040)),
    pscale(pmul(q1_7, pmul(q3, q8)), cosB * D(1) / D(5040)),
    pscale(pmul(q1_7, pmul(q4, q7)), cosB * D(1) / D(5040)),
    pscale(pmul(q1_7, pmul(q5, q6)), cosB * D(1) / D(5040)),
    pscale(pmul(q1_6, pmul(q2_2, q8)), cosB * D(1) / D(1440)),
    pscale(pmul(q1_6, pmul(q2, pmul(q3, q7))), cosB * D(1) / D(720)),
    pscale(pmul(q1_6, pmul(q2, pmul(q4, q6))), cosB * D(1) / D(720)),
    pscale(pmul(q1_6, pmul(q2, q5_2)), cosB * D(1) / D(1440)),
    pscale(pmul(q1_6, pmul(q3_2, q6)), cosB * D(1) / D(1440)),
    pscale(pmul(q1_6, pmul(q3, pmul(q4, q5))), cosB * D(1) / D(720)),
    pscale(pmul(q1_6, q4_3), cosB * D(1) / D(4320)),
    pscale(pmul(q1_5, pmul(q2_3, q7)), cosB * D(1) / D(720)),
    pscale(pmul(q1_5, pmul(q2_2, pmul(q3, q6))), cosB * D(1) / D(240)),
    pscale(pmul(q1_5, pmul(q2_2, pmul(q4, q5))), cosB * D(1) / D(240)),
    pscale(pmul(q1_5, pmul(q2, pmul(q3_2, q5))), cosB * D(1) / D(240)),
    pscale(pmul(q1_5, pmul(q2, pmul(q3, q4_2))), cosB * D(1) / D(240)),
    pscale(pmul(q1_5, pmul(q3_3, q4)), cosB * D(1) / D(720)),
    pscale(pmul(q1_4, pmul(q2_4, q6)), cosB * D(1) / D(576)),
    pscale(pmul(q1_4, pmul(q2_3, pmul(q3, q5))), cosB * D(1) / D(144)),
    pscale(pmul(q1_4, pmul(q2_3, q4_2)), cosB * D(1) / D(288)),
    pscale(pmul(q1_4, pmul(q2_2, pmul(q3_2, q4))), cosB * D(1) / D(96)),
    pscale(pmul(q1_4, pmul(q2, q3_4)), cosB * D(1) / D(576)),
    pscale(pmul(q1_3, pmul(q2_5, q5)), cosB * D(1) / D(720)),
    pscale(pmul(q1_3, pmul(q2_4, pmul(q3, q4))), cosB * D(1) / D(144)),
    pscale(pmul(q1_3, pmul(q2_3, q3_3)), cosB * D(1) / D(216)),
    pscale(pmul(q1_2, pmul(q2_6, q4)), cosB * D(1) / D(1440)),
    pscale(pmul(q1_2, pmul(q2_5, q3_2)), cosB * D(1) / D(480)),
    pscale(pmul(q1, pmul(q2_7, q3)), cosB * D(1) / D(5040)),
    pscale(q2_9, cosB * D(1) / D(362880)),
    pscale(pmul(q1_10, q8), cosB * D(-1) / D(3628800)),
    pscale(pmul(q1_9, pmul(q2, q7)), cosB * D(-1) / D(362880)),
    pscale(pmul(q1_9, pmul(q3, q6)), cosB * D(-1) / D(362880)),
    pscale(pmul(q1_9, pmul(q4, q5)), cosB * D(-1) / D(362880)),
    pscale(pmul(q1_8, pmul(q2_2, q6)), cosB * D(-1) / D(80640)),
    pscale(pmul(q1_8, pmul(q2, pmul(q3, q5))), cosB * D(-1) / D(40320)),
    pscale(pmul(q1_8, pmul(q2, q4_2)), cosB * D(-1) / D(80640)),
    pscale(pmul(q1_8, pmul(q3_2, q4)), cosB * D(-1) / D(80640)),
    pscale(pmul(q1_7, pmul(q2_3, q5)), cosB * D(-1) / D(30240)),
    pscale(pmul(q1_7, pmul(q2_2, pmul(q3, q4))), cosB * D(-1) / D(10080)),
    pscale(pmul(q1_7, pmul(q2, q3_3)), cosB * D(-1) / D(30240)),
    pscale(pmul(q1_6, pmul(q2_4, q4)), cosB * D(-1) / D(17280)),
    pscale(pmul(q1_6, pmul(q2_3, q3_2)), cosB * D(-1) / D(8640)),
    pscale(pmul(q1_5, pmul(q2_5, q3)), cosB * D(-1) / D(14400)),
    pscale(pmul(q1_4, q2_7), cosB * D(-1) / D(120960)),
    pscale(pmul(q1_12, q6), cosB * D(1) / D(479001600)),
    pscale(pmul(q1_11, pmul(q2, q5)), cosB * D(1) / D(39916800)),
    pscale(pmul(q1_11, pmul(q3, q4)), cosB * D(1) / D(39916800)),
    pscale(pmul(q1_10, pmul(q2_2, q4)), cosB * D(1) / D(7257600)),
    pscale(pmul(q1_10, pmul(q2, q3_2)), cosB * D(1) / D(7257600)),
    pscale(pmul(q1_9, pmul(q2_3, q3)), cosB * D(1) / D(2177280)),
    pscale(pmul(q1_8, q2_5), cosB * D(1) / D(4838400)),
    pscale(pmul(q1_14, q4), cosB * D(-1) / D(87178291200)),
    pscale(pmul(q1_13, pmul(q2, q3)), cosB * D(-1) / D(6227020800)),
    pscale(pmul(q1_12, q2_3), cosB * D(-1) / D(2874009600)),
    pscale(pmul(q1_16, q2), cosB * D(1) / D(20922789888000)),
)
cos18 = padd(
    r18,   # [sin R]_18 m=1
    pscale(pmul(r1, r17), D(-1)),
    pscale(pmul(r2, r16), D(-1)),
    pscale(pmul(r3, r15), D(-1)),
    pscale(pmul(r4, r14), D(-1)),
    pscale(pmul(r5, r13), D(-1)),
    pscale(pmul(r6, r12), D(-1)),
    pscale(pmul(r7, r11), D(-1)),
    pscale(pmul(r8, r10), D(-1)),
    pscale(r9_2, D(-1) / D(2)),
    pscale(pmul(r1_3, r15), D(1) / D(6)),
    pscale(pmul(r1_2, pmul(r2, r14)), D(1) / D(2)),
    pscale(pmul(r1_2, pmul(r3, r13)), D(1) / D(2)),
    pscale(pmul(r1_2, pmul(r4, r12)), D(1) / D(2)),
    pscale(pmul(r1_2, pmul(r5, r11)), D(1) / D(2)),
    pscale(pmul(r1_2, pmul(r6, r10)), D(1) / D(2)),
    pscale(pmul(r1_2, pmul(r7, r9)), D(1) / D(2)),
    pscale(pmul(r1_2, r8_2), D(1) / D(4)),
    pscale(pmul(r1, pmul(r2_2, r13)), D(1) / D(2)),
    pscale(pmul(r1, pmul(r2, pmul(r3, r12))), D(1)),
    pscale(pmul(r1, pmul(r2, pmul(r4, r11))), D(1)),
    pscale(pmul(r1, pmul(r2, pmul(r5, r10))), D(1)),
    pscale(pmul(r1, pmul(r2, pmul(r6, r9))), D(1)),
    pscale(pmul(r1, pmul(r2, pmul(r7, r8))), D(1)),
    pscale(pmul(r1, pmul(r3_2, r11)), D(1) / D(2)),
    pscale(pmul(r1, pmul(r3, pmul(r4, r10))), D(1)),
    pscale(pmul(r1, pmul(r3, pmul(r5, r9))), D(1)),
    pscale(pmul(r1, pmul(r3, pmul(r6, r8))), D(1)),
    pscale(pmul(r1, pmul(r3, r7_2)), D(1) / D(2)),
    pscale(pmul(r1, pmul(r4_2, r9)), D(1) / D(2)),
    pscale(pmul(r1, pmul(r4, pmul(r5, r8))), D(1)),
    pscale(pmul(r1, pmul(r4, pmul(r6, r7))), D(1)),
    pscale(pmul(r1, pmul(r5_2, r7)), D(1) / D(2)),
    pscale(pmul(r1, pmul(r5, r6_2)), D(1) / D(2)),
    pscale(pmul(r2_3, r12), D(1) / D(6)),
    pscale(pmul(r2_2, pmul(r3, r11)), D(1) / D(2)),
    pscale(pmul(r2_2, pmul(r4, r10)), D(1) / D(2)),
    pscale(pmul(r2_2, pmul(r5, r9)), D(1) / D(2)),
    pscale(pmul(r2_2, pmul(r6, r8)), D(1) / D(2)),
    pscale(pmul(r2_2, r7_2), D(1) / D(4)),
    pscale(pmul(r2, pmul(r3_2, r10)), D(1) / D(2)),
    pscale(pmul(r2, pmul(r3, pmul(r4, r9))), D(1)),
    pscale(pmul(r2, pmul(r3, pmul(r5, r8))), D(1)),
    pscale(pmul(r2, pmul(r3, pmul(r6, r7))), D(1)),
    pscale(pmul(r2, pmul(r4_2, r8)), D(1) / D(2)),
    pscale(pmul(r2, pmul(r4, pmul(r5, r7))), D(1)),
    pscale(pmul(r2, pmul(r4, r6_2)), D(1) / D(2)),
    pscale(pmul(r2, pmul(r5_2, r6)), D(1) / D(2)),
    pscale(pmul(r3_3, r9), D(1) / D(6)),
    pscale(pmul(r3_2, pmul(r4, r8)), D(1) / D(2)),
    pscale(pmul(r3_2, pmul(r5, r7)), D(1) / D(2)),
    pscale(pmul(r3_2, r6_2), D(1) / D(4)),
    pscale(pmul(r3, pmul(r4_2, r7)), D(1) / D(2)),
    pscale(pmul(r3, pmul(r4, pmul(r5, r6))), D(1)),
    pscale(pmul(r3, r5_3), D(1) / D(6)),
    pscale(pmul(r4_3, r6), D(1) / D(6)),
    pscale(pmul(r4_2, r5_2), D(1) / D(4)),
    pscale(pmul(r1_5, r13), D(-1) / D(120)),
    pscale(pmul(r1_4, pmul(r2, r12)), D(-1) / D(24)),
    pscale(pmul(r1_4, pmul(r3, r11)), D(-1) / D(24)),
    pscale(pmul(r1_4, pmul(r4, r10)), D(-1) / D(24)),
    pscale(pmul(r1_4, pmul(r5, r9)), D(-1) / D(24)),
    pscale(pmul(r1_4, pmul(r6, r8)), D(-1) / D(24)),
    pscale(pmul(r1_4, r7_2), D(-1) / D(48)),
    pscale(pmul(r1_3, pmul(r2_2, r11)), D(-1) / D(12)),
    pscale(pmul(r1_3, pmul(r2, pmul(r3, r10))), D(-1) / D(6)),
    pscale(pmul(r1_3, pmul(r2, pmul(r4, r9))), D(-1) / D(6)),
    pscale(pmul(r1_3, pmul(r2, pmul(r5, r8))), D(-1) / D(6)),
    pscale(pmul(r1_3, pmul(r2, pmul(r6, r7))), D(-1) / D(6)),
    pscale(pmul(r1_3, pmul(r3_2, r9)), D(-1) / D(12)),
    pscale(pmul(r1_3, pmul(r3, pmul(r4, r8))), D(-1) / D(6)),
    pscale(pmul(r1_3, pmul(r3, pmul(r5, r7))), D(-1) / D(6)),
    pscale(pmul(r1_3, pmul(r3, r6_2)), D(-1) / D(12)),
    pscale(pmul(r1_3, pmul(r4_2, r7)), D(-1) / D(12)),
    pscale(pmul(r1_3, pmul(r4, pmul(r5, r6))), D(-1) / D(6)),
    pscale(pmul(r1_3, r5_3), D(-1) / D(36)),
    pscale(pmul(r1_2, pmul(r2_3, r10)), D(-1) / D(12)),
    pscale(pmul(r1_2, pmul(r2_2, pmul(r3, r9))), D(-1) / D(4)),
    pscale(pmul(r1_2, pmul(r2_2, pmul(r4, r8))), D(-1) / D(4)),
    pscale(pmul(r1_2, pmul(r2_2, pmul(r5, r7))), D(-1) / D(4)),
    pscale(pmul(r1_2, pmul(r2_2, r6_2)), D(-1) / D(8)),
    pscale(pmul(r1_2, pmul(r2, pmul(r3_2, r8))), D(-1) / D(4)),
    pscale(pmul(r1_2, pmul(r2, pmul(r3, pmul(r4, r7)))), D(-1) / D(2)),
    pscale(pmul(r1_2, pmul(r2, pmul(r3, pmul(r5, r6)))), D(-1) / D(2)),
    pscale(pmul(r1_2, pmul(r2, pmul(r4_2, r6))), D(-1) / D(4)),
    pscale(pmul(r1_2, pmul(r2, pmul(r4, r5_2))), D(-1) / D(4)),
    pscale(pmul(r1_2, pmul(r3_3, r7)), D(-1) / D(12)),
    pscale(pmul(r1_2, pmul(r3_2, pmul(r4, r6))), D(-1) / D(4)),
    pscale(pmul(r1_2, pmul(r3_2, r5_2)), D(-1) / D(8)),
    pscale(pmul(r1_2, pmul(r3, pmul(r4_2, r5))), D(-1) / D(4)),
    pscale(pmul(r1_2, r4_4), D(-1) / D(48)),
    pscale(pmul(r1, pmul(r2_4, r9)), D(-1) / D(24)),
    pscale(pmul(r1, pmul(r2_3, pmul(r3, r8))), D(-1) / D(6)),
    pscale(pmul(r1, pmul(r2_3, pmul(r4, r7))), D(-1) / D(6)),
    pscale(pmul(r1, pmul(r2_3, pmul(r5, r6))), D(-1) / D(6)),
    pscale(pmul(r1, pmul(r2_2, pmul(r3_2, r7))), D(-1) / D(4)),
    pscale(pmul(r1, pmul(r2_2, pmul(r3, pmul(r4, r6)))), D(-1) / D(2)),
    pscale(pmul(r1, pmul(r2_2, pmul(r3, r5_2))), D(-1) / D(4)),
    pscale(pmul(r1, pmul(r2_2, pmul(r4_2, r5))), D(-1) / D(4)),
    pscale(pmul(r1, pmul(r2, pmul(r3_3, r6))), D(-1) / D(6)),
    pscale(pmul(r1, pmul(r2, pmul(r3_2, pmul(r4, r5)))), D(-1) / D(2)),
    pscale(pmul(r1, pmul(r2, pmul(r3, r4_3))), D(-1) / D(6)),
    pscale(pmul(r1, pmul(r3_4, r5)), D(-1) / D(24)),
    pscale(pmul(r1, pmul(r3_3, r4_2)), D(-1) / D(12)),
    pscale(pmul(r2_5, r8), D(-1) / D(120)),
    pscale(pmul(r2_4, pmul(r3, r7)), D(-1) / D(24)),
    pscale(pmul(r2_4, pmul(r4, r6)), D(-1) / D(24)),
    pscale(pmul(r2_4, r5_2), D(-1) / D(48)),
    pscale(pmul(r2_3, pmul(r3_2, r6)), D(-1) / D(12)),
    pscale(pmul(r2_3, pmul(r3, pmul(r4, r5))), D(-1) / D(6)),
    pscale(pmul(r2_3, r4_3), D(-1) / D(36)),
    pscale(pmul(r2_2, pmul(r3_3, r5)), D(-1) / D(12)),
    pscale(pmul(r2_2, pmul(r3_2, r4_2)), D(-1) / D(8)),
    pscale(pmul(r2, pmul(r3_4, r4)), D(-1) / D(24)),
    pscale(r3_6, D(-1) / D(720)),
    pscale(pmul(r1_7, r11), D(1) / D(5040)),
    pscale(pmul(r1_6, pmul(r2, r10)), D(1) / D(720)),
    pscale(pmul(r1_6, pmul(r3, r9)), D(1) / D(720)),
    pscale(pmul(r1_6, pmul(r4, r8)), D(1) / D(720)),
    pscale(pmul(r1_6, pmul(r5, r7)), D(1) / D(720)),
    pscale(pmul(r1_6, r6_2), D(1) / D(1440)),
    pscale(pmul(r1_5, pmul(r2_2, r9)), D(1) / D(240)),
    pscale(pmul(r1_5, pmul(r2, pmul(r3, r8))), D(1) / D(120)),
    pscale(pmul(r1_5, pmul(r2, pmul(r4, r7))), D(1) / D(120)),
    pscale(pmul(r1_5, pmul(r2, pmul(r5, r6))), D(1) / D(120)),
    pscale(pmul(r1_5, pmul(r3_2, r7)), D(1) / D(240)),
    pscale(pmul(r1_5, pmul(r3, pmul(r4, r6))), D(1) / D(120)),
    pscale(pmul(r1_5, pmul(r3, r5_2)), D(1) / D(240)),
    pscale(pmul(r1_5, pmul(r4_2, r5)), D(1) / D(240)),
    pscale(pmul(r1_4, pmul(r2_3, r8)), D(1) / D(144)),
    pscale(pmul(r1_4, pmul(r2_2, pmul(r3, r7))), D(1) / D(48)),
    pscale(pmul(r1_4, pmul(r2_2, pmul(r4, r6))), D(1) / D(48)),
    pscale(pmul(r1_4, pmul(r2_2, r5_2)), D(1) / D(96)),
    pscale(pmul(r1_4, pmul(r2, pmul(r3_2, r6))), D(1) / D(48)),
    pscale(pmul(r1_4, pmul(r2, pmul(r3, pmul(r4, r5)))), D(1) / D(24)),
    pscale(pmul(r1_4, pmul(r2, r4_3)), D(1) / D(144)),
    pscale(pmul(r1_4, pmul(r3_3, r5)), D(1) / D(144)),
    pscale(pmul(r1_4, pmul(r3_2, r4_2)), D(1) / D(96)),
    pscale(pmul(r1_3, pmul(r2_4, r7)), D(1) / D(144)),
    pscale(pmul(r1_3, pmul(r2_3, pmul(r3, r6))), D(1) / D(36)),
    pscale(pmul(r1_3, pmul(r2_3, pmul(r4, r5))), D(1) / D(36)),
    pscale(pmul(r1_3, pmul(r2_2, pmul(r3_2, r5))), D(1) / D(24)),
    pscale(pmul(r1_3, pmul(r2_2, pmul(r3, r4_2))), D(1) / D(24)),
    pscale(pmul(r1_3, pmul(r2, pmul(r3_3, r4))), D(1) / D(36)),
    pscale(pmul(r1_3, r3_5), D(1) / D(720)),
    pscale(pmul(r1_2, pmul(r2_5, r6)), D(1) / D(240)),
    pscale(pmul(r1_2, pmul(r2_4, pmul(r3, r5))), D(1) / D(48)),
    pscale(pmul(r1_2, pmul(r2_4, r4_2)), D(1) / D(96)),
    pscale(pmul(r1_2, pmul(r2_3, pmul(r3_2, r4))), D(1) / D(24)),
    pscale(pmul(r1_2, pmul(r2_2, r3_4)), D(1) / D(96)),
    pscale(pmul(r1, pmul(r2_6, r5)), D(1) / D(720)),
    pscale(pmul(r1, pmul(r2_5, pmul(r3, r4))), D(1) / D(120)),
    pscale(pmul(r1, pmul(r2_4, r3_3)), D(1) / D(144)),
    pscale(pmul(r2_7, r4), D(1) / D(5040)),
    pscale(pmul(r2_6, r3_2), D(1) / D(1440)),
    pscale(pmul(r1_9, r9), D(-1) / D(362880)),
    pscale(pmul(r1_8, pmul(r2, r8)), D(-1) / D(40320)),
    pscale(pmul(r1_8, pmul(r3, r7)), D(-1) / D(40320)),
    pscale(pmul(r1_8, pmul(r4, r6)), D(-1) / D(40320)),
    pscale(pmul(r1_8, r5_2), D(-1) / D(80640)),
    pscale(pmul(r1_7, pmul(r2_2, r7)), D(-1) / D(10080)),
    pscale(pmul(r1_7, pmul(r2, pmul(r3, r6))), D(-1) / D(5040)),
    pscale(pmul(r1_7, pmul(r2, pmul(r4, r5))), D(-1) / D(5040)),
    pscale(pmul(r1_7, pmul(r3_2, r5)), D(-1) / D(10080)),
    pscale(pmul(r1_7, pmul(r3, r4_2)), D(-1) / D(10080)),
    pscale(pmul(r1_6, pmul(r2_3, r6)), D(-1) / D(4320)),
    pscale(pmul(r1_6, pmul(r2_2, pmul(r3, r5))), D(-1) / D(1440)),
    pscale(pmul(r1_6, pmul(r2_2, r4_2)), D(-1) / D(2880)),
    pscale(pmul(r1_6, pmul(r2, pmul(r3_2, r4))), D(-1) / D(1440)),
    pscale(pmul(r1_6, r3_4), D(-1) / D(17280)),
    pscale(pmul(r1_5, pmul(r2_4, r5)), D(-1) / D(2880)),
    pscale(pmul(r1_5, pmul(r2_3, pmul(r3, r4))), D(-1) / D(720)),
    pscale(pmul(r1_5, pmul(r2_2, r3_3)), D(-1) / D(1440)),
    pscale(pmul(r1_4, pmul(r2_5, r4)), D(-1) / D(2880)),
    pscale(pmul(r1_4, pmul(r2_4, r3_2)), D(-1) / D(1152)),
    pscale(pmul(r1_3, pmul(r2_6, r3)), D(-1) / D(4320)),
    pscale(pmul(r1_2, r2_8), D(-1) / D(80640)),
    pscale(pmul(r1_11, r7), D(1) / D(39916800)),
    pscale(pmul(r1_10, pmul(r2, r6)), D(1) / D(3628800)),
    pscale(pmul(r1_10, pmul(r3, r5)), D(1) / D(3628800)),
    pscale(pmul(r1_10, r4_2), D(1) / D(7257600)),
    pscale(pmul(r1_9, pmul(r2_2, r5)), D(1) / D(725760)),
    pscale(pmul(r1_9, pmul(r2, pmul(r3, r4))), D(1) / D(362880)),
    pscale(pmul(r1_9, r3_3), D(1) / D(2177280)),
    pscale(pmul(r1_8, pmul(r2_3, r4)), D(1) / D(241920)),
    pscale(pmul(r1_8, pmul(r2_2, r3_2)), D(1) / D(161280)),
    pscale(pmul(r1_7, pmul(r2_4, r3)), D(1) / D(120960)),
    pscale(pmul(r1_6, r2_6), D(1) / D(518400)),
    pscale(pmul(r1_13, r5), D(-1) / D(6227020800)),
    pscale(pmul(r1_12, pmul(r2, r4)), D(-1) / D(479001600)),
    pscale(pmul(r1_12, r3_2), D(-1) / D(958003200)),
    pscale(pmul(r1_11, pmul(r2_2, r3)), D(-1) / D(79833600)),
    pscale(pmul(r1_10, r2_4), D(-1) / D(87091200)),
    pscale(pmul(r1_15, r3), D(1) / D(1307674368000)),
    pscale(pmul(r1_14, r2_2), D(1) / D(174356582400)),
    pscale(r1_18, D(-1) / D(6402373705728000)),
    pscale(pmul(r1_2, r16), D(-1) / D(2)),
    pscale(pmul(r1, pmul(r2, r15)), D(-1)),
    pscale(pmul(r1, pmul(r3, r14)), D(-1)),
    pscale(pmul(r1, pmul(r4, r13)), D(-1)),
    pscale(pmul(r1, pmul(r5, r12)), D(-1)),
    pscale(pmul(r1, pmul(r6, r11)), D(-1)),
    pscale(pmul(r1, pmul(r7, r10)), D(-1)),
    pscale(pmul(r1, pmul(r8, r9)), D(-1)),
    pscale(pmul(r2_2, r14), D(-1) / D(2)),
    pscale(pmul(r2, pmul(r3, r13)), D(-1)),
    pscale(pmul(r2, pmul(r4, r12)), D(-1)),
    pscale(pmul(r2, pmul(r5, r11)), D(-1)),
    pscale(pmul(r2, pmul(r6, r10)), D(-1)),
    pscale(pmul(r2, pmul(r7, r9)), D(-1)),
    pscale(pmul(r2, r8_2), D(-1) / D(2)),
    pscale(pmul(r3_2, r12), D(-1) / D(2)),
    pscale(pmul(r3, pmul(r4, r11)), D(-1)),
    pscale(pmul(r3, pmul(r5, r10)), D(-1)),
    pscale(pmul(r3, pmul(r6, r9)), D(-1)),
    pscale(pmul(r3, pmul(r7, r8)), D(-1)),
    pscale(pmul(r4_2, r10), D(-1) / D(2)),
    pscale(pmul(r4, pmul(r5, r9)), D(-1)),
    pscale(pmul(r4, pmul(r6, r8)), D(-1)),
    pscale(pmul(r4, r7_2), D(-1) / D(2)),
    pscale(pmul(r5_2, r8), D(-1) / D(2)),
    pscale(pmul(r5, pmul(r6, r7)), D(-1)),
    pscale(r6_3, D(-1) / D(6)),
    pscale(pmul(r1_4, r14), D(1) / D(24)),
    pscale(pmul(r1_3, pmul(r2, r13)), D(1) / D(6)),
    pscale(pmul(r1_3, pmul(r3, r12)), D(1) / D(6)),
    pscale(pmul(r1_3, pmul(r4, r11)), D(1) / D(6)),
    pscale(pmul(r1_3, pmul(r5, r10)), D(1) / D(6)),
    pscale(pmul(r1_3, pmul(r6, r9)), D(1) / D(6)),
    pscale(pmul(r1_3, pmul(r7, r8)), D(1) / D(6)),
    pscale(pmul(r1_2, pmul(r2_2, r12)), D(1) / D(4)),
    pscale(pmul(r1_2, pmul(r2, pmul(r3, r11))), D(1) / D(2)),
    pscale(pmul(r1_2, pmul(r2, pmul(r4, r10))), D(1) / D(2)),
    pscale(pmul(r1_2, pmul(r2, pmul(r5, r9))), D(1) / D(2)),
    pscale(pmul(r1_2, pmul(r2, pmul(r6, r8))), D(1) / D(2)),
    pscale(pmul(r1_2, pmul(r2, r7_2)), D(1) / D(4)),
    pscale(pmul(r1_2, pmul(r3_2, r10)), D(1) / D(4)),
    pscale(pmul(r1_2, pmul(r3, pmul(r4, r9))), D(1) / D(2)),
    pscale(pmul(r1_2, pmul(r3, pmul(r5, r8))), D(1) / D(2)),
    pscale(pmul(r1_2, pmul(r3, pmul(r6, r7))), D(1) / D(2)),
    pscale(pmul(r1_2, pmul(r4_2, r8)), D(1) / D(4)),
    pscale(pmul(r1_2, pmul(r4, pmul(r5, r7))), D(1) / D(2)),
    pscale(pmul(r1_2, pmul(r4, r6_2)), D(1) / D(4)),
    pscale(pmul(r1_2, pmul(r5_2, r6)), D(1) / D(4)),
    pscale(pmul(r1, pmul(r2_3, r11)), D(1) / D(6)),
    pscale(pmul(r1, pmul(r2_2, pmul(r3, r10))), D(1) / D(2)),
    pscale(pmul(r1, pmul(r2_2, pmul(r4, r9))), D(1) / D(2)),
    pscale(pmul(r1, pmul(r2_2, pmul(r5, r8))), D(1) / D(2)),
    pscale(pmul(r1, pmul(r2_2, pmul(r6, r7))), D(1) / D(2)),
    pscale(pmul(r1, pmul(r2, pmul(r3_2, r9))), D(1) / D(2)),
    pscale(pmul(r1, pmul(r2, pmul(r3, pmul(r4, r8)))), D(1)),
    pscale(pmul(r1, pmul(r2, pmul(r3, pmul(r5, r7)))), D(1)),
    pscale(pmul(r1, pmul(r2, pmul(r3, r6_2))), D(1) / D(2)),
    pscale(pmul(r1, pmul(r2, pmul(r4_2, r7))), D(1) / D(2)),
    pscale(pmul(r1, pmul(r2, pmul(r4, pmul(r5, r6)))), D(1)),
    pscale(pmul(r1, pmul(r2, r5_3)), D(1) / D(6)),
    pscale(pmul(r1, pmul(r3_3, r8)), D(1) / D(6)),
    pscale(pmul(r1, pmul(r3_2, pmul(r4, r7))), D(1) / D(2)),
    pscale(pmul(r1, pmul(r3_2, pmul(r5, r6))), D(1) / D(2)),
    pscale(pmul(r1, pmul(r3, pmul(r4_2, r6))), D(1) / D(2)),
    pscale(pmul(r1, pmul(r3, pmul(r4, r5_2))), D(1) / D(2)),
    pscale(pmul(r1, pmul(r4_3, r5)), D(1) / D(6)),
    pscale(pmul(r2_4, r10), D(1) / D(24)),
    pscale(pmul(r2_3, pmul(r3, r9)), D(1) / D(6)),
    pscale(pmul(r2_3, pmul(r4, r8)), D(1) / D(6)),
    pscale(pmul(r2_3, pmul(r5, r7)), D(1) / D(6)),
    pscale(pmul(r2_3, r6_2), D(1) / D(12)),
    pscale(pmul(r2_2, pmul(r3_2, r8)), D(1) / D(4)),
    pscale(pmul(r2_2, pmul(r3, pmul(r4, r7))), D(1) / D(2)),
    pscale(pmul(r2_2, pmul(r3, pmul(r5, r6))), D(1) / D(2)),
    pscale(pmul(r2_2, pmul(r4_2, r6)), D(1) / D(4)),
    pscale(pmul(r2_2, pmul(r4, r5_2)), D(1) / D(4)),
    pscale(pmul(r2, pmul(r3_3, r7)), D(1) / D(6)),
    pscale(pmul(r2, pmul(r3_2, pmul(r4, r6))), D(1) / D(2)),
    pscale(pmul(r2, pmul(r3_2, r5_2)), D(1) / D(4)),
    pscale(pmul(r2, pmul(r3, pmul(r4_2, r5))), D(1) / D(2)),
    pscale(pmul(r2, r4_4), D(1) / D(24)),
    pscale(pmul(r3_4, r6), D(1) / D(24)),
    pscale(pmul(r3_3, pmul(r4, r5)), D(1) / D(6)),
    pscale(pmul(r3_2, r4_3), D(1) / D(12)),
    pscale(pmul(r1_6, r12), D(-1) / D(720)),
    pscale(pmul(r1_5, pmul(r2, r11)), D(-1) / D(120)),
    pscale(pmul(r1_5, pmul(r3, r10)), D(-1) / D(120)),
    pscale(pmul(r1_5, pmul(r4, r9)), D(-1) / D(120)),
    pscale(pmul(r1_5, pmul(r5, r8)), D(-1) / D(120)),
    pscale(pmul(r1_5, pmul(r6, r7)), D(-1) / D(120)),
    pscale(pmul(r1_4, pmul(r2_2, r10)), D(-1) / D(48)),
    pscale(pmul(r1_4, pmul(r2, pmul(r3, r9))), D(-1) / D(24)),
    pscale(pmul(r1_4, pmul(r2, pmul(r4, r8))), D(-1) / D(24)),
    pscale(pmul(r1_4, pmul(r2, pmul(r5, r7))), D(-1) / D(24)),
    pscale(pmul(r1_4, pmul(r2, r6_2)), D(-1) / D(48)),
    pscale(pmul(r1_4, pmul(r3_2, r8)), D(-1) / D(48)),
    pscale(pmul(r1_4, pmul(r3, pmul(r4, r7))), D(-1) / D(24)),
    pscale(pmul(r1_4, pmul(r3, pmul(r5, r6))), D(-1) / D(24)),
    pscale(pmul(r1_4, pmul(r4_2, r6)), D(-1) / D(48)),
    pscale(pmul(r1_4, pmul(r4, r5_2)), D(-1) / D(48)),
    pscale(pmul(r1_3, pmul(r2_3, r9)), D(-1) / D(36)),
    pscale(pmul(r1_3, pmul(r2_2, pmul(r3, r8))), D(-1) / D(12)),
    pscale(pmul(r1_3, pmul(r2_2, pmul(r4, r7))), D(-1) / D(12)),
    pscale(pmul(r1_3, pmul(r2_2, pmul(r5, r6))), D(-1) / D(12)),
    pscale(pmul(r1_3, pmul(r2, pmul(r3_2, r7))), D(-1) / D(12)),
    pscale(pmul(r1_3, pmul(r2, pmul(r3, pmul(r4, r6)))), D(-1) / D(6)),
    pscale(pmul(r1_3, pmul(r2, pmul(r3, r5_2))), D(-1) / D(12)),
    pscale(pmul(r1_3, pmul(r2, pmul(r4_2, r5))), D(-1) / D(12)),
    pscale(pmul(r1_3, pmul(r3_3, r6)), D(-1) / D(36)),
    pscale(pmul(r1_3, pmul(r3_2, pmul(r4, r5))), D(-1) / D(12)),
    pscale(pmul(r1_3, pmul(r3, r4_3)), D(-1) / D(36)),
    pscale(pmul(r1_2, pmul(r2_4, r8)), D(-1) / D(48)),
    pscale(pmul(r1_2, pmul(r2_3, pmul(r3, r7))), D(-1) / D(12)),
    pscale(pmul(r1_2, pmul(r2_3, pmul(r4, r6))), D(-1) / D(12)),
    pscale(pmul(r1_2, pmul(r2_3, r5_2)), D(-1) / D(24)),
    pscale(pmul(r1_2, pmul(r2_2, pmul(r3_2, r6))), D(-1) / D(8)),
    pscale(pmul(r1_2, pmul(r2_2, pmul(r3, pmul(r4, r5)))), D(-1) / D(4)),
    pscale(pmul(r1_2, pmul(r2_2, r4_3)), D(-1) / D(24)),
    pscale(pmul(r1_2, pmul(r2, pmul(r3_3, r5))), D(-1) / D(12)),
    pscale(pmul(r1_2, pmul(r2, pmul(r3_2, r4_2))), D(-1) / D(8)),
    pscale(pmul(r1_2, pmul(r3_4, r4)), D(-1) / D(48)),
    pscale(pmul(r1, pmul(r2_5, r7)), D(-1) / D(120)),
    pscale(pmul(r1, pmul(r2_4, pmul(r3, r6))), D(-1) / D(24)),
    pscale(pmul(r1, pmul(r2_4, pmul(r4, r5))), D(-1) / D(24)),
    pscale(pmul(r1, pmul(r2_3, pmul(r3_2, r5))), D(-1) / D(12)),
    pscale(pmul(r1, pmul(r2_3, pmul(r3, r4_2))), D(-1) / D(12)),
    pscale(pmul(r1, pmul(r2_2, pmul(r3_3, r4))), D(-1) / D(12)),
    pscale(pmul(r1, pmul(r2, r3_5)), D(-1) / D(120)),
    pscale(pmul(r2_6, r6), D(-1) / D(720)),
    pscale(pmul(r2_5, pmul(r3, r5)), D(-1) / D(120)),
    pscale(pmul(r2_5, r4_2), D(-1) / D(240)),
    pscale(pmul(r2_4, pmul(r3_2, r4)), D(-1) / D(48)),
    pscale(pmul(r2_3, r3_4), D(-1) / D(144)),
    pscale(pmul(r1_8, r10), D(1) / D(40320)),
    pscale(pmul(r1_7, pmul(r2, r9)), D(1) / D(5040)),
    pscale(pmul(r1_7, pmul(r3, r8)), D(1) / D(5040)),
    pscale(pmul(r1_7, pmul(r4, r7)), D(1) / D(5040)),
    pscale(pmul(r1_7, pmul(r5, r6)), D(1) / D(5040)),
    pscale(pmul(r1_6, pmul(r2_2, r8)), D(1) / D(1440)),
    pscale(pmul(r1_6, pmul(r2, pmul(r3, r7))), D(1) / D(720)),
    pscale(pmul(r1_6, pmul(r2, pmul(r4, r6))), D(1) / D(720)),
    pscale(pmul(r1_6, pmul(r2, r5_2)), D(1) / D(1440)),
    pscale(pmul(r1_6, pmul(r3_2, r6)), D(1) / D(1440)),
    pscale(pmul(r1_6, pmul(r3, pmul(r4, r5))), D(1) / D(720)),
    pscale(pmul(r1_6, r4_3), D(1) / D(4320)),
    pscale(pmul(r1_5, pmul(r2_3, r7)), D(1) / D(720)),
    pscale(pmul(r1_5, pmul(r2_2, pmul(r3, r6))), D(1) / D(240)),
    pscale(pmul(r1_5, pmul(r2_2, pmul(r4, r5))), D(1) / D(240)),
    pscale(pmul(r1_5, pmul(r2, pmul(r3_2, r5))), D(1) / D(240)),
    pscale(pmul(r1_5, pmul(r2, pmul(r3, r4_2))), D(1) / D(240)),
    pscale(pmul(r1_5, pmul(r3_3, r4)), D(1) / D(720)),
    pscale(pmul(r1_4, pmul(r2_4, r6)), D(1) / D(576)),
    pscale(pmul(r1_4, pmul(r2_3, pmul(r3, r5))), D(1) / D(144)),
    pscale(pmul(r1_4, pmul(r2_3, r4_2)), D(1) / D(288)),
    pscale(pmul(r1_4, pmul(r2_2, pmul(r3_2, r4))), D(1) / D(96)),
    pscale(pmul(r1_4, pmul(r2, r3_4)), D(1) / D(576)),
    pscale(pmul(r1_3, pmul(r2_5, r5)), D(1) / D(720)),
    pscale(pmul(r1_3, pmul(r2_4, pmul(r3, r4))), D(1) / D(144)),
    pscale(pmul(r1_3, pmul(r2_3, r3_3)), D(1) / D(216)),
    pscale(pmul(r1_2, pmul(r2_6, r4)), D(1) / D(1440)),
    pscale(pmul(r1_2, pmul(r2_5, r3_2)), D(1) / D(480)),
    pscale(pmul(r1, pmul(r2_7, r3)), D(1) / D(5040)),
    pscale(r2_9, D(1) / D(362880)),
    pscale(pmul(r1_10, r8), D(-1) / D(3628800)),
    pscale(pmul(r1_9, pmul(r2, r7)), D(-1) / D(362880)),
    pscale(pmul(r1_9, pmul(r3, r6)), D(-1) / D(362880)),
    pscale(pmul(r1_9, pmul(r4, r5)), D(-1) / D(362880)),
    pscale(pmul(r1_8, pmul(r2_2, r6)), D(-1) / D(80640)),
    pscale(pmul(r1_8, pmul(r2, pmul(r3, r5))), D(-1) / D(40320)),
    pscale(pmul(r1_8, pmul(r2, r4_2)), D(-1) / D(80640)),
    pscale(pmul(r1_8, pmul(r3_2, r4)), D(-1) / D(80640)),
    pscale(pmul(r1_7, pmul(r2_3, r5)), D(-1) / D(30240)),
    pscale(pmul(r1_7, pmul(r2_2, pmul(r3, r4))), D(-1) / D(10080)),
    pscale(pmul(r1_7, pmul(r2, r3_3)), D(-1) / D(30240)),
    pscale(pmul(r1_6, pmul(r2_4, r4)), D(-1) / D(17280)),
    pscale(pmul(r1_6, pmul(r2_3, r3_2)), D(-1) / D(8640)),
    pscale(pmul(r1_5, pmul(r2_5, r3)), D(-1) / D(14400)),
    pscale(pmul(r1_4, r2_7), D(-1) / D(120960)),
    pscale(pmul(r1_12, r6), D(1) / D(479001600)),
    pscale(pmul(r1_11, pmul(r2, r5)), D(1) / D(39916800)),
    pscale(pmul(r1_11, pmul(r3, r4)), D(1) / D(39916800)),
    pscale(pmul(r1_10, pmul(r2_2, r4)), D(1) / D(7257600)),
    pscale(pmul(r1_10, pmul(r2, r3_2)), D(1) / D(7257600)),
    pscale(pmul(r1_9, pmul(r2_3, r3)), D(1) / D(2177280)),
    pscale(pmul(r1_8, r2_5), D(1) / D(4838400)),
    pscale(pmul(r1_14, r4), D(-1) / D(87178291200)),
    pscale(pmul(r1_13, pmul(r2, r3)), D(-1) / D(6227020800)),
    pscale(pmul(r1_12, r2_3), D(-1) / D(2874009600)),
    pscale(pmul(r1_16, r2), D(1) / D(20922789888000)),
)
J_poly = padd(pscale(cos18, SQ2 * half),
              pscale(padd(pmul(const(sinA), b18), pmul(a1, b17),
                          pmul(a2, b16), pmul(a3, b15), pmul(a4, b14),
                          pmul(a5, b13), pmul(a6, b12), pmul(a7, b11),
                          pmul(a8, b10), pmul(a9, b9), pmul(a10, b8),
                          pmul(a11, b7), pmul(a12, b6), pmul(a13, b5),
                          pmul(a14, b4), pmul(a15, b3),
                          pmul(a16, b2), pmul(a17, b1),
                          pscale(a18, sinB)), 2))

# ---------- nineteenth order (for e19) ----------
p19 = padd(pmul(pscale(VAR, TAU), pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, VAR)))))))))))))))))),   # tau(b^19+2b^18)
          pscale(pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, VAR))))))))))))))))), 2 * TAU))
q19 = padd(pmul(pscale(VAR, TAU), pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, VAR)))))))))))))))))),   # tau(b^19+b^18/2)
          pscale(pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, VAR))))))))))))))))), TAU * half))
r19 = pscale(pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, pmul(VAR, VAR))))))))))))))))), 2 * TAU)        # 2 tau b^18
# additional named power poly (19 is PRIME, like 17: only p1^19 is new;
# all other (v,c) with v*c <= 18 already exist from orders 2..18)
p1_19 = pmul(p1_18, p1)
q1_19 = pmul(q1_18, q1)
r1_19 = pmul(r1_18, r1)
# a19/b19/cos19 machine-generated from the composition table
# (multiset coefficient = perms/m! = 1/prod(cnt!); [sin X]_19 =
# sum_{m odd} (-1)^((m-1)/2)[X^m]_19/m!, [cos X]_19 likewise m even):
a19 = padd(
    pscale(p19, cosA),   # [sin X]_19 m=1
    pscale(pmul(p1, p18), sinA * D(-1)),
    pscale(pmul(p2, p17), sinA * D(-1)),
    pscale(pmul(p3, p16), sinA * D(-1)),
    pscale(pmul(p4, p15), sinA * D(-1)),
    pscale(pmul(p5, p14), sinA * D(-1)),
    pscale(pmul(p6, p13), sinA * D(-1)),
    pscale(pmul(p7, p12), sinA * D(-1)),
    pscale(pmul(p8, p11), sinA * D(-1)),
    pscale(pmul(p9, p10), sinA * D(-1)),
    pscale(pmul(p1_3, p16), sinA * D(1) / D(6)),
    pscale(pmul(p1_2, pmul(p2, p15)), sinA * D(1) / D(2)),
    pscale(pmul(p1_2, pmul(p3, p14)), sinA * D(1) / D(2)),
    pscale(pmul(p1_2, pmul(p4, p13)), sinA * D(1) / D(2)),
    pscale(pmul(p1_2, pmul(p5, p12)), sinA * D(1) / D(2)),
    pscale(pmul(p1_2, pmul(p6, p11)), sinA * D(1) / D(2)),
    pscale(pmul(p1_2, pmul(p7, p10)), sinA * D(1) / D(2)),
    pscale(pmul(p1_2, pmul(p8, p9)), sinA * D(1) / D(2)),
    pscale(pmul(p1, pmul(p2_2, p14)), sinA * D(1) / D(2)),
    pscale(pmul(p1, pmul(p2, pmul(p3, p13))), sinA * D(1)),
    pscale(pmul(p1, pmul(p2, pmul(p4, p12))), sinA * D(1)),
    pscale(pmul(p1, pmul(p2, pmul(p5, p11))), sinA * D(1)),
    pscale(pmul(p1, pmul(p2, pmul(p6, p10))), sinA * D(1)),
    pscale(pmul(p1, pmul(p2, pmul(p7, p9))), sinA * D(1)),
    pscale(pmul(p1, pmul(p2, p8_2)), sinA * D(1) / D(2)),
    pscale(pmul(p1, pmul(p3_2, p12)), sinA * D(1) / D(2)),
    pscale(pmul(p1, pmul(p3, pmul(p4, p11))), sinA * D(1)),
    pscale(pmul(p1, pmul(p3, pmul(p5, p10))), sinA * D(1)),
    pscale(pmul(p1, pmul(p3, pmul(p6, p9))), sinA * D(1)),
    pscale(pmul(p1, pmul(p3, pmul(p7, p8))), sinA * D(1)),
    pscale(pmul(p1, pmul(p4_2, p10)), sinA * D(1) / D(2)),
    pscale(pmul(p1, pmul(p4, pmul(p5, p9))), sinA * D(1)),
    pscale(pmul(p1, pmul(p4, pmul(p6, p8))), sinA * D(1)),
    pscale(pmul(p1, pmul(p4, p7_2)), sinA * D(1) / D(2)),
    pscale(pmul(p1, pmul(p5_2, p8)), sinA * D(1) / D(2)),
    pscale(pmul(p1, pmul(p5, pmul(p6, p7))), sinA * D(1)),
    pscale(pmul(p1, p6_3), sinA * D(1) / D(6)),
    pscale(pmul(p2_3, p13), sinA * D(1) / D(6)),
    pscale(pmul(p2_2, pmul(p3, p12)), sinA * D(1) / D(2)),
    pscale(pmul(p2_2, pmul(p4, p11)), sinA * D(1) / D(2)),
    pscale(pmul(p2_2, pmul(p5, p10)), sinA * D(1) / D(2)),
    pscale(pmul(p2_2, pmul(p6, p9)), sinA * D(1) / D(2)),
    pscale(pmul(p2_2, pmul(p7, p8)), sinA * D(1) / D(2)),
    pscale(pmul(p2, pmul(p3_2, p11)), sinA * D(1) / D(2)),
    pscale(pmul(p2, pmul(p3, pmul(p4, p10))), sinA * D(1)),
    pscale(pmul(p2, pmul(p3, pmul(p5, p9))), sinA * D(1)),
    pscale(pmul(p2, pmul(p3, pmul(p6, p8))), sinA * D(1)),
    pscale(pmul(p2, pmul(p3, p7_2)), sinA * D(1) / D(2)),
    pscale(pmul(p2, pmul(p4_2, p9)), sinA * D(1) / D(2)),
    pscale(pmul(p2, pmul(p4, pmul(p5, p8))), sinA * D(1)),
    pscale(pmul(p2, pmul(p4, pmul(p6, p7))), sinA * D(1)),
    pscale(pmul(p2, pmul(p5_2, p7)), sinA * D(1) / D(2)),
    pscale(pmul(p2, pmul(p5, p6_2)), sinA * D(1) / D(2)),
    pscale(pmul(p3_3, p10), sinA * D(1) / D(6)),
    pscale(pmul(p3_2, pmul(p4, p9)), sinA * D(1) / D(2)),
    pscale(pmul(p3_2, pmul(p5, p8)), sinA * D(1) / D(2)),
    pscale(pmul(p3_2, pmul(p6, p7)), sinA * D(1) / D(2)),
    pscale(pmul(p3, pmul(p4_2, p8)), sinA * D(1) / D(2)),
    pscale(pmul(p3, pmul(p4, pmul(p5, p7))), sinA * D(1)),
    pscale(pmul(p3, pmul(p4, p6_2)), sinA * D(1) / D(2)),
    pscale(pmul(p3, pmul(p5_2, p6)), sinA * D(1) / D(2)),
    pscale(pmul(p4_3, p7), sinA * D(1) / D(6)),
    pscale(pmul(p4_2, pmul(p5, p6)), sinA * D(1) / D(2)),
    pscale(pmul(p4, p5_3), sinA * D(1) / D(6)),
    pscale(pmul(p1_5, p14), sinA * D(-1) / D(120)),
    pscale(pmul(p1_4, pmul(p2, p13)), sinA * D(-1) / D(24)),
    pscale(pmul(p1_4, pmul(p3, p12)), sinA * D(-1) / D(24)),
    pscale(pmul(p1_4, pmul(p4, p11)), sinA * D(-1) / D(24)),
    pscale(pmul(p1_4, pmul(p5, p10)), sinA * D(-1) / D(24)),
    pscale(pmul(p1_4, pmul(p6, p9)), sinA * D(-1) / D(24)),
    pscale(pmul(p1_4, pmul(p7, p8)), sinA * D(-1) / D(24)),
    pscale(pmul(p1_3, pmul(p2_2, p12)), sinA * D(-1) / D(12)),
    pscale(pmul(p1_3, pmul(p2, pmul(p3, p11))), sinA * D(-1) / D(6)),
    pscale(pmul(p1_3, pmul(p2, pmul(p4, p10))), sinA * D(-1) / D(6)),
    pscale(pmul(p1_3, pmul(p2, pmul(p5, p9))), sinA * D(-1) / D(6)),
    pscale(pmul(p1_3, pmul(p2, pmul(p6, p8))), sinA * D(-1) / D(6)),
    pscale(pmul(p1_3, pmul(p2, p7_2)), sinA * D(-1) / D(12)),
    pscale(pmul(p1_3, pmul(p3_2, p10)), sinA * D(-1) / D(12)),
    pscale(pmul(p1_3, pmul(p3, pmul(p4, p9))), sinA * D(-1) / D(6)),
    pscale(pmul(p1_3, pmul(p3, pmul(p5, p8))), sinA * D(-1) / D(6)),
    pscale(pmul(p1_3, pmul(p3, pmul(p6, p7))), sinA * D(-1) / D(6)),
    pscale(pmul(p1_3, pmul(p4_2, p8)), sinA * D(-1) / D(12)),
    pscale(pmul(p1_3, pmul(p4, pmul(p5, p7))), sinA * D(-1) / D(6)),
    pscale(pmul(p1_3, pmul(p4, p6_2)), sinA * D(-1) / D(12)),
    pscale(pmul(p1_3, pmul(p5_2, p6)), sinA * D(-1) / D(12)),
    pscale(pmul(p1_2, pmul(p2_3, p11)), sinA * D(-1) / D(12)),
    pscale(pmul(p1_2, pmul(p2_2, pmul(p3, p10))), sinA * D(-1) / D(4)),
    pscale(pmul(p1_2, pmul(p2_2, pmul(p4, p9))), sinA * D(-1) / D(4)),
    pscale(pmul(p1_2, pmul(p2_2, pmul(p5, p8))), sinA * D(-1) / D(4)),
    pscale(pmul(p1_2, pmul(p2_2, pmul(p6, p7))), sinA * D(-1) / D(4)),
    pscale(pmul(p1_2, pmul(p2, pmul(p3_2, p9))), sinA * D(-1) / D(4)),
    pscale(pmul(p1_2, pmul(p2, pmul(p3, pmul(p4, p8)))), sinA * D(-1) / D(2)),
    pscale(pmul(p1_2, pmul(p2, pmul(p3, pmul(p5, p7)))), sinA * D(-1) / D(2)),
    pscale(pmul(p1_2, pmul(p2, pmul(p3, p6_2))), sinA * D(-1) / D(4)),
    pscale(pmul(p1_2, pmul(p2, pmul(p4_2, p7))), sinA * D(-1) / D(4)),
    pscale(pmul(p1_2, pmul(p2, pmul(p4, pmul(p5, p6)))), sinA * D(-1) / D(2)),
    pscale(pmul(p1_2, pmul(p2, p5_3)), sinA * D(-1) / D(12)),
    pscale(pmul(p1_2, pmul(p3_3, p8)), sinA * D(-1) / D(12)),
    pscale(pmul(p1_2, pmul(p3_2, pmul(p4, p7))), sinA * D(-1) / D(4)),
    pscale(pmul(p1_2, pmul(p3_2, pmul(p5, p6))), sinA * D(-1) / D(4)),
    pscale(pmul(p1_2, pmul(p3, pmul(p4_2, p6))), sinA * D(-1) / D(4)),
    pscale(pmul(p1_2, pmul(p3, pmul(p4, p5_2))), sinA * D(-1) / D(4)),
    pscale(pmul(p1_2, pmul(p4_3, p5)), sinA * D(-1) / D(12)),
    pscale(pmul(p1, pmul(p2_4, p10)), sinA * D(-1) / D(24)),
    pscale(pmul(p1, pmul(p2_3, pmul(p3, p9))), sinA * D(-1) / D(6)),
    pscale(pmul(p1, pmul(p2_3, pmul(p4, p8))), sinA * D(-1) / D(6)),
    pscale(pmul(p1, pmul(p2_3, pmul(p5, p7))), sinA * D(-1) / D(6)),
    pscale(pmul(p1, pmul(p2_3, p6_2)), sinA * D(-1) / D(12)),
    pscale(pmul(p1, pmul(p2_2, pmul(p3_2, p8))), sinA * D(-1) / D(4)),
    pscale(pmul(p1, pmul(p2_2, pmul(p3, pmul(p4, p7)))), sinA * D(-1) / D(2)),
    pscale(pmul(p1, pmul(p2_2, pmul(p3, pmul(p5, p6)))), sinA * D(-1) / D(2)),
    pscale(pmul(p1, pmul(p2_2, pmul(p4_2, p6))), sinA * D(-1) / D(4)),
    pscale(pmul(p1, pmul(p2_2, pmul(p4, p5_2))), sinA * D(-1) / D(4)),
    pscale(pmul(p1, pmul(p2, pmul(p3_3, p7))), sinA * D(-1) / D(6)),
    pscale(pmul(p1, pmul(p2, pmul(p3_2, pmul(p4, p6)))), sinA * D(-1) / D(2)),
    pscale(pmul(p1, pmul(p2, pmul(p3_2, p5_2))), sinA * D(-1) / D(4)),
    pscale(pmul(p1, pmul(p2, pmul(p3, pmul(p4_2, p5)))), sinA * D(-1) / D(2)),
    pscale(pmul(p1, pmul(p2, p4_4)), sinA * D(-1) / D(24)),
    pscale(pmul(p1, pmul(p3_4, p6)), sinA * D(-1) / D(24)),
    pscale(pmul(p1, pmul(p3_3, pmul(p4, p5))), sinA * D(-1) / D(6)),
    pscale(pmul(p1, pmul(p3_2, p4_3)), sinA * D(-1) / D(12)),
    pscale(pmul(p2_5, p9), sinA * D(-1) / D(120)),
    pscale(pmul(p2_4, pmul(p3, p8)), sinA * D(-1) / D(24)),
    pscale(pmul(p2_4, pmul(p4, p7)), sinA * D(-1) / D(24)),
    pscale(pmul(p2_4, pmul(p5, p6)), sinA * D(-1) / D(24)),
    pscale(pmul(p2_3, pmul(p3_2, p7)), sinA * D(-1) / D(12)),
    pscale(pmul(p2_3, pmul(p3, pmul(p4, p6))), sinA * D(-1) / D(6)),
    pscale(pmul(p2_3, pmul(p3, p5_2)), sinA * D(-1) / D(12)),
    pscale(pmul(p2_3, pmul(p4_2, p5)), sinA * D(-1) / D(12)),
    pscale(pmul(p2_2, pmul(p3_3, p6)), sinA * D(-1) / D(12)),
    pscale(pmul(p2_2, pmul(p3_2, pmul(p4, p5))), sinA * D(-1) / D(4)),
    pscale(pmul(p2_2, pmul(p3, p4_3)), sinA * D(-1) / D(12)),
    pscale(pmul(p2, pmul(p3_4, p5)), sinA * D(-1) / D(24)),
    pscale(pmul(p2, pmul(p3_3, p4_2)), sinA * D(-1) / D(12)),
    pscale(pmul(p3_5, p4), sinA * D(-1) / D(120)),
    pscale(pmul(p1_7, p12), sinA * D(1) / D(5040)),
    pscale(pmul(p1_6, pmul(p2, p11)), sinA * D(1) / D(720)),
    pscale(pmul(p1_6, pmul(p3, p10)), sinA * D(1) / D(720)),
    pscale(pmul(p1_6, pmul(p4, p9)), sinA * D(1) / D(720)),
    pscale(pmul(p1_6, pmul(p5, p8)), sinA * D(1) / D(720)),
    pscale(pmul(p1_6, pmul(p6, p7)), sinA * D(1) / D(720)),
    pscale(pmul(p1_5, pmul(p2_2, p10)), sinA * D(1) / D(240)),
    pscale(pmul(p1_5, pmul(p2, pmul(p3, p9))), sinA * D(1) / D(120)),
    pscale(pmul(p1_5, pmul(p2, pmul(p4, p8))), sinA * D(1) / D(120)),
    pscale(pmul(p1_5, pmul(p2, pmul(p5, p7))), sinA * D(1) / D(120)),
    pscale(pmul(p1_5, pmul(p2, p6_2)), sinA * D(1) / D(240)),
    pscale(pmul(p1_5, pmul(p3_2, p8)), sinA * D(1) / D(240)),
    pscale(pmul(p1_5, pmul(p3, pmul(p4, p7))), sinA * D(1) / D(120)),
    pscale(pmul(p1_5, pmul(p3, pmul(p5, p6))), sinA * D(1) / D(120)),
    pscale(pmul(p1_5, pmul(p4_2, p6)), sinA * D(1) / D(240)),
    pscale(pmul(p1_5, pmul(p4, p5_2)), sinA * D(1) / D(240)),
    pscale(pmul(p1_4, pmul(p2_3, p9)), sinA * D(1) / D(144)),
    pscale(pmul(p1_4, pmul(p2_2, pmul(p3, p8))), sinA * D(1) / D(48)),
    pscale(pmul(p1_4, pmul(p2_2, pmul(p4, p7))), sinA * D(1) / D(48)),
    pscale(pmul(p1_4, pmul(p2_2, pmul(p5, p6))), sinA * D(1) / D(48)),
    pscale(pmul(p1_4, pmul(p2, pmul(p3_2, p7))), sinA * D(1) / D(48)),
    pscale(pmul(p1_4, pmul(p2, pmul(p3, pmul(p4, p6)))), sinA * D(1) / D(24)),
    pscale(pmul(p1_4, pmul(p2, pmul(p3, p5_2))), sinA * D(1) / D(48)),
    pscale(pmul(p1_4, pmul(p2, pmul(p4_2, p5))), sinA * D(1) / D(48)),
    pscale(pmul(p1_4, pmul(p3_3, p6)), sinA * D(1) / D(144)),
    pscale(pmul(p1_4, pmul(p3_2, pmul(p4, p5))), sinA * D(1) / D(48)),
    pscale(pmul(p1_4, pmul(p3, p4_3)), sinA * D(1) / D(144)),
    pscale(pmul(p1_3, pmul(p2_4, p8)), sinA * D(1) / D(144)),
    pscale(pmul(p1_3, pmul(p2_3, pmul(p3, p7))), sinA * D(1) / D(36)),
    pscale(pmul(p1_3, pmul(p2_3, pmul(p4, p6))), sinA * D(1) / D(36)),
    pscale(pmul(p1_3, pmul(p2_3, p5_2)), sinA * D(1) / D(72)),
    pscale(pmul(p1_3, pmul(p2_2, pmul(p3_2, p6))), sinA * D(1) / D(24)),
    pscale(pmul(p1_3, pmul(p2_2, pmul(p3, pmul(p4, p5)))), sinA * D(1) / D(12)),
    pscale(pmul(p1_3, pmul(p2_2, p4_3)), sinA * D(1) / D(72)),
    pscale(pmul(p1_3, pmul(p2, pmul(p3_3, p5))), sinA * D(1) / D(36)),
    pscale(pmul(p1_3, pmul(p2, pmul(p3_2, p4_2))), sinA * D(1) / D(24)),
    pscale(pmul(p1_3, pmul(p3_4, p4)), sinA * D(1) / D(144)),
    pscale(pmul(p1_2, pmul(p2_5, p7)), sinA * D(1) / D(240)),
    pscale(pmul(p1_2, pmul(p2_4, pmul(p3, p6))), sinA * D(1) / D(48)),
    pscale(pmul(p1_2, pmul(p2_4, pmul(p4, p5))), sinA * D(1) / D(48)),
    pscale(pmul(p1_2, pmul(p2_3, pmul(p3_2, p5))), sinA * D(1) / D(24)),
    pscale(pmul(p1_2, pmul(p2_3, pmul(p3, p4_2))), sinA * D(1) / D(24)),
    pscale(pmul(p1_2, pmul(p2_2, pmul(p3_3, p4))), sinA * D(1) / D(24)),
    pscale(pmul(p1_2, pmul(p2, p3_5)), sinA * D(1) / D(240)),
    pscale(pmul(p1, pmul(p2_6, p6)), sinA * D(1) / D(720)),
    pscale(pmul(p1, pmul(p2_5, pmul(p3, p5))), sinA * D(1) / D(120)),
    pscale(pmul(p1, pmul(p2_5, p4_2)), sinA * D(1) / D(240)),
    pscale(pmul(p1, pmul(p2_4, pmul(p3_2, p4))), sinA * D(1) / D(48)),
    pscale(pmul(p1, pmul(p2_3, p3_4)), sinA * D(1) / D(144)),
    pscale(pmul(p2_7, p5), sinA * D(1) / D(5040)),
    pscale(pmul(p2_6, pmul(p3, p4)), sinA * D(1) / D(720)),
    pscale(pmul(p2_5, p3_3), sinA * D(1) / D(720)),
    pscale(pmul(p1_9, p10), sinA * D(-1) / D(362880)),
    pscale(pmul(p1_8, pmul(p2, p9)), sinA * D(-1) / D(40320)),
    pscale(pmul(p1_8, pmul(p3, p8)), sinA * D(-1) / D(40320)),
    pscale(pmul(p1_8, pmul(p4, p7)), sinA * D(-1) / D(40320)),
    pscale(pmul(p1_8, pmul(p5, p6)), sinA * D(-1) / D(40320)),
    pscale(pmul(p1_7, pmul(p2_2, p8)), sinA * D(-1) / D(10080)),
    pscale(pmul(p1_7, pmul(p2, pmul(p3, p7))), sinA * D(-1) / D(5040)),
    pscale(pmul(p1_7, pmul(p2, pmul(p4, p6))), sinA * D(-1) / D(5040)),
    pscale(pmul(p1_7, pmul(p2, p5_2)), sinA * D(-1) / D(10080)),
    pscale(pmul(p1_7, pmul(p3_2, p6)), sinA * D(-1) / D(10080)),
    pscale(pmul(p1_7, pmul(p3, pmul(p4, p5))), sinA * D(-1) / D(5040)),
    pscale(pmul(p1_7, p4_3), sinA * D(-1) / D(30240)),
    pscale(pmul(p1_6, pmul(p2_3, p7)), sinA * D(-1) / D(4320)),
    pscale(pmul(p1_6, pmul(p2_2, pmul(p3, p6))), sinA * D(-1) / D(1440)),
    pscale(pmul(p1_6, pmul(p2_2, pmul(p4, p5))), sinA * D(-1) / D(1440)),
    pscale(pmul(p1_6, pmul(p2, pmul(p3_2, p5))), sinA * D(-1) / D(1440)),
    pscale(pmul(p1_6, pmul(p2, pmul(p3, p4_2))), sinA * D(-1) / D(1440)),
    pscale(pmul(p1_6, pmul(p3_3, p4)), sinA * D(-1) / D(4320)),
    pscale(pmul(p1_5, pmul(p2_4, p6)), sinA * D(-1) / D(2880)),
    pscale(pmul(p1_5, pmul(p2_3, pmul(p3, p5))), sinA * D(-1) / D(720)),
    pscale(pmul(p1_5, pmul(p2_3, p4_2)), sinA * D(-1) / D(1440)),
    pscale(pmul(p1_5, pmul(p2_2, pmul(p3_2, p4))), sinA * D(-1) / D(480)),
    pscale(pmul(p1_5, pmul(p2, p3_4)), sinA * D(-1) / D(2880)),
    pscale(pmul(p1_4, pmul(p2_5, p5)), sinA * D(-1) / D(2880)),
    pscale(pmul(p1_4, pmul(p2_4, pmul(p3, p4))), sinA * D(-1) / D(576)),
    pscale(pmul(p1_4, pmul(p2_3, p3_3)), sinA * D(-1) / D(864)),
    pscale(pmul(p1_3, pmul(p2_6, p4)), sinA * D(-1) / D(4320)),
    pscale(pmul(p1_3, pmul(p2_5, p3_2)), sinA * D(-1) / D(1440)),
    pscale(pmul(p1_2, pmul(p2_7, p3)), sinA * D(-1) / D(10080)),
    pscale(pmul(p1, p2_9), sinA * D(-1) / D(362880)),
    pscale(pmul(p1_11, p8), sinA * D(1) / D(39916800)),
    pscale(pmul(p1_10, pmul(p2, p7)), sinA * D(1) / D(3628800)),
    pscale(pmul(p1_10, pmul(p3, p6)), sinA * D(1) / D(3628800)),
    pscale(pmul(p1_10, pmul(p4, p5)), sinA * D(1) / D(3628800)),
    pscale(pmul(p1_9, pmul(p2_2, p6)), sinA * D(1) / D(725760)),
    pscale(pmul(p1_9, pmul(p2, pmul(p3, p5))), sinA * D(1) / D(362880)),
    pscale(pmul(p1_9, pmul(p2, p4_2)), sinA * D(1) / D(725760)),
    pscale(pmul(p1_9, pmul(p3_2, p4)), sinA * D(1) / D(725760)),
    pscale(pmul(p1_8, pmul(p2_3, p5)), sinA * D(1) / D(241920)),
    pscale(pmul(p1_8, pmul(p2_2, pmul(p3, p4))), sinA * D(1) / D(80640)),
    pscale(pmul(p1_8, pmul(p2, p3_3)), sinA * D(1) / D(241920)),
    pscale(pmul(p1_7, pmul(p2_4, p4)), sinA * D(1) / D(120960)),
    pscale(pmul(p1_7, pmul(p2_3, p3_2)), sinA * D(1) / D(60480)),
    pscale(pmul(p1_6, pmul(p2_5, p3)), sinA * D(1) / D(86400)),
    pscale(pmul(p1_5, p2_7), sinA * D(1) / D(604800)),
    pscale(pmul(p1_13, p6), sinA * D(-1) / D(6227020800)),
    pscale(pmul(p1_12, pmul(p2, p5)), sinA * D(-1) / D(479001600)),
    pscale(pmul(p1_12, pmul(p3, p4)), sinA * D(-1) / D(479001600)),
    pscale(pmul(p1_11, pmul(p2_2, p4)), sinA * D(-1) / D(79833600)),
    pscale(pmul(p1_11, pmul(p2, p3_2)), sinA * D(-1) / D(79833600)),
    pscale(pmul(p1_10, pmul(p2_3, p3)), sinA * D(-1) / D(21772800)),
    pscale(pmul(p1_9, p2_5), sinA * D(-1) / D(43545600)),
    pscale(pmul(p1_15, p4), sinA * D(1) / D(1307674368000)),
    pscale(pmul(p1_14, pmul(p2, p3)), sinA * D(1) / D(87178291200)),
    pscale(pmul(p1_13, p2_3), sinA * D(1) / D(37362124800)),
    pscale(pmul(p1_17, p2), sinA * D(-1) / D(355687428096000)),
    pscale(pmul(p1_2, p17), cosA * D(-1) / D(2)),
    pscale(pmul(p1, pmul(p2, p16)), cosA * D(-1)),
    pscale(pmul(p1, pmul(p3, p15)), cosA * D(-1)),
    pscale(pmul(p1, pmul(p4, p14)), cosA * D(-1)),
    pscale(pmul(p1, pmul(p5, p13)), cosA * D(-1)),
    pscale(pmul(p1, pmul(p6, p12)), cosA * D(-1)),
    pscale(pmul(p1, pmul(p7, p11)), cosA * D(-1)),
    pscale(pmul(p1, pmul(p8, p10)), cosA * D(-1)),
    pscale(pmul(p1, p9_2), cosA * D(-1) / D(2)),
    pscale(pmul(p2_2, p15), cosA * D(-1) / D(2)),
    pscale(pmul(p2, pmul(p3, p14)), cosA * D(-1)),
    pscale(pmul(p2, pmul(p4, p13)), cosA * D(-1)),
    pscale(pmul(p2, pmul(p5, p12)), cosA * D(-1)),
    pscale(pmul(p2, pmul(p6, p11)), cosA * D(-1)),
    pscale(pmul(p2, pmul(p7, p10)), cosA * D(-1)),
    pscale(pmul(p2, pmul(p8, p9)), cosA * D(-1)),
    pscale(pmul(p3_2, p13), cosA * D(-1) / D(2)),
    pscale(pmul(p3, pmul(p4, p12)), cosA * D(-1)),
    pscale(pmul(p3, pmul(p5, p11)), cosA * D(-1)),
    pscale(pmul(p3, pmul(p6, p10)), cosA * D(-1)),
    pscale(pmul(p3, pmul(p7, p9)), cosA * D(-1)),
    pscale(pmul(p3, p8_2), cosA * D(-1) / D(2)),
    pscale(pmul(p4_2, p11), cosA * D(-1) / D(2)),
    pscale(pmul(p4, pmul(p5, p10)), cosA * D(-1)),
    pscale(pmul(p4, pmul(p6, p9)), cosA * D(-1)),
    pscale(pmul(p4, pmul(p7, p8)), cosA * D(-1)),
    pscale(pmul(p5_2, p9), cosA * D(-1) / D(2)),
    pscale(pmul(p5, pmul(p6, p8)), cosA * D(-1)),
    pscale(pmul(p5, p7_2), cosA * D(-1) / D(2)),
    pscale(pmul(p6_2, p7), cosA * D(-1) / D(2)),
    pscale(pmul(p1_4, p15), cosA * D(1) / D(24)),
    pscale(pmul(p1_3, pmul(p2, p14)), cosA * D(1) / D(6)),
    pscale(pmul(p1_3, pmul(p3, p13)), cosA * D(1) / D(6)),
    pscale(pmul(p1_3, pmul(p4, p12)), cosA * D(1) / D(6)),
    pscale(pmul(p1_3, pmul(p5, p11)), cosA * D(1) / D(6)),
    pscale(pmul(p1_3, pmul(p6, p10)), cosA * D(1) / D(6)),
    pscale(pmul(p1_3, pmul(p7, p9)), cosA * D(1) / D(6)),
    pscale(pmul(p1_3, p8_2), cosA * D(1) / D(12)),
    pscale(pmul(p1_2, pmul(p2_2, p13)), cosA * D(1) / D(4)),
    pscale(pmul(p1_2, pmul(p2, pmul(p3, p12))), cosA * D(1) / D(2)),
    pscale(pmul(p1_2, pmul(p2, pmul(p4, p11))), cosA * D(1) / D(2)),
    pscale(pmul(p1_2, pmul(p2, pmul(p5, p10))), cosA * D(1) / D(2)),
    pscale(pmul(p1_2, pmul(p2, pmul(p6, p9))), cosA * D(1) / D(2)),
    pscale(pmul(p1_2, pmul(p2, pmul(p7, p8))), cosA * D(1) / D(2)),
    pscale(pmul(p1_2, pmul(p3_2, p11)), cosA * D(1) / D(4)),
    pscale(pmul(p1_2, pmul(p3, pmul(p4, p10))), cosA * D(1) / D(2)),
    pscale(pmul(p1_2, pmul(p3, pmul(p5, p9))), cosA * D(1) / D(2)),
    pscale(pmul(p1_2, pmul(p3, pmul(p6, p8))), cosA * D(1) / D(2)),
    pscale(pmul(p1_2, pmul(p3, p7_2)), cosA * D(1) / D(4)),
    pscale(pmul(p1_2, pmul(p4_2, p9)), cosA * D(1) / D(4)),
    pscale(pmul(p1_2, pmul(p4, pmul(p5, p8))), cosA * D(1) / D(2)),
    pscale(pmul(p1_2, pmul(p4, pmul(p6, p7))), cosA * D(1) / D(2)),
    pscale(pmul(p1_2, pmul(p5_2, p7)), cosA * D(1) / D(4)),
    pscale(pmul(p1_2, pmul(p5, p6_2)), cosA * D(1) / D(4)),
    pscale(pmul(p1, pmul(p2_3, p12)), cosA * D(1) / D(6)),
    pscale(pmul(p1, pmul(p2_2, pmul(p3, p11))), cosA * D(1) / D(2)),
    pscale(pmul(p1, pmul(p2_2, pmul(p4, p10))), cosA * D(1) / D(2)),
    pscale(pmul(p1, pmul(p2_2, pmul(p5, p9))), cosA * D(1) / D(2)),
    pscale(pmul(p1, pmul(p2_2, pmul(p6, p8))), cosA * D(1) / D(2)),
    pscale(pmul(p1, pmul(p2_2, p7_2)), cosA * D(1) / D(4)),
    pscale(pmul(p1, pmul(p2, pmul(p3_2, p10))), cosA * D(1) / D(2)),
    pscale(pmul(p1, pmul(p2, pmul(p3, pmul(p4, p9)))), cosA * D(1)),
    pscale(pmul(p1, pmul(p2, pmul(p3, pmul(p5, p8)))), cosA * D(1)),
    pscale(pmul(p1, pmul(p2, pmul(p3, pmul(p6, p7)))), cosA * D(1)),
    pscale(pmul(p1, pmul(p2, pmul(p4_2, p8))), cosA * D(1) / D(2)),
    pscale(pmul(p1, pmul(p2, pmul(p4, pmul(p5, p7)))), cosA * D(1)),
    pscale(pmul(p1, pmul(p2, pmul(p4, p6_2))), cosA * D(1) / D(2)),
    pscale(pmul(p1, pmul(p2, pmul(p5_2, p6))), cosA * D(1) / D(2)),
    pscale(pmul(p1, pmul(p3_3, p9)), cosA * D(1) / D(6)),
    pscale(pmul(p1, pmul(p3_2, pmul(p4, p8))), cosA * D(1) / D(2)),
    pscale(pmul(p1, pmul(p3_2, pmul(p5, p7))), cosA * D(1) / D(2)),
    pscale(pmul(p1, pmul(p3_2, p6_2)), cosA * D(1) / D(4)),
    pscale(pmul(p1, pmul(p3, pmul(p4_2, p7))), cosA * D(1) / D(2)),
    pscale(pmul(p1, pmul(p3, pmul(p4, pmul(p5, p6)))), cosA * D(1)),
    pscale(pmul(p1, pmul(p3, p5_3)), cosA * D(1) / D(6)),
    pscale(pmul(p1, pmul(p4_3, p6)), cosA * D(1) / D(6)),
    pscale(pmul(p1, pmul(p4_2, p5_2)), cosA * D(1) / D(4)),
    pscale(pmul(p2_4, p11), cosA * D(1) / D(24)),
    pscale(pmul(p2_3, pmul(p3, p10)), cosA * D(1) / D(6)),
    pscale(pmul(p2_3, pmul(p4, p9)), cosA * D(1) / D(6)),
    pscale(pmul(p2_3, pmul(p5, p8)), cosA * D(1) / D(6)),
    pscale(pmul(p2_3, pmul(p6, p7)), cosA * D(1) / D(6)),
    pscale(pmul(p2_2, pmul(p3_2, p9)), cosA * D(1) / D(4)),
    pscale(pmul(p2_2, pmul(p3, pmul(p4, p8))), cosA * D(1) / D(2)),
    pscale(pmul(p2_2, pmul(p3, pmul(p5, p7))), cosA * D(1) / D(2)),
    pscale(pmul(p2_2, pmul(p3, p6_2)), cosA * D(1) / D(4)),
    pscale(pmul(p2_2, pmul(p4_2, p7)), cosA * D(1) / D(4)),
    pscale(pmul(p2_2, pmul(p4, pmul(p5, p6))), cosA * D(1) / D(2)),
    pscale(pmul(p2_2, p5_3), cosA * D(1) / D(12)),
    pscale(pmul(p2, pmul(p3_3, p8)), cosA * D(1) / D(6)),
    pscale(pmul(p2, pmul(p3_2, pmul(p4, p7))), cosA * D(1) / D(2)),
    pscale(pmul(p2, pmul(p3_2, pmul(p5, p6))), cosA * D(1) / D(2)),
    pscale(pmul(p2, pmul(p3, pmul(p4_2, p6))), cosA * D(1) / D(2)),
    pscale(pmul(p2, pmul(p3, pmul(p4, p5_2))), cosA * D(1) / D(2)),
    pscale(pmul(p2, pmul(p4_3, p5)), cosA * D(1) / D(6)),
    pscale(pmul(p3_4, p7), cosA * D(1) / D(24)),
    pscale(pmul(p3_3, pmul(p4, p6)), cosA * D(1) / D(6)),
    pscale(pmul(p3_3, p5_2), cosA * D(1) / D(12)),
    pscale(pmul(p3_2, pmul(p4_2, p5)), cosA * D(1) / D(4)),
    pscale(pmul(p3, p4_4), cosA * D(1) / D(24)),
    pscale(pmul(p1_6, p13), cosA * D(-1) / D(720)),
    pscale(pmul(p1_5, pmul(p2, p12)), cosA * D(-1) / D(120)),
    pscale(pmul(p1_5, pmul(p3, p11)), cosA * D(-1) / D(120)),
    pscale(pmul(p1_5, pmul(p4, p10)), cosA * D(-1) / D(120)),
    pscale(pmul(p1_5, pmul(p5, p9)), cosA * D(-1) / D(120)),
    pscale(pmul(p1_5, pmul(p6, p8)), cosA * D(-1) / D(120)),
    pscale(pmul(p1_5, p7_2), cosA * D(-1) / D(240)),
    pscale(pmul(p1_4, pmul(p2_2, p11)), cosA * D(-1) / D(48)),
    pscale(pmul(p1_4, pmul(p2, pmul(p3, p10))), cosA * D(-1) / D(24)),
    pscale(pmul(p1_4, pmul(p2, pmul(p4, p9))), cosA * D(-1) / D(24)),
    pscale(pmul(p1_4, pmul(p2, pmul(p5, p8))), cosA * D(-1) / D(24)),
    pscale(pmul(p1_4, pmul(p2, pmul(p6, p7))), cosA * D(-1) / D(24)),
    pscale(pmul(p1_4, pmul(p3_2, p9)), cosA * D(-1) / D(48)),
    pscale(pmul(p1_4, pmul(p3, pmul(p4, p8))), cosA * D(-1) / D(24)),
    pscale(pmul(p1_4, pmul(p3, pmul(p5, p7))), cosA * D(-1) / D(24)),
    pscale(pmul(p1_4, pmul(p3, p6_2)), cosA * D(-1) / D(48)),
    pscale(pmul(p1_4, pmul(p4_2, p7)), cosA * D(-1) / D(48)),
    pscale(pmul(p1_4, pmul(p4, pmul(p5, p6))), cosA * D(-1) / D(24)),
    pscale(pmul(p1_4, p5_3), cosA * D(-1) / D(144)),
    pscale(pmul(p1_3, pmul(p2_3, p10)), cosA * D(-1) / D(36)),
    pscale(pmul(p1_3, pmul(p2_2, pmul(p3, p9))), cosA * D(-1) / D(12)),
    pscale(pmul(p1_3, pmul(p2_2, pmul(p4, p8))), cosA * D(-1) / D(12)),
    pscale(pmul(p1_3, pmul(p2_2, pmul(p5, p7))), cosA * D(-1) / D(12)),
    pscale(pmul(p1_3, pmul(p2_2, p6_2)), cosA * D(-1) / D(24)),
    pscale(pmul(p1_3, pmul(p2, pmul(p3_2, p8))), cosA * D(-1) / D(12)),
    pscale(pmul(p1_3, pmul(p2, pmul(p3, pmul(p4, p7)))), cosA * D(-1) / D(6)),
    pscale(pmul(p1_3, pmul(p2, pmul(p3, pmul(p5, p6)))), cosA * D(-1) / D(6)),
    pscale(pmul(p1_3, pmul(p2, pmul(p4_2, p6))), cosA * D(-1) / D(12)),
    pscale(pmul(p1_3, pmul(p2, pmul(p4, p5_2))), cosA * D(-1) / D(12)),
    pscale(pmul(p1_3, pmul(p3_3, p7)), cosA * D(-1) / D(36)),
    pscale(pmul(p1_3, pmul(p3_2, pmul(p4, p6))), cosA * D(-1) / D(12)),
    pscale(pmul(p1_3, pmul(p3_2, p5_2)), cosA * D(-1) / D(24)),
    pscale(pmul(p1_3, pmul(p3, pmul(p4_2, p5))), cosA * D(-1) / D(12)),
    pscale(pmul(p1_3, p4_4), cosA * D(-1) / D(144)),
    pscale(pmul(p1_2, pmul(p2_4, p9)), cosA * D(-1) / D(48)),
    pscale(pmul(p1_2, pmul(p2_3, pmul(p3, p8))), cosA * D(-1) / D(12)),
    pscale(pmul(p1_2, pmul(p2_3, pmul(p4, p7))), cosA * D(-1) / D(12)),
    pscale(pmul(p1_2, pmul(p2_3, pmul(p5, p6))), cosA * D(-1) / D(12)),
    pscale(pmul(p1_2, pmul(p2_2, pmul(p3_2, p7))), cosA * D(-1) / D(8)),
    pscale(pmul(p1_2, pmul(p2_2, pmul(p3, pmul(p4, p6)))), cosA * D(-1) / D(4)),
    pscale(pmul(p1_2, pmul(p2_2, pmul(p3, p5_2))), cosA * D(-1) / D(8)),
    pscale(pmul(p1_2, pmul(p2_2, pmul(p4_2, p5))), cosA * D(-1) / D(8)),
    pscale(pmul(p1_2, pmul(p2, pmul(p3_3, p6))), cosA * D(-1) / D(12)),
    pscale(pmul(p1_2, pmul(p2, pmul(p3_2, pmul(p4, p5)))), cosA * D(-1) / D(4)),
    pscale(pmul(p1_2, pmul(p2, pmul(p3, p4_3))), cosA * D(-1) / D(12)),
    pscale(pmul(p1_2, pmul(p3_4, p5)), cosA * D(-1) / D(48)),
    pscale(pmul(p1_2, pmul(p3_3, p4_2)), cosA * D(-1) / D(24)),
    pscale(pmul(p1, pmul(p2_5, p8)), cosA * D(-1) / D(120)),
    pscale(pmul(p1, pmul(p2_4, pmul(p3, p7))), cosA * D(-1) / D(24)),
    pscale(pmul(p1, pmul(p2_4, pmul(p4, p6))), cosA * D(-1) / D(24)),
    pscale(pmul(p1, pmul(p2_4, p5_2)), cosA * D(-1) / D(48)),
    pscale(pmul(p1, pmul(p2_3, pmul(p3_2, p6))), cosA * D(-1) / D(12)),
    pscale(pmul(p1, pmul(p2_3, pmul(p3, pmul(p4, p5)))), cosA * D(-1) / D(6)),
    pscale(pmul(p1, pmul(p2_3, p4_3)), cosA * D(-1) / D(36)),
    pscale(pmul(p1, pmul(p2_2, pmul(p3_3, p5))), cosA * D(-1) / D(12)),
    pscale(pmul(p1, pmul(p2_2, pmul(p3_2, p4_2))), cosA * D(-1) / D(8)),
    pscale(pmul(p1, pmul(p2, pmul(p3_4, p4))), cosA * D(-1) / D(24)),
    pscale(pmul(p1, p3_6), cosA * D(-1) / D(720)),
    pscale(pmul(p2_6, p7), cosA * D(-1) / D(720)),
    pscale(pmul(p2_5, pmul(p3, p6)), cosA * D(-1) / D(120)),
    pscale(pmul(p2_5, pmul(p4, p5)), cosA * D(-1) / D(120)),
    pscale(pmul(p2_4, pmul(p3_2, p5)), cosA * D(-1) / D(48)),
    pscale(pmul(p2_4, pmul(p3, p4_2)), cosA * D(-1) / D(48)),
    pscale(pmul(p2_3, pmul(p3_3, p4)), cosA * D(-1) / D(36)),
    pscale(pmul(p2_2, p3_5), cosA * D(-1) / D(240)),
    pscale(pmul(p1_8, p11), cosA * D(1) / D(40320)),
    pscale(pmul(p1_7, pmul(p2, p10)), cosA * D(1) / D(5040)),
    pscale(pmul(p1_7, pmul(p3, p9)), cosA * D(1) / D(5040)),
    pscale(pmul(p1_7, pmul(p4, p8)), cosA * D(1) / D(5040)),
    pscale(pmul(p1_7, pmul(p5, p7)), cosA * D(1) / D(5040)),
    pscale(pmul(p1_7, p6_2), cosA * D(1) / D(10080)),
    pscale(pmul(p1_6, pmul(p2_2, p9)), cosA * D(1) / D(1440)),
    pscale(pmul(p1_6, pmul(p2, pmul(p3, p8))), cosA * D(1) / D(720)),
    pscale(pmul(p1_6, pmul(p2, pmul(p4, p7))), cosA * D(1) / D(720)),
    pscale(pmul(p1_6, pmul(p2, pmul(p5, p6))), cosA * D(1) / D(720)),
    pscale(pmul(p1_6, pmul(p3_2, p7)), cosA * D(1) / D(1440)),
    pscale(pmul(p1_6, pmul(p3, pmul(p4, p6))), cosA * D(1) / D(720)),
    pscale(pmul(p1_6, pmul(p3, p5_2)), cosA * D(1) / D(1440)),
    pscale(pmul(p1_6, pmul(p4_2, p5)), cosA * D(1) / D(1440)),
    pscale(pmul(p1_5, pmul(p2_3, p8)), cosA * D(1) / D(720)),
    pscale(pmul(p1_5, pmul(p2_2, pmul(p3, p7))), cosA * D(1) / D(240)),
    pscale(pmul(p1_5, pmul(p2_2, pmul(p4, p6))), cosA * D(1) / D(240)),
    pscale(pmul(p1_5, pmul(p2_2, p5_2)), cosA * D(1) / D(480)),
    pscale(pmul(p1_5, pmul(p2, pmul(p3_2, p6))), cosA * D(1) / D(240)),
    pscale(pmul(p1_5, pmul(p2, pmul(p3, pmul(p4, p5)))), cosA * D(1) / D(120)),
    pscale(pmul(p1_5, pmul(p2, p4_3)), cosA * D(1) / D(720)),
    pscale(pmul(p1_5, pmul(p3_3, p5)), cosA * D(1) / D(720)),
    pscale(pmul(p1_5, pmul(p3_2, p4_2)), cosA * D(1) / D(480)),
    pscale(pmul(p1_4, pmul(p2_4, p7)), cosA * D(1) / D(576)),
    pscale(pmul(p1_4, pmul(p2_3, pmul(p3, p6))), cosA * D(1) / D(144)),
    pscale(pmul(p1_4, pmul(p2_3, pmul(p4, p5))), cosA * D(1) / D(144)),
    pscale(pmul(p1_4, pmul(p2_2, pmul(p3_2, p5))), cosA * D(1) / D(96)),
    pscale(pmul(p1_4, pmul(p2_2, pmul(p3, p4_2))), cosA * D(1) / D(96)),
    pscale(pmul(p1_4, pmul(p2, pmul(p3_3, p4))), cosA * D(1) / D(144)),
    pscale(pmul(p1_4, p3_5), cosA * D(1) / D(2880)),
    pscale(pmul(p1_3, pmul(p2_5, p6)), cosA * D(1) / D(720)),
    pscale(pmul(p1_3, pmul(p2_4, pmul(p3, p5))), cosA * D(1) / D(144)),
    pscale(pmul(p1_3, pmul(p2_4, p4_2)), cosA * D(1) / D(288)),
    pscale(pmul(p1_3, pmul(p2_3, pmul(p3_2, p4))), cosA * D(1) / D(72)),
    pscale(pmul(p1_3, pmul(p2_2, p3_4)), cosA * D(1) / D(288)),
    pscale(pmul(p1_2, pmul(p2_6, p5)), cosA * D(1) / D(1440)),
    pscale(pmul(p1_2, pmul(p2_5, pmul(p3, p4))), cosA * D(1) / D(240)),
    pscale(pmul(p1_2, pmul(p2_4, p3_3)), cosA * D(1) / D(288)),
    pscale(pmul(p1, pmul(p2_7, p4)), cosA * D(1) / D(5040)),
    pscale(pmul(p1, pmul(p2_6, p3_2)), cosA * D(1) / D(1440)),
    pscale(pmul(p2_8, p3), cosA * D(1) / D(40320)),
    pscale(pmul(p1_10, p9), cosA * D(-1) / D(3628800)),
    pscale(pmul(p1_9, pmul(p2, p8)), cosA * D(-1) / D(362880)),
    pscale(pmul(p1_9, pmul(p3, p7)), cosA * D(-1) / D(362880)),
    pscale(pmul(p1_9, pmul(p4, p6)), cosA * D(-1) / D(362880)),
    pscale(pmul(p1_9, p5_2), cosA * D(-1) / D(725760)),
    pscale(pmul(p1_8, pmul(p2_2, p7)), cosA * D(-1) / D(80640)),
    pscale(pmul(p1_8, pmul(p2, pmul(p3, p6))), cosA * D(-1) / D(40320)),
    pscale(pmul(p1_8, pmul(p2, pmul(p4, p5))), cosA * D(-1) / D(40320)),
    pscale(pmul(p1_8, pmul(p3_2, p5)), cosA * D(-1) / D(80640)),
    pscale(pmul(p1_8, pmul(p3, p4_2)), cosA * D(-1) / D(80640)),
    pscale(pmul(p1_7, pmul(p2_3, p6)), cosA * D(-1) / D(30240)),
    pscale(pmul(p1_7, pmul(p2_2, pmul(p3, p5))), cosA * D(-1) / D(10080)),
    pscale(pmul(p1_7, pmul(p2_2, p4_2)), cosA * D(-1) / D(20160)),
    pscale(pmul(p1_7, pmul(p2, pmul(p3_2, p4))), cosA * D(-1) / D(10080)),
    pscale(pmul(p1_7, p3_4), cosA * D(-1) / D(120960)),
    pscale(pmul(p1_6, pmul(p2_4, p5)), cosA * D(-1) / D(17280)),
    pscale(pmul(p1_6, pmul(p2_3, pmul(p3, p4))), cosA * D(-1) / D(4320)),
    pscale(pmul(p1_6, pmul(p2_2, p3_3)), cosA * D(-1) / D(8640)),
    pscale(pmul(p1_5, pmul(p2_5, p4)), cosA * D(-1) / D(14400)),
    pscale(pmul(p1_5, pmul(p2_4, p3_2)), cosA * D(-1) / D(5760)),
    pscale(pmul(p1_4, pmul(p2_6, p3)), cosA * D(-1) / D(17280)),
    pscale(pmul(p1_3, p2_8), cosA * D(-1) / D(241920)),
    pscale(pmul(p1_12, p7), cosA * D(1) / D(479001600)),
    pscale(pmul(p1_11, pmul(p2, p6)), cosA * D(1) / D(39916800)),
    pscale(pmul(p1_11, pmul(p3, p5)), cosA * D(1) / D(39916800)),
    pscale(pmul(p1_11, p4_2), cosA * D(1) / D(79833600)),
    pscale(pmul(p1_10, pmul(p2_2, p5)), cosA * D(1) / D(7257600)),
    pscale(pmul(p1_10, pmul(p2, pmul(p3, p4))), cosA * D(1) / D(3628800)),
    pscale(pmul(p1_10, p3_3), cosA * D(1) / D(21772800)),
    pscale(pmul(p1_9, pmul(p2_3, p4)), cosA * D(1) / D(2177280)),
    pscale(pmul(p1_9, pmul(p2_2, p3_2)), cosA * D(1) / D(1451520)),
    pscale(pmul(p1_8, pmul(p2_4, p3)), cosA * D(1) / D(967680)),
    pscale(pmul(p1_7, p2_6), cosA * D(1) / D(3628800)),
    pscale(pmul(p1_14, p5), cosA * D(-1) / D(87178291200)),
    pscale(pmul(p1_13, pmul(p2, p4)), cosA * D(-1) / D(6227020800)),
    pscale(pmul(p1_13, p3_2), cosA * D(-1) / D(12454041600)),
    pscale(pmul(p1_12, pmul(p2_2, p3)), cosA * D(-1) / D(958003200)),
    pscale(pmul(p1_11, p2_4), cosA * D(-1) / D(958003200)),
    pscale(pmul(p1_16, p3), cosA * D(1) / D(20922789888000)),
    pscale(pmul(p1_15, p2_2), cosA * D(1) / D(2615348736000)),
    pscale(p1_19, cosA * D(-1) / D(121645100408832000)),
)
b19 = padd(
    pscale(q19, cosB),   # [sin X]_19 m=1
    pscale(pmul(q1, q18), sinB * D(-1)),
    pscale(pmul(q2, q17), sinB * D(-1)),
    pscale(pmul(q3, q16), sinB * D(-1)),
    pscale(pmul(q4, q15), sinB * D(-1)),
    pscale(pmul(q5, q14), sinB * D(-1)),
    pscale(pmul(q6, q13), sinB * D(-1)),
    pscale(pmul(q7, q12), sinB * D(-1)),
    pscale(pmul(q8, q11), sinB * D(-1)),
    pscale(pmul(q9, q10), sinB * D(-1)),
    pscale(pmul(q1_3, q16), sinB * D(1) / D(6)),
    pscale(pmul(q1_2, pmul(q2, q15)), sinB * D(1) / D(2)),
    pscale(pmul(q1_2, pmul(q3, q14)), sinB * D(1) / D(2)),
    pscale(pmul(q1_2, pmul(q4, q13)), sinB * D(1) / D(2)),
    pscale(pmul(q1_2, pmul(q5, q12)), sinB * D(1) / D(2)),
    pscale(pmul(q1_2, pmul(q6, q11)), sinB * D(1) / D(2)),
    pscale(pmul(q1_2, pmul(q7, q10)), sinB * D(1) / D(2)),
    pscale(pmul(q1_2, pmul(q8, q9)), sinB * D(1) / D(2)),
    pscale(pmul(q1, pmul(q2_2, q14)), sinB * D(1) / D(2)),
    pscale(pmul(q1, pmul(q2, pmul(q3, q13))), sinB * D(1)),
    pscale(pmul(q1, pmul(q2, pmul(q4, q12))), sinB * D(1)),
    pscale(pmul(q1, pmul(q2, pmul(q5, q11))), sinB * D(1)),
    pscale(pmul(q1, pmul(q2, pmul(q6, q10))), sinB * D(1)),
    pscale(pmul(q1, pmul(q2, pmul(q7, q9))), sinB * D(1)),
    pscale(pmul(q1, pmul(q2, q8_2)), sinB * D(1) / D(2)),
    pscale(pmul(q1, pmul(q3_2, q12)), sinB * D(1) / D(2)),
    pscale(pmul(q1, pmul(q3, pmul(q4, q11))), sinB * D(1)),
    pscale(pmul(q1, pmul(q3, pmul(q5, q10))), sinB * D(1)),
    pscale(pmul(q1, pmul(q3, pmul(q6, q9))), sinB * D(1)),
    pscale(pmul(q1, pmul(q3, pmul(q7, q8))), sinB * D(1)),
    pscale(pmul(q1, pmul(q4_2, q10)), sinB * D(1) / D(2)),
    pscale(pmul(q1, pmul(q4, pmul(q5, q9))), sinB * D(1)),
    pscale(pmul(q1, pmul(q4, pmul(q6, q8))), sinB * D(1)),
    pscale(pmul(q1, pmul(q4, q7_2)), sinB * D(1) / D(2)),
    pscale(pmul(q1, pmul(q5_2, q8)), sinB * D(1) / D(2)),
    pscale(pmul(q1, pmul(q5, pmul(q6, q7))), sinB * D(1)),
    pscale(pmul(q1, q6_3), sinB * D(1) / D(6)),
    pscale(pmul(q2_3, q13), sinB * D(1) / D(6)),
    pscale(pmul(q2_2, pmul(q3, q12)), sinB * D(1) / D(2)),
    pscale(pmul(q2_2, pmul(q4, q11)), sinB * D(1) / D(2)),
    pscale(pmul(q2_2, pmul(q5, q10)), sinB * D(1) / D(2)),
    pscale(pmul(q2_2, pmul(q6, q9)), sinB * D(1) / D(2)),
    pscale(pmul(q2_2, pmul(q7, q8)), sinB * D(1) / D(2)),
    pscale(pmul(q2, pmul(q3_2, q11)), sinB * D(1) / D(2)),
    pscale(pmul(q2, pmul(q3, pmul(q4, q10))), sinB * D(1)),
    pscale(pmul(q2, pmul(q3, pmul(q5, q9))), sinB * D(1)),
    pscale(pmul(q2, pmul(q3, pmul(q6, q8))), sinB * D(1)),
    pscale(pmul(q2, pmul(q3, q7_2)), sinB * D(1) / D(2)),
    pscale(pmul(q2, pmul(q4_2, q9)), sinB * D(1) / D(2)),
    pscale(pmul(q2, pmul(q4, pmul(q5, q8))), sinB * D(1)),
    pscale(pmul(q2, pmul(q4, pmul(q6, q7))), sinB * D(1)),
    pscale(pmul(q2, pmul(q5_2, q7)), sinB * D(1) / D(2)),
    pscale(pmul(q2, pmul(q5, q6_2)), sinB * D(1) / D(2)),
    pscale(pmul(q3_3, q10), sinB * D(1) / D(6)),
    pscale(pmul(q3_2, pmul(q4, q9)), sinB * D(1) / D(2)),
    pscale(pmul(q3_2, pmul(q5, q8)), sinB * D(1) / D(2)),
    pscale(pmul(q3_2, pmul(q6, q7)), sinB * D(1) / D(2)),
    pscale(pmul(q3, pmul(q4_2, q8)), sinB * D(1) / D(2)),
    pscale(pmul(q3, pmul(q4, pmul(q5, q7))), sinB * D(1)),
    pscale(pmul(q3, pmul(q4, q6_2)), sinB * D(1) / D(2)),
    pscale(pmul(q3, pmul(q5_2, q6)), sinB * D(1) / D(2)),
    pscale(pmul(q4_3, q7), sinB * D(1) / D(6)),
    pscale(pmul(q4_2, pmul(q5, q6)), sinB * D(1) / D(2)),
    pscale(pmul(q4, q5_3), sinB * D(1) / D(6)),
    pscale(pmul(q1_5, q14), sinB * D(-1) / D(120)),
    pscale(pmul(q1_4, pmul(q2, q13)), sinB * D(-1) / D(24)),
    pscale(pmul(q1_4, pmul(q3, q12)), sinB * D(-1) / D(24)),
    pscale(pmul(q1_4, pmul(q4, q11)), sinB * D(-1) / D(24)),
    pscale(pmul(q1_4, pmul(q5, q10)), sinB * D(-1) / D(24)),
    pscale(pmul(q1_4, pmul(q6, q9)), sinB * D(-1) / D(24)),
    pscale(pmul(q1_4, pmul(q7, q8)), sinB * D(-1) / D(24)),
    pscale(pmul(q1_3, pmul(q2_2, q12)), sinB * D(-1) / D(12)),
    pscale(pmul(q1_3, pmul(q2, pmul(q3, q11))), sinB * D(-1) / D(6)),
    pscale(pmul(q1_3, pmul(q2, pmul(q4, q10))), sinB * D(-1) / D(6)),
    pscale(pmul(q1_3, pmul(q2, pmul(q5, q9))), sinB * D(-1) / D(6)),
    pscale(pmul(q1_3, pmul(q2, pmul(q6, q8))), sinB * D(-1) / D(6)),
    pscale(pmul(q1_3, pmul(q2, q7_2)), sinB * D(-1) / D(12)),
    pscale(pmul(q1_3, pmul(q3_2, q10)), sinB * D(-1) / D(12)),
    pscale(pmul(q1_3, pmul(q3, pmul(q4, q9))), sinB * D(-1) / D(6)),
    pscale(pmul(q1_3, pmul(q3, pmul(q5, q8))), sinB * D(-1) / D(6)),
    pscale(pmul(q1_3, pmul(q3, pmul(q6, q7))), sinB * D(-1) / D(6)),
    pscale(pmul(q1_3, pmul(q4_2, q8)), sinB * D(-1) / D(12)),
    pscale(pmul(q1_3, pmul(q4, pmul(q5, q7))), sinB * D(-1) / D(6)),
    pscale(pmul(q1_3, pmul(q4, q6_2)), sinB * D(-1) / D(12)),
    pscale(pmul(q1_3, pmul(q5_2, q6)), sinB * D(-1) / D(12)),
    pscale(pmul(q1_2, pmul(q2_3, q11)), sinB * D(-1) / D(12)),
    pscale(pmul(q1_2, pmul(q2_2, pmul(q3, q10))), sinB * D(-1) / D(4)),
    pscale(pmul(q1_2, pmul(q2_2, pmul(q4, q9))), sinB * D(-1) / D(4)),
    pscale(pmul(q1_2, pmul(q2_2, pmul(q5, q8))), sinB * D(-1) / D(4)),
    pscale(pmul(q1_2, pmul(q2_2, pmul(q6, q7))), sinB * D(-1) / D(4)),
    pscale(pmul(q1_2, pmul(q2, pmul(q3_2, q9))), sinB * D(-1) / D(4)),
    pscale(pmul(q1_2, pmul(q2, pmul(q3, pmul(q4, q8)))), sinB * D(-1) / D(2)),
    pscale(pmul(q1_2, pmul(q2, pmul(q3, pmul(q5, q7)))), sinB * D(-1) / D(2)),
    pscale(pmul(q1_2, pmul(q2, pmul(q3, q6_2))), sinB * D(-1) / D(4)),
    pscale(pmul(q1_2, pmul(q2, pmul(q4_2, q7))), sinB * D(-1) / D(4)),
    pscale(pmul(q1_2, pmul(q2, pmul(q4, pmul(q5, q6)))), sinB * D(-1) / D(2)),
    pscale(pmul(q1_2, pmul(q2, q5_3)), sinB * D(-1) / D(12)),
    pscale(pmul(q1_2, pmul(q3_3, q8)), sinB * D(-1) / D(12)),
    pscale(pmul(q1_2, pmul(q3_2, pmul(q4, q7))), sinB * D(-1) / D(4)),
    pscale(pmul(q1_2, pmul(q3_2, pmul(q5, q6))), sinB * D(-1) / D(4)),
    pscale(pmul(q1_2, pmul(q3, pmul(q4_2, q6))), sinB * D(-1) / D(4)),
    pscale(pmul(q1_2, pmul(q3, pmul(q4, q5_2))), sinB * D(-1) / D(4)),
    pscale(pmul(q1_2, pmul(q4_3, q5)), sinB * D(-1) / D(12)),
    pscale(pmul(q1, pmul(q2_4, q10)), sinB * D(-1) / D(24)),
    pscale(pmul(q1, pmul(q2_3, pmul(q3, q9))), sinB * D(-1) / D(6)),
    pscale(pmul(q1, pmul(q2_3, pmul(q4, q8))), sinB * D(-1) / D(6)),
    pscale(pmul(q1, pmul(q2_3, pmul(q5, q7))), sinB * D(-1) / D(6)),
    pscale(pmul(q1, pmul(q2_3, q6_2)), sinB * D(-1) / D(12)),
    pscale(pmul(q1, pmul(q2_2, pmul(q3_2, q8))), sinB * D(-1) / D(4)),
    pscale(pmul(q1, pmul(q2_2, pmul(q3, pmul(q4, q7)))), sinB * D(-1) / D(2)),
    pscale(pmul(q1, pmul(q2_2, pmul(q3, pmul(q5, q6)))), sinB * D(-1) / D(2)),
    pscale(pmul(q1, pmul(q2_2, pmul(q4_2, q6))), sinB * D(-1) / D(4)),
    pscale(pmul(q1, pmul(q2_2, pmul(q4, q5_2))), sinB * D(-1) / D(4)),
    pscale(pmul(q1, pmul(q2, pmul(q3_3, q7))), sinB * D(-1) / D(6)),
    pscale(pmul(q1, pmul(q2, pmul(q3_2, pmul(q4, q6)))), sinB * D(-1) / D(2)),
    pscale(pmul(q1, pmul(q2, pmul(q3_2, q5_2))), sinB * D(-1) / D(4)),
    pscale(pmul(q1, pmul(q2, pmul(q3, pmul(q4_2, q5)))), sinB * D(-1) / D(2)),
    pscale(pmul(q1, pmul(q2, q4_4)), sinB * D(-1) / D(24)),
    pscale(pmul(q1, pmul(q3_4, q6)), sinB * D(-1) / D(24)),
    pscale(pmul(q1, pmul(q3_3, pmul(q4, q5))), sinB * D(-1) / D(6)),
    pscale(pmul(q1, pmul(q3_2, q4_3)), sinB * D(-1) / D(12)),
    pscale(pmul(q2_5, q9), sinB * D(-1) / D(120)),
    pscale(pmul(q2_4, pmul(q3, q8)), sinB * D(-1) / D(24)),
    pscale(pmul(q2_4, pmul(q4, q7)), sinB * D(-1) / D(24)),
    pscale(pmul(q2_4, pmul(q5, q6)), sinB * D(-1) / D(24)),
    pscale(pmul(q2_3, pmul(q3_2, q7)), sinB * D(-1) / D(12)),
    pscale(pmul(q2_3, pmul(q3, pmul(q4, q6))), sinB * D(-1) / D(6)),
    pscale(pmul(q2_3, pmul(q3, q5_2)), sinB * D(-1) / D(12)),
    pscale(pmul(q2_3, pmul(q4_2, q5)), sinB * D(-1) / D(12)),
    pscale(pmul(q2_2, pmul(q3_3, q6)), sinB * D(-1) / D(12)),
    pscale(pmul(q2_2, pmul(q3_2, pmul(q4, q5))), sinB * D(-1) / D(4)),
    pscale(pmul(q2_2, pmul(q3, q4_3)), sinB * D(-1) / D(12)),
    pscale(pmul(q2, pmul(q3_4, q5)), sinB * D(-1) / D(24)),
    pscale(pmul(q2, pmul(q3_3, q4_2)), sinB * D(-1) / D(12)),
    pscale(pmul(q3_5, q4), sinB * D(-1) / D(120)),
    pscale(pmul(q1_7, q12), sinB * D(1) / D(5040)),
    pscale(pmul(q1_6, pmul(q2, q11)), sinB * D(1) / D(720)),
    pscale(pmul(q1_6, pmul(q3, q10)), sinB * D(1) / D(720)),
    pscale(pmul(q1_6, pmul(q4, q9)), sinB * D(1) / D(720)),
    pscale(pmul(q1_6, pmul(q5, q8)), sinB * D(1) / D(720)),
    pscale(pmul(q1_6, pmul(q6, q7)), sinB * D(1) / D(720)),
    pscale(pmul(q1_5, pmul(q2_2, q10)), sinB * D(1) / D(240)),
    pscale(pmul(q1_5, pmul(q2, pmul(q3, q9))), sinB * D(1) / D(120)),
    pscale(pmul(q1_5, pmul(q2, pmul(q4, q8))), sinB * D(1) / D(120)),
    pscale(pmul(q1_5, pmul(q2, pmul(q5, q7))), sinB * D(1) / D(120)),
    pscale(pmul(q1_5, pmul(q2, q6_2)), sinB * D(1) / D(240)),
    pscale(pmul(q1_5, pmul(q3_2, q8)), sinB * D(1) / D(240)),
    pscale(pmul(q1_5, pmul(q3, pmul(q4, q7))), sinB * D(1) / D(120)),
    pscale(pmul(q1_5, pmul(q3, pmul(q5, q6))), sinB * D(1) / D(120)),
    pscale(pmul(q1_5, pmul(q4_2, q6)), sinB * D(1) / D(240)),
    pscale(pmul(q1_5, pmul(q4, q5_2)), sinB * D(1) / D(240)),
    pscale(pmul(q1_4, pmul(q2_3, q9)), sinB * D(1) / D(144)),
    pscale(pmul(q1_4, pmul(q2_2, pmul(q3, q8))), sinB * D(1) / D(48)),
    pscale(pmul(q1_4, pmul(q2_2, pmul(q4, q7))), sinB * D(1) / D(48)),
    pscale(pmul(q1_4, pmul(q2_2, pmul(q5, q6))), sinB * D(1) / D(48)),
    pscale(pmul(q1_4, pmul(q2, pmul(q3_2, q7))), sinB * D(1) / D(48)),
    pscale(pmul(q1_4, pmul(q2, pmul(q3, pmul(q4, q6)))), sinB * D(1) / D(24)),
    pscale(pmul(q1_4, pmul(q2, pmul(q3, q5_2))), sinB * D(1) / D(48)),
    pscale(pmul(q1_4, pmul(q2, pmul(q4_2, q5))), sinB * D(1) / D(48)),
    pscale(pmul(q1_4, pmul(q3_3, q6)), sinB * D(1) / D(144)),
    pscale(pmul(q1_4, pmul(q3_2, pmul(q4, q5))), sinB * D(1) / D(48)),
    pscale(pmul(q1_4, pmul(q3, q4_3)), sinB * D(1) / D(144)),
    pscale(pmul(q1_3, pmul(q2_4, q8)), sinB * D(1) / D(144)),
    pscale(pmul(q1_3, pmul(q2_3, pmul(q3, q7))), sinB * D(1) / D(36)),
    pscale(pmul(q1_3, pmul(q2_3, pmul(q4, q6))), sinB * D(1) / D(36)),
    pscale(pmul(q1_3, pmul(q2_3, q5_2)), sinB * D(1) / D(72)),
    pscale(pmul(q1_3, pmul(q2_2, pmul(q3_2, q6))), sinB * D(1) / D(24)),
    pscale(pmul(q1_3, pmul(q2_2, pmul(q3, pmul(q4, q5)))), sinB * D(1) / D(12)),
    pscale(pmul(q1_3, pmul(q2_2, q4_3)), sinB * D(1) / D(72)),
    pscale(pmul(q1_3, pmul(q2, pmul(q3_3, q5))), sinB * D(1) / D(36)),
    pscale(pmul(q1_3, pmul(q2, pmul(q3_2, q4_2))), sinB * D(1) / D(24)),
    pscale(pmul(q1_3, pmul(q3_4, q4)), sinB * D(1) / D(144)),
    pscale(pmul(q1_2, pmul(q2_5, q7)), sinB * D(1) / D(240)),
    pscale(pmul(q1_2, pmul(q2_4, pmul(q3, q6))), sinB * D(1) / D(48)),
    pscale(pmul(q1_2, pmul(q2_4, pmul(q4, q5))), sinB * D(1) / D(48)),
    pscale(pmul(q1_2, pmul(q2_3, pmul(q3_2, q5))), sinB * D(1) / D(24)),
    pscale(pmul(q1_2, pmul(q2_3, pmul(q3, q4_2))), sinB * D(1) / D(24)),
    pscale(pmul(q1_2, pmul(q2_2, pmul(q3_3, q4))), sinB * D(1) / D(24)),
    pscale(pmul(q1_2, pmul(q2, q3_5)), sinB * D(1) / D(240)),
    pscale(pmul(q1, pmul(q2_6, q6)), sinB * D(1) / D(720)),
    pscale(pmul(q1, pmul(q2_5, pmul(q3, q5))), sinB * D(1) / D(120)),
    pscale(pmul(q1, pmul(q2_5, q4_2)), sinB * D(1) / D(240)),
    pscale(pmul(q1, pmul(q2_4, pmul(q3_2, q4))), sinB * D(1) / D(48)),
    pscale(pmul(q1, pmul(q2_3, q3_4)), sinB * D(1) / D(144)),
    pscale(pmul(q2_7, q5), sinB * D(1) / D(5040)),
    pscale(pmul(q2_6, pmul(q3, q4)), sinB * D(1) / D(720)),
    pscale(pmul(q2_5, q3_3), sinB * D(1) / D(720)),
    pscale(pmul(q1_9, q10), sinB * D(-1) / D(362880)),
    pscale(pmul(q1_8, pmul(q2, q9)), sinB * D(-1) / D(40320)),
    pscale(pmul(q1_8, pmul(q3, q8)), sinB * D(-1) / D(40320)),
    pscale(pmul(q1_8, pmul(q4, q7)), sinB * D(-1) / D(40320)),
    pscale(pmul(q1_8, pmul(q5, q6)), sinB * D(-1) / D(40320)),
    pscale(pmul(q1_7, pmul(q2_2, q8)), sinB * D(-1) / D(10080)),
    pscale(pmul(q1_7, pmul(q2, pmul(q3, q7))), sinB * D(-1) / D(5040)),
    pscale(pmul(q1_7, pmul(q2, pmul(q4, q6))), sinB * D(-1) / D(5040)),
    pscale(pmul(q1_7, pmul(q2, q5_2)), sinB * D(-1) / D(10080)),
    pscale(pmul(q1_7, pmul(q3_2, q6)), sinB * D(-1) / D(10080)),
    pscale(pmul(q1_7, pmul(q3, pmul(q4, q5))), sinB * D(-1) / D(5040)),
    pscale(pmul(q1_7, q4_3), sinB * D(-1) / D(30240)),
    pscale(pmul(q1_6, pmul(q2_3, q7)), sinB * D(-1) / D(4320)),
    pscale(pmul(q1_6, pmul(q2_2, pmul(q3, q6))), sinB * D(-1) / D(1440)),
    pscale(pmul(q1_6, pmul(q2_2, pmul(q4, q5))), sinB * D(-1) / D(1440)),
    pscale(pmul(q1_6, pmul(q2, pmul(q3_2, q5))), sinB * D(-1) / D(1440)),
    pscale(pmul(q1_6, pmul(q2, pmul(q3, q4_2))), sinB * D(-1) / D(1440)),
    pscale(pmul(q1_6, pmul(q3_3, q4)), sinB * D(-1) / D(4320)),
    pscale(pmul(q1_5, pmul(q2_4, q6)), sinB * D(-1) / D(2880)),
    pscale(pmul(q1_5, pmul(q2_3, pmul(q3, q5))), sinB * D(-1) / D(720)),
    pscale(pmul(q1_5, pmul(q2_3, q4_2)), sinB * D(-1) / D(1440)),
    pscale(pmul(q1_5, pmul(q2_2, pmul(q3_2, q4))), sinB * D(-1) / D(480)),
    pscale(pmul(q1_5, pmul(q2, q3_4)), sinB * D(-1) / D(2880)),
    pscale(pmul(q1_4, pmul(q2_5, q5)), sinB * D(-1) / D(2880)),
    pscale(pmul(q1_4, pmul(q2_4, pmul(q3, q4))), sinB * D(-1) / D(576)),
    pscale(pmul(q1_4, pmul(q2_3, q3_3)), sinB * D(-1) / D(864)),
    pscale(pmul(q1_3, pmul(q2_6, q4)), sinB * D(-1) / D(4320)),
    pscale(pmul(q1_3, pmul(q2_5, q3_2)), sinB * D(-1) / D(1440)),
    pscale(pmul(q1_2, pmul(q2_7, q3)), sinB * D(-1) / D(10080)),
    pscale(pmul(q1, q2_9), sinB * D(-1) / D(362880)),
    pscale(pmul(q1_11, q8), sinB * D(1) / D(39916800)),
    pscale(pmul(q1_10, pmul(q2, q7)), sinB * D(1) / D(3628800)),
    pscale(pmul(q1_10, pmul(q3, q6)), sinB * D(1) / D(3628800)),
    pscale(pmul(q1_10, pmul(q4, q5)), sinB * D(1) / D(3628800)),
    pscale(pmul(q1_9, pmul(q2_2, q6)), sinB * D(1) / D(725760)),
    pscale(pmul(q1_9, pmul(q2, pmul(q3, q5))), sinB * D(1) / D(362880)),
    pscale(pmul(q1_9, pmul(q2, q4_2)), sinB * D(1) / D(725760)),
    pscale(pmul(q1_9, pmul(q3_2, q4)), sinB * D(1) / D(725760)),
    pscale(pmul(q1_8, pmul(q2_3, q5)), sinB * D(1) / D(241920)),
    pscale(pmul(q1_8, pmul(q2_2, pmul(q3, q4))), sinB * D(1) / D(80640)),
    pscale(pmul(q1_8, pmul(q2, q3_3)), sinB * D(1) / D(241920)),
    pscale(pmul(q1_7, pmul(q2_4, q4)), sinB * D(1) / D(120960)),
    pscale(pmul(q1_7, pmul(q2_3, q3_2)), sinB * D(1) / D(60480)),
    pscale(pmul(q1_6, pmul(q2_5, q3)), sinB * D(1) / D(86400)),
    pscale(pmul(q1_5, q2_7), sinB * D(1) / D(604800)),
    pscale(pmul(q1_13, q6), sinB * D(-1) / D(6227020800)),
    pscale(pmul(q1_12, pmul(q2, q5)), sinB * D(-1) / D(479001600)),
    pscale(pmul(q1_12, pmul(q3, q4)), sinB * D(-1) / D(479001600)),
    pscale(pmul(q1_11, pmul(q2_2, q4)), sinB * D(-1) / D(79833600)),
    pscale(pmul(q1_11, pmul(q2, q3_2)), sinB * D(-1) / D(79833600)),
    pscale(pmul(q1_10, pmul(q2_3, q3)), sinB * D(-1) / D(21772800)),
    pscale(pmul(q1_9, q2_5), sinB * D(-1) / D(43545600)),
    pscale(pmul(q1_15, q4), sinB * D(1) / D(1307674368000)),
    pscale(pmul(q1_14, pmul(q2, q3)), sinB * D(1) / D(87178291200)),
    pscale(pmul(q1_13, q2_3), sinB * D(1) / D(37362124800)),
    pscale(pmul(q1_17, q2), sinB * D(-1) / D(355687428096000)),
    pscale(pmul(q1_2, q17), cosB * D(-1) / D(2)),
    pscale(pmul(q1, pmul(q2, q16)), cosB * D(-1)),
    pscale(pmul(q1, pmul(q3, q15)), cosB * D(-1)),
    pscale(pmul(q1, pmul(q4, q14)), cosB * D(-1)),
    pscale(pmul(q1, pmul(q5, q13)), cosB * D(-1)),
    pscale(pmul(q1, pmul(q6, q12)), cosB * D(-1)),
    pscale(pmul(q1, pmul(q7, q11)), cosB * D(-1)),
    pscale(pmul(q1, pmul(q8, q10)), cosB * D(-1)),
    pscale(pmul(q1, q9_2), cosB * D(-1) / D(2)),
    pscale(pmul(q2_2, q15), cosB * D(-1) / D(2)),
    pscale(pmul(q2, pmul(q3, q14)), cosB * D(-1)),
    pscale(pmul(q2, pmul(q4, q13)), cosB * D(-1)),
    pscale(pmul(q2, pmul(q5, q12)), cosB * D(-1)),
    pscale(pmul(q2, pmul(q6, q11)), cosB * D(-1)),
    pscale(pmul(q2, pmul(q7, q10)), cosB * D(-1)),
    pscale(pmul(q2, pmul(q8, q9)), cosB * D(-1)),
    pscale(pmul(q3_2, q13), cosB * D(-1) / D(2)),
    pscale(pmul(q3, pmul(q4, q12)), cosB * D(-1)),
    pscale(pmul(q3, pmul(q5, q11)), cosB * D(-1)),
    pscale(pmul(q3, pmul(q6, q10)), cosB * D(-1)),
    pscale(pmul(q3, pmul(q7, q9)), cosB * D(-1)),
    pscale(pmul(q3, q8_2), cosB * D(-1) / D(2)),
    pscale(pmul(q4_2, q11), cosB * D(-1) / D(2)),
    pscale(pmul(q4, pmul(q5, q10)), cosB * D(-1)),
    pscale(pmul(q4, pmul(q6, q9)), cosB * D(-1)),
    pscale(pmul(q4, pmul(q7, q8)), cosB * D(-1)),
    pscale(pmul(q5_2, q9), cosB * D(-1) / D(2)),
    pscale(pmul(q5, pmul(q6, q8)), cosB * D(-1)),
    pscale(pmul(q5, q7_2), cosB * D(-1) / D(2)),
    pscale(pmul(q6_2, q7), cosB * D(-1) / D(2)),
    pscale(pmul(q1_4, q15), cosB * D(1) / D(24)),
    pscale(pmul(q1_3, pmul(q2, q14)), cosB * D(1) / D(6)),
    pscale(pmul(q1_3, pmul(q3, q13)), cosB * D(1) / D(6)),
    pscale(pmul(q1_3, pmul(q4, q12)), cosB * D(1) / D(6)),
    pscale(pmul(q1_3, pmul(q5, q11)), cosB * D(1) / D(6)),
    pscale(pmul(q1_3, pmul(q6, q10)), cosB * D(1) / D(6)),
    pscale(pmul(q1_3, pmul(q7, q9)), cosB * D(1) / D(6)),
    pscale(pmul(q1_3, q8_2), cosB * D(1) / D(12)),
    pscale(pmul(q1_2, pmul(q2_2, q13)), cosB * D(1) / D(4)),
    pscale(pmul(q1_2, pmul(q2, pmul(q3, q12))), cosB * D(1) / D(2)),
    pscale(pmul(q1_2, pmul(q2, pmul(q4, q11))), cosB * D(1) / D(2)),
    pscale(pmul(q1_2, pmul(q2, pmul(q5, q10))), cosB * D(1) / D(2)),
    pscale(pmul(q1_2, pmul(q2, pmul(q6, q9))), cosB * D(1) / D(2)),
    pscale(pmul(q1_2, pmul(q2, pmul(q7, q8))), cosB * D(1) / D(2)),
    pscale(pmul(q1_2, pmul(q3_2, q11)), cosB * D(1) / D(4)),
    pscale(pmul(q1_2, pmul(q3, pmul(q4, q10))), cosB * D(1) / D(2)),
    pscale(pmul(q1_2, pmul(q3, pmul(q5, q9))), cosB * D(1) / D(2)),
    pscale(pmul(q1_2, pmul(q3, pmul(q6, q8))), cosB * D(1) / D(2)),
    pscale(pmul(q1_2, pmul(q3, q7_2)), cosB * D(1) / D(4)),
    pscale(pmul(q1_2, pmul(q4_2, q9)), cosB * D(1) / D(4)),
    pscale(pmul(q1_2, pmul(q4, pmul(q5, q8))), cosB * D(1) / D(2)),
    pscale(pmul(q1_2, pmul(q4, pmul(q6, q7))), cosB * D(1) / D(2)),
    pscale(pmul(q1_2, pmul(q5_2, q7)), cosB * D(1) / D(4)),
    pscale(pmul(q1_2, pmul(q5, q6_2)), cosB * D(1) / D(4)),
    pscale(pmul(q1, pmul(q2_3, q12)), cosB * D(1) / D(6)),
    pscale(pmul(q1, pmul(q2_2, pmul(q3, q11))), cosB * D(1) / D(2)),
    pscale(pmul(q1, pmul(q2_2, pmul(q4, q10))), cosB * D(1) / D(2)),
    pscale(pmul(q1, pmul(q2_2, pmul(q5, q9))), cosB * D(1) / D(2)),
    pscale(pmul(q1, pmul(q2_2, pmul(q6, q8))), cosB * D(1) / D(2)),
    pscale(pmul(q1, pmul(q2_2, q7_2)), cosB * D(1) / D(4)),
    pscale(pmul(q1, pmul(q2, pmul(q3_2, q10))), cosB * D(1) / D(2)),
    pscale(pmul(q1, pmul(q2, pmul(q3, pmul(q4, q9)))), cosB * D(1)),
    pscale(pmul(q1, pmul(q2, pmul(q3, pmul(q5, q8)))), cosB * D(1)),
    pscale(pmul(q1, pmul(q2, pmul(q3, pmul(q6, q7)))), cosB * D(1)),
    pscale(pmul(q1, pmul(q2, pmul(q4_2, q8))), cosB * D(1) / D(2)),
    pscale(pmul(q1, pmul(q2, pmul(q4, pmul(q5, q7)))), cosB * D(1)),
    pscale(pmul(q1, pmul(q2, pmul(q4, q6_2))), cosB * D(1) / D(2)),
    pscale(pmul(q1, pmul(q2, pmul(q5_2, q6))), cosB * D(1) / D(2)),
    pscale(pmul(q1, pmul(q3_3, q9)), cosB * D(1) / D(6)),
    pscale(pmul(q1, pmul(q3_2, pmul(q4, q8))), cosB * D(1) / D(2)),
    pscale(pmul(q1, pmul(q3_2, pmul(q5, q7))), cosB * D(1) / D(2)),
    pscale(pmul(q1, pmul(q3_2, q6_2)), cosB * D(1) / D(4)),
    pscale(pmul(q1, pmul(q3, pmul(q4_2, q7))), cosB * D(1) / D(2)),
    pscale(pmul(q1, pmul(q3, pmul(q4, pmul(q5, q6)))), cosB * D(1)),
    pscale(pmul(q1, pmul(q3, q5_3)), cosB * D(1) / D(6)),
    pscale(pmul(q1, pmul(q4_3, q6)), cosB * D(1) / D(6)),
    pscale(pmul(q1, pmul(q4_2, q5_2)), cosB * D(1) / D(4)),
    pscale(pmul(q2_4, q11), cosB * D(1) / D(24)),
    pscale(pmul(q2_3, pmul(q3, q10)), cosB * D(1) / D(6)),
    pscale(pmul(q2_3, pmul(q4, q9)), cosB * D(1) / D(6)),
    pscale(pmul(q2_3, pmul(q5, q8)), cosB * D(1) / D(6)),
    pscale(pmul(q2_3, pmul(q6, q7)), cosB * D(1) / D(6)),
    pscale(pmul(q2_2, pmul(q3_2, q9)), cosB * D(1) / D(4)),
    pscale(pmul(q2_2, pmul(q3, pmul(q4, q8))), cosB * D(1) / D(2)),
    pscale(pmul(q2_2, pmul(q3, pmul(q5, q7))), cosB * D(1) / D(2)),
    pscale(pmul(q2_2, pmul(q3, q6_2)), cosB * D(1) / D(4)),
    pscale(pmul(q2_2, pmul(q4_2, q7)), cosB * D(1) / D(4)),
    pscale(pmul(q2_2, pmul(q4, pmul(q5, q6))), cosB * D(1) / D(2)),
    pscale(pmul(q2_2, q5_3), cosB * D(1) / D(12)),
    pscale(pmul(q2, pmul(q3_3, q8)), cosB * D(1) / D(6)),
    pscale(pmul(q2, pmul(q3_2, pmul(q4, q7))), cosB * D(1) / D(2)),
    pscale(pmul(q2, pmul(q3_2, pmul(q5, q6))), cosB * D(1) / D(2)),
    pscale(pmul(q2, pmul(q3, pmul(q4_2, q6))), cosB * D(1) / D(2)),
    pscale(pmul(q2, pmul(q3, pmul(q4, q5_2))), cosB * D(1) / D(2)),
    pscale(pmul(q2, pmul(q4_3, q5)), cosB * D(1) / D(6)),
    pscale(pmul(q3_4, q7), cosB * D(1) / D(24)),
    pscale(pmul(q3_3, pmul(q4, q6)), cosB * D(1) / D(6)),
    pscale(pmul(q3_3, q5_2), cosB * D(1) / D(12)),
    pscale(pmul(q3_2, pmul(q4_2, q5)), cosB * D(1) / D(4)),
    pscale(pmul(q3, q4_4), cosB * D(1) / D(24)),
    pscale(pmul(q1_6, q13), cosB * D(-1) / D(720)),
    pscale(pmul(q1_5, pmul(q2, q12)), cosB * D(-1) / D(120)),
    pscale(pmul(q1_5, pmul(q3, q11)), cosB * D(-1) / D(120)),
    pscale(pmul(q1_5, pmul(q4, q10)), cosB * D(-1) / D(120)),
    pscale(pmul(q1_5, pmul(q5, q9)), cosB * D(-1) / D(120)),
    pscale(pmul(q1_5, pmul(q6, q8)), cosB * D(-1) / D(120)),
    pscale(pmul(q1_5, q7_2), cosB * D(-1) / D(240)),
    pscale(pmul(q1_4, pmul(q2_2, q11)), cosB * D(-1) / D(48)),
    pscale(pmul(q1_4, pmul(q2, pmul(q3, q10))), cosB * D(-1) / D(24)),
    pscale(pmul(q1_4, pmul(q2, pmul(q4, q9))), cosB * D(-1) / D(24)),
    pscale(pmul(q1_4, pmul(q2, pmul(q5, q8))), cosB * D(-1) / D(24)),
    pscale(pmul(q1_4, pmul(q2, pmul(q6, q7))), cosB * D(-1) / D(24)),
    pscale(pmul(q1_4, pmul(q3_2, q9)), cosB * D(-1) / D(48)),
    pscale(pmul(q1_4, pmul(q3, pmul(q4, q8))), cosB * D(-1) / D(24)),
    pscale(pmul(q1_4, pmul(q3, pmul(q5, q7))), cosB * D(-1) / D(24)),
    pscale(pmul(q1_4, pmul(q3, q6_2)), cosB * D(-1) / D(48)),
    pscale(pmul(q1_4, pmul(q4_2, q7)), cosB * D(-1) / D(48)),
    pscale(pmul(q1_4, pmul(q4, pmul(q5, q6))), cosB * D(-1) / D(24)),
    pscale(pmul(q1_4, q5_3), cosB * D(-1) / D(144)),
    pscale(pmul(q1_3, pmul(q2_3, q10)), cosB * D(-1) / D(36)),
    pscale(pmul(q1_3, pmul(q2_2, pmul(q3, q9))), cosB * D(-1) / D(12)),
    pscale(pmul(q1_3, pmul(q2_2, pmul(q4, q8))), cosB * D(-1) / D(12)),
    pscale(pmul(q1_3, pmul(q2_2, pmul(q5, q7))), cosB * D(-1) / D(12)),
    pscale(pmul(q1_3, pmul(q2_2, q6_2)), cosB * D(-1) / D(24)),
    pscale(pmul(q1_3, pmul(q2, pmul(q3_2, q8))), cosB * D(-1) / D(12)),
    pscale(pmul(q1_3, pmul(q2, pmul(q3, pmul(q4, q7)))), cosB * D(-1) / D(6)),
    pscale(pmul(q1_3, pmul(q2, pmul(q3, pmul(q5, q6)))), cosB * D(-1) / D(6)),
    pscale(pmul(q1_3, pmul(q2, pmul(q4_2, q6))), cosB * D(-1) / D(12)),
    pscale(pmul(q1_3, pmul(q2, pmul(q4, q5_2))), cosB * D(-1) / D(12)),
    pscale(pmul(q1_3, pmul(q3_3, q7)), cosB * D(-1) / D(36)),
    pscale(pmul(q1_3, pmul(q3_2, pmul(q4, q6))), cosB * D(-1) / D(12)),
    pscale(pmul(q1_3, pmul(q3_2, q5_2)), cosB * D(-1) / D(24)),
    pscale(pmul(q1_3, pmul(q3, pmul(q4_2, q5))), cosB * D(-1) / D(12)),
    pscale(pmul(q1_3, q4_4), cosB * D(-1) / D(144)),
    pscale(pmul(q1_2, pmul(q2_4, q9)), cosB * D(-1) / D(48)),
    pscale(pmul(q1_2, pmul(q2_3, pmul(q3, q8))), cosB * D(-1) / D(12)),
    pscale(pmul(q1_2, pmul(q2_3, pmul(q4, q7))), cosB * D(-1) / D(12)),
    pscale(pmul(q1_2, pmul(q2_3, pmul(q5, q6))), cosB * D(-1) / D(12)),
    pscale(pmul(q1_2, pmul(q2_2, pmul(q3_2, q7))), cosB * D(-1) / D(8)),
    pscale(pmul(q1_2, pmul(q2_2, pmul(q3, pmul(q4, q6)))), cosB * D(-1) / D(4)),
    pscale(pmul(q1_2, pmul(q2_2, pmul(q3, q5_2))), cosB * D(-1) / D(8)),
    pscale(pmul(q1_2, pmul(q2_2, pmul(q4_2, q5))), cosB * D(-1) / D(8)),
    pscale(pmul(q1_2, pmul(q2, pmul(q3_3, q6))), cosB * D(-1) / D(12)),
    pscale(pmul(q1_2, pmul(q2, pmul(q3_2, pmul(q4, q5)))), cosB * D(-1) / D(4)),
    pscale(pmul(q1_2, pmul(q2, pmul(q3, q4_3))), cosB * D(-1) / D(12)),
    pscale(pmul(q1_2, pmul(q3_4, q5)), cosB * D(-1) / D(48)),
    pscale(pmul(q1_2, pmul(q3_3, q4_2)), cosB * D(-1) / D(24)),
    pscale(pmul(q1, pmul(q2_5, q8)), cosB * D(-1) / D(120)),
    pscale(pmul(q1, pmul(q2_4, pmul(q3, q7))), cosB * D(-1) / D(24)),
    pscale(pmul(q1, pmul(q2_4, pmul(q4, q6))), cosB * D(-1) / D(24)),
    pscale(pmul(q1, pmul(q2_4, q5_2)), cosB * D(-1) / D(48)),
    pscale(pmul(q1, pmul(q2_3, pmul(q3_2, q6))), cosB * D(-1) / D(12)),
    pscale(pmul(q1, pmul(q2_3, pmul(q3, pmul(q4, q5)))), cosB * D(-1) / D(6)),
    pscale(pmul(q1, pmul(q2_3, q4_3)), cosB * D(-1) / D(36)),
    pscale(pmul(q1, pmul(q2_2, pmul(q3_3, q5))), cosB * D(-1) / D(12)),
    pscale(pmul(q1, pmul(q2_2, pmul(q3_2, q4_2))), cosB * D(-1) / D(8)),
    pscale(pmul(q1, pmul(q2, pmul(q3_4, q4))), cosB * D(-1) / D(24)),
    pscale(pmul(q1, q3_6), cosB * D(-1) / D(720)),
    pscale(pmul(q2_6, q7), cosB * D(-1) / D(720)),
    pscale(pmul(q2_5, pmul(q3, q6)), cosB * D(-1) / D(120)),
    pscale(pmul(q2_5, pmul(q4, q5)), cosB * D(-1) / D(120)),
    pscale(pmul(q2_4, pmul(q3_2, q5)), cosB * D(-1) / D(48)),
    pscale(pmul(q2_4, pmul(q3, q4_2)), cosB * D(-1) / D(48)),
    pscale(pmul(q2_3, pmul(q3_3, q4)), cosB * D(-1) / D(36)),
    pscale(pmul(q2_2, q3_5), cosB * D(-1) / D(240)),
    pscale(pmul(q1_8, q11), cosB * D(1) / D(40320)),
    pscale(pmul(q1_7, pmul(q2, q10)), cosB * D(1) / D(5040)),
    pscale(pmul(q1_7, pmul(q3, q9)), cosB * D(1) / D(5040)),
    pscale(pmul(q1_7, pmul(q4, q8)), cosB * D(1) / D(5040)),
    pscale(pmul(q1_7, pmul(q5, q7)), cosB * D(1) / D(5040)),
    pscale(pmul(q1_7, q6_2), cosB * D(1) / D(10080)),
    pscale(pmul(q1_6, pmul(q2_2, q9)), cosB * D(1) / D(1440)),
    pscale(pmul(q1_6, pmul(q2, pmul(q3, q8))), cosB * D(1) / D(720)),
    pscale(pmul(q1_6, pmul(q2, pmul(q4, q7))), cosB * D(1) / D(720)),
    pscale(pmul(q1_6, pmul(q2, pmul(q5, q6))), cosB * D(1) / D(720)),
    pscale(pmul(q1_6, pmul(q3_2, q7)), cosB * D(1) / D(1440)),
    pscale(pmul(q1_6, pmul(q3, pmul(q4, q6))), cosB * D(1) / D(720)),
    pscale(pmul(q1_6, pmul(q3, q5_2)), cosB * D(1) / D(1440)),
    pscale(pmul(q1_6, pmul(q4_2, q5)), cosB * D(1) / D(1440)),
    pscale(pmul(q1_5, pmul(q2_3, q8)), cosB * D(1) / D(720)),
    pscale(pmul(q1_5, pmul(q2_2, pmul(q3, q7))), cosB * D(1) / D(240)),
    pscale(pmul(q1_5, pmul(q2_2, pmul(q4, q6))), cosB * D(1) / D(240)),
    pscale(pmul(q1_5, pmul(q2_2, q5_2)), cosB * D(1) / D(480)),
    pscale(pmul(q1_5, pmul(q2, pmul(q3_2, q6))), cosB * D(1) / D(240)),
    pscale(pmul(q1_5, pmul(q2, pmul(q3, pmul(q4, q5)))), cosB * D(1) / D(120)),
    pscale(pmul(q1_5, pmul(q2, q4_3)), cosB * D(1) / D(720)),
    pscale(pmul(q1_5, pmul(q3_3, q5)), cosB * D(1) / D(720)),
    pscale(pmul(q1_5, pmul(q3_2, q4_2)), cosB * D(1) / D(480)),
    pscale(pmul(q1_4, pmul(q2_4, q7)), cosB * D(1) / D(576)),
    pscale(pmul(q1_4, pmul(q2_3, pmul(q3, q6))), cosB * D(1) / D(144)),
    pscale(pmul(q1_4, pmul(q2_3, pmul(q4, q5))), cosB * D(1) / D(144)),
    pscale(pmul(q1_4, pmul(q2_2, pmul(q3_2, q5))), cosB * D(1) / D(96)),
    pscale(pmul(q1_4, pmul(q2_2, pmul(q3, q4_2))), cosB * D(1) / D(96)),
    pscale(pmul(q1_4, pmul(q2, pmul(q3_3, q4))), cosB * D(1) / D(144)),
    pscale(pmul(q1_4, q3_5), cosB * D(1) / D(2880)),
    pscale(pmul(q1_3, pmul(q2_5, q6)), cosB * D(1) / D(720)),
    pscale(pmul(q1_3, pmul(q2_4, pmul(q3, q5))), cosB * D(1) / D(144)),
    pscale(pmul(q1_3, pmul(q2_4, q4_2)), cosB * D(1) / D(288)),
    pscale(pmul(q1_3, pmul(q2_3, pmul(q3_2, q4))), cosB * D(1) / D(72)),
    pscale(pmul(q1_3, pmul(q2_2, q3_4)), cosB * D(1) / D(288)),
    pscale(pmul(q1_2, pmul(q2_6, q5)), cosB * D(1) / D(1440)),
    pscale(pmul(q1_2, pmul(q2_5, pmul(q3, q4))), cosB * D(1) / D(240)),
    pscale(pmul(q1_2, pmul(q2_4, q3_3)), cosB * D(1) / D(288)),
    pscale(pmul(q1, pmul(q2_7, q4)), cosB * D(1) / D(5040)),
    pscale(pmul(q1, pmul(q2_6, q3_2)), cosB * D(1) / D(1440)),
    pscale(pmul(q2_8, q3), cosB * D(1) / D(40320)),
    pscale(pmul(q1_10, q9), cosB * D(-1) / D(3628800)),
    pscale(pmul(q1_9, pmul(q2, q8)), cosB * D(-1) / D(362880)),
    pscale(pmul(q1_9, pmul(q3, q7)), cosB * D(-1) / D(362880)),
    pscale(pmul(q1_9, pmul(q4, q6)), cosB * D(-1) / D(362880)),
    pscale(pmul(q1_9, q5_2), cosB * D(-1) / D(725760)),
    pscale(pmul(q1_8, pmul(q2_2, q7)), cosB * D(-1) / D(80640)),
    pscale(pmul(q1_8, pmul(q2, pmul(q3, q6))), cosB * D(-1) / D(40320)),
    pscale(pmul(q1_8, pmul(q2, pmul(q4, q5))), cosB * D(-1) / D(40320)),
    pscale(pmul(q1_8, pmul(q3_2, q5)), cosB * D(-1) / D(80640)),
    pscale(pmul(q1_8, pmul(q3, q4_2)), cosB * D(-1) / D(80640)),
    pscale(pmul(q1_7, pmul(q2_3, q6)), cosB * D(-1) / D(30240)),
    pscale(pmul(q1_7, pmul(q2_2, pmul(q3, q5))), cosB * D(-1) / D(10080)),
    pscale(pmul(q1_7, pmul(q2_2, q4_2)), cosB * D(-1) / D(20160)),
    pscale(pmul(q1_7, pmul(q2, pmul(q3_2, q4))), cosB * D(-1) / D(10080)),
    pscale(pmul(q1_7, q3_4), cosB * D(-1) / D(120960)),
    pscale(pmul(q1_6, pmul(q2_4, q5)), cosB * D(-1) / D(17280)),
    pscale(pmul(q1_6, pmul(q2_3, pmul(q3, q4))), cosB * D(-1) / D(4320)),
    pscale(pmul(q1_6, pmul(q2_2, q3_3)), cosB * D(-1) / D(8640)),
    pscale(pmul(q1_5, pmul(q2_5, q4)), cosB * D(-1) / D(14400)),
    pscale(pmul(q1_5, pmul(q2_4, q3_2)), cosB * D(-1) / D(5760)),
    pscale(pmul(q1_4, pmul(q2_6, q3)), cosB * D(-1) / D(17280)),
    pscale(pmul(q1_3, q2_8), cosB * D(-1) / D(241920)),
    pscale(pmul(q1_12, q7), cosB * D(1) / D(479001600)),
    pscale(pmul(q1_11, pmul(q2, q6)), cosB * D(1) / D(39916800)),
    pscale(pmul(q1_11, pmul(q3, q5)), cosB * D(1) / D(39916800)),
    pscale(pmul(q1_11, q4_2), cosB * D(1) / D(79833600)),
    pscale(pmul(q1_10, pmul(q2_2, q5)), cosB * D(1) / D(7257600)),
    pscale(pmul(q1_10, pmul(q2, pmul(q3, q4))), cosB * D(1) / D(3628800)),
    pscale(pmul(q1_10, q3_3), cosB * D(1) / D(21772800)),
    pscale(pmul(q1_9, pmul(q2_3, q4)), cosB * D(1) / D(2177280)),
    pscale(pmul(q1_9, pmul(q2_2, q3_2)), cosB * D(1) / D(1451520)),
    pscale(pmul(q1_8, pmul(q2_4, q3)), cosB * D(1) / D(967680)),
    pscale(pmul(q1_7, q2_6), cosB * D(1) / D(3628800)),
    pscale(pmul(q1_14, q5), cosB * D(-1) / D(87178291200)),
    pscale(pmul(q1_13, pmul(q2, q4)), cosB * D(-1) / D(6227020800)),
    pscale(pmul(q1_13, q3_2), cosB * D(-1) / D(12454041600)),
    pscale(pmul(q1_12, pmul(q2_2, q3)), cosB * D(-1) / D(958003200)),
    pscale(pmul(q1_11, q2_4), cosB * D(-1) / D(958003200)),
    pscale(pmul(q1_16, q3), cosB * D(1) / D(20922789888000)),
    pscale(pmul(q1_15, q2_2), cosB * D(1) / D(2615348736000)),
    pscale(q1_19, cosB * D(-1) / D(121645100408832000)),
)
cos19 = padd(
    r19,   # [sin R]_19 m=1
    pscale(pmul(r1, r18), D(-1)),
    pscale(pmul(r2, r17), D(-1)),
    pscale(pmul(r3, r16), D(-1)),
    pscale(pmul(r4, r15), D(-1)),
    pscale(pmul(r5, r14), D(-1)),
    pscale(pmul(r6, r13), D(-1)),
    pscale(pmul(r7, r12), D(-1)),
    pscale(pmul(r8, r11), D(-1)),
    pscale(pmul(r9, r10), D(-1)),
    pscale(pmul(r1_3, r16), D(1) / D(6)),
    pscale(pmul(r1_2, pmul(r2, r15)), D(1) / D(2)),
    pscale(pmul(r1_2, pmul(r3, r14)), D(1) / D(2)),
    pscale(pmul(r1_2, pmul(r4, r13)), D(1) / D(2)),
    pscale(pmul(r1_2, pmul(r5, r12)), D(1) / D(2)),
    pscale(pmul(r1_2, pmul(r6, r11)), D(1) / D(2)),
    pscale(pmul(r1_2, pmul(r7, r10)), D(1) / D(2)),
    pscale(pmul(r1_2, pmul(r8, r9)), D(1) / D(2)),
    pscale(pmul(r1, pmul(r2_2, r14)), D(1) / D(2)),
    pscale(pmul(r1, pmul(r2, pmul(r3, r13))), D(1)),
    pscale(pmul(r1, pmul(r2, pmul(r4, r12))), D(1)),
    pscale(pmul(r1, pmul(r2, pmul(r5, r11))), D(1)),
    pscale(pmul(r1, pmul(r2, pmul(r6, r10))), D(1)),
    pscale(pmul(r1, pmul(r2, pmul(r7, r9))), D(1)),
    pscale(pmul(r1, pmul(r2, r8_2)), D(1) / D(2)),
    pscale(pmul(r1, pmul(r3_2, r12)), D(1) / D(2)),
    pscale(pmul(r1, pmul(r3, pmul(r4, r11))), D(1)),
    pscale(pmul(r1, pmul(r3, pmul(r5, r10))), D(1)),
    pscale(pmul(r1, pmul(r3, pmul(r6, r9))), D(1)),
    pscale(pmul(r1, pmul(r3, pmul(r7, r8))), D(1)),
    pscale(pmul(r1, pmul(r4_2, r10)), D(1) / D(2)),
    pscale(pmul(r1, pmul(r4, pmul(r5, r9))), D(1)),
    pscale(pmul(r1, pmul(r4, pmul(r6, r8))), D(1)),
    pscale(pmul(r1, pmul(r4, r7_2)), D(1) / D(2)),
    pscale(pmul(r1, pmul(r5_2, r8)), D(1) / D(2)),
    pscale(pmul(r1, pmul(r5, pmul(r6, r7))), D(1)),
    pscale(pmul(r1, r6_3), D(1) / D(6)),
    pscale(pmul(r2_3, r13), D(1) / D(6)),
    pscale(pmul(r2_2, pmul(r3, r12)), D(1) / D(2)),
    pscale(pmul(r2_2, pmul(r4, r11)), D(1) / D(2)),
    pscale(pmul(r2_2, pmul(r5, r10)), D(1) / D(2)),
    pscale(pmul(r2_2, pmul(r6, r9)), D(1) / D(2)),
    pscale(pmul(r2_2, pmul(r7, r8)), D(1) / D(2)),
    pscale(pmul(r2, pmul(r3_2, r11)), D(1) / D(2)),
    pscale(pmul(r2, pmul(r3, pmul(r4, r10))), D(1)),
    pscale(pmul(r2, pmul(r3, pmul(r5, r9))), D(1)),
    pscale(pmul(r2, pmul(r3, pmul(r6, r8))), D(1)),
    pscale(pmul(r2, pmul(r3, r7_2)), D(1) / D(2)),
    pscale(pmul(r2, pmul(r4_2, r9)), D(1) / D(2)),
    pscale(pmul(r2, pmul(r4, pmul(r5, r8))), D(1)),
    pscale(pmul(r2, pmul(r4, pmul(r6, r7))), D(1)),
    pscale(pmul(r2, pmul(r5_2, r7)), D(1) / D(2)),
    pscale(pmul(r2, pmul(r5, r6_2)), D(1) / D(2)),
    pscale(pmul(r3_3, r10), D(1) / D(6)),
    pscale(pmul(r3_2, pmul(r4, r9)), D(1) / D(2)),
    pscale(pmul(r3_2, pmul(r5, r8)), D(1) / D(2)),
    pscale(pmul(r3_2, pmul(r6, r7)), D(1) / D(2)),
    pscale(pmul(r3, pmul(r4_2, r8)), D(1) / D(2)),
    pscale(pmul(r3, pmul(r4, pmul(r5, r7))), D(1)),
    pscale(pmul(r3, pmul(r4, r6_2)), D(1) / D(2)),
    pscale(pmul(r3, pmul(r5_2, r6)), D(1) / D(2)),
    pscale(pmul(r4_3, r7), D(1) / D(6)),
    pscale(pmul(r4_2, pmul(r5, r6)), D(1) / D(2)),
    pscale(pmul(r4, r5_3), D(1) / D(6)),
    pscale(pmul(r1_5, r14), D(-1) / D(120)),
    pscale(pmul(r1_4, pmul(r2, r13)), D(-1) / D(24)),
    pscale(pmul(r1_4, pmul(r3, r12)), D(-1) / D(24)),
    pscale(pmul(r1_4, pmul(r4, r11)), D(-1) / D(24)),
    pscale(pmul(r1_4, pmul(r5, r10)), D(-1) / D(24)),
    pscale(pmul(r1_4, pmul(r6, r9)), D(-1) / D(24)),
    pscale(pmul(r1_4, pmul(r7, r8)), D(-1) / D(24)),
    pscale(pmul(r1_3, pmul(r2_2, r12)), D(-1) / D(12)),
    pscale(pmul(r1_3, pmul(r2, pmul(r3, r11))), D(-1) / D(6)),
    pscale(pmul(r1_3, pmul(r2, pmul(r4, r10))), D(-1) / D(6)),
    pscale(pmul(r1_3, pmul(r2, pmul(r5, r9))), D(-1) / D(6)),
    pscale(pmul(r1_3, pmul(r2, pmul(r6, r8))), D(-1) / D(6)),
    pscale(pmul(r1_3, pmul(r2, r7_2)), D(-1) / D(12)),
    pscale(pmul(r1_3, pmul(r3_2, r10)), D(-1) / D(12)),
    pscale(pmul(r1_3, pmul(r3, pmul(r4, r9))), D(-1) / D(6)),
    pscale(pmul(r1_3, pmul(r3, pmul(r5, r8))), D(-1) / D(6)),
    pscale(pmul(r1_3, pmul(r3, pmul(r6, r7))), D(-1) / D(6)),
    pscale(pmul(r1_3, pmul(r4_2, r8)), D(-1) / D(12)),
    pscale(pmul(r1_3, pmul(r4, pmul(r5, r7))), D(-1) / D(6)),
    pscale(pmul(r1_3, pmul(r4, r6_2)), D(-1) / D(12)),
    pscale(pmul(r1_3, pmul(r5_2, r6)), D(-1) / D(12)),
    pscale(pmul(r1_2, pmul(r2_3, r11)), D(-1) / D(12)),
    pscale(pmul(r1_2, pmul(r2_2, pmul(r3, r10))), D(-1) / D(4)),
    pscale(pmul(r1_2, pmul(r2_2, pmul(r4, r9))), D(-1) / D(4)),
    pscale(pmul(r1_2, pmul(r2_2, pmul(r5, r8))), D(-1) / D(4)),
    pscale(pmul(r1_2, pmul(r2_2, pmul(r6, r7))), D(-1) / D(4)),
    pscale(pmul(r1_2, pmul(r2, pmul(r3_2, r9))), D(-1) / D(4)),
    pscale(pmul(r1_2, pmul(r2, pmul(r3, pmul(r4, r8)))), D(-1) / D(2)),
    pscale(pmul(r1_2, pmul(r2, pmul(r3, pmul(r5, r7)))), D(-1) / D(2)),
    pscale(pmul(r1_2, pmul(r2, pmul(r3, r6_2))), D(-1) / D(4)),
    pscale(pmul(r1_2, pmul(r2, pmul(r4_2, r7))), D(-1) / D(4)),
    pscale(pmul(r1_2, pmul(r2, pmul(r4, pmul(r5, r6)))), D(-1) / D(2)),
    pscale(pmul(r1_2, pmul(r2, r5_3)), D(-1) / D(12)),
    pscale(pmul(r1_2, pmul(r3_3, r8)), D(-1) / D(12)),
    pscale(pmul(r1_2, pmul(r3_2, pmul(r4, r7))), D(-1) / D(4)),
    pscale(pmul(r1_2, pmul(r3_2, pmul(r5, r6))), D(-1) / D(4)),
    pscale(pmul(r1_2, pmul(r3, pmul(r4_2, r6))), D(-1) / D(4)),
    pscale(pmul(r1_2, pmul(r3, pmul(r4, r5_2))), D(-1) / D(4)),
    pscale(pmul(r1_2, pmul(r4_3, r5)), D(-1) / D(12)),
    pscale(pmul(r1, pmul(r2_4, r10)), D(-1) / D(24)),
    pscale(pmul(r1, pmul(r2_3, pmul(r3, r9))), D(-1) / D(6)),
    pscale(pmul(r1, pmul(r2_3, pmul(r4, r8))), D(-1) / D(6)),
    pscale(pmul(r1, pmul(r2_3, pmul(r5, r7))), D(-1) / D(6)),
    pscale(pmul(r1, pmul(r2_3, r6_2)), D(-1) / D(12)),
    pscale(pmul(r1, pmul(r2_2, pmul(r3_2, r8))), D(-1) / D(4)),
    pscale(pmul(r1, pmul(r2_2, pmul(r3, pmul(r4, r7)))), D(-1) / D(2)),
    pscale(pmul(r1, pmul(r2_2, pmul(r3, pmul(r5, r6)))), D(-1) / D(2)),
    pscale(pmul(r1, pmul(r2_2, pmul(r4_2, r6))), D(-1) / D(4)),
    pscale(pmul(r1, pmul(r2_2, pmul(r4, r5_2))), D(-1) / D(4)),
    pscale(pmul(r1, pmul(r2, pmul(r3_3, r7))), D(-1) / D(6)),
    pscale(pmul(r1, pmul(r2, pmul(r3_2, pmul(r4, r6)))), D(-1) / D(2)),
    pscale(pmul(r1, pmul(r2, pmul(r3_2, r5_2))), D(-1) / D(4)),
    pscale(pmul(r1, pmul(r2, pmul(r3, pmul(r4_2, r5)))), D(-1) / D(2)),
    pscale(pmul(r1, pmul(r2, r4_4)), D(-1) / D(24)),
    pscale(pmul(r1, pmul(r3_4, r6)), D(-1) / D(24)),
    pscale(pmul(r1, pmul(r3_3, pmul(r4, r5))), D(-1) / D(6)),
    pscale(pmul(r1, pmul(r3_2, r4_3)), D(-1) / D(12)),
    pscale(pmul(r2_5, r9), D(-1) / D(120)),
    pscale(pmul(r2_4, pmul(r3, r8)), D(-1) / D(24)),
    pscale(pmul(r2_4, pmul(r4, r7)), D(-1) / D(24)),
    pscale(pmul(r2_4, pmul(r5, r6)), D(-1) / D(24)),
    pscale(pmul(r2_3, pmul(r3_2, r7)), D(-1) / D(12)),
    pscale(pmul(r2_3, pmul(r3, pmul(r4, r6))), D(-1) / D(6)),
    pscale(pmul(r2_3, pmul(r3, r5_2)), D(-1) / D(12)),
    pscale(pmul(r2_3, pmul(r4_2, r5)), D(-1) / D(12)),
    pscale(pmul(r2_2, pmul(r3_3, r6)), D(-1) / D(12)),
    pscale(pmul(r2_2, pmul(r3_2, pmul(r4, r5))), D(-1) / D(4)),
    pscale(pmul(r2_2, pmul(r3, r4_3)), D(-1) / D(12)),
    pscale(pmul(r2, pmul(r3_4, r5)), D(-1) / D(24)),
    pscale(pmul(r2, pmul(r3_3, r4_2)), D(-1) / D(12)),
    pscale(pmul(r3_5, r4), D(-1) / D(120)),
    pscale(pmul(r1_7, r12), D(1) / D(5040)),
    pscale(pmul(r1_6, pmul(r2, r11)), D(1) / D(720)),
    pscale(pmul(r1_6, pmul(r3, r10)), D(1) / D(720)),
    pscale(pmul(r1_6, pmul(r4, r9)), D(1) / D(720)),
    pscale(pmul(r1_6, pmul(r5, r8)), D(1) / D(720)),
    pscale(pmul(r1_6, pmul(r6, r7)), D(1) / D(720)),
    pscale(pmul(r1_5, pmul(r2_2, r10)), D(1) / D(240)),
    pscale(pmul(r1_5, pmul(r2, pmul(r3, r9))), D(1) / D(120)),
    pscale(pmul(r1_5, pmul(r2, pmul(r4, r8))), D(1) / D(120)),
    pscale(pmul(r1_5, pmul(r2, pmul(r5, r7))), D(1) / D(120)),
    pscale(pmul(r1_5, pmul(r2, r6_2)), D(1) / D(240)),
    pscale(pmul(r1_5, pmul(r3_2, r8)), D(1) / D(240)),
    pscale(pmul(r1_5, pmul(r3, pmul(r4, r7))), D(1) / D(120)),
    pscale(pmul(r1_5, pmul(r3, pmul(r5, r6))), D(1) / D(120)),
    pscale(pmul(r1_5, pmul(r4_2, r6)), D(1) / D(240)),
    pscale(pmul(r1_5, pmul(r4, r5_2)), D(1) / D(240)),
    pscale(pmul(r1_4, pmul(r2_3, r9)), D(1) / D(144)),
    pscale(pmul(r1_4, pmul(r2_2, pmul(r3, r8))), D(1) / D(48)),
    pscale(pmul(r1_4, pmul(r2_2, pmul(r4, r7))), D(1) / D(48)),
    pscale(pmul(r1_4, pmul(r2_2, pmul(r5, r6))), D(1) / D(48)),
    pscale(pmul(r1_4, pmul(r2, pmul(r3_2, r7))), D(1) / D(48)),
    pscale(pmul(r1_4, pmul(r2, pmul(r3, pmul(r4, r6)))), D(1) / D(24)),
    pscale(pmul(r1_4, pmul(r2, pmul(r3, r5_2))), D(1) / D(48)),
    pscale(pmul(r1_4, pmul(r2, pmul(r4_2, r5))), D(1) / D(48)),
    pscale(pmul(r1_4, pmul(r3_3, r6)), D(1) / D(144)),
    pscale(pmul(r1_4, pmul(r3_2, pmul(r4, r5))), D(1) / D(48)),
    pscale(pmul(r1_4, pmul(r3, r4_3)), D(1) / D(144)),
    pscale(pmul(r1_3, pmul(r2_4, r8)), D(1) / D(144)),
    pscale(pmul(r1_3, pmul(r2_3, pmul(r3, r7))), D(1) / D(36)),
    pscale(pmul(r1_3, pmul(r2_3, pmul(r4, r6))), D(1) / D(36)),
    pscale(pmul(r1_3, pmul(r2_3, r5_2)), D(1) / D(72)),
    pscale(pmul(r1_3, pmul(r2_2, pmul(r3_2, r6))), D(1) / D(24)),
    pscale(pmul(r1_3, pmul(r2_2, pmul(r3, pmul(r4, r5)))), D(1) / D(12)),
    pscale(pmul(r1_3, pmul(r2_2, r4_3)), D(1) / D(72)),
    pscale(pmul(r1_3, pmul(r2, pmul(r3_3, r5))), D(1) / D(36)),
    pscale(pmul(r1_3, pmul(r2, pmul(r3_2, r4_2))), D(1) / D(24)),
    pscale(pmul(r1_3, pmul(r3_4, r4)), D(1) / D(144)),
    pscale(pmul(r1_2, pmul(r2_5, r7)), D(1) / D(240)),
    pscale(pmul(r1_2, pmul(r2_4, pmul(r3, r6))), D(1) / D(48)),
    pscale(pmul(r1_2, pmul(r2_4, pmul(r4, r5))), D(1) / D(48)),
    pscale(pmul(r1_2, pmul(r2_3, pmul(r3_2, r5))), D(1) / D(24)),
    pscale(pmul(r1_2, pmul(r2_3, pmul(r3, r4_2))), D(1) / D(24)),
    pscale(pmul(r1_2, pmul(r2_2, pmul(r3_3, r4))), D(1) / D(24)),
    pscale(pmul(r1_2, pmul(r2, r3_5)), D(1) / D(240)),
    pscale(pmul(r1, pmul(r2_6, r6)), D(1) / D(720)),
    pscale(pmul(r1, pmul(r2_5, pmul(r3, r5))), D(1) / D(120)),
    pscale(pmul(r1, pmul(r2_5, r4_2)), D(1) / D(240)),
    pscale(pmul(r1, pmul(r2_4, pmul(r3_2, r4))), D(1) / D(48)),
    pscale(pmul(r1, pmul(r2_3, r3_4)), D(1) / D(144)),
    pscale(pmul(r2_7, r5), D(1) / D(5040)),
    pscale(pmul(r2_6, pmul(r3, r4)), D(1) / D(720)),
    pscale(pmul(r2_5, r3_3), D(1) / D(720)),
    pscale(pmul(r1_9, r10), D(-1) / D(362880)),
    pscale(pmul(r1_8, pmul(r2, r9)), D(-1) / D(40320)),
    pscale(pmul(r1_8, pmul(r3, r8)), D(-1) / D(40320)),
    pscale(pmul(r1_8, pmul(r4, r7)), D(-1) / D(40320)),
    pscale(pmul(r1_8, pmul(r5, r6)), D(-1) / D(40320)),
    pscale(pmul(r1_7, pmul(r2_2, r8)), D(-1) / D(10080)),
    pscale(pmul(r1_7, pmul(r2, pmul(r3, r7))), D(-1) / D(5040)),
    pscale(pmul(r1_7, pmul(r2, pmul(r4, r6))), D(-1) / D(5040)),
    pscale(pmul(r1_7, pmul(r2, r5_2)), D(-1) / D(10080)),
    pscale(pmul(r1_7, pmul(r3_2, r6)), D(-1) / D(10080)),
    pscale(pmul(r1_7, pmul(r3, pmul(r4, r5))), D(-1) / D(5040)),
    pscale(pmul(r1_7, r4_3), D(-1) / D(30240)),
    pscale(pmul(r1_6, pmul(r2_3, r7)), D(-1) / D(4320)),
    pscale(pmul(r1_6, pmul(r2_2, pmul(r3, r6))), D(-1) / D(1440)),
    pscale(pmul(r1_6, pmul(r2_2, pmul(r4, r5))), D(-1) / D(1440)),
    pscale(pmul(r1_6, pmul(r2, pmul(r3_2, r5))), D(-1) / D(1440)),
    pscale(pmul(r1_6, pmul(r2, pmul(r3, r4_2))), D(-1) / D(1440)),
    pscale(pmul(r1_6, pmul(r3_3, r4)), D(-1) / D(4320)),
    pscale(pmul(r1_5, pmul(r2_4, r6)), D(-1) / D(2880)),
    pscale(pmul(r1_5, pmul(r2_3, pmul(r3, r5))), D(-1) / D(720)),
    pscale(pmul(r1_5, pmul(r2_3, r4_2)), D(-1) / D(1440)),
    pscale(pmul(r1_5, pmul(r2_2, pmul(r3_2, r4))), D(-1) / D(480)),
    pscale(pmul(r1_5, pmul(r2, r3_4)), D(-1) / D(2880)),
    pscale(pmul(r1_4, pmul(r2_5, r5)), D(-1) / D(2880)),
    pscale(pmul(r1_4, pmul(r2_4, pmul(r3, r4))), D(-1) / D(576)),
    pscale(pmul(r1_4, pmul(r2_3, r3_3)), D(-1) / D(864)),
    pscale(pmul(r1_3, pmul(r2_6, r4)), D(-1) / D(4320)),
    pscale(pmul(r1_3, pmul(r2_5, r3_2)), D(-1) / D(1440)),
    pscale(pmul(r1_2, pmul(r2_7, r3)), D(-1) / D(10080)),
    pscale(pmul(r1, r2_9), D(-1) / D(362880)),
    pscale(pmul(r1_11, r8), D(1) / D(39916800)),
    pscale(pmul(r1_10, pmul(r2, r7)), D(1) / D(3628800)),
    pscale(pmul(r1_10, pmul(r3, r6)), D(1) / D(3628800)),
    pscale(pmul(r1_10, pmul(r4, r5)), D(1) / D(3628800)),
    pscale(pmul(r1_9, pmul(r2_2, r6)), D(1) / D(725760)),
    pscale(pmul(r1_9, pmul(r2, pmul(r3, r5))), D(1) / D(362880)),
    pscale(pmul(r1_9, pmul(r2, r4_2)), D(1) / D(725760)),
    pscale(pmul(r1_9, pmul(r3_2, r4)), D(1) / D(725760)),
    pscale(pmul(r1_8, pmul(r2_3, r5)), D(1) / D(241920)),
    pscale(pmul(r1_8, pmul(r2_2, pmul(r3, r4))), D(1) / D(80640)),
    pscale(pmul(r1_8, pmul(r2, r3_3)), D(1) / D(241920)),
    pscale(pmul(r1_7, pmul(r2_4, r4)), D(1) / D(120960)),
    pscale(pmul(r1_7, pmul(r2_3, r3_2)), D(1) / D(60480)),
    pscale(pmul(r1_6, pmul(r2_5, r3)), D(1) / D(86400)),
    pscale(pmul(r1_5, r2_7), D(1) / D(604800)),
    pscale(pmul(r1_13, r6), D(-1) / D(6227020800)),
    pscale(pmul(r1_12, pmul(r2, r5)), D(-1) / D(479001600)),
    pscale(pmul(r1_12, pmul(r3, r4)), D(-1) / D(479001600)),
    pscale(pmul(r1_11, pmul(r2_2, r4)), D(-1) / D(79833600)),
    pscale(pmul(r1_11, pmul(r2, r3_2)), D(-1) / D(79833600)),
    pscale(pmul(r1_10, pmul(r2_3, r3)), D(-1) / D(21772800)),
    pscale(pmul(r1_9, r2_5), D(-1) / D(43545600)),
    pscale(pmul(r1_15, r4), D(1) / D(1307674368000)),
    pscale(pmul(r1_14, pmul(r2, r3)), D(1) / D(87178291200)),
    pscale(pmul(r1_13, r2_3), D(1) / D(37362124800)),
    pscale(pmul(r1_17, r2), D(-1) / D(355687428096000)),
    pscale(pmul(r1_2, r17), D(-1) / D(2)),
    pscale(pmul(r1, pmul(r2, r16)), D(-1)),
    pscale(pmul(r1, pmul(r3, r15)), D(-1)),
    pscale(pmul(r1, pmul(r4, r14)), D(-1)),
    pscale(pmul(r1, pmul(r5, r13)), D(-1)),
    pscale(pmul(r1, pmul(r6, r12)), D(-1)),
    pscale(pmul(r1, pmul(r7, r11)), D(-1)),
    pscale(pmul(r1, pmul(r8, r10)), D(-1)),
    pscale(pmul(r1, r9_2), D(-1) / D(2)),
    pscale(pmul(r2_2, r15), D(-1) / D(2)),
    pscale(pmul(r2, pmul(r3, r14)), D(-1)),
    pscale(pmul(r2, pmul(r4, r13)), D(-1)),
    pscale(pmul(r2, pmul(r5, r12)), D(-1)),
    pscale(pmul(r2, pmul(r6, r11)), D(-1)),
    pscale(pmul(r2, pmul(r7, r10)), D(-1)),
    pscale(pmul(r2, pmul(r8, r9)), D(-1)),
    pscale(pmul(r3_2, r13), D(-1) / D(2)),
    pscale(pmul(r3, pmul(r4, r12)), D(-1)),
    pscale(pmul(r3, pmul(r5, r11)), D(-1)),
    pscale(pmul(r3, pmul(r6, r10)), D(-1)),
    pscale(pmul(r3, pmul(r7, r9)), D(-1)),
    pscale(pmul(r3, r8_2), D(-1) / D(2)),
    pscale(pmul(r4_2, r11), D(-1) / D(2)),
    pscale(pmul(r4, pmul(r5, r10)), D(-1)),
    pscale(pmul(r4, pmul(r6, r9)), D(-1)),
    pscale(pmul(r4, pmul(r7, r8)), D(-1)),
    pscale(pmul(r5_2, r9), D(-1) / D(2)),
    pscale(pmul(r5, pmul(r6, r8)), D(-1)),
    pscale(pmul(r5, r7_2), D(-1) / D(2)),
    pscale(pmul(r6_2, r7), D(-1) / D(2)),
    pscale(pmul(r1_4, r15), D(1) / D(24)),
    pscale(pmul(r1_3, pmul(r2, r14)), D(1) / D(6)),
    pscale(pmul(r1_3, pmul(r3, r13)), D(1) / D(6)),
    pscale(pmul(r1_3, pmul(r4, r12)), D(1) / D(6)),
    pscale(pmul(r1_3, pmul(r5, r11)), D(1) / D(6)),
    pscale(pmul(r1_3, pmul(r6, r10)), D(1) / D(6)),
    pscale(pmul(r1_3, pmul(r7, r9)), D(1) / D(6)),
    pscale(pmul(r1_3, r8_2), D(1) / D(12)),
    pscale(pmul(r1_2, pmul(r2_2, r13)), D(1) / D(4)),
    pscale(pmul(r1_2, pmul(r2, pmul(r3, r12))), D(1) / D(2)),
    pscale(pmul(r1_2, pmul(r2, pmul(r4, r11))), D(1) / D(2)),
    pscale(pmul(r1_2, pmul(r2, pmul(r5, r10))), D(1) / D(2)),
    pscale(pmul(r1_2, pmul(r2, pmul(r6, r9))), D(1) / D(2)),
    pscale(pmul(r1_2, pmul(r2, pmul(r7, r8))), D(1) / D(2)),
    pscale(pmul(r1_2, pmul(r3_2, r11)), D(1) / D(4)),
    pscale(pmul(r1_2, pmul(r3, pmul(r4, r10))), D(1) / D(2)),
    pscale(pmul(r1_2, pmul(r3, pmul(r5, r9))), D(1) / D(2)),
    pscale(pmul(r1_2, pmul(r3, pmul(r6, r8))), D(1) / D(2)),
    pscale(pmul(r1_2, pmul(r3, r7_2)), D(1) / D(4)),
    pscale(pmul(r1_2, pmul(r4_2, r9)), D(1) / D(4)),
    pscale(pmul(r1_2, pmul(r4, pmul(r5, r8))), D(1) / D(2)),
    pscale(pmul(r1_2, pmul(r4, pmul(r6, r7))), D(1) / D(2)),
    pscale(pmul(r1_2, pmul(r5_2, r7)), D(1) / D(4)),
    pscale(pmul(r1_2, pmul(r5, r6_2)), D(1) / D(4)),
    pscale(pmul(r1, pmul(r2_3, r12)), D(1) / D(6)),
    pscale(pmul(r1, pmul(r2_2, pmul(r3, r11))), D(1) / D(2)),
    pscale(pmul(r1, pmul(r2_2, pmul(r4, r10))), D(1) / D(2)),
    pscale(pmul(r1, pmul(r2_2, pmul(r5, r9))), D(1) / D(2)),
    pscale(pmul(r1, pmul(r2_2, pmul(r6, r8))), D(1) / D(2)),
    pscale(pmul(r1, pmul(r2_2, r7_2)), D(1) / D(4)),
    pscale(pmul(r1, pmul(r2, pmul(r3_2, r10))), D(1) / D(2)),
    pscale(pmul(r1, pmul(r2, pmul(r3, pmul(r4, r9)))), D(1)),
    pscale(pmul(r1, pmul(r2, pmul(r3, pmul(r5, r8)))), D(1)),
    pscale(pmul(r1, pmul(r2, pmul(r3, pmul(r6, r7)))), D(1)),
    pscale(pmul(r1, pmul(r2, pmul(r4_2, r8))), D(1) / D(2)),
    pscale(pmul(r1, pmul(r2, pmul(r4, pmul(r5, r7)))), D(1)),
    pscale(pmul(r1, pmul(r2, pmul(r4, r6_2))), D(1) / D(2)),
    pscale(pmul(r1, pmul(r2, pmul(r5_2, r6))), D(1) / D(2)),
    pscale(pmul(r1, pmul(r3_3, r9)), D(1) / D(6)),
    pscale(pmul(r1, pmul(r3_2, pmul(r4, r8))), D(1) / D(2)),
    pscale(pmul(r1, pmul(r3_2, pmul(r5, r7))), D(1) / D(2)),
    pscale(pmul(r1, pmul(r3_2, r6_2)), D(1) / D(4)),
    pscale(pmul(r1, pmul(r3, pmul(r4_2, r7))), D(1) / D(2)),
    pscale(pmul(r1, pmul(r3, pmul(r4, pmul(r5, r6)))), D(1)),
    pscale(pmul(r1, pmul(r3, r5_3)), D(1) / D(6)),
    pscale(pmul(r1, pmul(r4_3, r6)), D(1) / D(6)),
    pscale(pmul(r1, pmul(r4_2, r5_2)), D(1) / D(4)),
    pscale(pmul(r2_4, r11), D(1) / D(24)),
    pscale(pmul(r2_3, pmul(r3, r10)), D(1) / D(6)),
    pscale(pmul(r2_3, pmul(r4, r9)), D(1) / D(6)),
    pscale(pmul(r2_3, pmul(r5, r8)), D(1) / D(6)),
    pscale(pmul(r2_3, pmul(r6, r7)), D(1) / D(6)),
    pscale(pmul(r2_2, pmul(r3_2, r9)), D(1) / D(4)),
    pscale(pmul(r2_2, pmul(r3, pmul(r4, r8))), D(1) / D(2)),
    pscale(pmul(r2_2, pmul(r3, pmul(r5, r7))), D(1) / D(2)),
    pscale(pmul(r2_2, pmul(r3, r6_2)), D(1) / D(4)),
    pscale(pmul(r2_2, pmul(r4_2, r7)), D(1) / D(4)),
    pscale(pmul(r2_2, pmul(r4, pmul(r5, r6))), D(1) / D(2)),
    pscale(pmul(r2_2, r5_3), D(1) / D(12)),
    pscale(pmul(r2, pmul(r3_3, r8)), D(1) / D(6)),
    pscale(pmul(r2, pmul(r3_2, pmul(r4, r7))), D(1) / D(2)),
    pscale(pmul(r2, pmul(r3_2, pmul(r5, r6))), D(1) / D(2)),
    pscale(pmul(r2, pmul(r3, pmul(r4_2, r6))), D(1) / D(2)),
    pscale(pmul(r2, pmul(r3, pmul(r4, r5_2))), D(1) / D(2)),
    pscale(pmul(r2, pmul(r4_3, r5)), D(1) / D(6)),
    pscale(pmul(r3_4, r7), D(1) / D(24)),
    pscale(pmul(r3_3, pmul(r4, r6)), D(1) / D(6)),
    pscale(pmul(r3_3, r5_2), D(1) / D(12)),
    pscale(pmul(r3_2, pmul(r4_2, r5)), D(1) / D(4)),
    pscale(pmul(r3, r4_4), D(1) / D(24)),
    pscale(pmul(r1_6, r13), D(-1) / D(720)),
    pscale(pmul(r1_5, pmul(r2, r12)), D(-1) / D(120)),
    pscale(pmul(r1_5, pmul(r3, r11)), D(-1) / D(120)),
    pscale(pmul(r1_5, pmul(r4, r10)), D(-1) / D(120)),
    pscale(pmul(r1_5, pmul(r5, r9)), D(-1) / D(120)),
    pscale(pmul(r1_5, pmul(r6, r8)), D(-1) / D(120)),
    pscale(pmul(r1_5, r7_2), D(-1) / D(240)),
    pscale(pmul(r1_4, pmul(r2_2, r11)), D(-1) / D(48)),
    pscale(pmul(r1_4, pmul(r2, pmul(r3, r10))), D(-1) / D(24)),
    pscale(pmul(r1_4, pmul(r2, pmul(r4, r9))), D(-1) / D(24)),
    pscale(pmul(r1_4, pmul(r2, pmul(r5, r8))), D(-1) / D(24)),
    pscale(pmul(r1_4, pmul(r2, pmul(r6, r7))), D(-1) / D(24)),
    pscale(pmul(r1_4, pmul(r3_2, r9)), D(-1) / D(48)),
    pscale(pmul(r1_4, pmul(r3, pmul(r4, r8))), D(-1) / D(24)),
    pscale(pmul(r1_4, pmul(r3, pmul(r5, r7))), D(-1) / D(24)),
    pscale(pmul(r1_4, pmul(r3, r6_2)), D(-1) / D(48)),
    pscale(pmul(r1_4, pmul(r4_2, r7)), D(-1) / D(48)),
    pscale(pmul(r1_4, pmul(r4, pmul(r5, r6))), D(-1) / D(24)),
    pscale(pmul(r1_4, r5_3), D(-1) / D(144)),
    pscale(pmul(r1_3, pmul(r2_3, r10)), D(-1) / D(36)),
    pscale(pmul(r1_3, pmul(r2_2, pmul(r3, r9))), D(-1) / D(12)),
    pscale(pmul(r1_3, pmul(r2_2, pmul(r4, r8))), D(-1) / D(12)),
    pscale(pmul(r1_3, pmul(r2_2, pmul(r5, r7))), D(-1) / D(12)),
    pscale(pmul(r1_3, pmul(r2_2, r6_2)), D(-1) / D(24)),
    pscale(pmul(r1_3, pmul(r2, pmul(r3_2, r8))), D(-1) / D(12)),
    pscale(pmul(r1_3, pmul(r2, pmul(r3, pmul(r4, r7)))), D(-1) / D(6)),
    pscale(pmul(r1_3, pmul(r2, pmul(r3, pmul(r5, r6)))), D(-1) / D(6)),
    pscale(pmul(r1_3, pmul(r2, pmul(r4_2, r6))), D(-1) / D(12)),
    pscale(pmul(r1_3, pmul(r2, pmul(r4, r5_2))), D(-1) / D(12)),
    pscale(pmul(r1_3, pmul(r3_3, r7)), D(-1) / D(36)),
    pscale(pmul(r1_3, pmul(r3_2, pmul(r4, r6))), D(-1) / D(12)),
    pscale(pmul(r1_3, pmul(r3_2, r5_2)), D(-1) / D(24)),
    pscale(pmul(r1_3, pmul(r3, pmul(r4_2, r5))), D(-1) / D(12)),
    pscale(pmul(r1_3, r4_4), D(-1) / D(144)),
    pscale(pmul(r1_2, pmul(r2_4, r9)), D(-1) / D(48)),
    pscale(pmul(r1_2, pmul(r2_3, pmul(r3, r8))), D(-1) / D(12)),
    pscale(pmul(r1_2, pmul(r2_3, pmul(r4, r7))), D(-1) / D(12)),
    pscale(pmul(r1_2, pmul(r2_3, pmul(r5, r6))), D(-1) / D(12)),
    pscale(pmul(r1_2, pmul(r2_2, pmul(r3_2, r7))), D(-1) / D(8)),
    pscale(pmul(r1_2, pmul(r2_2, pmul(r3, pmul(r4, r6)))), D(-1) / D(4)),
    pscale(pmul(r1_2, pmul(r2_2, pmul(r3, r5_2))), D(-1) / D(8)),
    pscale(pmul(r1_2, pmul(r2_2, pmul(r4_2, r5))), D(-1) / D(8)),
    pscale(pmul(r1_2, pmul(r2, pmul(r3_3, r6))), D(-1) / D(12)),
    pscale(pmul(r1_2, pmul(r2, pmul(r3_2, pmul(r4, r5)))), D(-1) / D(4)),
    pscale(pmul(r1_2, pmul(r2, pmul(r3, r4_3))), D(-1) / D(12)),
    pscale(pmul(r1_2, pmul(r3_4, r5)), D(-1) / D(48)),
    pscale(pmul(r1_2, pmul(r3_3, r4_2)), D(-1) / D(24)),
    pscale(pmul(r1, pmul(r2_5, r8)), D(-1) / D(120)),
    pscale(pmul(r1, pmul(r2_4, pmul(r3, r7))), D(-1) / D(24)),
    pscale(pmul(r1, pmul(r2_4, pmul(r4, r6))), D(-1) / D(24)),
    pscale(pmul(r1, pmul(r2_4, r5_2)), D(-1) / D(48)),
    pscale(pmul(r1, pmul(r2_3, pmul(r3_2, r6))), D(-1) / D(12)),
    pscale(pmul(r1, pmul(r2_3, pmul(r3, pmul(r4, r5)))), D(-1) / D(6)),
    pscale(pmul(r1, pmul(r2_3, r4_3)), D(-1) / D(36)),
    pscale(pmul(r1, pmul(r2_2, pmul(r3_3, r5))), D(-1) / D(12)),
    pscale(pmul(r1, pmul(r2_2, pmul(r3_2, r4_2))), D(-1) / D(8)),
    pscale(pmul(r1, pmul(r2, pmul(r3_4, r4))), D(-1) / D(24)),
    pscale(pmul(r1, r3_6), D(-1) / D(720)),
    pscale(pmul(r2_6, r7), D(-1) / D(720)),
    pscale(pmul(r2_5, pmul(r3, r6)), D(-1) / D(120)),
    pscale(pmul(r2_5, pmul(r4, r5)), D(-1) / D(120)),
    pscale(pmul(r2_4, pmul(r3_2, r5)), D(-1) / D(48)),
    pscale(pmul(r2_4, pmul(r3, r4_2)), D(-1) / D(48)),
    pscale(pmul(r2_3, pmul(r3_3, r4)), D(-1) / D(36)),
    pscale(pmul(r2_2, r3_5), D(-1) / D(240)),
    pscale(pmul(r1_8, r11), D(1) / D(40320)),
    pscale(pmul(r1_7, pmul(r2, r10)), D(1) / D(5040)),
    pscale(pmul(r1_7, pmul(r3, r9)), D(1) / D(5040)),
    pscale(pmul(r1_7, pmul(r4, r8)), D(1) / D(5040)),
    pscale(pmul(r1_7, pmul(r5, r7)), D(1) / D(5040)),
    pscale(pmul(r1_7, r6_2), D(1) / D(10080)),
    pscale(pmul(r1_6, pmul(r2_2, r9)), D(1) / D(1440)),
    pscale(pmul(r1_6, pmul(r2, pmul(r3, r8))), D(1) / D(720)),
    pscale(pmul(r1_6, pmul(r2, pmul(r4, r7))), D(1) / D(720)),
    pscale(pmul(r1_6, pmul(r2, pmul(r5, r6))), D(1) / D(720)),
    pscale(pmul(r1_6, pmul(r3_2, r7)), D(1) / D(1440)),
    pscale(pmul(r1_6, pmul(r3, pmul(r4, r6))), D(1) / D(720)),
    pscale(pmul(r1_6, pmul(r3, r5_2)), D(1) / D(1440)),
    pscale(pmul(r1_6, pmul(r4_2, r5)), D(1) / D(1440)),
    pscale(pmul(r1_5, pmul(r2_3, r8)), D(1) / D(720)),
    pscale(pmul(r1_5, pmul(r2_2, pmul(r3, r7))), D(1) / D(240)),
    pscale(pmul(r1_5, pmul(r2_2, pmul(r4, r6))), D(1) / D(240)),
    pscale(pmul(r1_5, pmul(r2_2, r5_2)), D(1) / D(480)),
    pscale(pmul(r1_5, pmul(r2, pmul(r3_2, r6))), D(1) / D(240)),
    pscale(pmul(r1_5, pmul(r2, pmul(r3, pmul(r4, r5)))), D(1) / D(120)),
    pscale(pmul(r1_5, pmul(r2, r4_3)), D(1) / D(720)),
    pscale(pmul(r1_5, pmul(r3_3, r5)), D(1) / D(720)),
    pscale(pmul(r1_5, pmul(r3_2, r4_2)), D(1) / D(480)),
    pscale(pmul(r1_4, pmul(r2_4, r7)), D(1) / D(576)),
    pscale(pmul(r1_4, pmul(r2_3, pmul(r3, r6))), D(1) / D(144)),
    pscale(pmul(r1_4, pmul(r2_3, pmul(r4, r5))), D(1) / D(144)),
    pscale(pmul(r1_4, pmul(r2_2, pmul(r3_2, r5))), D(1) / D(96)),
    pscale(pmul(r1_4, pmul(r2_2, pmul(r3, r4_2))), D(1) / D(96)),
    pscale(pmul(r1_4, pmul(r2, pmul(r3_3, r4))), D(1) / D(144)),
    pscale(pmul(r1_4, r3_5), D(1) / D(2880)),
    pscale(pmul(r1_3, pmul(r2_5, r6)), D(1) / D(720)),
    pscale(pmul(r1_3, pmul(r2_4, pmul(r3, r5))), D(1) / D(144)),
    pscale(pmul(r1_3, pmul(r2_4, r4_2)), D(1) / D(288)),
    pscale(pmul(r1_3, pmul(r2_3, pmul(r3_2, r4))), D(1) / D(72)),
    pscale(pmul(r1_3, pmul(r2_2, r3_4)), D(1) / D(288)),
    pscale(pmul(r1_2, pmul(r2_6, r5)), D(1) / D(1440)),
    pscale(pmul(r1_2, pmul(r2_5, pmul(r3, r4))), D(1) / D(240)),
    pscale(pmul(r1_2, pmul(r2_4, r3_3)), D(1) / D(288)),
    pscale(pmul(r1, pmul(r2_7, r4)), D(1) / D(5040)),
    pscale(pmul(r1, pmul(r2_6, r3_2)), D(1) / D(1440)),
    pscale(pmul(r2_8, r3), D(1) / D(40320)),
    pscale(pmul(r1_10, r9), D(-1) / D(3628800)),
    pscale(pmul(r1_9, pmul(r2, r8)), D(-1) / D(362880)),
    pscale(pmul(r1_9, pmul(r3, r7)), D(-1) / D(362880)),
    pscale(pmul(r1_9, pmul(r4, r6)), D(-1) / D(362880)),
    pscale(pmul(r1_9, r5_2), D(-1) / D(725760)),
    pscale(pmul(r1_8, pmul(r2_2, r7)), D(-1) / D(80640)),
    pscale(pmul(r1_8, pmul(r2, pmul(r3, r6))), D(-1) / D(40320)),
    pscale(pmul(r1_8, pmul(r2, pmul(r4, r5))), D(-1) / D(40320)),
    pscale(pmul(r1_8, pmul(r3_2, r5)), D(-1) / D(80640)),
    pscale(pmul(r1_8, pmul(r3, r4_2)), D(-1) / D(80640)),
    pscale(pmul(r1_7, pmul(r2_3, r6)), D(-1) / D(30240)),
    pscale(pmul(r1_7, pmul(r2_2, pmul(r3, r5))), D(-1) / D(10080)),
    pscale(pmul(r1_7, pmul(r2_2, r4_2)), D(-1) / D(20160)),
    pscale(pmul(r1_7, pmul(r2, pmul(r3_2, r4))), D(-1) / D(10080)),
    pscale(pmul(r1_7, r3_4), D(-1) / D(120960)),
    pscale(pmul(r1_6, pmul(r2_4, r5)), D(-1) / D(17280)),
    pscale(pmul(r1_6, pmul(r2_3, pmul(r3, r4))), D(-1) / D(4320)),
    pscale(pmul(r1_6, pmul(r2_2, r3_3)), D(-1) / D(8640)),
    pscale(pmul(r1_5, pmul(r2_5, r4)), D(-1) / D(14400)),
    pscale(pmul(r1_5, pmul(r2_4, r3_2)), D(-1) / D(5760)),
    pscale(pmul(r1_4, pmul(r2_6, r3)), D(-1) / D(17280)),
    pscale(pmul(r1_3, r2_8), D(-1) / D(241920)),
    pscale(pmul(r1_12, r7), D(1) / D(479001600)),
    pscale(pmul(r1_11, pmul(r2, r6)), D(1) / D(39916800)),
    pscale(pmul(r1_11, pmul(r3, r5)), D(1) / D(39916800)),
    pscale(pmul(r1_11, r4_2), D(1) / D(79833600)),
    pscale(pmul(r1_10, pmul(r2_2, r5)), D(1) / D(7257600)),
    pscale(pmul(r1_10, pmul(r2, pmul(r3, r4))), D(1) / D(3628800)),
    pscale(pmul(r1_10, r3_3), D(1) / D(21772800)),
    pscale(pmul(r1_9, pmul(r2_3, r4)), D(1) / D(2177280)),
    pscale(pmul(r1_9, pmul(r2_2, r3_2)), D(1) / D(1451520)),
    pscale(pmul(r1_8, pmul(r2_4, r3)), D(1) / D(967680)),
    pscale(pmul(r1_7, r2_6), D(1) / D(3628800)),
    pscale(pmul(r1_14, r5), D(-1) / D(87178291200)),
    pscale(pmul(r1_13, pmul(r2, r4)), D(-1) / D(6227020800)),
    pscale(pmul(r1_13, r3_2), D(-1) / D(12454041600)),
    pscale(pmul(r1_12, pmul(r2_2, r3)), D(-1) / D(958003200)),
    pscale(pmul(r1_11, r2_4), D(-1) / D(958003200)),
    pscale(pmul(r1_16, r3), D(1) / D(20922789888000)),
    pscale(pmul(r1_15, r2_2), D(1) / D(2615348736000)),
    pscale(r1_19, D(-1) / D(121645100408832000)),
)
E_poly = padd(pscale(cos19, SQ2 * half),
              pscale(padd(pmul(const(sinA), b19), pmul(a1, b18),
                          pmul(a2, b17), pmul(a3, b16), pmul(a4, b15),
                          pmul(a5, b14), pmul(a6, b13), pmul(a7, b12),
                          pmul(a8, b11), pmul(a9, b10), pmul(a10, b9),
                          pmul(a11, b8), pmul(a12, b7), pmul(a13, b6),
                          pmul(a14, b5), pmul(a15, b4),
                          pmul(a16, b3), pmul(a17, b2),
                          pmul(a18, b1),
                          pscale(a19, sinB)), 2))

B0 = -(10 * S + SQ2) / (8 * S)
C0 = D(3) / 4 - ALPHA * B0
G0 = peval(G_poly, B0)
H0 = peval(H_poly, B0)
K0 = peval(K_poly, B0)
L0 = peval(L_poly, B0)
M0 = peval(M_poly, B0)
Hb0 = peval(pderiv(H_poly), B0)          # dH/db at b0
Hbb0 = peval(pderiv(pderiv(H_poly)), B0) # d2H/db2 at b0
Kb0 = peval(pderiv(K_poly), B0)          # dK/db at b0
Kbb0 = peval(pderiv(pderiv(K_poly)), B0) # d2K/db2 at b0
Lb0 = peval(pderiv(L_poly), B0)          # dL/db at b0
Gp = -2 * TAU * S / ALPHA                # G'(c), constant
GAMMA = H0 / Gp
Hc0 = Hb0 * (D(-1) / ALPHA)              # H'(c0) = dH/db * db/dc
Hcc0 = Hbb0 / (ALPHA * ALPHA)            # H''(c0) = H_bb * (db/dc)^2
Kc0 = Kb0 * (D(-1) / ALPHA)              # K'(c0)
Kcc0 = Kbb0 / (ALPHA * ALPHA)            # K''(c0) = K_bb * (db/dc)^2
Lc0 = Lb0 * (D(-1) / ALPHA)              # L'(c0)
DELTA = (K0 - Hc0 * GAMMA) / Gp          # delta = (K(c0)-H'(c0)gamma)/G'(c0)
D2 = -DELTA                              # d2 (1/j^2 coeff in x*)
D1 = -GAMMA                              # d1
# e4 = -d3 = (H'd2 + H''d1^2/2 + K'd1 + L0)/G'
E4 = (Hc0 * D2 + Hcc0 * D1 * D1 * half + Kc0 * D1 + L0) / Gp
D3 = -E4
# e5 = -d4 = (H'd3 + H''d1d2 + K'd2 + K''d1^2/2 + L'd1 + M0)/G'
E5 = (Hc0 * D3 + Hcc0 * D1 * D2 + Kc0 * D2
       + Kcc0 * D1 * D1 * half + Lc0 * D1 + M0) / Gp
D4 = -E5
# e6 = -d5 (j^-6 coefficient comparison):
#   G'd5 + H'd4 + H''(d1d3+d2^2/2) + K'd3 + K''d1d2 + K3rd d1^3/6
#   + L'd2 + L''d1^2/2 + M'd1 + N0 = 0   (K3rd = third derivative of K)
N0 = peval(N_poly, B0)
Kbbb0 = peval(pderiv(pderiv(pderiv(K_poly))), B0)  # d3K/db3 at b0
Lbb0 = peval(pderiv(pderiv(L_poly)), B0)          # d2L/db2 at b0
Mb0 = peval(pderiv(M_poly), B0)                   # dM/db at b0
Kccc0 = -Kbbb0 / (ALPHA * ALPHA * ALPHA)          # K3rd(c0) = K_bbb * (db/dc)^3
Lcc0 = Lbb0 / (ALPHA * ALPHA)                     # L''(c0)
Mc0 = Mb0 * (D(-1) / ALPHA)                       # M'(c0)
E6 = (Hc0 * D4 + Hcc0 * (D1 * D3 + D2 * D2 * half)
       + Kc0 * D3 + Kcc0 * D1 * D2 + Kccc0 * D1 * D1 * D1 / 6
       + Lc0 * D2 + Lcc0 * D1 * D1 * half + Mc0 * D1 + N0) / Gp
D5 = -E6
# ---------- seventh order: e7 = -d6 (j^-7 coefficient comparison) ----------
#   G'd6 + H'd5 + H''(d1d4+d2d3) + K'd4 + K''(d1d3+d2^2/2) + K3rd d1^2 d2/2
#   + L'd3 + L''d1d2 + L3rd d1^3/6 + M'd2 + M''d1^2/2 + N'd1 + P0 = 0
P0 = peval(P_poly, B0)
Lbbb0 = peval(pderiv(pderiv(pderiv(L_poly))), B0)   # d3L/db3 at b0
Mbb0 = peval(pderiv(pderiv(M_poly)), B0)            # d2M/db2 at b0
Nb0 = peval(pderiv(N_poly), B0)                     # dN/db at b0
Lccc0 = -Lbbb0 / (ALPHA * ALPHA * ALPHA)            # L3rd(c0) = L_bbb*(db/dc)^3
Mcc0 = Mbb0 / (ALPHA * ALPHA)                      # M''(c0)
Nc0 = Nb0 * (D(-1) / ALPHA)                        # N'(c0)
E7 = (Hc0 * D5 + Hcc0 * (D1 * D4 + D2 * D3)
      + Kc0 * D4 + Kcc0 * (D1 * D3 + D2 * D2 * half)
      + Kccc0 * D1 * D1 * D2 * half
      + Lc0 * D3 + Lcc0 * D1 * D2 + Lccc0 * D1 * D1 * D1 / 6
      + Mc0 * D2 + Mcc0 * D1 * D1 * half
      + Nc0 * D1 + P0) / Gp
D6 = -E7
# ---------- eighth order: e8 = -d7 (j^-8 coefficient comparison) ----------
#   G'd7 + H'd6 + H''(d1d5+d2d4+d3^2/2) + K'd5 + K''(d1d4+d2d3)
#   + K3rd(d1^2d3+d1d2^2)/2 + L'd4 + L''(d1d3+d2^2/2) + L3rd d1^2d2/2
#   + L4th d1^4/24 + M'd3 + M''d1d2 + M3rd d1^3/6 + N'd2 + N''d1^2/2
#   + P'd1 + Q0 = 0
Q0 = peval(Q_poly, B0)
Lbbbb0 = peval(pderiv(pderiv(pderiv(pderiv(L_poly)))), B0)  # d4L/db4 at b0
Mbbb0 = peval(pderiv(pderiv(pderiv(M_poly))), B0)          # d3M/db3 at b0
Nbb0 = peval(pderiv(pderiv(N_poly)), B0)                   # d2N/db2 at b0
Pb0 = peval(pderiv(P_poly), B0)                            # dP/db at b0
Lcccc0 = Lbbbb0 / (ALPHA ** 4)                             # L4th(c0) = L_bbbb/alpha^4
Mccc0 = -Mbbb0 / (ALPHA * ALPHA * ALPHA)                   # M3rd(c0)
Ncc0 = Nbb0 / (ALPHA * ALPHA)                              # N''(c0)
Pc0 = Pb0 * (D(-1) / ALPHA)                                # P'(c0)
E8 = (Hc0 * D6 + Hcc0 * (D1 * D5 + D2 * D4 + D3 * D3 * half)
      + Kc0 * D5 + Kcc0 * (D1 * D4 + D2 * D3)
      + Kccc0 * (D1 * D1 * D3 + D1 * D2 * D2) * half
      + Lc0 * D4 + Lcc0 * (D1 * D3 + D2 * D2 * half)
      + Lccc0 * D1 * D1 * D2 * half
      + Lcccc0 * D1 * D1 * D1 * D1 / 24
      + Mc0 * D3 + Mcc0 * D1 * D2 + Mccc0 * D1 * D1 * D1 / 6
      + Nc0 * D2 + Ncc0 * D1 * D1 * half
      + Pc0 * D1 + Q0) / Gp
D7 = -E8
# ---------- ninth order: e9 = -d8 (j^-9 coefficient comparison) ----------
#   G'd8 + H'd7 + H''(d1d6+d2d5+d3d4) + K'd6 + K''(d1d5+d2d4+d3^2/2)
#   + K3rd(d1^2d4/2+d1d2d3+d2^3/6) + L'd5 + L''(d1d4+d2d3)
#   + L3rd(d1^2d3+d1d2^2)/2 + L4th d1^3d2/6 + M'd4 + M''(d1d3+d2^2/2)
#   + M3rd d1^2d2/2 + M4th d1^4/24 + N'd3 + N''d1d2 + N3rd d1^3/6
#   + P'd2 + P''d1^2/2 + Q'd1 + R0 = 0
#   (L^(5) term is absent: L is degree 4 in b, so L^(5) = 0 identically)
R0 = peval(R_poly, B0)
Mbbbb0 = peval(pderiv(pderiv(pderiv(pderiv(M_poly)))), B0)  # d4M/db4 at b0
Nbbb0 = peval(pderiv(pderiv(pderiv(N_poly))), B0)          # d3N/db3 at b0
Pbb0 = peval(pderiv(pderiv(P_poly)), B0)                   # d2P/db2 at b0
Qb0 = peval(pderiv(Q_poly), B0)                            # dQ/db at b0
Mcccc0 = Mbbbb0 / (ALPHA ** 4)                             # M4th(c0) = M_bbbb/alpha^4
Nccc0 = -Nbbb0 / (ALPHA * ALPHA * ALPHA)                   # N3rd(c0)
Pcc0 = Pbb0 / (ALPHA * ALPHA)                              # P''(c0)
Qc0 = Qb0 * (D(-1) / ALPHA)                                # Q'(c0)
E9 = (Hc0 * D7 + Hcc0 * (D1 * D6 + D2 * D5 + D3 * D4)
      + Kc0 * D6 + Kcc0 * (D1 * D5 + D2 * D4 + D3 * D3 * half)
      + Kccc0 * (D1 * D1 * D4 * half + D1 * D2 * D3
                 + D2 * D2 * D2 / 6)
      + Lc0 * D5 + Lcc0 * (D1 * D4 + D2 * D3)
      + Lccc0 * (D1 * D1 * D3 + D1 * D2 * D2) * half
      + Lcccc0 * D1 * D1 * D1 * D2 / 6
      + Mc0 * D4 + Mcc0 * (D1 * D3 + D2 * D2 * half)
      + Mccc0 * D1 * D1 * D2 * half
      + Mcccc0 * D1 * D1 * D1 * D1 / 24
      + Nc0 * D3 + Ncc0 * D1 * D2 + Nccc0 * D1 * D1 * D1 / 6
      + Pc0 * D2 + Pcc0 * D1 * D1 * half
      + Qc0 * D1 + R0) / Gp
D8 = -E9
# ---------- tenth order: e10 = -d9 (j^-10 coefficient comparison) ----------
#   G'd9 + H'd8 + H''(d1d7+d2d6+d3d5+d4^2/2)
#   + K'd7 + K''(d1d6+d2d5+d3d4) + K3rd(d1^2d5/2+d1d2d4+d1d3^2/2+d2^2d3/2)
#   + L'd6 + L''(d1d5+d2d4+d3^2/2) + L3rd(d1^2d4/2+d1d2d3+d2^3/6)
#   + L4th(d1^3d3/6+d1^2d2^2/4)
#   + M'd5 + M''(d1d4+d2d3) + M3rd(d1^2d3/2+d1d2^2/2) + M4th d1^3d2/6
#   + M5th d1^5/120
#   + N'd4 + N''(d1d3+d2^2/2) + N3rd d1^2d2/2 + N4th d1^4/24
#   + P'd3 + P'' d1d2 + P3rd d1^3/6
#   + Q'd2 + Q'' d1^2/2 + R'd1 + S0 = 0
#   (L^(5), L^(6) absent: L is degree 4 in b.  M^(5) alive for the
#   first time: M is degree 5 in b.)
S0 = peval(S_poly, B0)
Mbbbbb0 = peval(pderiv(pderiv(pderiv(pderiv(pderiv(M_poly))))), B0)  # d5M/db5
Nbbbb0 = peval(pderiv(pderiv(pderiv(pderiv(N_poly)))), B0)          # d4N/db4
Pbbb0 = peval(pderiv(pderiv(pderiv(P_poly))), B0)                   # d3P/db3
Qbb0 = peval(pderiv(pderiv(Q_poly)), B0)                             # d2Q/db2
Rb0 = peval(pderiv(R_poly), B0)                                      # dR/db
Mccccc0 = -Mbbbbb0 / (ALPHA ** 5)          # M5th(c0) = -M_bbbbb/alpha^5
Ncccc0 = Nbbbb0 / (ALPHA ** 4)             # N4th(c0)  = N_bbbb/alpha^4
Pccc0 = -Pbbb0 / (ALPHA * ALPHA * ALPHA)   # P3rd(c0)  = -P_bbb/alpha^3
Qcc0 = Qbb0 / (ALPHA * ALPHA)              # Q''(c0)   = Q_bb/alpha^2
Rc0 = Rb0 * (D(-1) / ALPHA)                 # R'(c0)    = -R_b/alpha
E10 = (Hc0 * D8
       + Hcc0 * (D1 * D7 + D2 * D6 + D3 * D5 + D4 * D4 * half)
       + Kc0 * D7 + Kcc0 * (D1 * D6 + D2 * D5 + D3 * D4)
       + Kccc0 * (D1 * D1 * D5 * half + D1 * D2 * D4
                  + D1 * D3 * D3 * half + D2 * D2 * D3 * half)
       + Lc0 * D6 + Lcc0 * (D1 * D5 + D2 * D4 + D3 * D3 * half)
       + Lccc0 * (D1 * D1 * D4 * half + D1 * D2 * D3
                  + D2 * D2 * D2 / 6)
       + Lcccc0 * (D1 * D1 * D1 * D3 / 6 + D1 * D1 * D2 * D2 / 4)
       + Mc0 * D5 + Mcc0 * (D1 * D4 + D2 * D3)
       + Mccc0 * (D1 * D1 * D3 * half + D1 * D2 * D2 * half)
       + Mcccc0 * D1 * D1 * D1 * D2 / 6
       + Mccccc0 * D1 ** 5 / 120
       + Nc0 * D4 + Ncc0 * (D1 * D3 + D2 * D2 * half)
       + Nccc0 * D1 * D1 * D2 * half + Ncccc0 * D1 ** 4 / 24
       + Pc0 * D3 + Pcc0 * D1 * D2 + Pccc0 * D1 * D1 * D1 / 6
       + Qc0 * D2 + Qcc0 * D1 * D1 * half
       + Rc0 * D1 + S0) / Gp
D9 = -E10
# ---------- eleventh order: e11 = -d10 (j^-11 coefficient comparison) ----------
#   G'd10
#   + H'd9 + H''(d1d8+d2d7+d3d6+d4d5)
#   + K'd8 + K''(d1d7+d2d6+d3d5+d4^2/2)
#   + K3rd(d1^2d6/2+d1d2d5+d1d3d4+d2^2d4/2+d2d3^2/2)
#   + L'd7 + L''(d1d6+d2d5+d3d4)
#   + L3rd(d1^2d5/2+d1d2d4+d1d3^2/2+d2^2d3/2)
#   + L4th(d1^3d4/6+d1^2d2d3/2+d1d2^3/6)
#   + M'd6 + M''(d1d5+d2d4+d3^2/2)
#   + M3rd(d1^2d4/2+d1d2d3+d2^3/6)
#   + M4th(d1^3d3/6+d1^2d2^2/4) + M5th d1^4d2/24
#   + N'd5 + N''(d1d4+d2d3) + N3rd(d1^2d3/2+d1d2^2/2)
#   + N4th d1^3d2/6 + N5th d1^5/120
#   + P'd4 + P''(d1d3+d2^2/2) + P3rd d1^2d2/2 + P4th d1^4/24
#   + Q'd3 + Q'' d1d2 + Q3rd d1^3/6
#   + R'd2 + R'' d1^2/2 + S'd1 + T0 = 0
#   (M^(6) absent: M is degree 5 in b.  N^(5) alive for the first time:
#    N is degree 6 in b, n - pos = 5 at pos = 6 allows r = 5.)
Nbbbbb0 = peval(pderiv(pderiv(pderiv(pderiv(pderiv(N_poly))))), B0)  # d5N/db5
Pbbbb0 = peval(pderiv(pderiv(pderiv(pderiv(P_poly)))), B0)          # d4P/db4
Qbbb0 = peval(pderiv(pderiv(pderiv(Q_poly))), B0)                   # d3Q/db3
Rbb0 = peval(pderiv(pderiv(R_poly)), B0)                             # d2R/db2
Sb0 = peval(pderiv(S_poly), B0)                                      # dS/db
T0 = peval(T_poly, B0)
Nccccc0 = -Nbbbbb0 / (ALPHA ** 5)         # N5th(c0) = -N_bbbbb/alpha^5
Pcccc0 = Pbbbb0 / (ALPHA ** 4)            # P4th(c0) = P_bbbb/alpha^4
Qccc0 = -Qbbb0 / (ALPHA * ALPHA * ALPHA)  # Q3rd(c0) = -Q_bbb/alpha^3
Rcc0 = Rbb0 / (ALPHA * ALPHA)             # R''(c0)  = R_bb/alpha^2
Sc0 = Sb0 * (D(-1) / ALPHA)                # S'(c0)   = -S_b/alpha
E11 = (Hc0 * D9
       + Hcc0 * (D1 * D8 + D2 * D7 + D3 * D6 + D4 * D5)
       + Kc0 * D8 + Kcc0 * (D1 * D7 + D2 * D6 + D3 * D5 + D4 * D4 * half)
       + Kccc0 * (D1 * D1 * D6 * half + D1 * D2 * D5
                  + D1 * D3 * D4 + D2 * D2 * D4 * half
                  + D2 * D3 * D3 * half)
       + Lc0 * D7 + Lcc0 * (D1 * D6 + D2 * D5 + D3 * D4)
       + Lccc0 * (D1 * D1 * D5 * half + D1 * D2 * D4
                  + D1 * D3 * D3 * half + D2 * D2 * D3 * half)
       + Lcccc0 * (D1 * D1 * D1 * D4 / 6 + D1 * D1 * D2 * D3 / 2
                   + D1 * D2 * D2 * D2 / 6)
       + Mc0 * D6 + Mcc0 * (D1 * D5 + D2 * D4 + D3 * D3 * half)
       + Mccc0 * (D1 * D1 * D4 * half + D1 * D2 * D3
                  + D2 * D2 * D2 / 6)
       + Mcccc0 * (D1 * D1 * D1 * D3 / 6 + D1 * D1 * D2 * D2 / 4)
       + Mccccc0 * D1 ** 4 * D2 / 24
       + Nc0 * D5 + Ncc0 * (D1 * D4 + D2 * D3)
       + Nccc0 * (D1 * D1 * D3 * half + D1 * D2 * D2 * half)
       + Ncccc0 * D1 * D1 * D1 * D2 / 6
       + Nccccc0 * D1 ** 5 / 120
       + Pc0 * D4 + Pcc0 * (D1 * D3 + D2 * D2 * half)
       + Pccc0 * D1 * D1 * D2 * half + Pcccc0 * D1 ** 4 / 24
       + Qc0 * D3 + Qcc0 * D1 * D2 + Qccc0 * D1 * D1 * D1 / 6
       + Rc0 * D2 + Rcc0 * D1 * D1 * half
       + Sc0 * D1 + T0) / Gp
D10 = -E11
# ---------- twelfth order: e12 = -d11 (j^-12 coefficient comparison) ----------
#   G'd11
#   + H'd10 + H''(d1d9+d2d8+d3d7+d4d6+d5^2/2)
#   + K'd9 + K''(d1d8+d2d7+d3d6+d4d5)
#   + K3rd(d1^2d7/2+d1d2d6+d1d3d5+d1d4^2/2+d2^2d5+d2d3d4+d3^3/6)
#   + L'd8 + L''(d1d7+d2d6+d3d5+d4^2/2)
#   + L3rd(d1^2d6/2+d1d2d5+d1d3d4+d2^2d4/2+d2d3^2/2)
#   + L4th(d1^3d5/6+d1^2d2d4/2+d1^2d3^2/4+d1d2^2d3/2+d2^4/24)
#   + M'd7 + M''(d1d6+d2d5+d3d4)
#   + M3rd(d1^2d5/2+d1d2d4+d1d3^2/2+d2^2d3/2)
#   + M4th(d1^3d4/6+d1^2d2d3/2+d1d2^3/6)
#   + M5th(d1^4d3/24+d1^3d2^2/12)
#   + N'd6 + N''(d1d5+d2d4+d3^2/2) + N3rd(d1^2d4/2+d1d2d3+d2^3/6)
#   + N4th(d1^3d3/6+d1^2d2^2/4) + N5th d1^4d2/24 + N6th d1^6/720
#   + P'd5 + P''(d1d4+d2d3) + P3rd(d1^2d3/2+d1d2^2/2)
#   + P4th d1^3d2/6 + P5th d1^5/120
#   + Q'd4 + Q''(d1d3+d2^2/2) + Q3rd d1^2d2/2 + Q4th d1^4/24
#   + R'd3 + R'' d1d2 + R3rd d1^3/6
#   + S'd2 + S'' d1^2/2 + T'd1 + U0 = 0
#   (N^(6) alive for the first time: N is degree 6 in b, n - pos = 6 at
#    pos = 6 allows r = 6.  P^(5) also first-alive: P degree 7.)
Tb0 = peval(pderiv(T_poly), B0)                                      # dT/db
Sbb0 = peval(pderiv(pderiv(S_poly)), B0)                             # d2S/db2
Rbbb0 = peval(pderiv(pderiv(pderiv(R_poly))), B0)                    # d3R/db3
Qbbbb0 = peval(pderiv(pderiv(pderiv(pderiv(Q_poly)))), B0)          # d4Q/db4
Pbbbbb0 = peval(pderiv(pderiv(pderiv(pderiv(pderiv(P_poly))))), B0)  # d5P/db5
Nbbbbbb0 = peval(pderiv(pderiv(pderiv(pderiv(pderiv(pderiv(N_poly)))))), B0)  # d6N/db6
U0 = peval(U_poly, B0)
Tc0 = Tb0 * (D(-1) / ALPHA)                # T'(c0)   = -T_b/alpha
Scc0 = Sbb0 / (ALPHA * ALPHA)              # S''(c0)  = S_bb/alpha^2
Rccc0 = -Rbbb0 / (ALPHA * ALPHA * ALPHA)   # R3rd(c0) = -R_bbb/alpha^3
Qcccc0 = Qbbbb0 / (ALPHA ** 4)            # Q4th(c0) = Q_bbbb/alpha^4
Pccccc0 = -Pbbbbb0 / (ALPHA ** 5)          # P5th(c0) = -P_bbbbb/alpha^5
Ncccccc0 = Nbbbbbb0 / (ALPHA ** 6)         # N6th(c0) = N_bbbbbb/alpha^6
E12 = (Hc0 * D10
       + Hcc0 * (D1 * D9 + D2 * D8 + D3 * D7 + D4 * D6 + D5 * D5 * half)
       + Kc0 * D9 + Kcc0 * (D1 * D8 + D2 * D7 + D3 * D6 + D4 * D5)
       + Kccc0 * (D1 * D1 * D7 * half + D1 * D2 * D6
                  + D1 * D3 * D5 + D1 * D4 * D4 * half
                  + D2 * D2 * D5 * half + D2 * D3 * D4 + D3 * D3 * D3 / 6)
       + Lc0 * D8 + Lcc0 * (D1 * D7 + D2 * D6 + D3 * D5 + D4 * D4 * half)
       + Lccc0 * (D1 * D1 * D6 * half + D1 * D2 * D5
                  + D1 * D3 * D4 + D2 * D2 * D4 * half
                  + D2 * D3 * D3 * half)
       + Lcccc0 * (D1 * D1 * D1 * D5 / 6 + D1 * D1 * D2 * D4 / 2
                   + D1 * D1 * D3 * D3 / 4 + D1 * D2 * D2 * D3 / 2
                   + D2 * D2 * D2 * D2 / 24)
       + Mc0 * D7 + Mcc0 * (D1 * D6 + D2 * D5 + D3 * D4)
       + Mccc0 * (D1 * D1 * D5 * half + D1 * D2 * D4
                  + D1 * D3 * D3 * half + D2 * D2 * D3 * half)
       + Mcccc0 * (D1 * D1 * D1 * D4 / 6 + D1 * D1 * D2 * D3 / 2
                   + D1 * D2 * D2 * D2 / 6)
       + Mccccc0 * (D1 ** 4 * D3 / 24 + D1 ** 3 * D2 * D2 / 12)
       + Nc0 * D6 + Ncc0 * (D1 * D5 + D2 * D4 + D3 * D3 * half)
       + Nccc0 * (D1 * D1 * D4 * half + D1 * D2 * D3
                  + D2 * D2 * D2 / 6)
       + Ncccc0 * (D1 * D1 * D1 * D3 / 6 + D1 * D1 * D2 * D2 / 4)
       + Nccccc0 * D1 ** 4 * D2 / 24
       + Ncccccc0 * D1 ** 6 / 720
       + Pc0 * D5 + Pcc0 * (D1 * D4 + D2 * D3)
       + Pccc0 * (D1 * D1 * D3 * half + D1 * D2 * D2 * half)
       + Pcccc0 * D1 * D1 * D1 * D2 / 6
       + Pccccc0 * D1 ** 5 / 120
       + Qc0 * D4 + Qcc0 * (D1 * D3 + D2 * D2 * half)
       + Qccc0 * D1 * D1 * D2 * half + Qcccc0 * D1 ** 4 / 24
       + Rc0 * D3 + Rcc0 * D1 * D2 + Rccc0 * D1 * D1 * D1 / 6
       + Sc0 * D2 + Scc0 * D1 * D1 * half
       + Tc0 * D1 + U0) / Gp
D11 = -E12
# ---------- thirteenth order: e13 = -d12 (j^-13 coefficient comparison) ----------
# Degree rule r <= min(pos, 13-pos) per letter position pos (letter degree
# = pos in b).  Survival table (d-multisets summing to 13-pos):
#   H(pos2): H'd11 + H''(pairs11)                                  [6 terms]
#   K(pos3): K'd10 + K''(pairs10) + K3rd(triples10)                [14]
#   L(pos4): L'd9 + L''(pairs9) + L3rd(triples9) + L4th(quads9)    [18]
#   M(pos5): M'd8 + M''..M5th(quints8)                             [18]
#   N(pos6): N'd7 + N''..N6th(sixts7=(1^5,2)) -- N7th = 0 IDENTICALLY [14]
#   P(pos7): P'd6 + .. + P6th d1^6/720 FIRST ALIVE                 [11]
#   Q(pos8): Q'd5 + .. + Q5th d1^5/120 FIRST ALIVE                 [7]
#   R(pos9): R'd4 + .. + R4th d1^4/24 FIRST ALIVE                  [5]
#   S(pos10): S'd3 + S''(1,2) + S3rd d1^3/6 FIRST ALIVE            [3]
#   T(pos11): T'd2 + T'' d1^2/2 FIRST ALIVE                        [2]
#   U(pos12): U'd1 FIRST ALIVE                                     [1]
#   V(pos13): V(c0)                                                [1]
#   (100 terms; G'd12 on the unknown side, d12 = -e13)
Ub0 = peval(pderiv(U_poly), B0)                                      # dU/db
Tbb0 = peval(pderiv(pderiv(T_poly)), B0)                             # d2T/db2
Sbbb0 = peval(pderiv(pderiv(pderiv(S_poly))), B0)                    # d3S/db3
Rbbbb0 = peval(pderiv(pderiv(pderiv(pderiv(R_poly)))), B0)          # d4R/db4
Qbbbbb0 = peval(pderiv(pderiv(pderiv(pderiv(pderiv(Q_poly))))), B0)  # d5Q/db5
Pbbbbbb0 = peval(pderiv(pderiv(pderiv(pderiv(pderiv(pderiv(P_poly)))))), B0)  # d6P/db6
V0 = peval(V_poly, B0)
Uc0 = Ub0 * (D(-1) / ALPHA)                # U'(c0)   = -U_b/alpha
Tcc0 = Tbb0 / (ALPHA * ALPHA)              # T''(c0)  = T_bb/alpha^2
Sccc0 = -Sbbb0 / (ALPHA ** 3)              # S3rd(c0) = -S_bbb/alpha^3
Rcccc0 = Rbbbb0 / (ALPHA ** 4)             # R4th(c0) = R_bbbb/alpha^4
Qccccc0 = -Qbbbbb0 / (ALPHA ** 5)          # Q5th(c0) = -Q_bbbbb/alpha^5
Pcccccc0 = Pbbbbbb0 / (ALPHA ** 6)         # P6th(c0) = P_bbbbbb/alpha^6
E13 = (Hc0 * D11
       + Hcc0 * (D1 * D10 + D2 * D9 + D3 * D8 + D4 * D7 + D5 * D6)
       + Kc0 * D10
       + Kcc0 * (D1 * D9 + D2 * D8 + D3 * D7 + D4 * D6 + D5 ** 2 / 2)
       + Kccc0 * (D1 ** 2 * D8 / 2 + D1 * D2 * D7 + D1 * D3 * D6 + D1 * D4 * D5 + D2 ** 2 * D6 / 2 + D2 * D3 * D5 + D2 * D4 ** 2 / 2 + D3 ** 2 * D4 / 2)
       + Lc0 * D9
       + Lcc0 * (D1 * D8 + D2 * D7 + D3 * D6 + D4 * D5)
       + Lccc0 * (D1 ** 2 * D7 / 2 + D1 * D2 * D6 + D1 * D3 * D5 + D1 * D4 ** 2 / 2 + D2 ** 2 * D5 / 2 + D2 * D3 * D4 + D3 ** 3 / 6)
       + Lcccc0 * (D1 ** 3 * D6 / 6 + D1 ** 2 * D2 * D5 / 2 + D1 ** 2 * D3 * D4 / 2 + D1 * D2 ** 2 * D4 / 2 + D1 * D2 * D3 ** 2 / 2 + D2 ** 3 * D3 / 6)
       + Mc0 * D8
       + Mcc0 * (D1 * D7 + D2 * D6 + D3 * D5 + D4 ** 2 / 2)
       + Mccc0 * (D1 ** 2 * D6 / 2 + D1 * D2 * D5 + D1 * D3 * D4 + D2 ** 2 * D4 / 2 + D2 * D3 ** 2 / 2)
       + Mcccc0 * (D1 ** 3 * D5 / 6 + D1 ** 2 * D2 * D4 / 2 + D1 ** 2 * D3 ** 2 / 4 + D1 * D2 ** 2 * D3 / 2 + D2 ** 4 / 24)
       + Mccccc0 * (D1 ** 4 * D4 / 24 + D1 ** 3 * D2 * D3 / 6 + D1 ** 2 * D2 ** 3 / 12)
       + Nc0 * D7
       + Ncc0 * (D1 * D6 + D2 * D5 + D3 * D4)
       + Nccc0 * (D1 ** 2 * D5 / 2 + D1 * D2 * D4 + D1 * D3 ** 2 / 2 + D2 ** 2 * D3 / 2)
       + Ncccc0 * (D1 ** 3 * D4 / 6 + D1 ** 2 * D2 * D3 / 2 + D1 * D2 ** 3 / 6)
       + Nccccc0 * (D1 ** 4 * D3 / 24 + D1 ** 3 * D2 ** 2 / 12)
       + Ncccccc0 * (D1 ** 5 * D2 / 120)
       + Pc0 * D6
       + Pcc0 * (D1 * D5 + D2 * D4 + D3 ** 2 / 2)
       + Pccc0 * (D1 ** 2 * D4 / 2 + D1 * D2 * D3 + D2 ** 3 / 6)
       + Pcccc0 * (D1 ** 3 * D3 / 6 + D1 ** 2 * D2 ** 2 / 4)
       + Pccccc0 * (D1 ** 4 * D2 / 24)
       + Pcccccc0 * (D1 ** 6 / 720)
       + Qc0 * D5
       + Qcc0 * (D1 * D4 + D2 * D3)
       + Qccc0 * (D1 ** 2 * D3 / 2 + D1 * D2 ** 2 / 2)
       + Qcccc0 * (D1 ** 3 * D2 / 6)
       + Qccccc0 * (D1 ** 5 / 120)
       + Rc0 * D4
       + Rcc0 * (D1 * D3 + D2 ** 2 / 2)
       + Rccc0 * (D1 ** 2 * D2 / 2)
       + Rcccc0 * (D1 ** 4 / 24)
       + Sc0 * D3
       + Scc0 * (D1 * D2)
       + Sccc0 * (D1 ** 3 / 6)
       + Tc0 * D2
       + Tcc0 * (D1 ** 2 / 2)
       + Uc0 * D1
       + V0) / Gp
D12 = -E13
# ---------- fourteenth order: e14 = -d13 (j^-14 coefficient comparison) ----------
# Degree rule r <= min(pos, 14-pos) per letter position pos (letter degree
# = pos in b).  Survival table (d-multisets summing to 14-pos):
#   H(pos2): H'd12 + H''(pairs12)                                  [7 terms]
#   K(pos3): K'd11 + K''(pairs11) + K3rd(triples11)                [16]
#   L(pos4): L'd10 + L''..L4th(quads10)                            [23]
#   M(pos5): M'd9 + M''..M5th(quints9)                             [23]
#   N(pos6): N'd8 + N''..N6th(sixts8) -- N7th = 0 IDENTICALLY      [20]
#   P(pos7): P'd7 + .. + P7th d1^7/5040 FIRST ALIVE (top deriv.)   [15]
#   Q(pos8): Q'd6 + .. + Q6th d1^6/720 FIRST ALIVE                 [11]
#   R(pos9): R'd5 + .. + R5th d1^5/120 FIRST ALIVE                 [7]
#   S(pos10): S'd4 + S''(1,3)+(2,2) + S3rd + S4th d1^4/24 ALIVE     [5]
#   T(pos11): T'd3 + T''(1,2) + T3rd d1^3/6 FIRST ALIVE             [3]
#   U(pos12): U'd2 + U'' d1^2/2 FIRST ALIVE                         [2]
#   V(pos13): V'd1 FIRST ALIVE                                      [1]
#   W(pos14): W(c0)                                                 [1]
#   (134 terms; G'd13 on the unknown side, d13 = -e14)
Vb0 = peval(pderiv(V_poly), B0)                                      # dV/db
Ubb0 = peval(pderiv(pderiv(U_poly)), B0)                             # d2U/db2
Tbbb0 = peval(pderiv(pderiv(pderiv(T_poly))), B0)                    # d3T/db3
Sbbbb0 = peval(pderiv(pderiv(pderiv(pderiv(S_poly)))), B0)          # d4S/db4
Rbbbbb0 = peval(pderiv(pderiv(pderiv(pderiv(pderiv(R_poly))))), B0)  # d5R/db5
Qbbbbbb0 = peval(pderiv(pderiv(pderiv(pderiv(pderiv(pderiv(Q_poly)))))), B0)  # d6Q/db6
Pbbbbbbb0 = peval(pderiv(pderiv(pderiv(pderiv(pderiv(pderiv(pderiv(P_poly))))))), B0)  # d7P/db7
W0 = peval(W_poly, B0)
Vc0 = Vb0 * (D(-1) / ALPHA)                # V'(c0)   = -V_b/alpha
Ucc0 = Ubb0 / (ALPHA * ALPHA)              # U''(c0)  = U_bb/alpha^2
Tccc0 = -Tbbb0 / (ALPHA ** 3)              # T3rd(c0) = -T_bbb/alpha^3
Scccc0 = Sbbbb0 / (ALPHA ** 4)             # S4th(c0) = S_bbbb/alpha^4
Rccccc0 = -Rbbbbb0 / (ALPHA ** 5)          # R5th(c0) = -R_bbbbb/alpha^5
Qcccccc0 = Qbbbbbb0 / (ALPHA ** 6)         # Q6th(c0) = Q_bbbbbb/alpha^6
Pccccccc0 = -Pbbbbbbb0 / (ALPHA ** 7)      # P7th(c0) = -P_bbbbbbb/alpha^7
E14 = (Hc0 * D12
       + Hcc0 * (D1 * D11 + D2 * D10 + D3 * D9 + D4 * D8 + D5 * D7 + D6 ** 2 / 2)
       + Kc0 * D11
       + Kcc0 * (D1 * D10 + D2 * D9 + D3 * D8 + D4 * D7 + D5 * D6)
       + Kccc0 * (D1 ** 2 * D9 / 2 + D1 * D2 * D8 + D1 * D3 * D7 + D1 * D4 * D6 + D1 * D5 ** 2 / 2 + D2 ** 2 * D7 / 2 + D2 * D3 * D6 + D2 * D4 * D5 + D3 ** 2 * D5 / 2 + D3 * D4 ** 2 / 2)
       + Lc0 * D10
       + Lcc0 * (D1 * D9 + D2 * D8 + D3 * D7 + D4 * D6 + D5 ** 2 / 2)
       + Lccc0 * (D1 ** 2 * D8 / 2 + D1 * D2 * D7 + D1 * D3 * D6 + D1 * D4 * D5 + D2 ** 2 * D6 / 2 + D2 * D3 * D5 + D2 * D4 ** 2 / 2 + D3 ** 2 * D4 / 2)
       + Lcccc0 * (D1 ** 3 * D7 / 6 + D1 ** 2 * D2 * D6 / 2 + D1 ** 2 * D3 * D5 / 2 + D1 ** 2 * D4 ** 2 / 4 + D1 * D2 ** 2 * D5 / 2 + D1 * D2 * D3 * D4 + D1 * D3 ** 3 / 6 + D2 ** 3 * D4 / 6 + D2 ** 2 * D3 ** 2 / 4)
       + Mc0 * D9
       + Mcc0 * (D1 * D8 + D2 * D7 + D3 * D6 + D4 * D5)
       + Mccc0 * (D1 ** 2 * D7 / 2 + D1 * D2 * D6 + D1 * D3 * D5 + D1 * D4 ** 2 / 2 + D2 ** 2 * D5 / 2 + D2 * D3 * D4 + D3 ** 3 / 6)
       + Mcccc0 * (D1 ** 3 * D6 / 6 + D1 ** 2 * D2 * D5 / 2 + D1 ** 2 * D3 * D4 / 2 + D1 * D2 ** 2 * D4 / 2 + D1 * D2 * D3 ** 2 / 2 + D2 ** 3 * D3 / 6)
       + Mccccc0 * (D1 ** 4 * D5 / 24 + D1 ** 3 * D2 * D4 / 6 + D1 ** 3 * D3 ** 2 / 12 + D1 ** 2 * D2 ** 2 * D3 / 4 + D1 * D2 ** 4 / 24)
       + Nc0 * D8
       + Ncc0 * (D1 * D7 + D2 * D6 + D3 * D5 + D4 ** 2 / 2)
       + Nccc0 * (D1 ** 2 * D6 / 2 + D1 * D2 * D5 + D1 * D3 * D4 + D2 ** 2 * D4 / 2 + D2 * D3 ** 2 / 2)
       + Ncccc0 * (D1 ** 3 * D5 / 6 + D1 ** 2 * D2 * D4 / 2 + D1 ** 2 * D3 ** 2 / 4 + D1 * D2 ** 2 * D3 / 2 + D2 ** 4 / 24)
       + Nccccc0 * (D1 ** 4 * D4 / 24 + D1 ** 3 * D2 * D3 / 6 + D1 ** 2 * D2 ** 3 / 12)
       + Ncccccc0 * (D1 ** 5 * D3 / 120 + D1 ** 4 * D2 ** 2 / 48)
       + Pc0 * D7
       + Pcc0 * (D1 * D6 + D2 * D5 + D3 * D4)
       + Pccc0 * (D1 ** 2 * D5 / 2 + D1 * D2 * D4 + D1 * D3 ** 2 / 2 + D2 ** 2 * D3 / 2)
       + Pcccc0 * (D1 ** 3 * D4 / 6 + D1 ** 2 * D2 * D3 / 2 + D1 * D2 ** 3 / 6)
       + Pccccc0 * (D1 ** 4 * D3 / 24 + D1 ** 3 * D2 ** 2 / 12)
       + Pcccccc0 * (D1 ** 5 * D2 / 120)
       + Pccccccc0 * (D1 ** 7 / 5040)
       + Qc0 * D6
       + Qcc0 * (D1 * D5 + D2 * D4 + D3 ** 2 / 2)
       + Qccc0 * (D1 ** 2 * D4 / 2 + D1 * D2 * D3 + D2 ** 3 / 6)
       + Qcccc0 * (D1 ** 3 * D3 / 6 + D1 ** 2 * D2 ** 2 / 4)
       + Qccccc0 * (D1 ** 4 * D2 / 24)
       + Qcccccc0 * (D1 ** 6 / 720)
       + Rc0 * D5
       + Rcc0 * (D1 * D4 + D2 * D3)
       + Rccc0 * (D1 ** 2 * D3 / 2 + D1 * D2 ** 2 / 2)
       + Rcccc0 * (D1 ** 3 * D2 / 6)
       + Rccccc0 * (D1 ** 5 / 120)
       + Sc0 * D4
       + Scc0 * (D1 * D3 + D2 ** 2 / 2)
       + Sccc0 * (D1 ** 2 * D2 / 2)
       + Scccc0 * (D1 ** 4 / 24)
       + Tc0 * D3
       + Tcc0 * (D1 * D2)
       + Tccc0 * (D1 ** 3 / 6)
       + Uc0 * D2
       + Ucc0 * (D1 ** 2 / 2)
       + Vc0 * D1
       + W0) / Gp
D13 = -E14
# ---------- fifteenth order: e15 = -d14 (j^-15 coefficient comparison) ----------
# Degree rule r <= min(pos, 15-pos) per letter position pos (letter degree
# = pos in b).  Survival table (d-multisets summing to 15-pos):
#   H(pos2): H'd13 + H''(pairs13)                                  [7 terms]
#   K(pos3): K'd12 + K''(pairs12) + K3rd(triples12)                [19]
#   L(pos4): L'd11 + L''..L4th(quads11)                            [27]
#   M(pos5): M'd10 + M''..M5th(quints10)                           [30]
#   N(pos6): N'd9 + N''..N6th(sixts9) -- N7th = 0 IDENTICALLY      [26]
#   P(pos7): P'd8 + .. + P7th d1^6*d2/720 -- P8th = 0 IDENTICALLY [21]
#   Q(pos8): Q'd7 + .. + Q7th d1^7/5040 FIRST ALIVE (Q deg 8)     [15]
#   R(pos9): R'd6 + .. + R6th d1^6/720 FIRST ALIVE                [11]
#   S(pos10): S'd5 + .. + S5th d1^5/120 FIRST ALIVE                [7]
#   T(pos11): T'd4 + T''(1,3)+(2,2) + T3rd + T4th d1^4/24 ALIVE    [5]
#   U(pos12): U'd3 + U''(1,2) + U3rd d1^3/6 FIRST ALIVE            [3]
#   V(pos13): V'd2 + V'' d1^2/2 FIRST ALIVE                         [2]
#   W(pos14): W'd1 FIRST ALIVE                                      [1]
#   X(pos15): X(c0)                                                 [1]
#   (175 terms; G'd14 on the unknown side, d14 = -e15)
Wb0 = peval(pderiv(W_poly), B0)                                      # dW/db
Vbb0 = peval(pderiv(pderiv(V_poly)), B0)                             # d2V/db2
Ubbb0 = peval(pderiv(pderiv(pderiv(U_poly))), B0)                   # d3U/db3
Tbbbb0 = peval(pderiv(pderiv(pderiv(pderiv(T_poly)))), B0)          # d4T/db4
Sbbbbb0 = peval(pderiv(pderiv(pderiv(pderiv(pderiv(S_poly))))), B0)  # d5S/db5
Rbbbbbb0 = peval(pderiv(pderiv(pderiv(pderiv(pderiv(pderiv(R_poly)))))), B0)  # d6R/db6
Qbbbbbbb0 = peval(pderiv(pderiv(pderiv(pderiv(pderiv(pderiv(pderiv(Q_poly))))))), B0)  # d7Q/db7
X0 = peval(X_poly, B0)
Wc0 = Wb0 * (D(-1) / ALPHA)                # W'(c0)   = -W_b/alpha
Vcc0 = Vbb0 / (ALPHA * ALPHA)              # V''(c0)  = V_bb/alpha^2
Uccc0 = -Ubbb0 / (ALPHA ** 3)              # U3rd(c0) = -U_bbb/alpha^3
Tcccc0 = Tbbbb0 / (ALPHA ** 4)             # T4th(c0) = T_bbbb/alpha^4
Sccccc0 = -Sbbbbb0 / (ALPHA ** 5)          # S5th(c0) = -S_bbbbb/alpha^5
Rcccccc0 = Rbbbbbb0 / (ALPHA ** 6)         # R6th(c0) = R_bbbbbb/alpha^6
Qccccccc0 = -Qbbbbbbb0 / (ALPHA ** 7)      # Q7th(c0) = -Q_bbbbbbb/alpha^7
E15 = (Hc0 * D13
       + Hcc0 * (D1 * D12 + D2 * D11 + D3 * D10 + D4 * D9 + D5 * D8 + D6 * D7)
       + Kc0 * D12
       + Kcc0 * (D1 * D11 + D2 * D10 + D3 * D9 + D4 * D8 + D5 * D7 + D6 ** 2 / 2)
       + Kccc0 * (D1 ** 2 * D10 / 2 + D1 * D2 * D9 + D1 * D3 * D8 + D1 * D4 * D7 + D1 * D5 * D6 + D2 ** 2 * D8 / 2 + D2 * D3 * D7 + D2 * D4 * D6 + D2 * D5 ** 2 / 2 + D3 ** 2 * D6 / 2 + D3 * D4 * D5 + D4 ** 3 / 6)
       + Lc0 * D11
       + Lcc0 * (D1 * D10 + D2 * D9 + D3 * D8 + D4 * D7 + D5 * D6)
       + Lccc0 * (D1 ** 2 * D9 / 2 + D1 * D2 * D8 + D1 * D3 * D7 + D1 * D4 * D6 + D1 * D5 ** 2 / 2 + D2 ** 2 * D7 / 2 + D2 * D3 * D6 + D2 * D4 * D5 + D3 ** 2 * D5 / 2 + D3 * D4 ** 2 / 2)
       + Lcccc0 * (D1 ** 3 * D8 / 6 + D1 ** 2 * D2 * D7 / 2 + D1 ** 2 * D3 * D6 / 2 + D1 ** 2 * D4 * D5 / 2 + D1 * D2 ** 2 * D6 / 2 + D1 * D2 * D3 * D5 + D1 * D2 * D4 ** 2 / 2 + D1 * D3 ** 2 * D4 / 2 + D2 ** 3 * D5 / 6 + D2 ** 2 * D3 * D4 / 2 + D2 * D3 ** 3 / 6)
       + Mc0 * D10
       + Mcc0 * (D1 * D9 + D2 * D8 + D3 * D7 + D4 * D6 + D5 ** 2 / 2)
       + Mccc0 * (D1 ** 2 * D8 / 2 + D1 * D2 * D7 + D1 * D3 * D6 + D1 * D4 * D5 + D2 ** 2 * D6 / 2 + D2 * D3 * D5 + D2 * D4 ** 2 / 2 + D3 ** 2 * D4 / 2)
       + Mcccc0 * (D1 ** 3 * D7 / 6 + D1 ** 2 * D2 * D6 / 2 + D1 ** 2 * D3 * D5 / 2 + D1 ** 2 * D4 ** 2 / 4 + D1 * D2 ** 2 * D5 / 2 + D1 * D2 * D3 * D4 + D1 * D3 ** 3 / 6 + D2 ** 3 * D4 / 6 + D2 ** 2 * D3 ** 2 / 4)
       + Mccccc0 * (D1 ** 4 * D6 / 24 + D1 ** 3 * D2 * D5 / 6 + D1 ** 3 * D3 * D4 / 6 + D1 ** 2 * D2 ** 2 * D4 / 4 + D1 ** 2 * D2 * D3 ** 2 / 4 + D1 * D2 ** 3 * D3 / 6 + D2 ** 5 / 120)
       + Nc0 * D9
       + Ncc0 * (D1 * D8 + D2 * D7 + D3 * D6 + D4 * D5)
       + Nccc0 * (D1 ** 2 * D7 / 2 + D1 * D2 * D6 + D1 * D3 * D5 + D1 * D4 ** 2 / 2 + D2 ** 2 * D5 / 2 + D2 * D3 * D4 + D3 ** 3 / 6)
       + Ncccc0 * (D1 ** 3 * D6 / 6 + D1 ** 2 * D2 * D5 / 2 + D1 ** 2 * D3 * D4 / 2 + D1 * D2 ** 2 * D4 / 2 + D1 * D2 * D3 ** 2 / 2 + D2 ** 3 * D3 / 6)
       + Nccccc0 * (D1 ** 4 * D5 / 24 + D1 ** 3 * D2 * D4 / 6 + D1 ** 3 * D3 ** 2 / 12 + D1 ** 2 * D2 ** 2 * D3 / 4 + D1 * D2 ** 4 / 24)
       + Ncccccc0 * (D1 ** 5 * D4 / 120 + D1 ** 4 * D2 * D3 / 24 + D1 ** 3 * D2 ** 3 / 36)
       + Pc0 * D8
       + Pcc0 * (D1 * D7 + D2 * D6 + D3 * D5 + D4 ** 2 / 2)
       + Pccc0 * (D1 ** 2 * D6 / 2 + D1 * D2 * D5 + D1 * D3 * D4 + D2 ** 2 * D4 / 2 + D2 * D3 ** 2 / 2)
       + Pcccc0 * (D1 ** 3 * D5 / 6 + D1 ** 2 * D2 * D4 / 2 + D1 ** 2 * D3 ** 2 / 4 + D1 * D2 ** 2 * D3 / 2 + D2 ** 4 / 24)
       + Pccccc0 * (D1 ** 4 * D4 / 24 + D1 ** 3 * D2 * D3 / 6 + D1 ** 2 * D2 ** 3 / 12)
       + Pcccccc0 * (D1 ** 5 * D3 / 120 + D1 ** 4 * D2 ** 2 / 48)
       + Pccccccc0 * (D1 ** 6 * D2 / 720)
       + Qc0 * D7
       + Qcc0 * (D1 * D6 + D2 * D5 + D3 * D4)
       + Qccc0 * (D1 ** 2 * D5 / 2 + D1 * D2 * D4 + D1 * D3 ** 2 / 2 + D2 ** 2 * D3 / 2)
       + Qcccc0 * (D1 ** 3 * D4 / 6 + D1 ** 2 * D2 * D3 / 2 + D1 * D2 ** 3 / 6)
       + Qccccc0 * (D1 ** 4 * D3 / 24 + D1 ** 3 * D2 ** 2 / 12)
       + Qcccccc0 * (D1 ** 5 * D2 / 120)
       + Qccccccc0 * (D1 ** 7 / 5040)
       + Rc0 * D6
       + Rcc0 * (D1 * D5 + D2 * D4 + D3 ** 2 / 2)
       + Rccc0 * (D1 ** 2 * D4 / 2 + D1 * D2 * D3 + D2 ** 3 / 6)
       + Rcccc0 * (D1 ** 3 * D3 / 6 + D1 ** 2 * D2 ** 2 / 4)
       + Rccccc0 * (D1 ** 4 * D2 / 24)
       + Rcccccc0 * (D1 ** 6 / 720)
       + Sc0 * D5
       + Scc0 * (D1 * D4 + D2 * D3)
       + Sccc0 * (D1 ** 2 * D3 / 2 + D1 * D2 ** 2 / 2)
       + Scccc0 * (D1 ** 3 * D2 / 6)
       + Sccccc0 * (D1 ** 5 / 120)
       + Tc0 * D4
       + Tcc0 * (D1 * D3 + D2 ** 2 / 2)
       + Tccc0 * (D1 ** 2 * D2 / 2)
       + Tcccc0 * (D1 ** 4 / 24)
       + Uc0 * D3
       + Ucc0 * (D1 * D2)
       + Uccc0 * (D1 ** 3 / 6)
       + Vc0 * D2
       + Vcc0 * (D1 ** 2 / 2)
       + Wc0 * D1
       + X0) / Gp
D14 = -E15
# ---------- sixteenth order: e16 = -d15 (j^-16 coefficient comparison) ----------
# Degree rule r <= min(pos, 16-pos) per letter position pos (letter degree
# = pos in b).  Survival table (d-multisets summing to 16-pos):
#   H(pos2): H'd14 + H''(pairs14)                                  [8 terms]
#   K(pos3): K'd13 + K''(pairs13) + K3rd(triples13)                [21]
#   L(pos4): L'd12 + L''..L4th(quads12)                             [34]
#   M(pos5): M'd11 + M''..M5th(quints11)                            [37]
#   N(pos6): N'd10 + N''..N6th(sixts10) -- N7th = 0 IDENTICALLY     [35]
#   P(pos7): P'd9 + .. + P7th(septs9) -- P8th = 0 IDENTICALLY      [28]
#   Q(pos8): Q'd8 + .. + Q8th d1^8/40320 FIRST ALIVE (Q deg 8)    [22]
#   R(pos9): R'd7 + .. + R7th d1^7/5040 FIRST ALIVE               [15]
#   S(pos10): S'd6 + .. + S6th d1^6/720 FIRST ALIVE                [11]
#   T(pos11): T'd5 + .. + T5th d1^5/120 FIRST ALIVE                [7]
#   U(pos12): U'd4 + .. + U4th d1^4/24 FIRST ALIVE                 [5]
#   V(pos13): V'd3 + V''(1,2) + V3rd d1^3/6 FIRST ALIVE             [3]
#   W(pos14): W'd2 + W'' d1^2/2 FIRST ALIVE                          [2]
#   X(pos15): X'd1 FIRST ALIVE                                      [1]
#   Y(pos16): Y(c0)                                                 [1]
#   (230 terms; G'd15 on the unknown side, d15 = -e16)
Xb0 = peval(pderiv(X_poly), B0)                                      # dX/db
Wbb0 = peval(pderiv(pderiv(W_poly)), B0)                             # d2W/db2
Vbbb0 = peval(pderiv(pderiv(pderiv(V_poly))), B0)                   # d3V/db3
Ubbbb0 = peval(pderiv(pderiv(pderiv(pderiv(U_poly)))), B0)          # d4U/db4
Tbbbbb0 = peval(pderiv(pderiv(pderiv(pderiv(pderiv(T_poly))))), B0)  # d5T/db5
Sbbbbbb0 = peval(pderiv(pderiv(pderiv(pderiv(pderiv(pderiv(S_poly)))))), B0)  # d6S/db6
Rbbbbbbb0 = peval(pderiv(pderiv(pderiv(pderiv(pderiv(pderiv(pderiv(R_poly))))))), B0)  # d7R/db7
Qbbbbbbbb0 = peval(pderiv(pderiv(pderiv(pderiv(pderiv(pderiv(pderiv(pderiv(Q_poly)))))))), B0)  # d8Q/db8
Y0 = peval(Y_poly, B0)
Xc0 = Xb0 * (D(-1) / ALPHA)                # X'(c0)   = -X_b/alpha
Wcc0 = Wbb0 / (ALPHA * ALPHA)              # W''(c0)  = W_bb/alpha^2
Vccc0 = -Vbbb0 / (ALPHA ** 3)              # V3rd(c0) = -V_bbb/alpha^3
Ucccc0 = Ubbbb0 / (ALPHA ** 4)             # U4th(c0) = U_bbbb/alpha^4
Tccccc0 = -Tbbbbb0 / (ALPHA ** 5)           # T5th(c0) = -T_bbbbb/alpha^5
Scccccc0 = Sbbbbbb0 / (ALPHA ** 6)         # S6th(c0) = S_bbbbbb/alpha^6
Rccccccc0 = -Rbbbbbbb0 / (ALPHA ** 7)      # R7th(c0) = -R_bbbbbbb/alpha^7
Qcccccccc0 = Qbbbbbbbb0 / (ALPHA ** 8)    # Q8th(c0) = Q_bbbbbbbb/alpha^8
E16 = (Hc0 * D14
       + Hcc0 * (D1 * D13 + D2 * D12 + D3 * D11 + D4 * D10 + D5 * D9 + D6 * D8 + D7 ** 2 / 2)
       + Kc0 * D13
       + Kcc0 * (D1 * D12 + D2 * D11 + D3 * D10 + D4 * D9 + D5 * D8 + D6 * D7)
       + Kccc0 * (D1 ** 2 * D11 / 2 + D1 * D2 * D10 + D1 * D3 * D9 + D1 * D4 * D8 + D1 * D5 * D7 + D1 * D6 ** 2 / 2 + D2 ** 2 * D9 / 2 + D2 * D3 * D8 + D2 * D4 * D7 + D2 * D5 * D6 + D3 ** 2 * D7 / 2 + D3 * D4 * D6 + D3 * D5 ** 2 / 2 + D4 ** 2 * D5 / 2)
       + Lc0 * D12
       + Lcc0 * (D1 * D11 + D2 * D10 + D3 * D9 + D4 * D8 + D5 * D7 + D6 ** 2 / 2)
       + Lccc0 * (D1 ** 2 * D10 / 2 + D1 * D2 * D9 + D1 * D3 * D8 + D1 * D4 * D7 + D1 * D5 * D6 + D2 ** 2 * D8 / 2 + D2 * D3 * D7 + D2 * D4 * D6 + D2 * D5 ** 2 / 2 + D3 ** 2 * D6 / 2 + D3 * D4 * D5 + D4 ** 3 / 6)
       + Lcccc0 * (D1 ** 3 * D9 / 6 + D1 ** 2 * D2 * D8 / 2 + D1 ** 2 * D3 * D7 / 2 + D1 ** 2 * D4 * D6 / 2 + D1 ** 2 * D5 ** 2 / 4 + D1 * D2 ** 2 * D7 / 2 + D1 * D2 * D3 * D6 + D1 * D2 * D4 * D5 + D1 * D3 ** 2 * D5 / 2 + D1 * D3 * D4 ** 2 / 2 + D2 ** 3 * D6 / 6 + D2 ** 2 * D3 * D5 / 2 + D2 ** 2 * D4 ** 2 / 4 + D2 * D3 ** 2 * D4 / 2 + D3 ** 4 / 24)
       + Mc0 * D11
       + Mcc0 * (D1 * D10 + D2 * D9 + D3 * D8 + D4 * D7 + D5 * D6)
       + Mccc0 * (D1 ** 2 * D9 / 2 + D1 * D2 * D8 + D1 * D3 * D7 + D1 * D4 * D6 + D1 * D5 ** 2 / 2 + D2 ** 2 * D7 / 2 + D2 * D3 * D6 + D2 * D4 * D5 + D3 ** 2 * D5 / 2 + D3 * D4 ** 2 / 2)
       + Mcccc0 * (D1 ** 3 * D8 / 6 + D1 ** 2 * D2 * D7 / 2 + D1 ** 2 * D3 * D6 / 2 + D1 ** 2 * D4 * D5 / 2 + D1 * D2 ** 2 * D6 / 2 + D1 * D2 * D3 * D5 + D1 * D2 * D4 ** 2 / 2 + D1 * D3 ** 2 * D4 / 2 + D2 ** 3 * D5 / 6 + D2 ** 2 * D3 * D4 / 2 + D2 * D3 ** 3 / 6)
       + Mccccc0 * (D1 ** 4 * D7 / 24 + D1 ** 3 * D2 * D6 / 6 + D1 ** 3 * D3 * D5 / 6 + D1 ** 3 * D4 ** 2 / 12 + D1 ** 2 * D2 ** 2 * D5 / 4 + D1 ** 2 * D2 * D3 * D4 / 2 + D1 ** 2 * D3 ** 3 / 12 + D1 * D2 ** 3 * D4 / 6 + D1 * D2 ** 2 * D3 ** 2 / 4 + D2 ** 4 * D3 / 24)
       + Nc0 * D10
       + Ncc0 * (D1 * D9 + D2 * D8 + D3 * D7 + D4 * D6 + D5 ** 2 / 2)
       + Nccc0 * (D1 ** 2 * D8 / 2 + D1 * D2 * D7 + D1 * D3 * D6 + D1 * D4 * D5 + D2 ** 2 * D6 / 2 + D2 * D3 * D5 + D2 * D4 ** 2 / 2 + D3 ** 2 * D4 / 2)
       + Ncccc0 * (D1 ** 3 * D7 / 6 + D1 ** 2 * D2 * D6 / 2 + D1 ** 2 * D3 * D5 / 2 + D1 ** 2 * D4 ** 2 / 4 + D1 * D2 ** 2 * D5 / 2 + D1 * D2 * D3 * D4 + D1 * D3 ** 3 / 6 + D2 ** 3 * D4 / 6 + D2 ** 2 * D3 ** 2 / 4)
       + Nccccc0 * (D1 ** 4 * D6 / 24 + D1 ** 3 * D2 * D5 / 6 + D1 ** 3 * D3 * D4 / 6 + D1 ** 2 * D2 ** 2 * D4 / 4 + D1 ** 2 * D2 * D3 ** 2 / 4 + D1 * D2 ** 3 * D3 / 6 + D2 ** 5 / 120)
       + Ncccccc0 * (D1 ** 5 * D5 / 120 + D1 ** 4 * D2 * D4 / 24 + D1 ** 4 * D3 ** 2 / 48 + D1 ** 3 * D2 ** 2 * D3 / 12 + D1 ** 2 * D2 ** 4 / 48)
       + Pc0 * D9
       + Pcc0 * (D1 * D8 + D2 * D7 + D3 * D6 + D4 * D5)
       + Pccc0 * (D1 ** 2 * D7 / 2 + D1 * D2 * D6 + D1 * D3 * D5 + D1 * D4 ** 2 / 2 + D2 ** 2 * D5 / 2 + D2 * D3 * D4 + D3 ** 3 / 6)
       + Pcccc0 * (D1 ** 3 * D6 / 6 + D1 ** 2 * D2 * D5 / 2 + D1 ** 2 * D3 * D4 / 2 + D1 * D2 ** 2 * D4 / 2 + D1 * D2 * D3 ** 2 / 2 + D2 ** 3 * D3 / 6)
       + Pccccc0 * (D1 ** 4 * D5 / 24 + D1 ** 3 * D2 * D4 / 6 + D1 ** 3 * D3 ** 2 / 12 + D1 ** 2 * D2 ** 2 * D3 / 4 + D1 * D2 ** 4 / 24)
       + Pcccccc0 * (D1 ** 5 * D4 / 120 + D1 ** 4 * D2 * D3 / 24 + D1 ** 3 * D2 ** 3 / 36)
       + Pccccccc0 * (D1 ** 6 * D3 / 720 + D1 ** 5 * D2 ** 2 / 240)
       + Qc0 * D8
       + Qcc0 * (D1 * D7 + D2 * D6 + D3 * D5 + D4 ** 2 / 2)
       + Qccc0 * (D1 ** 2 * D6 / 2 + D1 * D2 * D5 + D1 * D3 * D4 + D2 ** 2 * D4 / 2 + D2 * D3 ** 2 / 2)
       + Qcccc0 * (D1 ** 3 * D5 / 6 + D1 ** 2 * D2 * D4 / 2 + D1 ** 2 * D3 ** 2 / 4 + D1 * D2 ** 2 * D3 / 2 + D2 ** 4 / 24)
       + Qccccc0 * (D1 ** 4 * D4 / 24 + D1 ** 3 * D2 * D3 / 6 + D1 ** 2 * D2 ** 3 / 12)
       + Qcccccc0 * (D1 ** 5 * D3 / 120 + D1 ** 4 * D2 ** 2 / 48)
       + Qccccccc0 * (D1 ** 6 * D2 / 720)
       + Qcccccccc0 * (D1 ** 8 / 40320)
       + Rc0 * D7
       + Rcc0 * (D1 * D6 + D2 * D5 + D3 * D4)
       + Rccc0 * (D1 ** 2 * D5 / 2 + D1 * D2 * D4 + D1 * D3 ** 2 / 2 + D2 ** 2 * D3 / 2)
       + Rcccc0 * (D1 ** 3 * D4 / 6 + D1 ** 2 * D2 * D3 / 2 + D1 * D2 ** 3 / 6)
       + Rccccc0 * (D1 ** 4 * D3 / 24 + D1 ** 3 * D2 ** 2 / 12)
       + Rcccccc0 * (D1 ** 5 * D2 / 120)
       + Rccccccc0 * (D1 ** 7 / 5040)
       + Sc0 * D6
       + Scc0 * (D1 * D5 + D2 * D4 + D3 ** 2 / 2)
       + Sccc0 * (D1 ** 2 * D4 / 2 + D1 * D2 * D3 + D2 ** 3 / 6)
       + Scccc0 * (D1 ** 3 * D3 / 6 + D1 ** 2 * D2 ** 2 / 4)
       + Sccccc0 * (D1 ** 4 * D2 / 24)
       + Scccccc0 * (D1 ** 6 / 720)
       + Tc0 * D5
       + Tcc0 * (D1 * D4 + D2 * D3)
       + Tccc0 * (D1 ** 2 * D3 / 2 + D1 * D2 ** 2 / 2)
       + Tcccc0 * (D1 ** 3 * D2 / 6)
       + Tccccc0 * (D1 ** 5 / 120)
       + Uc0 * D4
       + Ucc0 * (D1 * D3 + D2 ** 2 / 2)
       + Uccc0 * (D1 ** 2 * D2 / 2)
       + Ucccc0 * (D1 ** 4 / 24)
       + Vc0 * D3
       + Vcc0 * (D1 * D2)
       + Vccc0 * (D1 ** 3 / 6)
       + Wc0 * D2
       + Wcc0 * (D1 ** 2 / 2)
       + Xc0 * D1
       + Y0) / Gp
D15 = -E16
# ---------- seventeenth order: e17 = -d16 (j^-17 coefficient comparison) ----------
# Degree rule r <= min(pos, 17-pos) per letter position pos (letter degree
# = pos in b).  Survival table (d-multisets summing to 17-pos):
#   H(pos2): H'd15 + H''(pairs15)                                 [8 terms]
#   K(pos3): K'd14 + K''(pairs14) + K3rd(triples14)                [24]
#   L(pos4): L'd13 + L''..L4th(quads13)                            [39]
#   M(pos5): M'd12 + M''..M5th(quints12)                            [47]
#   N(pos6): N'd11 + N''..N6th(sixts11) -- N7th = 0 IDENTICALLY     [44]
#   P(pos7): P'd10 + .. + P7th(septs10) -- P8th = 0 IDENTICALLY     [38]
#   Q(pos8): Q'd9 + .. + Q8th d1^7*d2/5040 SECOND APPEARANCE     [29]
#     (r=8, d-multiset (1^7,2); Q8th(c0) REUSED from n=16)
#   R(pos9): R'd8 + .. + R8th d1^8/40320 FIRST ALIVE              [22]
#     (R deg 9: r <= min(9, 17-9) = 8 admits the R top-derivative)
#   S(pos10): S'd7 + .. + S7th d1^7/5040 FIRST ALIVE               [15]
#   T(pos11): T'd6 + .. + T6th d1^6/720 FIRST ALIVE                [11]
#   U(pos12): U'd5 + .. + U5th d1^5/120 FIRST ALIVE                [7]
#   V(pos13): V'd4 + V''(1,3)+(2,2)/2 + V3rd(1,1,2)/2 + V4th d1^4/24 [5]
#   W(pos14): W'd3 + W''(1,3)+(2,2)/2 + W3rd d1^3/6 FIRST ALIVE     [3]
#   X(pos15): X'd2 + X'' d1^2/2 FIRST ALIVE                         [2]
#   Y(pos16): Y'd1 FIRST ALIVE                                      [1]
#   Z(pos17): Z(c0)                                                 [1]
#   (296 terms; G'd16 on the unknown side, d16 = -e17)
Yb0 = peval(pderiv(Y_poly), B0)                                      # dY/db
Xbb0 = peval(pderiv(pderiv(X_poly)), B0)                             # d2X/db2
Wbbb0 = peval(pderiv(pderiv(pderiv(W_poly))), B0)                   # d3W/db3
Vbbbb0 = peval(pderiv(pderiv(pderiv(pderiv(V_poly)))), B0)          # d4V/db4
Ubbbbb0 = peval(pderiv(pderiv(pderiv(pderiv(pderiv(U_poly))))), B0)  # d5U/db5
Tbbbbbb0 = peval(pderiv(pderiv(pderiv(pderiv(pderiv(pderiv(T_poly)))))), B0)  # d6T/db6
Sbbbbbbb0 = peval(pderiv(pderiv(pderiv(pderiv(pderiv(pderiv(pderiv(S_poly))))))), B0)  # d7S/db7
Rbbbbbbbb0 = peval(pderiv(pderiv(pderiv(pderiv(pderiv(pderiv(pderiv(pderiv(R_poly)))))))), B0)  # d8R/db8
Z0 = peval(Z_poly, B0)
Yc0 = Yb0 * (D(-1) / ALPHA)               # Y'(c0)  = -Y_b/alpha
Xcc0 = Xbb0 / (ALPHA * ALPHA)             # X''(c0) = X_bb/alpha^2
Wccc0 = -Wbbb0 / (ALPHA ** 3)             # W3rd(c0) = -W_bbb/alpha^3
Vcccc0 = Vbbbb0 / (ALPHA ** 4)            # V4th(c0) = V_bbbb/alpha^4
Uccccc0 = -Ubbbbb0 / (ALPHA ** 5)         # U5th(c0) = -U_bbbbb/alpha^5
Tcccccc0 = Tbbbbbb0 / (ALPHA ** 6)        # T6th(c0) = T_bbbbbb/alpha^6
Sccccccc0 = -Sbbbbbbb0 / (ALPHA ** 7)     # S7th(c0) = -S_bbbbbbb/alpha^7
Rcccccccc0 = Rbbbbbbbb0 / (ALPHA ** 8)    # R8th(c0) = R_bbbbbbbb/alpha^8
# (Q8th(c0) = Qcccccccc0 is REUSED from the sixteenth-order block;
#  P8th = 0 and N7th = 0 identically continue)
E17 = (Hc0 * D15
       + Hcc0 * (D1 * D14 + D2 * D13 + D3 * D12 + D4 * D11 + D5 * D10 + D6 * D9 + D7 * D8)
       + Kc0 * D14
       + Kcc0 * (D1 * D13 + D2 * D12 + D3 * D11 + D4 * D10 + D5 * D9 + D6 * D8 + D7 ** 2 / 2)
       + Kccc0 * (D1 ** 2 * D12 / 2 + D1 * D2 * D11 + D1 * D3 * D10 + D1 * D4 * D9 + D1 * D5 * D8 + D1 * D6 * D7 + D2 ** 2 * D10 / 2 + D2 * D3 * D9 + D2 * D4 * D8 + D2 * D5 * D7 + D2 * D6 ** 2 / 2 + D3 ** 2 * D8 / 2 + D3 * D4 * D7 + D3 * D5 * D6 + D4 ** 2 * D6 / 2 + D4 * D5 ** 2 / 2)
       + Lc0 * D13
       + Lcc0 * (D1 * D12 + D2 * D11 + D3 * D10 + D4 * D9 + D5 * D8 + D6 * D7)
       + Lccc0 * (D1 ** 2 * D11 / 2 + D1 * D2 * D10 + D1 * D3 * D9 + D1 * D4 * D8 + D1 * D5 * D7 + D1 * D6 ** 2 / 2 + D2 ** 2 * D9 / 2 + D2 * D3 * D8 + D2 * D4 * D7 + D2 * D5 * D6 + D3 ** 2 * D7 / 2 + D3 * D4 * D6 + D3 * D5 ** 2 / 2 + D4 ** 2 * D5 / 2)
       + Lcccc0 * (D1 ** 3 * D10 / 6 + D1 ** 2 * D2 * D9 / 2 + D1 ** 2 * D3 * D8 / 2 + D1 ** 2 * D4 * D7 / 2 + D1 ** 2 * D5 * D6 / 2 + D1 * D2 ** 2 * D8 / 2 + D1 * D2 * D3 * D7 + D1 * D2 * D4 * D6 + D1 * D2 * D5 ** 2 / 2 + D1 * D3 ** 2 * D6 / 2 + D1 * D3 * D4 * D5 + D1 * D4 ** 3 / 6 + D2 ** 3 * D7 / 6 + D2 ** 2 * D3 * D6 / 2 + D2 ** 2 * D4 * D5 / 2 + D2 * D3 ** 2 * D5 / 2 + D2 * D3 * D4 ** 2 / 2 + D3 ** 3 * D4 / 6)
       + Mc0 * D12
       + Mcc0 * (D1 * D11 + D2 * D10 + D3 * D9 + D4 * D8 + D5 * D7 + D6 ** 2 / 2)
       + Mccc0 * (D1 ** 2 * D10 / 2 + D1 * D2 * D9 + D1 * D3 * D8 + D1 * D4 * D7 + D1 * D5 * D6 + D2 ** 2 * D8 / 2 + D2 * D3 * D7 + D2 * D4 * D6 + D2 * D5 ** 2 / 2 + D3 ** 2 * D6 / 2 + D3 * D4 * D5 + D4 ** 3 / 6)
       + Mcccc0 * (D1 ** 3 * D9 / 6 + D1 ** 2 * D2 * D8 / 2 + D1 ** 2 * D3 * D7 / 2 + D1 ** 2 * D4 * D6 / 2 + D1 ** 2 * D5 ** 2 / 4 + D1 * D2 ** 2 * D7 / 2 + D1 * D2 * D3 * D6 + D1 * D2 * D4 * D5 + D1 * D3 ** 2 * D5 / 2 + D1 * D3 * D4 ** 2 / 2 + D2 ** 3 * D6 / 6 + D2 ** 2 * D3 * D5 / 2 + D2 ** 2 * D4 ** 2 / 4 + D2 * D3 ** 2 * D4 / 2 + D3 ** 4 / 24)
       + Mccccc0 * (D1 ** 4 * D8 / 24 + D1 ** 3 * D2 * D7 / 6 + D1 ** 3 * D3 * D6 / 6 + D1 ** 3 * D4 * D5 / 6 + D1 ** 2 * D2 ** 2 * D6 / 4 + D1 ** 2 * D2 * D3 * D5 / 2 + D1 ** 2 * D2 * D4 ** 2 / 4 + D1 ** 2 * D3 ** 2 * D4 / 4 + D1 * D2 ** 3 * D5 / 6 + D1 * D2 ** 2 * D3 * D4 / 2 + D1 * D2 * D3 ** 3 / 6 + D2 ** 4 * D4 / 24 + D2 ** 3 * D3 ** 2 / 12)
       + Nc0 * D11
       + Ncc0 * (D1 * D10 + D2 * D9 + D3 * D8 + D4 * D7 + D5 * D6)
       + Nccc0 * (D1 ** 2 * D9 / 2 + D1 * D2 * D8 + D1 * D3 * D7 + D1 * D4 * D6 + D1 * D5 ** 2 / 2 + D2 ** 2 * D7 / 2 + D2 * D3 * D6 + D2 * D4 * D5 + D3 ** 2 * D5 / 2 + D3 * D4 ** 2 / 2)
       + Ncccc0 * (D1 ** 3 * D8 / 6 + D1 ** 2 * D2 * D7 / 2 + D1 ** 2 * D3 * D6 / 2 + D1 ** 2 * D4 * D5 / 2 + D1 * D2 ** 2 * D6 / 2 + D1 * D2 * D3 * D5 + D1 * D2 * D4 ** 2 / 2 + D1 * D3 ** 2 * D4 / 2 + D2 ** 3 * D5 / 6 + D2 ** 2 * D3 * D4 / 2 + D2 * D3 ** 3 / 6)
       + Nccccc0 * (D1 ** 4 * D7 / 24 + D1 ** 3 * D2 * D6 / 6 + D1 ** 3 * D3 * D5 / 6 + D1 ** 3 * D4 ** 2 / 12 + D1 ** 2 * D2 ** 2 * D5 / 4 + D1 ** 2 * D2 * D3 * D4 / 2 + D1 ** 2 * D3 ** 3 / 12 + D1 * D2 ** 3 * D4 / 6 + D1 * D2 ** 2 * D3 ** 2 / 4 + D2 ** 4 * D3 / 24)
       + Ncccccc0 * (D1 ** 5 * D6 / 120 + D1 ** 4 * D2 * D5 / 24 + D1 ** 4 * D3 * D4 / 24 + D1 ** 3 * D2 ** 2 * D4 / 12 + D1 ** 3 * D2 * D3 ** 2 / 12 + D1 ** 2 * D2 ** 3 * D3 / 12 + D1 * D2 ** 5 / 120)
       + Pc0 * D10
       + Pcc0 * (D1 * D9 + D2 * D8 + D3 * D7 + D4 * D6 + D5 ** 2 / 2)
       + Pccc0 * (D1 ** 2 * D8 / 2 + D1 * D2 * D7 + D1 * D3 * D6 + D1 * D4 * D5 + D2 ** 2 * D6 / 2 + D2 * D3 * D5 + D2 * D4 ** 2 / 2 + D3 ** 2 * D4 / 2)
       + Pcccc0 * (D1 ** 3 * D7 / 6 + D1 ** 2 * D2 * D6 / 2 + D1 ** 2 * D3 * D5 / 2 + D1 ** 2 * D4 ** 2 / 4 + D1 * D2 ** 2 * D5 / 2 + D1 * D2 * D3 * D4 + D1 * D3 ** 3 / 6 + D2 ** 3 * D4 / 6 + D2 ** 2 * D3 ** 2 / 4)
       + Pccccc0 * (D1 ** 4 * D6 / 24 + D1 ** 3 * D2 * D5 / 6 + D1 ** 3 * D3 * D4 / 6 + D1 ** 2 * D2 ** 2 * D4 / 4 + D1 ** 2 * D2 * D3 ** 2 / 4 + D1 * D2 ** 3 * D3 / 6 + D2 ** 5 / 120)
       + Pcccccc0 * (D1 ** 5 * D5 / 120 + D1 ** 4 * D2 * D4 / 24 + D1 ** 4 * D3 ** 2 / 48 + D1 ** 3 * D2 ** 2 * D3 / 12 + D1 ** 2 * D2 ** 4 / 48)
       + Pccccccc0 * (D1 ** 6 * D4 / 720 + D1 ** 5 * D2 * D3 / 120 + D1 ** 4 * D2 ** 3 / 144)
       + Qc0 * D9
       + Qcc0 * (D1 * D8 + D2 * D7 + D3 * D6 + D4 * D5)
       + Qccc0 * (D1 ** 2 * D7 / 2 + D1 * D2 * D6 + D1 * D3 * D5 + D1 * D4 ** 2 / 2 + D2 ** 2 * D5 / 2 + D2 * D3 * D4 + D3 ** 3 / 6)
       + Qcccc0 * (D1 ** 3 * D6 / 6 + D1 ** 2 * D2 * D5 / 2 + D1 ** 2 * D3 * D4 / 2 + D1 * D2 ** 2 * D4 / 2 + D1 * D2 * D3 ** 2 / 2 + D2 ** 3 * D3 / 6)
       + Qccccc0 * (D1 ** 4 * D5 / 24 + D1 ** 3 * D2 * D4 / 6 + D1 ** 3 * D3 ** 2 / 12 + D1 ** 2 * D2 ** 2 * D3 / 4 + D1 * D2 ** 4 / 24)
       + Qcccccc0 * (D1 ** 5 * D4 / 120 + D1 ** 4 * D2 * D3 / 24 + D1 ** 3 * D2 ** 3 / 36)
       + Qccccccc0 * (D1 ** 6 * D3 / 720 + D1 ** 5 * D2 ** 2 / 240)
       + Qcccccccc0 * (D1 ** 7 * D2 / 5040)
       + Rc0 * D8
       + Rcc0 * (D1 * D7 + D2 * D6 + D3 * D5 + D4 ** 2 / 2)
       + Rccc0 * (D1 ** 2 * D6 / 2 + D1 * D2 * D5 + D1 * D3 * D4 + D2 ** 2 * D4 / 2 + D2 * D3 ** 2 / 2)
       + Rcccc0 * (D1 ** 3 * D5 / 6 + D1 ** 2 * D2 * D4 / 2 + D1 ** 2 * D3 ** 2 / 4 + D1 * D2 ** 2 * D3 / 2 + D2 ** 4 / 24)
       + Rccccc0 * (D1 ** 4 * D4 / 24 + D1 ** 3 * D2 * D3 / 6 + D1 ** 2 * D2 ** 3 / 12)
       + Rcccccc0 * (D1 ** 5 * D3 / 120 + D1 ** 4 * D2 ** 2 / 48)
       + Rccccccc0 * (D1 ** 6 * D2 / 720)
       + Rcccccccc0 * (D1 ** 8 / 40320)
       + Sc0 * D7
       + Scc0 * (D1 * D6 + D2 * D5 + D3 * D4)
       + Sccc0 * (D1 ** 2 * D5 / 2 + D1 * D2 * D4 + D1 * D3 ** 2 / 2 + D2 ** 2 * D3 / 2)
       + Scccc0 * (D1 ** 3 * D4 / 6 + D1 ** 2 * D2 * D3 / 2 + D1 * D2 ** 3 / 6)
       + Sccccc0 * (D1 ** 4 * D3 / 24 + D1 ** 3 * D2 ** 2 / 12)
       + Scccccc0 * (D1 ** 5 * D2 / 120)
       + Sccccccc0 * (D1 ** 7 / 5040)
       + Tc0 * D6
       + Tcc0 * (D1 * D5 + D2 * D4 + D3 ** 2 / 2)
       + Tccc0 * (D1 ** 2 * D4 / 2 + D1 * D2 * D3 + D2 ** 3 / 6)
       + Tcccc0 * (D1 ** 3 * D3 / 6 + D1 ** 2 * D2 ** 2 / 4)
       + Tccccc0 * (D1 ** 4 * D2 / 24)
       + Tcccccc0 * (D1 ** 6 / 720)
       + Uc0 * D5
       + Ucc0 * (D1 * D4 + D2 * D3)
       + Uccc0 * (D1 ** 2 * D3 / 2 + D1 * D2 ** 2 / 2)
       + Ucccc0 * (D1 ** 3 * D2 / 6)
       + Uccccc0 * (D1 ** 5 / 120)
       + Vc0 * D4
       + Vcc0 * (D1 * D3 + D2 ** 2 / 2)
       + Vccc0 * (D1 ** 2 * D2 / 2)
       + Vcccc0 * (D1 ** 4 / 24)
       + Wc0 * D3
       + Wcc0 * (D1 * D2)
       + Wccc0 * (D1 ** 3 / 6)
       + Xc0 * D2
       + Xcc0 * (D1 ** 2 / 2)
       + Yc0 * D1
       + Z0) / Gp
D16 = -E17
# ---------- eighteenth order: e18 = -d17 (j^-18 coefficient comparison) ----------
# Degree rule r <= min(pos, 18-pos) per letter position pos (letter degree
# = pos in b).  Survival table (d-multisets summing to 18-pos):
#   H(pos2): H'd16 + H''(pairs16)                                  [9 terms]
#   K(pos3): K'd15 + K''(pairs15) + K3rd(triples15)                [27]
#   L(pos4): L'd14 + L''..L4th(quads14)                            [47]
#   M(pos5): M'd13 + M''..M5th(quints13)                            [57]
#   N(pos6): N'd12 + N''..N6th(sixts12) -- N7th = 0 IDENTICALLY     [58]
#   P(pos7): P'd11 + .. + P7th(septs11) -- P8th = 0 IDENTICALLY     [49]
#   Q(pos8): Q'd10 + .. + Q8th d1^7*d3/5040 + d1^6*d2^2/1440
#     THIRD APPEARANCE (2 d-multisets; Q8th(c0) REUSED from n=16)  [40]
#   R(pos9): R'd9 + .. + R9th d1^9/362880 FIRST ALIVE              [30]
#     (R deg 9: r <= min(9, 9) = 9 admits the R TOP derivative --
#     n=18 is the LAST order at which any new R-derivative can appear)
#   S(pos10): S'd8 + .. + S8th d1^8/40320 FIRST ALIVE              [22]
#   T(pos11): T'd7 + .. + T7th d1^7/5040 FIRST ALIVE               [15]
#   U(pos12): U'd6 + .. + U6th d1^6/720 FIRST ALIVE                [11]
#   V(pos13): V'd5 + .. + V5th d1^5/120 FIRST ALIVE                 [7]
#   W(pos14): W'd4 + .. + W4th d1^4/24 FIRST ALIVE                  [5]
#   X(pos15): X'd3 + X3rd d1^3/6 FIRST ALIVE                        [3]
#   Y(pos16): Y'd2 + Y'' d1^2/2 FIRST ALIVE                          [2]
#   Z(pos17): Z'd1 FIRST ALIVE                                      [1]
#   J(pos18): J(c0)                                                 [1]
#   (384 terms; G'd17 on the unknown side, d17 = -e18)
Zb0 = peval(pderiv(Z_poly), B0)                                      # dZ/db
Ybb0 = peval(pderiv(pderiv(Y_poly)), B0)                             # d2Y/db2
Xbbb0 = peval(pderiv(pderiv(pderiv(X_poly))), B0)                    # d3X/db3
Wbbbb0 = peval(pderiv(pderiv(pderiv(pderiv(W_poly)))), B0)           # d4W/db4
Vbbbbb0 = peval(pderiv(pderiv(pderiv(pderiv(pderiv(V_poly))))), B0)  # d5V/db5
Ubbbbbb0 = peval(pderiv(pderiv(pderiv(pderiv(pderiv(pderiv(U_poly)))))), B0)  # d6U/db6
Tbbbbbbb0 = peval(pderiv(pderiv(pderiv(pderiv(pderiv(pderiv(pderiv(T_poly))))))), B0)  # d7T/db7
Sbbbbbbbb0 = peval(pderiv(pderiv(pderiv(pderiv(pderiv(pderiv(pderiv(pderiv(S_poly)))))))), B0)  # d8S/db8
Rbbbbbbbbb0 = peval(pderiv(pderiv(pderiv(pderiv(pderiv(pderiv(pderiv(pderiv(pderiv(R_poly))))))))), B0)  # d9R/db9
J0 = peval(J_poly, B0)
Zc0 = Zb0 * (D(-1) / ALPHA)               # Z'(c0)  = -Z_b/alpha
Ycc0 = Ybb0 / (ALPHA * ALPHA)             # Y''(c0) = Y_bb/alpha^2
Xccc0 = -Xbbb0 / (ALPHA ** 3)             # X3rd(c0) = -X_bbb/alpha^3
Wcccc0 = Wbbbb0 / (ALPHA ** 4)            # W4th(c0) = W_bbbb/alpha^4
Vccccc0 = -Vbbbbb0 / (ALPHA ** 5)         # V5th(c0) = -V_bbbbb/alpha^5
Ucccccc0 = Ubbbbbb0 / (ALPHA ** 6)        # U6th(c0) = U_bbbbbb/alpha^6
Tccccccc0 = -Tbbbbbbb0 / (ALPHA ** 7)     # T7th(c0) = -T_bbbbbbb/alpha^7
Scccccccc0 = Sbbbbbbbb0 / (ALPHA ** 8)    # S8th(c0) = S_bbbbbbbb/alpha^8
Rccccccccc0 = -Rbbbbbbbbb0 / (ALPHA ** 9)  # R9th(c0) = -R_bbbbbbbbb/alpha^9
# (Q8th(c0) = Qcccccccc0 is REUSED from the sixteenth-order block;
#  P8th = 0 and N7th = 0 identically continue)
E18 = (Hc0 * D16
       + Hcc0 * (D1 * D15 + D2 * D14 + D3 * D13 + D4 * D12 + D5 * D11 + D6 * D10 + D7 * D9 + D8 ** 2 / 2)
       + Kc0 * D15
       + Kcc0 * (D1 * D14 + D2 * D13 + D3 * D12 + D4 * D11 + D5 * D10 + D6 * D9 + D7 * D8)
       + Kccc0 * (D1 ** 2 * D13 / 2 + D1 * D2 * D12 + D1 * D3 * D11 + D1 * D4 * D10 + D1 * D5 * D9 + D1 * D6 * D8 + D1 * D7 ** 2 / 2 + D2 ** 2 * D11 / 2 + D2 * D3 * D10 + D2 * D4 * D9 + D2 * D5 * D8 + D2 * D6 * D7 + D3 ** 2 * D9 / 2 + D3 * D4 * D8 + D3 * D5 * D7 + D3 * D6 ** 2 / 2 + D4 ** 2 * D7 / 2 + D4 * D5 * D6 + D5 ** 3 / 6)
       + Lc0 * D14
       + Lcc0 * (D1 * D13 + D2 * D12 + D3 * D11 + D4 * D10 + D5 * D9 + D6 * D8 + D7 ** 2 / 2)
       + Lccc0 * (D1 ** 2 * D12 / 2 + D1 * D2 * D11 + D1 * D3 * D10 + D1 * D4 * D9 + D1 * D5 * D8 + D1 * D6 * D7 + D2 ** 2 * D10 / 2 + D2 * D3 * D9 + D2 * D4 * D8 + D2 * D5 * D7 + D2 * D6 ** 2 / 2 + D3 ** 2 * D8 / 2 + D3 * D4 * D7 + D3 * D5 * D6 + D4 ** 2 * D6 / 2 + D4 * D5 ** 2 / 2)
       + Lcccc0 * (D1 ** 3 * D11 / 6 + D1 ** 2 * D2 * D10 / 2 + D1 ** 2 * D3 * D9 / 2 + D1 ** 2 * D4 * D8 / 2 + D1 ** 2 * D5 * D7 / 2 + D1 ** 2 * D6 ** 2 / 4 + D1 * D2 ** 2 * D9 / 2 + D1 * D2 * D3 * D8 + D1 * D2 * D4 * D7 + D1 * D2 * D5 * D6 + D1 * D3 ** 2 * D7 / 2 + D1 * D3 * D4 * D6 + D1 * D3 * D5 ** 2 / 2 + D1 * D4 ** 2 * D5 / 2 + D2 ** 3 * D8 / 6 + D2 ** 2 * D3 * D7 / 2 + D2 ** 2 * D4 * D6 / 2 + D2 ** 2 * D5 ** 2 / 4 + D2 * D3 ** 2 * D6 / 2 + D2 * D3 * D4 * D5 + D2 * D4 ** 3 / 6 + D3 ** 3 * D5 / 6 + D3 ** 2 * D4 ** 2 / 4)
       + Mc0 * D13
       + Mcc0 * (D1 * D12 + D2 * D11 + D3 * D10 + D4 * D9 + D5 * D8 + D6 * D7)
       + Mccc0 * (D1 ** 2 * D11 / 2 + D1 * D2 * D10 + D1 * D3 * D9 + D1 * D4 * D8 + D1 * D5 * D7 + D1 * D6 ** 2 / 2 + D2 ** 2 * D9 / 2 + D2 * D3 * D8 + D2 * D4 * D7 + D2 * D5 * D6 + D3 ** 2 * D7 / 2 + D3 * D4 * D6 + D3 * D5 ** 2 / 2 + D4 ** 2 * D5 / 2)
       + Mcccc0 * (D1 ** 3 * D10 / 6 + D1 ** 2 * D2 * D9 / 2 + D1 ** 2 * D3 * D8 / 2 + D1 ** 2 * D4 * D7 / 2 + D1 ** 2 * D5 * D6 / 2 + D1 * D2 ** 2 * D8 / 2 + D1 * D2 * D3 * D7 + D1 * D2 * D4 * D6 + D1 * D2 * D5 ** 2 / 2 + D1 * D3 ** 2 * D6 / 2 + D1 * D3 * D4 * D5 + D1 * D4 ** 3 / 6 + D2 ** 3 * D7 / 6 + D2 ** 2 * D3 * D6 / 2 + D2 ** 2 * D4 * D5 / 2 + D2 * D3 ** 2 * D5 / 2 + D2 * D3 * D4 ** 2 / 2 + D3 ** 3 * D4 / 6)
       + Mccccc0 * (D1 ** 4 * D9 / 24 + D1 ** 3 * D2 * D8 / 6 + D1 ** 3 * D3 * D7 / 6 + D1 ** 3 * D4 * D6 / 6 + D1 ** 3 * D5 ** 2 / 12 + D1 ** 2 * D2 ** 2 * D7 / 4 + D1 ** 2 * D2 * D3 * D6 / 2 + D1 ** 2 * D2 * D4 * D5 / 2 + D1 ** 2 * D3 ** 2 * D5 / 4 + D1 ** 2 * D3 * D4 ** 2 / 4 + D1 * D2 ** 3 * D6 / 6 + D1 * D2 ** 2 * D3 * D5 / 2 + D1 * D2 ** 2 * D4 ** 2 / 4 + D1 * D2 * D3 ** 2 * D4 / 2 + D1 * D3 ** 4 / 24 + D2 ** 4 * D5 / 24 + D2 ** 3 * D3 * D4 / 6 + D2 ** 2 * D3 ** 3 / 12)
       + Nc0 * D12
       + Ncc0 * (D1 * D11 + D2 * D10 + D3 * D9 + D4 * D8 + D5 * D7 + D6 ** 2 / 2)
       + Nccc0 * (D1 ** 2 * D10 / 2 + D1 * D2 * D9 + D1 * D3 * D8 + D1 * D4 * D7 + D1 * D5 * D6 + D2 ** 2 * D8 / 2 + D2 * D3 * D7 + D2 * D4 * D6 + D2 * D5 ** 2 / 2 + D3 ** 2 * D6 / 2 + D3 * D4 * D5 + D4 ** 3 / 6)
       + Ncccc0 * (D1 ** 3 * D9 / 6 + D1 ** 2 * D2 * D8 / 2 + D1 ** 2 * D3 * D7 / 2 + D1 ** 2 * D4 * D6 / 2 + D1 ** 2 * D5 ** 2 / 4 + D1 * D2 ** 2 * D7 / 2 + D1 * D2 * D3 * D6 + D1 * D2 * D4 * D5 + D1 * D3 ** 2 * D5 / 2 + D1 * D3 * D4 ** 2 / 2 + D2 ** 3 * D6 / 6 + D2 ** 2 * D3 * D5 / 2 + D2 ** 2 * D4 ** 2 / 4 + D2 * D3 ** 2 * D4 / 2 + D3 ** 4 / 24)
       + Nccccc0 * (D1 ** 4 * D8 / 24 + D1 ** 3 * D2 * D7 / 6 + D1 ** 3 * D3 * D6 / 6 + D1 ** 3 * D4 * D5 / 6 + D1 ** 2 * D2 ** 2 * D6 / 4 + D1 ** 2 * D2 * D3 * D5 / 2 + D1 ** 2 * D2 * D4 ** 2 / 4 + D1 ** 2 * D3 ** 2 * D4 / 4 + D1 * D2 ** 3 * D5 / 6 + D1 * D2 ** 2 * D3 * D4 / 2 + D1 * D2 * D3 ** 3 / 6 + D2 ** 4 * D4 / 24 + D2 ** 3 * D3 ** 2 / 12)
       + Ncccccc0 * (D1 ** 5 * D7 / 120 + D1 ** 4 * D2 * D6 / 24 + D1 ** 4 * D3 * D5 / 24 + D1 ** 4 * D4 ** 2 / 48 + D1 ** 3 * D2 ** 2 * D5 / 12 + D1 ** 3 * D2 * D3 * D4 / 6 + D1 ** 3 * D3 ** 3 / 36 + D1 ** 2 * D2 ** 3 * D4 / 12 + D1 ** 2 * D2 ** 2 * D3 ** 2 / 8 + D1 * D2 ** 4 * D3 / 24 + D2 ** 6 / 720)
       + Pc0 * D11
       + Pcc0 * (D1 * D10 + D2 * D9 + D3 * D8 + D4 * D7 + D5 * D6)
       + Pccc0 * (D1 ** 2 * D9 / 2 + D1 * D2 * D8 + D1 * D3 * D7 + D1 * D4 * D6 + D1 * D5 ** 2 / 2 + D2 ** 2 * D7 / 2 + D2 * D3 * D6 + D2 * D4 * D5 + D3 ** 2 * D5 / 2 + D3 * D4 ** 2 / 2)
       + Pcccc0 * (D1 ** 3 * D8 / 6 + D1 ** 2 * D2 * D7 / 2 + D1 ** 2 * D3 * D6 / 2 + D1 ** 2 * D4 * D5 / 2 + D1 * D2 ** 2 * D6 / 2 + D1 * D2 * D3 * D5 + D1 * D2 * D4 ** 2 / 2 + D1 * D3 ** 2 * D4 / 2 + D2 ** 3 * D5 / 6 + D2 ** 2 * D3 * D4 / 2 + D2 * D3 ** 3 / 6)
       + Pccccc0 * (D1 ** 4 * D7 / 24 + D1 ** 3 * D2 * D6 / 6 + D1 ** 3 * D3 * D5 / 6 + D1 ** 3 * D4 ** 2 / 12 + D1 ** 2 * D2 ** 2 * D5 / 4 + D1 ** 2 * D2 * D3 * D4 / 2 + D1 ** 2 * D3 ** 3 / 12 + D1 * D2 ** 3 * D4 / 6 + D1 * D2 ** 2 * D3 ** 2 / 4 + D2 ** 4 * D3 / 24)
       + Pcccccc0 * (D1 ** 5 * D6 / 120 + D1 ** 4 * D2 * D5 / 24 + D1 ** 4 * D3 * D4 / 24 + D1 ** 3 * D2 ** 2 * D4 / 12 + D1 ** 3 * D2 * D3 ** 2 / 12 + D1 ** 2 * D2 ** 3 * D3 / 12 + D1 * D2 ** 5 / 120)
       + Pccccccc0 * (D1 ** 6 * D5 / 720 + D1 ** 5 * D2 * D4 / 120 + D1 ** 5 * D3 ** 2 / 240 + D1 ** 4 * D2 ** 2 * D3 / 48 + D1 ** 3 * D2 ** 4 / 144)
       + Qc0 * D10
       + Qcc0 * (D1 * D9 + D2 * D8 + D3 * D7 + D4 * D6 + D5 ** 2 / 2)
       + Qccc0 * (D1 ** 2 * D8 / 2 + D1 * D2 * D7 + D1 * D3 * D6 + D1 * D4 * D5 + D2 ** 2 * D6 / 2 + D2 * D3 * D5 + D2 * D4 ** 2 / 2 + D3 ** 2 * D4 / 2)
       + Qcccc0 * (D1 ** 3 * D7 / 6 + D1 ** 2 * D2 * D6 / 2 + D1 ** 2 * D3 * D5 / 2 + D1 ** 2 * D4 ** 2 / 4 + D1 * D2 ** 2 * D5 / 2 + D1 * D2 * D3 * D4 + D1 * D3 ** 3 / 6 + D2 ** 3 * D4 / 6 + D2 ** 2 * D3 ** 2 / 4)
       + Qccccc0 * (D1 ** 4 * D6 / 24 + D1 ** 3 * D2 * D5 / 6 + D1 ** 3 * D3 * D4 / 6 + D1 ** 2 * D2 ** 2 * D4 / 4 + D1 ** 2 * D2 * D3 ** 2 / 4 + D1 * D2 ** 3 * D3 / 6 + D2 ** 5 / 120)
       + Qcccccc0 * (D1 ** 5 * D5 / 120 + D1 ** 4 * D2 * D4 / 24 + D1 ** 4 * D3 ** 2 / 48 + D1 ** 3 * D2 ** 2 * D3 / 12 + D1 ** 2 * D2 ** 4 / 48)
       + Qccccccc0 * (D1 ** 6 * D4 / 720 + D1 ** 5 * D2 * D3 / 120 + D1 ** 4 * D2 ** 3 / 144)
       + Qcccccccc0 * (D1 ** 7 * D3 / 5040 + D1 ** 6 * D2 ** 2 / 1440)
       + Rc0 * D9
       + Rcc0 * (D1 * D8 + D2 * D7 + D3 * D6 + D4 * D5)
       + Rccc0 * (D1 ** 2 * D7 / 2 + D1 * D2 * D6 + D1 * D3 * D5 + D1 * D4 ** 2 / 2 + D2 ** 2 * D5 / 2 + D2 * D3 * D4 + D3 ** 3 / 6)
       + Rcccc0 * (D1 ** 3 * D6 / 6 + D1 ** 2 * D2 * D5 / 2 + D1 ** 2 * D3 * D4 / 2 + D1 * D2 ** 2 * D4 / 2 + D1 * D2 * D3 ** 2 / 2 + D2 ** 3 * D3 / 6)
       + Rccccc0 * (D1 ** 4 * D5 / 24 + D1 ** 3 * D2 * D4 / 6 + D1 ** 3 * D3 ** 2 / 12 + D1 ** 2 * D2 ** 2 * D3 / 4 + D1 * D2 ** 4 / 24)
       + Rcccccc0 * (D1 ** 5 * D4 / 120 + D1 ** 4 * D2 * D3 / 24 + D1 ** 3 * D2 ** 3 / 36)
       + Rccccccc0 * (D1 ** 6 * D3 / 720 + D1 ** 5 * D2 ** 2 / 240)
       + Rcccccccc0 * (D1 ** 7 * D2 / 5040)
       + Rccccccccc0 * (D1 ** 9 / 362880)
       + Sc0 * D8
       + Scc0 * (D1 * D7 + D2 * D6 + D3 * D5 + D4 ** 2 / 2)
       + Sccc0 * (D1 ** 2 * D6 / 2 + D1 * D2 * D5 + D1 * D3 * D4 + D2 ** 2 * D4 / 2 + D2 * D3 ** 2 / 2)
       + Scccc0 * (D1 ** 3 * D5 / 6 + D1 ** 2 * D2 * D4 / 2 + D1 ** 2 * D3 ** 2 / 4 + D1 * D2 ** 2 * D3 / 2 + D2 ** 4 / 24)
       + Sccccc0 * (D1 ** 4 * D4 / 24 + D1 ** 3 * D2 * D3 / 6 + D1 ** 2 * D2 ** 3 / 12)
       + Scccccc0 * (D1 ** 5 * D3 / 120 + D1 ** 4 * D2 ** 2 / 48)
       + Sccccccc0 * (D1 ** 6 * D2 / 720)
       + Scccccccc0 * (D1 ** 8 / 40320)
       + Tc0 * D7
       + Tcc0 * (D1 * D6 + D2 * D5 + D3 * D4)
       + Tccc0 * (D1 ** 2 * D5 / 2 + D1 * D2 * D4 + D1 * D3 ** 2 / 2 + D2 ** 2 * D3 / 2)
       + Tcccc0 * (D1 ** 3 * D4 / 6 + D1 ** 2 * D2 * D3 / 2 + D1 * D2 ** 3 / 6)
       + Tccccc0 * (D1 ** 4 * D3 / 24 + D1 ** 3 * D2 ** 2 / 12)
       + Tcccccc0 * (D1 ** 5 * D2 / 120)
       + Tccccccc0 * (D1 ** 7 / 5040)
       + Uc0 * D6
       + Ucc0 * (D1 * D5 + D2 * D4 + D3 ** 2 / 2)
       + Uccc0 * (D1 ** 2 * D4 / 2 + D1 * D2 * D3 + D2 ** 3 / 6)
       + Ucccc0 * (D1 ** 3 * D3 / 6 + D1 ** 2 * D2 ** 2 / 4)
       + Uccccc0 * (D1 ** 4 * D2 / 24)
       + Ucccccc0 * (D1 ** 6 / 720)
       + Vc0 * D5
       + Vcc0 * (D1 * D4 + D2 * D3)
       + Vccc0 * (D1 ** 2 * D3 / 2 + D1 * D2 ** 2 / 2)
       + Vcccc0 * (D1 ** 3 * D2 / 6)
       + Vccccc0 * (D1 ** 5 / 120)
       + Wc0 * D4
       + Wcc0 * (D1 * D3 + D2 ** 2 / 2)
       + Wccc0 * (D1 ** 2 * D2 / 2)
       + Wcccc0 * (D1 ** 4 / 24)
       + Xc0 * D3
       + Xcc0 * (D1 * D2)
       + Xccc0 * (D1 ** 3 / 6)
       + Yc0 * D2
       + Ycc0 * (D1 ** 2 / 2)
       + Zc0 * D1
       + J0) / Gp
D17 = -E18
# ---------- nineteenth order: e19 = -d18 (j^-19 coefficient comparison) ----------
# Degree rule r <= min(pos, 19-pos) per letter position pos (letter degree
# = pos in b).  Survival table (d-multisets summing to 19-pos):
#   H(pos2): H'd17 + H''(pairs17)                                  [9 terms]
#   K(pos3): K'd16 + K''(pairs16) + K3rd(triples16)                [30]
#   L(pos4): L'd15 + L''..L4th(quads15)                            [54]
#   M(pos5): M'd14 + M''..M5th(quints14)                            [70]
#   N(pos6): N'd13 + N''..N6th(sixts13) -- N7th = 0 IDENTICALLY     [71]
#   P(pos7): P'd12 + .. + P7th(septs12) -- P8th = 0 IDENTICALLY     [65]
#   Q(pos8): Q'd11 + .. + Q8th d1^7*d4/5040 + d1^6*d2*d3/720
#     + d1^5*d2^3/720 FOURTH APPEARANCE (3 d-multisets; Q8th(c0)
#     REUSED from n=16)                                            [52]
#   R(pos9): R'd10 + .. + R9th d1^8*d2/40320 SECOND APPEARANCE
#     (constant REUSED from n=18; no new R-derivative)             [41]
#   S(pos10): S'd9 + .. + S9th d1^9/362880 FIRST ALIVE             [30]
#     (S deg 10: r <= min(10, 9) = 9)
#   T(pos11): T'd8 + .. + T8th d1^8/40320 FIRST ALIVE              [22]
#   U(pos12): U'd7 + .. + U7th d1^7/5040 FIRST ALIVE               [15]
#   V(pos13): V'd6 + .. + V6th d1^6/720 FIRST ALIVE                [11]
#   W(pos14): W'd5 + .. + W5th d1^5/120 FIRST ALIVE                 [7]
#   X(pos15): X'd4 + X4th d1^4/24 FIRST ALIVE                       [5]
#   Y(pos16): Y'd3 + Y3rd d1^3/6 FIRST ALIVE                        [3]
#   Z(pos17): Z'd2 + Z'' d1^2/2 FIRST ALIVE                          [2]
#   J(pos18): J'd1 FIRST ALIVE                                      [1]
#   E(pos19): E(c0)                                                 [1]
#   (489 terms; G'd18 on the unknown side, d18 = -e19)
Jb0 = peval(pderiv(J_poly), B0)                                      # dJ/db
Zbb0 = peval(pderiv(pderiv(Z_poly)), B0)                             # d2Z/db2
Ybbb0 = peval(pderiv(pderiv(pderiv(Y_poly))), B0)                   # d3Y/db3
Xbbbb0 = peval(pderiv(pderiv(pderiv(pderiv(X_poly)))), B0)          # d4X/db4
Wbbbbb0 = peval(pderiv(pderiv(pderiv(pderiv(pderiv(W_poly))))), B0)  # d5W/db5
Vbbbbbb0 = peval(pderiv(pderiv(pderiv(pderiv(pderiv(pderiv(V_poly)))))), B0)  # d6V/db6
Ubbbbbbb0 = peval(pderiv(pderiv(pderiv(pderiv(pderiv(pderiv(pderiv(U_poly))))))), B0)  # d7U/db7
Tbbbbbbbb0 = peval(pderiv(pderiv(pderiv(pderiv(pderiv(pderiv(pderiv(pderiv(T_poly)))))))), B0)  # d8T/db8
Sbbbbbbbbb0 = peval(pderiv(pderiv(pderiv(pderiv(pderiv(pderiv(pderiv(pderiv(pderiv(S_poly))))))))), B0)  # d9S/db9
E0 = peval(E_poly, B0)
Jc0 = Jb0 * (D(-1) / ALPHA)               # J'(c0)  = -J_b/alpha
Zcc0 = Zbb0 / (ALPHA * ALPHA)             # Z''(c0) = Z_bb/alpha^2
Yccc0 = -Ybbb0 / (ALPHA ** 3)             # Y3rd(c0) = -Y_bbb/alpha^3
Xcccc0 = Xbbbb0 / (ALPHA ** 4)            # X4th(c0) = X_bbbb/alpha^4
Wccccc0 = -Wbbbbb0 / (ALPHA ** 5)         # W5th(c0) = -W_bbbbb/alpha^5
Vcccccc0 = Vbbbbbb0 / (ALPHA ** 6)        # V6th(c0) = V_bbbbbb/alpha^6
Uccccccc0 = -Ubbbbbbb0 / (ALPHA ** 7)     # U7th(c0) = -U_bbbbbbb/alpha^7
Tcccccccc0 = Tbbbbbbbb0 / (ALPHA ** 8)    # T8th(c0) = T_bbbbbbbb/alpha^8
Sccccccccc0 = -Sbbbbbbbbb0 / (ALPHA ** 9)  # S9th(c0) = -S_bbbbbbbbb/alpha^9
# (R9th(c0) = Rccccccccc0 is REUSED from the eighteenth-order block;
#  Q8th(c0) = Qcccccccc0 is REUSED from the sixteenth-order block;
#  P8th = 0 and N7th = 0 identically continue)
E19 = (Hc0 * D17
       + Hcc0 * (D1 * D16 + D2 * D15 + D3 * D14 + D4 * D13 + D5 * D12 + D6 * D11 + D7 * D10 + D8 * D9)
       + Kc0 * D16
       + Kcc0 * (D1 * D15 + D2 * D14 + D3 * D13 + D4 * D12 + D5 * D11 + D6 * D10 + D7 * D9 + D8 ** 2 / 2)
       + Kccc0 * (D1 ** 2 * D14 / 2 + D1 * D2 * D13 + D1 * D3 * D12 + D1 * D4 * D11 + D1 * D5 * D10 + D1 * D6 * D9 + D1 * D7 * D8 + D2 ** 2 * D12 / 2 + D2 * D3 * D11 + D2 * D4 * D10 + D2 * D5 * D9 + D2 * D6 * D8 + D2 * D7 ** 2 / 2 + D3 ** 2 * D10 / 2 + D3 * D4 * D9 + D3 * D5 * D8 + D3 * D6 * D7 + D4 ** 2 * D8 / 2 + D4 * D5 * D7 + D4 * D6 ** 2 / 2 + D5 ** 2 * D6 / 2)
       + Lc0 * D15
       + Lcc0 * (D1 * D14 + D2 * D13 + D3 * D12 + D4 * D11 + D5 * D10 + D6 * D9 + D7 * D8)
       + Lccc0 * (D1 ** 2 * D13 / 2 + D1 * D2 * D12 + D1 * D3 * D11 + D1 * D4 * D10 + D1 * D5 * D9 + D1 * D6 * D8 + D1 * D7 ** 2 / 2 + D2 ** 2 * D11 / 2 + D2 * D3 * D10 + D2 * D4 * D9 + D2 * D5 * D8 + D2 * D6 * D7 + D3 ** 2 * D9 / 2 + D3 * D4 * D8 + D3 * D5 * D7 + D3 * D6 ** 2 / 2 + D4 ** 2 * D7 / 2 + D4 * D5 * D6 + D5 ** 3 / 6)
       + Lcccc0 * (D1 ** 3 * D12 / 6 + D1 ** 2 * D2 * D11 / 2 + D1 ** 2 * D3 * D10 / 2 + D1 ** 2 * D4 * D9 / 2 + D1 ** 2 * D5 * D8 / 2 + D1 ** 2 * D6 * D7 / 2 + D1 * D2 ** 2 * D10 / 2 + D1 * D2 * D3 * D9 + D1 * D2 * D4 * D8 + D1 * D2 * D5 * D7 + D1 * D2 * D6 ** 2 / 2 + D1 * D3 ** 2 * D8 / 2 + D1 * D3 * D4 * D7 + D1 * D3 * D5 * D6 + D1 * D4 ** 2 * D6 / 2 + D1 * D4 * D5 ** 2 / 2 + D2 ** 3 * D9 / 6 + D2 ** 2 * D3 * D8 / 2 + D2 ** 2 * D4 * D7 / 2 + D2 ** 2 * D5 * D6 / 2 + D2 * D3 ** 2 * D7 / 2 + D2 * D3 * D4 * D6 + D2 * D3 * D5 ** 2 / 2 + D2 * D4 ** 2 * D5 / 2 + D3 ** 3 * D6 / 6 + D3 ** 2 * D4 * D5 / 2 + D3 * D4 ** 3 / 6)
       + Mc0 * D14
       + Mcc0 * (D1 * D13 + D2 * D12 + D3 * D11 + D4 * D10 + D5 * D9 + D6 * D8 + D7 ** 2 / 2)
       + Mccc0 * (D1 ** 2 * D12 / 2 + D1 * D2 * D11 + D1 * D3 * D10 + D1 * D4 * D9 + D1 * D5 * D8 + D1 * D6 * D7 + D2 ** 2 * D10 / 2 + D2 * D3 * D9 + D2 * D4 * D8 + D2 * D5 * D7 + D2 * D6 ** 2 / 2 + D3 ** 2 * D8 / 2 + D3 * D4 * D7 + D3 * D5 * D6 + D4 ** 2 * D6 / 2 + D4 * D5 ** 2 / 2)
       + Mcccc0 * (D1 ** 3 * D11 / 6 + D1 ** 2 * D2 * D10 / 2 + D1 ** 2 * D3 * D9 / 2 + D1 ** 2 * D4 * D8 / 2 + D1 ** 2 * D5 * D7 / 2 + D1 ** 2 * D6 ** 2 / 4 + D1 * D2 ** 2 * D9 / 2 + D1 * D2 * D3 * D8 + D1 * D2 * D4 * D7 + D1 * D2 * D5 * D6 + D1 * D3 ** 2 * D7 / 2 + D1 * D3 * D4 * D6 + D1 * D3 * D5 ** 2 / 2 + D1 * D4 ** 2 * D5 / 2 + D2 ** 3 * D8 / 6 + D2 ** 2 * D3 * D7 / 2 + D2 ** 2 * D4 * D6 / 2 + D2 ** 2 * D5 ** 2 / 4 + D2 * D3 ** 2 * D6 / 2 + D2 * D3 * D4 * D5 + D2 * D4 ** 3 / 6 + D3 ** 3 * D5 / 6 + D3 ** 2 * D4 ** 2 / 4)
       + Mccccc0 * (D1 ** 4 * D10 / 24 + D1 ** 3 * D2 * D9 / 6 + D1 ** 3 * D3 * D8 / 6 + D1 ** 3 * D4 * D7 / 6 + D1 ** 3 * D5 * D6 / 6 + D1 ** 2 * D2 ** 2 * D8 / 4 + D1 ** 2 * D2 * D3 * D7 / 2 + D1 ** 2 * D2 * D4 * D6 / 2 + D1 ** 2 * D2 * D5 ** 2 / 4 + D1 ** 2 * D3 ** 2 * D6 / 4 + D1 ** 2 * D3 * D4 * D5 / 2 + D1 ** 2 * D4 ** 3 / 12 + D1 * D2 ** 3 * D7 / 6 + D1 * D2 ** 2 * D3 * D6 / 2 + D1 * D2 ** 2 * D4 * D5 / 2 + D1 * D2 * D3 ** 2 * D5 / 2 + D1 * D2 * D3 * D4 ** 2 / 2 + D1 * D3 ** 3 * D4 / 6 + D2 ** 4 * D6 / 24 + D2 ** 3 * D3 * D5 / 6 + D2 ** 3 * D4 ** 2 / 12 + D2 ** 2 * D3 ** 2 * D4 / 4 + D2 * D3 ** 4 / 24)
       + Nc0 * D13
       + Ncc0 * (D1 * D12 + D2 * D11 + D3 * D10 + D4 * D9 + D5 * D8 + D6 * D7)
       + Nccc0 * (D1 ** 2 * D11 / 2 + D1 * D2 * D10 + D1 * D3 * D9 + D1 * D4 * D8 + D1 * D5 * D7 + D1 * D6 ** 2 / 2 + D2 ** 2 * D9 / 2 + D2 * D3 * D8 + D2 * D4 * D7 + D2 * D5 * D6 + D3 ** 2 * D7 / 2 + D3 * D4 * D6 + D3 * D5 ** 2 / 2 + D4 ** 2 * D5 / 2)
       + Ncccc0 * (D1 ** 3 * D10 / 6 + D1 ** 2 * D2 * D9 / 2 + D1 ** 2 * D3 * D8 / 2 + D1 ** 2 * D4 * D7 / 2 + D1 ** 2 * D5 * D6 / 2 + D1 * D2 ** 2 * D8 / 2 + D1 * D2 * D3 * D7 + D1 * D2 * D4 * D6 + D1 * D2 * D5 ** 2 / 2 + D1 * D3 ** 2 * D6 / 2 + D1 * D3 * D4 * D5 + D1 * D4 ** 3 / 6 + D2 ** 3 * D7 / 6 + D2 ** 2 * D3 * D6 / 2 + D2 ** 2 * D4 * D5 / 2 + D2 * D3 ** 2 * D5 / 2 + D2 * D3 * D4 ** 2 / 2 + D3 ** 3 * D4 / 6)
       + Nccccc0 * (D1 ** 4 * D9 / 24 + D1 ** 3 * D2 * D8 / 6 + D1 ** 3 * D3 * D7 / 6 + D1 ** 3 * D4 * D6 / 6 + D1 ** 3 * D5 ** 2 / 12 + D1 ** 2 * D2 ** 2 * D7 / 4 + D1 ** 2 * D2 * D3 * D6 / 2 + D1 ** 2 * D2 * D4 * D5 / 2 + D1 ** 2 * D3 ** 2 * D5 / 4 + D1 ** 2 * D3 * D4 ** 2 / 4 + D1 * D2 ** 3 * D6 / 6 + D1 * D2 ** 2 * D3 * D5 / 2 + D1 * D2 ** 2 * D4 ** 2 / 4 + D1 * D2 * D3 ** 2 * D4 / 2 + D1 * D3 ** 4 / 24 + D2 ** 4 * D5 / 24 + D2 ** 3 * D3 * D4 / 6 + D2 ** 2 * D3 ** 3 / 12)
       + Ncccccc0 * (D1 ** 5 * D8 / 120 + D1 ** 4 * D2 * D7 / 24 + D1 ** 4 * D3 * D6 / 24 + D1 ** 4 * D4 * D5 / 24 + D1 ** 3 * D2 ** 2 * D6 / 12 + D1 ** 3 * D2 * D3 * D5 / 6 + D1 ** 3 * D2 * D4 ** 2 / 12 + D1 ** 3 * D3 ** 2 * D4 / 12 + D1 ** 2 * D2 ** 3 * D5 / 12 + D1 ** 2 * D2 ** 2 * D3 * D4 / 4 + D1 ** 2 * D2 * D3 ** 3 / 12 + D1 * D2 ** 4 * D4 / 24 + D1 * D2 ** 3 * D3 ** 2 / 12 + D2 ** 5 * D3 / 120)
       + Pc0 * D12
       + Pcc0 * (D1 * D11 + D2 * D10 + D3 * D9 + D4 * D8 + D5 * D7 + D6 ** 2 / 2)
       + Pccc0 * (D1 ** 2 * D10 / 2 + D1 * D2 * D9 + D1 * D3 * D8 + D1 * D4 * D7 + D1 * D5 * D6 + D2 ** 2 * D8 / 2 + D2 * D3 * D7 + D2 * D4 * D6 + D2 * D5 ** 2 / 2 + D3 ** 2 * D6 / 2 + D3 * D4 * D5 + D4 ** 3 / 6)
       + Pcccc0 * (D1 ** 3 * D9 / 6 + D1 ** 2 * D2 * D8 / 2 + D1 ** 2 * D3 * D7 / 2 + D1 ** 2 * D4 * D6 / 2 + D1 ** 2 * D5 ** 2 / 4 + D1 * D2 ** 2 * D7 / 2 + D1 * D2 * D3 * D6 + D1 * D2 * D4 * D5 + D1 * D3 ** 2 * D5 / 2 + D1 * D3 * D4 ** 2 / 2 + D2 ** 3 * D6 / 6 + D2 ** 2 * D3 * D5 / 2 + D2 ** 2 * D4 ** 2 / 4 + D2 * D3 ** 2 * D4 / 2 + D3 ** 4 / 24)
       + Pccccc0 * (D1 ** 4 * D8 / 24 + D1 ** 3 * D2 * D7 / 6 + D1 ** 3 * D3 * D6 / 6 + D1 ** 3 * D4 * D5 / 6 + D1 ** 2 * D2 ** 2 * D6 / 4 + D1 ** 2 * D2 * D3 * D5 / 2 + D1 ** 2 * D2 * D4 ** 2 / 4 + D1 ** 2 * D3 ** 2 * D4 / 4 + D1 * D2 ** 3 * D5 / 6 + D1 * D2 ** 2 * D3 * D4 / 2 + D1 * D2 * D3 ** 3 / 6 + D2 ** 4 * D4 / 24 + D2 ** 3 * D3 ** 2 / 12)
       + Pcccccc0 * (D1 ** 5 * D7 / 120 + D1 ** 4 * D2 * D6 / 24 + D1 ** 4 * D3 * D5 / 24 + D1 ** 4 * D4 ** 2 / 48 + D1 ** 3 * D2 ** 2 * D5 / 12 + D1 ** 3 * D2 * D3 * D4 / 6 + D1 ** 3 * D3 ** 3 / 36 + D1 ** 2 * D2 ** 3 * D4 / 12 + D1 ** 2 * D2 ** 2 * D3 ** 2 / 8 + D1 * D2 ** 4 * D3 / 24 + D2 ** 6 / 720)
       + Pccccccc0 * (D1 ** 6 * D6 / 720 + D1 ** 5 * D2 * D5 / 120 + D1 ** 5 * D3 * D4 / 120 + D1 ** 4 * D2 ** 2 * D4 / 48 + D1 ** 4 * D2 * D3 ** 2 / 48 + D1 ** 3 * D2 ** 3 * D3 / 36 + D1 ** 2 * D2 ** 5 / 240)
       + Qc0 * D11
       + Qcc0 * (D1 * D10 + D2 * D9 + D3 * D8 + D4 * D7 + D5 * D6)
       + Qccc0 * (D1 ** 2 * D9 / 2 + D1 * D2 * D8 + D1 * D3 * D7 + D1 * D4 * D6 + D1 * D5 ** 2 / 2 + D2 ** 2 * D7 / 2 + D2 * D3 * D6 + D2 * D4 * D5 + D3 ** 2 * D5 / 2 + D3 * D4 ** 2 / 2)
       + Qcccc0 * (D1 ** 3 * D8 / 6 + D1 ** 2 * D2 * D7 / 2 + D1 ** 2 * D3 * D6 / 2 + D1 ** 2 * D4 * D5 / 2 + D1 * D2 ** 2 * D6 / 2 + D1 * D2 * D3 * D5 + D1 * D2 * D4 ** 2 / 2 + D1 * D3 ** 2 * D4 / 2 + D2 ** 3 * D5 / 6 + D2 ** 2 * D3 * D4 / 2 + D2 * D3 ** 3 / 6)
       + Qccccc0 * (D1 ** 4 * D7 / 24 + D1 ** 3 * D2 * D6 / 6 + D1 ** 3 * D3 * D5 / 6 + D1 ** 3 * D4 ** 2 / 12 + D1 ** 2 * D2 ** 2 * D5 / 4 + D1 ** 2 * D2 * D3 * D4 / 2 + D1 ** 2 * D3 ** 3 / 12 + D1 * D2 ** 3 * D4 / 6 + D1 * D2 ** 2 * D3 ** 2 / 4 + D2 ** 4 * D3 / 24)
       + Qcccccc0 * (D1 ** 5 * D6 / 120 + D1 ** 4 * D2 * D5 / 24 + D1 ** 4 * D3 * D4 / 24 + D1 ** 3 * D2 ** 2 * D4 / 12 + D1 ** 3 * D2 * D3 ** 2 / 12 + D1 ** 2 * D2 ** 3 * D3 / 12 + D1 * D2 ** 5 / 120)
       + Qccccccc0 * (D1 ** 6 * D5 / 720 + D1 ** 5 * D2 * D4 / 120 + D1 ** 5 * D3 ** 2 / 240 + D1 ** 4 * D2 ** 2 * D3 / 48 + D1 ** 3 * D2 ** 4 / 144)
       + Qcccccccc0 * (D1 ** 7 * D4 / 5040 + D1 ** 6 * D2 * D3 / 720 + D1 ** 5 * D2 ** 3 / 720)
       + Rc0 * D10
       + Rcc0 * (D1 * D9 + D2 * D8 + D3 * D7 + D4 * D6 + D5 ** 2 / 2)
       + Rccc0 * (D1 ** 2 * D8 / 2 + D1 * D2 * D7 + D1 * D3 * D6 + D1 * D4 * D5 + D2 ** 2 * D6 / 2 + D2 * D3 * D5 + D2 * D4 ** 2 / 2 + D3 ** 2 * D4 / 2)
       + Rcccc0 * (D1 ** 3 * D7 / 6 + D1 ** 2 * D2 * D6 / 2 + D1 ** 2 * D3 * D5 / 2 + D1 ** 2 * D4 ** 2 / 4 + D1 * D2 ** 2 * D5 / 2 + D1 * D2 * D3 * D4 + D1 * D3 ** 3 / 6 + D2 ** 3 * D4 / 6 + D2 ** 2 * D3 ** 2 / 4)
       + Rccccc0 * (D1 ** 4 * D6 / 24 + D1 ** 3 * D2 * D5 / 6 + D1 ** 3 * D3 * D4 / 6 + D1 ** 2 * D2 ** 2 * D4 / 4 + D1 ** 2 * D2 * D3 ** 2 / 4 + D1 * D2 ** 3 * D3 / 6 + D2 ** 5 / 120)
       + Rcccccc0 * (D1 ** 5 * D5 / 120 + D1 ** 4 * D2 * D4 / 24 + D1 ** 4 * D3 ** 2 / 48 + D1 ** 3 * D2 ** 2 * D3 / 12 + D1 ** 2 * D2 ** 4 / 48)
       + Rccccccc0 * (D1 ** 6 * D4 / 720 + D1 ** 5 * D2 * D3 / 120 + D1 ** 4 * D2 ** 3 / 144)
       + Rcccccccc0 * (D1 ** 7 * D3 / 5040 + D1 ** 6 * D2 ** 2 / 1440)
       + Rccccccccc0 * (D1 ** 8 * D2 / 40320)
       + Sc0 * D9
       + Scc0 * (D1 * D8 + D2 * D7 + D3 * D6 + D4 * D5)
       + Sccc0 * (D1 ** 2 * D7 / 2 + D1 * D2 * D6 + D1 * D3 * D5 + D1 * D4 ** 2 / 2 + D2 ** 2 * D5 / 2 + D2 * D3 * D4 + D3 ** 3 / 6)
       + Scccc0 * (D1 ** 3 * D6 / 6 + D1 ** 2 * D2 * D5 / 2 + D1 ** 2 * D3 * D4 / 2 + D1 * D2 ** 2 * D4 / 2 + D1 * D2 * D3 ** 2 / 2 + D2 ** 3 * D3 / 6)
       + Sccccc0 * (D1 ** 4 * D5 / 24 + D1 ** 3 * D2 * D4 / 6 + D1 ** 3 * D3 ** 2 / 12 + D1 ** 2 * D2 ** 2 * D3 / 4 + D1 * D2 ** 4 / 24)
       + Scccccc0 * (D1 ** 5 * D4 / 120 + D1 ** 4 * D2 * D3 / 24 + D1 ** 3 * D2 ** 3 / 36)
       + Sccccccc0 * (D1 ** 6 * D3 / 720 + D1 ** 5 * D2 ** 2 / 240)
       + Scccccccc0 * (D1 ** 7 * D2 / 5040)
       + Sccccccccc0 * (D1 ** 9 / 362880)
       + Tc0 * D8
       + Tcc0 * (D1 * D7 + D2 * D6 + D3 * D5 + D4 ** 2 / 2)
       + Tccc0 * (D1 ** 2 * D6 / 2 + D1 * D2 * D5 + D1 * D3 * D4 + D2 ** 2 * D4 / 2 + D2 * D3 ** 2 / 2)
       + Tcccc0 * (D1 ** 3 * D5 / 6 + D1 ** 2 * D2 * D4 / 2 + D1 ** 2 * D3 ** 2 / 4 + D1 * D2 ** 2 * D3 / 2 + D2 ** 4 / 24)
       + Tccccc0 * (D1 ** 4 * D4 / 24 + D1 ** 3 * D2 * D3 / 6 + D1 ** 2 * D2 ** 3 / 12)
       + Tcccccc0 * (D1 ** 5 * D3 / 120 + D1 ** 4 * D2 ** 2 / 48)
       + Tccccccc0 * (D1 ** 6 * D2 / 720)
       + Tcccccccc0 * (D1 ** 8 / 40320)
       + Uc0 * D7
       + Ucc0 * (D1 * D6 + D2 * D5 + D3 * D4)
       + Uccc0 * (D1 ** 2 * D5 / 2 + D1 * D2 * D4 + D1 * D3 ** 2 / 2 + D2 ** 2 * D3 / 2)
       + Ucccc0 * (D1 ** 3 * D4 / 6 + D1 ** 2 * D2 * D3 / 2 + D1 * D2 ** 3 / 6)
       + Uccccc0 * (D1 ** 4 * D3 / 24 + D1 ** 3 * D2 ** 2 / 12)
       + Ucccccc0 * (D1 ** 5 * D2 / 120)
       + Uccccccc0 * (D1 ** 7 / 5040)
       + Vc0 * D6
       + Vcc0 * (D1 * D5 + D2 * D4 + D3 ** 2 / 2)
       + Vccc0 * (D1 ** 2 * D4 / 2 + D1 * D2 * D3 + D2 ** 3 / 6)
       + Vcccc0 * (D1 ** 3 * D3 / 6 + D1 ** 2 * D2 ** 2 / 4)
       + Vccccc0 * (D1 ** 4 * D2 / 24)
       + Vcccccc0 * (D1 ** 6 / 720)
       + Wc0 * D5
       + Wcc0 * (D1 * D4 + D2 * D3)
       + Wccc0 * (D1 ** 2 * D3 / 2 + D1 * D2 ** 2 / 2)
       + Wcccc0 * (D1 ** 3 * D2 / 6)
       + Wccccc0 * (D1 ** 5 / 120)
       + Xc0 * D4
       + Xcc0 * (D1 * D3 + D2 ** 2 / 2)
       + Xccc0 * (D1 ** 2 * D2 / 2)
       + Xcccc0 * (D1 ** 4 / 24)
       + Yc0 * D3
       + Ycc0 * (D1 * D2)
       + Yccc0 * (D1 ** 3 / 6)
       + Zc0 * D2
       + Zcc0 * (D1 ** 2 / 2)
       + Jc0 * D1
       + E0) / Gp
D18 = -E19

# K2764 published 60-digit regression targets (outputs/e4fourth-run1.txt)
K2764_L0 = D("-0.4235435496789339291618521625100767324675939881088608")
K2764_Hc0 = D("0.10980022525777598164920614144038803442453603376909453")
K2764_Hcc0 = D("0.03670870846319728620480172281827977038260562250653183")
K2764_Kc0 = D("-0.1298971062027692684952237046969015218599991338847331")
K2764_E4 = D("1.93575851883326132875862449792428372748912616553936551")
# K2765 published 60-digit regression targets (outputs/e5fifth-run1.txt)
K2765_M0 = D("0.80029108750687785034437112478574151691699946881235852")
K2765_Kcc0 = D("-0.1077577687989616623405682047459905348147009247859153")
K2765_Lc0 = D("0.10195686687661557083613560959641467884468381582782904")
K2765_N0 = D("-1.4150095957673554532529885945763765858635221996160303")
K2765_Kccc0 = D("-0.0265180172605698175420762556953519729033034965221193")
K2765_Lcc0 = D("0.21509510880626354261655238266707529511037942062407999")
K2765_Mc0 = D("0.03668243311531511096119313176133968624243222311399713")
K2765_E5 = D("-3.1300811251019384960442384532284390890981282987576949")
K2765_E6 = D("5.33786813822061014871079799263873245415174504251404361")
# K2766 published 60-digit regression targets (outputs/e7seventh-run1.txt)
K2766_P0 = D("2.39718005679289147336101254750057119351218402562852527")
K2766_Lccc0 = D("0.11621605293698401468087478187582222340374356622770146")
K2766_Mcc0 = D("-0.3382646942880136846483750298700032471674536111515672")
K2766_Nc0 = D("-0.3995671458673406574966247682021774387247943268868787")
K2766_E7 = D("-9.4721275002799825549678590604182858140600946926051242")
# K2767 published 60-digit regression targets (outputs/e8eighth-run1.txt)
K2767_Q0 = D("-3.9403035055279107996743394813511484931381374485503005")
K2767_Lcccc0 = D("0.02499893549435634396925982792781542416661088799164149")
K2767_Mccc0 = D("-0.3192282414072648767644707382445369729600998400675991")
K2767_Ncc0 = D("0.40442150076835645166116007868179036512288240917836083")
K2767_Pc0 = D("1.18466494102686741322357835706309674612850283233600726")
K2767_E8 = D("17.3258085787445917024710473426541159195191519249943892")
# K2768 published 60-digit regression targets (e9ninth kit output)
K2768_R0 = D("6.33117223537960476137602740807334010953319196555238853")
K2768_Mcccc0 = D("-0.1454608331492488622143036449467133857027545631514130")
K2768_Nccc0 = D("0.68217451615726763602365858801434744939297243020900308")
K2768_Pcc0 = D("-0.2318673469123754138873622260026732561308007544009426")
K2768_Qc0 = D("-2.7272333716754472542847428814932518213778328985488946")
K2768_E9 = D("-32.450494479133386159755167651777564972782722396265358")
# K2769 published 60-digit regression targets (e10tenth kit output)
K2769_S0 = D("-9.9915117967707354243384170570163832323338968452622312")
K2769_Mccccc0 = D("-0.0288721065813126278104346580358403921730323878390741")
K2769_Ncccc0 = D("0.50569672258688399040590791520719087873929942313658004")
K2769_Pccc0 = D("-1.1957193543439807387320408727435900302452599575957971")
K2769_Qcc0 = D("-0.5718704713902530969331169846463070061478520013372541")
K2769_Rc0 = D("5.58202733038034544605660961253552194215804343211574585")
K2769_E10 = D("61.9392982226351660779724101262132391415282797619140187")
# K2771 published 60-digit regression targets (e11eleventh kit output)
K2771_T0 = D("15.5367360038642821971467887646997645001445579510324797")
K2771_Nccccc0 = D("0.20915500025962792669653086877535881106775636155198043")
K2771_Pcccc0 = D("-1.3401432559125737147069169221513649288421595439487125")
K2771_Qccc0 = D("1.66775135627528292170488010045783500490046583428885868")
K2771_Rcc0 = D("2.78815812818732204357156670852228873140357121563343486")
K2771_Sc0 = D("-10.649513607029547180160331206365616909036107776407910")
K2771_E11 = D("-120.06473735121168551858538816266609730416048102406263")
# K2772 published 60-digit regression targets (prec130 e12twelfth kit output)
K2772_U0 = D("-23.858112880117482771262010034912596005076536731442026")
K2772_Ncccccc0 = D("0.03922742843630979906956297895221462313075497811945460")
K2772_Pccccc0 = D("-0.8770345204878979593604057075878813904193635479359190")
K2772_Qcccc0 = D("2.92916133243086489346340301932564035410050985853290192")
K2772_Rccc0 = D("-1.4505228513674481715940549553442829843536138244438879")
K2772_Scc0 = D("-7.8905053060615660693749048528719569792287442743873173")
K2772_Tc0 = D("19.3673264901363371475282424618629081071544219973126068")
K2772_E12 = D("235.739993472600993427393588806846992957136590880136802")
# K2773 published 60-digit regression targets (prec130 e13thirteenth kit output)
K2773_V0 = D("36.2365452520202465055783838623289382904807906726490196")
K2773_Uc0 = D("-33.997291860472571351460364816399428942842661742650041")
K2773_Tcc0 = D("18.5495762836443053008145488749442116671553119239285553")
K2773_Sccc0 = D("-1.1057788147251161971750332203185319325277778959146279")
K2773_Rcccc0 = D("-5.3804237371452427628605836397072594948824159548779609")
K2773_Qccccc0 = D("2.75397526480700617199917802710246755296869970334385926")
K2773_Pcccccc0 = D("-0.3396365618284616221967012461919271105322624024582316")
K2773_E13 = D("-467.89439837484309316866589666831911899995028125866624")
# K2774 published 60-digit regression targets (prec130 e14fourteenth kit output)
K2774_W0 = D("-54.498387910146129859942341365435085243243504252250333")
K2774_Vc0 = D("58.0506891291040395065449062501348736246413981806562328")
K2774_Ucc0 = D("-39.458074159162950246011437191943336856205347209165889")
K2774_Tccc0 = D("9.69370387951446906281051834948349725589746249912032035")
K2774_Scccc0 = D("7.99254941442265332865514121154278197677363496147212365")
K2774_Rccccc0 = D("-7.0910096696040154117202116450218700308800373409675658")
K2774_Qcccccc0 = D("1.66385600243535926862955038702603946300640848052672286")
K2774_Pccccccc0 = D("-0.0609056866695983282959220933885920503146078504826148")
K2774_E14 = D("937.295045840953819643834958076060950948598747259090230")
# K2775 published 60-digit regression targets (prec130 e15fifteenth kit output)
K2775_X0 = D("81.2260963097941924854280581554044552056915651593398765")
K2775_Wc0 = D("-96.910751815873227168723973965629556705944190635850588")
K2775_Vcc0 = D("78.6546712999929597692883235080849976863243844926701984")
K2775_Uccc0 = D("-31.956162739472819081718943402289416543677908585826196")
K2775_Tcccc0 = D("-7.7135151948000309600949422757873803859107132848383164")
K2775_Sccccc0 = D("15.5057894581135893856860348041637928045426749107380879")
K2775_Rcccccc0 = D("-6.0144648174183729526152362026441864241695346256593406")
K2775_Qccccccc0 = D("0.61260693152901481433752258835395706638034463645654241")
K2775_E15 = D("-1892.6669678060564502447955897048963883372200611341461")
# K2776 published 60-digit regression targets (prec130 e16sixteenth kit output)
K2776_Y0 = D("-120.03864596218561176778195020172740998550009491898312")
K2776_Xc0 = D("158.732305461140900418430740962325876904602914797835380")
K2776_Wcc0 = D("-149.61433073606127273854775000184828177558911345184529")
K2776_Vccc0 = D("82.8768699841369915443207300701445980596539241479238245")
K2776_Ucccc0 = D("-4.2378162835121556321558815835059663176809579048848495")
K2776_Tccccc0 = D("-28.766325951000984619428254940362052703937074750111620")
K2776_Scccccc0 = D("17.6830555389230218350059546872660935655163218207197733")
K2776_Rccccccc0 = D("-3.4263388327971448381758263828130802174721498988833460")
K2776_Qcccccccc0 = D("0.10563795474618035091002840493783721634411330654462609")
K2776_E16 = D("3848.58003624785041843764318671641037384077628594471739")
# K2777 published 60-digit regression targets (prec130 e17seventeenth kit output)
K2777_Z0 = D("175.957787597767389783728637363332439461170194152518802")
K2777_Yc0 = D("-255.72393626708773036242515270935761170893757335901233")
K2777_Xcc0 = D("274.496887800168344989018633982752329435644180150862034")
K2777_Wccc0 = D("-190.65071450319275698408855597532001328313591123894026")
K2777_Vcccc0 = D("49.3027223014426686188984465266169070645153325100768855")
K2777_Uccccc0 = D("42.7797830518974673485801415121462706450689913625315515")
K2777_Tcccccc0 = D("-44.132104158501684600869477582831394622454891415419780")
K2777_Sccccccc0 = D("13.9653571527081158255018791389952885087623622698791838")
K2777_Rcccccccc0 = D("-1.2085495928830222688743013272772532843363039032586000")
K2777_E17 = D("-7873.9603652101009731537661135035012597510139512746425")
# K2788 published 60-digit regression targets (prec130 e18eighteenth kit output)
K2788_J0 = D("-255.87481778699913400554946554508196363968728161257399")
K2788_Zc0 = D("405.946926550157950665365844861767855622490323282231230")
K2788_Ycc0 = D("-489.11694658074113877394347578192884756816062063114016")
K2788_Xccc0 = D("406.616693790605166275103211241368006276703271412255220")
K2788_Wcccc0 = D("-175.12900401090959238002858380519690343151900252882620")
K2788_Vccccc0 = D("-38.038632724447314259268229736555671146946728091675081")
K2788_Ucccccc0 = D("94.6460863110944853863287788575255079915036427377672539")
K2788_Tccccccc0 = D("-45.908372895875155649390486880304743207318155144266898")
K2788_Scccccccc0 = D("7.58119651556507731372524684794398859321887176355070494")
K2788_Rccccccccc0 = D("-0.2007161063432430791833693358562139280701531410736950")
K2788_E18 = D("16197.6277802499517237014378115241202135124721074957538")


def GHKLM(b):
    """G(b), H(b), K(b), L(b), M(b) via the closed formulas (independent of
    the polynomial path)."""
    p1v = TAU * (b + 2)
    q1v = TAU * (b + half)
    p2v = TAU * (b * b + 2 * b)
    q2v = TAU * (b * b + b * half)
    p3v = TAU * (b ** 3 + 2 * b * b)
    q3v = TAU * (b ** 3 + b * b * half)
    p4v = TAU * (b ** 4 + 2 * b ** 3)
    q4v = TAU * (b ** 4 + b ** 3 * half)
    p5v = TAU * (b ** 5 + 2 * b ** 4)
    q5v = TAU * (b ** 5 + b ** 4 * half)
    r1v = 2 * TAU
    r2v = 2 * TAU * b
    r3v = 2 * TAU * b * b
    r4v = 2 * TAU * b ** 3
    r5v = 2 * TAU * b ** 4
    X1 = cosA * p1v
    Y1 = cosB * q1v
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
    G = SQ2 * half * r1v + 2 * (sinA * cosB * q1v + cosA * sinB * p1v)
    H = SQ2 * half * (r2v - r1v * r1v * half) + 2 * (sinA * Y2 + X1 * Y1 + X2 * sinB)
    K = SQ2 * half * (r3v - r1v * r2v - r1v ** 3 / 6) + 2 * (sinA * Y3 + X1 * Y2 + X2 * Y1 + X3 * sinB)
    L = SQ2 * half * (r4v - r1v * r3v - r2v * r2v * half - r1v * r1v * r2v * half + r1v ** 4 / 24) \
        + 2 * (sinA * Y4 + X1 * Y3 + X2 * Y2 + X3 * Y1 + X4 * sinB)
    M = SQ2 * half * (r5v - r1v * r4v - r2v * r3v
                      - r1v * r1v * r3v * half - r1v * r2v * r2v * half
                      + r1v ** 3 * r2v / 6 + r1v ** 5 / 120) \
        + 2 * (sinA * Y5 + X1 * Y4 + X2 * Y3 + X3 * Y2 + X4 * Y1 + X5 * sinB)
    p6v = TAU * (b ** 6 + 2 * b ** 5)
    q6v = TAU * (b ** 6 + b ** 5 * half)
    r6v = 2 * TAU * b ** 5
    X6 = cosA * p6v - sinA * (p1v * p5v + p2v * p4v + p3v * p3v * half) \
        - cosA * (p1v * p1v * p4v * half + p1v * p2v * p3v + p2v ** 3 / 6) \
        + sinA * (p1v ** 3 * p3v / 6 + p1v * p1v * p2v * p2v / 4) \
        + cosA * p1v ** 4 * p2v / 24 - sinA * p1v ** 6 / 720
    Y6 = cosB * q6v - sinB * (q1v * q5v + q2v * q4v + q3v * q3v * half) \
        - cosB * (q1v * q1v * q4v * half + q1v * q2v * q3v + q2v ** 3 / 6) \
        + sinB * (q1v ** 3 * q3v / 6 + q1v * q1v * q2v * q2v / 4) \
        + cosB * q1v ** 4 * q2v / 24 - sinB * q1v ** 6 / 720
    N = SQ2 * half * (r6v - r1v * r5v - r2v * r4v - r3v * r3v * half
                      - r1v * r1v * r4v * half - r1v * r2v * r3v
                      - r2v ** 3 / 6 + r1v ** 3 * r3v / 6
                      + r1v * r1v * r2v * r2v / 4 + r1v ** 4 * r2v / 24
                      - r1v ** 6 / 720) \
        + 2 * (sinA * Y6 + X1 * Y5 + X2 * Y4 + X3 * Y3 + X4 * Y2
               + X5 * Y1 + X6 * sinB)
    p7v = TAU * (b ** 7 + 2 * b ** 6)
    q7v = TAU * (b ** 7 + b ** 6 * half)
    r7v = 2 * TAU * b ** 6
    X7 = sinA * (-(p1v * p6v + p2v * p5v + p3v * p4v)
                 + p1v ** 3 * p4v / 6 + p1v ** 2 * p2v * p3v / 2
                 + p1v * p2v ** 3 / 6 - p1v ** 5 * p2v / 120) \
        + cosA * (p7v - p1v ** 2 * p5v / 2 - p1v * p2v * p4v
                  - p1v * p3v ** 2 / 2 - p2v ** 2 * p3v / 2
                  + p1v ** 4 * p3v / 24 + p1v ** 3 * p2v ** 2 / 12
                  - p1v ** 7 / 5040)
    Y7 = sinB * (-(q1v * q6v + q2v * q5v + q3v * q4v)
                 + q1v ** 3 * q4v / 6 + q1v ** 2 * q2v * q3v / 2
                 + q1v * q2v ** 3 / 6 - q1v ** 5 * q2v / 120) \
        + cosB * (q7v - q1v ** 2 * q5v / 2 - q1v * q2v * q4v
                  - q1v * q3v ** 2 / 2 - q2v ** 2 * q3v / 2
                  + q1v ** 4 * q3v / 24 + q1v ** 3 * q2v ** 2 / 12
                  - q1v ** 7 / 5040)
    P = SQ2 * half * (r7v - r1v * r6v - r2v * r5v - r3v * r4v
                      - r1v ** 2 * r5v / 2 - r1v * r2v * r4v
                      - r1v * r3v ** 2 / 2 - r2v ** 2 * r3v / 2
                      + r1v ** 3 * r4v / 6 + r1v ** 2 * r2v * r3v / 2
                      + r1v * r2v ** 3 / 6 + r1v ** 4 * r3v / 24
                      + r1v ** 3 * r2v ** 2 / 12 - r1v ** 5 * r2v / 120
                      - r1v ** 7 / 5040) \
        + 2 * (sinA * Y7 + X1 * Y6 + X2 * Y5 + X3 * Y4 + X4 * Y3
               + X5 * Y2 + X6 * Y1 + X7 * sinB)
    p8v = TAU * (b ** 8 + 2 * b ** 7)
    q8v = TAU * (b ** 8 + b ** 7 * half)
    r8v = 2 * TAU * b ** 7
    X8 = sinA * (-(p1v * p7v + p2v * p6v + p3v * p5v + p4v ** 2 / 2)
                 + p1v ** 3 * p5v / 6 + p1v ** 2 * p2v * p4v / 2
                 + p1v ** 2 * p3v ** 2 / 4 + p1v * p2v ** 2 * p3v / 2
                 + p2v ** 4 / 24 - p1v ** 5 * p3v / 120
                 - p1v ** 4 * p2v ** 2 / 48 + p1v ** 8 / 40320) \
        + cosA * (p8v - p1v ** 2 * p6v / 2 - p1v * p2v * p5v
                  - p1v * p3v * p4v - p2v ** 2 * p4v / 2
                  - p2v * p3v ** 2 / 2 + p1v ** 4 * p4v / 24
                  + p1v ** 3 * p2v * p3v / 6 + p1v ** 2 * p2v ** 3 / 12
                  - p1v ** 6 * p2v / 720)
    Y8 = sinB * (-(q1v * q7v + q2v * q6v + q3v * q5v + q4v ** 2 / 2)
                 + q1v ** 3 * q5v / 6 + q1v ** 2 * q2v * q4v / 2
                 + q1v ** 2 * q3v ** 2 / 4 + q1v * q2v ** 2 * q3v / 2
                 + q2v ** 4 / 24 - q1v ** 5 * q3v / 120
                 - q1v ** 4 * q2v ** 2 / 48 + q1v ** 8 / 40320) \
        + cosB * (q8v - q1v ** 2 * q6v / 2 - q1v * q2v * q5v
                  - q1v * q3v * q4v - q2v ** 2 * q4v / 2
                  - q2v * q3v ** 2 / 2 + q1v ** 4 * q4v / 24
                  + q1v ** 3 * q2v * q3v / 6 + q1v ** 2 * q2v ** 3 / 12
                  - q1v ** 6 * q2v / 720)
    Q = SQ2 * half * (r8v - r1v * r7v - r2v * r6v - r3v * r5v
                      - r4v ** 2 / 2 - r1v ** 2 * r6v / 2 - r1v * r2v * r5v
                      - r1v * r3v * r4v - r2v ** 2 * r4v / 2
                      - r2v * r3v ** 2 / 2 + r1v ** 3 * r5v / 6
                      + r1v ** 2 * r2v * r4v / 2 + r1v ** 2 * r3v ** 2 / 4
                      + r1v * r2v ** 2 * r3v / 2 + r2v ** 4 / 24
                      + r1v ** 4 * r4v / 24 + r1v ** 3 * r2v * r3v / 6
                      + r1v ** 2 * r2v ** 3 / 12 - r1v ** 5 * r3v / 120
                      - r1v ** 4 * r2v ** 2 / 48 - r1v ** 6 * r2v / 720
                      + r1v ** 8 / 40320) \
        + 2 * (sinA * Y8 + X1 * Y7 + X2 * Y6 + X3 * Y5 + X4 * Y4
               + X5 * Y3 + X6 * Y2 + X7 * Y1 + X8 * sinB)
    p9v = TAU * (b ** 9 + 2 * b ** 8)
    q9v = TAU * (b ** 9 + b ** 8 * half)
    r9v = 2 * TAU * b ** 8
    X9 = sinA * (-(p1v * p8v + p2v * p7v + p3v * p6v + p4v * p5v)
                 + p1v ** 3 * p6v / 6 + p1v ** 2 * p2v * p5v / 2
                 + p1v ** 2 * p3v * p4v / 2 + p1v * p2v ** 2 * p4v / 2
                 + p1v * p2v * p3v ** 2 / 2 + p2v ** 3 * p3v / 6
                 - p1v ** 5 * p4v / 120 - p1v ** 4 * p2v * p3v / 24
                 - p1v ** 3 * p2v ** 3 / 36 + p1v ** 7 * p2v / 5040) \
        + cosA * (p9v - p1v ** 2 * p7v / 2 - p1v * p2v * p6v
                  - p1v * p3v * p5v - p1v * p4v ** 2 / 2
                  - p2v ** 2 * p5v / 2 - p2v * p3v * p4v
                  - p3v ** 3 / 6 + p1v ** 4 * p5v / 24
                  + p1v ** 3 * p2v * p4v / 6 + p1v ** 3 * p3v ** 2 / 12
                  + p1v ** 2 * p2v ** 2 * p3v / 4 + p1v * p2v ** 4 / 24
                  - p1v ** 6 * p3v / 720 - p1v ** 5 * p2v ** 2 / 240
                  + p1v ** 9 / 362880)
    Y9 = sinB * (-(q1v * q8v + q2v * q7v + q3v * q6v + q4v * q5v)
                 + q1v ** 3 * q6v / 6 + q1v ** 2 * q2v * q5v / 2
                 + q1v ** 2 * q3v * q4v / 2 + q1v * q2v ** 2 * q4v / 2
                 + q1v * q2v * q3v ** 2 / 2 + q2v ** 3 * q3v / 6
                 - q1v ** 5 * q4v / 120 - q1v ** 4 * q2v * q3v / 24
                 - q1v ** 3 * q2v ** 3 / 36 + q1v ** 7 * q2v / 5040) \
        + cosB * (q9v - q1v ** 2 * q7v / 2 - q1v * q2v * q6v
                  - q1v * q3v * q5v - q1v * q4v ** 2 / 2
                  - q2v ** 2 * q5v / 2 - q2v * q3v * q4v
                  - q3v ** 3 / 6 + q1v ** 4 * q5v / 24
                  + q1v ** 3 * q2v * q4v / 6 + q1v ** 3 * q3v ** 2 / 12
                  + q1v ** 2 * q2v ** 2 * q3v / 4 + q1v * q2v ** 4 / 24
                  - q1v ** 6 * q3v / 720 - q1v ** 5 * q2v ** 2 / 240
                  + q1v ** 9 / 362880)
    R = SQ2 * half * (r9v - r1v * r8v - r2v * r7v - r3v * r6v
                      - r4v * r5v - r1v ** 2 * r7v / 2 - r1v * r2v * r6v
                      - r1v * r3v * r5v - r1v * r4v ** 2 / 2
                      - r2v ** 2 * r5v / 2 - r2v * r3v * r4v
                      - r3v ** 3 / 6 + r1v ** 3 * r6v / 6
                      + r1v ** 2 * r2v * r5v / 2 + r1v ** 2 * r3v * r4v / 2
                      + r1v * r2v ** 2 * r4v / 2 + r1v * r2v * r3v ** 2 / 2
                      + r2v ** 3 * r3v / 6 + r1v ** 4 * r5v / 24
                      + r1v ** 3 * r2v * r4v / 6 + r1v ** 3 * r3v ** 2 / 12
                      + r1v ** 2 * r2v ** 2 * r3v / 4 + r1v * r2v ** 4 / 24
                      - r1v ** 5 * r4v / 120 - r1v ** 4 * r2v * r3v / 24
                      - r1v ** 3 * r2v ** 3 / 36 - r1v ** 6 * r3v / 720
                      - r1v ** 5 * r2v ** 2 / 240 + r1v ** 7 * r2v / 5040
                      + r1v ** 9 / 362880) \
        + 2 * (sinA * Y9 + X1 * Y8 + X2 * Y7 + X3 * Y6 + X4 * Y5
               + X5 * Y4 + X6 * Y3 + X7 * Y2 + X8 * Y1 + X9 * sinB)
    p10v = TAU * (b ** 10 + 2 * b ** 9)
    q10v = TAU * (b ** 10 + b ** 9 * half)
    r10v = 2 * TAU * b ** 9
    X10 = sinA * (
        (D(-1)) * p1v * p9v \
        + (D(-1)) * p2v * p8v \
        + (D(-1)) * p3v * p7v \
        + (D(-1)) * p4v * p6v \
        + (D(-1) / D(2)) * p5v ** 2 \
        + (D(1) / D(6)) * p1v ** 3 * p7v \
        + (D(1) / D(2)) * p1v ** 2 * p2v * p6v \
        + (D(1) / D(2)) * p1v ** 2 * p3v * p5v \
        + (D(1) / D(4)) * p1v ** 2 * p4v ** 2 \
        + (D(1) / D(2)) * p1v * p2v ** 2 * p5v \
        + (D(1)) * p1v * p2v * p3v * p4v \
        + (D(1) / D(6)) * p1v * p3v ** 3 \
        + (D(1) / D(6)) * p2v ** 3 * p4v \
        + (D(1) / D(4)) * p2v ** 2 * p3v ** 2 \
        + (D(-1) / D(120)) * p1v ** 5 * p5v \
        + (D(-1) / D(24)) * p1v ** 4 * p2v * p4v \
        + (D(-1) / D(48)) * p1v ** 4 * p3v ** 2 \
        + (D(-1) / D(12)) * p1v ** 3 * p2v ** 2 * p3v \
        + (D(-1) / D(48)) * p1v ** 2 * p2v ** 4 \
        + (D(1) / D(5040)) * p1v ** 7 * p3v \
        + (D(1) / D(1440)) * p1v ** 6 * p2v ** 2 \
        + (D(-1) / D(3628800)) * p1v ** 10
        ) \
        + cosA * (
        p10v \
        + (D(-1) / D(2)) * p1v ** 2 * p8v \
        + (D(-1)) * p1v * p2v * p7v \
        + (D(-1)) * p1v * p3v * p6v \
        + (D(-1)) * p1v * p4v * p5v \
        + (D(-1) / D(2)) * p2v ** 2 * p6v \
        + (D(-1)) * p2v * p3v * p5v \
        + (D(-1) / D(2)) * p2v * p4v ** 2 \
        + (D(-1) / D(2)) * p3v ** 2 * p4v \
        + (D(1) / D(24)) * p1v ** 4 * p6v \
        + (D(1) / D(6)) * p1v ** 3 * p2v * p5v \
        + (D(1) / D(6)) * p1v ** 3 * p3v * p4v \
        + (D(1) / D(4)) * p1v ** 2 * p2v ** 2 * p4v \
        + (D(1) / D(4)) * p1v ** 2 * p2v * p3v ** 2 \
        + (D(1) / D(6)) * p1v * p2v ** 3 * p3v \
        + (D(1) / D(120)) * p2v ** 5 \
        + (D(-1) / D(720)) * p1v ** 6 * p4v \
        + (D(-1) / D(120)) * p1v ** 5 * p2v * p3v \
        + (D(-1) / D(144)) * p1v ** 4 * p2v ** 3 \
        + (D(1) / D(40320)) * p1v ** 8 * p2v
        )
    Y10 = sinB * (
        (D(-1)) * q1v * q9v \
        + (D(-1)) * q2v * q8v \
        + (D(-1)) * q3v * q7v \
        + (D(-1)) * q4v * q6v \
        + (D(-1) / D(2)) * q5v ** 2 \
        + (D(1) / D(6)) * q1v ** 3 * q7v \
        + (D(1) / D(2)) * q1v ** 2 * q2v * q6v \
        + (D(1) / D(2)) * q1v ** 2 * q3v * q5v \
        + (D(1) / D(4)) * q1v ** 2 * q4v ** 2 \
        + (D(1) / D(2)) * q1v * q2v ** 2 * q5v \
        + (D(1)) * q1v * q2v * q3v * q4v \
        + (D(1) / D(6)) * q1v * q3v ** 3 \
        + (D(1) / D(6)) * q2v ** 3 * q4v \
        + (D(1) / D(4)) * q2v ** 2 * q3v ** 2 \
        + (D(-1) / D(120)) * q1v ** 5 * q5v \
        + (D(-1) / D(24)) * q1v ** 4 * q2v * q4v \
        + (D(-1) / D(48)) * q1v ** 4 * q3v ** 2 \
        + (D(-1) / D(12)) * q1v ** 3 * q2v ** 2 * q3v \
        + (D(-1) / D(48)) * q1v ** 2 * q2v ** 4 \
        + (D(1) / D(5040)) * q1v ** 7 * q3v \
        + (D(1) / D(1440)) * q1v ** 6 * q2v ** 2 \
        + (D(-1) / D(3628800)) * q1v ** 10
        ) \
        + cosB * (
        q10v \
        + (D(-1) / D(2)) * q1v ** 2 * q8v \
        + (D(-1)) * q1v * q2v * q7v \
        + (D(-1)) * q1v * q3v * q6v \
        + (D(-1)) * q1v * q4v * q5v \
        + (D(-1) / D(2)) * q2v ** 2 * q6v \
        + (D(-1)) * q2v * q3v * q5v \
        + (D(-1) / D(2)) * q2v * q4v ** 2 \
        + (D(-1) / D(2)) * q3v ** 2 * q4v \
        + (D(1) / D(24)) * q1v ** 4 * q6v \
        + (D(1) / D(6)) * q1v ** 3 * q2v * q5v \
        + (D(1) / D(6)) * q1v ** 3 * q3v * q4v \
        + (D(1) / D(4)) * q1v ** 2 * q2v ** 2 * q4v \
        + (D(1) / D(4)) * q1v ** 2 * q2v * q3v ** 2 \
        + (D(1) / D(6)) * q1v * q2v ** 3 * q3v \
        + (D(1) / D(120)) * q2v ** 5 \
        + (D(-1) / D(720)) * q1v ** 6 * q4v \
        + (D(-1) / D(120)) * q1v ** 5 * q2v * q3v \
        + (D(-1) / D(144)) * q1v ** 4 * q2v ** 3 \
        + (D(1) / D(40320)) * q1v ** 8 * q2v
        )
    S = SQ2 * half * (
        (
        (D(-1)) * r1v * r9v \
        + (D(-1)) * r2v * r8v \
        + (D(-1)) * r3v * r7v \
        + (D(-1)) * r4v * r6v \
        + (D(-1) / D(2)) * r5v ** 2 \
        + (D(1) / D(6)) * r1v ** 3 * r7v \
        + (D(1) / D(2)) * r1v ** 2 * r2v * r6v \
        + (D(1) / D(2)) * r1v ** 2 * r3v * r5v \
        + (D(1) / D(4)) * r1v ** 2 * r4v ** 2 \
        + (D(1) / D(2)) * r1v * r2v ** 2 * r5v \
        + (D(1)) * r1v * r2v * r3v * r4v \
        + (D(1) / D(6)) * r1v * r3v ** 3 \
        + (D(1) / D(6)) * r2v ** 3 * r4v \
        + (D(1) / D(4)) * r2v ** 2 * r3v ** 2 \
        + (D(-1) / D(120)) * r1v ** 5 * r5v \
        + (D(-1) / D(24)) * r1v ** 4 * r2v * r4v \
        + (D(-1) / D(48)) * r1v ** 4 * r3v ** 2 \
        + (D(-1) / D(12)) * r1v ** 3 * r2v ** 2 * r3v \
        + (D(-1) / D(48)) * r1v ** 2 * r2v ** 4 \
        + (D(1) / D(5040)) * r1v ** 7 * r3v \
        + (D(1) / D(1440)) * r1v ** 6 * r2v ** 2 \
        + (D(-1) / D(3628800)) * r1v ** 10
        ) \
        + (
        r10v \
        + (D(-1) / D(2)) * r1v ** 2 * r8v \
        + (D(-1)) * r1v * r2v * r7v \
        + (D(-1)) * r1v * r3v * r6v \
        + (D(-1)) * r1v * r4v * r5v \
        + (D(-1) / D(2)) * r2v ** 2 * r6v \
        + (D(-1)) * r2v * r3v * r5v \
        + (D(-1) / D(2)) * r2v * r4v ** 2 \
        + (D(-1) / D(2)) * r3v ** 2 * r4v \
        + (D(1) / D(24)) * r1v ** 4 * r6v \
        + (D(1) / D(6)) * r1v ** 3 * r2v * r5v \
        + (D(1) / D(6)) * r1v ** 3 * r3v * r4v \
        + (D(1) / D(4)) * r1v ** 2 * r2v ** 2 * r4v \
        + (D(1) / D(4)) * r1v ** 2 * r2v * r3v ** 2 \
        + (D(1) / D(6)) * r1v * r2v ** 3 * r3v \
        + (D(1) / D(120)) * r2v ** 5 \
        + (D(-1) / D(720)) * r1v ** 6 * r4v \
        + (D(-1) / D(120)) * r1v ** 5 * r2v * r3v \
        + (D(-1) / D(144)) * r1v ** 4 * r2v ** 3 \
        + (D(1) / D(40320)) * r1v ** 8 * r2v
        )
        ) \
        + 2 * (sinA * Y10 + X1 * Y9 + X2 * Y8 + X3 * Y7 + X4 * Y6
               + X5 * Y5 + X6 * Y4 + X7 * Y3 + X8 * Y2 + X9 * Y1
               + X10 * sinB)
    p11v = TAU * (b ** 11 + 2 * b ** 10)
    q11v = TAU * (b ** 11 + b ** 10 * half)
    r11v = 2 * TAU * b ** 10
    X11 = sinA * (
        (D(-1)) * p1v * p10v \
        + (D(-1)) * p2v * p9v \
        + (D(-1)) * p3v * p8v \
        + (D(-1)) * p4v * p7v \
        + (D(-1)) * p5v * p6v \
        + (D(1) / D(6)) * p1v ** 3 * p8v \
        + (D(1) / D(2)) * p1v ** 2 * p2v * p7v \
        + (D(1) / D(2)) * p1v ** 2 * p3v * p6v \
        + (D(1) / D(2)) * p1v ** 2 * p4v * p5v \
        + (D(1) / D(2)) * p1v * p2v ** 2 * p6v \
        + (D(1)) * p1v * p2v * p3v * p5v \
        + (D(1) / D(2)) * p1v * p2v * p4v ** 2 \
        + (D(1) / D(2)) * p1v * p3v ** 2 * p4v \
        + (D(1) / D(6)) * p2v ** 3 * p5v \
        + (D(1) / D(2)) * p2v ** 2 * p3v * p4v \
        + (D(1) / D(6)) * p2v * p3v ** 3 \
        + (D(-1) / D(120)) * p1v ** 5 * p6v \
        + (D(-1) / D(24)) * p1v ** 4 * p2v * p5v \
        + (D(-1) / D(24)) * p1v ** 4 * p3v * p4v \
        + (D(-1) / D(12)) * p1v ** 3 * p2v ** 2 * p4v \
        + (D(-1) / D(12)) * p1v ** 3 * p2v * p3v ** 2 \
        + (D(-1) / D(12)) * p1v ** 2 * p2v ** 3 * p3v \
        + (D(-1) / D(120)) * p1v * p2v ** 5 \
        + (D(1) / D(5040)) * p1v ** 7 * p4v \
        + (D(1) / D(720)) * p1v ** 6 * p2v * p3v \
        + (D(1) / D(720)) * p1v ** 5 * p2v ** 3 \
        + (D(-1) / D(362880)) * p1v ** 9 * p2v
        ) \
        + cosA * (
        p11v \
        + (D(-1) / D(2)) * p1v ** 2 * p9v \
        + (D(-1)) * p1v * p2v * p8v \
        + (D(-1)) * p1v * p3v * p7v \
        + (D(-1)) * p1v * p4v * p6v \
        + (D(-1) / D(2)) * p1v * p5v ** 2 \
        + (D(-1) / D(2)) * p2v ** 2 * p7v \
        + (D(-1)) * p2v * p3v * p6v \
        + (D(-1)) * p2v * p4v * p5v \
        + (D(-1) / D(2)) * p3v ** 2 * p5v \
        + (D(-1) / D(2)) * p3v * p4v ** 2 \
        + (D(1) / D(24)) * p1v ** 4 * p7v \
        + (D(1) / D(6)) * p1v ** 3 * p2v * p6v \
        + (D(1) / D(6)) * p1v ** 3 * p3v * p5v \
        + (D(1) / D(12)) * p1v ** 3 * p4v ** 2 \
        + (D(1) / D(4)) * p1v ** 2 * p2v ** 2 * p5v \
        + (D(1) / D(2)) * p1v ** 2 * p2v * p3v * p4v \
        + (D(1) / D(12)) * p1v ** 2 * p3v ** 3 \
        + (D(1) / D(6)) * p1v * p2v ** 3 * p4v \
        + (D(1) / D(4)) * p1v * p2v ** 2 * p3v ** 2 \
        + (D(1) / D(24)) * p2v ** 4 * p3v \
        + (D(-1) / D(720)) * p1v ** 6 * p5v \
        + (D(-1) / D(120)) * p1v ** 5 * p2v * p4v \
        + (D(-1) / D(240)) * p1v ** 5 * p3v ** 2 \
        + (D(-1) / D(48)) * p1v ** 4 * p2v ** 2 * p3v \
        + (D(-1) / D(144)) * p1v ** 3 * p2v ** 4 \
        + (D(1) / D(40320)) * p1v ** 8 * p3v \
        + (D(1) / D(10080)) * p1v ** 7 * p2v ** 2 \
        + (D(-1) / D(39916800)) * p1v ** 11
        )
    Y11 = sinB * (
        (D(-1)) * q1v * q10v \
        + (D(-1)) * q2v * q9v \
        + (D(-1)) * q3v * q8v \
        + (D(-1)) * q4v * q7v \
        + (D(-1)) * q5v * q6v \
        + (D(1) / D(6)) * q1v ** 3 * q8v \
        + (D(1) / D(2)) * q1v ** 2 * q2v * q7v \
        + (D(1) / D(2)) * q1v ** 2 * q3v * q6v \
        + (D(1) / D(2)) * q1v ** 2 * q4v * q5v \
        + (D(1) / D(2)) * q1v * q2v ** 2 * q6v \
        + (D(1)) * q1v * q2v * q3v * q5v \
        + (D(1) / D(2)) * q1v * q2v * q4v ** 2 \
        + (D(1) / D(2)) * q1v * q3v ** 2 * q4v \
        + (D(1) / D(6)) * q2v ** 3 * q5v \
        + (D(1) / D(2)) * q2v ** 2 * q3v * q4v \
        + (D(1) / D(6)) * q2v * q3v ** 3 \
        + (D(-1) / D(120)) * q1v ** 5 * q6v \
        + (D(-1) / D(24)) * q1v ** 4 * q2v * q5v \
        + (D(-1) / D(24)) * q1v ** 4 * q3v * q4v \
        + (D(-1) / D(12)) * q1v ** 3 * q2v ** 2 * q4v \
        + (D(-1) / D(12)) * q1v ** 3 * q2v * q3v ** 2 \
        + (D(-1) / D(12)) * q1v ** 2 * q2v ** 3 * q3v \
        + (D(-1) / D(120)) * q1v * q2v ** 5 \
        + (D(1) / D(5040)) * q1v ** 7 * q4v \
        + (D(1) / D(720)) * q1v ** 6 * q2v * q3v \
        + (D(1) / D(720)) * q1v ** 5 * q2v ** 3 \
        + (D(-1) / D(362880)) * q1v ** 9 * q2v
        ) \
        + cosB * (
        q11v \
        + (D(-1) / D(2)) * q1v ** 2 * q9v \
        + (D(-1)) * q1v * q2v * q8v \
        + (D(-1)) * q1v * q3v * q7v \
        + (D(-1)) * q1v * q4v * q6v \
        + (D(-1) / D(2)) * q1v * q5v ** 2 \
        + (D(-1) / D(2)) * q2v ** 2 * q7v \
        + (D(-1)) * q2v * q3v * q6v \
        + (D(-1)) * q2v * q4v * q5v \
        + (D(-1) / D(2)) * q3v ** 2 * q5v \
        + (D(-1) / D(2)) * q3v * q4v ** 2 \
        + (D(1) / D(24)) * q1v ** 4 * q7v \
        + (D(1) / D(6)) * q1v ** 3 * q2v * q6v \
        + (D(1) / D(6)) * q1v ** 3 * q3v * q5v \
        + (D(1) / D(12)) * q1v ** 3 * q4v ** 2 \
        + (D(1) / D(4)) * q1v ** 2 * q2v ** 2 * q5v \
        + (D(1) / D(2)) * q1v ** 2 * q2v * q3v * q4v \
        + (D(1) / D(12)) * q1v ** 2 * q3v ** 3 \
        + (D(1) / D(6)) * q1v * q2v ** 3 * q4v \
        + (D(1) / D(4)) * q1v * q2v ** 2 * q3v ** 2 \
        + (D(1) / D(24)) * q2v ** 4 * q3v \
        + (D(-1) / D(720)) * q1v ** 6 * q5v \
        + (D(-1) / D(120)) * q1v ** 5 * q2v * q4v \
        + (D(-1) / D(240)) * q1v ** 5 * q3v ** 2 \
        + (D(-1) / D(48)) * q1v ** 4 * q2v ** 2 * q3v \
        + (D(-1) / D(144)) * q1v ** 3 * q2v ** 4 \
        + (D(1) / D(40320)) * q1v ** 8 * q3v \
        + (D(1) / D(10080)) * q1v ** 7 * q2v ** 2 \
        + (D(-1) / D(39916800)) * q1v ** 11
        )
    T = SQ2 * half * (
        (
        (D(-1)) * r1v * r10v \
        + (D(-1)) * r2v * r9v \
        + (D(-1)) * r3v * r8v \
        + (D(-1)) * r4v * r7v \
        + (D(-1)) * r5v * r6v \
        + (D(1) / D(6)) * r1v ** 3 * r8v \
        + (D(1) / D(2)) * r1v ** 2 * r2v * r7v \
        + (D(1) / D(2)) * r1v ** 2 * r3v * r6v \
        + (D(1) / D(2)) * r1v ** 2 * r4v * r5v \
        + (D(1) / D(2)) * r1v * r2v ** 2 * r6v \
        + (D(1)) * r1v * r2v * r3v * r5v \
        + (D(1) / D(2)) * r1v * r2v * r4v ** 2 \
        + (D(1) / D(2)) * r1v * r3v ** 2 * r4v \
        + (D(1) / D(6)) * r2v ** 3 * r5v \
        + (D(1) / D(2)) * r2v ** 2 * r3v * r4v \
        + (D(1) / D(6)) * r2v * r3v ** 3 \
        + (D(-1) / D(120)) * r1v ** 5 * r6v \
        + (D(-1) / D(24)) * r1v ** 4 * r2v * r5v \
        + (D(-1) / D(24)) * r1v ** 4 * r3v * r4v \
        + (D(-1) / D(12)) * r1v ** 3 * r2v ** 2 * r4v \
        + (D(-1) / D(12)) * r1v ** 3 * r2v * r3v ** 2 \
        + (D(-1) / D(12)) * r1v ** 2 * r2v ** 3 * r3v \
        + (D(-1) / D(120)) * r1v * r2v ** 5 \
        + (D(1) / D(5040)) * r1v ** 7 * r4v \
        + (D(1) / D(720)) * r1v ** 6 * r2v * r3v \
        + (D(1) / D(720)) * r1v ** 5 * r2v ** 3 \
        + (D(-1) / D(362880)) * r1v ** 9 * r2v
        ) \
        + (
        r11v \
        + (D(-1) / D(2)) * r1v ** 2 * r9v \
        + (D(-1)) * r1v * r2v * r8v \
        + (D(-1)) * r1v * r3v * r7v \
        + (D(-1)) * r1v * r4v * r6v \
        + (D(-1) / D(2)) * r1v * r5v ** 2 \
        + (D(-1) / D(2)) * r2v ** 2 * r7v \
        + (D(-1)) * r2v * r3v * r6v \
        + (D(-1)) * r2v * r4v * r5v \
        + (D(-1) / D(2)) * r3v ** 2 * r5v \
        + (D(-1) / D(2)) * r3v * r4v ** 2 \
        + (D(1) / D(24)) * r1v ** 4 * r7v \
        + (D(1) / D(6)) * r1v ** 3 * r2v * r6v \
        + (D(1) / D(6)) * r1v ** 3 * r3v * r5v \
        + (D(1) / D(12)) * r1v ** 3 * r4v ** 2 \
        + (D(1) / D(4)) * r1v ** 2 * r2v ** 2 * r5v \
        + (D(1) / D(2)) * r1v ** 2 * r2v * r3v * r4v \
        + (D(1) / D(12)) * r1v ** 2 * r3v ** 3 \
        + (D(1) / D(6)) * r1v * r2v ** 3 * r4v \
        + (D(1) / D(4)) * r1v * r2v ** 2 * r3v ** 2 \
        + (D(1) / D(24)) * r2v ** 4 * r3v \
        + (D(-1) / D(720)) * r1v ** 6 * r5v \
        + (D(-1) / D(120)) * r1v ** 5 * r2v * r4v \
        + (D(-1) / D(240)) * r1v ** 5 * r3v ** 2 \
        + (D(-1) / D(48)) * r1v ** 4 * r2v ** 2 * r3v \
        + (D(-1) / D(144)) * r1v ** 3 * r2v ** 4 \
        + (D(1) / D(40320)) * r1v ** 8 * r3v \
        + (D(1) / D(10080)) * r1v ** 7 * r2v ** 2 \
        + (D(-1) / D(39916800)) * r1v ** 11
        )
        ) \
        + 2 * (sinA * Y11 + X1 * Y10 + X2 * Y9 + X3 * Y8 + X4 * Y7
               + X5 * Y6 + X6 * Y5 + X7 * Y4 + X8 * Y3 + X9 * Y2
               + X10 * Y1 + X11 * sinB)
    p12v = TAU * (b ** 12 + 2 * b ** 11)
    q12v = TAU * (b ** 12 + b ** 11 * half)
    r12v = 2 * TAU * b ** 11
    X12 = sinA * (
        (D(-1)) * p1v * p11v \
        + (D(-1)) * p2v * p10v \
        + (D(-1)) * p3v * p9v \
        + (D(-1)) * p4v * p8v \
        + (D(-1)) * p5v * p7v \
        + (D(-1) / D(2)) * p6v ** 2 \
        + (D(1) / D(6)) * p1v ** 3 * p9v \
        + (D(1) / D(2)) * p1v ** 2 * p2v * p8v \
        + (D(1) / D(2)) * p1v ** 2 * p3v * p7v \
        + (D(1) / D(2)) * p1v ** 2 * p4v * p6v \
        + (D(1) / D(4)) * p1v ** 2 * p5v ** 2 \
        + (D(1) / D(2)) * p1v * p2v ** 2 * p7v \
        + (D(1)) * p1v * p2v * p3v * p6v \
        + (D(1)) * p1v * p2v * p4v * p5v \
        + (D(1) / D(2)) * p1v * p3v ** 2 * p5v \
        + (D(1) / D(2)) * p1v * p3v * p4v ** 2 \
        + (D(1) / D(6)) * p2v ** 3 * p6v \
        + (D(1) / D(2)) * p2v ** 2 * p3v * p5v \
        + (D(1) / D(4)) * p2v ** 2 * p4v ** 2 \
        + (D(1) / D(2)) * p2v * p3v ** 2 * p4v \
        + (D(1) / D(24)) * p3v ** 4 \
        + (D(-1) / D(120)) * p1v ** 5 * p7v \
        + (D(-1) / D(24)) * p1v ** 4 * p2v * p6v \
        + (D(-1) / D(24)) * p1v ** 4 * p3v * p5v \
        + (D(-1) / D(48)) * p1v ** 4 * p4v ** 2 \
        + (D(-1) / D(12)) * p1v ** 3 * p2v ** 2 * p5v \
        + (D(-1) / D(6)) * p1v ** 3 * p2v * p3v * p4v \
        + (D(-1) / D(36)) * p1v ** 3 * p3v ** 3 \
        + (D(-1) / D(12)) * p1v ** 2 * p2v ** 3 * p4v \
        + (D(-1) / D(8)) * p1v ** 2 * p2v ** 2 * p3v ** 2 \
        + (D(-1) / D(24)) * p1v * p2v ** 4 * p3v \
        + (D(-1) / D(720)) * p2v ** 6 \
        + (D(1) / D(5040)) * p1v ** 7 * p5v \
        + (D(1) / D(720)) * p1v ** 6 * p2v * p4v \
        + (D(1) / D(1440)) * p1v ** 6 * p3v ** 2 \
        + (D(1) / D(240)) * p1v ** 5 * p2v ** 2 * p3v \
        + (D(1) / D(576)) * p1v ** 4 * p2v ** 4 \
        + (D(-1) / D(362880)) * p1v ** 9 * p3v \
        + (D(-1) / D(80640)) * p1v ** 8 * p2v ** 2 \
        + (D(1) / D(479001600)) * p1v ** 12
        ) \
        + cosA * (
        p12v \
        + (D(-1) / D(2)) * p1v ** 2 * p10v \
        + (D(-1)) * p1v * p2v * p9v \
        + (D(-1)) * p1v * p3v * p8v \
        + (D(-1)) * p1v * p4v * p7v \
        + (D(-1)) * p1v * p5v * p6v \
        + (D(-1) / D(2)) * p2v ** 2 * p8v \
        + (D(-1)) * p2v * p3v * p7v \
        + (D(-1)) * p2v * p4v * p6v \
        + (D(-1) / D(2)) * p2v * p5v ** 2 \
        + (D(-1) / D(2)) * p3v ** 2 * p6v \
        + (D(-1)) * p3v * p4v * p5v \
        + (D(-1) / D(6)) * p4v ** 3 \
        + (D(1) / D(24)) * p1v ** 4 * p8v \
        + (D(1) / D(6)) * p1v ** 3 * p2v * p7v \
        + (D(1) / D(6)) * p1v ** 3 * p3v * p6v \
        + (D(1) / D(6)) * p1v ** 3 * p4v * p5v \
        + (D(1) / D(4)) * p1v ** 2 * p2v ** 2 * p6v \
        + (D(1) / D(2)) * p1v ** 2 * p2v * p3v * p5v \
        + (D(1) / D(4)) * p1v ** 2 * p2v * p4v ** 2 \
        + (D(1) / D(4)) * p1v ** 2 * p3v ** 2 * p4v \
        + (D(1) / D(6)) * p1v * p2v ** 3 * p5v \
        + (D(1) / D(2)) * p1v * p2v ** 2 * p3v * p4v \
        + (D(1) / D(6)) * p1v * p2v * p3v ** 3 \
        + (D(1) / D(24)) * p2v ** 4 * p4v \
        + (D(1) / D(12)) * p2v ** 3 * p3v ** 2 \
        + (D(-1) / D(720)) * p1v ** 6 * p6v \
        + (D(-1) / D(120)) * p1v ** 5 * p2v * p5v \
        + (D(-1) / D(120)) * p1v ** 5 * p3v * p4v \
        + (D(-1) / D(48)) * p1v ** 4 * p2v ** 2 * p4v \
        + (D(-1) / D(48)) * p1v ** 4 * p2v * p3v ** 2 \
        + (D(-1) / D(36)) * p1v ** 3 * p2v ** 3 * p3v \
        + (D(-1) / D(240)) * p1v ** 2 * p2v ** 5 \
        + (D(1) / D(40320)) * p1v ** 8 * p4v \
        + (D(1) / D(5040)) * p1v ** 7 * p2v * p3v \
        + (D(1) / D(4320)) * p1v ** 6 * p2v ** 3 \
        + (D(-1) / D(3628800)) * p1v ** 10 * p2v
        )
    Y12 = sinB * (
        (D(-1)) * q1v * q11v \
        + (D(-1)) * q2v * q10v \
        + (D(-1)) * q3v * q9v \
        + (D(-1)) * q4v * q8v \
        + (D(-1)) * q5v * q7v \
        + (D(-1) / D(2)) * q6v ** 2 \
        + (D(1) / D(6)) * q1v ** 3 * q9v \
        + (D(1) / D(2)) * q1v ** 2 * q2v * q8v \
        + (D(1) / D(2)) * q1v ** 2 * q3v * q7v \
        + (D(1) / D(2)) * q1v ** 2 * q4v * q6v \
        + (D(1) / D(4)) * q1v ** 2 * q5v ** 2 \
        + (D(1) / D(2)) * q1v * q2v ** 2 * q7v \
        + (D(1)) * q1v * q2v * q3v * q6v \
        + (D(1)) * q1v * q2v * q4v * q5v \
        + (D(1) / D(2)) * q1v * q3v ** 2 * q5v \
        + (D(1) / D(2)) * q1v * q3v * q4v ** 2 \
        + (D(1) / D(6)) * q2v ** 3 * q6v \
        + (D(1) / D(2)) * q2v ** 2 * q3v * q5v \
        + (D(1) / D(4)) * q2v ** 2 * q4v ** 2 \
        + (D(1) / D(2)) * q2v * q3v ** 2 * q4v \
        + (D(1) / D(24)) * q3v ** 4 \
        + (D(-1) / D(120)) * q1v ** 5 * q7v \
        + (D(-1) / D(24)) * q1v ** 4 * q2v * q6v \
        + (D(-1) / D(24)) * q1v ** 4 * q3v * q5v \
        + (D(-1) / D(48)) * q1v ** 4 * q4v ** 2 \
        + (D(-1) / D(12)) * q1v ** 3 * q2v ** 2 * q5v \
        + (D(-1) / D(6)) * q1v ** 3 * q2v * q3v * q4v \
        + (D(-1) / D(36)) * q1v ** 3 * q3v ** 3 \
        + (D(-1) / D(12)) * q1v ** 2 * q2v ** 3 * q4v \
        + (D(-1) / D(8)) * q1v ** 2 * q2v ** 2 * q3v ** 2 \
        + (D(-1) / D(24)) * q1v * q2v ** 4 * q3v \
        + (D(-1) / D(720)) * q2v ** 6 \
        + (D(1) / D(5040)) * q1v ** 7 * q5v \
        + (D(1) / D(720)) * q1v ** 6 * q2v * q4v \
        + (D(1) / D(1440)) * q1v ** 6 * q3v ** 2 \
        + (D(1) / D(240)) * q1v ** 5 * q2v ** 2 * q3v \
        + (D(1) / D(576)) * q1v ** 4 * q2v ** 4 \
        + (D(-1) / D(362880)) * q1v ** 9 * q3v \
        + (D(-1) / D(80640)) * q1v ** 8 * q2v ** 2 \
        + (D(1) / D(479001600)) * q1v ** 12
        ) \
        + cosB * (
        q12v \
        + (D(-1) / D(2)) * q1v ** 2 * q10v \
        + (D(-1)) * q1v * q2v * q9v \
        + (D(-1)) * q1v * q3v * q8v \
        + (D(-1)) * q1v * q4v * q7v \
        + (D(-1)) * q1v * q5v * q6v \
        + (D(-1) / D(2)) * q2v ** 2 * q8v \
        + (D(-1)) * q2v * q3v * q7v \
        + (D(-1)) * q2v * q4v * q6v \
        + (D(-1) / D(2)) * q2v * q5v ** 2 \
        + (D(-1) / D(2)) * q3v ** 2 * q6v \
        + (D(-1)) * q3v * q4v * q5v \
        + (D(-1) / D(6)) * q4v ** 3 \
        + (D(1) / D(24)) * q1v ** 4 * q8v \
        + (D(1) / D(6)) * q1v ** 3 * q2v * q7v \
        + (D(1) / D(6)) * q1v ** 3 * q3v * q6v \
        + (D(1) / D(6)) * q1v ** 3 * q4v * q5v \
        + (D(1) / D(4)) * q1v ** 2 * q2v ** 2 * q6v \
        + (D(1) / D(2)) * q1v ** 2 * q2v * q3v * q5v \
        + (D(1) / D(4)) * q1v ** 2 * q2v * q4v ** 2 \
        + (D(1) / D(4)) * q1v ** 2 * q3v ** 2 * q4v \
        + (D(1) / D(6)) * q1v * q2v ** 3 * q5v \
        + (D(1) / D(2)) * q1v * q2v ** 2 * q3v * q4v \
        + (D(1) / D(6)) * q1v * q2v * q3v ** 3 \
        + (D(1) / D(24)) * q2v ** 4 * q4v \
        + (D(1) / D(12)) * q2v ** 3 * q3v ** 2 \
        + (D(-1) / D(720)) * q1v ** 6 * q6v \
        + (D(-1) / D(120)) * q1v ** 5 * q2v * q5v \
        + (D(-1) / D(120)) * q1v ** 5 * q3v * q4v \
        + (D(-1) / D(48)) * q1v ** 4 * q2v ** 2 * q4v \
        + (D(-1) / D(48)) * q1v ** 4 * q2v * q3v ** 2 \
        + (D(-1) / D(36)) * q1v ** 3 * q2v ** 3 * q3v \
        + (D(-1) / D(240)) * q1v ** 2 * q2v ** 5 \
        + (D(1) / D(40320)) * q1v ** 8 * q4v \
        + (D(1) / D(5040)) * q1v ** 7 * q2v * q3v \
        + (D(1) / D(4320)) * q1v ** 6 * q2v ** 3 \
        + (D(-1) / D(3628800)) * q1v ** 10 * q2v
        )
    U = SQ2 * half * (
        (
        (D(-1)) * r1v * r11v \
        + (D(-1)) * r2v * r10v \
        + (D(-1)) * r3v * r9v \
        + (D(-1)) * r4v * r8v \
        + (D(-1)) * r5v * r7v \
        + (D(-1) / D(2)) * r6v ** 2 \
        + (D(1) / D(6)) * r1v ** 3 * r9v \
        + (D(1) / D(2)) * r1v ** 2 * r2v * r8v \
        + (D(1) / D(2)) * r1v ** 2 * r3v * r7v \
        + (D(1) / D(2)) * r1v ** 2 * r4v * r6v \
        + (D(1) / D(4)) * r1v ** 2 * r5v ** 2 \
        + (D(1) / D(2)) * r1v * r2v ** 2 * r7v \
        + (D(1)) * r1v * r2v * r3v * r6v \
        + (D(1)) * r1v * r2v * r4v * r5v \
        + (D(1) / D(2)) * r1v * r3v ** 2 * r5v \
        + (D(1) / D(2)) * r1v * r3v * r4v ** 2 \
        + (D(1) / D(6)) * r2v ** 3 * r6v \
        + (D(1) / D(2)) * r2v ** 2 * r3v * r5v \
        + (D(1) / D(4)) * r2v ** 2 * r4v ** 2 \
        + (D(1) / D(2)) * r2v * r3v ** 2 * r4v \
        + (D(1) / D(24)) * r3v ** 4 \
        + (D(-1) / D(120)) * r1v ** 5 * r7v \
        + (D(-1) / D(24)) * r1v ** 4 * r2v * r6v \
        + (D(-1) / D(24)) * r1v ** 4 * r3v * r5v \
        + (D(-1) / D(48)) * r1v ** 4 * r4v ** 2 \
        + (D(-1) / D(12)) * r1v ** 3 * r2v ** 2 * r5v \
        + (D(-1) / D(6)) * r1v ** 3 * r2v * r3v * r4v \
        + (D(-1) / D(36)) * r1v ** 3 * r3v ** 3 \
        + (D(-1) / D(12)) * r1v ** 2 * r2v ** 3 * r4v \
        + (D(-1) / D(8)) * r1v ** 2 * r2v ** 2 * r3v ** 2 \
        + (D(-1) / D(24)) * r1v * r2v ** 4 * r3v \
        + (D(-1) / D(720)) * r2v ** 6 \
        + (D(1) / D(5040)) * r1v ** 7 * r5v \
        + (D(1) / D(720)) * r1v ** 6 * r2v * r4v \
        + (D(1) / D(1440)) * r1v ** 6 * r3v ** 2 \
        + (D(1) / D(240)) * r1v ** 5 * r2v ** 2 * r3v \
        + (D(1) / D(576)) * r1v ** 4 * r2v ** 4 \
        + (D(-1) / D(362880)) * r1v ** 9 * r3v \
        + (D(-1) / D(80640)) * r1v ** 8 * r2v ** 2 \
        + (D(1) / D(479001600)) * r1v ** 12
        ) \
        + (
        r12v \
        + (D(-1) / D(2)) * r1v ** 2 * r10v \
        + (D(-1)) * r1v * r2v * r9v \
        + (D(-1)) * r1v * r3v * r8v \
        + (D(-1)) * r1v * r4v * r7v \
        + (D(-1)) * r1v * r5v * r6v \
        + (D(-1) / D(2)) * r2v ** 2 * r8v \
        + (D(-1)) * r2v * r3v * r7v \
        + (D(-1)) * r2v * r4v * r6v \
        + (D(-1) / D(2)) * r2v * r5v ** 2 \
        + (D(-1) / D(2)) * r3v ** 2 * r6v \
        + (D(-1)) * r3v * r4v * r5v \
        + (D(-1) / D(6)) * r4v ** 3 \
        + (D(1) / D(24)) * r1v ** 4 * r8v \
        + (D(1) / D(6)) * r1v ** 3 * r2v * r7v \
        + (D(1) / D(6)) * r1v ** 3 * r3v * r6v \
        + (D(1) / D(6)) * r1v ** 3 * r4v * r5v \
        + (D(1) / D(4)) * r1v ** 2 * r2v ** 2 * r6v \
        + (D(1) / D(2)) * r1v ** 2 * r2v * r3v * r5v \
        + (D(1) / D(4)) * r1v ** 2 * r2v * r4v ** 2 \
        + (D(1) / D(4)) * r1v ** 2 * r3v ** 2 * r4v \
        + (D(1) / D(6)) * r1v * r2v ** 3 * r5v \
        + (D(1) / D(2)) * r1v * r2v ** 2 * r3v * r4v \
        + (D(1) / D(6)) * r1v * r2v * r3v ** 3 \
        + (D(1) / D(24)) * r2v ** 4 * r4v \
        + (D(1) / D(12)) * r2v ** 3 * r3v ** 2 \
        + (D(-1) / D(720)) * r1v ** 6 * r6v \
        + (D(-1) / D(120)) * r1v ** 5 * r2v * r5v \
        + (D(-1) / D(120)) * r1v ** 5 * r3v * r4v \
        + (D(-1) / D(48)) * r1v ** 4 * r2v ** 2 * r4v \
        + (D(-1) / D(48)) * r1v ** 4 * r2v * r3v ** 2 \
        + (D(-1) / D(36)) * r1v ** 3 * r2v ** 3 * r3v \
        + (D(-1) / D(240)) * r1v ** 2 * r2v ** 5 \
        + (D(1) / D(40320)) * r1v ** 8 * r4v \
        + (D(1) / D(5040)) * r1v ** 7 * r2v * r3v \
        + (D(1) / D(4320)) * r1v ** 6 * r2v ** 3 \
        + (D(-1) / D(3628800)) * r1v ** 10 * r2v
        )
        ) \
        + 2 * (sinA * Y12 + X1 * Y11 + X2 * Y10 + X3 * Y9 + X4 * Y8
               + X5 * Y7 + X6 * Y6 + X7 * Y5 + X8 * Y4 + X9 * Y3
               + X10 * Y2 + X11 * Y1 + X12 * sinB)
    p13v = TAU * (b ** 13 + 2 * b ** 12)
    q13v = TAU * (b ** 13 + b ** 12 * half)
    r13v = 2 * TAU * b ** 12
    X13 = sinA * (
        (D(-1)) * p1v * p12v \
        + (D(-1)) * p2v * p11v \
        + (D(-1)) * p3v * p10v \
        + (D(-1)) * p4v * p9v \
        + (D(-1)) * p5v * p8v \
        + (D(-1)) * p6v * p7v \
        + (D(1) / D(6)) * p1v ** 3 * p10v \
        + (D(1) / D(2)) * p1v ** 2 * p2v * p9v \
        + (D(1) / D(2)) * p1v ** 2 * p3v * p8v \
        + (D(1) / D(2)) * p1v ** 2 * p4v * p7v \
        + (D(1) / D(2)) * p1v ** 2 * p5v * p6v \
        + (D(1) / D(2)) * p1v * p2v ** 2 * p8v \
        + (D(1)) * p1v * p2v * p3v * p7v \
        + (D(1)) * p1v * p2v * p4v * p6v \
        + (D(1) / D(2)) * p1v * p2v * p5v ** 2 \
        + (D(1) / D(2)) * p1v * p3v ** 2 * p6v \
        + (D(1)) * p1v * p3v * p4v * p5v \
        + (D(1) / D(6)) * p1v * p4v ** 3 \
        + (D(1) / D(6)) * p2v ** 3 * p7v \
        + (D(1) / D(2)) * p2v ** 2 * p3v * p6v \
        + (D(1) / D(2)) * p2v ** 2 * p4v * p5v \
        + (D(1) / D(2)) * p2v * p3v ** 2 * p5v \
        + (D(1) / D(2)) * p2v * p3v * p4v ** 2 \
        + (D(1) / D(6)) * p3v ** 3 * p4v \
        + (D(-1) / D(120)) * p1v ** 5 * p8v \
        + (D(-1) / D(24)) * p1v ** 4 * p2v * p7v \
        + (D(-1) / D(24)) * p1v ** 4 * p3v * p6v \
        + (D(-1) / D(24)) * p1v ** 4 * p4v * p5v \
        + (D(-1) / D(12)) * p1v ** 3 * p2v ** 2 * p6v \
        + (D(-1) / D(6)) * p1v ** 3 * p2v * p3v * p5v \
        + (D(-1) / D(12)) * p1v ** 3 * p2v * p4v ** 2 \
        + (D(-1) / D(12)) * p1v ** 3 * p3v ** 2 * p4v \
        + (D(-1) / D(12)) * p1v ** 2 * p2v ** 3 * p5v \
        + (D(-1) / D(4)) * p1v ** 2 * p2v ** 2 * p3v * p4v \
        + (D(-1) / D(12)) * p1v ** 2 * p2v * p3v ** 3 \
        + (D(-1) / D(24)) * p1v * p2v ** 4 * p4v \
        + (D(-1) / D(12)) * p1v * p2v ** 3 * p3v ** 2 \
        + (D(-1) / D(120)) * p2v ** 5 * p3v \
        + (D(1) / D(5040)) * p1v ** 7 * p6v \
        + (D(1) / D(720)) * p1v ** 6 * p2v * p5v \
        + (D(1) / D(720)) * p1v ** 6 * p3v * p4v \
        + (D(1) / D(240)) * p1v ** 5 * p2v ** 2 * p4v \
        + (D(1) / D(240)) * p1v ** 5 * p2v * p3v ** 2 \
        + (D(1) / D(144)) * p1v ** 4 * p2v ** 3 * p3v \
        + (D(1) / D(720)) * p1v ** 3 * p2v ** 5 \
        + (D(-1) / D(362880)) * p1v ** 9 * p4v \
        + (D(-1) / D(40320)) * p1v ** 8 * p2v * p3v \
        + (D(-1) / D(30240)) * p1v ** 7 * p2v ** 3 \
        + (D(1) / D(39916800)) * p1v ** 11 * p2v
        ) \
        + cosA * (
        p13v \
        + (D(-1) / D(2)) * p1v ** 2 * p11v \
        + (D(-1)) * p1v * p2v * p10v \
        + (D(-1)) * p1v * p3v * p9v \
        + (D(-1)) * p1v * p4v * p8v \
        + (D(-1)) * p1v * p5v * p7v \
        + (D(-1) / D(2)) * p1v * p6v ** 2 \
        + (D(-1) / D(2)) * p2v ** 2 * p9v \
        + (D(-1)) * p2v * p3v * p8v \
        + (D(-1)) * p2v * p4v * p7v \
        + (D(-1)) * p2v * p5v * p6v \
        + (D(-1) / D(2)) * p3v ** 2 * p7v \
        + (D(-1)) * p3v * p4v * p6v \
        + (D(-1) / D(2)) * p3v * p5v ** 2 \
        + (D(-1) / D(2)) * p4v ** 2 * p5v \
        + (D(1) / D(24)) * p1v ** 4 * p9v \
        + (D(1) / D(6)) * p1v ** 3 * p2v * p8v \
        + (D(1) / D(6)) * p1v ** 3 * p3v * p7v \
        + (D(1) / D(6)) * p1v ** 3 * p4v * p6v \
        + (D(1) / D(12)) * p1v ** 3 * p5v ** 2 \
        + (D(1) / D(4)) * p1v ** 2 * p2v ** 2 * p7v \
        + (D(1) / D(2)) * p1v ** 2 * p2v * p3v * p6v \
        + (D(1) / D(2)) * p1v ** 2 * p2v * p4v * p5v \
        + (D(1) / D(4)) * p1v ** 2 * p3v ** 2 * p5v \
        + (D(1) / D(4)) * p1v ** 2 * p3v * p4v ** 2 \
        + (D(1) / D(6)) * p1v * p2v ** 3 * p6v \
        + (D(1) / D(2)) * p1v * p2v ** 2 * p3v * p5v \
        + (D(1) / D(4)) * p1v * p2v ** 2 * p4v ** 2 \
        + (D(1) / D(2)) * p1v * p2v * p3v ** 2 * p4v \
        + (D(1) / D(24)) * p1v * p3v ** 4 \
        + (D(1) / D(24)) * p2v ** 4 * p5v \
        + (D(1) / D(6)) * p2v ** 3 * p3v * p4v \
        + (D(1) / D(12)) * p2v ** 2 * p3v ** 3 \
        + (D(-1) / D(720)) * p1v ** 6 * p7v \
        + (D(-1) / D(120)) * p1v ** 5 * p2v * p6v \
        + (D(-1) / D(120)) * p1v ** 5 * p3v * p5v \
        + (D(-1) / D(240)) * p1v ** 5 * p4v ** 2 \
        + (D(-1) / D(48)) * p1v ** 4 * p2v ** 2 * p5v \
        + (D(-1) / D(24)) * p1v ** 4 * p2v * p3v * p4v \
        + (D(-1) / D(144)) * p1v ** 4 * p3v ** 3 \
        + (D(-1) / D(36)) * p1v ** 3 * p2v ** 3 * p4v \
        + (D(-1) / D(24)) * p1v ** 3 * p2v ** 2 * p3v ** 2 \
        + (D(-1) / D(48)) * p1v ** 2 * p2v ** 4 * p3v \
        + (D(-1) / D(720)) * p1v * p2v ** 6 \
        + (D(1) / D(40320)) * p1v ** 8 * p5v \
        + (D(1) / D(5040)) * p1v ** 7 * p2v * p4v \
        + (D(1) / D(10080)) * p1v ** 7 * p3v ** 2 \
        + (D(1) / D(1440)) * p1v ** 6 * p2v ** 2 * p3v \
        + (D(1) / D(2880)) * p1v ** 5 * p2v ** 4 \
        + (D(-1) / D(3628800)) * p1v ** 10 * p3v \
        + (D(-1) / D(725760)) * p1v ** 9 * p2v ** 2 \
        + (D(1) / D(6227020800)) * p1v ** 13
        )
    Y13 = sinB * (
        (D(-1)) * q1v * q12v \
        + (D(-1)) * q2v * q11v \
        + (D(-1)) * q3v * q10v \
        + (D(-1)) * q4v * q9v \
        + (D(-1)) * q5v * q8v \
        + (D(-1)) * q6v * q7v \
        + (D(1) / D(6)) * q1v ** 3 * q10v \
        + (D(1) / D(2)) * q1v ** 2 * q2v * q9v \
        + (D(1) / D(2)) * q1v ** 2 * q3v * q8v \
        + (D(1) / D(2)) * q1v ** 2 * q4v * q7v \
        + (D(1) / D(2)) * q1v ** 2 * q5v * q6v \
        + (D(1) / D(2)) * q1v * q2v ** 2 * q8v \
        + (D(1)) * q1v * q2v * q3v * q7v \
        + (D(1)) * q1v * q2v * q4v * q6v \
        + (D(1) / D(2)) * q1v * q2v * q5v ** 2 \
        + (D(1) / D(2)) * q1v * q3v ** 2 * q6v \
        + (D(1)) * q1v * q3v * q4v * q5v \
        + (D(1) / D(6)) * q1v * q4v ** 3 \
        + (D(1) / D(6)) * q2v ** 3 * q7v \
        + (D(1) / D(2)) * q2v ** 2 * q3v * q6v \
        + (D(1) / D(2)) * q2v ** 2 * q4v * q5v \
        + (D(1) / D(2)) * q2v * q3v ** 2 * q5v \
        + (D(1) / D(2)) * q2v * q3v * q4v ** 2 \
        + (D(1) / D(6)) * q3v ** 3 * q4v \
        + (D(-1) / D(120)) * q1v ** 5 * q8v \
        + (D(-1) / D(24)) * q1v ** 4 * q2v * q7v \
        + (D(-1) / D(24)) * q1v ** 4 * q3v * q6v \
        + (D(-1) / D(24)) * q1v ** 4 * q4v * q5v \
        + (D(-1) / D(12)) * q1v ** 3 * q2v ** 2 * q6v \
        + (D(-1) / D(6)) * q1v ** 3 * q2v * q3v * q5v \
        + (D(-1) / D(12)) * q1v ** 3 * q2v * q4v ** 2 \
        + (D(-1) / D(12)) * q1v ** 3 * q3v ** 2 * q4v \
        + (D(-1) / D(12)) * q1v ** 2 * q2v ** 3 * q5v \
        + (D(-1) / D(4)) * q1v ** 2 * q2v ** 2 * q3v * q4v \
        + (D(-1) / D(12)) * q1v ** 2 * q2v * q3v ** 3 \
        + (D(-1) / D(24)) * q1v * q2v ** 4 * q4v \
        + (D(-1) / D(12)) * q1v * q2v ** 3 * q3v ** 2 \
        + (D(-1) / D(120)) * q2v ** 5 * q3v \
        + (D(1) / D(5040)) * q1v ** 7 * q6v \
        + (D(1) / D(720)) * q1v ** 6 * q2v * q5v \
        + (D(1) / D(720)) * q1v ** 6 * q3v * q4v \
        + (D(1) / D(240)) * q1v ** 5 * q2v ** 2 * q4v \
        + (D(1) / D(240)) * q1v ** 5 * q2v * q3v ** 2 \
        + (D(1) / D(144)) * q1v ** 4 * q2v ** 3 * q3v \
        + (D(1) / D(720)) * q1v ** 3 * q2v ** 5 \
        + (D(-1) / D(362880)) * q1v ** 9 * q4v \
        + (D(-1) / D(40320)) * q1v ** 8 * q2v * q3v \
        + (D(-1) / D(30240)) * q1v ** 7 * q2v ** 3 \
        + (D(1) / D(39916800)) * q1v ** 11 * q2v
        ) \
        + cosB * (
        q13v \
        + (D(-1) / D(2)) * q1v ** 2 * q11v \
        + (D(-1)) * q1v * q2v * q10v \
        + (D(-1)) * q1v * q3v * q9v \
        + (D(-1)) * q1v * q4v * q8v \
        + (D(-1)) * q1v * q5v * q7v \
        + (D(-1) / D(2)) * q1v * q6v ** 2 \
        + (D(-1) / D(2)) * q2v ** 2 * q9v \
        + (D(-1)) * q2v * q3v * q8v \
        + (D(-1)) * q2v * q4v * q7v \
        + (D(-1)) * q2v * q5v * q6v \
        + (D(-1) / D(2)) * q3v ** 2 * q7v \
        + (D(-1)) * q3v * q4v * q6v \
        + (D(-1) / D(2)) * q3v * q5v ** 2 \
        + (D(-1) / D(2)) * q4v ** 2 * q5v \
        + (D(1) / D(24)) * q1v ** 4 * q9v \
        + (D(1) / D(6)) * q1v ** 3 * q2v * q8v \
        + (D(1) / D(6)) * q1v ** 3 * q3v * q7v \
        + (D(1) / D(6)) * q1v ** 3 * q4v * q6v \
        + (D(1) / D(12)) * q1v ** 3 * q5v ** 2 \
        + (D(1) / D(4)) * q1v ** 2 * q2v ** 2 * q7v \
        + (D(1) / D(2)) * q1v ** 2 * q2v * q3v * q6v \
        + (D(1) / D(2)) * q1v ** 2 * q2v * q4v * q5v \
        + (D(1) / D(4)) * q1v ** 2 * q3v ** 2 * q5v \
        + (D(1) / D(4)) * q1v ** 2 * q3v * q4v ** 2 \
        + (D(1) / D(6)) * q1v * q2v ** 3 * q6v \
        + (D(1) / D(2)) * q1v * q2v ** 2 * q3v * q5v \
        + (D(1) / D(4)) * q1v * q2v ** 2 * q4v ** 2 \
        + (D(1) / D(2)) * q1v * q2v * q3v ** 2 * q4v \
        + (D(1) / D(24)) * q1v * q3v ** 4 \
        + (D(1) / D(24)) * q2v ** 4 * q5v \
        + (D(1) / D(6)) * q2v ** 3 * q3v * q4v \
        + (D(1) / D(12)) * q2v ** 2 * q3v ** 3 \
        + (D(-1) / D(720)) * q1v ** 6 * q7v \
        + (D(-1) / D(120)) * q1v ** 5 * q2v * q6v \
        + (D(-1) / D(120)) * q1v ** 5 * q3v * q5v \
        + (D(-1) / D(240)) * q1v ** 5 * q4v ** 2 \
        + (D(-1) / D(48)) * q1v ** 4 * q2v ** 2 * q5v \
        + (D(-1) / D(24)) * q1v ** 4 * q2v * q3v * q4v \
        + (D(-1) / D(144)) * q1v ** 4 * q3v ** 3 \
        + (D(-1) / D(36)) * q1v ** 3 * q2v ** 3 * q4v \
        + (D(-1) / D(24)) * q1v ** 3 * q2v ** 2 * q3v ** 2 \
        + (D(-1) / D(48)) * q1v ** 2 * q2v ** 4 * q3v \
        + (D(-1) / D(720)) * q1v * q2v ** 6 \
        + (D(1) / D(40320)) * q1v ** 8 * q5v \
        + (D(1) / D(5040)) * q1v ** 7 * q2v * q4v \
        + (D(1) / D(10080)) * q1v ** 7 * q3v ** 2 \
        + (D(1) / D(1440)) * q1v ** 6 * q2v ** 2 * q3v \
        + (D(1) / D(2880)) * q1v ** 5 * q2v ** 4 \
        + (D(-1) / D(3628800)) * q1v ** 10 * q3v \
        + (D(-1) / D(725760)) * q1v ** 9 * q2v ** 2 \
        + (D(1) / D(6227020800)) * q1v ** 13
        )
    V = SQ2 * half * (
        (
        (D(-1)) * r1v * r12v \
        + (D(-1)) * r2v * r11v \
        + (D(-1)) * r3v * r10v \
        + (D(-1)) * r4v * r9v \
        + (D(-1)) * r5v * r8v \
        + (D(-1)) * r6v * r7v \
        + (D(1) / D(6)) * r1v ** 3 * r10v \
        + (D(1) / D(2)) * r1v ** 2 * r2v * r9v \
        + (D(1) / D(2)) * r1v ** 2 * r3v * r8v \
        + (D(1) / D(2)) * r1v ** 2 * r4v * r7v \
        + (D(1) / D(2)) * r1v ** 2 * r5v * r6v \
        + (D(1) / D(2)) * r1v * r2v ** 2 * r8v \
        + (D(1)) * r1v * r2v * r3v * r7v \
        + (D(1)) * r1v * r2v * r4v * r6v \
        + (D(1) / D(2)) * r1v * r2v * r5v ** 2 \
        + (D(1) / D(2)) * r1v * r3v ** 2 * r6v \
        + (D(1)) * r1v * r3v * r4v * r5v \
        + (D(1) / D(6)) * r1v * r4v ** 3 \
        + (D(1) / D(6)) * r2v ** 3 * r7v \
        + (D(1) / D(2)) * r2v ** 2 * r3v * r6v \
        + (D(1) / D(2)) * r2v ** 2 * r4v * r5v \
        + (D(1) / D(2)) * r2v * r3v ** 2 * r5v \
        + (D(1) / D(2)) * r2v * r3v * r4v ** 2 \
        + (D(1) / D(6)) * r3v ** 3 * r4v \
        + (D(-1) / D(120)) * r1v ** 5 * r8v \
        + (D(-1) / D(24)) * r1v ** 4 * r2v * r7v \
        + (D(-1) / D(24)) * r1v ** 4 * r3v * r6v \
        + (D(-1) / D(24)) * r1v ** 4 * r4v * r5v \
        + (D(-1) / D(12)) * r1v ** 3 * r2v ** 2 * r6v \
        + (D(-1) / D(6)) * r1v ** 3 * r2v * r3v * r5v \
        + (D(-1) / D(12)) * r1v ** 3 * r2v * r4v ** 2 \
        + (D(-1) / D(12)) * r1v ** 3 * r3v ** 2 * r4v \
        + (D(-1) / D(12)) * r1v ** 2 * r2v ** 3 * r5v \
        + (D(-1) / D(4)) * r1v ** 2 * r2v ** 2 * r3v * r4v \
        + (D(-1) / D(12)) * r1v ** 2 * r2v * r3v ** 3 \
        + (D(-1) / D(24)) * r1v * r2v ** 4 * r4v \
        + (D(-1) / D(12)) * r1v * r2v ** 3 * r3v ** 2 \
        + (D(-1) / D(120)) * r2v ** 5 * r3v \
        + (D(1) / D(5040)) * r1v ** 7 * r6v \
        + (D(1) / D(720)) * r1v ** 6 * r2v * r5v \
        + (D(1) / D(720)) * r1v ** 6 * r3v * r4v \
        + (D(1) / D(240)) * r1v ** 5 * r2v ** 2 * r4v \
        + (D(1) / D(240)) * r1v ** 5 * r2v * r3v ** 2 \
        + (D(1) / D(144)) * r1v ** 4 * r2v ** 3 * r3v \
        + (D(1) / D(720)) * r1v ** 3 * r2v ** 5 \
        + (D(-1) / D(362880)) * r1v ** 9 * r4v \
        + (D(-1) / D(40320)) * r1v ** 8 * r2v * r3v \
        + (D(-1) / D(30240)) * r1v ** 7 * r2v ** 3 \
        + (D(1) / D(39916800)) * r1v ** 11 * r2v
        ) \
        + (
        r13v \
        + (D(-1) / D(2)) * r1v ** 2 * r11v \
        + (D(-1)) * r1v * r2v * r10v \
        + (D(-1)) * r1v * r3v * r9v \
        + (D(-1)) * r1v * r4v * r8v \
        + (D(-1)) * r1v * r5v * r7v \
        + (D(-1) / D(2)) * r1v * r6v ** 2 \
        + (D(-1) / D(2)) * r2v ** 2 * r9v \
        + (D(-1)) * r2v * r3v * r8v \
        + (D(-1)) * r2v * r4v * r7v \
        + (D(-1)) * r2v * r5v * r6v \
        + (D(-1) / D(2)) * r3v ** 2 * r7v \
        + (D(-1)) * r3v * r4v * r6v \
        + (D(-1) / D(2)) * r3v * r5v ** 2 \
        + (D(-1) / D(2)) * r4v ** 2 * r5v \
        + (D(1) / D(24)) * r1v ** 4 * r9v \
        + (D(1) / D(6)) * r1v ** 3 * r2v * r8v \
        + (D(1) / D(6)) * r1v ** 3 * r3v * r7v \
        + (D(1) / D(6)) * r1v ** 3 * r4v * r6v \
        + (D(1) / D(12)) * r1v ** 3 * r5v ** 2 \
        + (D(1) / D(4)) * r1v ** 2 * r2v ** 2 * r7v \
        + (D(1) / D(2)) * r1v ** 2 * r2v * r3v * r6v \
        + (D(1) / D(2)) * r1v ** 2 * r2v * r4v * r5v \
        + (D(1) / D(4)) * r1v ** 2 * r3v ** 2 * r5v \
        + (D(1) / D(4)) * r1v ** 2 * r3v * r4v ** 2 \
        + (D(1) / D(6)) * r1v * r2v ** 3 * r6v \
        + (D(1) / D(2)) * r1v * r2v ** 2 * r3v * r5v \
        + (D(1) / D(4)) * r1v * r2v ** 2 * r4v ** 2 \
        + (D(1) / D(2)) * r1v * r2v * r3v ** 2 * r4v \
        + (D(1) / D(24)) * r1v * r3v ** 4 \
        + (D(1) / D(24)) * r2v ** 4 * r5v \
        + (D(1) / D(6)) * r2v ** 3 * r3v * r4v \
        + (D(1) / D(12)) * r2v ** 2 * r3v ** 3 \
        + (D(-1) / D(720)) * r1v ** 6 * r7v \
        + (D(-1) / D(120)) * r1v ** 5 * r2v * r6v \
        + (D(-1) / D(120)) * r1v ** 5 * r3v * r5v \
        + (D(-1) / D(240)) * r1v ** 5 * r4v ** 2 \
        + (D(-1) / D(48)) * r1v ** 4 * r2v ** 2 * r5v \
        + (D(-1) / D(24)) * r1v ** 4 * r2v * r3v * r4v \
        + (D(-1) / D(144)) * r1v ** 4 * r3v ** 3 \
        + (D(-1) / D(36)) * r1v ** 3 * r2v ** 3 * r4v \
        + (D(-1) / D(24)) * r1v ** 3 * r2v ** 2 * r3v ** 2 \
        + (D(-1) / D(48)) * r1v ** 2 * r2v ** 4 * r3v \
        + (D(-1) / D(720)) * r1v * r2v ** 6 \
        + (D(1) / D(40320)) * r1v ** 8 * r5v \
        + (D(1) / D(5040)) * r1v ** 7 * r2v * r4v \
        + (D(1) / D(10080)) * r1v ** 7 * r3v ** 2 \
        + (D(1) / D(1440)) * r1v ** 6 * r2v ** 2 * r3v \
        + (D(1) / D(2880)) * r1v ** 5 * r2v ** 4 \
        + (D(-1) / D(3628800)) * r1v ** 10 * r3v \
        + (D(-1) / D(725760)) * r1v ** 9 * r2v ** 2 \
        + (D(1) / D(6227020800)) * r1v ** 13
        )
        ) \
        + 2 * (sinA * Y13 + X1 * Y12 + X2 * Y11 + X3 * Y10 + X4 * Y9
               + X5 * Y8 + X6 * Y7 + X7 * Y6 + X8 * Y5 + X9 * Y4
               + X10 * Y3 + X11 * Y2 + X12 * Y1 + X13 * sinB)
    p14v = TAU * (b ** 14 + 2 * b ** 13)
    q14v = TAU * (b ** 14 + b ** 13 * half)
    r14v = 2 * TAU * b ** 13
    X14 = sinA * (
        (D(-1)) * p1v * p13v \
        + (D(-1)) * p2v * p12v \
        + (D(-1)) * p3v * p11v \
        + (D(-1)) * p4v * p10v \
        + (D(-1)) * p5v * p9v \
        + (D(-1)) * p6v * p8v \
        + (D(-1) / D(2)) * p7v ** 2 \
        + (D(1) / D(6)) * p1v ** 3 * p11v \
        + (D(1) / D(2)) * p1v ** 2 * p2v * p10v \
        + (D(1) / D(2)) * p1v ** 2 * p3v * p9v \
        + (D(1) / D(2)) * p1v ** 2 * p4v * p8v \
        + (D(1) / D(2)) * p1v ** 2 * p5v * p7v \
        + (D(1) / D(4)) * p1v ** 2 * p6v ** 2 \
        + (D(1) / D(2)) * p1v * p2v ** 2 * p9v \
        + (D(1)) * p1v * p2v * p3v * p8v \
        + (D(1)) * p1v * p2v * p4v * p7v \
        + (D(1)) * p1v * p2v * p5v * p6v \
        + (D(1) / D(2)) * p1v * p3v ** 2 * p7v \
        + (D(1)) * p1v * p3v * p4v * p6v \
        + (D(1) / D(2)) * p1v * p3v * p5v ** 2 \
        + (D(1) / D(2)) * p1v * p4v ** 2 * p5v \
        + (D(1) / D(6)) * p2v ** 3 * p8v \
        + (D(1) / D(2)) * p2v ** 2 * p3v * p7v \
        + (D(1) / D(2)) * p2v ** 2 * p4v * p6v \
        + (D(1) / D(4)) * p2v ** 2 * p5v ** 2 \
        + (D(1) / D(2)) * p2v * p3v ** 2 * p6v \
        + (D(1)) * p2v * p3v * p4v * p5v \
        + (D(1) / D(6)) * p2v * p4v ** 3 \
        + (D(1) / D(6)) * p3v ** 3 * p5v \
        + (D(1) / D(4)) * p3v ** 2 * p4v ** 2 \
        + (D(-1) / D(120)) * p1v ** 5 * p9v \
        + (D(-1) / D(24)) * p1v ** 4 * p2v * p8v \
        + (D(-1) / D(24)) * p1v ** 4 * p3v * p7v \
        + (D(-1) / D(24)) * p1v ** 4 * p4v * p6v \
        + (D(-1) / D(48)) * p1v ** 4 * p5v ** 2 \
        + (D(-1) / D(12)) * p1v ** 3 * p2v ** 2 * p7v \
        + (D(-1) / D(6)) * p1v ** 3 * p2v * p3v * p6v \
        + (D(-1) / D(6)) * p1v ** 3 * p2v * p4v * p5v \
        + (D(-1) / D(12)) * p1v ** 3 * p3v ** 2 * p5v \
        + (D(-1) / D(12)) * p1v ** 3 * p3v * p4v ** 2 \
        + (D(-1) / D(12)) * p1v ** 2 * p2v ** 3 * p6v \
        + (D(-1) / D(4)) * p1v ** 2 * p2v ** 2 * p3v * p5v \
        + (D(-1) / D(8)) * p1v ** 2 * p2v ** 2 * p4v ** 2 \
        + (D(-1) / D(4)) * p1v ** 2 * p2v * p3v ** 2 * p4v \
        + (D(-1) / D(48)) * p1v ** 2 * p3v ** 4 \
        + (D(-1) / D(24)) * p1v * p2v ** 4 * p5v \
        + (D(-1) / D(6)) * p1v * p2v ** 3 * p3v * p4v \
        + (D(-1) / D(12)) * p1v * p2v ** 2 * p3v ** 3 \
        + (D(-1) / D(120)) * p2v ** 5 * p4v \
        + (D(-1) / D(48)) * p2v ** 4 * p3v ** 2 \
        + (D(1) / D(5040)) * p1v ** 7 * p7v \
        + (D(1) / D(720)) * p1v ** 6 * p2v * p6v \
        + (D(1) / D(720)) * p1v ** 6 * p3v * p5v \
        + (D(1) / D(1440)) * p1v ** 6 * p4v ** 2 \
        + (D(1) / D(240)) * p1v ** 5 * p2v ** 2 * p5v \
        + (D(1) / D(120)) * p1v ** 5 * p2v * p3v * p4v \
        + (D(1) / D(720)) * p1v ** 5 * p3v ** 3 \
        + (D(1) / D(144)) * p1v ** 4 * p2v ** 3 * p4v \
        + (D(1) / D(96)) * p1v ** 4 * p2v ** 2 * p3v ** 2 \
        + (D(1) / D(144)) * p1v ** 3 * p2v ** 4 * p3v \
        + (D(1) / D(1440)) * p1v ** 2 * p2v ** 6 \
        + (D(-1) / D(362880)) * p1v ** 9 * p5v \
        + (D(-1) / D(40320)) * p1v ** 8 * p2v * p4v \
        + (D(-1) / D(80640)) * p1v ** 8 * p3v ** 2 \
        + (D(-1) / D(10080)) * p1v ** 7 * p2v ** 2 * p3v \
        + (D(-1) / D(17280)) * p1v ** 6 * p2v ** 4 \
        + (D(1) / D(39916800)) * p1v ** 11 * p3v \
        + (D(1) / D(7257600)) * p1v ** 10 * p2v ** 2 \
        + (D(-1) / D(87178291200)) * p1v ** 14
        ) \
        + cosA * (
        p14v \
        + (D(-1) / D(2)) * p1v ** 2 * p12v \
        + (D(-1)) * p1v * p2v * p11v \
        + (D(-1)) * p1v * p3v * p10v \
        + (D(-1)) * p1v * p4v * p9v \
        + (D(-1)) * p1v * p5v * p8v \
        + (D(-1)) * p1v * p6v * p7v \
        + (D(-1) / D(2)) * p2v ** 2 * p10v \
        + (D(-1)) * p2v * p3v * p9v \
        + (D(-1)) * p2v * p4v * p8v \
        + (D(-1)) * p2v * p5v * p7v \
        + (D(-1) / D(2)) * p2v * p6v ** 2 \
        + (D(-1) / D(2)) * p3v ** 2 * p8v \
        + (D(-1)) * p3v * p4v * p7v \
        + (D(-1)) * p3v * p5v * p6v \
        + (D(-1) / D(2)) * p4v ** 2 * p6v \
        + (D(-1) / D(2)) * p4v * p5v ** 2 \
        + (D(1) / D(24)) * p1v ** 4 * p10v \
        + (D(1) / D(6)) * p1v ** 3 * p2v * p9v \
        + (D(1) / D(6)) * p1v ** 3 * p3v * p8v \
        + (D(1) / D(6)) * p1v ** 3 * p4v * p7v \
        + (D(1) / D(6)) * p1v ** 3 * p5v * p6v \
        + (D(1) / D(4)) * p1v ** 2 * p2v ** 2 * p8v \
        + (D(1) / D(2)) * p1v ** 2 * p2v * p3v * p7v \
        + (D(1) / D(2)) * p1v ** 2 * p2v * p4v * p6v \
        + (D(1) / D(4)) * p1v ** 2 * p2v * p5v ** 2 \
        + (D(1) / D(4)) * p1v ** 2 * p3v ** 2 * p6v \
        + (D(1) / D(2)) * p1v ** 2 * p3v * p4v * p5v \
        + (D(1) / D(12)) * p1v ** 2 * p4v ** 3 \
        + (D(1) / D(6)) * p1v * p2v ** 3 * p7v \
        + (D(1) / D(2)) * p1v * p2v ** 2 * p3v * p6v \
        + (D(1) / D(2)) * p1v * p2v ** 2 * p4v * p5v \
        + (D(1) / D(2)) * p1v * p2v * p3v ** 2 * p5v \
        + (D(1) / D(2)) * p1v * p2v * p3v * p4v ** 2 \
        + (D(1) / D(6)) * p1v * p3v ** 3 * p4v \
        + (D(1) / D(24)) * p2v ** 4 * p6v \
        + (D(1) / D(6)) * p2v ** 3 * p3v * p5v \
        + (D(1) / D(12)) * p2v ** 3 * p4v ** 2 \
        + (D(1) / D(4)) * p2v ** 2 * p3v ** 2 * p4v \
        + (D(1) / D(24)) * p2v * p3v ** 4 \
        + (D(-1) / D(720)) * p1v ** 6 * p8v \
        + (D(-1) / D(120)) * p1v ** 5 * p2v * p7v \
        + (D(-1) / D(120)) * p1v ** 5 * p3v * p6v \
        + (D(-1) / D(120)) * p1v ** 5 * p4v * p5v \
        + (D(-1) / D(48)) * p1v ** 4 * p2v ** 2 * p6v \
        + (D(-1) / D(24)) * p1v ** 4 * p2v * p3v * p5v \
        + (D(-1) / D(48)) * p1v ** 4 * p2v * p4v ** 2 \
        + (D(-1) / D(48)) * p1v ** 4 * p3v ** 2 * p4v \
        + (D(-1) / D(36)) * p1v ** 3 * p2v ** 3 * p5v \
        + (D(-1) / D(12)) * p1v ** 3 * p2v ** 2 * p3v * p4v \
        + (D(-1) / D(36)) * p1v ** 3 * p2v * p3v ** 3 \
        + (D(-1) / D(48)) * p1v ** 2 * p2v ** 4 * p4v \
        + (D(-1) / D(24)) * p1v ** 2 * p2v ** 3 * p3v ** 2 \
        + (D(-1) / D(120)) * p1v * p2v ** 5 * p3v \
        + (D(-1) / D(5040)) * p2v ** 7 \
        + (D(1) / D(40320)) * p1v ** 8 * p6v \
        + (D(1) / D(5040)) * p1v ** 7 * p2v * p5v \
        + (D(1) / D(5040)) * p1v ** 7 * p3v * p4v \
        + (D(1) / D(1440)) * p1v ** 6 * p2v ** 2 * p4v \
        + (D(1) / D(1440)) * p1v ** 6 * p2v * p3v ** 2 \
        + (D(1) / D(720)) * p1v ** 5 * p2v ** 3 * p3v \
        + (D(1) / D(2880)) * p1v ** 4 * p2v ** 5 \
        + (D(-1) / D(3628800)) * p1v ** 10 * p4v \
        + (D(-1) / D(362880)) * p1v ** 9 * p2v * p3v \
        + (D(-1) / D(241920)) * p1v ** 8 * p2v ** 3 \
        + (D(1) / D(479001600)) * p1v ** 12 * p2v
        )
    Y14 = sinB * (
        (D(-1)) * q1v * q13v \
        + (D(-1)) * q2v * q12v \
        + (D(-1)) * q3v * q11v \
        + (D(-1)) * q4v * q10v \
        + (D(-1)) * q5v * q9v \
        + (D(-1)) * q6v * q8v \
        + (D(-1) / D(2)) * q7v ** 2 \
        + (D(1) / D(6)) * q1v ** 3 * q11v \
        + (D(1) / D(2)) * q1v ** 2 * q2v * q10v \
        + (D(1) / D(2)) * q1v ** 2 * q3v * q9v \
        + (D(1) / D(2)) * q1v ** 2 * q4v * q8v \
        + (D(1) / D(2)) * q1v ** 2 * q5v * q7v \
        + (D(1) / D(4)) * q1v ** 2 * q6v ** 2 \
        + (D(1) / D(2)) * q1v * q2v ** 2 * q9v \
        + (D(1)) * q1v * q2v * q3v * q8v \
        + (D(1)) * q1v * q2v * q4v * q7v \
        + (D(1)) * q1v * q2v * q5v * q6v \
        + (D(1) / D(2)) * q1v * q3v ** 2 * q7v \
        + (D(1)) * q1v * q3v * q4v * q6v \
        + (D(1) / D(2)) * q1v * q3v * q5v ** 2 \
        + (D(1) / D(2)) * q1v * q4v ** 2 * q5v \
        + (D(1) / D(6)) * q2v ** 3 * q8v \
        + (D(1) / D(2)) * q2v ** 2 * q3v * q7v \
        + (D(1) / D(2)) * q2v ** 2 * q4v * q6v \
        + (D(1) / D(4)) * q2v ** 2 * q5v ** 2 \
        + (D(1) / D(2)) * q2v * q3v ** 2 * q6v \
        + (D(1)) * q2v * q3v * q4v * q5v \
        + (D(1) / D(6)) * q2v * q4v ** 3 \
        + (D(1) / D(6)) * q3v ** 3 * q5v \
        + (D(1) / D(4)) * q3v ** 2 * q4v ** 2 \
        + (D(-1) / D(120)) * q1v ** 5 * q9v \
        + (D(-1) / D(24)) * q1v ** 4 * q2v * q8v \
        + (D(-1) / D(24)) * q1v ** 4 * q3v * q7v \
        + (D(-1) / D(24)) * q1v ** 4 * q4v * q6v \
        + (D(-1) / D(48)) * q1v ** 4 * q5v ** 2 \
        + (D(-1) / D(12)) * q1v ** 3 * q2v ** 2 * q7v \
        + (D(-1) / D(6)) * q1v ** 3 * q2v * q3v * q6v \
        + (D(-1) / D(6)) * q1v ** 3 * q2v * q4v * q5v \
        + (D(-1) / D(12)) * q1v ** 3 * q3v ** 2 * q5v \
        + (D(-1) / D(12)) * q1v ** 3 * q3v * q4v ** 2 \
        + (D(-1) / D(12)) * q1v ** 2 * q2v ** 3 * q6v \
        + (D(-1) / D(4)) * q1v ** 2 * q2v ** 2 * q3v * q5v \
        + (D(-1) / D(8)) * q1v ** 2 * q2v ** 2 * q4v ** 2 \
        + (D(-1) / D(4)) * q1v ** 2 * q2v * q3v ** 2 * q4v \
        + (D(-1) / D(48)) * q1v ** 2 * q3v ** 4 \
        + (D(-1) / D(24)) * q1v * q2v ** 4 * q5v \
        + (D(-1) / D(6)) * q1v * q2v ** 3 * q3v * q4v \
        + (D(-1) / D(12)) * q1v * q2v ** 2 * q3v ** 3 \
        + (D(-1) / D(120)) * q2v ** 5 * q4v \
        + (D(-1) / D(48)) * q2v ** 4 * q3v ** 2 \
        + (D(1) / D(5040)) * q1v ** 7 * q7v \
        + (D(1) / D(720)) * q1v ** 6 * q2v * q6v \
        + (D(1) / D(720)) * q1v ** 6 * q3v * q5v \
        + (D(1) / D(1440)) * q1v ** 6 * q4v ** 2 \
        + (D(1) / D(240)) * q1v ** 5 * q2v ** 2 * q5v \
        + (D(1) / D(120)) * q1v ** 5 * q2v * q3v * q4v \
        + (D(1) / D(720)) * q1v ** 5 * q3v ** 3 \
        + (D(1) / D(144)) * q1v ** 4 * q2v ** 3 * q4v \
        + (D(1) / D(96)) * q1v ** 4 * q2v ** 2 * q3v ** 2 \
        + (D(1) / D(144)) * q1v ** 3 * q2v ** 4 * q3v \
        + (D(1) / D(1440)) * q1v ** 2 * q2v ** 6 \
        + (D(-1) / D(362880)) * q1v ** 9 * q5v \
        + (D(-1) / D(40320)) * q1v ** 8 * q2v * q4v \
        + (D(-1) / D(80640)) * q1v ** 8 * q3v ** 2 \
        + (D(-1) / D(10080)) * q1v ** 7 * q2v ** 2 * q3v \
        + (D(-1) / D(17280)) * q1v ** 6 * q2v ** 4 \
        + (D(1) / D(39916800)) * q1v ** 11 * q3v \
        + (D(1) / D(7257600)) * q1v ** 10 * q2v ** 2 \
        + (D(-1) / D(87178291200)) * q1v ** 14
        ) \
        + cosB * (
        q14v \
        + (D(-1) / D(2)) * q1v ** 2 * q12v \
        + (D(-1)) * q1v * q2v * q11v \
        + (D(-1)) * q1v * q3v * q10v \
        + (D(-1)) * q1v * q4v * q9v \
        + (D(-1)) * q1v * q5v * q8v \
        + (D(-1)) * q1v * q6v * q7v \
        + (D(-1) / D(2)) * q2v ** 2 * q10v \
        + (D(-1)) * q2v * q3v * q9v \
        + (D(-1)) * q2v * q4v * q8v \
        + (D(-1)) * q2v * q5v * q7v \
        + (D(-1) / D(2)) * q2v * q6v ** 2 \
        + (D(-1) / D(2)) * q3v ** 2 * q8v \
        + (D(-1)) * q3v * q4v * q7v \
        + (D(-1)) * q3v * q5v * q6v \
        + (D(-1) / D(2)) * q4v ** 2 * q6v \
        + (D(-1) / D(2)) * q4v * q5v ** 2 \
        + (D(1) / D(24)) * q1v ** 4 * q10v \
        + (D(1) / D(6)) * q1v ** 3 * q2v * q9v \
        + (D(1) / D(6)) * q1v ** 3 * q3v * q8v \
        + (D(1) / D(6)) * q1v ** 3 * q4v * q7v \
        + (D(1) / D(6)) * q1v ** 3 * q5v * q6v \
        + (D(1) / D(4)) * q1v ** 2 * q2v ** 2 * q8v \
        + (D(1) / D(2)) * q1v ** 2 * q2v * q3v * q7v \
        + (D(1) / D(2)) * q1v ** 2 * q2v * q4v * q6v \
        + (D(1) / D(4)) * q1v ** 2 * q2v * q5v ** 2 \
        + (D(1) / D(4)) * q1v ** 2 * q3v ** 2 * q6v \
        + (D(1) / D(2)) * q1v ** 2 * q3v * q4v * q5v \
        + (D(1) / D(12)) * q1v ** 2 * q4v ** 3 \
        + (D(1) / D(6)) * q1v * q2v ** 3 * q7v \
        + (D(1) / D(2)) * q1v * q2v ** 2 * q3v * q6v \
        + (D(1) / D(2)) * q1v * q2v ** 2 * q4v * q5v \
        + (D(1) / D(2)) * q1v * q2v * q3v ** 2 * q5v \
        + (D(1) / D(2)) * q1v * q2v * q3v * q4v ** 2 \
        + (D(1) / D(6)) * q1v * q3v ** 3 * q4v \
        + (D(1) / D(24)) * q2v ** 4 * q6v \
        + (D(1) / D(6)) * q2v ** 3 * q3v * q5v \
        + (D(1) / D(12)) * q2v ** 3 * q4v ** 2 \
        + (D(1) / D(4)) * q2v ** 2 * q3v ** 2 * q4v \
        + (D(1) / D(24)) * q2v * q3v ** 4 \
        + (D(-1) / D(720)) * q1v ** 6 * q8v \
        + (D(-1) / D(120)) * q1v ** 5 * q2v * q7v \
        + (D(-1) / D(120)) * q1v ** 5 * q3v * q6v \
        + (D(-1) / D(120)) * q1v ** 5 * q4v * q5v \
        + (D(-1) / D(48)) * q1v ** 4 * q2v ** 2 * q6v \
        + (D(-1) / D(24)) * q1v ** 4 * q2v * q3v * q5v \
        + (D(-1) / D(48)) * q1v ** 4 * q2v * q4v ** 2 \
        + (D(-1) / D(48)) * q1v ** 4 * q3v ** 2 * q4v \
        + (D(-1) / D(36)) * q1v ** 3 * q2v ** 3 * q5v \
        + (D(-1) / D(12)) * q1v ** 3 * q2v ** 2 * q3v * q4v \
        + (D(-1) / D(36)) * q1v ** 3 * q2v * q3v ** 3 \
        + (D(-1) / D(48)) * q1v ** 2 * q2v ** 4 * q4v \
        + (D(-1) / D(24)) * q1v ** 2 * q2v ** 3 * q3v ** 2 \
        + (D(-1) / D(120)) * q1v * q2v ** 5 * q3v \
        + (D(-1) / D(5040)) * q2v ** 7 \
        + (D(1) / D(40320)) * q1v ** 8 * q6v \
        + (D(1) / D(5040)) * q1v ** 7 * q2v * q5v \
        + (D(1) / D(5040)) * q1v ** 7 * q3v * q4v \
        + (D(1) / D(1440)) * q1v ** 6 * q2v ** 2 * q4v \
        + (D(1) / D(1440)) * q1v ** 6 * q2v * q3v ** 2 \
        + (D(1) / D(720)) * q1v ** 5 * q2v ** 3 * q3v \
        + (D(1) / D(2880)) * q1v ** 4 * q2v ** 5 \
        + (D(-1) / D(3628800)) * q1v ** 10 * q4v \
        + (D(-1) / D(362880)) * q1v ** 9 * q2v * q3v \
        + (D(-1) / D(241920)) * q1v ** 8 * q2v ** 3 \
        + (D(1) / D(479001600)) * q1v ** 12 * q2v
        )
    W = SQ2 * half * (
        (
        (D(-1)) * r1v * r13v \
        + (D(-1)) * r2v * r12v \
        + (D(-1)) * r3v * r11v \
        + (D(-1)) * r4v * r10v \
        + (D(-1)) * r5v * r9v \
        + (D(-1)) * r6v * r8v \
        + (D(-1) / D(2)) * r7v ** 2 \
        + (D(1) / D(6)) * r1v ** 3 * r11v \
        + (D(1) / D(2)) * r1v ** 2 * r2v * r10v \
        + (D(1) / D(2)) * r1v ** 2 * r3v * r9v \
        + (D(1) / D(2)) * r1v ** 2 * r4v * r8v \
        + (D(1) / D(2)) * r1v ** 2 * r5v * r7v \
        + (D(1) / D(4)) * r1v ** 2 * r6v ** 2 \
        + (D(1) / D(2)) * r1v * r2v ** 2 * r9v \
        + (D(1)) * r1v * r2v * r3v * r8v \
        + (D(1)) * r1v * r2v * r4v * r7v \
        + (D(1)) * r1v * r2v * r5v * r6v \
        + (D(1) / D(2)) * r1v * r3v ** 2 * r7v \
        + (D(1)) * r1v * r3v * r4v * r6v \
        + (D(1) / D(2)) * r1v * r3v * r5v ** 2 \
        + (D(1) / D(2)) * r1v * r4v ** 2 * r5v \
        + (D(1) / D(6)) * r2v ** 3 * r8v \
        + (D(1) / D(2)) * r2v ** 2 * r3v * r7v \
        + (D(1) / D(2)) * r2v ** 2 * r4v * r6v \
        + (D(1) / D(4)) * r2v ** 2 * r5v ** 2 \
        + (D(1) / D(2)) * r2v * r3v ** 2 * r6v \
        + (D(1)) * r2v * r3v * r4v * r5v \
        + (D(1) / D(6)) * r2v * r4v ** 3 \
        + (D(1) / D(6)) * r3v ** 3 * r5v \
        + (D(1) / D(4)) * r3v ** 2 * r4v ** 2 \
        + (D(-1) / D(120)) * r1v ** 5 * r9v \
        + (D(-1) / D(24)) * r1v ** 4 * r2v * r8v \
        + (D(-1) / D(24)) * r1v ** 4 * r3v * r7v \
        + (D(-1) / D(24)) * r1v ** 4 * r4v * r6v \
        + (D(-1) / D(48)) * r1v ** 4 * r5v ** 2 \
        + (D(-1) / D(12)) * r1v ** 3 * r2v ** 2 * r7v \
        + (D(-1) / D(6)) * r1v ** 3 * r2v * r3v * r6v \
        + (D(-1) / D(6)) * r1v ** 3 * r2v * r4v * r5v \
        + (D(-1) / D(12)) * r1v ** 3 * r3v ** 2 * r5v \
        + (D(-1) / D(12)) * r1v ** 3 * r3v * r4v ** 2 \
        + (D(-1) / D(12)) * r1v ** 2 * r2v ** 3 * r6v \
        + (D(-1) / D(4)) * r1v ** 2 * r2v ** 2 * r3v * r5v \
        + (D(-1) / D(8)) * r1v ** 2 * r2v ** 2 * r4v ** 2 \
        + (D(-1) / D(4)) * r1v ** 2 * r2v * r3v ** 2 * r4v \
        + (D(-1) / D(48)) * r1v ** 2 * r3v ** 4 \
        + (D(-1) / D(24)) * r1v * r2v ** 4 * r5v \
        + (D(-1) / D(6)) * r1v * r2v ** 3 * r3v * r4v \
        + (D(-1) / D(12)) * r1v * r2v ** 2 * r3v ** 3 \
        + (D(-1) / D(120)) * r2v ** 5 * r4v \
        + (D(-1) / D(48)) * r2v ** 4 * r3v ** 2 \
        + (D(1) / D(5040)) * r1v ** 7 * r7v \
        + (D(1) / D(720)) * r1v ** 6 * r2v * r6v \
        + (D(1) / D(720)) * r1v ** 6 * r3v * r5v \
        + (D(1) / D(1440)) * r1v ** 6 * r4v ** 2 \
        + (D(1) / D(240)) * r1v ** 5 * r2v ** 2 * r5v \
        + (D(1) / D(120)) * r1v ** 5 * r2v * r3v * r4v \
        + (D(1) / D(720)) * r1v ** 5 * r3v ** 3 \
        + (D(1) / D(144)) * r1v ** 4 * r2v ** 3 * r4v \
        + (D(1) / D(96)) * r1v ** 4 * r2v ** 2 * r3v ** 2 \
        + (D(1) / D(144)) * r1v ** 3 * r2v ** 4 * r3v \
        + (D(1) / D(1440)) * r1v ** 2 * r2v ** 6 \
        + (D(-1) / D(362880)) * r1v ** 9 * r5v \
        + (D(-1) / D(40320)) * r1v ** 8 * r2v * r4v \
        + (D(-1) / D(80640)) * r1v ** 8 * r3v ** 2 \
        + (D(-1) / D(10080)) * r1v ** 7 * r2v ** 2 * r3v \
        + (D(-1) / D(17280)) * r1v ** 6 * r2v ** 4 \
        + (D(1) / D(39916800)) * r1v ** 11 * r3v \
        + (D(1) / D(7257600)) * r1v ** 10 * r2v ** 2 \
        + (D(-1) / D(87178291200)) * r1v ** 14
        ) \
        + (
        r14v \
        + (D(-1) / D(2)) * r1v ** 2 * r12v \
        + (D(-1)) * r1v * r2v * r11v \
        + (D(-1)) * r1v * r3v * r10v \
        + (D(-1)) * r1v * r4v * r9v \
        + (D(-1)) * r1v * r5v * r8v \
        + (D(-1)) * r1v * r6v * r7v \
        + (D(-1) / D(2)) * r2v ** 2 * r10v \
        + (D(-1)) * r2v * r3v * r9v \
        + (D(-1)) * r2v * r4v * r8v \
        + (D(-1)) * r2v * r5v * r7v \
        + (D(-1) / D(2)) * r2v * r6v ** 2 \
        + (D(-1) / D(2)) * r3v ** 2 * r8v \
        + (D(-1)) * r3v * r4v * r7v \
        + (D(-1)) * r3v * r5v * r6v \
        + (D(-1) / D(2)) * r4v ** 2 * r6v \
        + (D(-1) / D(2)) * r4v * r5v ** 2 \
        + (D(1) / D(24)) * r1v ** 4 * r10v \
        + (D(1) / D(6)) * r1v ** 3 * r2v * r9v \
        + (D(1) / D(6)) * r1v ** 3 * r3v * r8v \
        + (D(1) / D(6)) * r1v ** 3 * r4v * r7v \
        + (D(1) / D(6)) * r1v ** 3 * r5v * r6v \
        + (D(1) / D(4)) * r1v ** 2 * r2v ** 2 * r8v \
        + (D(1) / D(2)) * r1v ** 2 * r2v * r3v * r7v \
        + (D(1) / D(2)) * r1v ** 2 * r2v * r4v * r6v \
        + (D(1) / D(4)) * r1v ** 2 * r2v * r5v ** 2 \
        + (D(1) / D(4)) * r1v ** 2 * r3v ** 2 * r6v \
        + (D(1) / D(2)) * r1v ** 2 * r3v * r4v * r5v \
        + (D(1) / D(12)) * r1v ** 2 * r4v ** 3 \
        + (D(1) / D(6)) * r1v * r2v ** 3 * r7v \
        + (D(1) / D(2)) * r1v * r2v ** 2 * r3v * r6v \
        + (D(1) / D(2)) * r1v * r2v ** 2 * r4v * r5v \
        + (D(1) / D(2)) * r1v * r2v * r3v ** 2 * r5v \
        + (D(1) / D(2)) * r1v * r2v * r3v * r4v ** 2 \
        + (D(1) / D(6)) * r1v * r3v ** 3 * r4v \
        + (D(1) / D(24)) * r2v ** 4 * r6v \
        + (D(1) / D(6)) * r2v ** 3 * r3v * r5v \
        + (D(1) / D(12)) * r2v ** 3 * r4v ** 2 \
        + (D(1) / D(4)) * r2v ** 2 * r3v ** 2 * r4v \
        + (D(1) / D(24)) * r2v * r3v ** 4 \
        + (D(-1) / D(720)) * r1v ** 6 * r8v \
        + (D(-1) / D(120)) * r1v ** 5 * r2v * r7v \
        + (D(-1) / D(120)) * r1v ** 5 * r3v * r6v \
        + (D(-1) / D(120)) * r1v ** 5 * r4v * r5v \
        + (D(-1) / D(48)) * r1v ** 4 * r2v ** 2 * r6v \
        + (D(-1) / D(24)) * r1v ** 4 * r2v * r3v * r5v \
        + (D(-1) / D(48)) * r1v ** 4 * r2v * r4v ** 2 \
        + (D(-1) / D(48)) * r1v ** 4 * r3v ** 2 * r4v \
        + (D(-1) / D(36)) * r1v ** 3 * r2v ** 3 * r5v \
        + (D(-1) / D(12)) * r1v ** 3 * r2v ** 2 * r3v * r4v \
        + (D(-1) / D(36)) * r1v ** 3 * r2v * r3v ** 3 \
        + (D(-1) / D(48)) * r1v ** 2 * r2v ** 4 * r4v \
        + (D(-1) / D(24)) * r1v ** 2 * r2v ** 3 * r3v ** 2 \
        + (D(-1) / D(120)) * r1v * r2v ** 5 * r3v \
        + (D(-1) / D(5040)) * r2v ** 7 \
        + (D(1) / D(40320)) * r1v ** 8 * r6v \
        + (D(1) / D(5040)) * r1v ** 7 * r2v * r5v \
        + (D(1) / D(5040)) * r1v ** 7 * r3v * r4v \
        + (D(1) / D(1440)) * r1v ** 6 * r2v ** 2 * r4v \
        + (D(1) / D(1440)) * r1v ** 6 * r2v * r3v ** 2 \
        + (D(1) / D(720)) * r1v ** 5 * r2v ** 3 * r3v \
        + (D(1) / D(2880)) * r1v ** 4 * r2v ** 5 \
        + (D(-1) / D(3628800)) * r1v ** 10 * r4v \
        + (D(-1) / D(362880)) * r1v ** 9 * r2v * r3v \
        + (D(-1) / D(241920)) * r1v ** 8 * r2v ** 3 \
        + (D(1) / D(479001600)) * r1v ** 12 * r2v
        )
        ) \
        + 2 * (sinA * Y14 + X1 * Y13 + X2 * Y12 + X3 * Y11 + X4 * Y10
               + X5 * Y9 + X6 * Y8 + X7 * Y7 + X8 * Y6 + X9 * Y5
               + X10 * Y4 + X11 * Y3 + X12 * Y2 + X13 * Y1 + X14 * sinB)
    p15v = TAU * (b ** 15 + 2 * b ** 14)
    q15v = TAU * (b ** 15 + b ** 14 * half)
    r15v = 2 * TAU * b ** 14
    X15 = sinA * (
        (D(-1)) * p1v * p14v \
        + (D(-1)) * p2v * p13v \
        + (D(-1)) * p3v * p12v \
        + (D(-1)) * p4v * p11v \
        + (D(-1)) * p5v * p10v \
        + (D(-1)) * p6v * p9v \
        + (D(-1)) * p7v * p8v \
        + (D(1) / D(6)) * p1v ** 3 * p12v \
        + (D(1) / D(2)) * p1v ** 2 * p2v * p11v \
        + (D(1) / D(2)) * p1v ** 2 * p3v * p10v \
        + (D(1) / D(2)) * p1v ** 2 * p4v * p9v \
        + (D(1) / D(2)) * p1v ** 2 * p5v * p8v \
        + (D(1) / D(2)) * p1v ** 2 * p6v * p7v \
        + (D(1) / D(2)) * p1v * p2v ** 2 * p10v \
        + (D(1)) * p1v * p2v * p3v * p9v \
        + (D(1)) * p1v * p2v * p4v * p8v \
        + (D(1)) * p1v * p2v * p5v * p7v \
        + (D(1) / D(2)) * p1v * p2v * p6v ** 2 \
        + (D(1) / D(2)) * p1v * p3v ** 2 * p8v \
        + (D(1)) * p1v * p3v * p4v * p7v \
        + (D(1)) * p1v * p3v * p5v * p6v \
        + (D(1) / D(2)) * p1v * p4v ** 2 * p6v \
        + (D(1) / D(2)) * p1v * p4v * p5v ** 2 \
        + (D(1) / D(6)) * p2v ** 3 * p9v \
        + (D(1) / D(2)) * p2v ** 2 * p3v * p8v \
        + (D(1) / D(2)) * p2v ** 2 * p4v * p7v \
        + (D(1) / D(2)) * p2v ** 2 * p5v * p6v \
        + (D(1) / D(2)) * p2v * p3v ** 2 * p7v \
        + (D(1)) * p2v * p3v * p4v * p6v \
        + (D(1) / D(2)) * p2v * p3v * p5v ** 2 \
        + (D(1) / D(2)) * p2v * p4v ** 2 * p5v \
        + (D(1) / D(6)) * p3v ** 3 * p6v \
        + (D(1) / D(2)) * p3v ** 2 * p4v * p5v \
        + (D(1) / D(6)) * p3v * p4v ** 3 \
        + (D(-1) / D(120)) * p1v ** 5 * p10v \
        + (D(-1) / D(24)) * p1v ** 4 * p2v * p9v \
        + (D(-1) / D(24)) * p1v ** 4 * p3v * p8v \
        + (D(-1) / D(24)) * p1v ** 4 * p4v * p7v \
        + (D(-1) / D(24)) * p1v ** 4 * p5v * p6v \
        + (D(-1) / D(12)) * p1v ** 3 * p2v ** 2 * p8v \
        + (D(-1) / D(6)) * p1v ** 3 * p2v * p3v * p7v \
        + (D(-1) / D(6)) * p1v ** 3 * p2v * p4v * p6v \
        + (D(-1) / D(12)) * p1v ** 3 * p2v * p5v ** 2 \
        + (D(-1) / D(12)) * p1v ** 3 * p3v ** 2 * p6v \
        + (D(-1) / D(6)) * p1v ** 3 * p3v * p4v * p5v \
        + (D(-1) / D(36)) * p1v ** 3 * p4v ** 3 \
        + (D(-1) / D(12)) * p1v ** 2 * p2v ** 3 * p7v \
        + (D(-1) / D(4)) * p1v ** 2 * p2v ** 2 * p3v * p6v \
        + (D(-1) / D(4)) * p1v ** 2 * p2v ** 2 * p4v * p5v \
        + (D(-1) / D(4)) * p1v ** 2 * p2v * p3v ** 2 * p5v \
        + (D(-1) / D(4)) * p1v ** 2 * p2v * p3v * p4v ** 2 \
        + (D(-1) / D(12)) * p1v ** 2 * p3v ** 3 * p4v \
        + (D(-1) / D(24)) * p1v * p2v ** 4 * p6v \
        + (D(-1) / D(6)) * p1v * p2v ** 3 * p3v * p5v \
        + (D(-1) / D(12)) * p1v * p2v ** 3 * p4v ** 2 \
        + (D(-1) / D(4)) * p1v * p2v ** 2 * p3v ** 2 * p4v \
        + (D(-1) / D(24)) * p1v * p2v * p3v ** 4 \
        + (D(-1) / D(120)) * p2v ** 5 * p5v \
        + (D(-1) / D(24)) * p2v ** 4 * p3v * p4v \
        + (D(-1) / D(36)) * p2v ** 3 * p3v ** 3 \
        + (D(1) / D(5040)) * p1v ** 7 * p8v \
        + (D(1) / D(720)) * p1v ** 6 * p2v * p7v \
        + (D(1) / D(720)) * p1v ** 6 * p3v * p6v \
        + (D(1) / D(720)) * p1v ** 6 * p4v * p5v \
        + (D(1) / D(240)) * p1v ** 5 * p2v ** 2 * p6v \
        + (D(1) / D(120)) * p1v ** 5 * p2v * p3v * p5v \
        + (D(1) / D(240)) * p1v ** 5 * p2v * p4v ** 2 \
        + (D(1) / D(240)) * p1v ** 5 * p3v ** 2 * p4v \
        + (D(1) / D(144)) * p1v ** 4 * p2v ** 3 * p5v \
        + (D(1) / D(48)) * p1v ** 4 * p2v ** 2 * p3v * p4v \
        + (D(1) / D(144)) * p1v ** 4 * p2v * p3v ** 3 \
        + (D(1) / D(144)) * p1v ** 3 * p2v ** 4 * p4v \
        + (D(1) / D(72)) * p1v ** 3 * p2v ** 3 * p3v ** 2 \
        + (D(1) / D(240)) * p1v ** 2 * p2v ** 5 * p3v \
        + (D(1) / D(5040)) * p1v * p2v ** 7 \
        + (D(-1) / D(362880)) * p1v ** 9 * p6v \
        + (D(-1) / D(40320)) * p1v ** 8 * p2v * p5v \
        + (D(-1) / D(40320)) * p1v ** 8 * p3v * p4v \
        + (D(-1) / D(10080)) * p1v ** 7 * p2v ** 2 * p4v \
        + (D(-1) / D(10080)) * p1v ** 7 * p2v * p3v ** 2 \
        + (D(-1) / D(4320)) * p1v ** 6 * p2v ** 3 * p3v \
        + (D(-1) / D(14400)) * p1v ** 5 * p2v ** 5 \
        + (D(1) / D(39916800)) * p1v ** 11 * p4v \
        + (D(1) / D(3628800)) * p1v ** 10 * p2v * p3v \
        + (D(1) / D(2177280)) * p1v ** 9 * p2v ** 3 \
        + (D(-1) / D(6227020800)) * p1v ** 13 * p2v
        ) \
        + cosA * (
        p15v \
        + (D(-1) / D(2)) * p1v ** 2 * p13v \
        + (D(-1)) * p1v * p2v * p12v \
        + (D(-1)) * p1v * p3v * p11v \
        + (D(-1)) * p1v * p4v * p10v \
        + (D(-1)) * p1v * p5v * p9v \
        + (D(-1)) * p1v * p6v * p8v \
        + (D(-1) / D(2)) * p1v * p7v ** 2 \
        + (D(-1) / D(2)) * p2v ** 2 * p11v \
        + (D(-1)) * p2v * p3v * p10v \
        + (D(-1)) * p2v * p4v * p9v \
        + (D(-1)) * p2v * p5v * p8v \
        + (D(-1)) * p2v * p6v * p7v \
        + (D(-1) / D(2)) * p3v ** 2 * p9v \
        + (D(-1)) * p3v * p4v * p8v \
        + (D(-1)) * p3v * p5v * p7v \
        + (D(-1) / D(2)) * p3v * p6v ** 2 \
        + (D(-1) / D(2)) * p4v ** 2 * p7v \
        + (D(-1)) * p4v * p5v * p6v \
        + (D(-1) / D(6)) * p5v ** 3 \
        + (D(1) / D(24)) * p1v ** 4 * p11v \
        + (D(1) / D(6)) * p1v ** 3 * p2v * p10v \
        + (D(1) / D(6)) * p1v ** 3 * p3v * p9v \
        + (D(1) / D(6)) * p1v ** 3 * p4v * p8v \
        + (D(1) / D(6)) * p1v ** 3 * p5v * p7v \
        + (D(1) / D(12)) * p1v ** 3 * p6v ** 2 \
        + (D(1) / D(4)) * p1v ** 2 * p2v ** 2 * p9v \
        + (D(1) / D(2)) * p1v ** 2 * p2v * p3v * p8v \
        + (D(1) / D(2)) * p1v ** 2 * p2v * p4v * p7v \
        + (D(1) / D(2)) * p1v ** 2 * p2v * p5v * p6v \
        + (D(1) / D(4)) * p1v ** 2 * p3v ** 2 * p7v \
        + (D(1) / D(2)) * p1v ** 2 * p3v * p4v * p6v \
        + (D(1) / D(4)) * p1v ** 2 * p3v * p5v ** 2 \
        + (D(1) / D(4)) * p1v ** 2 * p4v ** 2 * p5v \
        + (D(1) / D(6)) * p1v * p2v ** 3 * p8v \
        + (D(1) / D(2)) * p1v * p2v ** 2 * p3v * p7v \
        + (D(1) / D(2)) * p1v * p2v ** 2 * p4v * p6v \
        + (D(1) / D(4)) * p1v * p2v ** 2 * p5v ** 2 \
        + (D(1) / D(2)) * p1v * p2v * p3v ** 2 * p6v \
        + (D(1)) * p1v * p2v * p3v * p4v * p5v \
        + (D(1) / D(6)) * p1v * p2v * p4v ** 3 \
        + (D(1) / D(6)) * p1v * p3v ** 3 * p5v \
        + (D(1) / D(4)) * p1v * p3v ** 2 * p4v ** 2 \
        + (D(1) / D(24)) * p2v ** 4 * p7v \
        + (D(1) / D(6)) * p2v ** 3 * p3v * p6v \
        + (D(1) / D(6)) * p2v ** 3 * p4v * p5v \
        + (D(1) / D(4)) * p2v ** 2 * p3v ** 2 * p5v \
        + (D(1) / D(4)) * p2v ** 2 * p3v * p4v ** 2 \
        + (D(1) / D(6)) * p2v * p3v ** 3 * p4v \
        + (D(1) / D(120)) * p3v ** 5 \
        + (D(-1) / D(720)) * p1v ** 6 * p9v \
        + (D(-1) / D(120)) * p1v ** 5 * p2v * p8v \
        + (D(-1) / D(120)) * p1v ** 5 * p3v * p7v \
        + (D(-1) / D(120)) * p1v ** 5 * p4v * p6v \
        + (D(-1) / D(240)) * p1v ** 5 * p5v ** 2 \
        + (D(-1) / D(48)) * p1v ** 4 * p2v ** 2 * p7v \
        + (D(-1) / D(24)) * p1v ** 4 * p2v * p3v * p6v \
        + (D(-1) / D(24)) * p1v ** 4 * p2v * p4v * p5v \
        + (D(-1) / D(48)) * p1v ** 4 * p3v ** 2 * p5v \
        + (D(-1) / D(48)) * p1v ** 4 * p3v * p4v ** 2 \
        + (D(-1) / D(36)) * p1v ** 3 * p2v ** 3 * p6v \
        + (D(-1) / D(12)) * p1v ** 3 * p2v ** 2 * p3v * p5v \
        + (D(-1) / D(24)) * p1v ** 3 * p2v ** 2 * p4v ** 2 \
        + (D(-1) / D(12)) * p1v ** 3 * p2v * p3v ** 2 * p4v \
        + (D(-1) / D(144)) * p1v ** 3 * p3v ** 4 \
        + (D(-1) / D(48)) * p1v ** 2 * p2v ** 4 * p5v \
        + (D(-1) / D(12)) * p1v ** 2 * p2v ** 3 * p3v * p4v \
        + (D(-1) / D(24)) * p1v ** 2 * p2v ** 2 * p3v ** 3 \
        + (D(-1) / D(120)) * p1v * p2v ** 5 * p4v \
        + (D(-1) / D(48)) * p1v * p2v ** 4 * p3v ** 2 \
        + (D(-1) / D(720)) * p2v ** 6 * p3v \
        + (D(1) / D(40320)) * p1v ** 8 * p7v \
        + (D(1) / D(5040)) * p1v ** 7 * p2v * p6v \
        + (D(1) / D(5040)) * p1v ** 7 * p3v * p5v \
        + (D(1) / D(10080)) * p1v ** 7 * p4v ** 2 \
        + (D(1) / D(1440)) * p1v ** 6 * p2v ** 2 * p5v \
        + (D(1) / D(720)) * p1v ** 6 * p2v * p3v * p4v \
        + (D(1) / D(4320)) * p1v ** 6 * p3v ** 3 \
        + (D(1) / D(720)) * p1v ** 5 * p2v ** 3 * p4v \
        + (D(1) / D(480)) * p1v ** 5 * p2v ** 2 * p3v ** 2 \
        + (D(1) / D(576)) * p1v ** 4 * p2v ** 4 * p3v \
        + (D(1) / D(4320)) * p1v ** 3 * p2v ** 6 \
        + (D(-1) / D(3628800)) * p1v ** 10 * p5v \
        + (D(-1) / D(362880)) * p1v ** 9 * p2v * p4v \
        + (D(-1) / D(725760)) * p1v ** 9 * p3v ** 2 \
        + (D(-1) / D(80640)) * p1v ** 8 * p2v ** 2 * p3v \
        + (D(-1) / D(120960)) * p1v ** 7 * p2v ** 4 \
        + (D(1) / D(479001600)) * p1v ** 12 * p3v \
        + (D(1) / D(79833600)) * p1v ** 11 * p2v ** 2 \
        + (D(-1) / D(1307674368000)) * p1v ** 15
        )
    Y15 = sinB * (
        (D(-1)) * q1v * q14v \
        + (D(-1)) * q2v * q13v \
        + (D(-1)) * q3v * q12v \
        + (D(-1)) * q4v * q11v \
        + (D(-1)) * q5v * q10v \
        + (D(-1)) * q6v * q9v \
        + (D(-1)) * q7v * q8v \
        + (D(1) / D(6)) * q1v ** 3 * q12v \
        + (D(1) / D(2)) * q1v ** 2 * q2v * q11v \
        + (D(1) / D(2)) * q1v ** 2 * q3v * q10v \
        + (D(1) / D(2)) * q1v ** 2 * q4v * q9v \
        + (D(1) / D(2)) * q1v ** 2 * q5v * q8v \
        + (D(1) / D(2)) * q1v ** 2 * q6v * q7v \
        + (D(1) / D(2)) * q1v * q2v ** 2 * q10v \
        + (D(1)) * q1v * q2v * q3v * q9v \
        + (D(1)) * q1v * q2v * q4v * q8v \
        + (D(1)) * q1v * q2v * q5v * q7v \
        + (D(1) / D(2)) * q1v * q2v * q6v ** 2 \
        + (D(1) / D(2)) * q1v * q3v ** 2 * q8v \
        + (D(1)) * q1v * q3v * q4v * q7v \
        + (D(1)) * q1v * q3v * q5v * q6v \
        + (D(1) / D(2)) * q1v * q4v ** 2 * q6v \
        + (D(1) / D(2)) * q1v * q4v * q5v ** 2 \
        + (D(1) / D(6)) * q2v ** 3 * q9v \
        + (D(1) / D(2)) * q2v ** 2 * q3v * q8v \
        + (D(1) / D(2)) * q2v ** 2 * q4v * q7v \
        + (D(1) / D(2)) * q2v ** 2 * q5v * q6v \
        + (D(1) / D(2)) * q2v * q3v ** 2 * q7v \
        + (D(1)) * q2v * q3v * q4v * q6v \
        + (D(1) / D(2)) * q2v * q3v * q5v ** 2 \
        + (D(1) / D(2)) * q2v * q4v ** 2 * q5v \
        + (D(1) / D(6)) * q3v ** 3 * q6v \
        + (D(1) / D(2)) * q3v ** 2 * q4v * q5v \
        + (D(1) / D(6)) * q3v * q4v ** 3 \
        + (D(-1) / D(120)) * q1v ** 5 * q10v \
        + (D(-1) / D(24)) * q1v ** 4 * q2v * q9v \
        + (D(-1) / D(24)) * q1v ** 4 * q3v * q8v \
        + (D(-1) / D(24)) * q1v ** 4 * q4v * q7v \
        + (D(-1) / D(24)) * q1v ** 4 * q5v * q6v \
        + (D(-1) / D(12)) * q1v ** 3 * q2v ** 2 * q8v \
        + (D(-1) / D(6)) * q1v ** 3 * q2v * q3v * q7v \
        + (D(-1) / D(6)) * q1v ** 3 * q2v * q4v * q6v \
        + (D(-1) / D(12)) * q1v ** 3 * q2v * q5v ** 2 \
        + (D(-1) / D(12)) * q1v ** 3 * q3v ** 2 * q6v \
        + (D(-1) / D(6)) * q1v ** 3 * q3v * q4v * q5v \
        + (D(-1) / D(36)) * q1v ** 3 * q4v ** 3 \
        + (D(-1) / D(12)) * q1v ** 2 * q2v ** 3 * q7v \
        + (D(-1) / D(4)) * q1v ** 2 * q2v ** 2 * q3v * q6v \
        + (D(-1) / D(4)) * q1v ** 2 * q2v ** 2 * q4v * q5v \
        + (D(-1) / D(4)) * q1v ** 2 * q2v * q3v ** 2 * q5v \
        + (D(-1) / D(4)) * q1v ** 2 * q2v * q3v * q4v ** 2 \
        + (D(-1) / D(12)) * q1v ** 2 * q3v ** 3 * q4v \
        + (D(-1) / D(24)) * q1v * q2v ** 4 * q6v \
        + (D(-1) / D(6)) * q1v * q2v ** 3 * q3v * q5v \
        + (D(-1) / D(12)) * q1v * q2v ** 3 * q4v ** 2 \
        + (D(-1) / D(4)) * q1v * q2v ** 2 * q3v ** 2 * q4v \
        + (D(-1) / D(24)) * q1v * q2v * q3v ** 4 \
        + (D(-1) / D(120)) * q2v ** 5 * q5v \
        + (D(-1) / D(24)) * q2v ** 4 * q3v * q4v \
        + (D(-1) / D(36)) * q2v ** 3 * q3v ** 3 \
        + (D(1) / D(5040)) * q1v ** 7 * q8v \
        + (D(1) / D(720)) * q1v ** 6 * q2v * q7v \
        + (D(1) / D(720)) * q1v ** 6 * q3v * q6v \
        + (D(1) / D(720)) * q1v ** 6 * q4v * q5v \
        + (D(1) / D(240)) * q1v ** 5 * q2v ** 2 * q6v \
        + (D(1) / D(120)) * q1v ** 5 * q2v * q3v * q5v \
        + (D(1) / D(240)) * q1v ** 5 * q2v * q4v ** 2 \
        + (D(1) / D(240)) * q1v ** 5 * q3v ** 2 * q4v \
        + (D(1) / D(144)) * q1v ** 4 * q2v ** 3 * q5v \
        + (D(1) / D(48)) * q1v ** 4 * q2v ** 2 * q3v * q4v \
        + (D(1) / D(144)) * q1v ** 4 * q2v * q3v ** 3 \
        + (D(1) / D(144)) * q1v ** 3 * q2v ** 4 * q4v \
        + (D(1) / D(72)) * q1v ** 3 * q2v ** 3 * q3v ** 2 \
        + (D(1) / D(240)) * q1v ** 2 * q2v ** 5 * q3v \
        + (D(1) / D(5040)) * q1v * q2v ** 7 \
        + (D(-1) / D(362880)) * q1v ** 9 * q6v \
        + (D(-1) / D(40320)) * q1v ** 8 * q2v * q5v \
        + (D(-1) / D(40320)) * q1v ** 8 * q3v * q4v \
        + (D(-1) / D(10080)) * q1v ** 7 * q2v ** 2 * q4v \
        + (D(-1) / D(10080)) * q1v ** 7 * q2v * q3v ** 2 \
        + (D(-1) / D(4320)) * q1v ** 6 * q2v ** 3 * q3v \
        + (D(-1) / D(14400)) * q1v ** 5 * q2v ** 5 \
        + (D(1) / D(39916800)) * q1v ** 11 * q4v \
        + (D(1) / D(3628800)) * q1v ** 10 * q2v * q3v \
        + (D(1) / D(2177280)) * q1v ** 9 * q2v ** 3 \
        + (D(-1) / D(6227020800)) * q1v ** 13 * q2v
        ) \
        + cosB * (
        q15v \
        + (D(-1) / D(2)) * q1v ** 2 * q13v \
        + (D(-1)) * q1v * q2v * q12v \
        + (D(-1)) * q1v * q3v * q11v \
        + (D(-1)) * q1v * q4v * q10v \
        + (D(-1)) * q1v * q5v * q9v \
        + (D(-1)) * q1v * q6v * q8v \
        + (D(-1) / D(2)) * q1v * q7v ** 2 \
        + (D(-1) / D(2)) * q2v ** 2 * q11v \
        + (D(-1)) * q2v * q3v * q10v \
        + (D(-1)) * q2v * q4v * q9v \
        + (D(-1)) * q2v * q5v * q8v \
        + (D(-1)) * q2v * q6v * q7v \
        + (D(-1) / D(2)) * q3v ** 2 * q9v \
        + (D(-1)) * q3v * q4v * q8v \
        + (D(-1)) * q3v * q5v * q7v \
        + (D(-1) / D(2)) * q3v * q6v ** 2 \
        + (D(-1) / D(2)) * q4v ** 2 * q7v \
        + (D(-1)) * q4v * q5v * q6v \
        + (D(-1) / D(6)) * q5v ** 3 \
        + (D(1) / D(24)) * q1v ** 4 * q11v \
        + (D(1) / D(6)) * q1v ** 3 * q2v * q10v \
        + (D(1) / D(6)) * q1v ** 3 * q3v * q9v \
        + (D(1) / D(6)) * q1v ** 3 * q4v * q8v \
        + (D(1) / D(6)) * q1v ** 3 * q5v * q7v \
        + (D(1) / D(12)) * q1v ** 3 * q6v ** 2 \
        + (D(1) / D(4)) * q1v ** 2 * q2v ** 2 * q9v \
        + (D(1) / D(2)) * q1v ** 2 * q2v * q3v * q8v \
        + (D(1) / D(2)) * q1v ** 2 * q2v * q4v * q7v \
        + (D(1) / D(2)) * q1v ** 2 * q2v * q5v * q6v \
        + (D(1) / D(4)) * q1v ** 2 * q3v ** 2 * q7v \
        + (D(1) / D(2)) * q1v ** 2 * q3v * q4v * q6v \
        + (D(1) / D(4)) * q1v ** 2 * q3v * q5v ** 2 \
        + (D(1) / D(4)) * q1v ** 2 * q4v ** 2 * q5v \
        + (D(1) / D(6)) * q1v * q2v ** 3 * q8v \
        + (D(1) / D(2)) * q1v * q2v ** 2 * q3v * q7v \
        + (D(1) / D(2)) * q1v * q2v ** 2 * q4v * q6v \
        + (D(1) / D(4)) * q1v * q2v ** 2 * q5v ** 2 \
        + (D(1) / D(2)) * q1v * q2v * q3v ** 2 * q6v \
        + (D(1)) * q1v * q2v * q3v * q4v * q5v \
        + (D(1) / D(6)) * q1v * q2v * q4v ** 3 \
        + (D(1) / D(6)) * q1v * q3v ** 3 * q5v \
        + (D(1) / D(4)) * q1v * q3v ** 2 * q4v ** 2 \
        + (D(1) / D(24)) * q2v ** 4 * q7v \
        + (D(1) / D(6)) * q2v ** 3 * q3v * q6v \
        + (D(1) / D(6)) * q2v ** 3 * q4v * q5v \
        + (D(1) / D(4)) * q2v ** 2 * q3v ** 2 * q5v \
        + (D(1) / D(4)) * q2v ** 2 * q3v * q4v ** 2 \
        + (D(1) / D(6)) * q2v * q3v ** 3 * q4v \
        + (D(1) / D(120)) * q3v ** 5 \
        + (D(-1) / D(720)) * q1v ** 6 * q9v \
        + (D(-1) / D(120)) * q1v ** 5 * q2v * q8v \
        + (D(-1) / D(120)) * q1v ** 5 * q3v * q7v \
        + (D(-1) / D(120)) * q1v ** 5 * q4v * q6v \
        + (D(-1) / D(240)) * q1v ** 5 * q5v ** 2 \
        + (D(-1) / D(48)) * q1v ** 4 * q2v ** 2 * q7v \
        + (D(-1) / D(24)) * q1v ** 4 * q2v * q3v * q6v \
        + (D(-1) / D(24)) * q1v ** 4 * q2v * q4v * q5v \
        + (D(-1) / D(48)) * q1v ** 4 * q3v ** 2 * q5v \
        + (D(-1) / D(48)) * q1v ** 4 * q3v * q4v ** 2 \
        + (D(-1) / D(36)) * q1v ** 3 * q2v ** 3 * q6v \
        + (D(-1) / D(12)) * q1v ** 3 * q2v ** 2 * q3v * q5v \
        + (D(-1) / D(24)) * q1v ** 3 * q2v ** 2 * q4v ** 2 \
        + (D(-1) / D(12)) * q1v ** 3 * q2v * q3v ** 2 * q4v \
        + (D(-1) / D(144)) * q1v ** 3 * q3v ** 4 \
        + (D(-1) / D(48)) * q1v ** 2 * q2v ** 4 * q5v \
        + (D(-1) / D(12)) * q1v ** 2 * q2v ** 3 * q3v * q4v \
        + (D(-1) / D(24)) * q1v ** 2 * q2v ** 2 * q3v ** 3 \
        + (D(-1) / D(120)) * q1v * q2v ** 5 * q4v \
        + (D(-1) / D(48)) * q1v * q2v ** 4 * q3v ** 2 \
        + (D(-1) / D(720)) * q2v ** 6 * q3v \
        + (D(1) / D(40320)) * q1v ** 8 * q7v \
        + (D(1) / D(5040)) * q1v ** 7 * q2v * q6v \
        + (D(1) / D(5040)) * q1v ** 7 * q3v * q5v \
        + (D(1) / D(10080)) * q1v ** 7 * q4v ** 2 \
        + (D(1) / D(1440)) * q1v ** 6 * q2v ** 2 * q5v \
        + (D(1) / D(720)) * q1v ** 6 * q2v * q3v * q4v \
        + (D(1) / D(4320)) * q1v ** 6 * q3v ** 3 \
        + (D(1) / D(720)) * q1v ** 5 * q2v ** 3 * q4v \
        + (D(1) / D(480)) * q1v ** 5 * q2v ** 2 * q3v ** 2 \
        + (D(1) / D(576)) * q1v ** 4 * q2v ** 4 * q3v \
        + (D(1) / D(4320)) * q1v ** 3 * q2v ** 6 \
        + (D(-1) / D(3628800)) * q1v ** 10 * q5v \
        + (D(-1) / D(362880)) * q1v ** 9 * q2v * q4v \
        + (D(-1) / D(725760)) * q1v ** 9 * q3v ** 2 \
        + (D(-1) / D(80640)) * q1v ** 8 * q2v ** 2 * q3v \
        + (D(-1) / D(120960)) * q1v ** 7 * q2v ** 4 \
        + (D(1) / D(479001600)) * q1v ** 12 * q3v \
        + (D(1) / D(79833600)) * q1v ** 11 * q2v ** 2 \
        + (D(-1) / D(1307674368000)) * q1v ** 15
        )
    X = SQ2 * half * (
        (
        (D(-1)) * r1v * r14v \
        + (D(-1)) * r2v * r13v \
        + (D(-1)) * r3v * r12v \
        + (D(-1)) * r4v * r11v \
        + (D(-1)) * r5v * r10v \
        + (D(-1)) * r6v * r9v \
        + (D(-1)) * r7v * r8v \
        + (D(1) / D(6)) * r1v ** 3 * r12v \
        + (D(1) / D(2)) * r1v ** 2 * r2v * r11v \
        + (D(1) / D(2)) * r1v ** 2 * r3v * r10v \
        + (D(1) / D(2)) * r1v ** 2 * r4v * r9v \
        + (D(1) / D(2)) * r1v ** 2 * r5v * r8v \
        + (D(1) / D(2)) * r1v ** 2 * r6v * r7v \
        + (D(1) / D(2)) * r1v * r2v ** 2 * r10v \
        + (D(1)) * r1v * r2v * r3v * r9v \
        + (D(1)) * r1v * r2v * r4v * r8v \
        + (D(1)) * r1v * r2v * r5v * r7v \
        + (D(1) / D(2)) * r1v * r2v * r6v ** 2 \
        + (D(1) / D(2)) * r1v * r3v ** 2 * r8v \
        + (D(1)) * r1v * r3v * r4v * r7v \
        + (D(1)) * r1v * r3v * r5v * r6v \
        + (D(1) / D(2)) * r1v * r4v ** 2 * r6v \
        + (D(1) / D(2)) * r1v * r4v * r5v ** 2 \
        + (D(1) / D(6)) * r2v ** 3 * r9v \
        + (D(1) / D(2)) * r2v ** 2 * r3v * r8v \
        + (D(1) / D(2)) * r2v ** 2 * r4v * r7v \
        + (D(1) / D(2)) * r2v ** 2 * r5v * r6v \
        + (D(1) / D(2)) * r2v * r3v ** 2 * r7v \
        + (D(1)) * r2v * r3v * r4v * r6v \
        + (D(1) / D(2)) * r2v * r3v * r5v ** 2 \
        + (D(1) / D(2)) * r2v * r4v ** 2 * r5v \
        + (D(1) / D(6)) * r3v ** 3 * r6v \
        + (D(1) / D(2)) * r3v ** 2 * r4v * r5v \
        + (D(1) / D(6)) * r3v * r4v ** 3 \
        + (D(-1) / D(120)) * r1v ** 5 * r10v \
        + (D(-1) / D(24)) * r1v ** 4 * r2v * r9v \
        + (D(-1) / D(24)) * r1v ** 4 * r3v * r8v \
        + (D(-1) / D(24)) * r1v ** 4 * r4v * r7v \
        + (D(-1) / D(24)) * r1v ** 4 * r5v * r6v \
        + (D(-1) / D(12)) * r1v ** 3 * r2v ** 2 * r8v \
        + (D(-1) / D(6)) * r1v ** 3 * r2v * r3v * r7v \
        + (D(-1) / D(6)) * r1v ** 3 * r2v * r4v * r6v \
        + (D(-1) / D(12)) * r1v ** 3 * r2v * r5v ** 2 \
        + (D(-1) / D(12)) * r1v ** 3 * r3v ** 2 * r6v \
        + (D(-1) / D(6)) * r1v ** 3 * r3v * r4v * r5v \
        + (D(-1) / D(36)) * r1v ** 3 * r4v ** 3 \
        + (D(-1) / D(12)) * r1v ** 2 * r2v ** 3 * r7v \
        + (D(-1) / D(4)) * r1v ** 2 * r2v ** 2 * r3v * r6v \
        + (D(-1) / D(4)) * r1v ** 2 * r2v ** 2 * r4v * r5v \
        + (D(-1) / D(4)) * r1v ** 2 * r2v * r3v ** 2 * r5v \
        + (D(-1) / D(4)) * r1v ** 2 * r2v * r3v * r4v ** 2 \
        + (D(-1) / D(12)) * r1v ** 2 * r3v ** 3 * r4v \
        + (D(-1) / D(24)) * r1v * r2v ** 4 * r6v \
        + (D(-1) / D(6)) * r1v * r2v ** 3 * r3v * r5v \
        + (D(-1) / D(12)) * r1v * r2v ** 3 * r4v ** 2 \
        + (D(-1) / D(4)) * r1v * r2v ** 2 * r3v ** 2 * r4v \
        + (D(-1) / D(24)) * r1v * r2v * r3v ** 4 \
        + (D(-1) / D(120)) * r2v ** 5 * r5v \
        + (D(-1) / D(24)) * r2v ** 4 * r3v * r4v \
        + (D(-1) / D(36)) * r2v ** 3 * r3v ** 3 \
        + (D(1) / D(5040)) * r1v ** 7 * r8v \
        + (D(1) / D(720)) * r1v ** 6 * r2v * r7v \
        + (D(1) / D(720)) * r1v ** 6 * r3v * r6v \
        + (D(1) / D(720)) * r1v ** 6 * r4v * r5v \
        + (D(1) / D(240)) * r1v ** 5 * r2v ** 2 * r6v \
        + (D(1) / D(120)) * r1v ** 5 * r2v * r3v * r5v \
        + (D(1) / D(240)) * r1v ** 5 * r2v * r4v ** 2 \
        + (D(1) / D(240)) * r1v ** 5 * r3v ** 2 * r4v \
        + (D(1) / D(144)) * r1v ** 4 * r2v ** 3 * r5v \
        + (D(1) / D(48)) * r1v ** 4 * r2v ** 2 * r3v * r4v \
        + (D(1) / D(144)) * r1v ** 4 * r2v * r3v ** 3 \
        + (D(1) / D(144)) * r1v ** 3 * r2v ** 4 * r4v \
        + (D(1) / D(72)) * r1v ** 3 * r2v ** 3 * r3v ** 2 \
        + (D(1) / D(240)) * r1v ** 2 * r2v ** 5 * r3v \
        + (D(1) / D(5040)) * r1v * r2v ** 7 \
        + (D(-1) / D(362880)) * r1v ** 9 * r6v \
        + (D(-1) / D(40320)) * r1v ** 8 * r2v * r5v \
        + (D(-1) / D(40320)) * r1v ** 8 * r3v * r4v \
        + (D(-1) / D(10080)) * r1v ** 7 * r2v ** 2 * r4v \
        + (D(-1) / D(10080)) * r1v ** 7 * r2v * r3v ** 2 \
        + (D(-1) / D(4320)) * r1v ** 6 * r2v ** 3 * r3v \
        + (D(-1) / D(14400)) * r1v ** 5 * r2v ** 5 \
        + (D(1) / D(39916800)) * r1v ** 11 * r4v \
        + (D(1) / D(3628800)) * r1v ** 10 * r2v * r3v \
        + (D(1) / D(2177280)) * r1v ** 9 * r2v ** 3 \
        + (D(-1) / D(6227020800)) * r1v ** 13 * r2v
        ) \
        + (
        r15v \
        + (D(-1) / D(2)) * r1v ** 2 * r13v \
        + (D(-1)) * r1v * r2v * r12v \
        + (D(-1)) * r1v * r3v * r11v \
        + (D(-1)) * r1v * r4v * r10v \
        + (D(-1)) * r1v * r5v * r9v \
        + (D(-1)) * r1v * r6v * r8v \
        + (D(-1) / D(2)) * r1v * r7v ** 2 \
        + (D(-1) / D(2)) * r2v ** 2 * r11v \
        + (D(-1)) * r2v * r3v * r10v \
        + (D(-1)) * r2v * r4v * r9v \
        + (D(-1)) * r2v * r5v * r8v \
        + (D(-1)) * r2v * r6v * r7v \
        + (D(-1) / D(2)) * r3v ** 2 * r9v \
        + (D(-1)) * r3v * r4v * r8v \
        + (D(-1)) * r3v * r5v * r7v \
        + (D(-1) / D(2)) * r3v * r6v ** 2 \
        + (D(-1) / D(2)) * r4v ** 2 * r7v \
        + (D(-1)) * r4v * r5v * r6v \
        + (D(-1) / D(6)) * r5v ** 3 \
        + (D(1) / D(24)) * r1v ** 4 * r11v \
        + (D(1) / D(6)) * r1v ** 3 * r2v * r10v \
        + (D(1) / D(6)) * r1v ** 3 * r3v * r9v \
        + (D(1) / D(6)) * r1v ** 3 * r4v * r8v \
        + (D(1) / D(6)) * r1v ** 3 * r5v * r7v \
        + (D(1) / D(12)) * r1v ** 3 * r6v ** 2 \
        + (D(1) / D(4)) * r1v ** 2 * r2v ** 2 * r9v \
        + (D(1) / D(2)) * r1v ** 2 * r2v * r3v * r8v \
        + (D(1) / D(2)) * r1v ** 2 * r2v * r4v * r7v \
        + (D(1) / D(2)) * r1v ** 2 * r2v * r5v * r6v \
        + (D(1) / D(4)) * r1v ** 2 * r3v ** 2 * r7v \
        + (D(1) / D(2)) * r1v ** 2 * r3v * r4v * r6v \
        + (D(1) / D(4)) * r1v ** 2 * r3v * r5v ** 2 \
        + (D(1) / D(4)) * r1v ** 2 * r4v ** 2 * r5v \
        + (D(1) / D(6)) * r1v * r2v ** 3 * r8v \
        + (D(1) / D(2)) * r1v * r2v ** 2 * r3v * r7v \
        + (D(1) / D(2)) * r1v * r2v ** 2 * r4v * r6v \
        + (D(1) / D(4)) * r1v * r2v ** 2 * r5v ** 2 \
        + (D(1) / D(2)) * r1v * r2v * r3v ** 2 * r6v \
        + (D(1)) * r1v * r2v * r3v * r4v * r5v \
        + (D(1) / D(6)) * r1v * r2v * r4v ** 3 \
        + (D(1) / D(6)) * r1v * r3v ** 3 * r5v \
        + (D(1) / D(4)) * r1v * r3v ** 2 * r4v ** 2 \
        + (D(1) / D(24)) * r2v ** 4 * r7v \
        + (D(1) / D(6)) * r2v ** 3 * r3v * r6v \
        + (D(1) / D(6)) * r2v ** 3 * r4v * r5v \
        + (D(1) / D(4)) * r2v ** 2 * r3v ** 2 * r5v \
        + (D(1) / D(4)) * r2v ** 2 * r3v * r4v ** 2 \
        + (D(1) / D(6)) * r2v * r3v ** 3 * r4v \
        + (D(1) / D(120)) * r3v ** 5 \
        + (D(-1) / D(720)) * r1v ** 6 * r9v \
        + (D(-1) / D(120)) * r1v ** 5 * r2v * r8v \
        + (D(-1) / D(120)) * r1v ** 5 * r3v * r7v \
        + (D(-1) / D(120)) * r1v ** 5 * r4v * r6v \
        + (D(-1) / D(240)) * r1v ** 5 * r5v ** 2 \
        + (D(-1) / D(48)) * r1v ** 4 * r2v ** 2 * r7v \
        + (D(-1) / D(24)) * r1v ** 4 * r2v * r3v * r6v \
        + (D(-1) / D(24)) * r1v ** 4 * r2v * r4v * r5v \
        + (D(-1) / D(48)) * r1v ** 4 * r3v ** 2 * r5v \
        + (D(-1) / D(48)) * r1v ** 4 * r3v * r4v ** 2 \
        + (D(-1) / D(36)) * r1v ** 3 * r2v ** 3 * r6v \
        + (D(-1) / D(12)) * r1v ** 3 * r2v ** 2 * r3v * r5v \
        + (D(-1) / D(24)) * r1v ** 3 * r2v ** 2 * r4v ** 2 \
        + (D(-1) / D(12)) * r1v ** 3 * r2v * r3v ** 2 * r4v \
        + (D(-1) / D(144)) * r1v ** 3 * r3v ** 4 \
        + (D(-1) / D(48)) * r1v ** 2 * r2v ** 4 * r5v \
        + (D(-1) / D(12)) * r1v ** 2 * r2v ** 3 * r3v * r4v \
        + (D(-1) / D(24)) * r1v ** 2 * r2v ** 2 * r3v ** 3 \
        + (D(-1) / D(120)) * r1v * r2v ** 5 * r4v \
        + (D(-1) / D(48)) * r1v * r2v ** 4 * r3v ** 2 \
        + (D(-1) / D(720)) * r2v ** 6 * r3v \
        + (D(1) / D(40320)) * r1v ** 8 * r7v \
        + (D(1) / D(5040)) * r1v ** 7 * r2v * r6v \
        + (D(1) / D(5040)) * r1v ** 7 * r3v * r5v \
        + (D(1) / D(10080)) * r1v ** 7 * r4v ** 2 \
        + (D(1) / D(1440)) * r1v ** 6 * r2v ** 2 * r5v \
        + (D(1) / D(720)) * r1v ** 6 * r2v * r3v * r4v \
        + (D(1) / D(4320)) * r1v ** 6 * r3v ** 3 \
        + (D(1) / D(720)) * r1v ** 5 * r2v ** 3 * r4v \
        + (D(1) / D(480)) * r1v ** 5 * r2v ** 2 * r3v ** 2 \
        + (D(1) / D(576)) * r1v ** 4 * r2v ** 4 * r3v \
        + (D(1) / D(4320)) * r1v ** 3 * r2v ** 6 \
        + (D(-1) / D(3628800)) * r1v ** 10 * r5v \
        + (D(-1) / D(362880)) * r1v ** 9 * r2v * r4v \
        + (D(-1) / D(725760)) * r1v ** 9 * r3v ** 2 \
        + (D(-1) / D(80640)) * r1v ** 8 * r2v ** 2 * r3v \
        + (D(-1) / D(120960)) * r1v ** 7 * r2v ** 4 \
        + (D(1) / D(479001600)) * r1v ** 12 * r3v \
        + (D(1) / D(79833600)) * r1v ** 11 * r2v ** 2 \
        + (D(-1) / D(1307674368000)) * r1v ** 15
        )
        ) \
        + 2 * (sinA * Y15 + X1 * Y14 + X2 * Y13 + X3 * Y12 + X4 * Y11
               + X5 * Y10 + X6 * Y9 + X7 * Y8 + X8 * Y7 + X9 * Y6
               + X10 * Y5 + X11 * Y4 + X12 * Y3 + X13 * Y2 + X14 * Y1
               + X15 * sinB)
    p16v = TAU * (b ** 16 + 2 * b ** 15)
    q16v = TAU * (b ** 16 + b ** 15 * half)
    r16v = 2 * TAU * b ** 15
    X16 = sinA * (
        (D(-1)) * p1v * p15v \
        + (D(-1)) * p2v * p14v \
        + (D(-1)) * p3v * p13v \
        + (D(-1)) * p4v * p12v \
        + (D(-1)) * p5v * p11v \
        + (D(-1)) * p6v * p10v \
        + (D(-1)) * p7v * p9v \
        + (D(-1) / D(2)) * p8v ** 2 \
        + (D(1) / D(6)) * p1v ** 3 * p13v \
        + (D(1) / D(2)) * p1v ** 2 * p2v * p12v \
        + (D(1) / D(2)) * p1v ** 2 * p3v * p11v \
        + (D(1) / D(2)) * p1v ** 2 * p4v * p10v \
        + (D(1) / D(2)) * p1v ** 2 * p5v * p9v \
        + (D(1) / D(2)) * p1v ** 2 * p6v * p8v \
        + (D(1) / D(4)) * p1v ** 2 * p7v ** 2 \
        + (D(1) / D(2)) * p1v * p2v ** 2 * p11v \
        + (D(1)) * p1v * p2v * p3v * p10v \
        + (D(1)) * p1v * p2v * p4v * p9v \
        + (D(1)) * p1v * p2v * p5v * p8v \
        + (D(1)) * p1v * p2v * p6v * p7v \
        + (D(1) / D(2)) * p1v * p3v ** 2 * p9v \
        + (D(1)) * p1v * p3v * p4v * p8v \
        + (D(1)) * p1v * p3v * p5v * p7v \
        + (D(1) / D(2)) * p1v * p3v * p6v ** 2 \
        + (D(1) / D(2)) * p1v * p4v ** 2 * p7v \
        + (D(1)) * p1v * p4v * p5v * p6v \
        + (D(1) / D(6)) * p1v * p5v ** 3 \
        + (D(1) / D(6)) * p2v ** 3 * p10v \
        + (D(1) / D(2)) * p2v ** 2 * p3v * p9v \
        + (D(1) / D(2)) * p2v ** 2 * p4v * p8v \
        + (D(1) / D(2)) * p2v ** 2 * p5v * p7v \
        + (D(1) / D(4)) * p2v ** 2 * p6v ** 2 \
        + (D(1) / D(2)) * p2v * p3v ** 2 * p8v \
        + (D(1)) * p2v * p3v * p4v * p7v \
        + (D(1)) * p2v * p3v * p5v * p6v \
        + (D(1) / D(2)) * p2v * p4v ** 2 * p6v \
        + (D(1) / D(2)) * p2v * p4v * p5v ** 2 \
        + (D(1) / D(6)) * p3v ** 3 * p7v \
        + (D(1) / D(2)) * p3v ** 2 * p4v * p6v \
        + (D(1) / D(4)) * p3v ** 2 * p5v ** 2 \
        + (D(1) / D(2)) * p3v * p4v ** 2 * p5v \
        + (D(1) / D(24)) * p4v ** 4 \
        + (D(-1) / D(120)) * p1v ** 5 * p11v \
        + (D(-1) / D(24)) * p1v ** 4 * p2v * p10v \
        + (D(-1) / D(24)) * p1v ** 4 * p3v * p9v \
        + (D(-1) / D(24)) * p1v ** 4 * p4v * p8v \
        + (D(-1) / D(24)) * p1v ** 4 * p5v * p7v \
        + (D(-1) / D(48)) * p1v ** 4 * p6v ** 2 \
        + (D(-1) / D(12)) * p1v ** 3 * p2v ** 2 * p9v \
        + (D(-1) / D(6)) * p1v ** 3 * p2v * p3v * p8v \
        + (D(-1) / D(6)) * p1v ** 3 * p2v * p4v * p7v \
        + (D(-1) / D(6)) * p1v ** 3 * p2v * p5v * p6v \
        + (D(-1) / D(12)) * p1v ** 3 * p3v ** 2 * p7v \
        + (D(-1) / D(6)) * p1v ** 3 * p3v * p4v * p6v \
        + (D(-1) / D(12)) * p1v ** 3 * p3v * p5v ** 2 \
        + (D(-1) / D(12)) * p1v ** 3 * p4v ** 2 * p5v \
        + (D(-1) / D(12)) * p1v ** 2 * p2v ** 3 * p8v \
        + (D(-1) / D(4)) * p1v ** 2 * p2v ** 2 * p3v * p7v \
        + (D(-1) / D(4)) * p1v ** 2 * p2v ** 2 * p4v * p6v \
        + (D(-1) / D(8)) * p1v ** 2 * p2v ** 2 * p5v ** 2 \
        + (D(-1) / D(4)) * p1v ** 2 * p2v * p3v ** 2 * p6v \
        + (D(-1) / D(2)) * p1v ** 2 * p2v * p3v * p4v * p5v \
        + (D(-1) / D(12)) * p1v ** 2 * p2v * p4v ** 3 \
        + (D(-1) / D(12)) * p1v ** 2 * p3v ** 3 * p5v \
        + (D(-1) / D(8)) * p1v ** 2 * p3v ** 2 * p4v ** 2 \
        + (D(-1) / D(24)) * p1v * p2v ** 4 * p7v \
        + (D(-1) / D(6)) * p1v * p2v ** 3 * p3v * p6v \
        + (D(-1) / D(6)) * p1v * p2v ** 3 * p4v * p5v \
        + (D(-1) / D(4)) * p1v * p2v ** 2 * p3v ** 2 * p5v \
        + (D(-1) / D(4)) * p1v * p2v ** 2 * p3v * p4v ** 2 \
        + (D(-1) / D(6)) * p1v * p2v * p3v ** 3 * p4v \
        + (D(-1) / D(120)) * p1v * p3v ** 5 \
        + (D(-1) / D(120)) * p2v ** 5 * p6v \
        + (D(-1) / D(24)) * p2v ** 4 * p3v * p5v \
        + (D(-1) / D(48)) * p2v ** 4 * p4v ** 2 \
        + (D(-1) / D(12)) * p2v ** 3 * p3v ** 2 * p4v \
        + (D(-1) / D(48)) * p2v ** 2 * p3v ** 4 \
        + (D(1) / D(5040)) * p1v ** 7 * p9v \
        + (D(1) / D(720)) * p1v ** 6 * p2v * p8v \
        + (D(1) / D(720)) * p1v ** 6 * p3v * p7v \
        + (D(1) / D(720)) * p1v ** 6 * p4v * p6v \
        + (D(1) / D(1440)) * p1v ** 6 * p5v ** 2 \
        + (D(1) / D(240)) * p1v ** 5 * p2v ** 2 * p7v \
        + (D(1) / D(120)) * p1v ** 5 * p2v * p3v * p6v \
        + (D(1) / D(120)) * p1v ** 5 * p2v * p4v * p5v \
        + (D(1) / D(240)) * p1v ** 5 * p3v ** 2 * p5v \
        + (D(1) / D(240)) * p1v ** 5 * p3v * p4v ** 2 \
        + (D(1) / D(144)) * p1v ** 4 * p2v ** 3 * p6v \
        + (D(1) / D(48)) * p1v ** 4 * p2v ** 2 * p3v * p5v \
        + (D(1) / D(96)) * p1v ** 4 * p2v ** 2 * p4v ** 2 \
        + (D(1) / D(48)) * p1v ** 4 * p2v * p3v ** 2 * p4v \
        + (D(1) / D(576)) * p1v ** 4 * p3v ** 4 \
        + (D(1) / D(144)) * p1v ** 3 * p2v ** 4 * p5v \
        + (D(1) / D(36)) * p1v ** 3 * p2v ** 3 * p3v * p4v \
        + (D(1) / D(72)) * p1v ** 3 * p2v ** 2 * p3v ** 3 \
        + (D(1) / D(240)) * p1v ** 2 * p2v ** 5 * p4v \
        + (D(1) / D(96)) * p1v ** 2 * p2v ** 4 * p3v ** 2 \
        + (D(1) / D(720)) * p1v * p2v ** 6 * p3v \
        + (D(1) / D(40320)) * p2v ** 8 \
        + (D(-1) / D(362880)) * p1v ** 9 * p7v \
        + (D(-1) / D(40320)) * p1v ** 8 * p2v * p6v \
        + (D(-1) / D(40320)) * p1v ** 8 * p3v * p5v \
        + (D(-1) / D(80640)) * p1v ** 8 * p4v ** 2 \
        + (D(-1) / D(10080)) * p1v ** 7 * p2v ** 2 * p5v \
        + (D(-1) / D(5040)) * p1v ** 7 * p2v * p3v * p4v \
        + (D(-1) / D(30240)) * p1v ** 7 * p3v ** 3 \
        + (D(-1) / D(4320)) * p1v ** 6 * p2v ** 3 * p4v \
        + (D(-1) / D(2880)) * p1v ** 6 * p2v ** 2 * p3v ** 2 \
        + (D(-1) / D(2880)) * p1v ** 5 * p2v ** 4 * p3v \
        + (D(-1) / D(17280)) * p1v ** 4 * p2v ** 6 \
        + (D(1) / D(39916800)) * p1v ** 11 * p5v \
        + (D(1) / D(3628800)) * p1v ** 10 * p2v * p4v \
        + (D(1) / D(7257600)) * p1v ** 10 * p3v ** 2 \
        + (D(1) / D(725760)) * p1v ** 9 * p2v ** 2 * p3v \
        + (D(1) / D(967680)) * p1v ** 8 * p2v ** 4 \
        + (D(-1) / D(6227020800)) * p1v ** 13 * p3v \
        + (D(-1) / D(958003200)) * p1v ** 12 * p2v ** 2 \
        + (D(1) / D(20922789888000)) * p1v ** 16
        ) \
        + cosA * (
        p16v \
        + (D(-1) / D(2)) * p1v ** 2 * p14v \
        + (D(-1)) * p1v * p2v * p13v \
        + (D(-1)) * p1v * p3v * p12v \
        + (D(-1)) * p1v * p4v * p11v \
        + (D(-1)) * p1v * p5v * p10v \
        + (D(-1)) * p1v * p6v * p9v \
        + (D(-1)) * p1v * p7v * p8v \
        + (D(-1) / D(2)) * p2v ** 2 * p12v \
        + (D(-1)) * p2v * p3v * p11v \
        + (D(-1)) * p2v * p4v * p10v \
        + (D(-1)) * p2v * p5v * p9v \
        + (D(-1)) * p2v * p6v * p8v \
        + (D(-1) / D(2)) * p2v * p7v ** 2 \
        + (D(-1) / D(2)) * p3v ** 2 * p10v \
        + (D(-1)) * p3v * p4v * p9v \
        + (D(-1)) * p3v * p5v * p8v \
        + (D(-1)) * p3v * p6v * p7v \
        + (D(-1) / D(2)) * p4v ** 2 * p8v \
        + (D(-1)) * p4v * p5v * p7v \
        + (D(-1) / D(2)) * p4v * p6v ** 2 \
        + (D(-1) / D(2)) * p5v ** 2 * p6v \
        + (D(1) / D(24)) * p1v ** 4 * p12v \
        + (D(1) / D(6)) * p1v ** 3 * p2v * p11v \
        + (D(1) / D(6)) * p1v ** 3 * p3v * p10v \
        + (D(1) / D(6)) * p1v ** 3 * p4v * p9v \
        + (D(1) / D(6)) * p1v ** 3 * p5v * p8v \
        + (D(1) / D(6)) * p1v ** 3 * p6v * p7v \
        + (D(1) / D(4)) * p1v ** 2 * p2v ** 2 * p10v \
        + (D(1) / D(2)) * p1v ** 2 * p2v * p3v * p9v \
        + (D(1) / D(2)) * p1v ** 2 * p2v * p4v * p8v \
        + (D(1) / D(2)) * p1v ** 2 * p2v * p5v * p7v \
        + (D(1) / D(4)) * p1v ** 2 * p2v * p6v ** 2 \
        + (D(1) / D(4)) * p1v ** 2 * p3v ** 2 * p8v \
        + (D(1) / D(2)) * p1v ** 2 * p3v * p4v * p7v \
        + (D(1) / D(2)) * p1v ** 2 * p3v * p5v * p6v \
        + (D(1) / D(4)) * p1v ** 2 * p4v ** 2 * p6v \
        + (D(1) / D(4)) * p1v ** 2 * p4v * p5v ** 2 \
        + (D(1) / D(6)) * p1v * p2v ** 3 * p9v \
        + (D(1) / D(2)) * p1v * p2v ** 2 * p3v * p8v \
        + (D(1) / D(2)) * p1v * p2v ** 2 * p4v * p7v \
        + (D(1) / D(2)) * p1v * p2v ** 2 * p5v * p6v \
        + (D(1) / D(2)) * p1v * p2v * p3v ** 2 * p7v \
        + (D(1)) * p1v * p2v * p3v * p4v * p6v \
        + (D(1) / D(2)) * p1v * p2v * p3v * p5v ** 2 \
        + (D(1) / D(2)) * p1v * p2v * p4v ** 2 * p5v \
        + (D(1) / D(6)) * p1v * p3v ** 3 * p6v \
        + (D(1) / D(2)) * p1v * p3v ** 2 * p4v * p5v \
        + (D(1) / D(6)) * p1v * p3v * p4v ** 3 \
        + (D(1) / D(24)) * p2v ** 4 * p8v \
        + (D(1) / D(6)) * p2v ** 3 * p3v * p7v \
        + (D(1) / D(6)) * p2v ** 3 * p4v * p6v \
        + (D(1) / D(12)) * p2v ** 3 * p5v ** 2 \
        + (D(1) / D(4)) * p2v ** 2 * p3v ** 2 * p6v \
        + (D(1) / D(2)) * p2v ** 2 * p3v * p4v * p5v \
        + (D(1) / D(12)) * p2v ** 2 * p4v ** 3 \
        + (D(1) / D(6)) * p2v * p3v ** 3 * p5v \
        + (D(1) / D(4)) * p2v * p3v ** 2 * p4v ** 2 \
        + (D(1) / D(24)) * p3v ** 4 * p4v \
        + (D(-1) / D(720)) * p1v ** 6 * p10v \
        + (D(-1) / D(120)) * p1v ** 5 * p2v * p9v \
        + (D(-1) / D(120)) * p1v ** 5 * p3v * p8v \
        + (D(-1) / D(120)) * p1v ** 5 * p4v * p7v \
        + (D(-1) / D(120)) * p1v ** 5 * p5v * p6v \
        + (D(-1) / D(48)) * p1v ** 4 * p2v ** 2 * p8v \
        + (D(-1) / D(24)) * p1v ** 4 * p2v * p3v * p7v \
        + (D(-1) / D(24)) * p1v ** 4 * p2v * p4v * p6v \
        + (D(-1) / D(48)) * p1v ** 4 * p2v * p5v ** 2 \
        + (D(-1) / D(48)) * p1v ** 4 * p3v ** 2 * p6v \
        + (D(-1) / D(24)) * p1v ** 4 * p3v * p4v * p5v \
        + (D(-1) / D(144)) * p1v ** 4 * p4v ** 3 \
        + (D(-1) / D(36)) * p1v ** 3 * p2v ** 3 * p7v \
        + (D(-1) / D(12)) * p1v ** 3 * p2v ** 2 * p3v * p6v \
        + (D(-1) / D(12)) * p1v ** 3 * p2v ** 2 * p4v * p5v \
        + (D(-1) / D(12)) * p1v ** 3 * p2v * p3v ** 2 * p5v \
        + (D(-1) / D(12)) * p1v ** 3 * p2v * p3v * p4v ** 2 \
        + (D(-1) / D(36)) * p1v ** 3 * p3v ** 3 * p4v \
        + (D(-1) / D(48)) * p1v ** 2 * p2v ** 4 * p6v \
        + (D(-1) / D(12)) * p1v ** 2 * p2v ** 3 * p3v * p5v \
        + (D(-1) / D(24)) * p1v ** 2 * p2v ** 3 * p4v ** 2 \
        + (D(-1) / D(8)) * p1v ** 2 * p2v ** 2 * p3v ** 2 * p4v \
        + (D(-1) / D(48)) * p1v ** 2 * p2v * p3v ** 4 \
        + (D(-1) / D(120)) * p1v * p2v ** 5 * p5v \
        + (D(-1) / D(24)) * p1v * p2v ** 4 * p3v * p4v \
        + (D(-1) / D(36)) * p1v * p2v ** 3 * p3v ** 3 \
        + (D(-1) / D(720)) * p2v ** 6 * p4v \
        + (D(-1) / D(240)) * p2v ** 5 * p3v ** 2 \
        + (D(1) / D(40320)) * p1v ** 8 * p8v \
        + (D(1) / D(5040)) * p1v ** 7 * p2v * p7v \
        + (D(1) / D(5040)) * p1v ** 7 * p3v * p6v \
        + (D(1) / D(5040)) * p1v ** 7 * p4v * p5v \
        + (D(1) / D(1440)) * p1v ** 6 * p2v ** 2 * p6v \
        + (D(1) / D(720)) * p1v ** 6 * p2v * p3v * p5v \
        + (D(1) / D(1440)) * p1v ** 6 * p2v * p4v ** 2 \
        + (D(1) / D(1440)) * p1v ** 6 * p3v ** 2 * p4v \
        + (D(1) / D(720)) * p1v ** 5 * p2v ** 3 * p5v \
        + (D(1) / D(240)) * p1v ** 5 * p2v ** 2 * p3v * p4v \
        + (D(1) / D(720)) * p1v ** 5 * p2v * p3v ** 3 \
        + (D(1) / D(576)) * p1v ** 4 * p2v ** 4 * p4v \
        + (D(1) / D(288)) * p1v ** 4 * p2v ** 3 * p3v ** 2 \
        + (D(1) / D(720)) * p1v ** 3 * p2v ** 5 * p3v \
        + (D(1) / D(10080)) * p1v ** 2 * p2v ** 7 \
        + (D(-1) / D(3628800)) * p1v ** 10 * p6v \
        + (D(-1) / D(362880)) * p1v ** 9 * p2v * p5v \
        + (D(-1) / D(362880)) * p1v ** 9 * p3v * p4v \
        + (D(-1) / D(80640)) * p1v ** 8 * p2v ** 2 * p4v \
        + (D(-1) / D(80640)) * p1v ** 8 * p2v * p3v ** 2 \
        + (D(-1) / D(30240)) * p1v ** 7 * p2v ** 3 * p3v \
        + (D(-1) / D(86400)) * p1v ** 6 * p2v ** 5 \
        + (D(1) / D(479001600)) * p1v ** 12 * p4v \
        + (D(1) / D(39916800)) * p1v ** 11 * p2v * p3v \
        + (D(1) / D(21772800)) * p1v ** 10 * p2v ** 3 \
        + (D(-1) / D(87178291200)) * p1v ** 14 * p2v
        )
    Y16 = sinB * (
        (D(-1)) * q1v * q15v \
        + (D(-1)) * q2v * q14v \
        + (D(-1)) * q3v * q13v \
        + (D(-1)) * q4v * q12v \
        + (D(-1)) * q5v * q11v \
        + (D(-1)) * q6v * q10v \
        + (D(-1)) * q7v * q9v \
        + (D(-1) / D(2)) * q8v ** 2 \
        + (D(1) / D(6)) * q1v ** 3 * q13v \
        + (D(1) / D(2)) * q1v ** 2 * q2v * q12v \
        + (D(1) / D(2)) * q1v ** 2 * q3v * q11v \
        + (D(1) / D(2)) * q1v ** 2 * q4v * q10v \
        + (D(1) / D(2)) * q1v ** 2 * q5v * q9v \
        + (D(1) / D(2)) * q1v ** 2 * q6v * q8v \
        + (D(1) / D(4)) * q1v ** 2 * q7v ** 2 \
        + (D(1) / D(2)) * q1v * q2v ** 2 * q11v \
        + (D(1)) * q1v * q2v * q3v * q10v \
        + (D(1)) * q1v * q2v * q4v * q9v \
        + (D(1)) * q1v * q2v * q5v * q8v \
        + (D(1)) * q1v * q2v * q6v * q7v \
        + (D(1) / D(2)) * q1v * q3v ** 2 * q9v \
        + (D(1)) * q1v * q3v * q4v * q8v \
        + (D(1)) * q1v * q3v * q5v * q7v \
        + (D(1) / D(2)) * q1v * q3v * q6v ** 2 \
        + (D(1) / D(2)) * q1v * q4v ** 2 * q7v \
        + (D(1)) * q1v * q4v * q5v * q6v \
        + (D(1) / D(6)) * q1v * q5v ** 3 \
        + (D(1) / D(6)) * q2v ** 3 * q10v \
        + (D(1) / D(2)) * q2v ** 2 * q3v * q9v \
        + (D(1) / D(2)) * q2v ** 2 * q4v * q8v \
        + (D(1) / D(2)) * q2v ** 2 * q5v * q7v \
        + (D(1) / D(4)) * q2v ** 2 * q6v ** 2 \
        + (D(1) / D(2)) * q2v * q3v ** 2 * q8v \
        + (D(1)) * q2v * q3v * q4v * q7v \
        + (D(1)) * q2v * q3v * q5v * q6v \
        + (D(1) / D(2)) * q2v * q4v ** 2 * q6v \
        + (D(1) / D(2)) * q2v * q4v * q5v ** 2 \
        + (D(1) / D(6)) * q3v ** 3 * q7v \
        + (D(1) / D(2)) * q3v ** 2 * q4v * q6v \
        + (D(1) / D(4)) * q3v ** 2 * q5v ** 2 \
        + (D(1) / D(2)) * q3v * q4v ** 2 * q5v \
        + (D(1) / D(24)) * q4v ** 4 \
        + (D(-1) / D(120)) * q1v ** 5 * q11v \
        + (D(-1) / D(24)) * q1v ** 4 * q2v * q10v \
        + (D(-1) / D(24)) * q1v ** 4 * q3v * q9v \
        + (D(-1) / D(24)) * q1v ** 4 * q4v * q8v \
        + (D(-1) / D(24)) * q1v ** 4 * q5v * q7v \
        + (D(-1) / D(48)) * q1v ** 4 * q6v ** 2 \
        + (D(-1) / D(12)) * q1v ** 3 * q2v ** 2 * q9v \
        + (D(-1) / D(6)) * q1v ** 3 * q2v * q3v * q8v \
        + (D(-1) / D(6)) * q1v ** 3 * q2v * q4v * q7v \
        + (D(-1) / D(6)) * q1v ** 3 * q2v * q5v * q6v \
        + (D(-1) / D(12)) * q1v ** 3 * q3v ** 2 * q7v \
        + (D(-1) / D(6)) * q1v ** 3 * q3v * q4v * q6v \
        + (D(-1) / D(12)) * q1v ** 3 * q3v * q5v ** 2 \
        + (D(-1) / D(12)) * q1v ** 3 * q4v ** 2 * q5v \
        + (D(-1) / D(12)) * q1v ** 2 * q2v ** 3 * q8v \
        + (D(-1) / D(4)) * q1v ** 2 * q2v ** 2 * q3v * q7v \
        + (D(-1) / D(4)) * q1v ** 2 * q2v ** 2 * q4v * q6v \
        + (D(-1) / D(8)) * q1v ** 2 * q2v ** 2 * q5v ** 2 \
        + (D(-1) / D(4)) * q1v ** 2 * q2v * q3v ** 2 * q6v \
        + (D(-1) / D(2)) * q1v ** 2 * q2v * q3v * q4v * q5v \
        + (D(-1) / D(12)) * q1v ** 2 * q2v * q4v ** 3 \
        + (D(-1) / D(12)) * q1v ** 2 * q3v ** 3 * q5v \
        + (D(-1) / D(8)) * q1v ** 2 * q3v ** 2 * q4v ** 2 \
        + (D(-1) / D(24)) * q1v * q2v ** 4 * q7v \
        + (D(-1) / D(6)) * q1v * q2v ** 3 * q3v * q6v \
        + (D(-1) / D(6)) * q1v * q2v ** 3 * q4v * q5v \
        + (D(-1) / D(4)) * q1v * q2v ** 2 * q3v ** 2 * q5v \
        + (D(-1) / D(4)) * q1v * q2v ** 2 * q3v * q4v ** 2 \
        + (D(-1) / D(6)) * q1v * q2v * q3v ** 3 * q4v \
        + (D(-1) / D(120)) * q1v * q3v ** 5 \
        + (D(-1) / D(120)) * q2v ** 5 * q6v \
        + (D(-1) / D(24)) * q2v ** 4 * q3v * q5v \
        + (D(-1) / D(48)) * q2v ** 4 * q4v ** 2 \
        + (D(-1) / D(12)) * q2v ** 3 * q3v ** 2 * q4v \
        + (D(-1) / D(48)) * q2v ** 2 * q3v ** 4 \
        + (D(1) / D(5040)) * q1v ** 7 * q9v \
        + (D(1) / D(720)) * q1v ** 6 * q2v * q8v \
        + (D(1) / D(720)) * q1v ** 6 * q3v * q7v \
        + (D(1) / D(720)) * q1v ** 6 * q4v * q6v \
        + (D(1) / D(1440)) * q1v ** 6 * q5v ** 2 \
        + (D(1) / D(240)) * q1v ** 5 * q2v ** 2 * q7v \
        + (D(1) / D(120)) * q1v ** 5 * q2v * q3v * q6v \
        + (D(1) / D(120)) * q1v ** 5 * q2v * q4v * q5v \
        + (D(1) / D(240)) * q1v ** 5 * q3v ** 2 * q5v \
        + (D(1) / D(240)) * q1v ** 5 * q3v * q4v ** 2 \
        + (D(1) / D(144)) * q1v ** 4 * q2v ** 3 * q6v \
        + (D(1) / D(48)) * q1v ** 4 * q2v ** 2 * q3v * q5v \
        + (D(1) / D(96)) * q1v ** 4 * q2v ** 2 * q4v ** 2 \
        + (D(1) / D(48)) * q1v ** 4 * q2v * q3v ** 2 * q4v \
        + (D(1) / D(576)) * q1v ** 4 * q3v ** 4 \
        + (D(1) / D(144)) * q1v ** 3 * q2v ** 4 * q5v \
        + (D(1) / D(36)) * q1v ** 3 * q2v ** 3 * q3v * q4v \
        + (D(1) / D(72)) * q1v ** 3 * q2v ** 2 * q3v ** 3 \
        + (D(1) / D(240)) * q1v ** 2 * q2v ** 5 * q4v \
        + (D(1) / D(96)) * q1v ** 2 * q2v ** 4 * q3v ** 2 \
        + (D(1) / D(720)) * q1v * q2v ** 6 * q3v \
        + (D(1) / D(40320)) * q2v ** 8 \
        + (D(-1) / D(362880)) * q1v ** 9 * q7v \
        + (D(-1) / D(40320)) * q1v ** 8 * q2v * q6v \
        + (D(-1) / D(40320)) * q1v ** 8 * q3v * q5v \
        + (D(-1) / D(80640)) * q1v ** 8 * q4v ** 2 \
        + (D(-1) / D(10080)) * q1v ** 7 * q2v ** 2 * q5v \
        + (D(-1) / D(5040)) * q1v ** 7 * q2v * q3v * q4v \
        + (D(-1) / D(30240)) * q1v ** 7 * q3v ** 3 \
        + (D(-1) / D(4320)) * q1v ** 6 * q2v ** 3 * q4v \
        + (D(-1) / D(2880)) * q1v ** 6 * q2v ** 2 * q3v ** 2 \
        + (D(-1) / D(2880)) * q1v ** 5 * q2v ** 4 * q3v \
        + (D(-1) / D(17280)) * q1v ** 4 * q2v ** 6 \
        + (D(1) / D(39916800)) * q1v ** 11 * q5v \
        + (D(1) / D(3628800)) * q1v ** 10 * q2v * q4v \
        + (D(1) / D(7257600)) * q1v ** 10 * q3v ** 2 \
        + (D(1) / D(725760)) * q1v ** 9 * q2v ** 2 * q3v \
        + (D(1) / D(967680)) * q1v ** 8 * q2v ** 4 \
        + (D(-1) / D(6227020800)) * q1v ** 13 * q3v \
        + (D(-1) / D(958003200)) * q1v ** 12 * q2v ** 2 \
        + (D(1) / D(20922789888000)) * q1v ** 16
        ) \
        + cosB * (
        q16v \
        + (D(-1) / D(2)) * q1v ** 2 * q14v \
        + (D(-1)) * q1v * q2v * q13v \
        + (D(-1)) * q1v * q3v * q12v \
        + (D(-1)) * q1v * q4v * q11v \
        + (D(-1)) * q1v * q5v * q10v \
        + (D(-1)) * q1v * q6v * q9v \
        + (D(-1)) * q1v * q7v * q8v \
        + (D(-1) / D(2)) * q2v ** 2 * q12v \
        + (D(-1)) * q2v * q3v * q11v \
        + (D(-1)) * q2v * q4v * q10v \
        + (D(-1)) * q2v * q5v * q9v \
        + (D(-1)) * q2v * q6v * q8v \
        + (D(-1) / D(2)) * q2v * q7v ** 2 \
        + (D(-1) / D(2)) * q3v ** 2 * q10v \
        + (D(-1)) * q3v * q4v * q9v \
        + (D(-1)) * q3v * q5v * q8v \
        + (D(-1)) * q3v * q6v * q7v \
        + (D(-1) / D(2)) * q4v ** 2 * q8v \
        + (D(-1)) * q4v * q5v * q7v \
        + (D(-1) / D(2)) * q4v * q6v ** 2 \
        + (D(-1) / D(2)) * q5v ** 2 * q6v \
        + (D(1) / D(24)) * q1v ** 4 * q12v \
        + (D(1) / D(6)) * q1v ** 3 * q2v * q11v \
        + (D(1) / D(6)) * q1v ** 3 * q3v * q10v \
        + (D(1) / D(6)) * q1v ** 3 * q4v * q9v \
        + (D(1) / D(6)) * q1v ** 3 * q5v * q8v \
        + (D(1) / D(6)) * q1v ** 3 * q6v * q7v \
        + (D(1) / D(4)) * q1v ** 2 * q2v ** 2 * q10v \
        + (D(1) / D(2)) * q1v ** 2 * q2v * q3v * q9v \
        + (D(1) / D(2)) * q1v ** 2 * q2v * q4v * q8v \
        + (D(1) / D(2)) * q1v ** 2 * q2v * q5v * q7v \
        + (D(1) / D(4)) * q1v ** 2 * q2v * q6v ** 2 \
        + (D(1) / D(4)) * q1v ** 2 * q3v ** 2 * q8v \
        + (D(1) / D(2)) * q1v ** 2 * q3v * q4v * q7v \
        + (D(1) / D(2)) * q1v ** 2 * q3v * q5v * q6v \
        + (D(1) / D(4)) * q1v ** 2 * q4v ** 2 * q6v \
        + (D(1) / D(4)) * q1v ** 2 * q4v * q5v ** 2 \
        + (D(1) / D(6)) * q1v * q2v ** 3 * q9v \
        + (D(1) / D(2)) * q1v * q2v ** 2 * q3v * q8v \
        + (D(1) / D(2)) * q1v * q2v ** 2 * q4v * q7v \
        + (D(1) / D(2)) * q1v * q2v ** 2 * q5v * q6v \
        + (D(1) / D(2)) * q1v * q2v * q3v ** 2 * q7v \
        + (D(1)) * q1v * q2v * q3v * q4v * q6v \
        + (D(1) / D(2)) * q1v * q2v * q3v * q5v ** 2 \
        + (D(1) / D(2)) * q1v * q2v * q4v ** 2 * q5v \
        + (D(1) / D(6)) * q1v * q3v ** 3 * q6v \
        + (D(1) / D(2)) * q1v * q3v ** 2 * q4v * q5v \
        + (D(1) / D(6)) * q1v * q3v * q4v ** 3 \
        + (D(1) / D(24)) * q2v ** 4 * q8v \
        + (D(1) / D(6)) * q2v ** 3 * q3v * q7v \
        + (D(1) / D(6)) * q2v ** 3 * q4v * q6v \
        + (D(1) / D(12)) * q2v ** 3 * q5v ** 2 \
        + (D(1) / D(4)) * q2v ** 2 * q3v ** 2 * q6v \
        + (D(1) / D(2)) * q2v ** 2 * q3v * q4v * q5v \
        + (D(1) / D(12)) * q2v ** 2 * q4v ** 3 \
        + (D(1) / D(6)) * q2v * q3v ** 3 * q5v \
        + (D(1) / D(4)) * q2v * q3v ** 2 * q4v ** 2 \
        + (D(1) / D(24)) * q3v ** 4 * q4v \
        + (D(-1) / D(720)) * q1v ** 6 * q10v \
        + (D(-1) / D(120)) * q1v ** 5 * q2v * q9v \
        + (D(-1) / D(120)) * q1v ** 5 * q3v * q8v \
        + (D(-1) / D(120)) * q1v ** 5 * q4v * q7v \
        + (D(-1) / D(120)) * q1v ** 5 * q5v * q6v \
        + (D(-1) / D(48)) * q1v ** 4 * q2v ** 2 * q8v \
        + (D(-1) / D(24)) * q1v ** 4 * q2v * q3v * q7v \
        + (D(-1) / D(24)) * q1v ** 4 * q2v * q4v * q6v \
        + (D(-1) / D(48)) * q1v ** 4 * q2v * q5v ** 2 \
        + (D(-1) / D(48)) * q1v ** 4 * q3v ** 2 * q6v \
        + (D(-1) / D(24)) * q1v ** 4 * q3v * q4v * q5v \
        + (D(-1) / D(144)) * q1v ** 4 * q4v ** 3 \
        + (D(-1) / D(36)) * q1v ** 3 * q2v ** 3 * q7v \
        + (D(-1) / D(12)) * q1v ** 3 * q2v ** 2 * q3v * q6v \
        + (D(-1) / D(12)) * q1v ** 3 * q2v ** 2 * q4v * q5v \
        + (D(-1) / D(12)) * q1v ** 3 * q2v * q3v ** 2 * q5v \
        + (D(-1) / D(12)) * q1v ** 3 * q2v * q3v * q4v ** 2 \
        + (D(-1) / D(36)) * q1v ** 3 * q3v ** 3 * q4v \
        + (D(-1) / D(48)) * q1v ** 2 * q2v ** 4 * q6v \
        + (D(-1) / D(12)) * q1v ** 2 * q2v ** 3 * q3v * q5v \
        + (D(-1) / D(24)) * q1v ** 2 * q2v ** 3 * q4v ** 2 \
        + (D(-1) / D(8)) * q1v ** 2 * q2v ** 2 * q3v ** 2 * q4v \
        + (D(-1) / D(48)) * q1v ** 2 * q2v * q3v ** 4 \
        + (D(-1) / D(120)) * q1v * q2v ** 5 * q5v \
        + (D(-1) / D(24)) * q1v * q2v ** 4 * q3v * q4v \
        + (D(-1) / D(36)) * q1v * q2v ** 3 * q3v ** 3 \
        + (D(-1) / D(720)) * q2v ** 6 * q4v \
        + (D(-1) / D(240)) * q2v ** 5 * q3v ** 2 \
        + (D(1) / D(40320)) * q1v ** 8 * q8v \
        + (D(1) / D(5040)) * q1v ** 7 * q2v * q7v \
        + (D(1) / D(5040)) * q1v ** 7 * q3v * q6v \
        + (D(1) / D(5040)) * q1v ** 7 * q4v * q5v \
        + (D(1) / D(1440)) * q1v ** 6 * q2v ** 2 * q6v \
        + (D(1) / D(720)) * q1v ** 6 * q2v * q3v * q5v \
        + (D(1) / D(1440)) * q1v ** 6 * q2v * q4v ** 2 \
        + (D(1) / D(1440)) * q1v ** 6 * q3v ** 2 * q4v \
        + (D(1) / D(720)) * q1v ** 5 * q2v ** 3 * q5v \
        + (D(1) / D(240)) * q1v ** 5 * q2v ** 2 * q3v * q4v \
        + (D(1) / D(720)) * q1v ** 5 * q2v * q3v ** 3 \
        + (D(1) / D(576)) * q1v ** 4 * q2v ** 4 * q4v \
        + (D(1) / D(288)) * q1v ** 4 * q2v ** 3 * q3v ** 2 \
        + (D(1) / D(720)) * q1v ** 3 * q2v ** 5 * q3v \
        + (D(1) / D(10080)) * q1v ** 2 * q2v ** 7 \
        + (D(-1) / D(3628800)) * q1v ** 10 * q6v \
        + (D(-1) / D(362880)) * q1v ** 9 * q2v * q5v \
        + (D(-1) / D(362880)) * q1v ** 9 * q3v * q4v \
        + (D(-1) / D(80640)) * q1v ** 8 * q2v ** 2 * q4v \
        + (D(-1) / D(80640)) * q1v ** 8 * q2v * q3v ** 2 \
        + (D(-1) / D(30240)) * q1v ** 7 * q2v ** 3 * q3v \
        + (D(-1) / D(86400)) * q1v ** 6 * q2v ** 5 \
        + (D(1) / D(479001600)) * q1v ** 12 * q4v \
        + (D(1) / D(39916800)) * q1v ** 11 * q2v * q3v \
        + (D(1) / D(21772800)) * q1v ** 10 * q2v ** 3 \
        + (D(-1) / D(87178291200)) * q1v ** 14 * q2v
        )
    Y = SQ2 * half * (
        (
        (D(-1)) * r1v * r15v \
        + (D(-1)) * r2v * r14v \
        + (D(-1)) * r3v * r13v \
        + (D(-1)) * r4v * r12v \
        + (D(-1)) * r5v * r11v \
        + (D(-1)) * r6v * r10v \
        + (D(-1)) * r7v * r9v \
        + (D(-1) / D(2)) * r8v ** 2 \
        + (D(1) / D(6)) * r1v ** 3 * r13v \
        + (D(1) / D(2)) * r1v ** 2 * r2v * r12v \
        + (D(1) / D(2)) * r1v ** 2 * r3v * r11v \
        + (D(1) / D(2)) * r1v ** 2 * r4v * r10v \
        + (D(1) / D(2)) * r1v ** 2 * r5v * r9v \
        + (D(1) / D(2)) * r1v ** 2 * r6v * r8v \
        + (D(1) / D(4)) * r1v ** 2 * r7v ** 2 \
        + (D(1) / D(2)) * r1v * r2v ** 2 * r11v \
        + (D(1)) * r1v * r2v * r3v * r10v \
        + (D(1)) * r1v * r2v * r4v * r9v \
        + (D(1)) * r1v * r2v * r5v * r8v \
        + (D(1)) * r1v * r2v * r6v * r7v \
        + (D(1) / D(2)) * r1v * r3v ** 2 * r9v \
        + (D(1)) * r1v * r3v * r4v * r8v \
        + (D(1)) * r1v * r3v * r5v * r7v \
        + (D(1) / D(2)) * r1v * r3v * r6v ** 2 \
        + (D(1) / D(2)) * r1v * r4v ** 2 * r7v \
        + (D(1)) * r1v * r4v * r5v * r6v \
        + (D(1) / D(6)) * r1v * r5v ** 3 \
        + (D(1) / D(6)) * r2v ** 3 * r10v \
        + (D(1) / D(2)) * r2v ** 2 * r3v * r9v \
        + (D(1) / D(2)) * r2v ** 2 * r4v * r8v \
        + (D(1) / D(2)) * r2v ** 2 * r5v * r7v \
        + (D(1) / D(4)) * r2v ** 2 * r6v ** 2 \
        + (D(1) / D(2)) * r2v * r3v ** 2 * r8v \
        + (D(1)) * r2v * r3v * r4v * r7v \
        + (D(1)) * r2v * r3v * r5v * r6v \
        + (D(1) / D(2)) * r2v * r4v ** 2 * r6v \
        + (D(1) / D(2)) * r2v * r4v * r5v ** 2 \
        + (D(1) / D(6)) * r3v ** 3 * r7v \
        + (D(1) / D(2)) * r3v ** 2 * r4v * r6v \
        + (D(1) / D(4)) * r3v ** 2 * r5v ** 2 \
        + (D(1) / D(2)) * r3v * r4v ** 2 * r5v \
        + (D(1) / D(24)) * r4v ** 4 \
        + (D(-1) / D(120)) * r1v ** 5 * r11v \
        + (D(-1) / D(24)) * r1v ** 4 * r2v * r10v \
        + (D(-1) / D(24)) * r1v ** 4 * r3v * r9v \
        + (D(-1) / D(24)) * r1v ** 4 * r4v * r8v \
        + (D(-1) / D(24)) * r1v ** 4 * r5v * r7v \
        + (D(-1) / D(48)) * r1v ** 4 * r6v ** 2 \
        + (D(-1) / D(12)) * r1v ** 3 * r2v ** 2 * r9v \
        + (D(-1) / D(6)) * r1v ** 3 * r2v * r3v * r8v \
        + (D(-1) / D(6)) * r1v ** 3 * r2v * r4v * r7v \
        + (D(-1) / D(6)) * r1v ** 3 * r2v * r5v * r6v \
        + (D(-1) / D(12)) * r1v ** 3 * r3v ** 2 * r7v \
        + (D(-1) / D(6)) * r1v ** 3 * r3v * r4v * r6v \
        + (D(-1) / D(12)) * r1v ** 3 * r3v * r5v ** 2 \
        + (D(-1) / D(12)) * r1v ** 3 * r4v ** 2 * r5v \
        + (D(-1) / D(12)) * r1v ** 2 * r2v ** 3 * r8v \
        + (D(-1) / D(4)) * r1v ** 2 * r2v ** 2 * r3v * r7v \
        + (D(-1) / D(4)) * r1v ** 2 * r2v ** 2 * r4v * r6v \
        + (D(-1) / D(8)) * r1v ** 2 * r2v ** 2 * r5v ** 2 \
        + (D(-1) / D(4)) * r1v ** 2 * r2v * r3v ** 2 * r6v \
        + (D(-1) / D(2)) * r1v ** 2 * r2v * r3v * r4v * r5v \
        + (D(-1) / D(12)) * r1v ** 2 * r2v * r4v ** 3 \
        + (D(-1) / D(12)) * r1v ** 2 * r3v ** 3 * r5v \
        + (D(-1) / D(8)) * r1v ** 2 * r3v ** 2 * r4v ** 2 \
        + (D(-1) / D(24)) * r1v * r2v ** 4 * r7v \
        + (D(-1) / D(6)) * r1v * r2v ** 3 * r3v * r6v \
        + (D(-1) / D(6)) * r1v * r2v ** 3 * r4v * r5v \
        + (D(-1) / D(4)) * r1v * r2v ** 2 * r3v ** 2 * r5v \
        + (D(-1) / D(4)) * r1v * r2v ** 2 * r3v * r4v ** 2 \
        + (D(-1) / D(6)) * r1v * r2v * r3v ** 3 * r4v \
        + (D(-1) / D(120)) * r1v * r3v ** 5 \
        + (D(-1) / D(120)) * r2v ** 5 * r6v \
        + (D(-1) / D(24)) * r2v ** 4 * r3v * r5v \
        + (D(-1) / D(48)) * r2v ** 4 * r4v ** 2 \
        + (D(-1) / D(12)) * r2v ** 3 * r3v ** 2 * r4v \
        + (D(-1) / D(48)) * r2v ** 2 * r3v ** 4 \
        + (D(1) / D(5040)) * r1v ** 7 * r9v \
        + (D(1) / D(720)) * r1v ** 6 * r2v * r8v \
        + (D(1) / D(720)) * r1v ** 6 * r3v * r7v \
        + (D(1) / D(720)) * r1v ** 6 * r4v * r6v \
        + (D(1) / D(1440)) * r1v ** 6 * r5v ** 2 \
        + (D(1) / D(240)) * r1v ** 5 * r2v ** 2 * r7v \
        + (D(1) / D(120)) * r1v ** 5 * r2v * r3v * r6v \
        + (D(1) / D(120)) * r1v ** 5 * r2v * r4v * r5v \
        + (D(1) / D(240)) * r1v ** 5 * r3v ** 2 * r5v \
        + (D(1) / D(240)) * r1v ** 5 * r3v * r4v ** 2 \
        + (D(1) / D(144)) * r1v ** 4 * r2v ** 3 * r6v \
        + (D(1) / D(48)) * r1v ** 4 * r2v ** 2 * r3v * r5v \
        + (D(1) / D(96)) * r1v ** 4 * r2v ** 2 * r4v ** 2 \
        + (D(1) / D(48)) * r1v ** 4 * r2v * r3v ** 2 * r4v \
        + (D(1) / D(576)) * r1v ** 4 * r3v ** 4 \
        + (D(1) / D(144)) * r1v ** 3 * r2v ** 4 * r5v \
        + (D(1) / D(36)) * r1v ** 3 * r2v ** 3 * r3v * r4v \
        + (D(1) / D(72)) * r1v ** 3 * r2v ** 2 * r3v ** 3 \
        + (D(1) / D(240)) * r1v ** 2 * r2v ** 5 * r4v \
        + (D(1) / D(96)) * r1v ** 2 * r2v ** 4 * r3v ** 2 \
        + (D(1) / D(720)) * r1v * r2v ** 6 * r3v \
        + (D(1) / D(40320)) * r2v ** 8 \
        + (D(-1) / D(362880)) * r1v ** 9 * r7v \
        + (D(-1) / D(40320)) * r1v ** 8 * r2v * r6v \
        + (D(-1) / D(40320)) * r1v ** 8 * r3v * r5v \
        + (D(-1) / D(80640)) * r1v ** 8 * r4v ** 2 \
        + (D(-1) / D(10080)) * r1v ** 7 * r2v ** 2 * r5v \
        + (D(-1) / D(5040)) * r1v ** 7 * r2v * r3v * r4v \
        + (D(-1) / D(30240)) * r1v ** 7 * r3v ** 3 \
        + (D(-1) / D(4320)) * r1v ** 6 * r2v ** 3 * r4v \
        + (D(-1) / D(2880)) * r1v ** 6 * r2v ** 2 * r3v ** 2 \
        + (D(-1) / D(2880)) * r1v ** 5 * r2v ** 4 * r3v \
        + (D(-1) / D(17280)) * r1v ** 4 * r2v ** 6 \
        + (D(1) / D(39916800)) * r1v ** 11 * r5v \
        + (D(1) / D(3628800)) * r1v ** 10 * r2v * r4v \
        + (D(1) / D(7257600)) * r1v ** 10 * r3v ** 2 \
        + (D(1) / D(725760)) * r1v ** 9 * r2v ** 2 * r3v \
        + (D(1) / D(967680)) * r1v ** 8 * r2v ** 4 \
        + (D(-1) / D(6227020800)) * r1v ** 13 * r3v \
        + (D(-1) / D(958003200)) * r1v ** 12 * r2v ** 2 \
        + (D(1) / D(20922789888000)) * r1v ** 16
        ) \
        + (
        r16v \
        + (D(-1) / D(2)) * r1v ** 2 * r14v \
        + (D(-1)) * r1v * r2v * r13v \
        + (D(-1)) * r1v * r3v * r12v \
        + (D(-1)) * r1v * r4v * r11v \
        + (D(-1)) * r1v * r5v * r10v \
        + (D(-1)) * r1v * r6v * r9v \
        + (D(-1)) * r1v * r7v * r8v \
        + (D(-1) / D(2)) * r2v ** 2 * r12v \
        + (D(-1)) * r2v * r3v * r11v \
        + (D(-1)) * r2v * r4v * r10v \
        + (D(-1)) * r2v * r5v * r9v \
        + (D(-1)) * r2v * r6v * r8v \
        + (D(-1) / D(2)) * r2v * r7v ** 2 \
        + (D(-1) / D(2)) * r3v ** 2 * r10v \
        + (D(-1)) * r3v * r4v * r9v \
        + (D(-1)) * r3v * r5v * r8v \
        + (D(-1)) * r3v * r6v * r7v \
        + (D(-1) / D(2)) * r4v ** 2 * r8v \
        + (D(-1)) * r4v * r5v * r7v \
        + (D(-1) / D(2)) * r4v * r6v ** 2 \
        + (D(-1) / D(2)) * r5v ** 2 * r6v \
        + (D(1) / D(24)) * r1v ** 4 * r12v \
        + (D(1) / D(6)) * r1v ** 3 * r2v * r11v \
        + (D(1) / D(6)) * r1v ** 3 * r3v * r10v \
        + (D(1) / D(6)) * r1v ** 3 * r4v * r9v \
        + (D(1) / D(6)) * r1v ** 3 * r5v * r8v \
        + (D(1) / D(6)) * r1v ** 3 * r6v * r7v \
        + (D(1) / D(4)) * r1v ** 2 * r2v ** 2 * r10v \
        + (D(1) / D(2)) * r1v ** 2 * r2v * r3v * r9v \
        + (D(1) / D(2)) * r1v ** 2 * r2v * r4v * r8v \
        + (D(1) / D(2)) * r1v ** 2 * r2v * r5v * r7v \
        + (D(1) / D(4)) * r1v ** 2 * r2v * r6v ** 2 \
        + (D(1) / D(4)) * r1v ** 2 * r3v ** 2 * r8v \
        + (D(1) / D(2)) * r1v ** 2 * r3v * r4v * r7v \
        + (D(1) / D(2)) * r1v ** 2 * r3v * r5v * r6v \
        + (D(1) / D(4)) * r1v ** 2 * r4v ** 2 * r6v \
        + (D(1) / D(4)) * r1v ** 2 * r4v * r5v ** 2 \
        + (D(1) / D(6)) * r1v * r2v ** 3 * r9v \
        + (D(1) / D(2)) * r1v * r2v ** 2 * r3v * r8v \
        + (D(1) / D(2)) * r1v * r2v ** 2 * r4v * r7v \
        + (D(1) / D(2)) * r1v * r2v ** 2 * r5v * r6v \
        + (D(1) / D(2)) * r1v * r2v * r3v ** 2 * r7v \
        + (D(1)) * r1v * r2v * r3v * r4v * r6v \
        + (D(1) / D(2)) * r1v * r2v * r3v * r5v ** 2 \
        + (D(1) / D(2)) * r1v * r2v * r4v ** 2 * r5v \
        + (D(1) / D(6)) * r1v * r3v ** 3 * r6v \
        + (D(1) / D(2)) * r1v * r3v ** 2 * r4v * r5v \
        + (D(1) / D(6)) * r1v * r3v * r4v ** 3 \
        + (D(1) / D(24)) * r2v ** 4 * r8v \
        + (D(1) / D(6)) * r2v ** 3 * r3v * r7v \
        + (D(1) / D(6)) * r2v ** 3 * r4v * r6v \
        + (D(1) / D(12)) * r2v ** 3 * r5v ** 2 \
        + (D(1) / D(4)) * r2v ** 2 * r3v ** 2 * r6v \
        + (D(1) / D(2)) * r2v ** 2 * r3v * r4v * r5v \
        + (D(1) / D(12)) * r2v ** 2 * r4v ** 3 \
        + (D(1) / D(6)) * r2v * r3v ** 3 * r5v \
        + (D(1) / D(4)) * r2v * r3v ** 2 * r4v ** 2 \
        + (D(1) / D(24)) * r3v ** 4 * r4v \
        + (D(-1) / D(720)) * r1v ** 6 * r10v \
        + (D(-1) / D(120)) * r1v ** 5 * r2v * r9v \
        + (D(-1) / D(120)) * r1v ** 5 * r3v * r8v \
        + (D(-1) / D(120)) * r1v ** 5 * r4v * r7v \
        + (D(-1) / D(120)) * r1v ** 5 * r5v * r6v \
        + (D(-1) / D(48)) * r1v ** 4 * r2v ** 2 * r8v \
        + (D(-1) / D(24)) * r1v ** 4 * r2v * r3v * r7v \
        + (D(-1) / D(24)) * r1v ** 4 * r2v * r4v * r6v \
        + (D(-1) / D(48)) * r1v ** 4 * r2v * r5v ** 2 \
        + (D(-1) / D(48)) * r1v ** 4 * r3v ** 2 * r6v \
        + (D(-1) / D(24)) * r1v ** 4 * r3v * r4v * r5v \
        + (D(-1) / D(144)) * r1v ** 4 * r4v ** 3 \
        + (D(-1) / D(36)) * r1v ** 3 * r2v ** 3 * r7v \
        + (D(-1) / D(12)) * r1v ** 3 * r2v ** 2 * r3v * r6v \
        + (D(-1) / D(12)) * r1v ** 3 * r2v ** 2 * r4v * r5v \
        + (D(-1) / D(12)) * r1v ** 3 * r2v * r3v ** 2 * r5v \
        + (D(-1) / D(12)) * r1v ** 3 * r2v * r3v * r4v ** 2 \
        + (D(-1) / D(36)) * r1v ** 3 * r3v ** 3 * r4v \
        + (D(-1) / D(48)) * r1v ** 2 * r2v ** 4 * r6v \
        + (D(-1) / D(12)) * r1v ** 2 * r2v ** 3 * r3v * r5v \
        + (D(-1) / D(24)) * r1v ** 2 * r2v ** 3 * r4v ** 2 \
        + (D(-1) / D(8)) * r1v ** 2 * r2v ** 2 * r3v ** 2 * r4v \
        + (D(-1) / D(48)) * r1v ** 2 * r2v * r3v ** 4 \
        + (D(-1) / D(120)) * r1v * r2v ** 5 * r5v \
        + (D(-1) / D(24)) * r1v * r2v ** 4 * r3v * r4v \
        + (D(-1) / D(36)) * r1v * r2v ** 3 * r3v ** 3 \
        + (D(-1) / D(720)) * r2v ** 6 * r4v \
        + (D(-1) / D(240)) * r2v ** 5 * r3v ** 2 \
        + (D(1) / D(40320)) * r1v ** 8 * r8v \
        + (D(1) / D(5040)) * r1v ** 7 * r2v * r7v \
        + (D(1) / D(5040)) * r1v ** 7 * r3v * r6v \
        + (D(1) / D(5040)) * r1v ** 7 * r4v * r5v \
        + (D(1) / D(1440)) * r1v ** 6 * r2v ** 2 * r6v \
        + (D(1) / D(720)) * r1v ** 6 * r2v * r3v * r5v \
        + (D(1) / D(1440)) * r1v ** 6 * r2v * r4v ** 2 \
        + (D(1) / D(1440)) * r1v ** 6 * r3v ** 2 * r4v \
        + (D(1) / D(720)) * r1v ** 5 * r2v ** 3 * r5v \
        + (D(1) / D(240)) * r1v ** 5 * r2v ** 2 * r3v * r4v \
        + (D(1) / D(720)) * r1v ** 5 * r2v * r3v ** 3 \
        + (D(1) / D(576)) * r1v ** 4 * r2v ** 4 * r4v \
        + (D(1) / D(288)) * r1v ** 4 * r2v ** 3 * r3v ** 2 \
        + (D(1) / D(720)) * r1v ** 3 * r2v ** 5 * r3v \
        + (D(1) / D(10080)) * r1v ** 2 * r2v ** 7 \
        + (D(-1) / D(3628800)) * r1v ** 10 * r6v \
        + (D(-1) / D(362880)) * r1v ** 9 * r2v * r5v \
        + (D(-1) / D(362880)) * r1v ** 9 * r3v * r4v \
        + (D(-1) / D(80640)) * r1v ** 8 * r2v ** 2 * r4v \
        + (D(-1) / D(80640)) * r1v ** 8 * r2v * r3v ** 2 \
        + (D(-1) / D(30240)) * r1v ** 7 * r2v ** 3 * r3v \
        + (D(-1) / D(86400)) * r1v ** 6 * r2v ** 5 \
        + (D(1) / D(479001600)) * r1v ** 12 * r4v \
        + (D(1) / D(39916800)) * r1v ** 11 * r2v * r3v \
        + (D(1) / D(21772800)) * r1v ** 10 * r2v ** 3 \
        + (D(-1) / D(87178291200)) * r1v ** 14 * r2v
        )
        ) \
        + 2 * (sinA * Y16 + X1 * Y15 + X2 * Y14 + X3 * Y13 + X4 * Y12
               + X5 * Y11 + X6 * Y10 + X7 * Y9 + X8 * Y8 + X9 * Y7
               + X10 * Y6 + X11 * Y5 + X12 * Y4 + X13 * Y3 + X14 * Y2
               + X15 * Y1 + X16 * sinB)
    p17v = TAU * (b ** 17 + 2 * b ** 16)
    q17v = TAU * (b ** 17 + b ** 16 * half)
    r17v = 2 * TAU * b ** 16
    X17 = sinA * (
        (D(-1)) * p1v * p16v \
        + (D(-1)) * p2v * p15v \
        + (D(-1)) * p3v * p14v \
        + (D(-1)) * p4v * p13v \
        + (D(-1)) * p5v * p12v \
        + (D(-1)) * p6v * p11v \
        + (D(-1)) * p7v * p10v \
        + (D(-1)) * p8v * p9v \
        + (D(1) / D(6)) * p1v ** 3 * p14v \
        + (D(1) / D(2)) * p1v ** 2 * p2v * p13v \
        + (D(1) / D(2)) * p1v ** 2 * p3v * p12v \
        + (D(1) / D(2)) * p1v ** 2 * p4v * p11v \
        + (D(1) / D(2)) * p1v ** 2 * p5v * p10v \
        + (D(1) / D(2)) * p1v ** 2 * p6v * p9v \
        + (D(1) / D(2)) * p1v ** 2 * p7v * p8v \
        + (D(1) / D(2)) * p1v * p2v ** 2 * p12v \
        + (D(1)) * p1v * p2v * p3v * p11v \
        + (D(1)) * p1v * p2v * p4v * p10v \
        + (D(1)) * p1v * p2v * p5v * p9v \
        + (D(1)) * p1v * p2v * p6v * p8v \
        + (D(1) / D(2)) * p1v * p2v * p7v ** 2 \
        + (D(1) / D(2)) * p1v * p3v ** 2 * p10v \
        + (D(1)) * p1v * p3v * p4v * p9v \
        + (D(1)) * p1v * p3v * p5v * p8v \
        + (D(1)) * p1v * p3v * p6v * p7v \
        + (D(1) / D(2)) * p1v * p4v ** 2 * p8v \
        + (D(1)) * p1v * p4v * p5v * p7v \
        + (D(1) / D(2)) * p1v * p4v * p6v ** 2 \
        + (D(1) / D(2)) * p1v * p5v ** 2 * p6v \
        + (D(1) / D(6)) * p2v ** 3 * p11v \
        + (D(1) / D(2)) * p2v ** 2 * p3v * p10v \
        + (D(1) / D(2)) * p2v ** 2 * p4v * p9v \
        + (D(1) / D(2)) * p2v ** 2 * p5v * p8v \
        + (D(1) / D(2)) * p2v ** 2 * p6v * p7v \
        + (D(1) / D(2)) * p2v * p3v ** 2 * p9v \
        + (D(1)) * p2v * p3v * p4v * p8v \
        + (D(1)) * p2v * p3v * p5v * p7v \
        + (D(1) / D(2)) * p2v * p3v * p6v ** 2 \
        + (D(1) / D(2)) * p2v * p4v ** 2 * p7v \
        + (D(1)) * p2v * p4v * p5v * p6v \
        + (D(1) / D(6)) * p2v * p5v ** 3 \
        + (D(1) / D(6)) * p3v ** 3 * p8v \
        + (D(1) / D(2)) * p3v ** 2 * p4v * p7v \
        + (D(1) / D(2)) * p3v ** 2 * p5v * p6v \
        + (D(1) / D(2)) * p3v * p4v ** 2 * p6v \
        + (D(1) / D(2)) * p3v * p4v * p5v ** 2 \
        + (D(1) / D(6)) * p4v ** 3 * p5v \
        + (D(-1) / D(120)) * p1v ** 5 * p12v \
        + (D(-1) / D(24)) * p1v ** 4 * p2v * p11v \
        + (D(-1) / D(24)) * p1v ** 4 * p3v * p10v \
        + (D(-1) / D(24)) * p1v ** 4 * p4v * p9v \
        + (D(-1) / D(24)) * p1v ** 4 * p5v * p8v \
        + (D(-1) / D(24)) * p1v ** 4 * p6v * p7v \
        + (D(-1) / D(12)) * p1v ** 3 * p2v ** 2 * p10v \
        + (D(-1) / D(6)) * p1v ** 3 * p2v * p3v * p9v \
        + (D(-1) / D(6)) * p1v ** 3 * p2v * p4v * p8v \
        + (D(-1) / D(6)) * p1v ** 3 * p2v * p5v * p7v \
        + (D(-1) / D(12)) * p1v ** 3 * p2v * p6v ** 2 \
        + (D(-1) / D(12)) * p1v ** 3 * p3v ** 2 * p8v \
        + (D(-1) / D(6)) * p1v ** 3 * p3v * p4v * p7v \
        + (D(-1) / D(6)) * p1v ** 3 * p3v * p5v * p6v \
        + (D(-1) / D(12)) * p1v ** 3 * p4v ** 2 * p6v \
        + (D(-1) / D(12)) * p1v ** 3 * p4v * p5v ** 2 \
        + (D(-1) / D(12)) * p1v ** 2 * p2v ** 3 * p9v \
        + (D(-1) / D(4)) * p1v ** 2 * p2v ** 2 * p3v * p8v \
        + (D(-1) / D(4)) * p1v ** 2 * p2v ** 2 * p4v * p7v \
        + (D(-1) / D(4)) * p1v ** 2 * p2v ** 2 * p5v * p6v \
        + (D(-1) / D(4)) * p1v ** 2 * p2v * p3v ** 2 * p7v \
        + (D(-1) / D(2)) * p1v ** 2 * p2v * p3v * p4v * p6v \
        + (D(-1) / D(4)) * p1v ** 2 * p2v * p3v * p5v ** 2 \
        + (D(-1) / D(4)) * p1v ** 2 * p2v * p4v ** 2 * p5v \
        + (D(-1) / D(12)) * p1v ** 2 * p3v ** 3 * p6v \
        + (D(-1) / D(4)) * p1v ** 2 * p3v ** 2 * p4v * p5v \
        + (D(-1) / D(12)) * p1v ** 2 * p3v * p4v ** 3 \
        + (D(-1) / D(24)) * p1v * p2v ** 4 * p8v \
        + (D(-1) / D(6)) * p1v * p2v ** 3 * p3v * p7v \
        + (D(-1) / D(6)) * p1v * p2v ** 3 * p4v * p6v \
        + (D(-1) / D(12)) * p1v * p2v ** 3 * p5v ** 2 \
        + (D(-1) / D(4)) * p1v * p2v ** 2 * p3v ** 2 * p6v \
        + (D(-1) / D(2)) * p1v * p2v ** 2 * p3v * p4v * p5v \
        + (D(-1) / D(12)) * p1v * p2v ** 2 * p4v ** 3 \
        + (D(-1) / D(6)) * p1v * p2v * p3v ** 3 * p5v \
        + (D(-1) / D(4)) * p1v * p2v * p3v ** 2 * p4v ** 2 \
        + (D(-1) / D(24)) * p1v * p3v ** 4 * p4v \
        + (D(-1) / D(120)) * p2v ** 5 * p7v \
        + (D(-1) / D(24)) * p2v ** 4 * p3v * p6v \
        + (D(-1) / D(24)) * p2v ** 4 * p4v * p5v \
        + (D(-1) / D(12)) * p2v ** 3 * p3v ** 2 * p5v \
        + (D(-1) / D(12)) * p2v ** 3 * p3v * p4v ** 2 \
        + (D(-1) / D(12)) * p2v ** 2 * p3v ** 3 * p4v \
        + (D(-1) / D(120)) * p2v * p3v ** 5 \
        + (D(1) / D(5040)) * p1v ** 7 * p10v \
        + (D(1) / D(720)) * p1v ** 6 * p2v * p9v \
        + (D(1) / D(720)) * p1v ** 6 * p3v * p8v \
        + (D(1) / D(720)) * p1v ** 6 * p4v * p7v \
        + (D(1) / D(720)) * p1v ** 6 * p5v * p6v \
        + (D(1) / D(240)) * p1v ** 5 * p2v ** 2 * p8v \
        + (D(1) / D(120)) * p1v ** 5 * p2v * p3v * p7v \
        + (D(1) / D(120)) * p1v ** 5 * p2v * p4v * p6v \
        + (D(1) / D(240)) * p1v ** 5 * p2v * p5v ** 2 \
        + (D(1) / D(240)) * p1v ** 5 * p3v ** 2 * p6v \
        + (D(1) / D(120)) * p1v ** 5 * p3v * p4v * p5v \
        + (D(1) / D(720)) * p1v ** 5 * p4v ** 3 \
        + (D(1) / D(144)) * p1v ** 4 * p2v ** 3 * p7v \
        + (D(1) / D(48)) * p1v ** 4 * p2v ** 2 * p3v * p6v \
        + (D(1) / D(48)) * p1v ** 4 * p2v ** 2 * p4v * p5v \
        + (D(1) / D(48)) * p1v ** 4 * p2v * p3v ** 2 * p5v \
        + (D(1) / D(48)) * p1v ** 4 * p2v * p3v * p4v ** 2 \
        + (D(1) / D(144)) * p1v ** 4 * p3v ** 3 * p4v \
        + (D(1) / D(144)) * p1v ** 3 * p2v ** 4 * p6v \
        + (D(1) / D(36)) * p1v ** 3 * p2v ** 3 * p3v * p5v \
        + (D(1) / D(72)) * p1v ** 3 * p2v ** 3 * p4v ** 2 \
        + (D(1) / D(24)) * p1v ** 3 * p2v ** 2 * p3v ** 2 * p4v \
        + (D(1) / D(144)) * p1v ** 3 * p2v * p3v ** 4 \
        + (D(1) / D(240)) * p1v ** 2 * p2v ** 5 * p5v \
        + (D(1) / D(48)) * p1v ** 2 * p2v ** 4 * p3v * p4v \
        + (D(1) / D(72)) * p1v ** 2 * p2v ** 3 * p3v ** 3 \
        + (D(1) / D(720)) * p1v * p2v ** 6 * p4v \
        + (D(1) / D(240)) * p1v * p2v ** 5 * p3v ** 2 \
        + (D(1) / D(5040)) * p2v ** 7 * p3v \
        + (D(-1) / D(362880)) * p1v ** 9 * p8v \
        + (D(-1) / D(40320)) * p1v ** 8 * p2v * p7v \
        + (D(-1) / D(40320)) * p1v ** 8 * p3v * p6v \
        + (D(-1) / D(40320)) * p1v ** 8 * p4v * p5v \
        + (D(-1) / D(10080)) * p1v ** 7 * p2v ** 2 * p6v \
        + (D(-1) / D(5040)) * p1v ** 7 * p2v * p3v * p5v \
        + (D(-1) / D(10080)) * p1v ** 7 * p2v * p4v ** 2 \
        + (D(-1) / D(10080)) * p1v ** 7 * p3v ** 2 * p4v \
        + (D(-1) / D(4320)) * p1v ** 6 * p2v ** 3 * p5v \
        + (D(-1) / D(1440)) * p1v ** 6 * p2v ** 2 * p3v * p4v \
        + (D(-1) / D(4320)) * p1v ** 6 * p2v * p3v ** 3 \
        + (D(-1) / D(2880)) * p1v ** 5 * p2v ** 4 * p4v \
        + (D(-1) / D(1440)) * p1v ** 5 * p2v ** 3 * p3v ** 2 \
        + (D(-1) / D(2880)) * p1v ** 4 * p2v ** 5 * p3v \
        + (D(-1) / D(30240)) * p1v ** 3 * p2v ** 7 \
        + (D(1) / D(39916800)) * p1v ** 11 * p6v \
        + (D(1) / D(3628800)) * p1v ** 10 * p2v * p5v \
        + (D(1) / D(3628800)) * p1v ** 10 * p3v * p4v \
        + (D(1) / D(725760)) * p1v ** 9 * p2v ** 2 * p4v \
        + (D(1) / D(725760)) * p1v ** 9 * p2v * p3v ** 2 \
        + (D(1) / D(241920)) * p1v ** 8 * p2v ** 3 * p3v \
        + (D(1) / D(604800)) * p1v ** 7 * p2v ** 5 \
        + (D(-1) / D(6227020800)) * p1v ** 13 * p4v \
        + (D(-1) / D(479001600)) * p1v ** 12 * p2v * p3v \
        + (D(-1) / D(239500800)) * p1v ** 11 * p2v ** 3 \
        + (D(1) / D(1307674368000)) * p1v ** 15 * p2v
        ) \
        + cosA * (
        p17v \
        + (D(-1) / D(2)) * p1v ** 2 * p15v \
        + (D(-1)) * p1v * p2v * p14v \
        + (D(-1)) * p1v * p3v * p13v \
        + (D(-1)) * p1v * p4v * p12v \
        + (D(-1)) * p1v * p5v * p11v \
        + (D(-1)) * p1v * p6v * p10v \
        + (D(-1)) * p1v * p7v * p9v \
        + (D(-1) / D(2)) * p1v * p8v ** 2 \
        + (D(-1) / D(2)) * p2v ** 2 * p13v \
        + (D(-1)) * p2v * p3v * p12v \
        + (D(-1)) * p2v * p4v * p11v \
        + (D(-1)) * p2v * p5v * p10v \
        + (D(-1)) * p2v * p6v * p9v \
        + (D(-1)) * p2v * p7v * p8v \
        + (D(-1) / D(2)) * p3v ** 2 * p11v \
        + (D(-1)) * p3v * p4v * p10v \
        + (D(-1)) * p3v * p5v * p9v \
        + (D(-1)) * p3v * p6v * p8v \
        + (D(-1) / D(2)) * p3v * p7v ** 2 \
        + (D(-1) / D(2)) * p4v ** 2 * p9v \
        + (D(-1)) * p4v * p5v * p8v \
        + (D(-1)) * p4v * p6v * p7v \
        + (D(-1) / D(2)) * p5v ** 2 * p7v \
        + (D(-1) / D(2)) * p5v * p6v ** 2 \
        + (D(1) / D(24)) * p1v ** 4 * p13v \
        + (D(1) / D(6)) * p1v ** 3 * p2v * p12v \
        + (D(1) / D(6)) * p1v ** 3 * p3v * p11v \
        + (D(1) / D(6)) * p1v ** 3 * p4v * p10v \
        + (D(1) / D(6)) * p1v ** 3 * p5v * p9v \
        + (D(1) / D(6)) * p1v ** 3 * p6v * p8v \
        + (D(1) / D(12)) * p1v ** 3 * p7v ** 2 \
        + (D(1) / D(4)) * p1v ** 2 * p2v ** 2 * p11v \
        + (D(1) / D(2)) * p1v ** 2 * p2v * p3v * p10v \
        + (D(1) / D(2)) * p1v ** 2 * p2v * p4v * p9v \
        + (D(1) / D(2)) * p1v ** 2 * p2v * p5v * p8v \
        + (D(1) / D(2)) * p1v ** 2 * p2v * p6v * p7v \
        + (D(1) / D(4)) * p1v ** 2 * p3v ** 2 * p9v \
        + (D(1) / D(2)) * p1v ** 2 * p3v * p4v * p8v \
        + (D(1) / D(2)) * p1v ** 2 * p3v * p5v * p7v \
        + (D(1) / D(4)) * p1v ** 2 * p3v * p6v ** 2 \
        + (D(1) / D(4)) * p1v ** 2 * p4v ** 2 * p7v \
        + (D(1) / D(2)) * p1v ** 2 * p4v * p5v * p6v \
        + (D(1) / D(12)) * p1v ** 2 * p5v ** 3 \
        + (D(1) / D(6)) * p1v * p2v ** 3 * p10v \
        + (D(1) / D(2)) * p1v * p2v ** 2 * p3v * p9v \
        + (D(1) / D(2)) * p1v * p2v ** 2 * p4v * p8v \
        + (D(1) / D(2)) * p1v * p2v ** 2 * p5v * p7v \
        + (D(1) / D(4)) * p1v * p2v ** 2 * p6v ** 2 \
        + (D(1) / D(2)) * p1v * p2v * p3v ** 2 * p8v \
        + (D(1)) * p1v * p2v * p3v * p4v * p7v \
        + (D(1)) * p1v * p2v * p3v * p5v * p6v \
        + (D(1) / D(2)) * p1v * p2v * p4v ** 2 * p6v \
        + (D(1) / D(2)) * p1v * p2v * p4v * p5v ** 2 \
        + (D(1) / D(6)) * p1v * p3v ** 3 * p7v \
        + (D(1) / D(2)) * p1v * p3v ** 2 * p4v * p6v \
        + (D(1) / D(4)) * p1v * p3v ** 2 * p5v ** 2 \
        + (D(1) / D(2)) * p1v * p3v * p4v ** 2 * p5v \
        + (D(1) / D(24)) * p1v * p4v ** 4 \
        + (D(1) / D(24)) * p2v ** 4 * p9v \
        + (D(1) / D(6)) * p2v ** 3 * p3v * p8v \
        + (D(1) / D(6)) * p2v ** 3 * p4v * p7v \
        + (D(1) / D(6)) * p2v ** 3 * p5v * p6v \
        + (D(1) / D(4)) * p2v ** 2 * p3v ** 2 * p7v \
        + (D(1) / D(2)) * p2v ** 2 * p3v * p4v * p6v \
        + (D(1) / D(4)) * p2v ** 2 * p3v * p5v ** 2 \
        + (D(1) / D(4)) * p2v ** 2 * p4v ** 2 * p5v \
        + (D(1) / D(6)) * p2v * p3v ** 3 * p6v \
        + (D(1) / D(2)) * p2v * p3v ** 2 * p4v * p5v \
        + (D(1) / D(6)) * p2v * p3v * p4v ** 3 \
        + (D(1) / D(24)) * p3v ** 4 * p5v \
        + (D(1) / D(12)) * p3v ** 3 * p4v ** 2 \
        + (D(-1) / D(720)) * p1v ** 6 * p11v \
        + (D(-1) / D(120)) * p1v ** 5 * p2v * p10v \
        + (D(-1) / D(120)) * p1v ** 5 * p3v * p9v \
        + (D(-1) / D(120)) * p1v ** 5 * p4v * p8v \
        + (D(-1) / D(120)) * p1v ** 5 * p5v * p7v \
        + (D(-1) / D(240)) * p1v ** 5 * p6v ** 2 \
        + (D(-1) / D(48)) * p1v ** 4 * p2v ** 2 * p9v \
        + (D(-1) / D(24)) * p1v ** 4 * p2v * p3v * p8v \
        + (D(-1) / D(24)) * p1v ** 4 * p2v * p4v * p7v \
        + (D(-1) / D(24)) * p1v ** 4 * p2v * p5v * p6v \
        + (D(-1) / D(48)) * p1v ** 4 * p3v ** 2 * p7v \
        + (D(-1) / D(24)) * p1v ** 4 * p3v * p4v * p6v \
        + (D(-1) / D(48)) * p1v ** 4 * p3v * p5v ** 2 \
        + (D(-1) / D(48)) * p1v ** 4 * p4v ** 2 * p5v \
        + (D(-1) / D(36)) * p1v ** 3 * p2v ** 3 * p8v \
        + (D(-1) / D(12)) * p1v ** 3 * p2v ** 2 * p3v * p7v \
        + (D(-1) / D(12)) * p1v ** 3 * p2v ** 2 * p4v * p6v \
        + (D(-1) / D(24)) * p1v ** 3 * p2v ** 2 * p5v ** 2 \
        + (D(-1) / D(12)) * p1v ** 3 * p2v * p3v ** 2 * p6v \
        + (D(-1) / D(6)) * p1v ** 3 * p2v * p3v * p4v * p5v \
        + (D(-1) / D(36)) * p1v ** 3 * p2v * p4v ** 3 \
        + (D(-1) / D(36)) * p1v ** 3 * p3v ** 3 * p5v \
        + (D(-1) / D(24)) * p1v ** 3 * p3v ** 2 * p4v ** 2 \
        + (D(-1) / D(48)) * p1v ** 2 * p2v ** 4 * p7v \
        + (D(-1) / D(12)) * p1v ** 2 * p2v ** 3 * p3v * p6v \
        + (D(-1) / D(12)) * p1v ** 2 * p2v ** 3 * p4v * p5v \
        + (D(-1) / D(8)) * p1v ** 2 * p2v ** 2 * p3v ** 2 * p5v \
        + (D(-1) / D(8)) * p1v ** 2 * p2v ** 2 * p3v * p4v ** 2 \
        + (D(-1) / D(12)) * p1v ** 2 * p2v * p3v ** 3 * p4v \
        + (D(-1) / D(240)) * p1v ** 2 * p3v ** 5 \
        + (D(-1) / D(120)) * p1v * p2v ** 5 * p6v \
        + (D(-1) / D(24)) * p1v * p2v ** 4 * p3v * p5v \
        + (D(-1) / D(48)) * p1v * p2v ** 4 * p4v ** 2 \
        + (D(-1) / D(12)) * p1v * p2v ** 3 * p3v ** 2 * p4v \
        + (D(-1) / D(48)) * p1v * p2v ** 2 * p3v ** 4 \
        + (D(-1) / D(720)) * p2v ** 6 * p5v \
        + (D(-1) / D(120)) * p2v ** 5 * p3v * p4v \
        + (D(-1) / D(144)) * p2v ** 4 * p3v ** 3 \
        + (D(1) / D(40320)) * p1v ** 8 * p9v \
        + (D(1) / D(5040)) * p1v ** 7 * p2v * p8v \
        + (D(1) / D(5040)) * p1v ** 7 * p3v * p7v \
        + (D(1) / D(5040)) * p1v ** 7 * p4v * p6v \
        + (D(1) / D(10080)) * p1v ** 7 * p5v ** 2 \
        + (D(1) / D(1440)) * p1v ** 6 * p2v ** 2 * p7v \
        + (D(1) / D(720)) * p1v ** 6 * p2v * p3v * p6v \
        + (D(1) / D(720)) * p1v ** 6 * p2v * p4v * p5v \
        + (D(1) / D(1440)) * p1v ** 6 * p3v ** 2 * p5v \
        + (D(1) / D(1440)) * p1v ** 6 * p3v * p4v ** 2 \
        + (D(1) / D(720)) * p1v ** 5 * p2v ** 3 * p6v \
        + (D(1) / D(240)) * p1v ** 5 * p2v ** 2 * p3v * p5v \
        + (D(1) / D(480)) * p1v ** 5 * p2v ** 2 * p4v ** 2 \
        + (D(1) / D(240)) * p1v ** 5 * p2v * p3v ** 2 * p4v \
        + (D(1) / D(2880)) * p1v ** 5 * p3v ** 4 \
        + (D(1) / D(576)) * p1v ** 4 * p2v ** 4 * p5v \
        + (D(1) / D(144)) * p1v ** 4 * p2v ** 3 * p3v * p4v \
        + (D(1) / D(288)) * p1v ** 4 * p2v ** 2 * p3v ** 3 \
        + (D(1) / D(720)) * p1v ** 3 * p2v ** 5 * p4v \
        + (D(1) / D(288)) * p1v ** 3 * p2v ** 4 * p3v ** 2 \
        + (D(1) / D(1440)) * p1v ** 2 * p2v ** 6 * p3v \
        + (D(1) / D(40320)) * p1v * p2v ** 8 \
        + (D(-1) / D(3628800)) * p1v ** 10 * p7v \
        + (D(-1) / D(362880)) * p1v ** 9 * p2v * p6v \
        + (D(-1) / D(362880)) * p1v ** 9 * p3v * p5v \
        + (D(-1) / D(725760)) * p1v ** 9 * p4v ** 2 \
        + (D(-1) / D(80640)) * p1v ** 8 * p2v ** 2 * p5v \
        + (D(-1) / D(40320)) * p1v ** 8 * p2v * p3v * p4v \
        + (D(-1) / D(241920)) * p1v ** 8 * p3v ** 3 \
        + (D(-1) / D(30240)) * p1v ** 7 * p2v ** 3 * p4v \
        + (D(-1) / D(20160)) * p1v ** 7 * p2v ** 2 * p3v ** 2 \
        + (D(-1) / D(17280)) * p1v ** 6 * p2v ** 4 * p3v \
        + (D(-1) / D(86400)) * p1v ** 5 * p2v ** 6 \
        + (D(1) / D(479001600)) * p1v ** 12 * p5v \
        + (D(1) / D(39916800)) * p1v ** 11 * p2v * p4v \
        + (D(1) / D(79833600)) * p1v ** 11 * p3v ** 2 \
        + (D(1) / D(7257600)) * p1v ** 10 * p2v ** 2 * p3v \
        + (D(1) / D(8709120)) * p1v ** 9 * p2v ** 4 \
        + (D(-1) / D(87178291200)) * p1v ** 14 * p3v \
        + (D(-1) / D(12454041600)) * p1v ** 13 * p2v ** 2 \
        + (D(1) / D(355687428096000)) * p1v ** 17
        )
    Y17 = sinB * (
        (D(-1)) * q1v * q16v \
        + (D(-1)) * q2v * q15v \
        + (D(-1)) * q3v * q14v \
        + (D(-1)) * q4v * q13v \
        + (D(-1)) * q5v * q12v \
        + (D(-1)) * q6v * q11v \
        + (D(-1)) * q7v * q10v \
        + (D(-1)) * q8v * q9v \
        + (D(1) / D(6)) * q1v ** 3 * q14v \
        + (D(1) / D(2)) * q1v ** 2 * q2v * q13v \
        + (D(1) / D(2)) * q1v ** 2 * q3v * q12v \
        + (D(1) / D(2)) * q1v ** 2 * q4v * q11v \
        + (D(1) / D(2)) * q1v ** 2 * q5v * q10v \
        + (D(1) / D(2)) * q1v ** 2 * q6v * q9v \
        + (D(1) / D(2)) * q1v ** 2 * q7v * q8v \
        + (D(1) / D(2)) * q1v * q2v ** 2 * q12v \
        + (D(1)) * q1v * q2v * q3v * q11v \
        + (D(1)) * q1v * q2v * q4v * q10v \
        + (D(1)) * q1v * q2v * q5v * q9v \
        + (D(1)) * q1v * q2v * q6v * q8v \
        + (D(1) / D(2)) * q1v * q2v * q7v ** 2 \
        + (D(1) / D(2)) * q1v * q3v ** 2 * q10v \
        + (D(1)) * q1v * q3v * q4v * q9v \
        + (D(1)) * q1v * q3v * q5v * q8v \
        + (D(1)) * q1v * q3v * q6v * q7v \
        + (D(1) / D(2)) * q1v * q4v ** 2 * q8v \
        + (D(1)) * q1v * q4v * q5v * q7v \
        + (D(1) / D(2)) * q1v * q4v * q6v ** 2 \
        + (D(1) / D(2)) * q1v * q5v ** 2 * q6v \
        + (D(1) / D(6)) * q2v ** 3 * q11v \
        + (D(1) / D(2)) * q2v ** 2 * q3v * q10v \
        + (D(1) / D(2)) * q2v ** 2 * q4v * q9v \
        + (D(1) / D(2)) * q2v ** 2 * q5v * q8v \
        + (D(1) / D(2)) * q2v ** 2 * q6v * q7v \
        + (D(1) / D(2)) * q2v * q3v ** 2 * q9v \
        + (D(1)) * q2v * q3v * q4v * q8v \
        + (D(1)) * q2v * q3v * q5v * q7v \
        + (D(1) / D(2)) * q2v * q3v * q6v ** 2 \
        + (D(1) / D(2)) * q2v * q4v ** 2 * q7v \
        + (D(1)) * q2v * q4v * q5v * q6v \
        + (D(1) / D(6)) * q2v * q5v ** 3 \
        + (D(1) / D(6)) * q3v ** 3 * q8v \
        + (D(1) / D(2)) * q3v ** 2 * q4v * q7v \
        + (D(1) / D(2)) * q3v ** 2 * q5v * q6v \
        + (D(1) / D(2)) * q3v * q4v ** 2 * q6v \
        + (D(1) / D(2)) * q3v * q4v * q5v ** 2 \
        + (D(1) / D(6)) * q4v ** 3 * q5v \
        + (D(-1) / D(120)) * q1v ** 5 * q12v \
        + (D(-1) / D(24)) * q1v ** 4 * q2v * q11v \
        + (D(-1) / D(24)) * q1v ** 4 * q3v * q10v \
        + (D(-1) / D(24)) * q1v ** 4 * q4v * q9v \
        + (D(-1) / D(24)) * q1v ** 4 * q5v * q8v \
        + (D(-1) / D(24)) * q1v ** 4 * q6v * q7v \
        + (D(-1) / D(12)) * q1v ** 3 * q2v ** 2 * q10v \
        + (D(-1) / D(6)) * q1v ** 3 * q2v * q3v * q9v \
        + (D(-1) / D(6)) * q1v ** 3 * q2v * q4v * q8v \
        + (D(-1) / D(6)) * q1v ** 3 * q2v * q5v * q7v \
        + (D(-1) / D(12)) * q1v ** 3 * q2v * q6v ** 2 \
        + (D(-1) / D(12)) * q1v ** 3 * q3v ** 2 * q8v \
        + (D(-1) / D(6)) * q1v ** 3 * q3v * q4v * q7v \
        + (D(-1) / D(6)) * q1v ** 3 * q3v * q5v * q6v \
        + (D(-1) / D(12)) * q1v ** 3 * q4v ** 2 * q6v \
        + (D(-1) / D(12)) * q1v ** 3 * q4v * q5v ** 2 \
        + (D(-1) / D(12)) * q1v ** 2 * q2v ** 3 * q9v \
        + (D(-1) / D(4)) * q1v ** 2 * q2v ** 2 * q3v * q8v \
        + (D(-1) / D(4)) * q1v ** 2 * q2v ** 2 * q4v * q7v \
        + (D(-1) / D(4)) * q1v ** 2 * q2v ** 2 * q5v * q6v \
        + (D(-1) / D(4)) * q1v ** 2 * q2v * q3v ** 2 * q7v \
        + (D(-1) / D(2)) * q1v ** 2 * q2v * q3v * q4v * q6v \
        + (D(-1) / D(4)) * q1v ** 2 * q2v * q3v * q5v ** 2 \
        + (D(-1) / D(4)) * q1v ** 2 * q2v * q4v ** 2 * q5v \
        + (D(-1) / D(12)) * q1v ** 2 * q3v ** 3 * q6v \
        + (D(-1) / D(4)) * q1v ** 2 * q3v ** 2 * q4v * q5v \
        + (D(-1) / D(12)) * q1v ** 2 * q3v * q4v ** 3 \
        + (D(-1) / D(24)) * q1v * q2v ** 4 * q8v \
        + (D(-1) / D(6)) * q1v * q2v ** 3 * q3v * q7v \
        + (D(-1) / D(6)) * q1v * q2v ** 3 * q4v * q6v \
        + (D(-1) / D(12)) * q1v * q2v ** 3 * q5v ** 2 \
        + (D(-1) / D(4)) * q1v * q2v ** 2 * q3v ** 2 * q6v \
        + (D(-1) / D(2)) * q1v * q2v ** 2 * q3v * q4v * q5v \
        + (D(-1) / D(12)) * q1v * q2v ** 2 * q4v ** 3 \
        + (D(-1) / D(6)) * q1v * q2v * q3v ** 3 * q5v \
        + (D(-1) / D(4)) * q1v * q2v * q3v ** 2 * q4v ** 2 \
        + (D(-1) / D(24)) * q1v * q3v ** 4 * q4v \
        + (D(-1) / D(120)) * q2v ** 5 * q7v \
        + (D(-1) / D(24)) * q2v ** 4 * q3v * q6v \
        + (D(-1) / D(24)) * q2v ** 4 * q4v * q5v \
        + (D(-1) / D(12)) * q2v ** 3 * q3v ** 2 * q5v \
        + (D(-1) / D(12)) * q2v ** 3 * q3v * q4v ** 2 \
        + (D(-1) / D(12)) * q2v ** 2 * q3v ** 3 * q4v \
        + (D(-1) / D(120)) * q2v * q3v ** 5 \
        + (D(1) / D(5040)) * q1v ** 7 * q10v \
        + (D(1) / D(720)) * q1v ** 6 * q2v * q9v \
        + (D(1) / D(720)) * q1v ** 6 * q3v * q8v \
        + (D(1) / D(720)) * q1v ** 6 * q4v * q7v \
        + (D(1) / D(720)) * q1v ** 6 * q5v * q6v \
        + (D(1) / D(240)) * q1v ** 5 * q2v ** 2 * q8v \
        + (D(1) / D(120)) * q1v ** 5 * q2v * q3v * q7v \
        + (D(1) / D(120)) * q1v ** 5 * q2v * q4v * q6v \
        + (D(1) / D(240)) * q1v ** 5 * q2v * q5v ** 2 \
        + (D(1) / D(240)) * q1v ** 5 * q3v ** 2 * q6v \
        + (D(1) / D(120)) * q1v ** 5 * q3v * q4v * q5v \
        + (D(1) / D(720)) * q1v ** 5 * q4v ** 3 \
        + (D(1) / D(144)) * q1v ** 4 * q2v ** 3 * q7v \
        + (D(1) / D(48)) * q1v ** 4 * q2v ** 2 * q3v * q6v \
        + (D(1) / D(48)) * q1v ** 4 * q2v ** 2 * q4v * q5v \
        + (D(1) / D(48)) * q1v ** 4 * q2v * q3v ** 2 * q5v \
        + (D(1) / D(48)) * q1v ** 4 * q2v * q3v * q4v ** 2 \
        + (D(1) / D(144)) * q1v ** 4 * q3v ** 3 * q4v \
        + (D(1) / D(144)) * q1v ** 3 * q2v ** 4 * q6v \
        + (D(1) / D(36)) * q1v ** 3 * q2v ** 3 * q3v * q5v \
        + (D(1) / D(72)) * q1v ** 3 * q2v ** 3 * q4v ** 2 \
        + (D(1) / D(24)) * q1v ** 3 * q2v ** 2 * q3v ** 2 * q4v \
        + (D(1) / D(144)) * q1v ** 3 * q2v * q3v ** 4 \
        + (D(1) / D(240)) * q1v ** 2 * q2v ** 5 * q5v \
        + (D(1) / D(48)) * q1v ** 2 * q2v ** 4 * q3v * q4v \
        + (D(1) / D(72)) * q1v ** 2 * q2v ** 3 * q3v ** 3 \
        + (D(1) / D(720)) * q1v * q2v ** 6 * q4v \
        + (D(1) / D(240)) * q1v * q2v ** 5 * q3v ** 2 \
        + (D(1) / D(5040)) * q2v ** 7 * q3v \
        + (D(-1) / D(362880)) * q1v ** 9 * q8v \
        + (D(-1) / D(40320)) * q1v ** 8 * q2v * q7v \
        + (D(-1) / D(40320)) * q1v ** 8 * q3v * q6v \
        + (D(-1) / D(40320)) * q1v ** 8 * q4v * q5v \
        + (D(-1) / D(10080)) * q1v ** 7 * q2v ** 2 * q6v \
        + (D(-1) / D(5040)) * q1v ** 7 * q2v * q3v * q5v \
        + (D(-1) / D(10080)) * q1v ** 7 * q2v * q4v ** 2 \
        + (D(-1) / D(10080)) * q1v ** 7 * q3v ** 2 * q4v \
        + (D(-1) / D(4320)) * q1v ** 6 * q2v ** 3 * q5v \
        + (D(-1) / D(1440)) * q1v ** 6 * q2v ** 2 * q3v * q4v \
        + (D(-1) / D(4320)) * q1v ** 6 * q2v * q3v ** 3 \
        + (D(-1) / D(2880)) * q1v ** 5 * q2v ** 4 * q4v \
        + (D(-1) / D(1440)) * q1v ** 5 * q2v ** 3 * q3v ** 2 \
        + (D(-1) / D(2880)) * q1v ** 4 * q2v ** 5 * q3v \
        + (D(-1) / D(30240)) * q1v ** 3 * q2v ** 7 \
        + (D(1) / D(39916800)) * q1v ** 11 * q6v \
        + (D(1) / D(3628800)) * q1v ** 10 * q2v * q5v \
        + (D(1) / D(3628800)) * q1v ** 10 * q3v * q4v \
        + (D(1) / D(725760)) * q1v ** 9 * q2v ** 2 * q4v \
        + (D(1) / D(725760)) * q1v ** 9 * q2v * q3v ** 2 \
        + (D(1) / D(241920)) * q1v ** 8 * q2v ** 3 * q3v \
        + (D(1) / D(604800)) * q1v ** 7 * q2v ** 5 \
        + (D(-1) / D(6227020800)) * q1v ** 13 * q4v \
        + (D(-1) / D(479001600)) * q1v ** 12 * q2v * q3v \
        + (D(-1) / D(239500800)) * q1v ** 11 * q2v ** 3 \
        + (D(1) / D(1307674368000)) * q1v ** 15 * q2v
        ) \
        + cosB * (
        q17v \
        + (D(-1) / D(2)) * q1v ** 2 * q15v \
        + (D(-1)) * q1v * q2v * q14v \
        + (D(-1)) * q1v * q3v * q13v \
        + (D(-1)) * q1v * q4v * q12v \
        + (D(-1)) * q1v * q5v * q11v \
        + (D(-1)) * q1v * q6v * q10v \
        + (D(-1)) * q1v * q7v * q9v \
        + (D(-1) / D(2)) * q1v * q8v ** 2 \
        + (D(-1) / D(2)) * q2v ** 2 * q13v \
        + (D(-1)) * q2v * q3v * q12v \
        + (D(-1)) * q2v * q4v * q11v \
        + (D(-1)) * q2v * q5v * q10v \
        + (D(-1)) * q2v * q6v * q9v \
        + (D(-1)) * q2v * q7v * q8v \
        + (D(-1) / D(2)) * q3v ** 2 * q11v \
        + (D(-1)) * q3v * q4v * q10v \
        + (D(-1)) * q3v * q5v * q9v \
        + (D(-1)) * q3v * q6v * q8v \
        + (D(-1) / D(2)) * q3v * q7v ** 2 \
        + (D(-1) / D(2)) * q4v ** 2 * q9v \
        + (D(-1)) * q4v * q5v * q8v \
        + (D(-1)) * q4v * q6v * q7v \
        + (D(-1) / D(2)) * q5v ** 2 * q7v \
        + (D(-1) / D(2)) * q5v * q6v ** 2 \
        + (D(1) / D(24)) * q1v ** 4 * q13v \
        + (D(1) / D(6)) * q1v ** 3 * q2v * q12v \
        + (D(1) / D(6)) * q1v ** 3 * q3v * q11v \
        + (D(1) / D(6)) * q1v ** 3 * q4v * q10v \
        + (D(1) / D(6)) * q1v ** 3 * q5v * q9v \
        + (D(1) / D(6)) * q1v ** 3 * q6v * q8v \
        + (D(1) / D(12)) * q1v ** 3 * q7v ** 2 \
        + (D(1) / D(4)) * q1v ** 2 * q2v ** 2 * q11v \
        + (D(1) / D(2)) * q1v ** 2 * q2v * q3v * q10v \
        + (D(1) / D(2)) * q1v ** 2 * q2v * q4v * q9v \
        + (D(1) / D(2)) * q1v ** 2 * q2v * q5v * q8v \
        + (D(1) / D(2)) * q1v ** 2 * q2v * q6v * q7v \
        + (D(1) / D(4)) * q1v ** 2 * q3v ** 2 * q9v \
        + (D(1) / D(2)) * q1v ** 2 * q3v * q4v * q8v \
        + (D(1) / D(2)) * q1v ** 2 * q3v * q5v * q7v \
        + (D(1) / D(4)) * q1v ** 2 * q3v * q6v ** 2 \
        + (D(1) / D(4)) * q1v ** 2 * q4v ** 2 * q7v \
        + (D(1) / D(2)) * q1v ** 2 * q4v * q5v * q6v \
        + (D(1) / D(12)) * q1v ** 2 * q5v ** 3 \
        + (D(1) / D(6)) * q1v * q2v ** 3 * q10v \
        + (D(1) / D(2)) * q1v * q2v ** 2 * q3v * q9v \
        + (D(1) / D(2)) * q1v * q2v ** 2 * q4v * q8v \
        + (D(1) / D(2)) * q1v * q2v ** 2 * q5v * q7v \
        + (D(1) / D(4)) * q1v * q2v ** 2 * q6v ** 2 \
        + (D(1) / D(2)) * q1v * q2v * q3v ** 2 * q8v \
        + (D(1)) * q1v * q2v * q3v * q4v * q7v \
        + (D(1)) * q1v * q2v * q3v * q5v * q6v \
        + (D(1) / D(2)) * q1v * q2v * q4v ** 2 * q6v \
        + (D(1) / D(2)) * q1v * q2v * q4v * q5v ** 2 \
        + (D(1) / D(6)) * q1v * q3v ** 3 * q7v \
        + (D(1) / D(2)) * q1v * q3v ** 2 * q4v * q6v \
        + (D(1) / D(4)) * q1v * q3v ** 2 * q5v ** 2 \
        + (D(1) / D(2)) * q1v * q3v * q4v ** 2 * q5v \
        + (D(1) / D(24)) * q1v * q4v ** 4 \
        + (D(1) / D(24)) * q2v ** 4 * q9v \
        + (D(1) / D(6)) * q2v ** 3 * q3v * q8v \
        + (D(1) / D(6)) * q2v ** 3 * q4v * q7v \
        + (D(1) / D(6)) * q2v ** 3 * q5v * q6v \
        + (D(1) / D(4)) * q2v ** 2 * q3v ** 2 * q7v \
        + (D(1) / D(2)) * q2v ** 2 * q3v * q4v * q6v \
        + (D(1) / D(4)) * q2v ** 2 * q3v * q5v ** 2 \
        + (D(1) / D(4)) * q2v ** 2 * q4v ** 2 * q5v \
        + (D(1) / D(6)) * q2v * q3v ** 3 * q6v \
        + (D(1) / D(2)) * q2v * q3v ** 2 * q4v * q5v \
        + (D(1) / D(6)) * q2v * q3v * q4v ** 3 \
        + (D(1) / D(24)) * q3v ** 4 * q5v \
        + (D(1) / D(12)) * q3v ** 3 * q4v ** 2 \
        + (D(-1) / D(720)) * q1v ** 6 * q11v \
        + (D(-1) / D(120)) * q1v ** 5 * q2v * q10v \
        + (D(-1) / D(120)) * q1v ** 5 * q3v * q9v \
        + (D(-1) / D(120)) * q1v ** 5 * q4v * q8v \
        + (D(-1) / D(120)) * q1v ** 5 * q5v * q7v \
        + (D(-1) / D(240)) * q1v ** 5 * q6v ** 2 \
        + (D(-1) / D(48)) * q1v ** 4 * q2v ** 2 * q9v \
        + (D(-1) / D(24)) * q1v ** 4 * q2v * q3v * q8v \
        + (D(-1) / D(24)) * q1v ** 4 * q2v * q4v * q7v \
        + (D(-1) / D(24)) * q1v ** 4 * q2v * q5v * q6v \
        + (D(-1) / D(48)) * q1v ** 4 * q3v ** 2 * q7v \
        + (D(-1) / D(24)) * q1v ** 4 * q3v * q4v * q6v \
        + (D(-1) / D(48)) * q1v ** 4 * q3v * q5v ** 2 \
        + (D(-1) / D(48)) * q1v ** 4 * q4v ** 2 * q5v \
        + (D(-1) / D(36)) * q1v ** 3 * q2v ** 3 * q8v \
        + (D(-1) / D(12)) * q1v ** 3 * q2v ** 2 * q3v * q7v \
        + (D(-1) / D(12)) * q1v ** 3 * q2v ** 2 * q4v * q6v \
        + (D(-1) / D(24)) * q1v ** 3 * q2v ** 2 * q5v ** 2 \
        + (D(-1) / D(12)) * q1v ** 3 * q2v * q3v ** 2 * q6v \
        + (D(-1) / D(6)) * q1v ** 3 * q2v * q3v * q4v * q5v \
        + (D(-1) / D(36)) * q1v ** 3 * q2v * q4v ** 3 \
        + (D(-1) / D(36)) * q1v ** 3 * q3v ** 3 * q5v \
        + (D(-1) / D(24)) * q1v ** 3 * q3v ** 2 * q4v ** 2 \
        + (D(-1) / D(48)) * q1v ** 2 * q2v ** 4 * q7v \
        + (D(-1) / D(12)) * q1v ** 2 * q2v ** 3 * q3v * q6v \
        + (D(-1) / D(12)) * q1v ** 2 * q2v ** 3 * q4v * q5v \
        + (D(-1) / D(8)) * q1v ** 2 * q2v ** 2 * q3v ** 2 * q5v \
        + (D(-1) / D(8)) * q1v ** 2 * q2v ** 2 * q3v * q4v ** 2 \
        + (D(-1) / D(12)) * q1v ** 2 * q2v * q3v ** 3 * q4v \
        + (D(-1) / D(240)) * q1v ** 2 * q3v ** 5 \
        + (D(-1) / D(120)) * q1v * q2v ** 5 * q6v \
        + (D(-1) / D(24)) * q1v * q2v ** 4 * q3v * q5v \
        + (D(-1) / D(48)) * q1v * q2v ** 4 * q4v ** 2 \
        + (D(-1) / D(12)) * q1v * q2v ** 3 * q3v ** 2 * q4v \
        + (D(-1) / D(48)) * q1v * q2v ** 2 * q3v ** 4 \
        + (D(-1) / D(720)) * q2v ** 6 * q5v \
        + (D(-1) / D(120)) * q2v ** 5 * q3v * q4v \
        + (D(-1) / D(144)) * q2v ** 4 * q3v ** 3 \
        + (D(1) / D(40320)) * q1v ** 8 * q9v \
        + (D(1) / D(5040)) * q1v ** 7 * q2v * q8v \
        + (D(1) / D(5040)) * q1v ** 7 * q3v * q7v \
        + (D(1) / D(5040)) * q1v ** 7 * q4v * q6v \
        + (D(1) / D(10080)) * q1v ** 7 * q5v ** 2 \
        + (D(1) / D(1440)) * q1v ** 6 * q2v ** 2 * q7v \
        + (D(1) / D(720)) * q1v ** 6 * q2v * q3v * q6v \
        + (D(1) / D(720)) * q1v ** 6 * q2v * q4v * q5v \
        + (D(1) / D(1440)) * q1v ** 6 * q3v ** 2 * q5v \
        + (D(1) / D(1440)) * q1v ** 6 * q3v * q4v ** 2 \
        + (D(1) / D(720)) * q1v ** 5 * q2v ** 3 * q6v \
        + (D(1) / D(240)) * q1v ** 5 * q2v ** 2 * q3v * q5v \
        + (D(1) / D(480)) * q1v ** 5 * q2v ** 2 * q4v ** 2 \
        + (D(1) / D(240)) * q1v ** 5 * q2v * q3v ** 2 * q4v \
        + (D(1) / D(2880)) * q1v ** 5 * q3v ** 4 \
        + (D(1) / D(576)) * q1v ** 4 * q2v ** 4 * q5v \
        + (D(1) / D(144)) * q1v ** 4 * q2v ** 3 * q3v * q4v \
        + (D(1) / D(288)) * q1v ** 4 * q2v ** 2 * q3v ** 3 \
        + (D(1) / D(720)) * q1v ** 3 * q2v ** 5 * q4v \
        + (D(1) / D(288)) * q1v ** 3 * q2v ** 4 * q3v ** 2 \
        + (D(1) / D(1440)) * q1v ** 2 * q2v ** 6 * q3v \
        + (D(1) / D(40320)) * q1v * q2v ** 8 \
        + (D(-1) / D(3628800)) * q1v ** 10 * q7v \
        + (D(-1) / D(362880)) * q1v ** 9 * q2v * q6v \
        + (D(-1) / D(362880)) * q1v ** 9 * q3v * q5v \
        + (D(-1) / D(725760)) * q1v ** 9 * q4v ** 2 \
        + (D(-1) / D(80640)) * q1v ** 8 * q2v ** 2 * q5v \
        + (D(-1) / D(40320)) * q1v ** 8 * q2v * q3v * q4v \
        + (D(-1) / D(241920)) * q1v ** 8 * q3v ** 3 \
        + (D(-1) / D(30240)) * q1v ** 7 * q2v ** 3 * q4v \
        + (D(-1) / D(20160)) * q1v ** 7 * q2v ** 2 * q3v ** 2 \
        + (D(-1) / D(17280)) * q1v ** 6 * q2v ** 4 * q3v \
        + (D(-1) / D(86400)) * q1v ** 5 * q2v ** 6 \
        + (D(1) / D(479001600)) * q1v ** 12 * q5v \
        + (D(1) / D(39916800)) * q1v ** 11 * q2v * q4v \
        + (D(1) / D(79833600)) * q1v ** 11 * q3v ** 2 \
        + (D(1) / D(7257600)) * q1v ** 10 * q2v ** 2 * q3v \
        + (D(1) / D(8709120)) * q1v ** 9 * q2v ** 4 \
        + (D(-1) / D(87178291200)) * q1v ** 14 * q3v \
        + (D(-1) / D(12454041600)) * q1v ** 13 * q2v ** 2 \
        + (D(1) / D(355687428096000)) * q1v ** 17
        )
    Z = SQ2 * half * (
        (
        (D(-1)) * r1v * r16v \
        + (D(-1)) * r2v * r15v \
        + (D(-1)) * r3v * r14v \
        + (D(-1)) * r4v * r13v \
        + (D(-1)) * r5v * r12v \
        + (D(-1)) * r6v * r11v \
        + (D(-1)) * r7v * r10v \
        + (D(-1)) * r8v * r9v \
        + (D(1) / D(6)) * r1v ** 3 * r14v \
        + (D(1) / D(2)) * r1v ** 2 * r2v * r13v \
        + (D(1) / D(2)) * r1v ** 2 * r3v * r12v \
        + (D(1) / D(2)) * r1v ** 2 * r4v * r11v \
        + (D(1) / D(2)) * r1v ** 2 * r5v * r10v \
        + (D(1) / D(2)) * r1v ** 2 * r6v * r9v \
        + (D(1) / D(2)) * r1v ** 2 * r7v * r8v \
        + (D(1) / D(2)) * r1v * r2v ** 2 * r12v \
        + (D(1)) * r1v * r2v * r3v * r11v \
        + (D(1)) * r1v * r2v * r4v * r10v \
        + (D(1)) * r1v * r2v * r5v * r9v \
        + (D(1)) * r1v * r2v * r6v * r8v \
        + (D(1) / D(2)) * r1v * r2v * r7v ** 2 \
        + (D(1) / D(2)) * r1v * r3v ** 2 * r10v \
        + (D(1)) * r1v * r3v * r4v * r9v \
        + (D(1)) * r1v * r3v * r5v * r8v \
        + (D(1)) * r1v * r3v * r6v * r7v \
        + (D(1) / D(2)) * r1v * r4v ** 2 * r8v \
        + (D(1)) * r1v * r4v * r5v * r7v \
        + (D(1) / D(2)) * r1v * r4v * r6v ** 2 \
        + (D(1) / D(2)) * r1v * r5v ** 2 * r6v \
        + (D(1) / D(6)) * r2v ** 3 * r11v \
        + (D(1) / D(2)) * r2v ** 2 * r3v * r10v \
        + (D(1) / D(2)) * r2v ** 2 * r4v * r9v \
        + (D(1) / D(2)) * r2v ** 2 * r5v * r8v \
        + (D(1) / D(2)) * r2v ** 2 * r6v * r7v \
        + (D(1) / D(2)) * r2v * r3v ** 2 * r9v \
        + (D(1)) * r2v * r3v * r4v * r8v \
        + (D(1)) * r2v * r3v * r5v * r7v \
        + (D(1) / D(2)) * r2v * r3v * r6v ** 2 \
        + (D(1) / D(2)) * r2v * r4v ** 2 * r7v \
        + (D(1)) * r2v * r4v * r5v * r6v \
        + (D(1) / D(6)) * r2v * r5v ** 3 \
        + (D(1) / D(6)) * r3v ** 3 * r8v \
        + (D(1) / D(2)) * r3v ** 2 * r4v * r7v \
        + (D(1) / D(2)) * r3v ** 2 * r5v * r6v \
        + (D(1) / D(2)) * r3v * r4v ** 2 * r6v \
        + (D(1) / D(2)) * r3v * r4v * r5v ** 2 \
        + (D(1) / D(6)) * r4v ** 3 * r5v \
        + (D(-1) / D(120)) * r1v ** 5 * r12v \
        + (D(-1) / D(24)) * r1v ** 4 * r2v * r11v \
        + (D(-1) / D(24)) * r1v ** 4 * r3v * r10v \
        + (D(-1) / D(24)) * r1v ** 4 * r4v * r9v \
        + (D(-1) / D(24)) * r1v ** 4 * r5v * r8v \
        + (D(-1) / D(24)) * r1v ** 4 * r6v * r7v \
        + (D(-1) / D(12)) * r1v ** 3 * r2v ** 2 * r10v \
        + (D(-1) / D(6)) * r1v ** 3 * r2v * r3v * r9v \
        + (D(-1) / D(6)) * r1v ** 3 * r2v * r4v * r8v \
        + (D(-1) / D(6)) * r1v ** 3 * r2v * r5v * r7v \
        + (D(-1) / D(12)) * r1v ** 3 * r2v * r6v ** 2 \
        + (D(-1) / D(12)) * r1v ** 3 * r3v ** 2 * r8v \
        + (D(-1) / D(6)) * r1v ** 3 * r3v * r4v * r7v \
        + (D(-1) / D(6)) * r1v ** 3 * r3v * r5v * r6v \
        + (D(-1) / D(12)) * r1v ** 3 * r4v ** 2 * r6v \
        + (D(-1) / D(12)) * r1v ** 3 * r4v * r5v ** 2 \
        + (D(-1) / D(12)) * r1v ** 2 * r2v ** 3 * r9v \
        + (D(-1) / D(4)) * r1v ** 2 * r2v ** 2 * r3v * r8v \
        + (D(-1) / D(4)) * r1v ** 2 * r2v ** 2 * r4v * r7v \
        + (D(-1) / D(4)) * r1v ** 2 * r2v ** 2 * r5v * r6v \
        + (D(-1) / D(4)) * r1v ** 2 * r2v * r3v ** 2 * r7v \
        + (D(-1) / D(2)) * r1v ** 2 * r2v * r3v * r4v * r6v \
        + (D(-1) / D(4)) * r1v ** 2 * r2v * r3v * r5v ** 2 \
        + (D(-1) / D(4)) * r1v ** 2 * r2v * r4v ** 2 * r5v \
        + (D(-1) / D(12)) * r1v ** 2 * r3v ** 3 * r6v \
        + (D(-1) / D(4)) * r1v ** 2 * r3v ** 2 * r4v * r5v \
        + (D(-1) / D(12)) * r1v ** 2 * r3v * r4v ** 3 \
        + (D(-1) / D(24)) * r1v * r2v ** 4 * r8v \
        + (D(-1) / D(6)) * r1v * r2v ** 3 * r3v * r7v \
        + (D(-1) / D(6)) * r1v * r2v ** 3 * r4v * r6v \
        + (D(-1) / D(12)) * r1v * r2v ** 3 * r5v ** 2 \
        + (D(-1) / D(4)) * r1v * r2v ** 2 * r3v ** 2 * r6v \
        + (D(-1) / D(2)) * r1v * r2v ** 2 * r3v * r4v * r5v \
        + (D(-1) / D(12)) * r1v * r2v ** 2 * r4v ** 3 \
        + (D(-1) / D(6)) * r1v * r2v * r3v ** 3 * r5v \
        + (D(-1) / D(4)) * r1v * r2v * r3v ** 2 * r4v ** 2 \
        + (D(-1) / D(24)) * r1v * r3v ** 4 * r4v \
        + (D(-1) / D(120)) * r2v ** 5 * r7v \
        + (D(-1) / D(24)) * r2v ** 4 * r3v * r6v \
        + (D(-1) / D(24)) * r2v ** 4 * r4v * r5v \
        + (D(-1) / D(12)) * r2v ** 3 * r3v ** 2 * r5v \
        + (D(-1) / D(12)) * r2v ** 3 * r3v * r4v ** 2 \
        + (D(-1) / D(12)) * r2v ** 2 * r3v ** 3 * r4v \
        + (D(-1) / D(120)) * r2v * r3v ** 5 \
        + (D(1) / D(5040)) * r1v ** 7 * r10v \
        + (D(1) / D(720)) * r1v ** 6 * r2v * r9v \
        + (D(1) / D(720)) * r1v ** 6 * r3v * r8v \
        + (D(1) / D(720)) * r1v ** 6 * r4v * r7v \
        + (D(1) / D(720)) * r1v ** 6 * r5v * r6v \
        + (D(1) / D(240)) * r1v ** 5 * r2v ** 2 * r8v \
        + (D(1) / D(120)) * r1v ** 5 * r2v * r3v * r7v \
        + (D(1) / D(120)) * r1v ** 5 * r2v * r4v * r6v \
        + (D(1) / D(240)) * r1v ** 5 * r2v * r5v ** 2 \
        + (D(1) / D(240)) * r1v ** 5 * r3v ** 2 * r6v \
        + (D(1) / D(120)) * r1v ** 5 * r3v * r4v * r5v \
        + (D(1) / D(720)) * r1v ** 5 * r4v ** 3 \
        + (D(1) / D(144)) * r1v ** 4 * r2v ** 3 * r7v \
        + (D(1) / D(48)) * r1v ** 4 * r2v ** 2 * r3v * r6v \
        + (D(1) / D(48)) * r1v ** 4 * r2v ** 2 * r4v * r5v \
        + (D(1) / D(48)) * r1v ** 4 * r2v * r3v ** 2 * r5v \
        + (D(1) / D(48)) * r1v ** 4 * r2v * r3v * r4v ** 2 \
        + (D(1) / D(144)) * r1v ** 4 * r3v ** 3 * r4v \
        + (D(1) / D(144)) * r1v ** 3 * r2v ** 4 * r6v \
        + (D(1) / D(36)) * r1v ** 3 * r2v ** 3 * r3v * r5v \
        + (D(1) / D(72)) * r1v ** 3 * r2v ** 3 * r4v ** 2 \
        + (D(1) / D(24)) * r1v ** 3 * r2v ** 2 * r3v ** 2 * r4v \
        + (D(1) / D(144)) * r1v ** 3 * r2v * r3v ** 4 \
        + (D(1) / D(240)) * r1v ** 2 * r2v ** 5 * r5v \
        + (D(1) / D(48)) * r1v ** 2 * r2v ** 4 * r3v * r4v \
        + (D(1) / D(72)) * r1v ** 2 * r2v ** 3 * r3v ** 3 \
        + (D(1) / D(720)) * r1v * r2v ** 6 * r4v \
        + (D(1) / D(240)) * r1v * r2v ** 5 * r3v ** 2 \
        + (D(1) / D(5040)) * r2v ** 7 * r3v \
        + (D(-1) / D(362880)) * r1v ** 9 * r8v \
        + (D(-1) / D(40320)) * r1v ** 8 * r2v * r7v \
        + (D(-1) / D(40320)) * r1v ** 8 * r3v * r6v \
        + (D(-1) / D(40320)) * r1v ** 8 * r4v * r5v \
        + (D(-1) / D(10080)) * r1v ** 7 * r2v ** 2 * r6v \
        + (D(-1) / D(5040)) * r1v ** 7 * r2v * r3v * r5v \
        + (D(-1) / D(10080)) * r1v ** 7 * r2v * r4v ** 2 \
        + (D(-1) / D(10080)) * r1v ** 7 * r3v ** 2 * r4v \
        + (D(-1) / D(4320)) * r1v ** 6 * r2v ** 3 * r5v \
        + (D(-1) / D(1440)) * r1v ** 6 * r2v ** 2 * r3v * r4v \
        + (D(-1) / D(4320)) * r1v ** 6 * r2v * r3v ** 3 \
        + (D(-1) / D(2880)) * r1v ** 5 * r2v ** 4 * r4v \
        + (D(-1) / D(1440)) * r1v ** 5 * r2v ** 3 * r3v ** 2 \
        + (D(-1) / D(2880)) * r1v ** 4 * r2v ** 5 * r3v \
        + (D(-1) / D(30240)) * r1v ** 3 * r2v ** 7 \
        + (D(1) / D(39916800)) * r1v ** 11 * r6v \
        + (D(1) / D(3628800)) * r1v ** 10 * r2v * r5v \
        + (D(1) / D(3628800)) * r1v ** 10 * r3v * r4v \
        + (D(1) / D(725760)) * r1v ** 9 * r2v ** 2 * r4v \
        + (D(1) / D(725760)) * r1v ** 9 * r2v * r3v ** 2 \
        + (D(1) / D(241920)) * r1v ** 8 * r2v ** 3 * r3v \
        + (D(1) / D(604800)) * r1v ** 7 * r2v ** 5 \
        + (D(-1) / D(6227020800)) * r1v ** 13 * r4v \
        + (D(-1) / D(479001600)) * r1v ** 12 * r2v * r3v \
        + (D(-1) / D(239500800)) * r1v ** 11 * r2v ** 3 \
        + (D(1) / D(1307674368000)) * r1v ** 15 * r2v
        ) \
        + (
        r17v \
        + (D(-1) / D(2)) * r1v ** 2 * r15v \
        + (D(-1)) * r1v * r2v * r14v \
        + (D(-1)) * r1v * r3v * r13v \
        + (D(-1)) * r1v * r4v * r12v \
        + (D(-1)) * r1v * r5v * r11v \
        + (D(-1)) * r1v * r6v * r10v \
        + (D(-1)) * r1v * r7v * r9v \
        + (D(-1) / D(2)) * r1v * r8v ** 2 \
        + (D(-1) / D(2)) * r2v ** 2 * r13v \
        + (D(-1)) * r2v * r3v * r12v \
        + (D(-1)) * r2v * r4v * r11v \
        + (D(-1)) * r2v * r5v * r10v \
        + (D(-1)) * r2v * r6v * r9v \
        + (D(-1)) * r2v * r7v * r8v \
        + (D(-1) / D(2)) * r3v ** 2 * r11v \
        + (D(-1)) * r3v * r4v * r10v \
        + (D(-1)) * r3v * r5v * r9v \
        + (D(-1)) * r3v * r6v * r8v \
        + (D(-1) / D(2)) * r3v * r7v ** 2 \
        + (D(-1) / D(2)) * r4v ** 2 * r9v \
        + (D(-1)) * r4v * r5v * r8v \
        + (D(-1)) * r4v * r6v * r7v \
        + (D(-1) / D(2)) * r5v ** 2 * r7v \
        + (D(-1) / D(2)) * r5v * r6v ** 2 \
        + (D(1) / D(24)) * r1v ** 4 * r13v \
        + (D(1) / D(6)) * r1v ** 3 * r2v * r12v \
        + (D(1) / D(6)) * r1v ** 3 * r3v * r11v \
        + (D(1) / D(6)) * r1v ** 3 * r4v * r10v \
        + (D(1) / D(6)) * r1v ** 3 * r5v * r9v \
        + (D(1) / D(6)) * r1v ** 3 * r6v * r8v \
        + (D(1) / D(12)) * r1v ** 3 * r7v ** 2 \
        + (D(1) / D(4)) * r1v ** 2 * r2v ** 2 * r11v \
        + (D(1) / D(2)) * r1v ** 2 * r2v * r3v * r10v \
        + (D(1) / D(2)) * r1v ** 2 * r2v * r4v * r9v \
        + (D(1) / D(2)) * r1v ** 2 * r2v * r5v * r8v \
        + (D(1) / D(2)) * r1v ** 2 * r2v * r6v * r7v \
        + (D(1) / D(4)) * r1v ** 2 * r3v ** 2 * r9v \
        + (D(1) / D(2)) * r1v ** 2 * r3v * r4v * r8v \
        + (D(1) / D(2)) * r1v ** 2 * r3v * r5v * r7v \
        + (D(1) / D(4)) * r1v ** 2 * r3v * r6v ** 2 \
        + (D(1) / D(4)) * r1v ** 2 * r4v ** 2 * r7v \
        + (D(1) / D(2)) * r1v ** 2 * r4v * r5v * r6v \
        + (D(1) / D(12)) * r1v ** 2 * r5v ** 3 \
        + (D(1) / D(6)) * r1v * r2v ** 3 * r10v \
        + (D(1) / D(2)) * r1v * r2v ** 2 * r3v * r9v \
        + (D(1) / D(2)) * r1v * r2v ** 2 * r4v * r8v \
        + (D(1) / D(2)) * r1v * r2v ** 2 * r5v * r7v \
        + (D(1) / D(4)) * r1v * r2v ** 2 * r6v ** 2 \
        + (D(1) / D(2)) * r1v * r2v * r3v ** 2 * r8v \
        + (D(1)) * r1v * r2v * r3v * r4v * r7v \
        + (D(1)) * r1v * r2v * r3v * r5v * r6v \
        + (D(1) / D(2)) * r1v * r2v * r4v ** 2 * r6v \
        + (D(1) / D(2)) * r1v * r2v * r4v * r5v ** 2 \
        + (D(1) / D(6)) * r1v * r3v ** 3 * r7v \
        + (D(1) / D(2)) * r1v * r3v ** 2 * r4v * r6v \
        + (D(1) / D(4)) * r1v * r3v ** 2 * r5v ** 2 \
        + (D(1) / D(2)) * r1v * r3v * r4v ** 2 * r5v \
        + (D(1) / D(24)) * r1v * r4v ** 4 \
        + (D(1) / D(24)) * r2v ** 4 * r9v \
        + (D(1) / D(6)) * r2v ** 3 * r3v * r8v \
        + (D(1) / D(6)) * r2v ** 3 * r4v * r7v \
        + (D(1) / D(6)) * r2v ** 3 * r5v * r6v \
        + (D(1) / D(4)) * r2v ** 2 * r3v ** 2 * r7v \
        + (D(1) / D(2)) * r2v ** 2 * r3v * r4v * r6v \
        + (D(1) / D(4)) * r2v ** 2 * r3v * r5v ** 2 \
        + (D(1) / D(4)) * r2v ** 2 * r4v ** 2 * r5v \
        + (D(1) / D(6)) * r2v * r3v ** 3 * r6v \
        + (D(1) / D(2)) * r2v * r3v ** 2 * r4v * r5v \
        + (D(1) / D(6)) * r2v * r3v * r4v ** 3 \
        + (D(1) / D(24)) * r3v ** 4 * r5v \
        + (D(1) / D(12)) * r3v ** 3 * r4v ** 2 \
        + (D(-1) / D(720)) * r1v ** 6 * r11v \
        + (D(-1) / D(120)) * r1v ** 5 * r2v * r10v \
        + (D(-1) / D(120)) * r1v ** 5 * r3v * r9v \
        + (D(-1) / D(120)) * r1v ** 5 * r4v * r8v \
        + (D(-1) / D(120)) * r1v ** 5 * r5v * r7v \
        + (D(-1) / D(240)) * r1v ** 5 * r6v ** 2 \
        + (D(-1) / D(48)) * r1v ** 4 * r2v ** 2 * r9v \
        + (D(-1) / D(24)) * r1v ** 4 * r2v * r3v * r8v \
        + (D(-1) / D(24)) * r1v ** 4 * r2v * r4v * r7v \
        + (D(-1) / D(24)) * r1v ** 4 * r2v * r5v * r6v \
        + (D(-1) / D(48)) * r1v ** 4 * r3v ** 2 * r7v \
        + (D(-1) / D(24)) * r1v ** 4 * r3v * r4v * r6v \
        + (D(-1) / D(48)) * r1v ** 4 * r3v * r5v ** 2 \
        + (D(-1) / D(48)) * r1v ** 4 * r4v ** 2 * r5v \
        + (D(-1) / D(36)) * r1v ** 3 * r2v ** 3 * r8v \
        + (D(-1) / D(12)) * r1v ** 3 * r2v ** 2 * r3v * r7v \
        + (D(-1) / D(12)) * r1v ** 3 * r2v ** 2 * r4v * r6v \
        + (D(-1) / D(24)) * r1v ** 3 * r2v ** 2 * r5v ** 2 \
        + (D(-1) / D(12)) * r1v ** 3 * r2v * r3v ** 2 * r6v \
        + (D(-1) / D(6)) * r1v ** 3 * r2v * r3v * r4v * r5v \
        + (D(-1) / D(36)) * r1v ** 3 * r2v * r4v ** 3 \
        + (D(-1) / D(36)) * r1v ** 3 * r3v ** 3 * r5v \
        + (D(-1) / D(24)) * r1v ** 3 * r3v ** 2 * r4v ** 2 \
        + (D(-1) / D(48)) * r1v ** 2 * r2v ** 4 * r7v \
        + (D(-1) / D(12)) * r1v ** 2 * r2v ** 3 * r3v * r6v \
        + (D(-1) / D(12)) * r1v ** 2 * r2v ** 3 * r4v * r5v \
        + (D(-1) / D(8)) * r1v ** 2 * r2v ** 2 * r3v ** 2 * r5v \
        + (D(-1) / D(8)) * r1v ** 2 * r2v ** 2 * r3v * r4v ** 2 \
        + (D(-1) / D(12)) * r1v ** 2 * r2v * r3v ** 3 * r4v \
        + (D(-1) / D(240)) * r1v ** 2 * r3v ** 5 \
        + (D(-1) / D(120)) * r1v * r2v ** 5 * r6v \
        + (D(-1) / D(24)) * r1v * r2v ** 4 * r3v * r5v \
        + (D(-1) / D(48)) * r1v * r2v ** 4 * r4v ** 2 \
        + (D(-1) / D(12)) * r1v * r2v ** 3 * r3v ** 2 * r4v \
        + (D(-1) / D(48)) * r1v * r2v ** 2 * r3v ** 4 \
        + (D(-1) / D(720)) * r2v ** 6 * r5v \
        + (D(-1) / D(120)) * r2v ** 5 * r3v * r4v \
        + (D(-1) / D(144)) * r2v ** 4 * r3v ** 3 \
        + (D(1) / D(40320)) * r1v ** 8 * r9v \
        + (D(1) / D(5040)) * r1v ** 7 * r2v * r8v \
        + (D(1) / D(5040)) * r1v ** 7 * r3v * r7v \
        + (D(1) / D(5040)) * r1v ** 7 * r4v * r6v \
        + (D(1) / D(10080)) * r1v ** 7 * r5v ** 2 \
        + (D(1) / D(1440)) * r1v ** 6 * r2v ** 2 * r7v \
        + (D(1) / D(720)) * r1v ** 6 * r2v * r3v * r6v \
        + (D(1) / D(720)) * r1v ** 6 * r2v * r4v * r5v \
        + (D(1) / D(1440)) * r1v ** 6 * r3v ** 2 * r5v \
        + (D(1) / D(1440)) * r1v ** 6 * r3v * r4v ** 2 \
        + (D(1) / D(720)) * r1v ** 5 * r2v ** 3 * r6v \
        + (D(1) / D(240)) * r1v ** 5 * r2v ** 2 * r3v * r5v \
        + (D(1) / D(480)) * r1v ** 5 * r2v ** 2 * r4v ** 2 \
        + (D(1) / D(240)) * r1v ** 5 * r2v * r3v ** 2 * r4v \
        + (D(1) / D(2880)) * r1v ** 5 * r3v ** 4 \
        + (D(1) / D(576)) * r1v ** 4 * r2v ** 4 * r5v \
        + (D(1) / D(144)) * r1v ** 4 * r2v ** 3 * r3v * r4v \
        + (D(1) / D(288)) * r1v ** 4 * r2v ** 2 * r3v ** 3 \
        + (D(1) / D(720)) * r1v ** 3 * r2v ** 5 * r4v \
        + (D(1) / D(288)) * r1v ** 3 * r2v ** 4 * r3v ** 2 \
        + (D(1) / D(1440)) * r1v ** 2 * r2v ** 6 * r3v \
        + (D(1) / D(40320)) * r1v * r2v ** 8 \
        + (D(-1) / D(3628800)) * r1v ** 10 * r7v \
        + (D(-1) / D(362880)) * r1v ** 9 * r2v * r6v \
        + (D(-1) / D(362880)) * r1v ** 9 * r3v * r5v \
        + (D(-1) / D(725760)) * r1v ** 9 * r4v ** 2 \
        + (D(-1) / D(80640)) * r1v ** 8 * r2v ** 2 * r5v \
        + (D(-1) / D(40320)) * r1v ** 8 * r2v * r3v * r4v \
        + (D(-1) / D(241920)) * r1v ** 8 * r3v ** 3 \
        + (D(-1) / D(30240)) * r1v ** 7 * r2v ** 3 * r4v \
        + (D(-1) / D(20160)) * r1v ** 7 * r2v ** 2 * r3v ** 2 \
        + (D(-1) / D(17280)) * r1v ** 6 * r2v ** 4 * r3v \
        + (D(-1) / D(86400)) * r1v ** 5 * r2v ** 6 \
        + (D(1) / D(479001600)) * r1v ** 12 * r5v \
        + (D(1) / D(39916800)) * r1v ** 11 * r2v * r4v \
        + (D(1) / D(79833600)) * r1v ** 11 * r3v ** 2 \
        + (D(1) / D(7257600)) * r1v ** 10 * r2v ** 2 * r3v \
        + (D(1) / D(8709120)) * r1v ** 9 * r2v ** 4 \
        + (D(-1) / D(87178291200)) * r1v ** 14 * r3v \
        + (D(-1) / D(12454041600)) * r1v ** 13 * r2v ** 2 \
        + (D(1) / D(355687428096000)) * r1v ** 17
        )
        ) \
        + 2 * (sinA * Y17 + X1 * Y16 + X2 * Y15 + X3 * Y14 + X4 * Y13
               + X5 * Y12 + X6 * Y11 + X7 * Y10 + X8 * Y9 + X9 * Y8
               + X10 * Y7 + X11 * Y6 + X12 * Y5 + X13 * Y4 + X14 * Y3
               + X15 * Y2 + X16 * Y1 + X17 * sinB)
    p18v = TAU * (b ** 18 + 2 * b ** 17)
    q18v = TAU * (b ** 18 + b ** 17 * half)
    r18v = 2 * TAU * b ** 17
    X18 = sinA * (
        (D(-1)) * p1v * p17v \
        + (D(-1)) * p2v * p16v \
        + (D(-1)) * p3v * p15v \
        + (D(-1)) * p4v * p14v \
        + (D(-1)) * p5v * p13v \
        + (D(-1)) * p6v * p12v \
        + (D(-1)) * p7v * p11v \
        + (D(-1)) * p8v * p10v \
        + (D(-1) / D(2)) * p9v ** 2 \
        + (D(1) / D(6)) * p1v ** 3 * p15v \
        + (D(1) / D(2)) * p1v ** 2 * p2v * p14v \
        + (D(1) / D(2)) * p1v ** 2 * p3v * p13v \
        + (D(1) / D(2)) * p1v ** 2 * p4v * p12v \
        + (D(1) / D(2)) * p1v ** 2 * p5v * p11v \
        + (D(1) / D(2)) * p1v ** 2 * p6v * p10v \
        + (D(1) / D(2)) * p1v ** 2 * p7v * p9v \
        + (D(1) / D(4)) * p1v ** 2 * p8v ** 2 \
        + (D(1) / D(2)) * p1v * p2v ** 2 * p13v \
        + (D(1)) * p1v * p2v * p3v * p12v \
        + (D(1)) * p1v * p2v * p4v * p11v \
        + (D(1)) * p1v * p2v * p5v * p10v \
        + (D(1)) * p1v * p2v * p6v * p9v \
        + (D(1)) * p1v * p2v * p7v * p8v \
        + (D(1) / D(2)) * p1v * p3v ** 2 * p11v \
        + (D(1)) * p1v * p3v * p4v * p10v \
        + (D(1)) * p1v * p3v * p5v * p9v \
        + (D(1)) * p1v * p3v * p6v * p8v \
        + (D(1) / D(2)) * p1v * p3v * p7v ** 2 \
        + (D(1) / D(2)) * p1v * p4v ** 2 * p9v \
        + (D(1)) * p1v * p4v * p5v * p8v \
        + (D(1)) * p1v * p4v * p6v * p7v \
        + (D(1) / D(2)) * p1v * p5v ** 2 * p7v \
        + (D(1) / D(2)) * p1v * p5v * p6v ** 2 \
        + (D(1) / D(6)) * p2v ** 3 * p12v \
        + (D(1) / D(2)) * p2v ** 2 * p3v * p11v \
        + (D(1) / D(2)) * p2v ** 2 * p4v * p10v \
        + (D(1) / D(2)) * p2v ** 2 * p5v * p9v \
        + (D(1) / D(2)) * p2v ** 2 * p6v * p8v \
        + (D(1) / D(4)) * p2v ** 2 * p7v ** 2 \
        + (D(1) / D(2)) * p2v * p3v ** 2 * p10v \
        + (D(1)) * p2v * p3v * p4v * p9v \
        + (D(1)) * p2v * p3v * p5v * p8v \
        + (D(1)) * p2v * p3v * p6v * p7v \
        + (D(1) / D(2)) * p2v * p4v ** 2 * p8v \
        + (D(1)) * p2v * p4v * p5v * p7v \
        + (D(1) / D(2)) * p2v * p4v * p6v ** 2 \
        + (D(1) / D(2)) * p2v * p5v ** 2 * p6v \
        + (D(1) / D(6)) * p3v ** 3 * p9v \
        + (D(1) / D(2)) * p3v ** 2 * p4v * p8v \
        + (D(1) / D(2)) * p3v ** 2 * p5v * p7v \
        + (D(1) / D(4)) * p3v ** 2 * p6v ** 2 \
        + (D(1) / D(2)) * p3v * p4v ** 2 * p7v \
        + (D(1)) * p3v * p4v * p5v * p6v \
        + (D(1) / D(6)) * p3v * p5v ** 3 \
        + (D(1) / D(6)) * p4v ** 3 * p6v \
        + (D(1) / D(4)) * p4v ** 2 * p5v ** 2 \
        + (D(-1) / D(120)) * p1v ** 5 * p13v \
        + (D(-1) / D(24)) * p1v ** 4 * p2v * p12v \
        + (D(-1) / D(24)) * p1v ** 4 * p3v * p11v \
        + (D(-1) / D(24)) * p1v ** 4 * p4v * p10v \
        + (D(-1) / D(24)) * p1v ** 4 * p5v * p9v \
        + (D(-1) / D(24)) * p1v ** 4 * p6v * p8v \
        + (D(-1) / D(48)) * p1v ** 4 * p7v ** 2 \
        + (D(-1) / D(12)) * p1v ** 3 * p2v ** 2 * p11v \
        + (D(-1) / D(6)) * p1v ** 3 * p2v * p3v * p10v \
        + (D(-1) / D(6)) * p1v ** 3 * p2v * p4v * p9v \
        + (D(-1) / D(6)) * p1v ** 3 * p2v * p5v * p8v \
        + (D(-1) / D(6)) * p1v ** 3 * p2v * p6v * p7v \
        + (D(-1) / D(12)) * p1v ** 3 * p3v ** 2 * p9v \
        + (D(-1) / D(6)) * p1v ** 3 * p3v * p4v * p8v \
        + (D(-1) / D(6)) * p1v ** 3 * p3v * p5v * p7v \
        + (D(-1) / D(12)) * p1v ** 3 * p3v * p6v ** 2 \
        + (D(-1) / D(12)) * p1v ** 3 * p4v ** 2 * p7v \
        + (D(-1) / D(6)) * p1v ** 3 * p4v * p5v * p6v \
        + (D(-1) / D(36)) * p1v ** 3 * p5v ** 3 \
        + (D(-1) / D(12)) * p1v ** 2 * p2v ** 3 * p10v \
        + (D(-1) / D(4)) * p1v ** 2 * p2v ** 2 * p3v * p9v \
        + (D(-1) / D(4)) * p1v ** 2 * p2v ** 2 * p4v * p8v \
        + (D(-1) / D(4)) * p1v ** 2 * p2v ** 2 * p5v * p7v \
        + (D(-1) / D(8)) * p1v ** 2 * p2v ** 2 * p6v ** 2 \
        + (D(-1) / D(4)) * p1v ** 2 * p2v * p3v ** 2 * p8v \
        + (D(-1) / D(2)) * p1v ** 2 * p2v * p3v * p4v * p7v \
        + (D(-1) / D(2)) * p1v ** 2 * p2v * p3v * p5v * p6v \
        + (D(-1) / D(4)) * p1v ** 2 * p2v * p4v ** 2 * p6v \
        + (D(-1) / D(4)) * p1v ** 2 * p2v * p4v * p5v ** 2 \
        + (D(-1) / D(12)) * p1v ** 2 * p3v ** 3 * p7v \
        + (D(-1) / D(4)) * p1v ** 2 * p3v ** 2 * p4v * p6v \
        + (D(-1) / D(8)) * p1v ** 2 * p3v ** 2 * p5v ** 2 \
        + (D(-1) / D(4)) * p1v ** 2 * p3v * p4v ** 2 * p5v \
        + (D(-1) / D(48)) * p1v ** 2 * p4v ** 4 \
        + (D(-1) / D(24)) * p1v * p2v ** 4 * p9v \
        + (D(-1) / D(6)) * p1v * p2v ** 3 * p3v * p8v \
        + (D(-1) / D(6)) * p1v * p2v ** 3 * p4v * p7v \
        + (D(-1) / D(6)) * p1v * p2v ** 3 * p5v * p6v \
        + (D(-1) / D(4)) * p1v * p2v ** 2 * p3v ** 2 * p7v \
        + (D(-1) / D(2)) * p1v * p2v ** 2 * p3v * p4v * p6v \
        + (D(-1) / D(4)) * p1v * p2v ** 2 * p3v * p5v ** 2 \
        + (D(-1) / D(4)) * p1v * p2v ** 2 * p4v ** 2 * p5v \
        + (D(-1) / D(6)) * p1v * p2v * p3v ** 3 * p6v \
        + (D(-1) / D(2)) * p1v * p2v * p3v ** 2 * p4v * p5v \
        + (D(-1) / D(6)) * p1v * p2v * p3v * p4v ** 3 \
        + (D(-1) / D(24)) * p1v * p3v ** 4 * p5v \
        + (D(-1) / D(12)) * p1v * p3v ** 3 * p4v ** 2 \
        + (D(-1) / D(120)) * p2v ** 5 * p8v \
        + (D(-1) / D(24)) * p2v ** 4 * p3v * p7v \
        + (D(-1) / D(24)) * p2v ** 4 * p4v * p6v \
        + (D(-1) / D(48)) * p2v ** 4 * p5v ** 2 \
        + (D(-1) / D(12)) * p2v ** 3 * p3v ** 2 * p6v \
        + (D(-1) / D(6)) * p2v ** 3 * p3v * p4v * p5v \
        + (D(-1) / D(36)) * p2v ** 3 * p4v ** 3 \
        + (D(-1) / D(12)) * p2v ** 2 * p3v ** 3 * p5v \
        + (D(-1) / D(8)) * p2v ** 2 * p3v ** 2 * p4v ** 2 \
        + (D(-1) / D(24)) * p2v * p3v ** 4 * p4v \
        + (D(-1) / D(720)) * p3v ** 6 \
        + (D(1) / D(5040)) * p1v ** 7 * p11v \
        + (D(1) / D(720)) * p1v ** 6 * p2v * p10v \
        + (D(1) / D(720)) * p1v ** 6 * p3v * p9v \
        + (D(1) / D(720)) * p1v ** 6 * p4v * p8v \
        + (D(1) / D(720)) * p1v ** 6 * p5v * p7v \
        + (D(1) / D(1440)) * p1v ** 6 * p6v ** 2 \
        + (D(1) / D(240)) * p1v ** 5 * p2v ** 2 * p9v \
        + (D(1) / D(120)) * p1v ** 5 * p2v * p3v * p8v \
        + (D(1) / D(120)) * p1v ** 5 * p2v * p4v * p7v \
        + (D(1) / D(120)) * p1v ** 5 * p2v * p5v * p6v \
        + (D(1) / D(240)) * p1v ** 5 * p3v ** 2 * p7v \
        + (D(1) / D(120)) * p1v ** 5 * p3v * p4v * p6v \
        + (D(1) / D(240)) * p1v ** 5 * p3v * p5v ** 2 \
        + (D(1) / D(240)) * p1v ** 5 * p4v ** 2 * p5v \
        + (D(1) / D(144)) * p1v ** 4 * p2v ** 3 * p8v \
        + (D(1) / D(48)) * p1v ** 4 * p2v ** 2 * p3v * p7v \
        + (D(1) / D(48)) * p1v ** 4 * p2v ** 2 * p4v * p6v \
        + (D(1) / D(96)) * p1v ** 4 * p2v ** 2 * p5v ** 2 \
        + (D(1) / D(48)) * p1v ** 4 * p2v * p3v ** 2 * p6v \
        + (D(1) / D(24)) * p1v ** 4 * p2v * p3v * p4v * p5v \
        + (D(1) / D(144)) * p1v ** 4 * p2v * p4v ** 3 \
        + (D(1) / D(144)) * p1v ** 4 * p3v ** 3 * p5v \
        + (D(1) / D(96)) * p1v ** 4 * p3v ** 2 * p4v ** 2 \
        + (D(1) / D(144)) * p1v ** 3 * p2v ** 4 * p7v \
        + (D(1) / D(36)) * p1v ** 3 * p2v ** 3 * p3v * p6v \
        + (D(1) / D(36)) * p1v ** 3 * p2v ** 3 * p4v * p5v \
        + (D(1) / D(24)) * p1v ** 3 * p2v ** 2 * p3v ** 2 * p5v \
        + (D(1) / D(24)) * p1v ** 3 * p2v ** 2 * p3v * p4v ** 2 \
        + (D(1) / D(36)) * p1v ** 3 * p2v * p3v ** 3 * p4v \
        + (D(1) / D(720)) * p1v ** 3 * p3v ** 5 \
        + (D(1) / D(240)) * p1v ** 2 * p2v ** 5 * p6v \
        + (D(1) / D(48)) * p1v ** 2 * p2v ** 4 * p3v * p5v \
        + (D(1) / D(96)) * p1v ** 2 * p2v ** 4 * p4v ** 2 \
        + (D(1) / D(24)) * p1v ** 2 * p2v ** 3 * p3v ** 2 * p4v \
        + (D(1) / D(96)) * p1v ** 2 * p2v ** 2 * p3v ** 4 \
        + (D(1) / D(720)) * p1v * p2v ** 6 * p5v \
        + (D(1) / D(120)) * p1v * p2v ** 5 * p3v * p4v \
        + (D(1) / D(144)) * p1v * p2v ** 4 * p3v ** 3 \
        + (D(1) / D(5040)) * p2v ** 7 * p4v \
        + (D(1) / D(1440)) * p2v ** 6 * p3v ** 2 \
        + (D(-1) / D(362880)) * p1v ** 9 * p9v \
        + (D(-1) / D(40320)) * p1v ** 8 * p2v * p8v \
        + (D(-1) / D(40320)) * p1v ** 8 * p3v * p7v \
        + (D(-1) / D(40320)) * p1v ** 8 * p4v * p6v \
        + (D(-1) / D(80640)) * p1v ** 8 * p5v ** 2 \
        + (D(-1) / D(10080)) * p1v ** 7 * p2v ** 2 * p7v \
        + (D(-1) / D(5040)) * p1v ** 7 * p2v * p3v * p6v \
        + (D(-1) / D(5040)) * p1v ** 7 * p2v * p4v * p5v \
        + (D(-1) / D(10080)) * p1v ** 7 * p3v ** 2 * p5v \
        + (D(-1) / D(10080)) * p1v ** 7 * p3v * p4v ** 2 \
        + (D(-1) / D(4320)) * p1v ** 6 * p2v ** 3 * p6v \
        + (D(-1) / D(1440)) * p1v ** 6 * p2v ** 2 * p3v * p5v \
        + (D(-1) / D(2880)) * p1v ** 6 * p2v ** 2 * p4v ** 2 \
        + (D(-1) / D(1440)) * p1v ** 6 * p2v * p3v ** 2 * p4v \
        + (D(-1) / D(17280)) * p1v ** 6 * p3v ** 4 \
        + (D(-1) / D(2880)) * p1v ** 5 * p2v ** 4 * p5v \
        + (D(-1) / D(720)) * p1v ** 5 * p2v ** 3 * p3v * p4v \
        + (D(-1) / D(1440)) * p1v ** 5 * p2v ** 2 * p3v ** 3 \
        + (D(-1) / D(2880)) * p1v ** 4 * p2v ** 5 * p4v \
        + (D(-1) / D(1152)) * p1v ** 4 * p2v ** 4 * p3v ** 2 \
        + (D(-1) / D(4320)) * p1v ** 3 * p2v ** 6 * p3v \
        + (D(-1) / D(80640)) * p1v ** 2 * p2v ** 8 \
        + (D(1) / D(39916800)) * p1v ** 11 * p7v \
        + (D(1) / D(3628800)) * p1v ** 10 * p2v * p6v \
        + (D(1) / D(3628800)) * p1v ** 10 * p3v * p5v \
        + (D(1) / D(7257600)) * p1v ** 10 * p4v ** 2 \
        + (D(1) / D(725760)) * p1v ** 9 * p2v ** 2 * p5v \
        + (D(1) / D(362880)) * p1v ** 9 * p2v * p3v * p4v \
        + (D(1) / D(2177280)) * p1v ** 9 * p3v ** 3 \
        + (D(1) / D(241920)) * p1v ** 8 * p2v ** 3 * p4v \
        + (D(1) / D(161280)) * p1v ** 8 * p2v ** 2 * p3v ** 2 \
        + (D(1) / D(120960)) * p1v ** 7 * p2v ** 4 * p3v \
        + (D(1) / D(518400)) * p1v ** 6 * p2v ** 6 \
        + (D(-1) / D(6227020800)) * p1v ** 13 * p5v \
        + (D(-1) / D(479001600)) * p1v ** 12 * p2v * p4v \
        + (D(-1) / D(958003200)) * p1v ** 12 * p3v ** 2 \
        + (D(-1) / D(79833600)) * p1v ** 11 * p2v ** 2 * p3v \
        + (D(-1) / D(87091200)) * p1v ** 10 * p2v ** 4 \
        + (D(1) / D(1307674368000)) * p1v ** 15 * p3v \
        + (D(1) / D(174356582400)) * p1v ** 14 * p2v ** 2 \
        + (D(-1) / D(6402373705728000)) * p1v ** 18
        ) \
        + cosA * (
        p18v \
        + (D(-1) / D(2)) * p1v ** 2 * p16v \
        + (D(-1)) * p1v * p2v * p15v \
        + (D(-1)) * p1v * p3v * p14v \
        + (D(-1)) * p1v * p4v * p13v \
        + (D(-1)) * p1v * p5v * p12v \
        + (D(-1)) * p1v * p6v * p11v \
        + (D(-1)) * p1v * p7v * p10v \
        + (D(-1)) * p1v * p8v * p9v \
        + (D(-1) / D(2)) * p2v ** 2 * p14v \
        + (D(-1)) * p2v * p3v * p13v \
        + (D(-1)) * p2v * p4v * p12v \
        + (D(-1)) * p2v * p5v * p11v \
        + (D(-1)) * p2v * p6v * p10v \
        + (D(-1)) * p2v * p7v * p9v \
        + (D(-1) / D(2)) * p2v * p8v ** 2 \
        + (D(-1) / D(2)) * p3v ** 2 * p12v \
        + (D(-1)) * p3v * p4v * p11v \
        + (D(-1)) * p3v * p5v * p10v \
        + (D(-1)) * p3v * p6v * p9v \
        + (D(-1)) * p3v * p7v * p8v \
        + (D(-1) / D(2)) * p4v ** 2 * p10v \
        + (D(-1)) * p4v * p5v * p9v \
        + (D(-1)) * p4v * p6v * p8v \
        + (D(-1) / D(2)) * p4v * p7v ** 2 \
        + (D(-1) / D(2)) * p5v ** 2 * p8v \
        + (D(-1)) * p5v * p6v * p7v \
        + (D(-1) / D(6)) * p6v ** 3 \
        + (D(1) / D(24)) * p1v ** 4 * p14v \
        + (D(1) / D(6)) * p1v ** 3 * p2v * p13v \
        + (D(1) / D(6)) * p1v ** 3 * p3v * p12v \
        + (D(1) / D(6)) * p1v ** 3 * p4v * p11v \
        + (D(1) / D(6)) * p1v ** 3 * p5v * p10v \
        + (D(1) / D(6)) * p1v ** 3 * p6v * p9v \
        + (D(1) / D(6)) * p1v ** 3 * p7v * p8v \
        + (D(1) / D(4)) * p1v ** 2 * p2v ** 2 * p12v \
        + (D(1) / D(2)) * p1v ** 2 * p2v * p3v * p11v \
        + (D(1) / D(2)) * p1v ** 2 * p2v * p4v * p10v \
        + (D(1) / D(2)) * p1v ** 2 * p2v * p5v * p9v \
        + (D(1) / D(2)) * p1v ** 2 * p2v * p6v * p8v \
        + (D(1) / D(4)) * p1v ** 2 * p2v * p7v ** 2 \
        + (D(1) / D(4)) * p1v ** 2 * p3v ** 2 * p10v \
        + (D(1) / D(2)) * p1v ** 2 * p3v * p4v * p9v \
        + (D(1) / D(2)) * p1v ** 2 * p3v * p5v * p8v \
        + (D(1) / D(2)) * p1v ** 2 * p3v * p6v * p7v \
        + (D(1) / D(4)) * p1v ** 2 * p4v ** 2 * p8v \
        + (D(1) / D(2)) * p1v ** 2 * p4v * p5v * p7v \
        + (D(1) / D(4)) * p1v ** 2 * p4v * p6v ** 2 \
        + (D(1) / D(4)) * p1v ** 2 * p5v ** 2 * p6v \
        + (D(1) / D(6)) * p1v * p2v ** 3 * p11v \
        + (D(1) / D(2)) * p1v * p2v ** 2 * p3v * p10v \
        + (D(1) / D(2)) * p1v * p2v ** 2 * p4v * p9v \
        + (D(1) / D(2)) * p1v * p2v ** 2 * p5v * p8v \
        + (D(1) / D(2)) * p1v * p2v ** 2 * p6v * p7v \
        + (D(1) / D(2)) * p1v * p2v * p3v ** 2 * p9v \
        + (D(1)) * p1v * p2v * p3v * p4v * p8v \
        + (D(1)) * p1v * p2v * p3v * p5v * p7v \
        + (D(1) / D(2)) * p1v * p2v * p3v * p6v ** 2 \
        + (D(1) / D(2)) * p1v * p2v * p4v ** 2 * p7v \
        + (D(1)) * p1v * p2v * p4v * p5v * p6v \
        + (D(1) / D(6)) * p1v * p2v * p5v ** 3 \
        + (D(1) / D(6)) * p1v * p3v ** 3 * p8v \
        + (D(1) / D(2)) * p1v * p3v ** 2 * p4v * p7v \
        + (D(1) / D(2)) * p1v * p3v ** 2 * p5v * p6v \
        + (D(1) / D(2)) * p1v * p3v * p4v ** 2 * p6v \
        + (D(1) / D(2)) * p1v * p3v * p4v * p5v ** 2 \
        + (D(1) / D(6)) * p1v * p4v ** 3 * p5v \
        + (D(1) / D(24)) * p2v ** 4 * p10v \
        + (D(1) / D(6)) * p2v ** 3 * p3v * p9v \
        + (D(1) / D(6)) * p2v ** 3 * p4v * p8v \
        + (D(1) / D(6)) * p2v ** 3 * p5v * p7v \
        + (D(1) / D(12)) * p2v ** 3 * p6v ** 2 \
        + (D(1) / D(4)) * p2v ** 2 * p3v ** 2 * p8v \
        + (D(1) / D(2)) * p2v ** 2 * p3v * p4v * p7v \
        + (D(1) / D(2)) * p2v ** 2 * p3v * p5v * p6v \
        + (D(1) / D(4)) * p2v ** 2 * p4v ** 2 * p6v \
        + (D(1) / D(4)) * p2v ** 2 * p4v * p5v ** 2 \
        + (D(1) / D(6)) * p2v * p3v ** 3 * p7v \
        + (D(1) / D(2)) * p2v * p3v ** 2 * p4v * p6v \
        + (D(1) / D(4)) * p2v * p3v ** 2 * p5v ** 2 \
        + (D(1) / D(2)) * p2v * p3v * p4v ** 2 * p5v \
        + (D(1) / D(24)) * p2v * p4v ** 4 \
        + (D(1) / D(24)) * p3v ** 4 * p6v \
        + (D(1) / D(6)) * p3v ** 3 * p4v * p5v \
        + (D(1) / D(12)) * p3v ** 2 * p4v ** 3 \
        + (D(-1) / D(720)) * p1v ** 6 * p12v \
        + (D(-1) / D(120)) * p1v ** 5 * p2v * p11v \
        + (D(-1) / D(120)) * p1v ** 5 * p3v * p10v \
        + (D(-1) / D(120)) * p1v ** 5 * p4v * p9v \
        + (D(-1) / D(120)) * p1v ** 5 * p5v * p8v \
        + (D(-1) / D(120)) * p1v ** 5 * p6v * p7v \
        + (D(-1) / D(48)) * p1v ** 4 * p2v ** 2 * p10v \
        + (D(-1) / D(24)) * p1v ** 4 * p2v * p3v * p9v \
        + (D(-1) / D(24)) * p1v ** 4 * p2v * p4v * p8v \
        + (D(-1) / D(24)) * p1v ** 4 * p2v * p5v * p7v \
        + (D(-1) / D(48)) * p1v ** 4 * p2v * p6v ** 2 \
        + (D(-1) / D(48)) * p1v ** 4 * p3v ** 2 * p8v \
        + (D(-1) / D(24)) * p1v ** 4 * p3v * p4v * p7v \
        + (D(-1) / D(24)) * p1v ** 4 * p3v * p5v * p6v \
        + (D(-1) / D(48)) * p1v ** 4 * p4v ** 2 * p6v \
        + (D(-1) / D(48)) * p1v ** 4 * p4v * p5v ** 2 \
        + (D(-1) / D(36)) * p1v ** 3 * p2v ** 3 * p9v \
        + (D(-1) / D(12)) * p1v ** 3 * p2v ** 2 * p3v * p8v \
        + (D(-1) / D(12)) * p1v ** 3 * p2v ** 2 * p4v * p7v \
        + (D(-1) / D(12)) * p1v ** 3 * p2v ** 2 * p5v * p6v \
        + (D(-1) / D(12)) * p1v ** 3 * p2v * p3v ** 2 * p7v \
        + (D(-1) / D(6)) * p1v ** 3 * p2v * p3v * p4v * p6v \
        + (D(-1) / D(12)) * p1v ** 3 * p2v * p3v * p5v ** 2 \
        + (D(-1) / D(12)) * p1v ** 3 * p2v * p4v ** 2 * p5v \
        + (D(-1) / D(36)) * p1v ** 3 * p3v ** 3 * p6v \
        + (D(-1) / D(12)) * p1v ** 3 * p3v ** 2 * p4v * p5v \
        + (D(-1) / D(36)) * p1v ** 3 * p3v * p4v ** 3 \
        + (D(-1) / D(48)) * p1v ** 2 * p2v ** 4 * p8v \
        + (D(-1) / D(12)) * p1v ** 2 * p2v ** 3 * p3v * p7v \
        + (D(-1) / D(12)) * p1v ** 2 * p2v ** 3 * p4v * p6v \
        + (D(-1) / D(24)) * p1v ** 2 * p2v ** 3 * p5v ** 2 \
        + (D(-1) / D(8)) * p1v ** 2 * p2v ** 2 * p3v ** 2 * p6v \
        + (D(-1) / D(4)) * p1v ** 2 * p2v ** 2 * p3v * p4v * p5v \
        + (D(-1) / D(24)) * p1v ** 2 * p2v ** 2 * p4v ** 3 \
        + (D(-1) / D(12)) * p1v ** 2 * p2v * p3v ** 3 * p5v \
        + (D(-1) / D(8)) * p1v ** 2 * p2v * p3v ** 2 * p4v ** 2 \
        + (D(-1) / D(48)) * p1v ** 2 * p3v ** 4 * p4v \
        + (D(-1) / D(120)) * p1v * p2v ** 5 * p7v \
        + (D(-1) / D(24)) * p1v * p2v ** 4 * p3v * p6v \
        + (D(-1) / D(24)) * p1v * p2v ** 4 * p4v * p5v \
        + (D(-1) / D(12)) * p1v * p2v ** 3 * p3v ** 2 * p5v \
        + (D(-1) / D(12)) * p1v * p2v ** 3 * p3v * p4v ** 2 \
        + (D(-1) / D(12)) * p1v * p2v ** 2 * p3v ** 3 * p4v \
        + (D(-1) / D(120)) * p1v * p2v * p3v ** 5 \
        + (D(-1) / D(720)) * p2v ** 6 * p6v \
        + (D(-1) / D(120)) * p2v ** 5 * p3v * p5v \
        + (D(-1) / D(240)) * p2v ** 5 * p4v ** 2 \
        + (D(-1) / D(48)) * p2v ** 4 * p3v ** 2 * p4v \
        + (D(-1) / D(144)) * p2v ** 3 * p3v ** 4 \
        + (D(1) / D(40320)) * p1v ** 8 * p10v \
        + (D(1) / D(5040)) * p1v ** 7 * p2v * p9v \
        + (D(1) / D(5040)) * p1v ** 7 * p3v * p8v \
        + (D(1) / D(5040)) * p1v ** 7 * p4v * p7v \
        + (D(1) / D(5040)) * p1v ** 7 * p5v * p6v \
        + (D(1) / D(1440)) * p1v ** 6 * p2v ** 2 * p8v \
        + (D(1) / D(720)) * p1v ** 6 * p2v * p3v * p7v \
        + (D(1) / D(720)) * p1v ** 6 * p2v * p4v * p6v \
        + (D(1) / D(1440)) * p1v ** 6 * p2v * p5v ** 2 \
        + (D(1) / D(1440)) * p1v ** 6 * p3v ** 2 * p6v \
        + (D(1) / D(720)) * p1v ** 6 * p3v * p4v * p5v \
        + (D(1) / D(4320)) * p1v ** 6 * p4v ** 3 \
        + (D(1) / D(720)) * p1v ** 5 * p2v ** 3 * p7v \
        + (D(1) / D(240)) * p1v ** 5 * p2v ** 2 * p3v * p6v \
        + (D(1) / D(240)) * p1v ** 5 * p2v ** 2 * p4v * p5v \
        + (D(1) / D(240)) * p1v ** 5 * p2v * p3v ** 2 * p5v \
        + (D(1) / D(240)) * p1v ** 5 * p2v * p3v * p4v ** 2 \
        + (D(1) / D(720)) * p1v ** 5 * p3v ** 3 * p4v \
        + (D(1) / D(576)) * p1v ** 4 * p2v ** 4 * p6v \
        + (D(1) / D(144)) * p1v ** 4 * p2v ** 3 * p3v * p5v \
        + (D(1) / D(288)) * p1v ** 4 * p2v ** 3 * p4v ** 2 \
        + (D(1) / D(96)) * p1v ** 4 * p2v ** 2 * p3v ** 2 * p4v \
        + (D(1) / D(576)) * p1v ** 4 * p2v * p3v ** 4 \
        + (D(1) / D(720)) * p1v ** 3 * p2v ** 5 * p5v \
        + (D(1) / D(144)) * p1v ** 3 * p2v ** 4 * p3v * p4v \
        + (D(1) / D(216)) * p1v ** 3 * p2v ** 3 * p3v ** 3 \
        + (D(1) / D(1440)) * p1v ** 2 * p2v ** 6 * p4v \
        + (D(1) / D(480)) * p1v ** 2 * p2v ** 5 * p3v ** 2 \
        + (D(1) / D(5040)) * p1v * p2v ** 7 * p3v \
        + (D(1) / D(362880)) * p2v ** 9 \
        + (D(-1) / D(3628800)) * p1v ** 10 * p8v \
        + (D(-1) / D(362880)) * p1v ** 9 * p2v * p7v \
        + (D(-1) / D(362880)) * p1v ** 9 * p3v * p6v \
        + (D(-1) / D(362880)) * p1v ** 9 * p4v * p5v \
        + (D(-1) / D(80640)) * p1v ** 8 * p2v ** 2 * p6v \
        + (D(-1) / D(40320)) * p1v ** 8 * p2v * p3v * p5v \
        + (D(-1) / D(80640)) * p1v ** 8 * p2v * p4v ** 2 \
        + (D(-1) / D(80640)) * p1v ** 8 * p3v ** 2 * p4v \
        + (D(-1) / D(30240)) * p1v ** 7 * p2v ** 3 * p5v \
        + (D(-1) / D(10080)) * p1v ** 7 * p2v ** 2 * p3v * p4v \
        + (D(-1) / D(30240)) * p1v ** 7 * p2v * p3v ** 3 \
        + (D(-1) / D(17280)) * p1v ** 6 * p2v ** 4 * p4v \
        + (D(-1) / D(8640)) * p1v ** 6 * p2v ** 3 * p3v ** 2 \
        + (D(-1) / D(14400)) * p1v ** 5 * p2v ** 5 * p3v \
        + (D(-1) / D(120960)) * p1v ** 4 * p2v ** 7 \
        + (D(1) / D(479001600)) * p1v ** 12 * p6v \
        + (D(1) / D(39916800)) * p1v ** 11 * p2v * p5v \
        + (D(1) / D(39916800)) * p1v ** 11 * p3v * p4v \
        + (D(1) / D(7257600)) * p1v ** 10 * p2v ** 2 * p4v \
        + (D(1) / D(7257600)) * p1v ** 10 * p2v * p3v ** 2 \
        + (D(1) / D(2177280)) * p1v ** 9 * p2v ** 3 * p3v \
        + (D(1) / D(4838400)) * p1v ** 8 * p2v ** 5 \
        + (D(-1) / D(87178291200)) * p1v ** 14 * p4v \
        + (D(-1) / D(6227020800)) * p1v ** 13 * p2v * p3v \
        + (D(-1) / D(2874009600)) * p1v ** 12 * p2v ** 3 \
        + (D(1) / D(20922789888000)) * p1v ** 16 * p2v
        )
    Y18 = sinB * (
        (D(-1)) * q1v * q17v \
        + (D(-1)) * q2v * q16v \
        + (D(-1)) * q3v * q15v \
        + (D(-1)) * q4v * q14v \
        + (D(-1)) * q5v * q13v \
        + (D(-1)) * q6v * q12v \
        + (D(-1)) * q7v * q11v \
        + (D(-1)) * q8v * q10v \
        + (D(-1) / D(2)) * q9v ** 2 \
        + (D(1) / D(6)) * q1v ** 3 * q15v \
        + (D(1) / D(2)) * q1v ** 2 * q2v * q14v \
        + (D(1) / D(2)) * q1v ** 2 * q3v * q13v \
        + (D(1) / D(2)) * q1v ** 2 * q4v * q12v \
        + (D(1) / D(2)) * q1v ** 2 * q5v * q11v \
        + (D(1) / D(2)) * q1v ** 2 * q6v * q10v \
        + (D(1) / D(2)) * q1v ** 2 * q7v * q9v \
        + (D(1) / D(4)) * q1v ** 2 * q8v ** 2 \
        + (D(1) / D(2)) * q1v * q2v ** 2 * q13v \
        + (D(1)) * q1v * q2v * q3v * q12v \
        + (D(1)) * q1v * q2v * q4v * q11v \
        + (D(1)) * q1v * q2v * q5v * q10v \
        + (D(1)) * q1v * q2v * q6v * q9v \
        + (D(1)) * q1v * q2v * q7v * q8v \
        + (D(1) / D(2)) * q1v * q3v ** 2 * q11v \
        + (D(1)) * q1v * q3v * q4v * q10v \
        + (D(1)) * q1v * q3v * q5v * q9v \
        + (D(1)) * q1v * q3v * q6v * q8v \
        + (D(1) / D(2)) * q1v * q3v * q7v ** 2 \
        + (D(1) / D(2)) * q1v * q4v ** 2 * q9v \
        + (D(1)) * q1v * q4v * q5v * q8v \
        + (D(1)) * q1v * q4v * q6v * q7v \
        + (D(1) / D(2)) * q1v * q5v ** 2 * q7v \
        + (D(1) / D(2)) * q1v * q5v * q6v ** 2 \
        + (D(1) / D(6)) * q2v ** 3 * q12v \
        + (D(1) / D(2)) * q2v ** 2 * q3v * q11v \
        + (D(1) / D(2)) * q2v ** 2 * q4v * q10v \
        + (D(1) / D(2)) * q2v ** 2 * q5v * q9v \
        + (D(1) / D(2)) * q2v ** 2 * q6v * q8v \
        + (D(1) / D(4)) * q2v ** 2 * q7v ** 2 \
        + (D(1) / D(2)) * q2v * q3v ** 2 * q10v \
        + (D(1)) * q2v * q3v * q4v * q9v \
        + (D(1)) * q2v * q3v * q5v * q8v \
        + (D(1)) * q2v * q3v * q6v * q7v \
        + (D(1) / D(2)) * q2v * q4v ** 2 * q8v \
        + (D(1)) * q2v * q4v * q5v * q7v \
        + (D(1) / D(2)) * q2v * q4v * q6v ** 2 \
        + (D(1) / D(2)) * q2v * q5v ** 2 * q6v \
        + (D(1) / D(6)) * q3v ** 3 * q9v \
        + (D(1) / D(2)) * q3v ** 2 * q4v * q8v \
        + (D(1) / D(2)) * q3v ** 2 * q5v * q7v \
        + (D(1) / D(4)) * q3v ** 2 * q6v ** 2 \
        + (D(1) / D(2)) * q3v * q4v ** 2 * q7v \
        + (D(1)) * q3v * q4v * q5v * q6v \
        + (D(1) / D(6)) * q3v * q5v ** 3 \
        + (D(1) / D(6)) * q4v ** 3 * q6v \
        + (D(1) / D(4)) * q4v ** 2 * q5v ** 2 \
        + (D(-1) / D(120)) * q1v ** 5 * q13v \
        + (D(-1) / D(24)) * q1v ** 4 * q2v * q12v \
        + (D(-1) / D(24)) * q1v ** 4 * q3v * q11v \
        + (D(-1) / D(24)) * q1v ** 4 * q4v * q10v \
        + (D(-1) / D(24)) * q1v ** 4 * q5v * q9v \
        + (D(-1) / D(24)) * q1v ** 4 * q6v * q8v \
        + (D(-1) / D(48)) * q1v ** 4 * q7v ** 2 \
        + (D(-1) / D(12)) * q1v ** 3 * q2v ** 2 * q11v \
        + (D(-1) / D(6)) * q1v ** 3 * q2v * q3v * q10v \
        + (D(-1) / D(6)) * q1v ** 3 * q2v * q4v * q9v \
        + (D(-1) / D(6)) * q1v ** 3 * q2v * q5v * q8v \
        + (D(-1) / D(6)) * q1v ** 3 * q2v * q6v * q7v \
        + (D(-1) / D(12)) * q1v ** 3 * q3v ** 2 * q9v \
        + (D(-1) / D(6)) * q1v ** 3 * q3v * q4v * q8v \
        + (D(-1) / D(6)) * q1v ** 3 * q3v * q5v * q7v \
        + (D(-1) / D(12)) * q1v ** 3 * q3v * q6v ** 2 \
        + (D(-1) / D(12)) * q1v ** 3 * q4v ** 2 * q7v \
        + (D(-1) / D(6)) * q1v ** 3 * q4v * q5v * q6v \
        + (D(-1) / D(36)) * q1v ** 3 * q5v ** 3 \
        + (D(-1) / D(12)) * q1v ** 2 * q2v ** 3 * q10v \
        + (D(-1) / D(4)) * q1v ** 2 * q2v ** 2 * q3v * q9v \
        + (D(-1) / D(4)) * q1v ** 2 * q2v ** 2 * q4v * q8v \
        + (D(-1) / D(4)) * q1v ** 2 * q2v ** 2 * q5v * q7v \
        + (D(-1) / D(8)) * q1v ** 2 * q2v ** 2 * q6v ** 2 \
        + (D(-1) / D(4)) * q1v ** 2 * q2v * q3v ** 2 * q8v \
        + (D(-1) / D(2)) * q1v ** 2 * q2v * q3v * q4v * q7v \
        + (D(-1) / D(2)) * q1v ** 2 * q2v * q3v * q5v * q6v \
        + (D(-1) / D(4)) * q1v ** 2 * q2v * q4v ** 2 * q6v \
        + (D(-1) / D(4)) * q1v ** 2 * q2v * q4v * q5v ** 2 \
        + (D(-1) / D(12)) * q1v ** 2 * q3v ** 3 * q7v \
        + (D(-1) / D(4)) * q1v ** 2 * q3v ** 2 * q4v * q6v \
        + (D(-1) / D(8)) * q1v ** 2 * q3v ** 2 * q5v ** 2 \
        + (D(-1) / D(4)) * q1v ** 2 * q3v * q4v ** 2 * q5v \
        + (D(-1) / D(48)) * q1v ** 2 * q4v ** 4 \
        + (D(-1) / D(24)) * q1v * q2v ** 4 * q9v \
        + (D(-1) / D(6)) * q1v * q2v ** 3 * q3v * q8v \
        + (D(-1) / D(6)) * q1v * q2v ** 3 * q4v * q7v \
        + (D(-1) / D(6)) * q1v * q2v ** 3 * q5v * q6v \
        + (D(-1) / D(4)) * q1v * q2v ** 2 * q3v ** 2 * q7v \
        + (D(-1) / D(2)) * q1v * q2v ** 2 * q3v * q4v * q6v \
        + (D(-1) / D(4)) * q1v * q2v ** 2 * q3v * q5v ** 2 \
        + (D(-1) / D(4)) * q1v * q2v ** 2 * q4v ** 2 * q5v \
        + (D(-1) / D(6)) * q1v * q2v * q3v ** 3 * q6v \
        + (D(-1) / D(2)) * q1v * q2v * q3v ** 2 * q4v * q5v \
        + (D(-1) / D(6)) * q1v * q2v * q3v * q4v ** 3 \
        + (D(-1) / D(24)) * q1v * q3v ** 4 * q5v \
        + (D(-1) / D(12)) * q1v * q3v ** 3 * q4v ** 2 \
        + (D(-1) / D(120)) * q2v ** 5 * q8v \
        + (D(-1) / D(24)) * q2v ** 4 * q3v * q7v \
        + (D(-1) / D(24)) * q2v ** 4 * q4v * q6v \
        + (D(-1) / D(48)) * q2v ** 4 * q5v ** 2 \
        + (D(-1) / D(12)) * q2v ** 3 * q3v ** 2 * q6v \
        + (D(-1) / D(6)) * q2v ** 3 * q3v * q4v * q5v \
        + (D(-1) / D(36)) * q2v ** 3 * q4v ** 3 \
        + (D(-1) / D(12)) * q2v ** 2 * q3v ** 3 * q5v \
        + (D(-1) / D(8)) * q2v ** 2 * q3v ** 2 * q4v ** 2 \
        + (D(-1) / D(24)) * q2v * q3v ** 4 * q4v \
        + (D(-1) / D(720)) * q3v ** 6 \
        + (D(1) / D(5040)) * q1v ** 7 * q11v \
        + (D(1) / D(720)) * q1v ** 6 * q2v * q10v \
        + (D(1) / D(720)) * q1v ** 6 * q3v * q9v \
        + (D(1) / D(720)) * q1v ** 6 * q4v * q8v \
        + (D(1) / D(720)) * q1v ** 6 * q5v * q7v \
        + (D(1) / D(1440)) * q1v ** 6 * q6v ** 2 \
        + (D(1) / D(240)) * q1v ** 5 * q2v ** 2 * q9v \
        + (D(1) / D(120)) * q1v ** 5 * q2v * q3v * q8v \
        + (D(1) / D(120)) * q1v ** 5 * q2v * q4v * q7v \
        + (D(1) / D(120)) * q1v ** 5 * q2v * q5v * q6v \
        + (D(1) / D(240)) * q1v ** 5 * q3v ** 2 * q7v \
        + (D(1) / D(120)) * q1v ** 5 * q3v * q4v * q6v \
        + (D(1) / D(240)) * q1v ** 5 * q3v * q5v ** 2 \
        + (D(1) / D(240)) * q1v ** 5 * q4v ** 2 * q5v \
        + (D(1) / D(144)) * q1v ** 4 * q2v ** 3 * q8v \
        + (D(1) / D(48)) * q1v ** 4 * q2v ** 2 * q3v * q7v \
        + (D(1) / D(48)) * q1v ** 4 * q2v ** 2 * q4v * q6v \
        + (D(1) / D(96)) * q1v ** 4 * q2v ** 2 * q5v ** 2 \
        + (D(1) / D(48)) * q1v ** 4 * q2v * q3v ** 2 * q6v \
        + (D(1) / D(24)) * q1v ** 4 * q2v * q3v * q4v * q5v \
        + (D(1) / D(144)) * q1v ** 4 * q2v * q4v ** 3 \
        + (D(1) / D(144)) * q1v ** 4 * q3v ** 3 * q5v \
        + (D(1) / D(96)) * q1v ** 4 * q3v ** 2 * q4v ** 2 \
        + (D(1) / D(144)) * q1v ** 3 * q2v ** 4 * q7v \
        + (D(1) / D(36)) * q1v ** 3 * q2v ** 3 * q3v * q6v \
        + (D(1) / D(36)) * q1v ** 3 * q2v ** 3 * q4v * q5v \
        + (D(1) / D(24)) * q1v ** 3 * q2v ** 2 * q3v ** 2 * q5v \
        + (D(1) / D(24)) * q1v ** 3 * q2v ** 2 * q3v * q4v ** 2 \
        + (D(1) / D(36)) * q1v ** 3 * q2v * q3v ** 3 * q4v \
        + (D(1) / D(720)) * q1v ** 3 * q3v ** 5 \
        + (D(1) / D(240)) * q1v ** 2 * q2v ** 5 * q6v \
        + (D(1) / D(48)) * q1v ** 2 * q2v ** 4 * q3v * q5v \
        + (D(1) / D(96)) * q1v ** 2 * q2v ** 4 * q4v ** 2 \
        + (D(1) / D(24)) * q1v ** 2 * q2v ** 3 * q3v ** 2 * q4v \
        + (D(1) / D(96)) * q1v ** 2 * q2v ** 2 * q3v ** 4 \
        + (D(1) / D(720)) * q1v * q2v ** 6 * q5v \
        + (D(1) / D(120)) * q1v * q2v ** 5 * q3v * q4v \
        + (D(1) / D(144)) * q1v * q2v ** 4 * q3v ** 3 \
        + (D(1) / D(5040)) * q2v ** 7 * q4v \
        + (D(1) / D(1440)) * q2v ** 6 * q3v ** 2 \
        + (D(-1) / D(362880)) * q1v ** 9 * q9v \
        + (D(-1) / D(40320)) * q1v ** 8 * q2v * q8v \
        + (D(-1) / D(40320)) * q1v ** 8 * q3v * q7v \
        + (D(-1) / D(40320)) * q1v ** 8 * q4v * q6v \
        + (D(-1) / D(80640)) * q1v ** 8 * q5v ** 2 \
        + (D(-1) / D(10080)) * q1v ** 7 * q2v ** 2 * q7v \
        + (D(-1) / D(5040)) * q1v ** 7 * q2v * q3v * q6v \
        + (D(-1) / D(5040)) * q1v ** 7 * q2v * q4v * q5v \
        + (D(-1) / D(10080)) * q1v ** 7 * q3v ** 2 * q5v \
        + (D(-1) / D(10080)) * q1v ** 7 * q3v * q4v ** 2 \
        + (D(-1) / D(4320)) * q1v ** 6 * q2v ** 3 * q6v \
        + (D(-1) / D(1440)) * q1v ** 6 * q2v ** 2 * q3v * q5v \
        + (D(-1) / D(2880)) * q1v ** 6 * q2v ** 2 * q4v ** 2 \
        + (D(-1) / D(1440)) * q1v ** 6 * q2v * q3v ** 2 * q4v \
        + (D(-1) / D(17280)) * q1v ** 6 * q3v ** 4 \
        + (D(-1) / D(2880)) * q1v ** 5 * q2v ** 4 * q5v \
        + (D(-1) / D(720)) * q1v ** 5 * q2v ** 3 * q3v * q4v \
        + (D(-1) / D(1440)) * q1v ** 5 * q2v ** 2 * q3v ** 3 \
        + (D(-1) / D(2880)) * q1v ** 4 * q2v ** 5 * q4v \
        + (D(-1) / D(1152)) * q1v ** 4 * q2v ** 4 * q3v ** 2 \
        + (D(-1) / D(4320)) * q1v ** 3 * q2v ** 6 * q3v \
        + (D(-1) / D(80640)) * q1v ** 2 * q2v ** 8 \
        + (D(1) / D(39916800)) * q1v ** 11 * q7v \
        + (D(1) / D(3628800)) * q1v ** 10 * q2v * q6v \
        + (D(1) / D(3628800)) * q1v ** 10 * q3v * q5v \
        + (D(1) / D(7257600)) * q1v ** 10 * q4v ** 2 \
        + (D(1) / D(725760)) * q1v ** 9 * q2v ** 2 * q5v \
        + (D(1) / D(362880)) * q1v ** 9 * q2v * q3v * q4v \
        + (D(1) / D(2177280)) * q1v ** 9 * q3v ** 3 \
        + (D(1) / D(241920)) * q1v ** 8 * q2v ** 3 * q4v \
        + (D(1) / D(161280)) * q1v ** 8 * q2v ** 2 * q3v ** 2 \
        + (D(1) / D(120960)) * q1v ** 7 * q2v ** 4 * q3v \
        + (D(1) / D(518400)) * q1v ** 6 * q2v ** 6 \
        + (D(-1) / D(6227020800)) * q1v ** 13 * q5v \
        + (D(-1) / D(479001600)) * q1v ** 12 * q2v * q4v \
        + (D(-1) / D(958003200)) * q1v ** 12 * q3v ** 2 \
        + (D(-1) / D(79833600)) * q1v ** 11 * q2v ** 2 * q3v \
        + (D(-1) / D(87091200)) * q1v ** 10 * q2v ** 4 \
        + (D(1) / D(1307674368000)) * q1v ** 15 * q3v \
        + (D(1) / D(174356582400)) * q1v ** 14 * q2v ** 2 \
        + (D(-1) / D(6402373705728000)) * q1v ** 18
        ) \
        + cosB * (
        q18v \
        + (D(-1) / D(2)) * q1v ** 2 * q16v \
        + (D(-1)) * q1v * q2v * q15v \
        + (D(-1)) * q1v * q3v * q14v \
        + (D(-1)) * q1v * q4v * q13v \
        + (D(-1)) * q1v * q5v * q12v \
        + (D(-1)) * q1v * q6v * q11v \
        + (D(-1)) * q1v * q7v * q10v \
        + (D(-1)) * q1v * q8v * q9v \
        + (D(-1) / D(2)) * q2v ** 2 * q14v \
        + (D(-1)) * q2v * q3v * q13v \
        + (D(-1)) * q2v * q4v * q12v \
        + (D(-1)) * q2v * q5v * q11v \
        + (D(-1)) * q2v * q6v * q10v \
        + (D(-1)) * q2v * q7v * q9v \
        + (D(-1) / D(2)) * q2v * q8v ** 2 \
        + (D(-1) / D(2)) * q3v ** 2 * q12v \
        + (D(-1)) * q3v * q4v * q11v \
        + (D(-1)) * q3v * q5v * q10v \
        + (D(-1)) * q3v * q6v * q9v \
        + (D(-1)) * q3v * q7v * q8v \
        + (D(-1) / D(2)) * q4v ** 2 * q10v \
        + (D(-1)) * q4v * q5v * q9v \
        + (D(-1)) * q4v * q6v * q8v \
        + (D(-1) / D(2)) * q4v * q7v ** 2 \
        + (D(-1) / D(2)) * q5v ** 2 * q8v \
        + (D(-1)) * q5v * q6v * q7v \
        + (D(-1) / D(6)) * q6v ** 3 \
        + (D(1) / D(24)) * q1v ** 4 * q14v \
        + (D(1) / D(6)) * q1v ** 3 * q2v * q13v \
        + (D(1) / D(6)) * q1v ** 3 * q3v * q12v \
        + (D(1) / D(6)) * q1v ** 3 * q4v * q11v \
        + (D(1) / D(6)) * q1v ** 3 * q5v * q10v \
        + (D(1) / D(6)) * q1v ** 3 * q6v * q9v \
        + (D(1) / D(6)) * q1v ** 3 * q7v * q8v \
        + (D(1) / D(4)) * q1v ** 2 * q2v ** 2 * q12v \
        + (D(1) / D(2)) * q1v ** 2 * q2v * q3v * q11v \
        + (D(1) / D(2)) * q1v ** 2 * q2v * q4v * q10v \
        + (D(1) / D(2)) * q1v ** 2 * q2v * q5v * q9v \
        + (D(1) / D(2)) * q1v ** 2 * q2v * q6v * q8v \
        + (D(1) / D(4)) * q1v ** 2 * q2v * q7v ** 2 \
        + (D(1) / D(4)) * q1v ** 2 * q3v ** 2 * q10v \
        + (D(1) / D(2)) * q1v ** 2 * q3v * q4v * q9v \
        + (D(1) / D(2)) * q1v ** 2 * q3v * q5v * q8v \
        + (D(1) / D(2)) * q1v ** 2 * q3v * q6v * q7v \
        + (D(1) / D(4)) * q1v ** 2 * q4v ** 2 * q8v \
        + (D(1) / D(2)) * q1v ** 2 * q4v * q5v * q7v \
        + (D(1) / D(4)) * q1v ** 2 * q4v * q6v ** 2 \
        + (D(1) / D(4)) * q1v ** 2 * q5v ** 2 * q6v \
        + (D(1) / D(6)) * q1v * q2v ** 3 * q11v \
        + (D(1) / D(2)) * q1v * q2v ** 2 * q3v * q10v \
        + (D(1) / D(2)) * q1v * q2v ** 2 * q4v * q9v \
        + (D(1) / D(2)) * q1v * q2v ** 2 * q5v * q8v \
        + (D(1) / D(2)) * q1v * q2v ** 2 * q6v * q7v \
        + (D(1) / D(2)) * q1v * q2v * q3v ** 2 * q9v \
        + (D(1)) * q1v * q2v * q3v * q4v * q8v \
        + (D(1)) * q1v * q2v * q3v * q5v * q7v \
        + (D(1) / D(2)) * q1v * q2v * q3v * q6v ** 2 \
        + (D(1) / D(2)) * q1v * q2v * q4v ** 2 * q7v \
        + (D(1)) * q1v * q2v * q4v * q5v * q6v \
        + (D(1) / D(6)) * q1v * q2v * q5v ** 3 \
        + (D(1) / D(6)) * q1v * q3v ** 3 * q8v \
        + (D(1) / D(2)) * q1v * q3v ** 2 * q4v * q7v \
        + (D(1) / D(2)) * q1v * q3v ** 2 * q5v * q6v \
        + (D(1) / D(2)) * q1v * q3v * q4v ** 2 * q6v \
        + (D(1) / D(2)) * q1v * q3v * q4v * q5v ** 2 \
        + (D(1) / D(6)) * q1v * q4v ** 3 * q5v \
        + (D(1) / D(24)) * q2v ** 4 * q10v \
        + (D(1) / D(6)) * q2v ** 3 * q3v * q9v \
        + (D(1) / D(6)) * q2v ** 3 * q4v * q8v \
        + (D(1) / D(6)) * q2v ** 3 * q5v * q7v \
        + (D(1) / D(12)) * q2v ** 3 * q6v ** 2 \
        + (D(1) / D(4)) * q2v ** 2 * q3v ** 2 * q8v \
        + (D(1) / D(2)) * q2v ** 2 * q3v * q4v * q7v \
        + (D(1) / D(2)) * q2v ** 2 * q3v * q5v * q6v \
        + (D(1) / D(4)) * q2v ** 2 * q4v ** 2 * q6v \
        + (D(1) / D(4)) * q2v ** 2 * q4v * q5v ** 2 \
        + (D(1) / D(6)) * q2v * q3v ** 3 * q7v \
        + (D(1) / D(2)) * q2v * q3v ** 2 * q4v * q6v \
        + (D(1) / D(4)) * q2v * q3v ** 2 * q5v ** 2 \
        + (D(1) / D(2)) * q2v * q3v * q4v ** 2 * q5v \
        + (D(1) / D(24)) * q2v * q4v ** 4 \
        + (D(1) / D(24)) * q3v ** 4 * q6v \
        + (D(1) / D(6)) * q3v ** 3 * q4v * q5v \
        + (D(1) / D(12)) * q3v ** 2 * q4v ** 3 \
        + (D(-1) / D(720)) * q1v ** 6 * q12v \
        + (D(-1) / D(120)) * q1v ** 5 * q2v * q11v \
        + (D(-1) / D(120)) * q1v ** 5 * q3v * q10v \
        + (D(-1) / D(120)) * q1v ** 5 * q4v * q9v \
        + (D(-1) / D(120)) * q1v ** 5 * q5v * q8v \
        + (D(-1) / D(120)) * q1v ** 5 * q6v * q7v \
        + (D(-1) / D(48)) * q1v ** 4 * q2v ** 2 * q10v \
        + (D(-1) / D(24)) * q1v ** 4 * q2v * q3v * q9v \
        + (D(-1) / D(24)) * q1v ** 4 * q2v * q4v * q8v \
        + (D(-1) / D(24)) * q1v ** 4 * q2v * q5v * q7v \
        + (D(-1) / D(48)) * q1v ** 4 * q2v * q6v ** 2 \
        + (D(-1) / D(48)) * q1v ** 4 * q3v ** 2 * q8v \
        + (D(-1) / D(24)) * q1v ** 4 * q3v * q4v * q7v \
        + (D(-1) / D(24)) * q1v ** 4 * q3v * q5v * q6v \
        + (D(-1) / D(48)) * q1v ** 4 * q4v ** 2 * q6v \
        + (D(-1) / D(48)) * q1v ** 4 * q4v * q5v ** 2 \
        + (D(-1) / D(36)) * q1v ** 3 * q2v ** 3 * q9v \
        + (D(-1) / D(12)) * q1v ** 3 * q2v ** 2 * q3v * q8v \
        + (D(-1) / D(12)) * q1v ** 3 * q2v ** 2 * q4v * q7v \
        + (D(-1) / D(12)) * q1v ** 3 * q2v ** 2 * q5v * q6v \
        + (D(-1) / D(12)) * q1v ** 3 * q2v * q3v ** 2 * q7v \
        + (D(-1) / D(6)) * q1v ** 3 * q2v * q3v * q4v * q6v \
        + (D(-1) / D(12)) * q1v ** 3 * q2v * q3v * q5v ** 2 \
        + (D(-1) / D(12)) * q1v ** 3 * q2v * q4v ** 2 * q5v \
        + (D(-1) / D(36)) * q1v ** 3 * q3v ** 3 * q6v \
        + (D(-1) / D(12)) * q1v ** 3 * q3v ** 2 * q4v * q5v \
        + (D(-1) / D(36)) * q1v ** 3 * q3v * q4v ** 3 \
        + (D(-1) / D(48)) * q1v ** 2 * q2v ** 4 * q8v \
        + (D(-1) / D(12)) * q1v ** 2 * q2v ** 3 * q3v * q7v \
        + (D(-1) / D(12)) * q1v ** 2 * q2v ** 3 * q4v * q6v \
        + (D(-1) / D(24)) * q1v ** 2 * q2v ** 3 * q5v ** 2 \
        + (D(-1) / D(8)) * q1v ** 2 * q2v ** 2 * q3v ** 2 * q6v \
        + (D(-1) / D(4)) * q1v ** 2 * q2v ** 2 * q3v * q4v * q5v \
        + (D(-1) / D(24)) * q1v ** 2 * q2v ** 2 * q4v ** 3 \
        + (D(-1) / D(12)) * q1v ** 2 * q2v * q3v ** 3 * q5v \
        + (D(-1) / D(8)) * q1v ** 2 * q2v * q3v ** 2 * q4v ** 2 \
        + (D(-1) / D(48)) * q1v ** 2 * q3v ** 4 * q4v \
        + (D(-1) / D(120)) * q1v * q2v ** 5 * q7v \
        + (D(-1) / D(24)) * q1v * q2v ** 4 * q3v * q6v \
        + (D(-1) / D(24)) * q1v * q2v ** 4 * q4v * q5v \
        + (D(-1) / D(12)) * q1v * q2v ** 3 * q3v ** 2 * q5v \
        + (D(-1) / D(12)) * q1v * q2v ** 3 * q3v * q4v ** 2 \
        + (D(-1) / D(12)) * q1v * q2v ** 2 * q3v ** 3 * q4v \
        + (D(-1) / D(120)) * q1v * q2v * q3v ** 5 \
        + (D(-1) / D(720)) * q2v ** 6 * q6v \
        + (D(-1) / D(120)) * q2v ** 5 * q3v * q5v \
        + (D(-1) / D(240)) * q2v ** 5 * q4v ** 2 \
        + (D(-1) / D(48)) * q2v ** 4 * q3v ** 2 * q4v \
        + (D(-1) / D(144)) * q2v ** 3 * q3v ** 4 \
        + (D(1) / D(40320)) * q1v ** 8 * q10v \
        + (D(1) / D(5040)) * q1v ** 7 * q2v * q9v \
        + (D(1) / D(5040)) * q1v ** 7 * q3v * q8v \
        + (D(1) / D(5040)) * q1v ** 7 * q4v * q7v \
        + (D(1) / D(5040)) * q1v ** 7 * q5v * q6v \
        + (D(1) / D(1440)) * q1v ** 6 * q2v ** 2 * q8v \
        + (D(1) / D(720)) * q1v ** 6 * q2v * q3v * q7v \
        + (D(1) / D(720)) * q1v ** 6 * q2v * q4v * q6v \
        + (D(1) / D(1440)) * q1v ** 6 * q2v * q5v ** 2 \
        + (D(1) / D(1440)) * q1v ** 6 * q3v ** 2 * q6v \
        + (D(1) / D(720)) * q1v ** 6 * q3v * q4v * q5v \
        + (D(1) / D(4320)) * q1v ** 6 * q4v ** 3 \
        + (D(1) / D(720)) * q1v ** 5 * q2v ** 3 * q7v \
        + (D(1) / D(240)) * q1v ** 5 * q2v ** 2 * q3v * q6v \
        + (D(1) / D(240)) * q1v ** 5 * q2v ** 2 * q4v * q5v \
        + (D(1) / D(240)) * q1v ** 5 * q2v * q3v ** 2 * q5v \
        + (D(1) / D(240)) * q1v ** 5 * q2v * q3v * q4v ** 2 \
        + (D(1) / D(720)) * q1v ** 5 * q3v ** 3 * q4v \
        + (D(1) / D(576)) * q1v ** 4 * q2v ** 4 * q6v \
        + (D(1) / D(144)) * q1v ** 4 * q2v ** 3 * q3v * q5v \
        + (D(1) / D(288)) * q1v ** 4 * q2v ** 3 * q4v ** 2 \
        + (D(1) / D(96)) * q1v ** 4 * q2v ** 2 * q3v ** 2 * q4v \
        + (D(1) / D(576)) * q1v ** 4 * q2v * q3v ** 4 \
        + (D(1) / D(720)) * q1v ** 3 * q2v ** 5 * q5v \
        + (D(1) / D(144)) * q1v ** 3 * q2v ** 4 * q3v * q4v \
        + (D(1) / D(216)) * q1v ** 3 * q2v ** 3 * q3v ** 3 \
        + (D(1) / D(1440)) * q1v ** 2 * q2v ** 6 * q4v \
        + (D(1) / D(480)) * q1v ** 2 * q2v ** 5 * q3v ** 2 \
        + (D(1) / D(5040)) * q1v * q2v ** 7 * q3v \
        + (D(1) / D(362880)) * q2v ** 9 \
        + (D(-1) / D(3628800)) * q1v ** 10 * q8v \
        + (D(-1) / D(362880)) * q1v ** 9 * q2v * q7v \
        + (D(-1) / D(362880)) * q1v ** 9 * q3v * q6v \
        + (D(-1) / D(362880)) * q1v ** 9 * q4v * q5v \
        + (D(-1) / D(80640)) * q1v ** 8 * q2v ** 2 * q6v \
        + (D(-1) / D(40320)) * q1v ** 8 * q2v * q3v * q5v \
        + (D(-1) / D(80640)) * q1v ** 8 * q2v * q4v ** 2 \
        + (D(-1) / D(80640)) * q1v ** 8 * q3v ** 2 * q4v \
        + (D(-1) / D(30240)) * q1v ** 7 * q2v ** 3 * q5v \
        + (D(-1) / D(10080)) * q1v ** 7 * q2v ** 2 * q3v * q4v \
        + (D(-1) / D(30240)) * q1v ** 7 * q2v * q3v ** 3 \
        + (D(-1) / D(17280)) * q1v ** 6 * q2v ** 4 * q4v \
        + (D(-1) / D(8640)) * q1v ** 6 * q2v ** 3 * q3v ** 2 \
        + (D(-1) / D(14400)) * q1v ** 5 * q2v ** 5 * q3v \
        + (D(-1) / D(120960)) * q1v ** 4 * q2v ** 7 \
        + (D(1) / D(479001600)) * q1v ** 12 * q6v \
        + (D(1) / D(39916800)) * q1v ** 11 * q2v * q5v \
        + (D(1) / D(39916800)) * q1v ** 11 * q3v * q4v \
        + (D(1) / D(7257600)) * q1v ** 10 * q2v ** 2 * q4v \
        + (D(1) / D(7257600)) * q1v ** 10 * q2v * q3v ** 2 \
        + (D(1) / D(2177280)) * q1v ** 9 * q2v ** 3 * q3v \
        + (D(1) / D(4838400)) * q1v ** 8 * q2v ** 5 \
        + (D(-1) / D(87178291200)) * q1v ** 14 * q4v \
        + (D(-1) / D(6227020800)) * q1v ** 13 * q2v * q3v \
        + (D(-1) / D(2874009600)) * q1v ** 12 * q2v ** 3 \
        + (D(1) / D(20922789888000)) * q1v ** 16 * q2v
        )
    J = SQ2 * half * (
        (
        (D(-1)) * r1v * r17v \
        + (D(-1)) * r2v * r16v \
        + (D(-1)) * r3v * r15v \
        + (D(-1)) * r4v * r14v \
        + (D(-1)) * r5v * r13v \
        + (D(-1)) * r6v * r12v \
        + (D(-1)) * r7v * r11v \
        + (D(-1)) * r8v * r10v \
        + (D(-1) / D(2)) * r9v ** 2 \
        + (D(1) / D(6)) * r1v ** 3 * r15v \
        + (D(1) / D(2)) * r1v ** 2 * r2v * r14v \
        + (D(1) / D(2)) * r1v ** 2 * r3v * r13v \
        + (D(1) / D(2)) * r1v ** 2 * r4v * r12v \
        + (D(1) / D(2)) * r1v ** 2 * r5v * r11v \
        + (D(1) / D(2)) * r1v ** 2 * r6v * r10v \
        + (D(1) / D(2)) * r1v ** 2 * r7v * r9v \
        + (D(1) / D(4)) * r1v ** 2 * r8v ** 2 \
        + (D(1) / D(2)) * r1v * r2v ** 2 * r13v \
        + (D(1)) * r1v * r2v * r3v * r12v \
        + (D(1)) * r1v * r2v * r4v * r11v \
        + (D(1)) * r1v * r2v * r5v * r10v \
        + (D(1)) * r1v * r2v * r6v * r9v \
        + (D(1)) * r1v * r2v * r7v * r8v \
        + (D(1) / D(2)) * r1v * r3v ** 2 * r11v \
        + (D(1)) * r1v * r3v * r4v * r10v \
        + (D(1)) * r1v * r3v * r5v * r9v \
        + (D(1)) * r1v * r3v * r6v * r8v \
        + (D(1) / D(2)) * r1v * r3v * r7v ** 2 \
        + (D(1) / D(2)) * r1v * r4v ** 2 * r9v \
        + (D(1)) * r1v * r4v * r5v * r8v \
        + (D(1)) * r1v * r4v * r6v * r7v \
        + (D(1) / D(2)) * r1v * r5v ** 2 * r7v \
        + (D(1) / D(2)) * r1v * r5v * r6v ** 2 \
        + (D(1) / D(6)) * r2v ** 3 * r12v \
        + (D(1) / D(2)) * r2v ** 2 * r3v * r11v \
        + (D(1) / D(2)) * r2v ** 2 * r4v * r10v \
        + (D(1) / D(2)) * r2v ** 2 * r5v * r9v \
        + (D(1) / D(2)) * r2v ** 2 * r6v * r8v \
        + (D(1) / D(4)) * r2v ** 2 * r7v ** 2 \
        + (D(1) / D(2)) * r2v * r3v ** 2 * r10v \
        + (D(1)) * r2v * r3v * r4v * r9v \
        + (D(1)) * r2v * r3v * r5v * r8v \
        + (D(1)) * r2v * r3v * r6v * r7v \
        + (D(1) / D(2)) * r2v * r4v ** 2 * r8v \
        + (D(1)) * r2v * r4v * r5v * r7v \
        + (D(1) / D(2)) * r2v * r4v * r6v ** 2 \
        + (D(1) / D(2)) * r2v * r5v ** 2 * r6v \
        + (D(1) / D(6)) * r3v ** 3 * r9v \
        + (D(1) / D(2)) * r3v ** 2 * r4v * r8v \
        + (D(1) / D(2)) * r3v ** 2 * r5v * r7v \
        + (D(1) / D(4)) * r3v ** 2 * r6v ** 2 \
        + (D(1) / D(2)) * r3v * r4v ** 2 * r7v \
        + (D(1)) * r3v * r4v * r5v * r6v \
        + (D(1) / D(6)) * r3v * r5v ** 3 \
        + (D(1) / D(6)) * r4v ** 3 * r6v \
        + (D(1) / D(4)) * r4v ** 2 * r5v ** 2 \
        + (D(-1) / D(120)) * r1v ** 5 * r13v \
        + (D(-1) / D(24)) * r1v ** 4 * r2v * r12v \
        + (D(-1) / D(24)) * r1v ** 4 * r3v * r11v \
        + (D(-1) / D(24)) * r1v ** 4 * r4v * r10v \
        + (D(-1) / D(24)) * r1v ** 4 * r5v * r9v \
        + (D(-1) / D(24)) * r1v ** 4 * r6v * r8v \
        + (D(-1) / D(48)) * r1v ** 4 * r7v ** 2 \
        + (D(-1) / D(12)) * r1v ** 3 * r2v ** 2 * r11v \
        + (D(-1) / D(6)) * r1v ** 3 * r2v * r3v * r10v \
        + (D(-1) / D(6)) * r1v ** 3 * r2v * r4v * r9v \
        + (D(-1) / D(6)) * r1v ** 3 * r2v * r5v * r8v \
        + (D(-1) / D(6)) * r1v ** 3 * r2v * r6v * r7v \
        + (D(-1) / D(12)) * r1v ** 3 * r3v ** 2 * r9v \
        + (D(-1) / D(6)) * r1v ** 3 * r3v * r4v * r8v \
        + (D(-1) / D(6)) * r1v ** 3 * r3v * r5v * r7v \
        + (D(-1) / D(12)) * r1v ** 3 * r3v * r6v ** 2 \
        + (D(-1) / D(12)) * r1v ** 3 * r4v ** 2 * r7v \
        + (D(-1) / D(6)) * r1v ** 3 * r4v * r5v * r6v \
        + (D(-1) / D(36)) * r1v ** 3 * r5v ** 3 \
        + (D(-1) / D(12)) * r1v ** 2 * r2v ** 3 * r10v \
        + (D(-1) / D(4)) * r1v ** 2 * r2v ** 2 * r3v * r9v \
        + (D(-1) / D(4)) * r1v ** 2 * r2v ** 2 * r4v * r8v \
        + (D(-1) / D(4)) * r1v ** 2 * r2v ** 2 * r5v * r7v \
        + (D(-1) / D(8)) * r1v ** 2 * r2v ** 2 * r6v ** 2 \
        + (D(-1) / D(4)) * r1v ** 2 * r2v * r3v ** 2 * r8v \
        + (D(-1) / D(2)) * r1v ** 2 * r2v * r3v * r4v * r7v \
        + (D(-1) / D(2)) * r1v ** 2 * r2v * r3v * r5v * r6v \
        + (D(-1) / D(4)) * r1v ** 2 * r2v * r4v ** 2 * r6v \
        + (D(-1) / D(4)) * r1v ** 2 * r2v * r4v * r5v ** 2 \
        + (D(-1) / D(12)) * r1v ** 2 * r3v ** 3 * r7v \
        + (D(-1) / D(4)) * r1v ** 2 * r3v ** 2 * r4v * r6v \
        + (D(-1) / D(8)) * r1v ** 2 * r3v ** 2 * r5v ** 2 \
        + (D(-1) / D(4)) * r1v ** 2 * r3v * r4v ** 2 * r5v \
        + (D(-1) / D(48)) * r1v ** 2 * r4v ** 4 \
        + (D(-1) / D(24)) * r1v * r2v ** 4 * r9v \
        + (D(-1) / D(6)) * r1v * r2v ** 3 * r3v * r8v \
        + (D(-1) / D(6)) * r1v * r2v ** 3 * r4v * r7v \
        + (D(-1) / D(6)) * r1v * r2v ** 3 * r5v * r6v \
        + (D(-1) / D(4)) * r1v * r2v ** 2 * r3v ** 2 * r7v \
        + (D(-1) / D(2)) * r1v * r2v ** 2 * r3v * r4v * r6v \
        + (D(-1) / D(4)) * r1v * r2v ** 2 * r3v * r5v ** 2 \
        + (D(-1) / D(4)) * r1v * r2v ** 2 * r4v ** 2 * r5v \
        + (D(-1) / D(6)) * r1v * r2v * r3v ** 3 * r6v \
        + (D(-1) / D(2)) * r1v * r2v * r3v ** 2 * r4v * r5v \
        + (D(-1) / D(6)) * r1v * r2v * r3v * r4v ** 3 \
        + (D(-1) / D(24)) * r1v * r3v ** 4 * r5v \
        + (D(-1) / D(12)) * r1v * r3v ** 3 * r4v ** 2 \
        + (D(-1) / D(120)) * r2v ** 5 * r8v \
        + (D(-1) / D(24)) * r2v ** 4 * r3v * r7v \
        + (D(-1) / D(24)) * r2v ** 4 * r4v * r6v \
        + (D(-1) / D(48)) * r2v ** 4 * r5v ** 2 \
        + (D(-1) / D(12)) * r2v ** 3 * r3v ** 2 * r6v \
        + (D(-1) / D(6)) * r2v ** 3 * r3v * r4v * r5v \
        + (D(-1) / D(36)) * r2v ** 3 * r4v ** 3 \
        + (D(-1) / D(12)) * r2v ** 2 * r3v ** 3 * r5v \
        + (D(-1) / D(8)) * r2v ** 2 * r3v ** 2 * r4v ** 2 \
        + (D(-1) / D(24)) * r2v * r3v ** 4 * r4v \
        + (D(-1) / D(720)) * r3v ** 6 \
        + (D(1) / D(5040)) * r1v ** 7 * r11v \
        + (D(1) / D(720)) * r1v ** 6 * r2v * r10v \
        + (D(1) / D(720)) * r1v ** 6 * r3v * r9v \
        + (D(1) / D(720)) * r1v ** 6 * r4v * r8v \
        + (D(1) / D(720)) * r1v ** 6 * r5v * r7v \
        + (D(1) / D(1440)) * r1v ** 6 * r6v ** 2 \
        + (D(1) / D(240)) * r1v ** 5 * r2v ** 2 * r9v \
        + (D(1) / D(120)) * r1v ** 5 * r2v * r3v * r8v \
        + (D(1) / D(120)) * r1v ** 5 * r2v * r4v * r7v \
        + (D(1) / D(120)) * r1v ** 5 * r2v * r5v * r6v \
        + (D(1) / D(240)) * r1v ** 5 * r3v ** 2 * r7v \
        + (D(1) / D(120)) * r1v ** 5 * r3v * r4v * r6v \
        + (D(1) / D(240)) * r1v ** 5 * r3v * r5v ** 2 \
        + (D(1) / D(240)) * r1v ** 5 * r4v ** 2 * r5v \
        + (D(1) / D(144)) * r1v ** 4 * r2v ** 3 * r8v \
        + (D(1) / D(48)) * r1v ** 4 * r2v ** 2 * r3v * r7v \
        + (D(1) / D(48)) * r1v ** 4 * r2v ** 2 * r4v * r6v \
        + (D(1) / D(96)) * r1v ** 4 * r2v ** 2 * r5v ** 2 \
        + (D(1) / D(48)) * r1v ** 4 * r2v * r3v ** 2 * r6v \
        + (D(1) / D(24)) * r1v ** 4 * r2v * r3v * r4v * r5v \
        + (D(1) / D(144)) * r1v ** 4 * r2v * r4v ** 3 \
        + (D(1) / D(144)) * r1v ** 4 * r3v ** 3 * r5v \
        + (D(1) / D(96)) * r1v ** 4 * r3v ** 2 * r4v ** 2 \
        + (D(1) / D(144)) * r1v ** 3 * r2v ** 4 * r7v \
        + (D(1) / D(36)) * r1v ** 3 * r2v ** 3 * r3v * r6v \
        + (D(1) / D(36)) * r1v ** 3 * r2v ** 3 * r4v * r5v \
        + (D(1) / D(24)) * r1v ** 3 * r2v ** 2 * r3v ** 2 * r5v \
        + (D(1) / D(24)) * r1v ** 3 * r2v ** 2 * r3v * r4v ** 2 \
        + (D(1) / D(36)) * r1v ** 3 * r2v * r3v ** 3 * r4v \
        + (D(1) / D(720)) * r1v ** 3 * r3v ** 5 \
        + (D(1) / D(240)) * r1v ** 2 * r2v ** 5 * r6v \
        + (D(1) / D(48)) * r1v ** 2 * r2v ** 4 * r3v * r5v \
        + (D(1) / D(96)) * r1v ** 2 * r2v ** 4 * r4v ** 2 \
        + (D(1) / D(24)) * r1v ** 2 * r2v ** 3 * r3v ** 2 * r4v \
        + (D(1) / D(96)) * r1v ** 2 * r2v ** 2 * r3v ** 4 \
        + (D(1) / D(720)) * r1v * r2v ** 6 * r5v \
        + (D(1) / D(120)) * r1v * r2v ** 5 * r3v * r4v \
        + (D(1) / D(144)) * r1v * r2v ** 4 * r3v ** 3 \
        + (D(1) / D(5040)) * r2v ** 7 * r4v \
        + (D(1) / D(1440)) * r2v ** 6 * r3v ** 2 \
        + (D(-1) / D(362880)) * r1v ** 9 * r9v \
        + (D(-1) / D(40320)) * r1v ** 8 * r2v * r8v \
        + (D(-1) / D(40320)) * r1v ** 8 * r3v * r7v \
        + (D(-1) / D(40320)) * r1v ** 8 * r4v * r6v \
        + (D(-1) / D(80640)) * r1v ** 8 * r5v ** 2 \
        + (D(-1) / D(10080)) * r1v ** 7 * r2v ** 2 * r7v \
        + (D(-1) / D(5040)) * r1v ** 7 * r2v * r3v * r6v \
        + (D(-1) / D(5040)) * r1v ** 7 * r2v * r4v * r5v \
        + (D(-1) / D(10080)) * r1v ** 7 * r3v ** 2 * r5v \
        + (D(-1) / D(10080)) * r1v ** 7 * r3v * r4v ** 2 \
        + (D(-1) / D(4320)) * r1v ** 6 * r2v ** 3 * r6v \
        + (D(-1) / D(1440)) * r1v ** 6 * r2v ** 2 * r3v * r5v \
        + (D(-1) / D(2880)) * r1v ** 6 * r2v ** 2 * r4v ** 2 \
        + (D(-1) / D(1440)) * r1v ** 6 * r2v * r3v ** 2 * r4v \
        + (D(-1) / D(17280)) * r1v ** 6 * r3v ** 4 \
        + (D(-1) / D(2880)) * r1v ** 5 * r2v ** 4 * r5v \
        + (D(-1) / D(720)) * r1v ** 5 * r2v ** 3 * r3v * r4v \
        + (D(-1) / D(1440)) * r1v ** 5 * r2v ** 2 * r3v ** 3 \
        + (D(-1) / D(2880)) * r1v ** 4 * r2v ** 5 * r4v \
        + (D(-1) / D(1152)) * r1v ** 4 * r2v ** 4 * r3v ** 2 \
        + (D(-1) / D(4320)) * r1v ** 3 * r2v ** 6 * r3v \
        + (D(-1) / D(80640)) * r1v ** 2 * r2v ** 8 \
        + (D(1) / D(39916800)) * r1v ** 11 * r7v \
        + (D(1) / D(3628800)) * r1v ** 10 * r2v * r6v \
        + (D(1) / D(3628800)) * r1v ** 10 * r3v * r5v \
        + (D(1) / D(7257600)) * r1v ** 10 * r4v ** 2 \
        + (D(1) / D(725760)) * r1v ** 9 * r2v ** 2 * r5v \
        + (D(1) / D(362880)) * r1v ** 9 * r2v * r3v * r4v \
        + (D(1) / D(2177280)) * r1v ** 9 * r3v ** 3 \
        + (D(1) / D(241920)) * r1v ** 8 * r2v ** 3 * r4v \
        + (D(1) / D(161280)) * r1v ** 8 * r2v ** 2 * r3v ** 2 \
        + (D(1) / D(120960)) * r1v ** 7 * r2v ** 4 * r3v \
        + (D(1) / D(518400)) * r1v ** 6 * r2v ** 6 \
        + (D(-1) / D(6227020800)) * r1v ** 13 * r5v \
        + (D(-1) / D(479001600)) * r1v ** 12 * r2v * r4v \
        + (D(-1) / D(958003200)) * r1v ** 12 * r3v ** 2 \
        + (D(-1) / D(79833600)) * r1v ** 11 * r2v ** 2 * r3v \
        + (D(-1) / D(87091200)) * r1v ** 10 * r2v ** 4 \
        + (D(1) / D(1307674368000)) * r1v ** 15 * r3v \
        + (D(1) / D(174356582400)) * r1v ** 14 * r2v ** 2 \
        + (D(-1) / D(6402373705728000)) * r1v ** 18
        ) \
        + (
        r18v \
        + (D(-1) / D(2)) * r1v ** 2 * r16v \
        + (D(-1)) * r1v * r2v * r15v \
        + (D(-1)) * r1v * r3v * r14v \
        + (D(-1)) * r1v * r4v * r13v \
        + (D(-1)) * r1v * r5v * r12v \
        + (D(-1)) * r1v * r6v * r11v \
        + (D(-1)) * r1v * r7v * r10v \
        + (D(-1)) * r1v * r8v * r9v \
        + (D(-1) / D(2)) * r2v ** 2 * r14v \
        + (D(-1)) * r2v * r3v * r13v \
        + (D(-1)) * r2v * r4v * r12v \
        + (D(-1)) * r2v * r5v * r11v \
        + (D(-1)) * r2v * r6v * r10v \
        + (D(-1)) * r2v * r7v * r9v \
        + (D(-1) / D(2)) * r2v * r8v ** 2 \
        + (D(-1) / D(2)) * r3v ** 2 * r12v \
        + (D(-1)) * r3v * r4v * r11v \
        + (D(-1)) * r3v * r5v * r10v \
        + (D(-1)) * r3v * r6v * r9v \
        + (D(-1)) * r3v * r7v * r8v \
        + (D(-1) / D(2)) * r4v ** 2 * r10v \
        + (D(-1)) * r4v * r5v * r9v \
        + (D(-1)) * r4v * r6v * r8v \
        + (D(-1) / D(2)) * r4v * r7v ** 2 \
        + (D(-1) / D(2)) * r5v ** 2 * r8v \
        + (D(-1)) * r5v * r6v * r7v \
        + (D(-1) / D(6)) * r6v ** 3 \
        + (D(1) / D(24)) * r1v ** 4 * r14v \
        + (D(1) / D(6)) * r1v ** 3 * r2v * r13v \
        + (D(1) / D(6)) * r1v ** 3 * r3v * r12v \
        + (D(1) / D(6)) * r1v ** 3 * r4v * r11v \
        + (D(1) / D(6)) * r1v ** 3 * r5v * r10v \
        + (D(1) / D(6)) * r1v ** 3 * r6v * r9v \
        + (D(1) / D(6)) * r1v ** 3 * r7v * r8v \
        + (D(1) / D(4)) * r1v ** 2 * r2v ** 2 * r12v \
        + (D(1) / D(2)) * r1v ** 2 * r2v * r3v * r11v \
        + (D(1) / D(2)) * r1v ** 2 * r2v * r4v * r10v \
        + (D(1) / D(2)) * r1v ** 2 * r2v * r5v * r9v \
        + (D(1) / D(2)) * r1v ** 2 * r2v * r6v * r8v \
        + (D(1) / D(4)) * r1v ** 2 * r2v * r7v ** 2 \
        + (D(1) / D(4)) * r1v ** 2 * r3v ** 2 * r10v \
        + (D(1) / D(2)) * r1v ** 2 * r3v * r4v * r9v \
        + (D(1) / D(2)) * r1v ** 2 * r3v * r5v * r8v \
        + (D(1) / D(2)) * r1v ** 2 * r3v * r6v * r7v \
        + (D(1) / D(4)) * r1v ** 2 * r4v ** 2 * r8v \
        + (D(1) / D(2)) * r1v ** 2 * r4v * r5v * r7v \
        + (D(1) / D(4)) * r1v ** 2 * r4v * r6v ** 2 \
        + (D(1) / D(4)) * r1v ** 2 * r5v ** 2 * r6v \
        + (D(1) / D(6)) * r1v * r2v ** 3 * r11v \
        + (D(1) / D(2)) * r1v * r2v ** 2 * r3v * r10v \
        + (D(1) / D(2)) * r1v * r2v ** 2 * r4v * r9v \
        + (D(1) / D(2)) * r1v * r2v ** 2 * r5v * r8v \
        + (D(1) / D(2)) * r1v * r2v ** 2 * r6v * r7v \
        + (D(1) / D(2)) * r1v * r2v * r3v ** 2 * r9v \
        + (D(1)) * r1v * r2v * r3v * r4v * r8v \
        + (D(1)) * r1v * r2v * r3v * r5v * r7v \
        + (D(1) / D(2)) * r1v * r2v * r3v * r6v ** 2 \
        + (D(1) / D(2)) * r1v * r2v * r4v ** 2 * r7v \
        + (D(1)) * r1v * r2v * r4v * r5v * r6v \
        + (D(1) / D(6)) * r1v * r2v * r5v ** 3 \
        + (D(1) / D(6)) * r1v * r3v ** 3 * r8v \
        + (D(1) / D(2)) * r1v * r3v ** 2 * r4v * r7v \
        + (D(1) / D(2)) * r1v * r3v ** 2 * r5v * r6v \
        + (D(1) / D(2)) * r1v * r3v * r4v ** 2 * r6v \
        + (D(1) / D(2)) * r1v * r3v * r4v * r5v ** 2 \
        + (D(1) / D(6)) * r1v * r4v ** 3 * r5v \
        + (D(1) / D(24)) * r2v ** 4 * r10v \
        + (D(1) / D(6)) * r2v ** 3 * r3v * r9v \
        + (D(1) / D(6)) * r2v ** 3 * r4v * r8v \
        + (D(1) / D(6)) * r2v ** 3 * r5v * r7v \
        + (D(1) / D(12)) * r2v ** 3 * r6v ** 2 \
        + (D(1) / D(4)) * r2v ** 2 * r3v ** 2 * r8v \
        + (D(1) / D(2)) * r2v ** 2 * r3v * r4v * r7v \
        + (D(1) / D(2)) * r2v ** 2 * r3v * r5v * r6v \
        + (D(1) / D(4)) * r2v ** 2 * r4v ** 2 * r6v \
        + (D(1) / D(4)) * r2v ** 2 * r4v * r5v ** 2 \
        + (D(1) / D(6)) * r2v * r3v ** 3 * r7v \
        + (D(1) / D(2)) * r2v * r3v ** 2 * r4v * r6v \
        + (D(1) / D(4)) * r2v * r3v ** 2 * r5v ** 2 \
        + (D(1) / D(2)) * r2v * r3v * r4v ** 2 * r5v \
        + (D(1) / D(24)) * r2v * r4v ** 4 \
        + (D(1) / D(24)) * r3v ** 4 * r6v \
        + (D(1) / D(6)) * r3v ** 3 * r4v * r5v \
        + (D(1) / D(12)) * r3v ** 2 * r4v ** 3 \
        + (D(-1) / D(720)) * r1v ** 6 * r12v \
        + (D(-1) / D(120)) * r1v ** 5 * r2v * r11v \
        + (D(-1) / D(120)) * r1v ** 5 * r3v * r10v \
        + (D(-1) / D(120)) * r1v ** 5 * r4v * r9v \
        + (D(-1) / D(120)) * r1v ** 5 * r5v * r8v \
        + (D(-1) / D(120)) * r1v ** 5 * r6v * r7v \
        + (D(-1) / D(48)) * r1v ** 4 * r2v ** 2 * r10v \
        + (D(-1) / D(24)) * r1v ** 4 * r2v * r3v * r9v \
        + (D(-1) / D(24)) * r1v ** 4 * r2v * r4v * r8v \
        + (D(-1) / D(24)) * r1v ** 4 * r2v * r5v * r7v \
        + (D(-1) / D(48)) * r1v ** 4 * r2v * r6v ** 2 \
        + (D(-1) / D(48)) * r1v ** 4 * r3v ** 2 * r8v \
        + (D(-1) / D(24)) * r1v ** 4 * r3v * r4v * r7v \
        + (D(-1) / D(24)) * r1v ** 4 * r3v * r5v * r6v \
        + (D(-1) / D(48)) * r1v ** 4 * r4v ** 2 * r6v \
        + (D(-1) / D(48)) * r1v ** 4 * r4v * r5v ** 2 \
        + (D(-1) / D(36)) * r1v ** 3 * r2v ** 3 * r9v \
        + (D(-1) / D(12)) * r1v ** 3 * r2v ** 2 * r3v * r8v \
        + (D(-1) / D(12)) * r1v ** 3 * r2v ** 2 * r4v * r7v \
        + (D(-1) / D(12)) * r1v ** 3 * r2v ** 2 * r5v * r6v \
        + (D(-1) / D(12)) * r1v ** 3 * r2v * r3v ** 2 * r7v \
        + (D(-1) / D(6)) * r1v ** 3 * r2v * r3v * r4v * r6v \
        + (D(-1) / D(12)) * r1v ** 3 * r2v * r3v * r5v ** 2 \
        + (D(-1) / D(12)) * r1v ** 3 * r2v * r4v ** 2 * r5v \
        + (D(-1) / D(36)) * r1v ** 3 * r3v ** 3 * r6v \
        + (D(-1) / D(12)) * r1v ** 3 * r3v ** 2 * r4v * r5v \
        + (D(-1) / D(36)) * r1v ** 3 * r3v * r4v ** 3 \
        + (D(-1) / D(48)) * r1v ** 2 * r2v ** 4 * r8v \
        + (D(-1) / D(12)) * r1v ** 2 * r2v ** 3 * r3v * r7v \
        + (D(-1) / D(12)) * r1v ** 2 * r2v ** 3 * r4v * r6v \
        + (D(-1) / D(24)) * r1v ** 2 * r2v ** 3 * r5v ** 2 \
        + (D(-1) / D(8)) * r1v ** 2 * r2v ** 2 * r3v ** 2 * r6v \
        + (D(-1) / D(4)) * r1v ** 2 * r2v ** 2 * r3v * r4v * r5v \
        + (D(-1) / D(24)) * r1v ** 2 * r2v ** 2 * r4v ** 3 \
        + (D(-1) / D(12)) * r1v ** 2 * r2v * r3v ** 3 * r5v \
        + (D(-1) / D(8)) * r1v ** 2 * r2v * r3v ** 2 * r4v ** 2 \
        + (D(-1) / D(48)) * r1v ** 2 * r3v ** 4 * r4v \
        + (D(-1) / D(120)) * r1v * r2v ** 5 * r7v \
        + (D(-1) / D(24)) * r1v * r2v ** 4 * r3v * r6v \
        + (D(-1) / D(24)) * r1v * r2v ** 4 * r4v * r5v \
        + (D(-1) / D(12)) * r1v * r2v ** 3 * r3v ** 2 * r5v \
        + (D(-1) / D(12)) * r1v * r2v ** 3 * r3v * r4v ** 2 \
        + (D(-1) / D(12)) * r1v * r2v ** 2 * r3v ** 3 * r4v \
        + (D(-1) / D(120)) * r1v * r2v * r3v ** 5 \
        + (D(-1) / D(720)) * r2v ** 6 * r6v \
        + (D(-1) / D(120)) * r2v ** 5 * r3v * r5v \
        + (D(-1) / D(240)) * r2v ** 5 * r4v ** 2 \
        + (D(-1) / D(48)) * r2v ** 4 * r3v ** 2 * r4v \
        + (D(-1) / D(144)) * r2v ** 3 * r3v ** 4 \
        + (D(1) / D(40320)) * r1v ** 8 * r10v \
        + (D(1) / D(5040)) * r1v ** 7 * r2v * r9v \
        + (D(1) / D(5040)) * r1v ** 7 * r3v * r8v \
        + (D(1) / D(5040)) * r1v ** 7 * r4v * r7v \
        + (D(1) / D(5040)) * r1v ** 7 * r5v * r6v \
        + (D(1) / D(1440)) * r1v ** 6 * r2v ** 2 * r8v \
        + (D(1) / D(720)) * r1v ** 6 * r2v * r3v * r7v \
        + (D(1) / D(720)) * r1v ** 6 * r2v * r4v * r6v \
        + (D(1) / D(1440)) * r1v ** 6 * r2v * r5v ** 2 \
        + (D(1) / D(1440)) * r1v ** 6 * r3v ** 2 * r6v \
        + (D(1) / D(720)) * r1v ** 6 * r3v * r4v * r5v \
        + (D(1) / D(4320)) * r1v ** 6 * r4v ** 3 \
        + (D(1) / D(720)) * r1v ** 5 * r2v ** 3 * r7v \
        + (D(1) / D(240)) * r1v ** 5 * r2v ** 2 * r3v * r6v \
        + (D(1) / D(240)) * r1v ** 5 * r2v ** 2 * r4v * r5v \
        + (D(1) / D(240)) * r1v ** 5 * r2v * r3v ** 2 * r5v \
        + (D(1) / D(240)) * r1v ** 5 * r2v * r3v * r4v ** 2 \
        + (D(1) / D(720)) * r1v ** 5 * r3v ** 3 * r4v \
        + (D(1) / D(576)) * r1v ** 4 * r2v ** 4 * r6v \
        + (D(1) / D(144)) * r1v ** 4 * r2v ** 3 * r3v * r5v \
        + (D(1) / D(288)) * r1v ** 4 * r2v ** 3 * r4v ** 2 \
        + (D(1) / D(96)) * r1v ** 4 * r2v ** 2 * r3v ** 2 * r4v \
        + (D(1) / D(576)) * r1v ** 4 * r2v * r3v ** 4 \
        + (D(1) / D(720)) * r1v ** 3 * r2v ** 5 * r5v \
        + (D(1) / D(144)) * r1v ** 3 * r2v ** 4 * r3v * r4v \
        + (D(1) / D(216)) * r1v ** 3 * r2v ** 3 * r3v ** 3 \
        + (D(1) / D(1440)) * r1v ** 2 * r2v ** 6 * r4v \
        + (D(1) / D(480)) * r1v ** 2 * r2v ** 5 * r3v ** 2 \
        + (D(1) / D(5040)) * r1v * r2v ** 7 * r3v \
        + (D(1) / D(362880)) * r2v ** 9 \
        + (D(-1) / D(3628800)) * r1v ** 10 * r8v \
        + (D(-1) / D(362880)) * r1v ** 9 * r2v * r7v \
        + (D(-1) / D(362880)) * r1v ** 9 * r3v * r6v \
        + (D(-1) / D(362880)) * r1v ** 9 * r4v * r5v \
        + (D(-1) / D(80640)) * r1v ** 8 * r2v ** 2 * r6v \
        + (D(-1) / D(40320)) * r1v ** 8 * r2v * r3v * r5v \
        + (D(-1) / D(80640)) * r1v ** 8 * r2v * r4v ** 2 \
        + (D(-1) / D(80640)) * r1v ** 8 * r3v ** 2 * r4v \
        + (D(-1) / D(30240)) * r1v ** 7 * r2v ** 3 * r5v \
        + (D(-1) / D(10080)) * r1v ** 7 * r2v ** 2 * r3v * r4v \
        + (D(-1) / D(30240)) * r1v ** 7 * r2v * r3v ** 3 \
        + (D(-1) / D(17280)) * r1v ** 6 * r2v ** 4 * r4v \
        + (D(-1) / D(8640)) * r1v ** 6 * r2v ** 3 * r3v ** 2 \
        + (D(-1) / D(14400)) * r1v ** 5 * r2v ** 5 * r3v \
        + (D(-1) / D(120960)) * r1v ** 4 * r2v ** 7 \
        + (D(1) / D(479001600)) * r1v ** 12 * r6v \
        + (D(1) / D(39916800)) * r1v ** 11 * r2v * r5v \
        + (D(1) / D(39916800)) * r1v ** 11 * r3v * r4v \
        + (D(1) / D(7257600)) * r1v ** 10 * r2v ** 2 * r4v \
        + (D(1) / D(7257600)) * r1v ** 10 * r2v * r3v ** 2 \
        + (D(1) / D(2177280)) * r1v ** 9 * r2v ** 3 * r3v \
        + (D(1) / D(4838400)) * r1v ** 8 * r2v ** 5 \
        + (D(-1) / D(87178291200)) * r1v ** 14 * r4v \
        + (D(-1) / D(6227020800)) * r1v ** 13 * r2v * r3v \
        + (D(-1) / D(2874009600)) * r1v ** 12 * r2v ** 3 \
        + (D(1) / D(20922789888000)) * r1v ** 16 * r2v
        )
        ) \
        + 2 * (sinA * Y18 + X1 * Y17 + X2 * Y16 + X3 * Y15 + X4 * Y14
               + X5 * Y13 + X6 * Y12 + X7 * Y11 + X8 * Y10 + X9 * Y9
               + X10 * Y8 + X11 * Y7 + X12 * Y6 + X13 * Y5 + X14 * Y4
               + X15 * Y3 + X16 * Y2 + X17 * Y1 + X18 * sinB)
    p19v = TAU * (b ** 19 + 2 * b ** 18)
    q19v = TAU * (b ** 19 + b ** 18 * half)
    r19v = 2 * TAU * b ** 18
    X19 = sinA * (
        (D(-1)) * p1v * p18v \
        + (D(-1)) * p2v * p17v \
        + (D(-1)) * p3v * p16v \
        + (D(-1)) * p4v * p15v \
        + (D(-1)) * p5v * p14v \
        + (D(-1)) * p6v * p13v \
        + (D(-1)) * p7v * p12v \
        + (D(-1)) * p8v * p11v \
        + (D(-1)) * p9v * p10v \
        + (D(1) / D(6)) * p1v ** 3 * p16v \
        + (D(1) / D(2)) * p1v ** 2 * p2v * p15v \
        + (D(1) / D(2)) * p1v ** 2 * p3v * p14v \
        + (D(1) / D(2)) * p1v ** 2 * p4v * p13v \
        + (D(1) / D(2)) * p1v ** 2 * p5v * p12v \
        + (D(1) / D(2)) * p1v ** 2 * p6v * p11v \
        + (D(1) / D(2)) * p1v ** 2 * p7v * p10v \
        + (D(1) / D(2)) * p1v ** 2 * p8v * p9v \
        + (D(1) / D(2)) * p1v * p2v ** 2 * p14v \
        + (D(1)) * p1v * p2v * p3v * p13v \
        + (D(1)) * p1v * p2v * p4v * p12v \
        + (D(1)) * p1v * p2v * p5v * p11v \
        + (D(1)) * p1v * p2v * p6v * p10v \
        + (D(1)) * p1v * p2v * p7v * p9v \
        + (D(1) / D(2)) * p1v * p2v * p8v ** 2 \
        + (D(1) / D(2)) * p1v * p3v ** 2 * p12v \
        + (D(1)) * p1v * p3v * p4v * p11v \
        + (D(1)) * p1v * p3v * p5v * p10v \
        + (D(1)) * p1v * p3v * p6v * p9v \
        + (D(1)) * p1v * p3v * p7v * p8v \
        + (D(1) / D(2)) * p1v * p4v ** 2 * p10v \
        + (D(1)) * p1v * p4v * p5v * p9v \
        + (D(1)) * p1v * p4v * p6v * p8v \
        + (D(1) / D(2)) * p1v * p4v * p7v ** 2 \
        + (D(1) / D(2)) * p1v * p5v ** 2 * p8v \
        + (D(1)) * p1v * p5v * p6v * p7v \
        + (D(1) / D(6)) * p1v * p6v ** 3 \
        + (D(1) / D(6)) * p2v ** 3 * p13v \
        + (D(1) / D(2)) * p2v ** 2 * p3v * p12v \
        + (D(1) / D(2)) * p2v ** 2 * p4v * p11v \
        + (D(1) / D(2)) * p2v ** 2 * p5v * p10v \
        + (D(1) / D(2)) * p2v ** 2 * p6v * p9v \
        + (D(1) / D(2)) * p2v ** 2 * p7v * p8v \
        + (D(1) / D(2)) * p2v * p3v ** 2 * p11v \
        + (D(1)) * p2v * p3v * p4v * p10v \
        + (D(1)) * p2v * p3v * p5v * p9v \
        + (D(1)) * p2v * p3v * p6v * p8v \
        + (D(1) / D(2)) * p2v * p3v * p7v ** 2 \
        + (D(1) / D(2)) * p2v * p4v ** 2 * p9v \
        + (D(1)) * p2v * p4v * p5v * p8v \
        + (D(1)) * p2v * p4v * p6v * p7v \
        + (D(1) / D(2)) * p2v * p5v ** 2 * p7v \
        + (D(1) / D(2)) * p2v * p5v * p6v ** 2 \
        + (D(1) / D(6)) * p3v ** 3 * p10v \
        + (D(1) / D(2)) * p3v ** 2 * p4v * p9v \
        + (D(1) / D(2)) * p3v ** 2 * p5v * p8v \
        + (D(1) / D(2)) * p3v ** 2 * p6v * p7v \
        + (D(1) / D(2)) * p3v * p4v ** 2 * p8v \
        + (D(1)) * p3v * p4v * p5v * p7v \
        + (D(1) / D(2)) * p3v * p4v * p6v ** 2 \
        + (D(1) / D(2)) * p3v * p5v ** 2 * p6v \
        + (D(1) / D(6)) * p4v ** 3 * p7v \
        + (D(1) / D(2)) * p4v ** 2 * p5v * p6v \
        + (D(1) / D(6)) * p4v * p5v ** 3 \
        + (D(-1) / D(120)) * p1v ** 5 * p14v \
        + (D(-1) / D(24)) * p1v ** 4 * p2v * p13v \
        + (D(-1) / D(24)) * p1v ** 4 * p3v * p12v \
        + (D(-1) / D(24)) * p1v ** 4 * p4v * p11v \
        + (D(-1) / D(24)) * p1v ** 4 * p5v * p10v \
        + (D(-1) / D(24)) * p1v ** 4 * p6v * p9v \
        + (D(-1) / D(24)) * p1v ** 4 * p7v * p8v \
        + (D(-1) / D(12)) * p1v ** 3 * p2v ** 2 * p12v \
        + (D(-1) / D(6)) * p1v ** 3 * p2v * p3v * p11v \
        + (D(-1) / D(6)) * p1v ** 3 * p2v * p4v * p10v \
        + (D(-1) / D(6)) * p1v ** 3 * p2v * p5v * p9v \
        + (D(-1) / D(6)) * p1v ** 3 * p2v * p6v * p8v \
        + (D(-1) / D(12)) * p1v ** 3 * p2v * p7v ** 2 \
        + (D(-1) / D(12)) * p1v ** 3 * p3v ** 2 * p10v \
        + (D(-1) / D(6)) * p1v ** 3 * p3v * p4v * p9v \
        + (D(-1) / D(6)) * p1v ** 3 * p3v * p5v * p8v \
        + (D(-1) / D(6)) * p1v ** 3 * p3v * p6v * p7v \
        + (D(-1) / D(12)) * p1v ** 3 * p4v ** 2 * p8v \
        + (D(-1) / D(6)) * p1v ** 3 * p4v * p5v * p7v \
        + (D(-1) / D(12)) * p1v ** 3 * p4v * p6v ** 2 \
        + (D(-1) / D(12)) * p1v ** 3 * p5v ** 2 * p6v \
        + (D(-1) / D(12)) * p1v ** 2 * p2v ** 3 * p11v \
        + (D(-1) / D(4)) * p1v ** 2 * p2v ** 2 * p3v * p10v \
        + (D(-1) / D(4)) * p1v ** 2 * p2v ** 2 * p4v * p9v \
        + (D(-1) / D(4)) * p1v ** 2 * p2v ** 2 * p5v * p8v \
        + (D(-1) / D(4)) * p1v ** 2 * p2v ** 2 * p6v * p7v \
        + (D(-1) / D(4)) * p1v ** 2 * p2v * p3v ** 2 * p9v \
        + (D(-1) / D(2)) * p1v ** 2 * p2v * p3v * p4v * p8v \
        + (D(-1) / D(2)) * p1v ** 2 * p2v * p3v * p5v * p7v \
        + (D(-1) / D(4)) * p1v ** 2 * p2v * p3v * p6v ** 2 \
        + (D(-1) / D(4)) * p1v ** 2 * p2v * p4v ** 2 * p7v \
        + (D(-1) / D(2)) * p1v ** 2 * p2v * p4v * p5v * p6v \
        + (D(-1) / D(12)) * p1v ** 2 * p2v * p5v ** 3 \
        + (D(-1) / D(12)) * p1v ** 2 * p3v ** 3 * p8v \
        + (D(-1) / D(4)) * p1v ** 2 * p3v ** 2 * p4v * p7v \
        + (D(-1) / D(4)) * p1v ** 2 * p3v ** 2 * p5v * p6v \
        + (D(-1) / D(4)) * p1v ** 2 * p3v * p4v ** 2 * p6v \
        + (D(-1) / D(4)) * p1v ** 2 * p3v * p4v * p5v ** 2 \
        + (D(-1) / D(12)) * p1v ** 2 * p4v ** 3 * p5v \
        + (D(-1) / D(24)) * p1v * p2v ** 4 * p10v \
        + (D(-1) / D(6)) * p1v * p2v ** 3 * p3v * p9v \
        + (D(-1) / D(6)) * p1v * p2v ** 3 * p4v * p8v \
        + (D(-1) / D(6)) * p1v * p2v ** 3 * p5v * p7v \
        + (D(-1) / D(12)) * p1v * p2v ** 3 * p6v ** 2 \
        + (D(-1) / D(4)) * p1v * p2v ** 2 * p3v ** 2 * p8v \
        + (D(-1) / D(2)) * p1v * p2v ** 2 * p3v * p4v * p7v \
        + (D(-1) / D(2)) * p1v * p2v ** 2 * p3v * p5v * p6v \
        + (D(-1) / D(4)) * p1v * p2v ** 2 * p4v ** 2 * p6v \
        + (D(-1) / D(4)) * p1v * p2v ** 2 * p4v * p5v ** 2 \
        + (D(-1) / D(6)) * p1v * p2v * p3v ** 3 * p7v \
        + (D(-1) / D(2)) * p1v * p2v * p3v ** 2 * p4v * p6v \
        + (D(-1) / D(4)) * p1v * p2v * p3v ** 2 * p5v ** 2 \
        + (D(-1) / D(2)) * p1v * p2v * p3v * p4v ** 2 * p5v \
        + (D(-1) / D(24)) * p1v * p2v * p4v ** 4 \
        + (D(-1) / D(24)) * p1v * p3v ** 4 * p6v \
        + (D(-1) / D(6)) * p1v * p3v ** 3 * p4v * p5v \
        + (D(-1) / D(12)) * p1v * p3v ** 2 * p4v ** 3 \
        + (D(-1) / D(120)) * p2v ** 5 * p9v \
        + (D(-1) / D(24)) * p2v ** 4 * p3v * p8v \
        + (D(-1) / D(24)) * p2v ** 4 * p4v * p7v \
        + (D(-1) / D(24)) * p2v ** 4 * p5v * p6v \
        + (D(-1) / D(12)) * p2v ** 3 * p3v ** 2 * p7v \
        + (D(-1) / D(6)) * p2v ** 3 * p3v * p4v * p6v \
        + (D(-1) / D(12)) * p2v ** 3 * p3v * p5v ** 2 \
        + (D(-1) / D(12)) * p2v ** 3 * p4v ** 2 * p5v \
        + (D(-1) / D(12)) * p2v ** 2 * p3v ** 3 * p6v \
        + (D(-1) / D(4)) * p2v ** 2 * p3v ** 2 * p4v * p5v \
        + (D(-1) / D(12)) * p2v ** 2 * p3v * p4v ** 3 \
        + (D(-1) / D(24)) * p2v * p3v ** 4 * p5v \
        + (D(-1) / D(12)) * p2v * p3v ** 3 * p4v ** 2 \
        + (D(-1) / D(120)) * p3v ** 5 * p4v \
        + (D(1) / D(5040)) * p1v ** 7 * p12v \
        + (D(1) / D(720)) * p1v ** 6 * p2v * p11v \
        + (D(1) / D(720)) * p1v ** 6 * p3v * p10v \
        + (D(1) / D(720)) * p1v ** 6 * p4v * p9v \
        + (D(1) / D(720)) * p1v ** 6 * p5v * p8v \
        + (D(1) / D(720)) * p1v ** 6 * p6v * p7v \
        + (D(1) / D(240)) * p1v ** 5 * p2v ** 2 * p10v \
        + (D(1) / D(120)) * p1v ** 5 * p2v * p3v * p9v \
        + (D(1) / D(120)) * p1v ** 5 * p2v * p4v * p8v \
        + (D(1) / D(120)) * p1v ** 5 * p2v * p5v * p7v \
        + (D(1) / D(240)) * p1v ** 5 * p2v * p6v ** 2 \
        + (D(1) / D(240)) * p1v ** 5 * p3v ** 2 * p8v \
        + (D(1) / D(120)) * p1v ** 5 * p3v * p4v * p7v \
        + (D(1) / D(120)) * p1v ** 5 * p3v * p5v * p6v \
        + (D(1) / D(240)) * p1v ** 5 * p4v ** 2 * p6v \
        + (D(1) / D(240)) * p1v ** 5 * p4v * p5v ** 2 \
        + (D(1) / D(144)) * p1v ** 4 * p2v ** 3 * p9v \
        + (D(1) / D(48)) * p1v ** 4 * p2v ** 2 * p3v * p8v \
        + (D(1) / D(48)) * p1v ** 4 * p2v ** 2 * p4v * p7v \
        + (D(1) / D(48)) * p1v ** 4 * p2v ** 2 * p5v * p6v \
        + (D(1) / D(48)) * p1v ** 4 * p2v * p3v ** 2 * p7v \
        + (D(1) / D(24)) * p1v ** 4 * p2v * p3v * p4v * p6v \
        + (D(1) / D(48)) * p1v ** 4 * p2v * p3v * p5v ** 2 \
        + (D(1) / D(48)) * p1v ** 4 * p2v * p4v ** 2 * p5v \
        + (D(1) / D(144)) * p1v ** 4 * p3v ** 3 * p6v \
        + (D(1) / D(48)) * p1v ** 4 * p3v ** 2 * p4v * p5v \
        + (D(1) / D(144)) * p1v ** 4 * p3v * p4v ** 3 \
        + (D(1) / D(144)) * p1v ** 3 * p2v ** 4 * p8v \
        + (D(1) / D(36)) * p1v ** 3 * p2v ** 3 * p3v * p7v \
        + (D(1) / D(36)) * p1v ** 3 * p2v ** 3 * p4v * p6v \
        + (D(1) / D(72)) * p1v ** 3 * p2v ** 3 * p5v ** 2 \
        + (D(1) / D(24)) * p1v ** 3 * p2v ** 2 * p3v ** 2 * p6v \
        + (D(1) / D(12)) * p1v ** 3 * p2v ** 2 * p3v * p4v * p5v \
        + (D(1) / D(72)) * p1v ** 3 * p2v ** 2 * p4v ** 3 \
        + (D(1) / D(36)) * p1v ** 3 * p2v * p3v ** 3 * p5v \
        + (D(1) / D(24)) * p1v ** 3 * p2v * p3v ** 2 * p4v ** 2 \
        + (D(1) / D(144)) * p1v ** 3 * p3v ** 4 * p4v \
        + (D(1) / D(240)) * p1v ** 2 * p2v ** 5 * p7v \
        + (D(1) / D(48)) * p1v ** 2 * p2v ** 4 * p3v * p6v \
        + (D(1) / D(48)) * p1v ** 2 * p2v ** 4 * p4v * p5v \
        + (D(1) / D(24)) * p1v ** 2 * p2v ** 3 * p3v ** 2 * p5v \
        + (D(1) / D(24)) * p1v ** 2 * p2v ** 3 * p3v * p4v ** 2 \
        + (D(1) / D(24)) * p1v ** 2 * p2v ** 2 * p3v ** 3 * p4v \
        + (D(1) / D(240)) * p1v ** 2 * p2v * p3v ** 5 \
        + (D(1) / D(720)) * p1v * p2v ** 6 * p6v \
        + (D(1) / D(120)) * p1v * p2v ** 5 * p3v * p5v \
        + (D(1) / D(240)) * p1v * p2v ** 5 * p4v ** 2 \
        + (D(1) / D(48)) * p1v * p2v ** 4 * p3v ** 2 * p4v \
        + (D(1) / D(144)) * p1v * p2v ** 3 * p3v ** 4 \
        + (D(1) / D(5040)) * p2v ** 7 * p5v \
        + (D(1) / D(720)) * p2v ** 6 * p3v * p4v \
        + (D(1) / D(720)) * p2v ** 5 * p3v ** 3 \
        + (D(-1) / D(362880)) * p1v ** 9 * p10v \
        + (D(-1) / D(40320)) * p1v ** 8 * p2v * p9v \
        + (D(-1) / D(40320)) * p1v ** 8 * p3v * p8v \
        + (D(-1) / D(40320)) * p1v ** 8 * p4v * p7v \
        + (D(-1) / D(40320)) * p1v ** 8 * p5v * p6v \
        + (D(-1) / D(10080)) * p1v ** 7 * p2v ** 2 * p8v \
        + (D(-1) / D(5040)) * p1v ** 7 * p2v * p3v * p7v \
        + (D(-1) / D(5040)) * p1v ** 7 * p2v * p4v * p6v \
        + (D(-1) / D(10080)) * p1v ** 7 * p2v * p5v ** 2 \
        + (D(-1) / D(10080)) * p1v ** 7 * p3v ** 2 * p6v \
        + (D(-1) / D(5040)) * p1v ** 7 * p3v * p4v * p5v \
        + (D(-1) / D(30240)) * p1v ** 7 * p4v ** 3 \
        + (D(-1) / D(4320)) * p1v ** 6 * p2v ** 3 * p7v \
        + (D(-1) / D(1440)) * p1v ** 6 * p2v ** 2 * p3v * p6v \
        + (D(-1) / D(1440)) * p1v ** 6 * p2v ** 2 * p4v * p5v \
        + (D(-1) / D(1440)) * p1v ** 6 * p2v * p3v ** 2 * p5v \
        + (D(-1) / D(1440)) * p1v ** 6 * p2v * p3v * p4v ** 2 \
        + (D(-1) / D(4320)) * p1v ** 6 * p3v ** 3 * p4v \
        + (D(-1) / D(2880)) * p1v ** 5 * p2v ** 4 * p6v \
        + (D(-1) / D(720)) * p1v ** 5 * p2v ** 3 * p3v * p5v \
        + (D(-1) / D(1440)) * p1v ** 5 * p2v ** 3 * p4v ** 2 \
        + (D(-1) / D(480)) * p1v ** 5 * p2v ** 2 * p3v ** 2 * p4v \
        + (D(-1) / D(2880)) * p1v ** 5 * p2v * p3v ** 4 \
        + (D(-1) / D(2880)) * p1v ** 4 * p2v ** 5 * p5v \
        + (D(-1) / D(576)) * p1v ** 4 * p2v ** 4 * p3v * p4v \
        + (D(-1) / D(864)) * p1v ** 4 * p2v ** 3 * p3v ** 3 \
        + (D(-1) / D(4320)) * p1v ** 3 * p2v ** 6 * p4v \
        + (D(-1) / D(1440)) * p1v ** 3 * p2v ** 5 * p3v ** 2 \
        + (D(-1) / D(10080)) * p1v ** 2 * p2v ** 7 * p3v \
        + (D(-1) / D(362880)) * p1v * p2v ** 9 \
        + (D(1) / D(39916800)) * p1v ** 11 * p8v \
        + (D(1) / D(3628800)) * p1v ** 10 * p2v * p7v \
        + (D(1) / D(3628800)) * p1v ** 10 * p3v * p6v \
        + (D(1) / D(3628800)) * p1v ** 10 * p4v * p5v \
        + (D(1) / D(725760)) * p1v ** 9 * p2v ** 2 * p6v \
        + (D(1) / D(362880)) * p1v ** 9 * p2v * p3v * p5v \
        + (D(1) / D(725760)) * p1v ** 9 * p2v * p4v ** 2 \
        + (D(1) / D(725760)) * p1v ** 9 * p3v ** 2 * p4v \
        + (D(1) / D(241920)) * p1v ** 8 * p2v ** 3 * p5v \
        + (D(1) / D(80640)) * p1v ** 8 * p2v ** 2 * p3v * p4v \
        + (D(1) / D(241920)) * p1v ** 8 * p2v * p3v ** 3 \
        + (D(1) / D(120960)) * p1v ** 7 * p2v ** 4 * p4v \
        + (D(1) / D(60480)) * p1v ** 7 * p2v ** 3 * p3v ** 2 \
        + (D(1) / D(86400)) * p1v ** 6 * p2v ** 5 * p3v \
        + (D(1) / D(604800)) * p1v ** 5 * p2v ** 7 \
        + (D(-1) / D(6227020800)) * p1v ** 13 * p6v \
        + (D(-1) / D(479001600)) * p1v ** 12 * p2v * p5v \
        + (D(-1) / D(479001600)) * p1v ** 12 * p3v * p4v \
        + (D(-1) / D(79833600)) * p1v ** 11 * p2v ** 2 * p4v \
        + (D(-1) / D(79833600)) * p1v ** 11 * p2v * p3v ** 2 \
        + (D(-1) / D(21772800)) * p1v ** 10 * p2v ** 3 * p3v \
        + (D(-1) / D(43545600)) * p1v ** 9 * p2v ** 5 \
        + (D(1) / D(1307674368000)) * p1v ** 15 * p4v \
        + (D(1) / D(87178291200)) * p1v ** 14 * p2v * p3v \
        + (D(1) / D(37362124800)) * p1v ** 13 * p2v ** 3 \
        + (D(-1) / D(355687428096000)) * p1v ** 17 * p2v
        ) \
        + cosA * (
        p19v \
        + (D(-1) / D(2)) * p1v ** 2 * p17v \
        + (D(-1)) * p1v * p2v * p16v \
        + (D(-1)) * p1v * p3v * p15v \
        + (D(-1)) * p1v * p4v * p14v \
        + (D(-1)) * p1v * p5v * p13v \
        + (D(-1)) * p1v * p6v * p12v \
        + (D(-1)) * p1v * p7v * p11v \
        + (D(-1)) * p1v * p8v * p10v \
        + (D(-1) / D(2)) * p1v * p9v ** 2 \
        + (D(-1) / D(2)) * p2v ** 2 * p15v \
        + (D(-1)) * p2v * p3v * p14v \
        + (D(-1)) * p2v * p4v * p13v \
        + (D(-1)) * p2v * p5v * p12v \
        + (D(-1)) * p2v * p6v * p11v \
        + (D(-1)) * p2v * p7v * p10v \
        + (D(-1)) * p2v * p8v * p9v \
        + (D(-1) / D(2)) * p3v ** 2 * p13v \
        + (D(-1)) * p3v * p4v * p12v \
        + (D(-1)) * p3v * p5v * p11v \
        + (D(-1)) * p3v * p6v * p10v \
        + (D(-1)) * p3v * p7v * p9v \
        + (D(-1) / D(2)) * p3v * p8v ** 2 \
        + (D(-1) / D(2)) * p4v ** 2 * p11v \
        + (D(-1)) * p4v * p5v * p10v \
        + (D(-1)) * p4v * p6v * p9v \
        + (D(-1)) * p4v * p7v * p8v \
        + (D(-1) / D(2)) * p5v ** 2 * p9v \
        + (D(-1)) * p5v * p6v * p8v \
        + (D(-1) / D(2)) * p5v * p7v ** 2 \
        + (D(-1) / D(2)) * p6v ** 2 * p7v \
        + (D(1) / D(24)) * p1v ** 4 * p15v \
        + (D(1) / D(6)) * p1v ** 3 * p2v * p14v \
        + (D(1) / D(6)) * p1v ** 3 * p3v * p13v \
        + (D(1) / D(6)) * p1v ** 3 * p4v * p12v \
        + (D(1) / D(6)) * p1v ** 3 * p5v * p11v \
        + (D(1) / D(6)) * p1v ** 3 * p6v * p10v \
        + (D(1) / D(6)) * p1v ** 3 * p7v * p9v \
        + (D(1) / D(12)) * p1v ** 3 * p8v ** 2 \
        + (D(1) / D(4)) * p1v ** 2 * p2v ** 2 * p13v \
        + (D(1) / D(2)) * p1v ** 2 * p2v * p3v * p12v \
        + (D(1) / D(2)) * p1v ** 2 * p2v * p4v * p11v \
        + (D(1) / D(2)) * p1v ** 2 * p2v * p5v * p10v \
        + (D(1) / D(2)) * p1v ** 2 * p2v * p6v * p9v \
        + (D(1) / D(2)) * p1v ** 2 * p2v * p7v * p8v \
        + (D(1) / D(4)) * p1v ** 2 * p3v ** 2 * p11v \
        + (D(1) / D(2)) * p1v ** 2 * p3v * p4v * p10v \
        + (D(1) / D(2)) * p1v ** 2 * p3v * p5v * p9v \
        + (D(1) / D(2)) * p1v ** 2 * p3v * p6v * p8v \
        + (D(1) / D(4)) * p1v ** 2 * p3v * p7v ** 2 \
        + (D(1) / D(4)) * p1v ** 2 * p4v ** 2 * p9v \
        + (D(1) / D(2)) * p1v ** 2 * p4v * p5v * p8v \
        + (D(1) / D(2)) * p1v ** 2 * p4v * p6v * p7v \
        + (D(1) / D(4)) * p1v ** 2 * p5v ** 2 * p7v \
        + (D(1) / D(4)) * p1v ** 2 * p5v * p6v ** 2 \
        + (D(1) / D(6)) * p1v * p2v ** 3 * p12v \
        + (D(1) / D(2)) * p1v * p2v ** 2 * p3v * p11v \
        + (D(1) / D(2)) * p1v * p2v ** 2 * p4v * p10v \
        + (D(1) / D(2)) * p1v * p2v ** 2 * p5v * p9v \
        + (D(1) / D(2)) * p1v * p2v ** 2 * p6v * p8v \
        + (D(1) / D(4)) * p1v * p2v ** 2 * p7v ** 2 \
        + (D(1) / D(2)) * p1v * p2v * p3v ** 2 * p10v \
        + (D(1)) * p1v * p2v * p3v * p4v * p9v \
        + (D(1)) * p1v * p2v * p3v * p5v * p8v \
        + (D(1)) * p1v * p2v * p3v * p6v * p7v \
        + (D(1) / D(2)) * p1v * p2v * p4v ** 2 * p8v \
        + (D(1)) * p1v * p2v * p4v * p5v * p7v \
        + (D(1) / D(2)) * p1v * p2v * p4v * p6v ** 2 \
        + (D(1) / D(2)) * p1v * p2v * p5v ** 2 * p6v \
        + (D(1) / D(6)) * p1v * p3v ** 3 * p9v \
        + (D(1) / D(2)) * p1v * p3v ** 2 * p4v * p8v \
        + (D(1) / D(2)) * p1v * p3v ** 2 * p5v * p7v \
        + (D(1) / D(4)) * p1v * p3v ** 2 * p6v ** 2 \
        + (D(1) / D(2)) * p1v * p3v * p4v ** 2 * p7v \
        + (D(1)) * p1v * p3v * p4v * p5v * p6v \
        + (D(1) / D(6)) * p1v * p3v * p5v ** 3 \
        + (D(1) / D(6)) * p1v * p4v ** 3 * p6v \
        + (D(1) / D(4)) * p1v * p4v ** 2 * p5v ** 2 \
        + (D(1) / D(24)) * p2v ** 4 * p11v \
        + (D(1) / D(6)) * p2v ** 3 * p3v * p10v \
        + (D(1) / D(6)) * p2v ** 3 * p4v * p9v \
        + (D(1) / D(6)) * p2v ** 3 * p5v * p8v \
        + (D(1) / D(6)) * p2v ** 3 * p6v * p7v \
        + (D(1) / D(4)) * p2v ** 2 * p3v ** 2 * p9v \
        + (D(1) / D(2)) * p2v ** 2 * p3v * p4v * p8v \
        + (D(1) / D(2)) * p2v ** 2 * p3v * p5v * p7v \
        + (D(1) / D(4)) * p2v ** 2 * p3v * p6v ** 2 \
        + (D(1) / D(4)) * p2v ** 2 * p4v ** 2 * p7v \
        + (D(1) / D(2)) * p2v ** 2 * p4v * p5v * p6v \
        + (D(1) / D(12)) * p2v ** 2 * p5v ** 3 \
        + (D(1) / D(6)) * p2v * p3v ** 3 * p8v \
        + (D(1) / D(2)) * p2v * p3v ** 2 * p4v * p7v \
        + (D(1) / D(2)) * p2v * p3v ** 2 * p5v * p6v \
        + (D(1) / D(2)) * p2v * p3v * p4v ** 2 * p6v \
        + (D(1) / D(2)) * p2v * p3v * p4v * p5v ** 2 \
        + (D(1) / D(6)) * p2v * p4v ** 3 * p5v \
        + (D(1) / D(24)) * p3v ** 4 * p7v \
        + (D(1) / D(6)) * p3v ** 3 * p4v * p6v \
        + (D(1) / D(12)) * p3v ** 3 * p5v ** 2 \
        + (D(1) / D(4)) * p3v ** 2 * p4v ** 2 * p5v \
        + (D(1) / D(24)) * p3v * p4v ** 4 \
        + (D(-1) / D(720)) * p1v ** 6 * p13v \
        + (D(-1) / D(120)) * p1v ** 5 * p2v * p12v \
        + (D(-1) / D(120)) * p1v ** 5 * p3v * p11v \
        + (D(-1) / D(120)) * p1v ** 5 * p4v * p10v \
        + (D(-1) / D(120)) * p1v ** 5 * p5v * p9v \
        + (D(-1) / D(120)) * p1v ** 5 * p6v * p8v \
        + (D(-1) / D(240)) * p1v ** 5 * p7v ** 2 \
        + (D(-1) / D(48)) * p1v ** 4 * p2v ** 2 * p11v \
        + (D(-1) / D(24)) * p1v ** 4 * p2v * p3v * p10v \
        + (D(-1) / D(24)) * p1v ** 4 * p2v * p4v * p9v \
        + (D(-1) / D(24)) * p1v ** 4 * p2v * p5v * p8v \
        + (D(-1) / D(24)) * p1v ** 4 * p2v * p6v * p7v \
        + (D(-1) / D(48)) * p1v ** 4 * p3v ** 2 * p9v \
        + (D(-1) / D(24)) * p1v ** 4 * p3v * p4v * p8v \
        + (D(-1) / D(24)) * p1v ** 4 * p3v * p5v * p7v \
        + (D(-1) / D(48)) * p1v ** 4 * p3v * p6v ** 2 \
        + (D(-1) / D(48)) * p1v ** 4 * p4v ** 2 * p7v \
        + (D(-1) / D(24)) * p1v ** 4 * p4v * p5v * p6v \
        + (D(-1) / D(144)) * p1v ** 4 * p5v ** 3 \
        + (D(-1) / D(36)) * p1v ** 3 * p2v ** 3 * p10v \
        + (D(-1) / D(12)) * p1v ** 3 * p2v ** 2 * p3v * p9v \
        + (D(-1) / D(12)) * p1v ** 3 * p2v ** 2 * p4v * p8v \
        + (D(-1) / D(12)) * p1v ** 3 * p2v ** 2 * p5v * p7v \
        + (D(-1) / D(24)) * p1v ** 3 * p2v ** 2 * p6v ** 2 \
        + (D(-1) / D(12)) * p1v ** 3 * p2v * p3v ** 2 * p8v \
        + (D(-1) / D(6)) * p1v ** 3 * p2v * p3v * p4v * p7v \
        + (D(-1) / D(6)) * p1v ** 3 * p2v * p3v * p5v * p6v \
        + (D(-1) / D(12)) * p1v ** 3 * p2v * p4v ** 2 * p6v \
        + (D(-1) / D(12)) * p1v ** 3 * p2v * p4v * p5v ** 2 \
        + (D(-1) / D(36)) * p1v ** 3 * p3v ** 3 * p7v \
        + (D(-1) / D(12)) * p1v ** 3 * p3v ** 2 * p4v * p6v \
        + (D(-1) / D(24)) * p1v ** 3 * p3v ** 2 * p5v ** 2 \
        + (D(-1) / D(12)) * p1v ** 3 * p3v * p4v ** 2 * p5v \
        + (D(-1) / D(144)) * p1v ** 3 * p4v ** 4 \
        + (D(-1) / D(48)) * p1v ** 2 * p2v ** 4 * p9v \
        + (D(-1) / D(12)) * p1v ** 2 * p2v ** 3 * p3v * p8v \
        + (D(-1) / D(12)) * p1v ** 2 * p2v ** 3 * p4v * p7v \
        + (D(-1) / D(12)) * p1v ** 2 * p2v ** 3 * p5v * p6v \
        + (D(-1) / D(8)) * p1v ** 2 * p2v ** 2 * p3v ** 2 * p7v \
        + (D(-1) / D(4)) * p1v ** 2 * p2v ** 2 * p3v * p4v * p6v \
        + (D(-1) / D(8)) * p1v ** 2 * p2v ** 2 * p3v * p5v ** 2 \
        + (D(-1) / D(8)) * p1v ** 2 * p2v ** 2 * p4v ** 2 * p5v \
        + (D(-1) / D(12)) * p1v ** 2 * p2v * p3v ** 3 * p6v \
        + (D(-1) / D(4)) * p1v ** 2 * p2v * p3v ** 2 * p4v * p5v \
        + (D(-1) / D(12)) * p1v ** 2 * p2v * p3v * p4v ** 3 \
        + (D(-1) / D(48)) * p1v ** 2 * p3v ** 4 * p5v \
        + (D(-1) / D(24)) * p1v ** 2 * p3v ** 3 * p4v ** 2 \
        + (D(-1) / D(120)) * p1v * p2v ** 5 * p8v \
        + (D(-1) / D(24)) * p1v * p2v ** 4 * p3v * p7v \
        + (D(-1) / D(24)) * p1v * p2v ** 4 * p4v * p6v \
        + (D(-1) / D(48)) * p1v * p2v ** 4 * p5v ** 2 \
        + (D(-1) / D(12)) * p1v * p2v ** 3 * p3v ** 2 * p6v \
        + (D(-1) / D(6)) * p1v * p2v ** 3 * p3v * p4v * p5v \
        + (D(-1) / D(36)) * p1v * p2v ** 3 * p4v ** 3 \
        + (D(-1) / D(12)) * p1v * p2v ** 2 * p3v ** 3 * p5v \
        + (D(-1) / D(8)) * p1v * p2v ** 2 * p3v ** 2 * p4v ** 2 \
        + (D(-1) / D(24)) * p1v * p2v * p3v ** 4 * p4v \
        + (D(-1) / D(720)) * p1v * p3v ** 6 \
        + (D(-1) / D(720)) * p2v ** 6 * p7v \
        + (D(-1) / D(120)) * p2v ** 5 * p3v * p6v \
        + (D(-1) / D(120)) * p2v ** 5 * p4v * p5v \
        + (D(-1) / D(48)) * p2v ** 4 * p3v ** 2 * p5v \
        + (D(-1) / D(48)) * p2v ** 4 * p3v * p4v ** 2 \
        + (D(-1) / D(36)) * p2v ** 3 * p3v ** 3 * p4v \
        + (D(-1) / D(240)) * p2v ** 2 * p3v ** 5 \
        + (D(1) / D(40320)) * p1v ** 8 * p11v \
        + (D(1) / D(5040)) * p1v ** 7 * p2v * p10v \
        + (D(1) / D(5040)) * p1v ** 7 * p3v * p9v \
        + (D(1) / D(5040)) * p1v ** 7 * p4v * p8v \
        + (D(1) / D(5040)) * p1v ** 7 * p5v * p7v \
        + (D(1) / D(10080)) * p1v ** 7 * p6v ** 2 \
        + (D(1) / D(1440)) * p1v ** 6 * p2v ** 2 * p9v \
        + (D(1) / D(720)) * p1v ** 6 * p2v * p3v * p8v \
        + (D(1) / D(720)) * p1v ** 6 * p2v * p4v * p7v \
        + (D(1) / D(720)) * p1v ** 6 * p2v * p5v * p6v \
        + (D(1) / D(1440)) * p1v ** 6 * p3v ** 2 * p7v \
        + (D(1) / D(720)) * p1v ** 6 * p3v * p4v * p6v \
        + (D(1) / D(1440)) * p1v ** 6 * p3v * p5v ** 2 \
        + (D(1) / D(1440)) * p1v ** 6 * p4v ** 2 * p5v \
        + (D(1) / D(720)) * p1v ** 5 * p2v ** 3 * p8v \
        + (D(1) / D(240)) * p1v ** 5 * p2v ** 2 * p3v * p7v \
        + (D(1) / D(240)) * p1v ** 5 * p2v ** 2 * p4v * p6v \
        + (D(1) / D(480)) * p1v ** 5 * p2v ** 2 * p5v ** 2 \
        + (D(1) / D(240)) * p1v ** 5 * p2v * p3v ** 2 * p6v \
        + (D(1) / D(120)) * p1v ** 5 * p2v * p3v * p4v * p5v \
        + (D(1) / D(720)) * p1v ** 5 * p2v * p4v ** 3 \
        + (D(1) / D(720)) * p1v ** 5 * p3v ** 3 * p5v \
        + (D(1) / D(480)) * p1v ** 5 * p3v ** 2 * p4v ** 2 \
        + (D(1) / D(576)) * p1v ** 4 * p2v ** 4 * p7v \
        + (D(1) / D(144)) * p1v ** 4 * p2v ** 3 * p3v * p6v \
        + (D(1) / D(144)) * p1v ** 4 * p2v ** 3 * p4v * p5v \
        + (D(1) / D(96)) * p1v ** 4 * p2v ** 2 * p3v ** 2 * p5v \
        + (D(1) / D(96)) * p1v ** 4 * p2v ** 2 * p3v * p4v ** 2 \
        + (D(1) / D(144)) * p1v ** 4 * p2v * p3v ** 3 * p4v \
        + (D(1) / D(2880)) * p1v ** 4 * p3v ** 5 \
        + (D(1) / D(720)) * p1v ** 3 * p2v ** 5 * p6v \
        + (D(1) / D(144)) * p1v ** 3 * p2v ** 4 * p3v * p5v \
        + (D(1) / D(288)) * p1v ** 3 * p2v ** 4 * p4v ** 2 \
        + (D(1) / D(72)) * p1v ** 3 * p2v ** 3 * p3v ** 2 * p4v \
        + (D(1) / D(288)) * p1v ** 3 * p2v ** 2 * p3v ** 4 \
        + (D(1) / D(1440)) * p1v ** 2 * p2v ** 6 * p5v \
        + (D(1) / D(240)) * p1v ** 2 * p2v ** 5 * p3v * p4v \
        + (D(1) / D(288)) * p1v ** 2 * p2v ** 4 * p3v ** 3 \
        + (D(1) / D(5040)) * p1v * p2v ** 7 * p4v \
        + (D(1) / D(1440)) * p1v * p2v ** 6 * p3v ** 2 \
        + (D(1) / D(40320)) * p2v ** 8 * p3v \
        + (D(-1) / D(3628800)) * p1v ** 10 * p9v \
        + (D(-1) / D(362880)) * p1v ** 9 * p2v * p8v \
        + (D(-1) / D(362880)) * p1v ** 9 * p3v * p7v \
        + (D(-1) / D(362880)) * p1v ** 9 * p4v * p6v \
        + (D(-1) / D(725760)) * p1v ** 9 * p5v ** 2 \
        + (D(-1) / D(80640)) * p1v ** 8 * p2v ** 2 * p7v \
        + (D(-1) / D(40320)) * p1v ** 8 * p2v * p3v * p6v \
        + (D(-1) / D(40320)) * p1v ** 8 * p2v * p4v * p5v \
        + (D(-1) / D(80640)) * p1v ** 8 * p3v ** 2 * p5v \
        + (D(-1) / D(80640)) * p1v ** 8 * p3v * p4v ** 2 \
        + (D(-1) / D(30240)) * p1v ** 7 * p2v ** 3 * p6v \
        + (D(-1) / D(10080)) * p1v ** 7 * p2v ** 2 * p3v * p5v \
        + (D(-1) / D(20160)) * p1v ** 7 * p2v ** 2 * p4v ** 2 \
        + (D(-1) / D(10080)) * p1v ** 7 * p2v * p3v ** 2 * p4v \
        + (D(-1) / D(120960)) * p1v ** 7 * p3v ** 4 \
        + (D(-1) / D(17280)) * p1v ** 6 * p2v ** 4 * p5v \
        + (D(-1) / D(4320)) * p1v ** 6 * p2v ** 3 * p3v * p4v \
        + (D(-1) / D(8640)) * p1v ** 6 * p2v ** 2 * p3v ** 3 \
        + (D(-1) / D(14400)) * p1v ** 5 * p2v ** 5 * p4v \
        + (D(-1) / D(5760)) * p1v ** 5 * p2v ** 4 * p3v ** 2 \
        + (D(-1) / D(17280)) * p1v ** 4 * p2v ** 6 * p3v \
        + (D(-1) / D(241920)) * p1v ** 3 * p2v ** 8 \
        + (D(1) / D(479001600)) * p1v ** 12 * p7v \
        + (D(1) / D(39916800)) * p1v ** 11 * p2v * p6v \
        + (D(1) / D(39916800)) * p1v ** 11 * p3v * p5v \
        + (D(1) / D(79833600)) * p1v ** 11 * p4v ** 2 \
        + (D(1) / D(7257600)) * p1v ** 10 * p2v ** 2 * p5v \
        + (D(1) / D(3628800)) * p1v ** 10 * p2v * p3v * p4v \
        + (D(1) / D(21772800)) * p1v ** 10 * p3v ** 3 \
        + (D(1) / D(2177280)) * p1v ** 9 * p2v ** 3 * p4v \
        + (D(1) / D(1451520)) * p1v ** 9 * p2v ** 2 * p3v ** 2 \
        + (D(1) / D(967680)) * p1v ** 8 * p2v ** 4 * p3v \
        + (D(1) / D(3628800)) * p1v ** 7 * p2v ** 6 \
        + (D(-1) / D(87178291200)) * p1v ** 14 * p5v \
        + (D(-1) / D(6227020800)) * p1v ** 13 * p2v * p4v \
        + (D(-1) / D(12454041600)) * p1v ** 13 * p3v ** 2 \
        + (D(-1) / D(958003200)) * p1v ** 12 * p2v ** 2 * p3v \
        + (D(-1) / D(958003200)) * p1v ** 11 * p2v ** 4 \
        + (D(1) / D(20922789888000)) * p1v ** 16 * p3v \
        + (D(1) / D(2615348736000)) * p1v ** 15 * p2v ** 2 \
        + (D(-1) / D(121645100408832000)) * p1v ** 19
        )
    Y19 = sinB * (
        (D(-1)) * q1v * q18v \
        + (D(-1)) * q2v * q17v \
        + (D(-1)) * q3v * q16v \
        + (D(-1)) * q4v * q15v \
        + (D(-1)) * q5v * q14v \
        + (D(-1)) * q6v * q13v \
        + (D(-1)) * q7v * q12v \
        + (D(-1)) * q8v * q11v \
        + (D(-1)) * q9v * q10v \
        + (D(1) / D(6)) * q1v ** 3 * q16v \
        + (D(1) / D(2)) * q1v ** 2 * q2v * q15v \
        + (D(1) / D(2)) * q1v ** 2 * q3v * q14v \
        + (D(1) / D(2)) * q1v ** 2 * q4v * q13v \
        + (D(1) / D(2)) * q1v ** 2 * q5v * q12v \
        + (D(1) / D(2)) * q1v ** 2 * q6v * q11v \
        + (D(1) / D(2)) * q1v ** 2 * q7v * q10v \
        + (D(1) / D(2)) * q1v ** 2 * q8v * q9v \
        + (D(1) / D(2)) * q1v * q2v ** 2 * q14v \
        + (D(1)) * q1v * q2v * q3v * q13v \
        + (D(1)) * q1v * q2v * q4v * q12v \
        + (D(1)) * q1v * q2v * q5v * q11v \
        + (D(1)) * q1v * q2v * q6v * q10v \
        + (D(1)) * q1v * q2v * q7v * q9v \
        + (D(1) / D(2)) * q1v * q2v * q8v ** 2 \
        + (D(1) / D(2)) * q1v * q3v ** 2 * q12v \
        + (D(1)) * q1v * q3v * q4v * q11v \
        + (D(1)) * q1v * q3v * q5v * q10v \
        + (D(1)) * q1v * q3v * q6v * q9v \
        + (D(1)) * q1v * q3v * q7v * q8v \
        + (D(1) / D(2)) * q1v * q4v ** 2 * q10v \
        + (D(1)) * q1v * q4v * q5v * q9v \
        + (D(1)) * q1v * q4v * q6v * q8v \
        + (D(1) / D(2)) * q1v * q4v * q7v ** 2 \
        + (D(1) / D(2)) * q1v * q5v ** 2 * q8v \
        + (D(1)) * q1v * q5v * q6v * q7v \
        + (D(1) / D(6)) * q1v * q6v ** 3 \
        + (D(1) / D(6)) * q2v ** 3 * q13v \
        + (D(1) / D(2)) * q2v ** 2 * q3v * q12v \
        + (D(1) / D(2)) * q2v ** 2 * q4v * q11v \
        + (D(1) / D(2)) * q2v ** 2 * q5v * q10v \
        + (D(1) / D(2)) * q2v ** 2 * q6v * q9v \
        + (D(1) / D(2)) * q2v ** 2 * q7v * q8v \
        + (D(1) / D(2)) * q2v * q3v ** 2 * q11v \
        + (D(1)) * q2v * q3v * q4v * q10v \
        + (D(1)) * q2v * q3v * q5v * q9v \
        + (D(1)) * q2v * q3v * q6v * q8v \
        + (D(1) / D(2)) * q2v * q3v * q7v ** 2 \
        + (D(1) / D(2)) * q2v * q4v ** 2 * q9v \
        + (D(1)) * q2v * q4v * q5v * q8v \
        + (D(1)) * q2v * q4v * q6v * q7v \
        + (D(1) / D(2)) * q2v * q5v ** 2 * q7v \
        + (D(1) / D(2)) * q2v * q5v * q6v ** 2 \
        + (D(1) / D(6)) * q3v ** 3 * q10v \
        + (D(1) / D(2)) * q3v ** 2 * q4v * q9v \
        + (D(1) / D(2)) * q3v ** 2 * q5v * q8v \
        + (D(1) / D(2)) * q3v ** 2 * q6v * q7v \
        + (D(1) / D(2)) * q3v * q4v ** 2 * q8v \
        + (D(1)) * q3v * q4v * q5v * q7v \
        + (D(1) / D(2)) * q3v * q4v * q6v ** 2 \
        + (D(1) / D(2)) * q3v * q5v ** 2 * q6v \
        + (D(1) / D(6)) * q4v ** 3 * q7v \
        + (D(1) / D(2)) * q4v ** 2 * q5v * q6v \
        + (D(1) / D(6)) * q4v * q5v ** 3 \
        + (D(-1) / D(120)) * q1v ** 5 * q14v \
        + (D(-1) / D(24)) * q1v ** 4 * q2v * q13v \
        + (D(-1) / D(24)) * q1v ** 4 * q3v * q12v \
        + (D(-1) / D(24)) * q1v ** 4 * q4v * q11v \
        + (D(-1) / D(24)) * q1v ** 4 * q5v * q10v \
        + (D(-1) / D(24)) * q1v ** 4 * q6v * q9v \
        + (D(-1) / D(24)) * q1v ** 4 * q7v * q8v \
        + (D(-1) / D(12)) * q1v ** 3 * q2v ** 2 * q12v \
        + (D(-1) / D(6)) * q1v ** 3 * q2v * q3v * q11v \
        + (D(-1) / D(6)) * q1v ** 3 * q2v * q4v * q10v \
        + (D(-1) / D(6)) * q1v ** 3 * q2v * q5v * q9v \
        + (D(-1) / D(6)) * q1v ** 3 * q2v * q6v * q8v \
        + (D(-1) / D(12)) * q1v ** 3 * q2v * q7v ** 2 \
        + (D(-1) / D(12)) * q1v ** 3 * q3v ** 2 * q10v \
        + (D(-1) / D(6)) * q1v ** 3 * q3v * q4v * q9v \
        + (D(-1) / D(6)) * q1v ** 3 * q3v * q5v * q8v \
        + (D(-1) / D(6)) * q1v ** 3 * q3v * q6v * q7v \
        + (D(-1) / D(12)) * q1v ** 3 * q4v ** 2 * q8v \
        + (D(-1) / D(6)) * q1v ** 3 * q4v * q5v * q7v \
        + (D(-1) / D(12)) * q1v ** 3 * q4v * q6v ** 2 \
        + (D(-1) / D(12)) * q1v ** 3 * q5v ** 2 * q6v \
        + (D(-1) / D(12)) * q1v ** 2 * q2v ** 3 * q11v \
        + (D(-1) / D(4)) * q1v ** 2 * q2v ** 2 * q3v * q10v \
        + (D(-1) / D(4)) * q1v ** 2 * q2v ** 2 * q4v * q9v \
        + (D(-1) / D(4)) * q1v ** 2 * q2v ** 2 * q5v * q8v \
        + (D(-1) / D(4)) * q1v ** 2 * q2v ** 2 * q6v * q7v \
        + (D(-1) / D(4)) * q1v ** 2 * q2v * q3v ** 2 * q9v \
        + (D(-1) / D(2)) * q1v ** 2 * q2v * q3v * q4v * q8v \
        + (D(-1) / D(2)) * q1v ** 2 * q2v * q3v * q5v * q7v \
        + (D(-1) / D(4)) * q1v ** 2 * q2v * q3v * q6v ** 2 \
        + (D(-1) / D(4)) * q1v ** 2 * q2v * q4v ** 2 * q7v \
        + (D(-1) / D(2)) * q1v ** 2 * q2v * q4v * q5v * q6v \
        + (D(-1) / D(12)) * q1v ** 2 * q2v * q5v ** 3 \
        + (D(-1) / D(12)) * q1v ** 2 * q3v ** 3 * q8v \
        + (D(-1) / D(4)) * q1v ** 2 * q3v ** 2 * q4v * q7v \
        + (D(-1) / D(4)) * q1v ** 2 * q3v ** 2 * q5v * q6v \
        + (D(-1) / D(4)) * q1v ** 2 * q3v * q4v ** 2 * q6v \
        + (D(-1) / D(4)) * q1v ** 2 * q3v * q4v * q5v ** 2 \
        + (D(-1) / D(12)) * q1v ** 2 * q4v ** 3 * q5v \
        + (D(-1) / D(24)) * q1v * q2v ** 4 * q10v \
        + (D(-1) / D(6)) * q1v * q2v ** 3 * q3v * q9v \
        + (D(-1) / D(6)) * q1v * q2v ** 3 * q4v * q8v \
        + (D(-1) / D(6)) * q1v * q2v ** 3 * q5v * q7v \
        + (D(-1) / D(12)) * q1v * q2v ** 3 * q6v ** 2 \
        + (D(-1) / D(4)) * q1v * q2v ** 2 * q3v ** 2 * q8v \
        + (D(-1) / D(2)) * q1v * q2v ** 2 * q3v * q4v * q7v \
        + (D(-1) / D(2)) * q1v * q2v ** 2 * q3v * q5v * q6v \
        + (D(-1) / D(4)) * q1v * q2v ** 2 * q4v ** 2 * q6v \
        + (D(-1) / D(4)) * q1v * q2v ** 2 * q4v * q5v ** 2 \
        + (D(-1) / D(6)) * q1v * q2v * q3v ** 3 * q7v \
        + (D(-1) / D(2)) * q1v * q2v * q3v ** 2 * q4v * q6v \
        + (D(-1) / D(4)) * q1v * q2v * q3v ** 2 * q5v ** 2 \
        + (D(-1) / D(2)) * q1v * q2v * q3v * q4v ** 2 * q5v \
        + (D(-1) / D(24)) * q1v * q2v * q4v ** 4 \
        + (D(-1) / D(24)) * q1v * q3v ** 4 * q6v \
        + (D(-1) / D(6)) * q1v * q3v ** 3 * q4v * q5v \
        + (D(-1) / D(12)) * q1v * q3v ** 2 * q4v ** 3 \
        + (D(-1) / D(120)) * q2v ** 5 * q9v \
        + (D(-1) / D(24)) * q2v ** 4 * q3v * q8v \
        + (D(-1) / D(24)) * q2v ** 4 * q4v * q7v \
        + (D(-1) / D(24)) * q2v ** 4 * q5v * q6v \
        + (D(-1) / D(12)) * q2v ** 3 * q3v ** 2 * q7v \
        + (D(-1) / D(6)) * q2v ** 3 * q3v * q4v * q6v \
        + (D(-1) / D(12)) * q2v ** 3 * q3v * q5v ** 2 \
        + (D(-1) / D(12)) * q2v ** 3 * q4v ** 2 * q5v \
        + (D(-1) / D(12)) * q2v ** 2 * q3v ** 3 * q6v \
        + (D(-1) / D(4)) * q2v ** 2 * q3v ** 2 * q4v * q5v \
        + (D(-1) / D(12)) * q2v ** 2 * q3v * q4v ** 3 \
        + (D(-1) / D(24)) * q2v * q3v ** 4 * q5v \
        + (D(-1) / D(12)) * q2v * q3v ** 3 * q4v ** 2 \
        + (D(-1) / D(120)) * q3v ** 5 * q4v \
        + (D(1) / D(5040)) * q1v ** 7 * q12v \
        + (D(1) / D(720)) * q1v ** 6 * q2v * q11v \
        + (D(1) / D(720)) * q1v ** 6 * q3v * q10v \
        + (D(1) / D(720)) * q1v ** 6 * q4v * q9v \
        + (D(1) / D(720)) * q1v ** 6 * q5v * q8v \
        + (D(1) / D(720)) * q1v ** 6 * q6v * q7v \
        + (D(1) / D(240)) * q1v ** 5 * q2v ** 2 * q10v \
        + (D(1) / D(120)) * q1v ** 5 * q2v * q3v * q9v \
        + (D(1) / D(120)) * q1v ** 5 * q2v * q4v * q8v \
        + (D(1) / D(120)) * q1v ** 5 * q2v * q5v * q7v \
        + (D(1) / D(240)) * q1v ** 5 * q2v * q6v ** 2 \
        + (D(1) / D(240)) * q1v ** 5 * q3v ** 2 * q8v \
        + (D(1) / D(120)) * q1v ** 5 * q3v * q4v * q7v \
        + (D(1) / D(120)) * q1v ** 5 * q3v * q5v * q6v \
        + (D(1) / D(240)) * q1v ** 5 * q4v ** 2 * q6v \
        + (D(1) / D(240)) * q1v ** 5 * q4v * q5v ** 2 \
        + (D(1) / D(144)) * q1v ** 4 * q2v ** 3 * q9v \
        + (D(1) / D(48)) * q1v ** 4 * q2v ** 2 * q3v * q8v \
        + (D(1) / D(48)) * q1v ** 4 * q2v ** 2 * q4v * q7v \
        + (D(1) / D(48)) * q1v ** 4 * q2v ** 2 * q5v * q6v \
        + (D(1) / D(48)) * q1v ** 4 * q2v * q3v ** 2 * q7v \
        + (D(1) / D(24)) * q1v ** 4 * q2v * q3v * q4v * q6v \
        + (D(1) / D(48)) * q1v ** 4 * q2v * q3v * q5v ** 2 \
        + (D(1) / D(48)) * q1v ** 4 * q2v * q4v ** 2 * q5v \
        + (D(1) / D(144)) * q1v ** 4 * q3v ** 3 * q6v \
        + (D(1) / D(48)) * q1v ** 4 * q3v ** 2 * q4v * q5v \
        + (D(1) / D(144)) * q1v ** 4 * q3v * q4v ** 3 \
        + (D(1) / D(144)) * q1v ** 3 * q2v ** 4 * q8v \
        + (D(1) / D(36)) * q1v ** 3 * q2v ** 3 * q3v * q7v \
        + (D(1) / D(36)) * q1v ** 3 * q2v ** 3 * q4v * q6v \
        + (D(1) / D(72)) * q1v ** 3 * q2v ** 3 * q5v ** 2 \
        + (D(1) / D(24)) * q1v ** 3 * q2v ** 2 * q3v ** 2 * q6v \
        + (D(1) / D(12)) * q1v ** 3 * q2v ** 2 * q3v * q4v * q5v \
        + (D(1) / D(72)) * q1v ** 3 * q2v ** 2 * q4v ** 3 \
        + (D(1) / D(36)) * q1v ** 3 * q2v * q3v ** 3 * q5v \
        + (D(1) / D(24)) * q1v ** 3 * q2v * q3v ** 2 * q4v ** 2 \
        + (D(1) / D(144)) * q1v ** 3 * q3v ** 4 * q4v \
        + (D(1) / D(240)) * q1v ** 2 * q2v ** 5 * q7v \
        + (D(1) / D(48)) * q1v ** 2 * q2v ** 4 * q3v * q6v \
        + (D(1) / D(48)) * q1v ** 2 * q2v ** 4 * q4v * q5v \
        + (D(1) / D(24)) * q1v ** 2 * q2v ** 3 * q3v ** 2 * q5v \
        + (D(1) / D(24)) * q1v ** 2 * q2v ** 3 * q3v * q4v ** 2 \
        + (D(1) / D(24)) * q1v ** 2 * q2v ** 2 * q3v ** 3 * q4v \
        + (D(1) / D(240)) * q1v ** 2 * q2v * q3v ** 5 \
        + (D(1) / D(720)) * q1v * q2v ** 6 * q6v \
        + (D(1) / D(120)) * q1v * q2v ** 5 * q3v * q5v \
        + (D(1) / D(240)) * q1v * q2v ** 5 * q4v ** 2 \
        + (D(1) / D(48)) * q1v * q2v ** 4 * q3v ** 2 * q4v \
        + (D(1) / D(144)) * q1v * q2v ** 3 * q3v ** 4 \
        + (D(1) / D(5040)) * q2v ** 7 * q5v \
        + (D(1) / D(720)) * q2v ** 6 * q3v * q4v \
        + (D(1) / D(720)) * q2v ** 5 * q3v ** 3 \
        + (D(-1) / D(362880)) * q1v ** 9 * q10v \
        + (D(-1) / D(40320)) * q1v ** 8 * q2v * q9v \
        + (D(-1) / D(40320)) * q1v ** 8 * q3v * q8v \
        + (D(-1) / D(40320)) * q1v ** 8 * q4v * q7v \
        + (D(-1) / D(40320)) * q1v ** 8 * q5v * q6v \
        + (D(-1) / D(10080)) * q1v ** 7 * q2v ** 2 * q8v \
        + (D(-1) / D(5040)) * q1v ** 7 * q2v * q3v * q7v \
        + (D(-1) / D(5040)) * q1v ** 7 * q2v * q4v * q6v \
        + (D(-1) / D(10080)) * q1v ** 7 * q2v * q5v ** 2 \
        + (D(-1) / D(10080)) * q1v ** 7 * q3v ** 2 * q6v \
        + (D(-1) / D(5040)) * q1v ** 7 * q3v * q4v * q5v \
        + (D(-1) / D(30240)) * q1v ** 7 * q4v ** 3 \
        + (D(-1) / D(4320)) * q1v ** 6 * q2v ** 3 * q7v \
        + (D(-1) / D(1440)) * q1v ** 6 * q2v ** 2 * q3v * q6v \
        + (D(-1) / D(1440)) * q1v ** 6 * q2v ** 2 * q4v * q5v \
        + (D(-1) / D(1440)) * q1v ** 6 * q2v * q3v ** 2 * q5v \
        + (D(-1) / D(1440)) * q1v ** 6 * q2v * q3v * q4v ** 2 \
        + (D(-1) / D(4320)) * q1v ** 6 * q3v ** 3 * q4v \
        + (D(-1) / D(2880)) * q1v ** 5 * q2v ** 4 * q6v \
        + (D(-1) / D(720)) * q1v ** 5 * q2v ** 3 * q3v * q5v \
        + (D(-1) / D(1440)) * q1v ** 5 * q2v ** 3 * q4v ** 2 \
        + (D(-1) / D(480)) * q1v ** 5 * q2v ** 2 * q3v ** 2 * q4v \
        + (D(-1) / D(2880)) * q1v ** 5 * q2v * q3v ** 4 \
        + (D(-1) / D(2880)) * q1v ** 4 * q2v ** 5 * q5v \
        + (D(-1) / D(576)) * q1v ** 4 * q2v ** 4 * q3v * q4v \
        + (D(-1) / D(864)) * q1v ** 4 * q2v ** 3 * q3v ** 3 \
        + (D(-1) / D(4320)) * q1v ** 3 * q2v ** 6 * q4v \
        + (D(-1) / D(1440)) * q1v ** 3 * q2v ** 5 * q3v ** 2 \
        + (D(-1) / D(10080)) * q1v ** 2 * q2v ** 7 * q3v \
        + (D(-1) / D(362880)) * q1v * q2v ** 9 \
        + (D(1) / D(39916800)) * q1v ** 11 * q8v \
        + (D(1) / D(3628800)) * q1v ** 10 * q2v * q7v \
        + (D(1) / D(3628800)) * q1v ** 10 * q3v * q6v \
        + (D(1) / D(3628800)) * q1v ** 10 * q4v * q5v \
        + (D(1) / D(725760)) * q1v ** 9 * q2v ** 2 * q6v \
        + (D(1) / D(362880)) * q1v ** 9 * q2v * q3v * q5v \
        + (D(1) / D(725760)) * q1v ** 9 * q2v * q4v ** 2 \
        + (D(1) / D(725760)) * q1v ** 9 * q3v ** 2 * q4v \
        + (D(1) / D(241920)) * q1v ** 8 * q2v ** 3 * q5v \
        + (D(1) / D(80640)) * q1v ** 8 * q2v ** 2 * q3v * q4v \
        + (D(1) / D(241920)) * q1v ** 8 * q2v * q3v ** 3 \
        + (D(1) / D(120960)) * q1v ** 7 * q2v ** 4 * q4v \
        + (D(1) / D(60480)) * q1v ** 7 * q2v ** 3 * q3v ** 2 \
        + (D(1) / D(86400)) * q1v ** 6 * q2v ** 5 * q3v \
        + (D(1) / D(604800)) * q1v ** 5 * q2v ** 7 \
        + (D(-1) / D(6227020800)) * q1v ** 13 * q6v \
        + (D(-1) / D(479001600)) * q1v ** 12 * q2v * q5v \
        + (D(-1) / D(479001600)) * q1v ** 12 * q3v * q4v \
        + (D(-1) / D(79833600)) * q1v ** 11 * q2v ** 2 * q4v \
        + (D(-1) / D(79833600)) * q1v ** 11 * q2v * q3v ** 2 \
        + (D(-1) / D(21772800)) * q1v ** 10 * q2v ** 3 * q3v \
        + (D(-1) / D(43545600)) * q1v ** 9 * q2v ** 5 \
        + (D(1) / D(1307674368000)) * q1v ** 15 * q4v \
        + (D(1) / D(87178291200)) * q1v ** 14 * q2v * q3v \
        + (D(1) / D(37362124800)) * q1v ** 13 * q2v ** 3 \
        + (D(-1) / D(355687428096000)) * q1v ** 17 * q2v
        ) \
        + cosB * (
        q19v \
        + (D(-1) / D(2)) * q1v ** 2 * q17v \
        + (D(-1)) * q1v * q2v * q16v \
        + (D(-1)) * q1v * q3v * q15v \
        + (D(-1)) * q1v * q4v * q14v \
        + (D(-1)) * q1v * q5v * q13v \
        + (D(-1)) * q1v * q6v * q12v \
        + (D(-1)) * q1v * q7v * q11v \
        + (D(-1)) * q1v * q8v * q10v \
        + (D(-1) / D(2)) * q1v * q9v ** 2 \
        + (D(-1) / D(2)) * q2v ** 2 * q15v \
        + (D(-1)) * q2v * q3v * q14v \
        + (D(-1)) * q2v * q4v * q13v \
        + (D(-1)) * q2v * q5v * q12v \
        + (D(-1)) * q2v * q6v * q11v \
        + (D(-1)) * q2v * q7v * q10v \
        + (D(-1)) * q2v * q8v * q9v \
        + (D(-1) / D(2)) * q3v ** 2 * q13v \
        + (D(-1)) * q3v * q4v * q12v \
        + (D(-1)) * q3v * q5v * q11v \
        + (D(-1)) * q3v * q6v * q10v \
        + (D(-1)) * q3v * q7v * q9v \
        + (D(-1) / D(2)) * q3v * q8v ** 2 \
        + (D(-1) / D(2)) * q4v ** 2 * q11v \
        + (D(-1)) * q4v * q5v * q10v \
        + (D(-1)) * q4v * q6v * q9v \
        + (D(-1)) * q4v * q7v * q8v \
        + (D(-1) / D(2)) * q5v ** 2 * q9v \
        + (D(-1)) * q5v * q6v * q8v \
        + (D(-1) / D(2)) * q5v * q7v ** 2 \
        + (D(-1) / D(2)) * q6v ** 2 * q7v \
        + (D(1) / D(24)) * q1v ** 4 * q15v \
        + (D(1) / D(6)) * q1v ** 3 * q2v * q14v \
        + (D(1) / D(6)) * q1v ** 3 * q3v * q13v \
        + (D(1) / D(6)) * q1v ** 3 * q4v * q12v \
        + (D(1) / D(6)) * q1v ** 3 * q5v * q11v \
        + (D(1) / D(6)) * q1v ** 3 * q6v * q10v \
        + (D(1) / D(6)) * q1v ** 3 * q7v * q9v \
        + (D(1) / D(12)) * q1v ** 3 * q8v ** 2 \
        + (D(1) / D(4)) * q1v ** 2 * q2v ** 2 * q13v \
        + (D(1) / D(2)) * q1v ** 2 * q2v * q3v * q12v \
        + (D(1) / D(2)) * q1v ** 2 * q2v * q4v * q11v \
        + (D(1) / D(2)) * q1v ** 2 * q2v * q5v * q10v \
        + (D(1) / D(2)) * q1v ** 2 * q2v * q6v * q9v \
        + (D(1) / D(2)) * q1v ** 2 * q2v * q7v * q8v \
        + (D(1) / D(4)) * q1v ** 2 * q3v ** 2 * q11v \
        + (D(1) / D(2)) * q1v ** 2 * q3v * q4v * q10v \
        + (D(1) / D(2)) * q1v ** 2 * q3v * q5v * q9v \
        + (D(1) / D(2)) * q1v ** 2 * q3v * q6v * q8v \
        + (D(1) / D(4)) * q1v ** 2 * q3v * q7v ** 2 \
        + (D(1) / D(4)) * q1v ** 2 * q4v ** 2 * q9v \
        + (D(1) / D(2)) * q1v ** 2 * q4v * q5v * q8v \
        + (D(1) / D(2)) * q1v ** 2 * q4v * q6v * q7v \
        + (D(1) / D(4)) * q1v ** 2 * q5v ** 2 * q7v \
        + (D(1) / D(4)) * q1v ** 2 * q5v * q6v ** 2 \
        + (D(1) / D(6)) * q1v * q2v ** 3 * q12v \
        + (D(1) / D(2)) * q1v * q2v ** 2 * q3v * q11v \
        + (D(1) / D(2)) * q1v * q2v ** 2 * q4v * q10v \
        + (D(1) / D(2)) * q1v * q2v ** 2 * q5v * q9v \
        + (D(1) / D(2)) * q1v * q2v ** 2 * q6v * q8v \
        + (D(1) / D(4)) * q1v * q2v ** 2 * q7v ** 2 \
        + (D(1) / D(2)) * q1v * q2v * q3v ** 2 * q10v \
        + (D(1)) * q1v * q2v * q3v * q4v * q9v \
        + (D(1)) * q1v * q2v * q3v * q5v * q8v \
        + (D(1)) * q1v * q2v * q3v * q6v * q7v \
        + (D(1) / D(2)) * q1v * q2v * q4v ** 2 * q8v \
        + (D(1)) * q1v * q2v * q4v * q5v * q7v \
        + (D(1) / D(2)) * q1v * q2v * q4v * q6v ** 2 \
        + (D(1) / D(2)) * q1v * q2v * q5v ** 2 * q6v \
        + (D(1) / D(6)) * q1v * q3v ** 3 * q9v \
        + (D(1) / D(2)) * q1v * q3v ** 2 * q4v * q8v \
        + (D(1) / D(2)) * q1v * q3v ** 2 * q5v * q7v \
        + (D(1) / D(4)) * q1v * q3v ** 2 * q6v ** 2 \
        + (D(1) / D(2)) * q1v * q3v * q4v ** 2 * q7v \
        + (D(1)) * q1v * q3v * q4v * q5v * q6v \
        + (D(1) / D(6)) * q1v * q3v * q5v ** 3 \
        + (D(1) / D(6)) * q1v * q4v ** 3 * q6v \
        + (D(1) / D(4)) * q1v * q4v ** 2 * q5v ** 2 \
        + (D(1) / D(24)) * q2v ** 4 * q11v \
        + (D(1) / D(6)) * q2v ** 3 * q3v * q10v \
        + (D(1) / D(6)) * q2v ** 3 * q4v * q9v \
        + (D(1) / D(6)) * q2v ** 3 * q5v * q8v \
        + (D(1) / D(6)) * q2v ** 3 * q6v * q7v \
        + (D(1) / D(4)) * q2v ** 2 * q3v ** 2 * q9v \
        + (D(1) / D(2)) * q2v ** 2 * q3v * q4v * q8v \
        + (D(1) / D(2)) * q2v ** 2 * q3v * q5v * q7v \
        + (D(1) / D(4)) * q2v ** 2 * q3v * q6v ** 2 \
        + (D(1) / D(4)) * q2v ** 2 * q4v ** 2 * q7v \
        + (D(1) / D(2)) * q2v ** 2 * q4v * q5v * q6v \
        + (D(1) / D(12)) * q2v ** 2 * q5v ** 3 \
        + (D(1) / D(6)) * q2v * q3v ** 3 * q8v \
        + (D(1) / D(2)) * q2v * q3v ** 2 * q4v * q7v \
        + (D(1) / D(2)) * q2v * q3v ** 2 * q5v * q6v \
        + (D(1) / D(2)) * q2v * q3v * q4v ** 2 * q6v \
        + (D(1) / D(2)) * q2v * q3v * q4v * q5v ** 2 \
        + (D(1) / D(6)) * q2v * q4v ** 3 * q5v \
        + (D(1) / D(24)) * q3v ** 4 * q7v \
        + (D(1) / D(6)) * q3v ** 3 * q4v * q6v \
        + (D(1) / D(12)) * q3v ** 3 * q5v ** 2 \
        + (D(1) / D(4)) * q3v ** 2 * q4v ** 2 * q5v \
        + (D(1) / D(24)) * q3v * q4v ** 4 \
        + (D(-1) / D(720)) * q1v ** 6 * q13v \
        + (D(-1) / D(120)) * q1v ** 5 * q2v * q12v \
        + (D(-1) / D(120)) * q1v ** 5 * q3v * q11v \
        + (D(-1) / D(120)) * q1v ** 5 * q4v * q10v \
        + (D(-1) / D(120)) * q1v ** 5 * q5v * q9v \
        + (D(-1) / D(120)) * q1v ** 5 * q6v * q8v \
        + (D(-1) / D(240)) * q1v ** 5 * q7v ** 2 \
        + (D(-1) / D(48)) * q1v ** 4 * q2v ** 2 * q11v \
        + (D(-1) / D(24)) * q1v ** 4 * q2v * q3v * q10v \
        + (D(-1) / D(24)) * q1v ** 4 * q2v * q4v * q9v \
        + (D(-1) / D(24)) * q1v ** 4 * q2v * q5v * q8v \
        + (D(-1) / D(24)) * q1v ** 4 * q2v * q6v * q7v \
        + (D(-1) / D(48)) * q1v ** 4 * q3v ** 2 * q9v \
        + (D(-1) / D(24)) * q1v ** 4 * q3v * q4v * q8v \
        + (D(-1) / D(24)) * q1v ** 4 * q3v * q5v * q7v \
        + (D(-1) / D(48)) * q1v ** 4 * q3v * q6v ** 2 \
        + (D(-1) / D(48)) * q1v ** 4 * q4v ** 2 * q7v \
        + (D(-1) / D(24)) * q1v ** 4 * q4v * q5v * q6v \
        + (D(-1) / D(144)) * q1v ** 4 * q5v ** 3 \
        + (D(-1) / D(36)) * q1v ** 3 * q2v ** 3 * q10v \
        + (D(-1) / D(12)) * q1v ** 3 * q2v ** 2 * q3v * q9v \
        + (D(-1) / D(12)) * q1v ** 3 * q2v ** 2 * q4v * q8v \
        + (D(-1) / D(12)) * q1v ** 3 * q2v ** 2 * q5v * q7v \
        + (D(-1) / D(24)) * q1v ** 3 * q2v ** 2 * q6v ** 2 \
        + (D(-1) / D(12)) * q1v ** 3 * q2v * q3v ** 2 * q8v \
        + (D(-1) / D(6)) * q1v ** 3 * q2v * q3v * q4v * q7v \
        + (D(-1) / D(6)) * q1v ** 3 * q2v * q3v * q5v * q6v \
        + (D(-1) / D(12)) * q1v ** 3 * q2v * q4v ** 2 * q6v \
        + (D(-1) / D(12)) * q1v ** 3 * q2v * q4v * q5v ** 2 \
        + (D(-1) / D(36)) * q1v ** 3 * q3v ** 3 * q7v \
        + (D(-1) / D(12)) * q1v ** 3 * q3v ** 2 * q4v * q6v \
        + (D(-1) / D(24)) * q1v ** 3 * q3v ** 2 * q5v ** 2 \
        + (D(-1) / D(12)) * q1v ** 3 * q3v * q4v ** 2 * q5v \
        + (D(-1) / D(144)) * q1v ** 3 * q4v ** 4 \
        + (D(-1) / D(48)) * q1v ** 2 * q2v ** 4 * q9v \
        + (D(-1) / D(12)) * q1v ** 2 * q2v ** 3 * q3v * q8v \
        + (D(-1) / D(12)) * q1v ** 2 * q2v ** 3 * q4v * q7v \
        + (D(-1) / D(12)) * q1v ** 2 * q2v ** 3 * q5v * q6v \
        + (D(-1) / D(8)) * q1v ** 2 * q2v ** 2 * q3v ** 2 * q7v \
        + (D(-1) / D(4)) * q1v ** 2 * q2v ** 2 * q3v * q4v * q6v \
        + (D(-1) / D(8)) * q1v ** 2 * q2v ** 2 * q3v * q5v ** 2 \
        + (D(-1) / D(8)) * q1v ** 2 * q2v ** 2 * q4v ** 2 * q5v \
        + (D(-1) / D(12)) * q1v ** 2 * q2v * q3v ** 3 * q6v \
        + (D(-1) / D(4)) * q1v ** 2 * q2v * q3v ** 2 * q4v * q5v \
        + (D(-1) / D(12)) * q1v ** 2 * q2v * q3v * q4v ** 3 \
        + (D(-1) / D(48)) * q1v ** 2 * q3v ** 4 * q5v \
        + (D(-1) / D(24)) * q1v ** 2 * q3v ** 3 * q4v ** 2 \
        + (D(-1) / D(120)) * q1v * q2v ** 5 * q8v \
        + (D(-1) / D(24)) * q1v * q2v ** 4 * q3v * q7v \
        + (D(-1) / D(24)) * q1v * q2v ** 4 * q4v * q6v \
        + (D(-1) / D(48)) * q1v * q2v ** 4 * q5v ** 2 \
        + (D(-1) / D(12)) * q1v * q2v ** 3 * q3v ** 2 * q6v \
        + (D(-1) / D(6)) * q1v * q2v ** 3 * q3v * q4v * q5v \
        + (D(-1) / D(36)) * q1v * q2v ** 3 * q4v ** 3 \
        + (D(-1) / D(12)) * q1v * q2v ** 2 * q3v ** 3 * q5v \
        + (D(-1) / D(8)) * q1v * q2v ** 2 * q3v ** 2 * q4v ** 2 \
        + (D(-1) / D(24)) * q1v * q2v * q3v ** 4 * q4v \
        + (D(-1) / D(720)) * q1v * q3v ** 6 \
        + (D(-1) / D(720)) * q2v ** 6 * q7v \
        + (D(-1) / D(120)) * q2v ** 5 * q3v * q6v \
        + (D(-1) / D(120)) * q2v ** 5 * q4v * q5v \
        + (D(-1) / D(48)) * q2v ** 4 * q3v ** 2 * q5v \
        + (D(-1) / D(48)) * q2v ** 4 * q3v * q4v ** 2 \
        + (D(-1) / D(36)) * q2v ** 3 * q3v ** 3 * q4v \
        + (D(-1) / D(240)) * q2v ** 2 * q3v ** 5 \
        + (D(1) / D(40320)) * q1v ** 8 * q11v \
        + (D(1) / D(5040)) * q1v ** 7 * q2v * q10v \
        + (D(1) / D(5040)) * q1v ** 7 * q3v * q9v \
        + (D(1) / D(5040)) * q1v ** 7 * q4v * q8v \
        + (D(1) / D(5040)) * q1v ** 7 * q5v * q7v \
        + (D(1) / D(10080)) * q1v ** 7 * q6v ** 2 \
        + (D(1) / D(1440)) * q1v ** 6 * q2v ** 2 * q9v \
        + (D(1) / D(720)) * q1v ** 6 * q2v * q3v * q8v \
        + (D(1) / D(720)) * q1v ** 6 * q2v * q4v * q7v \
        + (D(1) / D(720)) * q1v ** 6 * q2v * q5v * q6v \
        + (D(1) / D(1440)) * q1v ** 6 * q3v ** 2 * q7v \
        + (D(1) / D(720)) * q1v ** 6 * q3v * q4v * q6v \
        + (D(1) / D(1440)) * q1v ** 6 * q3v * q5v ** 2 \
        + (D(1) / D(1440)) * q1v ** 6 * q4v ** 2 * q5v \
        + (D(1) / D(720)) * q1v ** 5 * q2v ** 3 * q8v \
        + (D(1) / D(240)) * q1v ** 5 * q2v ** 2 * q3v * q7v \
        + (D(1) / D(240)) * q1v ** 5 * q2v ** 2 * q4v * q6v \
        + (D(1) / D(480)) * q1v ** 5 * q2v ** 2 * q5v ** 2 \
        + (D(1) / D(240)) * q1v ** 5 * q2v * q3v ** 2 * q6v \
        + (D(1) / D(120)) * q1v ** 5 * q2v * q3v * q4v * q5v \
        + (D(1) / D(720)) * q1v ** 5 * q2v * q4v ** 3 \
        + (D(1) / D(720)) * q1v ** 5 * q3v ** 3 * q5v \
        + (D(1) / D(480)) * q1v ** 5 * q3v ** 2 * q4v ** 2 \
        + (D(1) / D(576)) * q1v ** 4 * q2v ** 4 * q7v \
        + (D(1) / D(144)) * q1v ** 4 * q2v ** 3 * q3v * q6v \
        + (D(1) / D(144)) * q1v ** 4 * q2v ** 3 * q4v * q5v \
        + (D(1) / D(96)) * q1v ** 4 * q2v ** 2 * q3v ** 2 * q5v \
        + (D(1) / D(96)) * q1v ** 4 * q2v ** 2 * q3v * q4v ** 2 \
        + (D(1) / D(144)) * q1v ** 4 * q2v * q3v ** 3 * q4v \
        + (D(1) / D(2880)) * q1v ** 4 * q3v ** 5 \
        + (D(1) / D(720)) * q1v ** 3 * q2v ** 5 * q6v \
        + (D(1) / D(144)) * q1v ** 3 * q2v ** 4 * q3v * q5v \
        + (D(1) / D(288)) * q1v ** 3 * q2v ** 4 * q4v ** 2 \
        + (D(1) / D(72)) * q1v ** 3 * q2v ** 3 * q3v ** 2 * q4v \
        + (D(1) / D(288)) * q1v ** 3 * q2v ** 2 * q3v ** 4 \
        + (D(1) / D(1440)) * q1v ** 2 * q2v ** 6 * q5v \
        + (D(1) / D(240)) * q1v ** 2 * q2v ** 5 * q3v * q4v \
        + (D(1) / D(288)) * q1v ** 2 * q2v ** 4 * q3v ** 3 \
        + (D(1) / D(5040)) * q1v * q2v ** 7 * q4v \
        + (D(1) / D(1440)) * q1v * q2v ** 6 * q3v ** 2 \
        + (D(1) / D(40320)) * q2v ** 8 * q3v \
        + (D(-1) / D(3628800)) * q1v ** 10 * q9v \
        + (D(-1) / D(362880)) * q1v ** 9 * q2v * q8v \
        + (D(-1) / D(362880)) * q1v ** 9 * q3v * q7v \
        + (D(-1) / D(362880)) * q1v ** 9 * q4v * q6v \
        + (D(-1) / D(725760)) * q1v ** 9 * q5v ** 2 \
        + (D(-1) / D(80640)) * q1v ** 8 * q2v ** 2 * q7v \
        + (D(-1) / D(40320)) * q1v ** 8 * q2v * q3v * q6v \
        + (D(-1) / D(40320)) * q1v ** 8 * q2v * q4v * q5v \
        + (D(-1) / D(80640)) * q1v ** 8 * q3v ** 2 * q5v \
        + (D(-1) / D(80640)) * q1v ** 8 * q3v * q4v ** 2 \
        + (D(-1) / D(30240)) * q1v ** 7 * q2v ** 3 * q6v \
        + (D(-1) / D(10080)) * q1v ** 7 * q2v ** 2 * q3v * q5v \
        + (D(-1) / D(20160)) * q1v ** 7 * q2v ** 2 * q4v ** 2 \
        + (D(-1) / D(10080)) * q1v ** 7 * q2v * q3v ** 2 * q4v \
        + (D(-1) / D(120960)) * q1v ** 7 * q3v ** 4 \
        + (D(-1) / D(17280)) * q1v ** 6 * q2v ** 4 * q5v \
        + (D(-1) / D(4320)) * q1v ** 6 * q2v ** 3 * q3v * q4v \
        + (D(-1) / D(8640)) * q1v ** 6 * q2v ** 2 * q3v ** 3 \
        + (D(-1) / D(14400)) * q1v ** 5 * q2v ** 5 * q4v \
        + (D(-1) / D(5760)) * q1v ** 5 * q2v ** 4 * q3v ** 2 \
        + (D(-1) / D(17280)) * q1v ** 4 * q2v ** 6 * q3v \
        + (D(-1) / D(241920)) * q1v ** 3 * q2v ** 8 \
        + (D(1) / D(479001600)) * q1v ** 12 * q7v \
        + (D(1) / D(39916800)) * q1v ** 11 * q2v * q6v \
        + (D(1) / D(39916800)) * q1v ** 11 * q3v * q5v \
        + (D(1) / D(79833600)) * q1v ** 11 * q4v ** 2 \
        + (D(1) / D(7257600)) * q1v ** 10 * q2v ** 2 * q5v \
        + (D(1) / D(3628800)) * q1v ** 10 * q2v * q3v * q4v \
        + (D(1) / D(21772800)) * q1v ** 10 * q3v ** 3 \
        + (D(1) / D(2177280)) * q1v ** 9 * q2v ** 3 * q4v \
        + (D(1) / D(1451520)) * q1v ** 9 * q2v ** 2 * q3v ** 2 \
        + (D(1) / D(967680)) * q1v ** 8 * q2v ** 4 * q3v \
        + (D(1) / D(3628800)) * q1v ** 7 * q2v ** 6 \
        + (D(-1) / D(87178291200)) * q1v ** 14 * q5v \
        + (D(-1) / D(6227020800)) * q1v ** 13 * q2v * q4v \
        + (D(-1) / D(12454041600)) * q1v ** 13 * q3v ** 2 \
        + (D(-1) / D(958003200)) * q1v ** 12 * q2v ** 2 * q3v \
        + (D(-1) / D(958003200)) * q1v ** 11 * q2v ** 4 \
        + (D(1) / D(20922789888000)) * q1v ** 16 * q3v \
        + (D(1) / D(2615348736000)) * q1v ** 15 * q2v ** 2 \
        + (D(-1) / D(121645100408832000)) * q1v ** 19
        )
    E = SQ2 * half * (
        (
        (D(-1)) * r1v * r18v \
        + (D(-1)) * r2v * r17v \
        + (D(-1)) * r3v * r16v \
        + (D(-1)) * r4v * r15v \
        + (D(-1)) * r5v * r14v \
        + (D(-1)) * r6v * r13v \
        + (D(-1)) * r7v * r12v \
        + (D(-1)) * r8v * r11v \
        + (D(-1)) * r9v * r10v \
        + (D(1) / D(6)) * r1v ** 3 * r16v \
        + (D(1) / D(2)) * r1v ** 2 * r2v * r15v \
        + (D(1) / D(2)) * r1v ** 2 * r3v * r14v \
        + (D(1) / D(2)) * r1v ** 2 * r4v * r13v \
        + (D(1) / D(2)) * r1v ** 2 * r5v * r12v \
        + (D(1) / D(2)) * r1v ** 2 * r6v * r11v \
        + (D(1) / D(2)) * r1v ** 2 * r7v * r10v \
        + (D(1) / D(2)) * r1v ** 2 * r8v * r9v \
        + (D(1) / D(2)) * r1v * r2v ** 2 * r14v \
        + (D(1)) * r1v * r2v * r3v * r13v \
        + (D(1)) * r1v * r2v * r4v * r12v \
        + (D(1)) * r1v * r2v * r5v * r11v \
        + (D(1)) * r1v * r2v * r6v * r10v \
        + (D(1)) * r1v * r2v * r7v * r9v \
        + (D(1) / D(2)) * r1v * r2v * r8v ** 2 \
        + (D(1) / D(2)) * r1v * r3v ** 2 * r12v \
        + (D(1)) * r1v * r3v * r4v * r11v \
        + (D(1)) * r1v * r3v * r5v * r10v \
        + (D(1)) * r1v * r3v * r6v * r9v \
        + (D(1)) * r1v * r3v * r7v * r8v \
        + (D(1) / D(2)) * r1v * r4v ** 2 * r10v \
        + (D(1)) * r1v * r4v * r5v * r9v \
        + (D(1)) * r1v * r4v * r6v * r8v \
        + (D(1) / D(2)) * r1v * r4v * r7v ** 2 \
        + (D(1) / D(2)) * r1v * r5v ** 2 * r8v \
        + (D(1)) * r1v * r5v * r6v * r7v \
        + (D(1) / D(6)) * r1v * r6v ** 3 \
        + (D(1) / D(6)) * r2v ** 3 * r13v \
        + (D(1) / D(2)) * r2v ** 2 * r3v * r12v \
        + (D(1) / D(2)) * r2v ** 2 * r4v * r11v \
        + (D(1) / D(2)) * r2v ** 2 * r5v * r10v \
        + (D(1) / D(2)) * r2v ** 2 * r6v * r9v \
        + (D(1) / D(2)) * r2v ** 2 * r7v * r8v \
        + (D(1) / D(2)) * r2v * r3v ** 2 * r11v \
        + (D(1)) * r2v * r3v * r4v * r10v \
        + (D(1)) * r2v * r3v * r5v * r9v \
        + (D(1)) * r2v * r3v * r6v * r8v \
        + (D(1) / D(2)) * r2v * r3v * r7v ** 2 \
        + (D(1) / D(2)) * r2v * r4v ** 2 * r9v \
        + (D(1)) * r2v * r4v * r5v * r8v \
        + (D(1)) * r2v * r4v * r6v * r7v \
        + (D(1) / D(2)) * r2v * r5v ** 2 * r7v \
        + (D(1) / D(2)) * r2v * r5v * r6v ** 2 \
        + (D(1) / D(6)) * r3v ** 3 * r10v \
        + (D(1) / D(2)) * r3v ** 2 * r4v * r9v \
        + (D(1) / D(2)) * r3v ** 2 * r5v * r8v \
        + (D(1) / D(2)) * r3v ** 2 * r6v * r7v \
        + (D(1) / D(2)) * r3v * r4v ** 2 * r8v \
        + (D(1)) * r3v * r4v * r5v * r7v \
        + (D(1) / D(2)) * r3v * r4v * r6v ** 2 \
        + (D(1) / D(2)) * r3v * r5v ** 2 * r6v \
        + (D(1) / D(6)) * r4v ** 3 * r7v \
        + (D(1) / D(2)) * r4v ** 2 * r5v * r6v \
        + (D(1) / D(6)) * r4v * r5v ** 3 \
        + (D(-1) / D(120)) * r1v ** 5 * r14v \
        + (D(-1) / D(24)) * r1v ** 4 * r2v * r13v \
        + (D(-1) / D(24)) * r1v ** 4 * r3v * r12v \
        + (D(-1) / D(24)) * r1v ** 4 * r4v * r11v \
        + (D(-1) / D(24)) * r1v ** 4 * r5v * r10v \
        + (D(-1) / D(24)) * r1v ** 4 * r6v * r9v \
        + (D(-1) / D(24)) * r1v ** 4 * r7v * r8v \
        + (D(-1) / D(12)) * r1v ** 3 * r2v ** 2 * r12v \
        + (D(-1) / D(6)) * r1v ** 3 * r2v * r3v * r11v \
        + (D(-1) / D(6)) * r1v ** 3 * r2v * r4v * r10v \
        + (D(-1) / D(6)) * r1v ** 3 * r2v * r5v * r9v \
        + (D(-1) / D(6)) * r1v ** 3 * r2v * r6v * r8v \
        + (D(-1) / D(12)) * r1v ** 3 * r2v * r7v ** 2 \
        + (D(-1) / D(12)) * r1v ** 3 * r3v ** 2 * r10v \
        + (D(-1) / D(6)) * r1v ** 3 * r3v * r4v * r9v \
        + (D(-1) / D(6)) * r1v ** 3 * r3v * r5v * r8v \
        + (D(-1) / D(6)) * r1v ** 3 * r3v * r6v * r7v \
        + (D(-1) / D(12)) * r1v ** 3 * r4v ** 2 * r8v \
        + (D(-1) / D(6)) * r1v ** 3 * r4v * r5v * r7v \
        + (D(-1) / D(12)) * r1v ** 3 * r4v * r6v ** 2 \
        + (D(-1) / D(12)) * r1v ** 3 * r5v ** 2 * r6v \
        + (D(-1) / D(12)) * r1v ** 2 * r2v ** 3 * r11v \
        + (D(-1) / D(4)) * r1v ** 2 * r2v ** 2 * r3v * r10v \
        + (D(-1) / D(4)) * r1v ** 2 * r2v ** 2 * r4v * r9v \
        + (D(-1) / D(4)) * r1v ** 2 * r2v ** 2 * r5v * r8v \
        + (D(-1) / D(4)) * r1v ** 2 * r2v ** 2 * r6v * r7v \
        + (D(-1) / D(4)) * r1v ** 2 * r2v * r3v ** 2 * r9v \
        + (D(-1) / D(2)) * r1v ** 2 * r2v * r3v * r4v * r8v \
        + (D(-1) / D(2)) * r1v ** 2 * r2v * r3v * r5v * r7v \
        + (D(-1) / D(4)) * r1v ** 2 * r2v * r3v * r6v ** 2 \
        + (D(-1) / D(4)) * r1v ** 2 * r2v * r4v ** 2 * r7v \
        + (D(-1) / D(2)) * r1v ** 2 * r2v * r4v * r5v * r6v \
        + (D(-1) / D(12)) * r1v ** 2 * r2v * r5v ** 3 \
        + (D(-1) / D(12)) * r1v ** 2 * r3v ** 3 * r8v \
        + (D(-1) / D(4)) * r1v ** 2 * r3v ** 2 * r4v * r7v \
        + (D(-1) / D(4)) * r1v ** 2 * r3v ** 2 * r5v * r6v \
        + (D(-1) / D(4)) * r1v ** 2 * r3v * r4v ** 2 * r6v \
        + (D(-1) / D(4)) * r1v ** 2 * r3v * r4v * r5v ** 2 \
        + (D(-1) / D(12)) * r1v ** 2 * r4v ** 3 * r5v \
        + (D(-1) / D(24)) * r1v * r2v ** 4 * r10v \
        + (D(-1) / D(6)) * r1v * r2v ** 3 * r3v * r9v \
        + (D(-1) / D(6)) * r1v * r2v ** 3 * r4v * r8v \
        + (D(-1) / D(6)) * r1v * r2v ** 3 * r5v * r7v \
        + (D(-1) / D(12)) * r1v * r2v ** 3 * r6v ** 2 \
        + (D(-1) / D(4)) * r1v * r2v ** 2 * r3v ** 2 * r8v \
        + (D(-1) / D(2)) * r1v * r2v ** 2 * r3v * r4v * r7v \
        + (D(-1) / D(2)) * r1v * r2v ** 2 * r3v * r5v * r6v \
        + (D(-1) / D(4)) * r1v * r2v ** 2 * r4v ** 2 * r6v \
        + (D(-1) / D(4)) * r1v * r2v ** 2 * r4v * r5v ** 2 \
        + (D(-1) / D(6)) * r1v * r2v * r3v ** 3 * r7v \
        + (D(-1) / D(2)) * r1v * r2v * r3v ** 2 * r4v * r6v \
        + (D(-1) / D(4)) * r1v * r2v * r3v ** 2 * r5v ** 2 \
        + (D(-1) / D(2)) * r1v * r2v * r3v * r4v ** 2 * r5v \
        + (D(-1) / D(24)) * r1v * r2v * r4v ** 4 \
        + (D(-1) / D(24)) * r1v * r3v ** 4 * r6v \
        + (D(-1) / D(6)) * r1v * r3v ** 3 * r4v * r5v \
        + (D(-1) / D(12)) * r1v * r3v ** 2 * r4v ** 3 \
        + (D(-1) / D(120)) * r2v ** 5 * r9v \
        + (D(-1) / D(24)) * r2v ** 4 * r3v * r8v \
        + (D(-1) / D(24)) * r2v ** 4 * r4v * r7v \
        + (D(-1) / D(24)) * r2v ** 4 * r5v * r6v \
        + (D(-1) / D(12)) * r2v ** 3 * r3v ** 2 * r7v \
        + (D(-1) / D(6)) * r2v ** 3 * r3v * r4v * r6v \
        + (D(-1) / D(12)) * r2v ** 3 * r3v * r5v ** 2 \
        + (D(-1) / D(12)) * r2v ** 3 * r4v ** 2 * r5v \
        + (D(-1) / D(12)) * r2v ** 2 * r3v ** 3 * r6v \
        + (D(-1) / D(4)) * r2v ** 2 * r3v ** 2 * r4v * r5v \
        + (D(-1) / D(12)) * r2v ** 2 * r3v * r4v ** 3 \
        + (D(-1) / D(24)) * r2v * r3v ** 4 * r5v \
        + (D(-1) / D(12)) * r2v * r3v ** 3 * r4v ** 2 \
        + (D(-1) / D(120)) * r3v ** 5 * r4v \
        + (D(1) / D(5040)) * r1v ** 7 * r12v \
        + (D(1) / D(720)) * r1v ** 6 * r2v * r11v \
        + (D(1) / D(720)) * r1v ** 6 * r3v * r10v \
        + (D(1) / D(720)) * r1v ** 6 * r4v * r9v \
        + (D(1) / D(720)) * r1v ** 6 * r5v * r8v \
        + (D(1) / D(720)) * r1v ** 6 * r6v * r7v \
        + (D(1) / D(240)) * r1v ** 5 * r2v ** 2 * r10v \
        + (D(1) / D(120)) * r1v ** 5 * r2v * r3v * r9v \
        + (D(1) / D(120)) * r1v ** 5 * r2v * r4v * r8v \
        + (D(1) / D(120)) * r1v ** 5 * r2v * r5v * r7v \
        + (D(1) / D(240)) * r1v ** 5 * r2v * r6v ** 2 \
        + (D(1) / D(240)) * r1v ** 5 * r3v ** 2 * r8v \
        + (D(1) / D(120)) * r1v ** 5 * r3v * r4v * r7v \
        + (D(1) / D(120)) * r1v ** 5 * r3v * r5v * r6v \
        + (D(1) / D(240)) * r1v ** 5 * r4v ** 2 * r6v \
        + (D(1) / D(240)) * r1v ** 5 * r4v * r5v ** 2 \
        + (D(1) / D(144)) * r1v ** 4 * r2v ** 3 * r9v \
        + (D(1) / D(48)) * r1v ** 4 * r2v ** 2 * r3v * r8v \
        + (D(1) / D(48)) * r1v ** 4 * r2v ** 2 * r4v * r7v \
        + (D(1) / D(48)) * r1v ** 4 * r2v ** 2 * r5v * r6v \
        + (D(1) / D(48)) * r1v ** 4 * r2v * r3v ** 2 * r7v \
        + (D(1) / D(24)) * r1v ** 4 * r2v * r3v * r4v * r6v \
        + (D(1) / D(48)) * r1v ** 4 * r2v * r3v * r5v ** 2 \
        + (D(1) / D(48)) * r1v ** 4 * r2v * r4v ** 2 * r5v \
        + (D(1) / D(144)) * r1v ** 4 * r3v ** 3 * r6v \
        + (D(1) / D(48)) * r1v ** 4 * r3v ** 2 * r4v * r5v \
        + (D(1) / D(144)) * r1v ** 4 * r3v * r4v ** 3 \
        + (D(1) / D(144)) * r1v ** 3 * r2v ** 4 * r8v \
        + (D(1) / D(36)) * r1v ** 3 * r2v ** 3 * r3v * r7v \
        + (D(1) / D(36)) * r1v ** 3 * r2v ** 3 * r4v * r6v \
        + (D(1) / D(72)) * r1v ** 3 * r2v ** 3 * r5v ** 2 \
        + (D(1) / D(24)) * r1v ** 3 * r2v ** 2 * r3v ** 2 * r6v \
        + (D(1) / D(12)) * r1v ** 3 * r2v ** 2 * r3v * r4v * r5v \
        + (D(1) / D(72)) * r1v ** 3 * r2v ** 2 * r4v ** 3 \
        + (D(1) / D(36)) * r1v ** 3 * r2v * r3v ** 3 * r5v \
        + (D(1) / D(24)) * r1v ** 3 * r2v * r3v ** 2 * r4v ** 2 \
        + (D(1) / D(144)) * r1v ** 3 * r3v ** 4 * r4v \
        + (D(1) / D(240)) * r1v ** 2 * r2v ** 5 * r7v \
        + (D(1) / D(48)) * r1v ** 2 * r2v ** 4 * r3v * r6v \
        + (D(1) / D(48)) * r1v ** 2 * r2v ** 4 * r4v * r5v \
        + (D(1) / D(24)) * r1v ** 2 * r2v ** 3 * r3v ** 2 * r5v \
        + (D(1) / D(24)) * r1v ** 2 * r2v ** 3 * r3v * r4v ** 2 \
        + (D(1) / D(24)) * r1v ** 2 * r2v ** 2 * r3v ** 3 * r4v \
        + (D(1) / D(240)) * r1v ** 2 * r2v * r3v ** 5 \
        + (D(1) / D(720)) * r1v * r2v ** 6 * r6v \
        + (D(1) / D(120)) * r1v * r2v ** 5 * r3v * r5v \
        + (D(1) / D(240)) * r1v * r2v ** 5 * r4v ** 2 \
        + (D(1) / D(48)) * r1v * r2v ** 4 * r3v ** 2 * r4v \
        + (D(1) / D(144)) * r1v * r2v ** 3 * r3v ** 4 \
        + (D(1) / D(5040)) * r2v ** 7 * r5v \
        + (D(1) / D(720)) * r2v ** 6 * r3v * r4v \
        + (D(1) / D(720)) * r2v ** 5 * r3v ** 3 \
        + (D(-1) / D(362880)) * r1v ** 9 * r10v \
        + (D(-1) / D(40320)) * r1v ** 8 * r2v * r9v \
        + (D(-1) / D(40320)) * r1v ** 8 * r3v * r8v \
        + (D(-1) / D(40320)) * r1v ** 8 * r4v * r7v \
        + (D(-1) / D(40320)) * r1v ** 8 * r5v * r6v \
        + (D(-1) / D(10080)) * r1v ** 7 * r2v ** 2 * r8v \
        + (D(-1) / D(5040)) * r1v ** 7 * r2v * r3v * r7v \
        + (D(-1) / D(5040)) * r1v ** 7 * r2v * r4v * r6v \
        + (D(-1) / D(10080)) * r1v ** 7 * r2v * r5v ** 2 \
        + (D(-1) / D(10080)) * r1v ** 7 * r3v ** 2 * r6v \
        + (D(-1) / D(5040)) * r1v ** 7 * r3v * r4v * r5v \
        + (D(-1) / D(30240)) * r1v ** 7 * r4v ** 3 \
        + (D(-1) / D(4320)) * r1v ** 6 * r2v ** 3 * r7v \
        + (D(-1) / D(1440)) * r1v ** 6 * r2v ** 2 * r3v * r6v \
        + (D(-1) / D(1440)) * r1v ** 6 * r2v ** 2 * r4v * r5v \
        + (D(-1) / D(1440)) * r1v ** 6 * r2v * r3v ** 2 * r5v \
        + (D(-1) / D(1440)) * r1v ** 6 * r2v * r3v * r4v ** 2 \
        + (D(-1) / D(4320)) * r1v ** 6 * r3v ** 3 * r4v \
        + (D(-1) / D(2880)) * r1v ** 5 * r2v ** 4 * r6v \
        + (D(-1) / D(720)) * r1v ** 5 * r2v ** 3 * r3v * r5v \
        + (D(-1) / D(1440)) * r1v ** 5 * r2v ** 3 * r4v ** 2 \
        + (D(-1) / D(480)) * r1v ** 5 * r2v ** 2 * r3v ** 2 * r4v \
        + (D(-1) / D(2880)) * r1v ** 5 * r2v * r3v ** 4 \
        + (D(-1) / D(2880)) * r1v ** 4 * r2v ** 5 * r5v \
        + (D(-1) / D(576)) * r1v ** 4 * r2v ** 4 * r3v * r4v \
        + (D(-1) / D(864)) * r1v ** 4 * r2v ** 3 * r3v ** 3 \
        + (D(-1) / D(4320)) * r1v ** 3 * r2v ** 6 * r4v \
        + (D(-1) / D(1440)) * r1v ** 3 * r2v ** 5 * r3v ** 2 \
        + (D(-1) / D(10080)) * r1v ** 2 * r2v ** 7 * r3v \
        + (D(-1) / D(362880)) * r1v * r2v ** 9 \
        + (D(1) / D(39916800)) * r1v ** 11 * r8v \
        + (D(1) / D(3628800)) * r1v ** 10 * r2v * r7v \
        + (D(1) / D(3628800)) * r1v ** 10 * r3v * r6v \
        + (D(1) / D(3628800)) * r1v ** 10 * r4v * r5v \
        + (D(1) / D(725760)) * r1v ** 9 * r2v ** 2 * r6v \
        + (D(1) / D(362880)) * r1v ** 9 * r2v * r3v * r5v \
        + (D(1) / D(725760)) * r1v ** 9 * r2v * r4v ** 2 \
        + (D(1) / D(725760)) * r1v ** 9 * r3v ** 2 * r4v \
        + (D(1) / D(241920)) * r1v ** 8 * r2v ** 3 * r5v \
        + (D(1) / D(80640)) * r1v ** 8 * r2v ** 2 * r3v * r4v \
        + (D(1) / D(241920)) * r1v ** 8 * r2v * r3v ** 3 \
        + (D(1) / D(120960)) * r1v ** 7 * r2v ** 4 * r4v \
        + (D(1) / D(60480)) * r1v ** 7 * r2v ** 3 * r3v ** 2 \
        + (D(1) / D(86400)) * r1v ** 6 * r2v ** 5 * r3v \
        + (D(1) / D(604800)) * r1v ** 5 * r2v ** 7 \
        + (D(-1) / D(6227020800)) * r1v ** 13 * r6v \
        + (D(-1) / D(479001600)) * r1v ** 12 * r2v * r5v \
        + (D(-1) / D(479001600)) * r1v ** 12 * r3v * r4v \
        + (D(-1) / D(79833600)) * r1v ** 11 * r2v ** 2 * r4v \
        + (D(-1) / D(79833600)) * r1v ** 11 * r2v * r3v ** 2 \
        + (D(-1) / D(21772800)) * r1v ** 10 * r2v ** 3 * r3v \
        + (D(-1) / D(43545600)) * r1v ** 9 * r2v ** 5 \
        + (D(1) / D(1307674368000)) * r1v ** 15 * r4v \
        + (D(1) / D(87178291200)) * r1v ** 14 * r2v * r3v \
        + (D(1) / D(37362124800)) * r1v ** 13 * r2v ** 3 \
        + (D(-1) / D(355687428096000)) * r1v ** 17 * r2v
        ) \
        + (
        r19v \
        + (D(-1) / D(2)) * r1v ** 2 * r17v \
        + (D(-1)) * r1v * r2v * r16v \
        + (D(-1)) * r1v * r3v * r15v \
        + (D(-1)) * r1v * r4v * r14v \
        + (D(-1)) * r1v * r5v * r13v \
        + (D(-1)) * r1v * r6v * r12v \
        + (D(-1)) * r1v * r7v * r11v \
        + (D(-1)) * r1v * r8v * r10v \
        + (D(-1) / D(2)) * r1v * r9v ** 2 \
        + (D(-1) / D(2)) * r2v ** 2 * r15v \
        + (D(-1)) * r2v * r3v * r14v \
        + (D(-1)) * r2v * r4v * r13v \
        + (D(-1)) * r2v * r5v * r12v \
        + (D(-1)) * r2v * r6v * r11v \
        + (D(-1)) * r2v * r7v * r10v \
        + (D(-1)) * r2v * r8v * r9v \
        + (D(-1) / D(2)) * r3v ** 2 * r13v \
        + (D(-1)) * r3v * r4v * r12v \
        + (D(-1)) * r3v * r5v * r11v \
        + (D(-1)) * r3v * r6v * r10v \
        + (D(-1)) * r3v * r7v * r9v \
        + (D(-1) / D(2)) * r3v * r8v ** 2 \
        + (D(-1) / D(2)) * r4v ** 2 * r11v \
        + (D(-1)) * r4v * r5v * r10v \
        + (D(-1)) * r4v * r6v * r9v \
        + (D(-1)) * r4v * r7v * r8v \
        + (D(-1) / D(2)) * r5v ** 2 * r9v \
        + (D(-1)) * r5v * r6v * r8v \
        + (D(-1) / D(2)) * r5v * r7v ** 2 \
        + (D(-1) / D(2)) * r6v ** 2 * r7v \
        + (D(1) / D(24)) * r1v ** 4 * r15v \
        + (D(1) / D(6)) * r1v ** 3 * r2v * r14v \
        + (D(1) / D(6)) * r1v ** 3 * r3v * r13v \
        + (D(1) / D(6)) * r1v ** 3 * r4v * r12v \
        + (D(1) / D(6)) * r1v ** 3 * r5v * r11v \
        + (D(1) / D(6)) * r1v ** 3 * r6v * r10v \
        + (D(1) / D(6)) * r1v ** 3 * r7v * r9v \
        + (D(1) / D(12)) * r1v ** 3 * r8v ** 2 \
        + (D(1) / D(4)) * r1v ** 2 * r2v ** 2 * r13v \
        + (D(1) / D(2)) * r1v ** 2 * r2v * r3v * r12v \
        + (D(1) / D(2)) * r1v ** 2 * r2v * r4v * r11v \
        + (D(1) / D(2)) * r1v ** 2 * r2v * r5v * r10v \
        + (D(1) / D(2)) * r1v ** 2 * r2v * r6v * r9v \
        + (D(1) / D(2)) * r1v ** 2 * r2v * r7v * r8v \
        + (D(1) / D(4)) * r1v ** 2 * r3v ** 2 * r11v \
        + (D(1) / D(2)) * r1v ** 2 * r3v * r4v * r10v \
        + (D(1) / D(2)) * r1v ** 2 * r3v * r5v * r9v \
        + (D(1) / D(2)) * r1v ** 2 * r3v * r6v * r8v \
        + (D(1) / D(4)) * r1v ** 2 * r3v * r7v ** 2 \
        + (D(1) / D(4)) * r1v ** 2 * r4v ** 2 * r9v \
        + (D(1) / D(2)) * r1v ** 2 * r4v * r5v * r8v \
        + (D(1) / D(2)) * r1v ** 2 * r4v * r6v * r7v \
        + (D(1) / D(4)) * r1v ** 2 * r5v ** 2 * r7v \
        + (D(1) / D(4)) * r1v ** 2 * r5v * r6v ** 2 \
        + (D(1) / D(6)) * r1v * r2v ** 3 * r12v \
        + (D(1) / D(2)) * r1v * r2v ** 2 * r3v * r11v \
        + (D(1) / D(2)) * r1v * r2v ** 2 * r4v * r10v \
        + (D(1) / D(2)) * r1v * r2v ** 2 * r5v * r9v \
        + (D(1) / D(2)) * r1v * r2v ** 2 * r6v * r8v \
        + (D(1) / D(4)) * r1v * r2v ** 2 * r7v ** 2 \
        + (D(1) / D(2)) * r1v * r2v * r3v ** 2 * r10v \
        + (D(1)) * r1v * r2v * r3v * r4v * r9v \
        + (D(1)) * r1v * r2v * r3v * r5v * r8v \
        + (D(1)) * r1v * r2v * r3v * r6v * r7v \
        + (D(1) / D(2)) * r1v * r2v * r4v ** 2 * r8v \
        + (D(1)) * r1v * r2v * r4v * r5v * r7v \
        + (D(1) / D(2)) * r1v * r2v * r4v * r6v ** 2 \
        + (D(1) / D(2)) * r1v * r2v * r5v ** 2 * r6v \
        + (D(1) / D(6)) * r1v * r3v ** 3 * r9v \
        + (D(1) / D(2)) * r1v * r3v ** 2 * r4v * r8v \
        + (D(1) / D(2)) * r1v * r3v ** 2 * r5v * r7v \
        + (D(1) / D(4)) * r1v * r3v ** 2 * r6v ** 2 \
        + (D(1) / D(2)) * r1v * r3v * r4v ** 2 * r7v \
        + (D(1)) * r1v * r3v * r4v * r5v * r6v \
        + (D(1) / D(6)) * r1v * r3v * r5v ** 3 \
        + (D(1) / D(6)) * r1v * r4v ** 3 * r6v \
        + (D(1) / D(4)) * r1v * r4v ** 2 * r5v ** 2 \
        + (D(1) / D(24)) * r2v ** 4 * r11v \
        + (D(1) / D(6)) * r2v ** 3 * r3v * r10v \
        + (D(1) / D(6)) * r2v ** 3 * r4v * r9v \
        + (D(1) / D(6)) * r2v ** 3 * r5v * r8v \
        + (D(1) / D(6)) * r2v ** 3 * r6v * r7v \
        + (D(1) / D(4)) * r2v ** 2 * r3v ** 2 * r9v \
        + (D(1) / D(2)) * r2v ** 2 * r3v * r4v * r8v \
        + (D(1) / D(2)) * r2v ** 2 * r3v * r5v * r7v \
        + (D(1) / D(4)) * r2v ** 2 * r3v * r6v ** 2 \
        + (D(1) / D(4)) * r2v ** 2 * r4v ** 2 * r7v \
        + (D(1) / D(2)) * r2v ** 2 * r4v * r5v * r6v \
        + (D(1) / D(12)) * r2v ** 2 * r5v ** 3 \
        + (D(1) / D(6)) * r2v * r3v ** 3 * r8v \
        + (D(1) / D(2)) * r2v * r3v ** 2 * r4v * r7v \
        + (D(1) / D(2)) * r2v * r3v ** 2 * r5v * r6v \
        + (D(1) / D(2)) * r2v * r3v * r4v ** 2 * r6v \
        + (D(1) / D(2)) * r2v * r3v * r4v * r5v ** 2 \
        + (D(1) / D(6)) * r2v * r4v ** 3 * r5v \
        + (D(1) / D(24)) * r3v ** 4 * r7v \
        + (D(1) / D(6)) * r3v ** 3 * r4v * r6v \
        + (D(1) / D(12)) * r3v ** 3 * r5v ** 2 \
        + (D(1) / D(4)) * r3v ** 2 * r4v ** 2 * r5v \
        + (D(1) / D(24)) * r3v * r4v ** 4 \
        + (D(-1) / D(720)) * r1v ** 6 * r13v \
        + (D(-1) / D(120)) * r1v ** 5 * r2v * r12v \
        + (D(-1) / D(120)) * r1v ** 5 * r3v * r11v \
        + (D(-1) / D(120)) * r1v ** 5 * r4v * r10v \
        + (D(-1) / D(120)) * r1v ** 5 * r5v * r9v \
        + (D(-1) / D(120)) * r1v ** 5 * r6v * r8v \
        + (D(-1) / D(240)) * r1v ** 5 * r7v ** 2 \
        + (D(-1) / D(48)) * r1v ** 4 * r2v ** 2 * r11v \
        + (D(-1) / D(24)) * r1v ** 4 * r2v * r3v * r10v \
        + (D(-1) / D(24)) * r1v ** 4 * r2v * r4v * r9v \
        + (D(-1) / D(24)) * r1v ** 4 * r2v * r5v * r8v \
        + (D(-1) / D(24)) * r1v ** 4 * r2v * r6v * r7v \
        + (D(-1) / D(48)) * r1v ** 4 * r3v ** 2 * r9v \
        + (D(-1) / D(24)) * r1v ** 4 * r3v * r4v * r8v \
        + (D(-1) / D(24)) * r1v ** 4 * r3v * r5v * r7v \
        + (D(-1) / D(48)) * r1v ** 4 * r3v * r6v ** 2 \
        + (D(-1) / D(48)) * r1v ** 4 * r4v ** 2 * r7v \
        + (D(-1) / D(24)) * r1v ** 4 * r4v * r5v * r6v \
        + (D(-1) / D(144)) * r1v ** 4 * r5v ** 3 \
        + (D(-1) / D(36)) * r1v ** 3 * r2v ** 3 * r10v \
        + (D(-1) / D(12)) * r1v ** 3 * r2v ** 2 * r3v * r9v \
        + (D(-1) / D(12)) * r1v ** 3 * r2v ** 2 * r4v * r8v \
        + (D(-1) / D(12)) * r1v ** 3 * r2v ** 2 * r5v * r7v \
        + (D(-1) / D(24)) * r1v ** 3 * r2v ** 2 * r6v ** 2 \
        + (D(-1) / D(12)) * r1v ** 3 * r2v * r3v ** 2 * r8v \
        + (D(-1) / D(6)) * r1v ** 3 * r2v * r3v * r4v * r7v \
        + (D(-1) / D(6)) * r1v ** 3 * r2v * r3v * r5v * r6v \
        + (D(-1) / D(12)) * r1v ** 3 * r2v * r4v ** 2 * r6v \
        + (D(-1) / D(12)) * r1v ** 3 * r2v * r4v * r5v ** 2 \
        + (D(-1) / D(36)) * r1v ** 3 * r3v ** 3 * r7v \
        + (D(-1) / D(12)) * r1v ** 3 * r3v ** 2 * r4v * r6v \
        + (D(-1) / D(24)) * r1v ** 3 * r3v ** 2 * r5v ** 2 \
        + (D(-1) / D(12)) * r1v ** 3 * r3v * r4v ** 2 * r5v \
        + (D(-1) / D(144)) * r1v ** 3 * r4v ** 4 \
        + (D(-1) / D(48)) * r1v ** 2 * r2v ** 4 * r9v \
        + (D(-1) / D(12)) * r1v ** 2 * r2v ** 3 * r3v * r8v \
        + (D(-1) / D(12)) * r1v ** 2 * r2v ** 3 * r4v * r7v \
        + (D(-1) / D(12)) * r1v ** 2 * r2v ** 3 * r5v * r6v \
        + (D(-1) / D(8)) * r1v ** 2 * r2v ** 2 * r3v ** 2 * r7v \
        + (D(-1) / D(4)) * r1v ** 2 * r2v ** 2 * r3v * r4v * r6v \
        + (D(-1) / D(8)) * r1v ** 2 * r2v ** 2 * r3v * r5v ** 2 \
        + (D(-1) / D(8)) * r1v ** 2 * r2v ** 2 * r4v ** 2 * r5v \
        + (D(-1) / D(12)) * r1v ** 2 * r2v * r3v ** 3 * r6v \
        + (D(-1) / D(4)) * r1v ** 2 * r2v * r3v ** 2 * r4v * r5v \
        + (D(-1) / D(12)) * r1v ** 2 * r2v * r3v * r4v ** 3 \
        + (D(-1) / D(48)) * r1v ** 2 * r3v ** 4 * r5v \
        + (D(-1) / D(24)) * r1v ** 2 * r3v ** 3 * r4v ** 2 \
        + (D(-1) / D(120)) * r1v * r2v ** 5 * r8v \
        + (D(-1) / D(24)) * r1v * r2v ** 4 * r3v * r7v \
        + (D(-1) / D(24)) * r1v * r2v ** 4 * r4v * r6v \
        + (D(-1) / D(48)) * r1v * r2v ** 4 * r5v ** 2 \
        + (D(-1) / D(12)) * r1v * r2v ** 3 * r3v ** 2 * r6v \
        + (D(-1) / D(6)) * r1v * r2v ** 3 * r3v * r4v * r5v \
        + (D(-1) / D(36)) * r1v * r2v ** 3 * r4v ** 3 \
        + (D(-1) / D(12)) * r1v * r2v ** 2 * r3v ** 3 * r5v \
        + (D(-1) / D(8)) * r1v * r2v ** 2 * r3v ** 2 * r4v ** 2 \
        + (D(-1) / D(24)) * r1v * r2v * r3v ** 4 * r4v \
        + (D(-1) / D(720)) * r1v * r3v ** 6 \
        + (D(-1) / D(720)) * r2v ** 6 * r7v \
        + (D(-1) / D(120)) * r2v ** 5 * r3v * r6v \
        + (D(-1) / D(120)) * r2v ** 5 * r4v * r5v \
        + (D(-1) / D(48)) * r2v ** 4 * r3v ** 2 * r5v \
        + (D(-1) / D(48)) * r2v ** 4 * r3v * r4v ** 2 \
        + (D(-1) / D(36)) * r2v ** 3 * r3v ** 3 * r4v \
        + (D(-1) / D(240)) * r2v ** 2 * r3v ** 5 \
        + (D(1) / D(40320)) * r1v ** 8 * r11v \
        + (D(1) / D(5040)) * r1v ** 7 * r2v * r10v \
        + (D(1) / D(5040)) * r1v ** 7 * r3v * r9v \
        + (D(1) / D(5040)) * r1v ** 7 * r4v * r8v \
        + (D(1) / D(5040)) * r1v ** 7 * r5v * r7v \
        + (D(1) / D(10080)) * r1v ** 7 * r6v ** 2 \
        + (D(1) / D(1440)) * r1v ** 6 * r2v ** 2 * r9v \
        + (D(1) / D(720)) * r1v ** 6 * r2v * r3v * r8v \
        + (D(1) / D(720)) * r1v ** 6 * r2v * r4v * r7v \
        + (D(1) / D(720)) * r1v ** 6 * r2v * r5v * r6v \
        + (D(1) / D(1440)) * r1v ** 6 * r3v ** 2 * r7v \
        + (D(1) / D(720)) * r1v ** 6 * r3v * r4v * r6v \
        + (D(1) / D(1440)) * r1v ** 6 * r3v * r5v ** 2 \
        + (D(1) / D(1440)) * r1v ** 6 * r4v ** 2 * r5v \
        + (D(1) / D(720)) * r1v ** 5 * r2v ** 3 * r8v \
        + (D(1) / D(240)) * r1v ** 5 * r2v ** 2 * r3v * r7v \
        + (D(1) / D(240)) * r1v ** 5 * r2v ** 2 * r4v * r6v \
        + (D(1) / D(480)) * r1v ** 5 * r2v ** 2 * r5v ** 2 \
        + (D(1) / D(240)) * r1v ** 5 * r2v * r3v ** 2 * r6v \
        + (D(1) / D(120)) * r1v ** 5 * r2v * r3v * r4v * r5v \
        + (D(1) / D(720)) * r1v ** 5 * r2v * r4v ** 3 \
        + (D(1) / D(720)) * r1v ** 5 * r3v ** 3 * r5v \
        + (D(1) / D(480)) * r1v ** 5 * r3v ** 2 * r4v ** 2 \
        + (D(1) / D(576)) * r1v ** 4 * r2v ** 4 * r7v \
        + (D(1) / D(144)) * r1v ** 4 * r2v ** 3 * r3v * r6v \
        + (D(1) / D(144)) * r1v ** 4 * r2v ** 3 * r4v * r5v \
        + (D(1) / D(96)) * r1v ** 4 * r2v ** 2 * r3v ** 2 * r5v \
        + (D(1) / D(96)) * r1v ** 4 * r2v ** 2 * r3v * r4v ** 2 \
        + (D(1) / D(144)) * r1v ** 4 * r2v * r3v ** 3 * r4v \
        + (D(1) / D(2880)) * r1v ** 4 * r3v ** 5 \
        + (D(1) / D(720)) * r1v ** 3 * r2v ** 5 * r6v \
        + (D(1) / D(144)) * r1v ** 3 * r2v ** 4 * r3v * r5v \
        + (D(1) / D(288)) * r1v ** 3 * r2v ** 4 * r4v ** 2 \
        + (D(1) / D(72)) * r1v ** 3 * r2v ** 3 * r3v ** 2 * r4v \
        + (D(1) / D(288)) * r1v ** 3 * r2v ** 2 * r3v ** 4 \
        + (D(1) / D(1440)) * r1v ** 2 * r2v ** 6 * r5v \
        + (D(1) / D(240)) * r1v ** 2 * r2v ** 5 * r3v * r4v \
        + (D(1) / D(288)) * r1v ** 2 * r2v ** 4 * r3v ** 3 \
        + (D(1) / D(5040)) * r1v * r2v ** 7 * r4v \
        + (D(1) / D(1440)) * r1v * r2v ** 6 * r3v ** 2 \
        + (D(1) / D(40320)) * r2v ** 8 * r3v \
        + (D(-1) / D(3628800)) * r1v ** 10 * r9v \
        + (D(-1) / D(362880)) * r1v ** 9 * r2v * r8v \
        + (D(-1) / D(362880)) * r1v ** 9 * r3v * r7v \
        + (D(-1) / D(362880)) * r1v ** 9 * r4v * r6v \
        + (D(-1) / D(725760)) * r1v ** 9 * r5v ** 2 \
        + (D(-1) / D(80640)) * r1v ** 8 * r2v ** 2 * r7v \
        + (D(-1) / D(40320)) * r1v ** 8 * r2v * r3v * r6v \
        + (D(-1) / D(40320)) * r1v ** 8 * r2v * r4v * r5v \
        + (D(-1) / D(80640)) * r1v ** 8 * r3v ** 2 * r5v \
        + (D(-1) / D(80640)) * r1v ** 8 * r3v * r4v ** 2 \
        + (D(-1) / D(30240)) * r1v ** 7 * r2v ** 3 * r6v \
        + (D(-1) / D(10080)) * r1v ** 7 * r2v ** 2 * r3v * r5v \
        + (D(-1) / D(20160)) * r1v ** 7 * r2v ** 2 * r4v ** 2 \
        + (D(-1) / D(10080)) * r1v ** 7 * r2v * r3v ** 2 * r4v \
        + (D(-1) / D(120960)) * r1v ** 7 * r3v ** 4 \
        + (D(-1) / D(17280)) * r1v ** 6 * r2v ** 4 * r5v \
        + (D(-1) / D(4320)) * r1v ** 6 * r2v ** 3 * r3v * r4v \
        + (D(-1) / D(8640)) * r1v ** 6 * r2v ** 2 * r3v ** 3 \
        + (D(-1) / D(14400)) * r1v ** 5 * r2v ** 5 * r4v \
        + (D(-1) / D(5760)) * r1v ** 5 * r2v ** 4 * r3v ** 2 \
        + (D(-1) / D(17280)) * r1v ** 4 * r2v ** 6 * r3v \
        + (D(-1) / D(241920)) * r1v ** 3 * r2v ** 8 \
        + (D(1) / D(479001600)) * r1v ** 12 * r7v \
        + (D(1) / D(39916800)) * r1v ** 11 * r2v * r6v \
        + (D(1) / D(39916800)) * r1v ** 11 * r3v * r5v \
        + (D(1) / D(79833600)) * r1v ** 11 * r4v ** 2 \
        + (D(1) / D(7257600)) * r1v ** 10 * r2v ** 2 * r5v \
        + (D(1) / D(3628800)) * r1v ** 10 * r2v * r3v * r4v \
        + (D(1) / D(21772800)) * r1v ** 10 * r3v ** 3 \
        + (D(1) / D(2177280)) * r1v ** 9 * r2v ** 3 * r4v \
        + (D(1) / D(1451520)) * r1v ** 9 * r2v ** 2 * r3v ** 2 \
        + (D(1) / D(967680)) * r1v ** 8 * r2v ** 4 * r3v \
        + (D(1) / D(3628800)) * r1v ** 7 * r2v ** 6 \
        + (D(-1) / D(87178291200)) * r1v ** 14 * r5v \
        + (D(-1) / D(6227020800)) * r1v ** 13 * r2v * r4v \
        + (D(-1) / D(12454041600)) * r1v ** 13 * r3v ** 2 \
        + (D(-1) / D(958003200)) * r1v ** 12 * r2v ** 2 * r3v \
        + (D(-1) / D(958003200)) * r1v ** 11 * r2v ** 4 \
        + (D(1) / D(20922789888000)) * r1v ** 16 * r3v \
        + (D(1) / D(2615348736000)) * r1v ** 15 * r2v ** 2 \
        + (D(-1) / D(121645100408832000)) * r1v ** 19
        )
        ) \
        + 2 * (sinA * Y19 + X1 * Y18 + X2 * Y17 + X3 * Y16 + X4 * Y15
               + X5 * Y14 + X6 * Y13 + X7 * Y12 + X8 * Y11 + X9 * Y10
               + X10 * Y9 + X11 * Y8 + X12 * Y7 + X13 * Y6 + X14 * Y5
               + X15 * Y4 + X16 * Y3 + X17 * Y2 + X18 * Y1 + X19 * sinB)
    return G, H, K, L, M, N, P, Q, R, S, T, U, V, W, X, Y, Z, J, E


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
    P("(1) polynomial path vs closed-form path (G..Z,J,E at b0, b0+-1):")
    ok = True
    for db in (-1, 0, 1):
        b = B0 + db
        Gf, Hf, Kf, Lf, Mf, Nf, Pf, Qf, Rf, Sf, Tf, Uf, Vf, Wf, Xf, Yf, Zf, Jf, Ef = GHKLM(b)
        Gp_, Hp_, Kp_, Lp_, Mp_, Np_, Pp_, Qp_, Rp_, Sp_, Tp_, Up_, Vp_, Wp_, Xp_, Yp_, Zp_, Jp_, Ep_ = (peval(G_poly, b), peval(H_poly, b),
                                       peval(K_poly, b), peval(L_poly, b),
                                       peval(M_poly, b), peval(N_poly, b),
                                       peval(P_poly, b), peval(Q_poly, b),
                                       peval(R_poly, b), peval(S_poly, b),
                                       peval(T_poly, b), peval(U_poly, b),
                                       peval(V_poly, b), peval(W_poly, b),
                                       peval(X_poly, b), peval(Y_poly, b),
                                       peval(Z_poly, b), peval(J_poly, b),
                                       peval(E_poly, b))
        d1 = abs(Gf - Gp_)
        d2 = abs(Hf - Hp_)
        d3 = abs(Kf - Kp_)
        d4 = abs(Lf - Lp_)
        d5 = abs(Mf - Mp_)
        d6 = abs(Nf - Np_)
        d7 = abs(Pf - Pp_)
        d8 = abs(Qf - Qp_)
        d9 = abs(Rf - Rp_)
        d10 = abs(Sf - Sp_)
        d11 = abs(Tf - Tp_)
        d12 = abs(Uf - Up_)
        d13 = abs(Vf - Vp_)
        d14 = abs(Wf - Wp_)
        d15 = abs(Xf - Xp_)
        d16 = abs(Yf - Yp_)
        d17 = abs(Zf - Zp_)
        d18 = abs(Jf - Jp_)
        d19 = abs(Ef - Ep_)
        # relative two-path: 9th..19th-order coeff values reach
        # O(200)/O(1e3)/O(2e4)/O(4e5)/O(8e6)/O(1.6e8)/O(3.2e8)/O(6.4e8)/O(1.3e9)/O(2.6e9)/O(5.2e9)
        # at b0-1, so absolute prec-62 roundoff ~4e-58 there; relative.
        def rdiff(dv, cv):
            m = abs(cv)
            if m > 1:
                return dv / m
            return dv
        ok = ok and max(d1, d2, d3, d4, d5, d6, d7, d8,
                        rdiff(d9, Rf), rdiff(d10, Sf),
                        rdiff(d11, Tf), rdiff(d12, Uf),
                        rdiff(d13, Vf), rdiff(d14, Wf),
                        rdiff(d15, Xf), rdiff(d16, Yf),
                        rdiff(d17, Zf), rdiff(d18, Jf),
                        rdiff(d19, Ef)) < D(10) ** -58
        P(f"    b0{db:+d}: |G diff|={d1:.1E} |H diff|={d2:.1E} |K diff|={d3:.1E}"
          f" |L diff|={d4:.1E} |M diff|={d5:.1E} |N diff|={d6:.1E}"
          f" |P diff|={d7:.1E} |Q diff|={d8:.1E} |R reldiff|={rdiff(d9, Rf):.1E}"
          f" |S reldiff|={rdiff(d10, Sf):.1E} |T reldiff|={rdiff(d11, Tf):.1E}"
          f" |U reldiff|={rdiff(d12, Uf):.1E}"
          f" |V reldiff|={rdiff(d13, Vf):.1E}"
          f" |W reldiff|={rdiff(d14, Wf):.1E}"
          f" |X reldiff|={rdiff(d15, Xf):.1E}"
          f" |Y reldiff|={rdiff(d16, Yf):.1E}"
          f" |Z reldiff|={rdiff(d17, Zf):.1E}"
          f" |J reldiff|={rdiff(d18, Jf):.1E}"
          f" |E reldiff|={rdiff(d19, Ef):.1E}")
    P(f"    two-path agreement: {'PASS' if ok else 'FAIL'}")
    P(f"    G(c0) = {G0:+.2E} (should be ~0)")
    P("")
    P("(2) regression vs K2764..K2788 published 60-digit values:")
    reg = [("L(c0)", L0, K2764_L0), ("H'(c0)", Hc0, K2764_Hc0),
           ("H''(c0)", Hcc0, K2764_Hcc0), ("K'(c0)", Kc0, K2764_Kc0),
           ("e4", E4, K2764_E4),
           ("M(c0)", M0, K2765_M0), ("K''(c0)", Kcc0, K2765_Kcc0),
           ("L'(c0)", Lc0, K2765_Lc0), ("N(c0)", N0, K2765_N0),
           ("K3rd(c0)", Kccc0, K2765_Kccc0), ("L''(c0)", Lcc0, K2765_Lcc0),
           ("M'(c0)", Mc0, K2765_Mc0), ("e5", E5, K2765_E5),
           ("e6", E6, K2765_E6),
           ("P(c0)", P0, K2766_P0), ("L3rd(c0)", Lccc0, K2766_Lccc0),
           ("M''(c0)", Mcc0, K2766_Mcc0), ("N'(c0)", Nc0, K2766_Nc0),
           ("e7", E7, K2766_E7),
           ("Q(c0)", Q0, K2767_Q0), ("L4th(c0)", Lcccc0, K2767_Lcccc0),
           ("M3rd(c0)", Mccc0, K2767_Mccc0), ("N''(c0)", Ncc0, K2767_Ncc0),
           ("P'(c0)", Pc0, K2767_Pc0), ("e8", E8, K2767_E8),
           ("R(c0)", R0, K2768_R0), ("M4th(c0)", Mcccc0, K2768_Mcccc0),
           ("N3rd(c0)", Nccc0, K2768_Nccc0), ("P''(c0)", Pcc0, K2768_Pcc0),
           ("Q'(c0)", Qc0, K2768_Qc0), ("e9", E9, K2768_E9),
           ("S(c0)", S0, K2769_S0), ("M5th(c0)", Mccccc0, K2769_Mccccc0),
           ("N4th(c0)", Ncccc0, K2769_Ncccc0), ("P3rd(c0)", Pccc0, K2769_Pccc0),
           ("Q''(c0)", Qcc0, K2769_Qcc0), ("R'(c0)", Rc0, K2769_Rc0),
           ("e10", E10, K2769_E10),
           ("T(c0)", T0, K2771_T0), ("N5th(c0)", Nccccc0, K2771_Nccccc0),
           ("P4th(c0)", Pcccc0, K2771_Pcccc0), ("Q3rd(c0)", Qccc0, K2771_Qccc0),
           ("R''(c0)", Rcc0, K2771_Rcc0), ("S'(c0)", Sc0, K2771_Sc0),
           ("e11", E11, K2771_E11),
           ("U(c0)", U0, K2772_U0), ("N6th(c0)", Ncccccc0, K2772_Ncccccc0),
           ("P5th(c0)", Pccccc0, K2772_Pccccc0), ("Q4th(c0)", Qcccc0, K2772_Qcccc0),
           ("R3rd(c0)", Rccc0, K2772_Rccc0), ("S''(c0)", Scc0, K2772_Scc0),
           ("T'(c0)", Tc0, K2772_Tc0), ("e12", E12, K2772_E12),
           ("V(c0)", V0, K2773_V0), ("U'(c0)", Uc0, K2773_Uc0),
           ("T''(c0)", Tcc0, K2773_Tcc0), ("S3rd(c0)", Sccc0, K2773_Sccc0),
           ("R4th(c0)", Rcccc0, K2773_Rcccc0), ("Q5th(c0)", Qccccc0, K2773_Qccccc0),
           ("P6th(c0)", Pcccccc0, K2773_Pcccccc0), ("e13", E13, K2773_E13),
           ("W(c0)", W0, K2774_W0), ("V'(c0)", Vc0, K2774_Vc0),
           ("U''(c0)", Ucc0, K2774_Ucc0), ("T3rd(c0)", Tccc0, K2774_Tccc0),
           ("S4th(c0)", Scccc0, K2774_Scccc0), ("R5th(c0)", Rccccc0, K2774_Rccccc0),
           ("Q6th(c0)", Qcccccc0, K2774_Qcccccc0),
           ("P7th(c0)", Pccccccc0, K2774_Pccccccc0), ("e14", E14, K2774_E14),
           ("X(c0)", X0, K2775_X0), ("W'(c0)", Wc0, K2775_Wc0),
           ("V''(c0)", Vcc0, K2775_Vcc0), ("U3rd(c0)", Uccc0, K2775_Uccc0),
           ("T4th(c0)", Tcccc0, K2775_Tcccc0), ("S5th(c0)", Sccccc0, K2775_Sccccc0),
           ("R6th(c0)", Rcccccc0, K2775_Rcccccc0),
           ("Q7th(c0)", Qccccccc0, K2775_Qccccccc0), ("e15", E15, K2775_E15),
           ("Y(c0)", Y0, K2776_Y0), ("X'(c0)", Xc0, K2776_Xc0),
           ("W''(c0)", Wcc0, K2776_Wcc0), ("V3rd(c0)", Vccc0, K2776_Vccc0),
           ("U4th(c0)", Ucccc0, K2776_Ucccc0), ("T5th(c0)", Tccccc0, K2776_Tccccc0),
           ("S6th(c0)", Scccccc0, K2776_Scccccc0),
           ("R7th(c0)", Rccccccc0, K2776_Rccccccc0),
           ("Q8th(c0)", Qcccccccc0, K2776_Qcccccccc0), ("e16", E16, K2776_E16),
           ("Z(c0)", Z0, K2777_Z0), ("Y'(c0)", Yc0, K2777_Yc0),
           ("X''(c0)", Xcc0, K2777_Xcc0), ("W3rd(c0)", Wccc0, K2777_Wccc0),
           ("V4th(c0)", Vcccc0, K2777_Vcccc0), ("U5th(c0)", Uccccc0, K2777_Uccccc0),
           ("T6th(c0)", Tcccccc0, K2777_Tcccccc0),
           ("S7th(c0)", Sccccccc0, K2777_Sccccccc0),
           ("R8th(c0)", Rcccccccc0, K2777_Rcccccccc0), ("e17", E17, K2777_E17),
           ("J(c0)", J0, K2788_J0), ("Z'(c0)", Zc0, K2788_Zc0),
           ("Y''(c0)", Ycc0, K2788_Ycc0), ("X3rd(c0)", Xccc0, K2788_Xccc0),
           ("W4th(c0)", Wcccc0, K2788_Wcccc0), ("V5th(c0)", Vccccc0, K2788_Vccccc0),
           ("U6th(c0)", Ucccccc0, K2788_Ucccccc0),
           ("T7th(c0)", Tccccccc0, K2788_Tccccccc0),
           ("S8th(c0)", Scccccccc0, K2788_Scccccccc0),
           ("R9th(c0)", Rccccccccc0, K2788_Rccccccccc0), ("e18", E18, K2788_E18)]
    allok = True
    for name, mine, pub in reg:
        # published values are str(x)[:55] truncations; compare the same prefix
        ps = str(pub)
        dd = abs(mine - pub)
        pref_ok = str(mine)[:len(ps)] == ps
        allok = allok and pref_ok
        P(f"    {name:8s}: prefix-match = {'PASS' if pref_ok else 'FAIL'}"
          f"  (|full diff| = {dd:.1E}, truncation tail)")
    P(f"    K2764+K2765+K2766+K2767+K2768+K2769+K2771+K2772+K2773+K2774+K2775+K2776+K2777+K2788 regression: {'PASS' if allok else 'FAIL'}")
    P("")
    P("(3) fifth-order residual R6 = (T_lo - F - G/j - H/j^2 - K/j^3 - L/j^4 - M/j^5)*j^6 (O(1) expected):")
    for j in (10 ** 4, 10 ** 5):
        for dc in (-2, 0, 2):
            c = C0 + dc
            b = beta_of(c)
            G, H, K, L, M, N, Pv, Qv, Rv, Sv, Tv, Uv, Vv, Wv, Xv, Yv, Zv, Jv, Ev = GHKLM(b)
            T, Te = tLoX(j, ALPHA * j + c)
            R = (T - F - G / j - H / (j * j) - K / (j ** 3) - L / (j ** 4)
                 - M / (j ** 5)) * j ** 6
            P(f"    j={j} c=c0{dc:+d}: R6 = {float(R):+.6e}")
    P("")
    P("(3b) sixth-order residual R7 = (T_lo - F - G/j - H/j^2 - K/j^3 - L/j^4 - M/j^5 - N/j^6)*j^7 (O(1) expected):")
    for j in (10 ** 4, 10 ** 5):
        for dc in (-2, 0, 2):
            c = C0 + dc
            b = beta_of(c)
            G, H, K, L, M, N, Pv, Qv, Rv, Sv, Tv, Uv, Vv, Wv, Xv, Yv, Zv, Jv, Ev = GHKLM(b)
            T, Te = tLoX(j, ALPHA * j + c)
            R = (T - F - G / j - H / (j * j) - K / (j ** 3) - L / (j ** 4)
                 - M / (j ** 5) - N / (j ** 6)) * j ** 7
            P(f"    j={j} c=c0{dc:+d}: R7 = {float(R):+.6e}")
    P("")
    P("(3c) seventh-order residual R8 = (T_lo - ... - P/j^7)*j^8 (O(1) expected):")
    for j in (10 ** 4, 10 ** 5):
        for dc in (-2, 0, 2):
            c = C0 + dc
            b = beta_of(c)
            G, H, K, L, M, N, Pv, Qv, Rv, Sv, Tv, Uv, Vv, Wv, Xv, Yv, Zv, Jv, Ev = GHKLM(b)
            T, Te = tLoX(j, ALPHA * j + c)
            R = (T - F - G / j - H / (j * j) - K / (j ** 3) - L / (j ** 4)
                 - M / (j ** 5) - N / (j ** 6) - Pv / (j ** 7)) * j ** 8
            P(f"    j={j} c=c0{dc:+d}: R8 = {float(R):+.6e}")
    P("")
    P("(3d) eighth-order residual R9 = (T_lo - ... - Q/j^8)*j^9 (O(1) expected):")
    for j in (10 ** 4, 10 ** 5):
        for dc in (-2, 0, 2):
            c = C0 + dc
            b = beta_of(c)
            G, H, K, L, M, N, Pv, Qv, Rv, Sv, Tv, Uv, Vv, Wv, Xv, Yv, Zv, Jv, Ev = GHKLM(b)
            T, Te = tLoX(j, ALPHA * j + c)
            R = (T - F - G / j - H / (j * j) - K / (j ** 3) - L / (j ** 4)
                 - M / (j ** 5) - N / (j ** 6) - Pv / (j ** 7)
                 - Qv / (j ** 8)) * j ** 9
            P(f"    j={j} c=c0{dc:+d}: R9 = {float(R):+.6e}")
    P("")
    P("(3e) ninth-order residual R10 = (T_lo - ... - R/j^9)*j^10 (O(1) expected):")
    for j in (10 ** 4, 10 ** 5):
        for dc in (-2, 0, 2):
            c = C0 + dc
            b = beta_of(c)
            G, H, K, L, M, N, Pv, Qv, Rv, Sv, Tv, Uv, Vv, Wv, Xv, Yv, Zv, Jv, Ev = GHKLM(b)
            T, Te = tLoX(j, ALPHA * j + c)
            R = (T - F - G / j - H / (j * j) - K / (j ** 3) - L / (j ** 4)
                 - M / (j ** 5) - N / (j ** 6) - Pv / (j ** 7)
                 - Qv / (j ** 8) - Rv / (j ** 9)) * j ** 10
            P(f"    j={j} c=c0{dc:+d}: R10 = {float(R):+.6e}")
    P("")
    P("(3f) tenth-order residual R11 = (T_lo - ... - S/j^10)*j^11 (O(1) expected):")
    for j in (10 ** 4, 10 ** 5):
        for dc in (-2, 0, 2):
            c = C0 + dc
            b = beta_of(c)
            G, H, K, L, M, N, Pv, Qv, Rv, Sv, Tv, Uv, Vv, Wv, Xv, Yv, Zv, Jv, Ev = GHKLM(b)
            T, Te = tLoX(j, ALPHA * j + c)
            R = (T - F - G / j - H / (j * j) - K / (j ** 3) - L / (j ** 4)
                 - M / (j ** 5) - N / (j ** 6) - Pv / (j ** 7)
                 - Qv / (j ** 8) - Rv / (j ** 9) - Sv / (j ** 10)) * j ** 11
            P(f"    j={j} c=c0{dc:+d}: R11 = {float(R):+.6e}")
    P("")
    P("(3g) eleventh-order residual R12 = (T_lo - ... - T/j^11)*j^12 (O(1) expected):")
    for j in (10 ** 4, 10 ** 5):
        for dc in (-2, 0, 2):
            c = C0 + dc
            b = beta_of(c)
            G, H, K, L, M, N, Pv, Qv, Rv, Sv, Tv, Uv, Vv, Wv, Xv, Yv, Zv, Jv, Ev = GHKLM(b)
            T, Te = tLoX(j, ALPHA * j + c)
            R = (T - F - G / j - H / (j * j) - K / (j ** 3) - L / (j ** 4)
                 - M / (j ** 5) - N / (j ** 6) - Pv / (j ** 7)
                 - Qv / (j ** 8) - Rv / (j ** 9) - Sv / (j ** 10)
                 - Tv / (j ** 11)) * j ** 12
            P(f"    j={j} c=c0{dc:+d}: R12 = {float(R):+.6e}")
    P("")
    P("(3h) twelfth-order residual R13 = (T_lo - ... - U/j^12)*j^13 (O(1) expected):")
    for j in (10 ** 4, 10 ** 5):
        for dc in (-2, 0, 2):
            c = C0 + dc
            b = beta_of(c)
            G, H, K, L, M, N, Pv, Qv, Rv, Sv, Tv, Uv, Vv, Wv, Xv, Yv, Zv, Jv, Ev = GHKLM(b)
            T, Te = tLoX(j, ALPHA * j + c)
            R = (T - F - G / j - H / (j * j) - K / (j ** 3) - L / (j ** 4)
                 - M / (j ** 5) - N / (j ** 6) - Pv / (j ** 7)
                 - Qv / (j ** 8) - Rv / (j ** 9) - Sv / (j ** 10)
                 - Tv / (j ** 11) - Uv / (j ** 12)) * j ** 13
            P(f"    j={j} c=c0{dc:+d}: R13 = {float(R):+.6e}")
    P("")
    P("(3i) thirteenth-order residual R14 = (T_lo - ... - V/j^13)*j^14 (O(1) expected):")
    for j in (10 ** 4, 10 ** 5):
        for dc in (-2, 0, 2):
            c = C0 + dc
            b = beta_of(c)
            G, H, K, L, M, N, Pv, Qv, Rv, Sv, Tv, Uv, Vv, Wv, Xv, Yv, Zv, Jv, Ev = GHKLM(b)
            T, Te = tLoX(j, ALPHA * j + c)
            R = (T - F - G / j - H / (j * j) - K / (j ** 3) - L / (j ** 4)
                 - M / (j ** 5) - N / (j ** 6) - Pv / (j ** 7)
                 - Qv / (j ** 8) - Rv / (j ** 9) - Sv / (j ** 10)
                 - Tv / (j ** 11) - Uv / (j ** 12) - Vv / (j ** 13)) * j ** 14
            P(f"    j={j} c=c0{dc:+d}: R14 = {float(R):+.6e}")
    P("")
    P("(3j) fourteenth-order residual R15 = (T_lo - ... - W/j^14)*j^15 (O(1) expected):")
    for j in (10 ** 4, 10 ** 5):
        for dc in (-2, 0, 2):
            c = C0 + dc
            b = beta_of(c)
            G, H, K, L, M, N, Pv, Qv, Rv, Sv, Tv, Uv, Vv, Wv, Xv, Yv, Zv, Jv, Ev = GHKLM(b)
            T, Te = tLoX(j, ALPHA * j + c)
            R = (T - F - G / j - H / (j * j) - K / (j ** 3) - L / (j ** 4)
                 - M / (j ** 5) - N / (j ** 6) - Pv / (j ** 7)
                 - Qv / (j ** 8) - Rv / (j ** 9) - Sv / (j ** 10)
                 - Tv / (j ** 11) - Uv / (j ** 12) - Vv / (j ** 13)
                 - Wv / (j ** 14)) * j ** 15
            P(f"    j={j} c=c0{dc:+d}: R15 = {float(R):+.6e}")
    P("")
    P("(3k) fifteenth-order residual R16 = (T_lo - ... - X/j^15)*j^16 (O(1) expected):")
    for j in (10 ** 4, 10 ** 5):
        for dc in (-2, 0, 2):
            c = C0 + dc
            b = beta_of(c)
            G, H, K, L, M, N, Pv, Qv, Rv, Sv, Tv, Uv, Vv, Wv, Xv, Yv, Zv, Jv, Ev = GHKLM(b)
            T, Te = tLoX(j, ALPHA * j + c)
            R = (T - F - G / j - H / (j * j) - K / (j ** 3) - L / (j ** 4)
                 - M / (j ** 5) - N / (j ** 6) - Pv / (j ** 7)
                 - Qv / (j ** 8) - Rv / (j ** 9) - Sv / (j ** 10)
                 - Tv / (j ** 11) - Uv / (j ** 12) - Vv / (j ** 13)
                 - Wv / (j ** 14) - Xv / (j ** 15)) * j ** 16
            P(f"    j={j} c=c0{dc:+d}: R16 = {float(R):+.6e}")
    P("")
    P("(3l) sixteenth-order residual R17 = (T_lo - ... - Y/j^16)*j^17 (O(1) expected):")
    for j in (10 ** 4, 10 ** 5):
        for dc in (-2, 0, 2):
            c = C0 + dc
            b = beta_of(c)
            G, H, K, L, M, N, Pv, Qv, Rv, Sv, Tv, Uv, Vv, Wv, Xv, Yv, Zv, Jv, Ev = GHKLM(b)
            T, Te = tLoX(j, ALPHA * j + c)
            R = (T - F - G / j - H / (j * j) - K / (j ** 3) - L / (j ** 4)
                 - M / (j ** 5) - N / (j ** 6) - Pv / (j ** 7)
                 - Qv / (j ** 8) - Rv / (j ** 9) - Sv / (j ** 10)
                 - Tv / (j ** 11) - Uv / (j ** 12) - Vv / (j ** 13)
                 - Wv / (j ** 14) - Xv / (j ** 15) - Yv / (j ** 16)) * j ** 17
            P(f"    j={j} c=c0{dc:+d}: R17 = {float(R):+.6e}")
    P("")
    P("(3m) seventeenth-order residual R18 = (T_lo - ... - Z/j^17)*j^18 (noise-only expected at prec62: 7.2e-59 * j^18):")
    for j in (10 ** 4, 10 ** 5):
        for dc in (-2, 0, 2):
            c = C0 + dc
            b = beta_of(c)
            G, H, K, L, M, N, Pv, Qv, Rv, Sv, Tv, Uv, Vv, Wv, Xv, Yv, Zv, Jv, Ev = GHKLM(b)
            T, Te = tLoX(j, ALPHA * j + c)
            R = (T - F - G / j - H / (j * j) - K / (j ** 3) - L / (j ** 4)
                 - M / (j ** 5) - N / (j ** 6) - Pv / (j ** 7)
                 - Qv / (j ** 8) - Rv / (j ** 9) - Sv / (j ** 10)
                 - Tv / (j ** 11) - Uv / (j ** 12) - Vv / (j ** 13)
                 - Wv / (j ** 14) - Xv / (j ** 15) - Yv / (j ** 16)
                 - Zv / (j ** 17)) * j ** 18
            P(f"    j={j} c=c0{dc:+d}: R18 = {float(R):+.6e}")
    P("")
    P("(3n) eighteenth-order residual R19 = (T_lo - ... - J/j^18)*j^19 (noise-only expected at prec62: 7.2e-59 * j^19):")
    for j in (10 ** 4, 10 ** 5):
        for dc in (-2, 0, 2):
            c = C0 + dc
            b = beta_of(c)
            G, H, K, L, M, N, Pv, Qv, Rv, Sv, Tv, Uv, Vv, Wv, Xv, Yv, Zv, Jv, Ev = GHKLM(b)
            T, Te = tLoX(j, ALPHA * j + c)
            R = (T - F - G / j - H / (j * j) - K / (j ** 3) - L / (j ** 4)
                 - M / (j ** 5) - N / (j ** 6) - Pv / (j ** 7)
                 - Qv / (j ** 8) - Rv / (j ** 9) - Sv / (j ** 10)
                 - Tv / (j ** 11) - Uv / (j ** 12) - Vv / (j ** 13)
                 - Wv / (j ** 14) - Xv / (j ** 15) - Yv / (j ** 16)
                 - Zv / (j ** 17) - Jv / (j ** 18)) * j ** 19
            P(f"    j={j} c=c0{dc:+d}: R19 = {float(R):+.6e}")
    P("")
    P("(3o) nineteenth-order residual R20 = (T_lo - ... - E/j^19)*j^20 (noise-only expected at prec62: 7.2e-59 * j^20):")
    for j in (10 ** 4, 10 ** 5):
        for dc in (-2, 0, 2):
            c = C0 + dc
            b = beta_of(c)
            G, H, K, L, M, N, Pv, Qv, Rv, Sv, Tv, Uv, Vv, Wv, Xv, Yv, Zv, Jv, Ev = GHKLM(b)
            T, Te = tLoX(j, ALPHA * j + c)
            R = (T - F - G / j - H / (j * j) - K / (j ** 3) - L / (j ** 4)
                 - M / (j ** 5) - N / (j ** 6) - Pv / (j ** 7)
                 - Qv / (j ** 8) - Rv / (j ** 9) - Sv / (j ** 10)
                 - Tv / (j ** 11) - Uv / (j ** 12) - Vv / (j ** 13)
                 - Wv / (j ** 14) - Xv / (j ** 15) - Yv / (j ** 16)
                 - Zv / (j ** 17) - Jv / (j ** 18) - Ev / (j ** 19)) * j ** 20
            P(f"    j={j} c=c0{dc:+d}: R20 = {float(R):+.6e}")
    P("")
    P("(4) closed-form e5:")
    P(f"    M(c0)    = {str(M0)[:55]}")
    P(f"    K''(c0)  = {str(Kcc0)[:55]}   (= K_bb(b0)/alpha^2)")
    P(f"    L'(c0)   = {str(Lc0)[:55]}   (= -L_b(b0)/alpha)")
    P(f"    e5 = (-H'(c0)*e4 + H''(c0)*gamma*delta - K'(c0)*delta"
      f" + K''(c0)*gamma^2/2 - L'(c0)*gamma + M(c0))/G'(c0)")
    P(f"       = {str(E5)[:55]}")
    P(f"       = {float(E5):.12f}")
    P(f"    K2764 recorded: e5 ~= -3.1301 (6-point COMPUTED + 4-point residual-size)")
    P("")
    P("(4b) closed-form e6:")
    P(f"    N(c0)     = {str(N0)[:55]}")
    P(f"    K3rd(c0)  = {str(Kccc0)[:55]}   (= -K_bbb(b0)/alpha^3)")
    P(f"    L''(c0)   = {str(Lcc0)[:55]}   (= L_bb(b0)/alpha^2)")
    P(f"    M'(c0)    = {str(Mc0)[:55]}   (= -M_b(b0)/alpha)")
    P(f"    e6 = (-H'(c0)*e5 + H''(c0)*(gamma*e4+delta^2/2) - K'(c0)*e4"
      f" + K''(c0)*gamma*delta - K3rd(c0)*gamma^3/6 - L'(c0)*delta"
      f" + L''(c0)*gamma^2/2 - M'(c0)*gamma + N(c0))/G'(c0)")
    P(f"       = {str(E6)[:55]}")
    P(f"       = {float(E6):.12f}")
    P(f"    observed e6_j at 10 Newton points (K2765): +5.338 stable")
    P("")
    P("(4c) closed-form e7:")
    P(f"    P(c0)    = {str(P0)[:55]}")
    P(f"    L3rd(c0) = {str(Lccc0)[:55]}   (= -L_bbb(b0)/alpha^3)")
    P(f"    M''(c0)  = {str(Mcc0)[:55]}   (= M_bb(b0)/alpha^2)")
    P(f"    N'(c0)   = {str(Nc0)[:55]}   (= -N_b(b0)/alpha)")
    P("    e7 = (-H'(c0)*e6 + H''(c0)*(gamma*e5+delta*e4) - K'(c0)*e5"
      " + K''(c0)*(gamma*e4+delta^2/2) - K3rd(c0)*gamma^2*delta/2"
      " - L'(c0)*e4 + L''(c0)*gamma*delta - L3rd(c0)*gamma^3/6"
      " - M'(c0)*delta + M''(c0)*gamma^2/2 - N'(c0)*gamma + P(c0))/G'(c0)")
    P(f"       = {str(E7)[:55]}")
    P(f"       = {float(E7):.12f}")
    P(f"    K2765 recorded: e7 ~= -9.4721 (10-point COMPUTED, prec=90 probe)")
    P("")
    P("(4d) closed-form e8:")
    P(f"    Q(c0)    = {str(Q0)[:55]}")
    P(f"    L4th(c0) = {str(Lcccc0)[:55]}   (= L_bbbb(b0)/alpha^4)")
    P(f"    M3rd(c0) = {str(Mccc0)[:55]}   (= -M_bbb(b0)/alpha^3)")
    P(f"    N''(c0)  = {str(Ncc0)[:55]}   (= N_bb(b0)/alpha^2)")
    P(f"    P'(c0)   = {str(Pc0)[:55]}   (= -P_b(b0)/alpha)")
    P("    e8 = (-H'(c0)*e7 + H''(c0)*(gamma*e6+delta*e5+e4^2/2) - K'(c0)*e6"
      " + K''(c0)*(gamma*e5+delta*e4) + K3rd(c0)*(-gamma^2*e4-gamma*delta^2)/2"
      " - L'(c0)*e5 + L''(c0)*(gamma*e4+delta^2/2) - L3rd(c0)*gamma^2*delta/2"
      " + L4th(c0)*gamma^4/24 - M'(c0)*e4 + M''(c0)*gamma*delta"
      " - M3rd(c0)*gamma^3/6 - N'(c0)*delta + N''(c0)*gamma^2/2"
      " - P'(c0)*gamma + Q(c0))/G'(c0)")
    P(f"       = {str(E8)[:55]}")
    P(f"       = {float(E8):.12f}")
    P(f"    K2766 recorded: e8 ~= +17.3258 (10-point COMPUTED, prec=90 probe)")
    P("")
    P("(4e) closed-form e9:")
    P(f"    R(c0)    = {str(R0)[:55]}")
    P(f"    M4th(c0) = {str(Mcccc0)[:55]}   (= M_bbbb(b0)/alpha^4)")
    P(f"    N3rd(c0) = {str(Nccc0)[:55]}   (= -N_bbb(b0)/alpha^3)")
    P(f"    P''(c0)  = {str(Pcc0)[:55]}   (= P_bb(b0)/alpha^2)")
    P(f"    Q'(c0)   = {str(Qc0)[:55]}   (= -Q_b(b0)/alpha)")
    P("    L5th(c0) = 0 identically (L is degree 4 in b)")
    P("    e9 = (-H'(c0)*e8 + H''(c0)*(gamma*e7+delta*e6+e4*e5) - K'(c0)*e7"
      " + K''(c0)*(gamma*e6+delta*e5+e4^2/2) + K3rd(c0)*(-gamma^2*e5/2"
      " - gamma*delta*e4 - delta^3/6) - L'(c0)*e6 + L''(c0)*(gamma*e5+delta*e4)"
      " + L3rd(c0)*(-gamma^2*e4-gamma*delta^2)/2 + L4th(c0)*gamma^3*delta/6"
      " - M'(c0)*e5 + M''(c0)*(gamma*e4+delta^2/2) - M3rd(c0)*gamma^2*delta/2"
      " + M4th(c0)*gamma^4/24 - N'(c0)*e4 + N''(c0)*gamma*delta"
      " - N3rd(c0)*gamma^3/6 - P'(c0)*delta + P''(c0)*gamma^2/2"
      " - Q'(c0)*gamma + R(c0))/G'(c0)")
    P(f"       = {str(E9)[:55]}")
    P(f"       = {float(E9):.12f}")
    P(f"    K2767 recorded: e9 ~= -32.4509 (9-point COMPUTED, prec=90 probe)")
    P("")
    P("(4f) closed-form e10:")
    P(f"    S(c0)    = {str(S0)[:55]}")
    P(f"    M5th(c0) = {str(Mccccc0)[:55]}   (= -M_bbbbb(b0)/alpha^5, first alive)")
    P(f"    N4th(c0) = {str(Ncccc0)[:55]}   (= N_bbbb(b0)/alpha^4)")
    P(f"    P3rd(c0) = {str(Pccc0)[:55]}   (= -P_bbb(b0)/alpha^3)")
    P(f"    Q''(c0)  = {str(Qcc0)[:55]}   (= Q_bb(b0)/alpha^2)")
    P(f"    R'(c0)   = {str(Rc0)[:55]}   (= -R_b(b0)/alpha)")
    P("    L5th(c0) = L6th(c0) = 0 identically (L is degree 4 in b)")
    P("    e10 = (-H'(c0)*e9 + H''(c0)*(gamma*e8+delta*e7+e4*e6+e5^2/2)"
      " - K'(c0)*e8 + K''(c0)*(gamma*e7+delta*e6+e4*e5)"
      " + K3rd(c0)*(-gamma^2*e6/2-gamma*delta*e5-gamma*e4^2/2-delta^2*e4/2)"
      " - L'(c0)*e7 + L''(c0)*(gamma*e6+delta*e5+e4^2/2)"
      " + L3rd(c0)*(-gamma^2*e5/2-gamma*delta*e4-delta^3/6)"
      " + L4th(c0)*(gamma^3*e4/6+gamma^2*delta^2/4)"
      " - M'(c0)*e6 + M''(c0)*(gamma*e5+delta*e4)"
      " + M3rd(c0)*(-gamma^2*e4-gamma*delta^2)/2 + M4th(c0)*gamma^3*delta/6"
      " - M5th(c0)*gamma^5/120"
      " - N'(c0)*e5 + N''(c0)*(gamma*e4+delta^2/2) - N3rd(c0)*gamma^2*delta/2"
      " + N4th(c0)*gamma^4/24"
      " - P'(c0)*e4 + P''(c0)*gamma*delta - P3rd(c0)*gamma^3/6"
      " - Q'(c0)*delta + Q''(c0)*gamma^2/2 - R'(c0)*gamma"
      " + S(c0))/G'(c0)")
    P(f"       = {str(E10)[:55]}")
    P(f"       = {float(E10):.12f}")
    P(f"    K2768 recorded: e10 ~= +63 (e10_j = +61.94 @ j=52404, prec62)")
    P("")
    P("(4g) closed-form e11:")
    P(f"    T(c0)    = {str(T0)[:55]}")
    P(f"    N5th(c0) = {str(Nccccc0)[:55]}   (= -N_bbbbb(b0)/alpha^5, first alive)")
    P(f"    P4th(c0) = {str(Pcccc0)[:55]}   (= P_bbbb(b0)/alpha^4)")
    P(f"    Q3rd(c0) = {str(Qccc0)[:55]}   (= -Q_bbb(b0)/alpha^3)")
    P(f"    R''(c0)  = {str(Rcc0)[:55]}   (= R_bb(b0)/alpha^2)")
    P(f"    S'(c0)   = {str(Sc0)[:55]}   (= -S_b(b0)/alpha)")
    P("    M6th(c0) = 0 identically (M is degree 5 in b)")
    P("    e11 = (-H'(c0)*e10 + H''(c0)*(gamma*e9+delta*e8+e4*e7+e5*e6)"
      " - K'(c0)*e9 + K''(c0)*(gamma*e8+delta*e7+e4*e6+e5^2/2)"
      " + K3rd(c0)*(-gamma^2*e7/2-gamma*delta*e6-gamma*e4*e5"
      " -delta^2*e5/2-delta*e4^2/2)"
      " - L'(c0)*e8 + L''(c0)*(gamma*e7+delta*e6+e4*e5)"
      " + L3rd(c0)*(-gamma^2*e6/2-gamma*delta*e5-gamma*e4^2/2-delta^2*e4/2)"
      " + L4th(c0)*(gamma^3*e5/6+gamma^2*delta*e4/2+gamma*delta^3/6)"
      " - M'(c0)*e7 + M''(c0)*(gamma*e6+delta*e5+e4^2/2)"
      " + M3rd(c0)*(-gamma^2*e5/2-gamma*delta*e4-delta^3/6)"
      " + M4th(c0)*(gamma^3*e4/6+gamma^2*delta^2/4)"
      " - M5th(c0)*gamma^4*delta/24"
      " - N'(c0)*e6 + N''(c0)*(gamma*e5+delta*e4)"
      " - N3rd(c0)*(gamma^2*e4+gamma*delta^2)/2 + N4th(c0)*gamma^3*delta/6"
      " - N5th(c0)*gamma^5/120"
      " - P'(c0)*e5 + P''(c0)*(gamma*e4+delta^2/2) - P3rd(c0)*gamma^2*delta/2"
      " + P4th(c0)*gamma^4/24"
      " - Q'(c0)*e4 + Q''(c0)*gamma*delta - Q3rd(c0)*gamma^3/6"
      " - R'(c0)*delta + R''(c0)*gamma^2/2 - S'(c0)*gamma"
      " + T(c0))/G'(c0)")
    P(f"       = {str(E11)[:55]}")
    P(f"       = {float(E11):.12f}")
    P(f"    K2769 recorded: e11 ~= -120.0647 (prec130 3-point flat;"
      " K2770 Newton -120.06473(4))")
    P("")
    P("(4h) closed-form e12:")
    P(f"    U(c0)    = {str(U0)[:55]}")
    P(f"    N6th(c0) = {str(Ncccccc0)[:55]}   (= N_bbbbbb(b0)/alpha^6, first alive)")
    P(f"    P5th(c0) = {str(Pccccc0)[:55]}   (= -P_bbbbb(b0)/alpha^5)")
    P(f"    Q4th(c0) = {str(Qcccc0)[:55]}   (= Q_bbbb(b0)/alpha^4)")
    P(f"    R3rd(c0) = {str(Rccc0)[:55]}   (= -R_bbb(b0)/alpha^3)")
    P(f"    S''(c0)  = {str(Scc0)[:55]}   (= S_bb(b0)/alpha^2)")
    P(f"    T'(c0)   = {str(Tc0)[:55]}   (= -T_b(b0)/alpha)")
    P("    e12 = (-H'(c0)*e11 + H''(c0)*(gamma*e10+delta*e9+e4*e8+e5*e7+e6^2/2)"
      " - K'(c0)*e10 + K''(c0)*(gamma*e9+delta*e8+e4*e7+e5*e6)"
      " + K3rd(c0)*(-gamma^2*e8/2-gamma*delta*e7-gamma*e4*e6-gamma*e5^2/2"
      " -delta^2*e6/2-delta*e4*e5-e4^3/6)"
      " - L'(c0)*e9 + L''(c0)*(gamma*e8+delta*e7+e4*e6+e5^2/2)"
      " + L3rd(c0)*(-gamma^2*e7/2-gamma*delta*e6-gamma*e4*e5"
      " -delta^2*e5/2-delta*e4^2/2)"
      " + L4th(c0)*(gamma^3*e6/6+gamma^2*delta*e5/2+gamma^2*e4^2/4"
      " +gamma*delta^2*e4/2+delta^4/24)"
      " - M'(c0)*e8 + M''(c0)*(gamma*e7+delta*e6+e4*e5)"
      " + M3rd(c0)*(-gamma^2*e6/2-gamma*delta*e5-gamma*e4^2/2-delta^2*e4/2)"
      " + M4th(c0)*(gamma^3*e5/6+gamma^2*delta*e4/2+gamma*delta^3/6)"
      " + M5th(c0)*(-gamma^4*e4/24-gamma^3*delta^2/12)"
      " - N'(c0)*e7 + N''(c0)*(gamma*e6+delta*e5+e4^2/2)"
      " + N3rd(c0)*(-gamma^2*e5/2-gamma*delta*e4-delta^3/6)"
      " + N4th(c0)*(gamma^3*e4/6+gamma^2*delta^2/4)"
      " - N5th(c0)*gamma^4*delta/24 + N6th(c0)*gamma^6/720"
      " - P'(c0)*e6 + P''(c0)*(gamma*e5+delta*e4)"
      " - P3rd(c0)*(gamma^2*e4+gamma*delta^2)/2 + P4th(c0)*gamma^3*delta/6"
      " - P5th(c0)*gamma^5/120"
      " - Q'(c0)*e5 + Q''(c0)*(gamma*e4+delta^2/2) - Q3rd(c0)*gamma^2*delta/2"
      " + Q4th(c0)*gamma^4/24"
      " - R'(c0)*e4 + R''(c0)*gamma*delta - R3rd(c0)*gamma^3/6"
      " - S'(c0)*delta + S''(c0)*gamma^2/2 - T'(c0)*gamma"
      " + U(c0))/G'(c0)")
    P(f"       = {str(E12)[:55]}")
    P(f"       = {float(E12):.12f}")
    P(f"    K2771 recorded: e12 ~= +235.7400 (prec130 4-point flat e12_j)")
    P("")
    P("(4i) closed-form e13:")
    P(f"    V(c0)    = {str(V0)[:55]}")
    P(f"    U'(c0)   = {str(Uc0)[:55]}   (= -U_b(b0)/alpha, first alive)")
    P(f"    T''(c0)  = {str(Tcc0)[:55]}   (= T_bb(b0)/alpha^2, first alive)")
    P(f"    S3rd(c0) = {str(Sccc0)[:55]}   (= -S_bbb(b0)/alpha^3, first alive)")
    P(f"    R4th(c0) = {str(Rcccc0)[:55]}   (= R_bbbb(b0)/alpha^4, first alive)")
    P(f"    Q5th(c0) = {str(Qccccc0)[:55]}   (= -Q_bbbbb(b0)/alpha^5, first alive)")
    P(f"    P6th(c0) = {str(Pcccccc0)[:55]}   (= P_bbbbbb(b0)/alpha^6, first alive)")
    P("    N7th(c0) = 0 identically (N is degree 6 in b; degree rule")
    P("    r <= min(pos, 13-pos) kills r=7 at pos=6: first vanishing)")
    P("    e13 = (-H'(c0)*e12 + H''(c0)*(gamma*e11+delta*e10+e4*e9+e5*e8+e6*e7) - K'(c0)*e11"
      "+ K''(c0)*(gamma*e10+delta*e9+e4*e8+e5*e7+e6^2/2)"
      "+ K3rd(c0)*(-gamma^2*e9/2-gamma*delta*e8-gamma*e4*e7-gamma*e5*e6-delta^2*e7/2-delta*e4*e6-delta*e5^2/2-e4^2*e5/2)"
      "- L'(c0)*e10 + L''(c0)*(gamma*e9+delta*e8+e4*e7+e5*e6)"
      "+ L3rd(c0)*(-gamma^2*e8/2-gamma*delta*e7-gamma*e4*e6-gamma*e5^2/2-delta^2*e6/2-delta*e4*e5-e4^3/6)"
      "+ L4th(c0)*(gamma^3*e7/6+gamma^2*delta*e6/2+gamma^2*e4*e5/2+gamma*delta^2*e5/2+gamma*delta*e4^2/2+delta^3*e4/6)"
      "- M'(c0)*e9 + M''(c0)*(gamma*e8+delta*e7+e4*e6+e5^2/2)"
      "+ M3rd(c0)*(-gamma^2*e7/2-gamma*delta*e6-gamma*e4*e5-delta^2*e5/2-delta*e4^2/2)"
      "+ M4th(c0)*(gamma^3*e6/6+gamma^2*delta*e5/2+gamma^2*e4^2/4+gamma*delta^2*e4/2+delta^4/24)"
      "+ M5th(c0)*(-gamma^4*e5/24-gamma^3*delta*e4/6-gamma^2*delta^3/12) - N'(c0)*e8"
      "+ N''(c0)*(gamma*e7+delta*e6+e4*e5) + N3rd(c0)*(-gamma^2*e6/2-gamma*delta*e5-gamma*e4^2/2-delta^2*e4/2)"
      "+ N4th(c0)*(gamma^3*e5/6+gamma^2*delta*e4/2+gamma*delta^3/6)"
      "+ N5th(c0)*(-gamma^4*e4/24-gamma^3*delta^2/12) + N6th(c0)*(gamma^5*delta/120) - P'(c0)*e7"
      "+ P''(c0)*(gamma*e6+delta*e5+e4^2/2) + P3rd(c0)*(-gamma^2*e5/2-gamma*delta*e4-delta^3/6)"
      "+ P4th(c0)*(gamma^3*e4/6+gamma^2*delta^2/4) + P5th(c0)*(-gamma^4*delta/24) + P6th(c0)*(gamma^6/720)"
      "- Q'(c0)*e6 + Q''(c0)*(gamma*e5+delta*e4) + Q3rd(c0)*(-gamma^2*e4/2-gamma*delta^2/2)"
      "+ Q4th(c0)*(gamma^3*delta/6) + Q5th(c0)*(-gamma^5/120) - R'(c0)*e5 + R''(c0)*(gamma*e4+delta^2/2)"
      "+ R3rd(c0)*(-gamma^2*delta/2) + R4th(c0)*(gamma^4/24) - S'(c0)*e4 + S''(c0)*(gamma*delta)"
      "+ S3rd(c0)*(-gamma^3/6) - T'(c0)*delta + T''(c0)*(gamma^2/2) - U'(c0)*gamma + V(c0))/G'(c0)")
    P(f"       = {str(E13)[:55]}")
    P(f"       = {float(E13):.12f}")
    P(f"    K2772 recorded: e13 ~= -467.894 (prec130 e13_j 3-point flat)")
    P("")
    P("(4j) closed-form e14:")
    P(f"    W(c0)    = {str(W0)[:55]}")
    P(f"    V'(c0)   = {str(Vc0)[:55]}   (= -V_b(b0)/alpha, first alive)")
    P(f"    U''(c0)  = {str(Ucc0)[:55]}   (= U_bb(b0)/alpha^2, first alive)")
    P(f"    T3rd(c0) = {str(Tccc0)[:55]}   (= -T_bbb(b0)/alpha^3, first alive)")
    P(f"    S4th(c0) = {str(Scccc0)[:55]}   (= S_bbbb(b0)/alpha^4, first alive)")
    P(f"    R5th(c0) = {str(Rccccc0)[:55]}   (= -R_bbbbb(b0)/alpha^5, first alive)")
    P(f"    Q6th(c0) = {str(Qcccccc0)[:55]}   (= Q_bbbbbb(b0)/alpha^6, first alive)")
    P(f"    P7th(c0) = {str(Pccccccc0)[:55]}   (= -P_bbbbbbb(b0)/alpha^7, first alive; TOP derivative)")
    P("    N7th(c0) = 0 identically (N is degree 6 in b; continues from n=13)")
    P("    e14 = (-H'(c0)*e13 + H''(c0)*(gamma*e12+delta*e11+e4*e10+e5*e9+e6*e8+e7^2/2) - K'(c0)*e12"
      "+ K''(c0)*(gamma*e11+delta*e10+e4*e9+e5*e8+e6*e7)"
      "+ K3rd(c0)*(-gamma^2*e10/2-gamma*delta*e9-gamma*e4*e8-gamma*e5*e7-gamma*e6^2/2-delta^2*e8/2-delta*e4*e7-delta*e5*e6-e4^2*e6/2-e4*e5^2/2)"
      "- L'(c0)*e11 + L''(c0)*(gamma*e10+delta*e9+e4*e8+e5*e7+e6^2/2)"
      "+ L3rd(c0)*(-gamma^2*e9/2-gamma*delta*e8-gamma*e4*e7-gamma*e5*e6-delta^2*e7/2-delta*e4*e6-delta*e5^2/2-e4^2*e5/2)"
      "+ L4th(c0)*(gamma^3*e8/6+gamma^2*delta*e7/2+gamma^2*e4*e6/2+gamma^2*e5^2/4+gamma*delta^2*e6/2+gamma*delta*e4*e5+gamma*e4^3/6+delta^3*e5/6+delta^2*e4^2/4)"
      "- M'(c0)*e10 + M''(c0)*(gamma*e9+delta*e8+e4*e7+e5*e6)"
      "+ M3rd(c0)*(-gamma^2*e8/2-gamma*delta*e7-gamma*e4*e6-gamma*e5^2/2-delta^2*e6/2-delta*e4*e5-e4^3/6)"
      "+ M4th(c0)*(gamma^3*e7/6+gamma^2*delta*e6/2+gamma^2*e4*e5/2+gamma*delta^2*e5/2+gamma*delta*e4^2/2+delta^3*e4/6)"
      "+ M5th(c0)*(-gamma^4*e6/24-gamma^3*delta*e5/6-gamma^3*e4^2/12-gamma^2*delta^2*e4/4-gamma*delta^4/24)"
      "- N'(c0)*e9 + N''(c0)*(gamma*e8+delta*e7+e4*e6+e5^2/2)"
      "+ N3rd(c0)*(-gamma^2*e7/2-gamma*delta*e6-gamma*e4*e5-delta^2*e5/2-delta*e4^2/2)"
      "+ N4th(c0)*(gamma^3*e6/6+gamma^2*delta*e5/2+gamma^2*e4^2/4+gamma*delta^2*e4/2+delta^4/24)"
      "+ N5th(c0)*(-gamma^4*e5/24-gamma^3*delta*e4/6-gamma^2*delta^3/12)"
      "+ N6th(c0)*(gamma^5*e4/120+gamma^4*delta^2/48) - P'(c0)*e8 + P''(c0)*(gamma*e7+delta*e6+e4*e5)"
      "+ P3rd(c0)*(-gamma^2*e6/2-gamma*delta*e5-gamma*e4^2/2-delta^2*e4/2)"
      "+ P4th(c0)*(gamma^3*e5/6+gamma^2*delta*e4/2+gamma*delta^3/6)"
      "+ P5th(c0)*(-gamma^4*e4/24-gamma^3*delta^2/12) + P6th(c0)*(gamma^5*delta/120) + P7th(c0)*(-gamma^7/5040)"
      "- Q'(c0)*e7 + Q''(c0)*(gamma*e6+delta*e5+e4^2/2) + Q3rd(c0)*(-gamma^2*e5/2-gamma*delta*e4-delta^3/6)"
      "+ Q4th(c0)*(gamma^3*e4/6+gamma^2*delta^2/4) + Q5th(c0)*(-gamma^4*delta/24) + Q6th(c0)*(gamma^6/720)"
      "- R'(c0)*e6 + R''(c0)*(gamma*e5+delta*e4) + R3rd(c0)*(-gamma^2*e4/2-gamma*delta^2/2)"
      "+ R4th(c0)*(gamma^3*delta/6) + R5th(c0)*(-gamma^5/120) - S'(c0)*e5 + S''(c0)*(gamma*e4+delta^2/2)"
      "+ S3rd(c0)*(-gamma^2*delta/2) + S4th(c0)*(gamma^4/24) - T'(c0)*e4 + T''(c0)*(gamma*delta)"
      "+ T3rd(c0)*(-gamma^3/6) - U'(c0)*delta + U''(c0)*(gamma^2/2) - V'(c0)*gamma + W(c0))/G'(c0)")
    P(f"       = {str(E14)[:55]}")
    P(f"       = {float(E14):.12f}")
    P(f"    K2773 recorded: e14 ~= +937.295 (prec130 e14_j 2-point flat)")
    P("")
    P("(4k) closed-form e15:")
    P(f"    X(c0)    = {str(X0)[:55]}")
    P(f"    W'(c0)   = {str(Wc0)[:55]}   (= -W_b(b0)/alpha, first alive)")
    P(f"    V''(c0)  = {str(Vcc0)[:55]}   (= V_bb(b0)/alpha^2, first alive)")
    P(f"    U3rd(c0) = {str(Uccc0)[:55]}   (= -U_bbb(b0)/alpha^3, first alive)")
    P(f"    T4th(c0) = {str(Tcccc0)[:55]}   (= T_bbbb(b0)/alpha^4, first alive)")
    P(f"    S5th(c0) = {str(Sccccc0)[:55]}   (= -S_bbbbb(b0)/alpha^5, first alive)")
    P(f"    R6th(c0) = {str(Rcccccc0)[:55]}   (= R_bbbbbb(b0)/alpha^6, first alive)")
    P(f"    Q7th(c0) = {str(Qccccccc0)[:55]}   (= -Q_bbbbbbb(b0)/alpha^7, first alive)")
    P("    P8th(c0) = 0 identically (P is degree 7 in b; r <= min(7, 15-7) = 7)")
    P("    N7th(c0) = 0 identically (N is degree 6 in b; continues from n=13)")
    P("    e15 = (-H'(c0)*e14 + H''(c0)*(gamma*e13+delta*e12+e4*e11+e5*e10+e6*e9+e7*e8) - K'(c0)*e13"
      "+ K''(c0)*(gamma*e12+delta*e11+e4*e10+e5*e9+e6*e8+e7^2/2)"
      "+ K3rd(c0)*(-gamma^2*e11/2-gamma*delta*e10-gamma*e4*e9-gamma*e5*e8-gamma*e6*e7-delta^2*e9/2-delta*e4*e8-delta*e5*e7-delta*e6^2/2-e4^2*e7/2-e4*e5*e6-e5^3/6)"
      "- L'(c0)*e12 + L''(c0)*(gamma*e11+delta*e10+e4*e9+e5*e8+e6*e7)"
      "+ L3rd(c0)*(-gamma^2*e10/2-gamma*delta*e9-gamma*e4*e8-gamma*e5*e7-gamma*e6^2/2-delta^2*e8/2-delta*e4*e7-delta*e5*e6-e4^2*e6/2-e4*e5^2/2)"
      "+ L4th(c0)*(gamma^3*e9/6+gamma^2*delta*e8/2+gamma^2*e4*e7/2+gamma^2*e5*e6/2+gamma*delta^2*e7/2+gamma*delta*e4*e6+gamma*delta*e5^2/2+gamma*e4^2*e5/2+delta^3*e6/6+delta^2*e4*e5/2+delta*e4^3/6)"
      "- M'(c0)*e11 + M''(c0)*(gamma*e10+delta*e9+e4*e8+e5*e7+e6^2/2)"
      "+ M3rd(c0)*(-gamma^2*e9/2-gamma*delta*e8-gamma*e4*e7-gamma*e5*e6-delta^2*e7/2-delta*e4*e6-delta*e5^2/2-e4^2*e5/2)"
      "+ M4th(c0)*(gamma^3*e8/6+gamma^2*delta*e7/2+gamma^2*e4*e6/2+gamma^2*e5^2/4+gamma*delta^2*e6/2+gamma*delta*e4*e5+gamma*e4^3/6+delta^3*e5/6+delta^2*e4^2/4)"
      "+ M5th(c0)*(-gamma^4*e7/24-gamma^3*delta*e6/6-gamma^3*e4*e5/6-gamma^2*delta^2*e5/4-gamma^2*delta*e4^2/4-gamma*delta^3*e4/6-delta^5/120)"
      "- N'(c0)*e10 + N''(c0)*(gamma*e9+delta*e8+e4*e7+e5*e6)"
      "+ N3rd(c0)*(-gamma^2*e8/2-gamma*delta*e7-gamma*e4*e6-gamma*e5^2/2-delta^2*e6/2-delta*e4*e5-e4^3/6)"
      "+ N4th(c0)*(gamma^3*e7/6+gamma^2*delta*e6/2+gamma^2*e4*e5/2+gamma*delta^2*e5/2+gamma*delta*e4^2/2+delta^3*e4/6)"
      "+ N5th(c0)*(-gamma^4*e6/24-gamma^3*delta*e5/6-gamma^3*e4^2/12-gamma^2*delta^2*e4/4-gamma*delta^4/24)"
      "+ N6th(c0)*(gamma^5*e5/120+gamma^4*delta*e4/24+gamma^3*delta^3/36) - P'(c0)*e9"
      "+ P''(c0)*(gamma*e8+delta*e7+e4*e6+e5^2/2)"
      "+ P3rd(c0)*(-gamma^2*e7/2-gamma*delta*e6-gamma*e4*e5-delta^2*e5/2-delta*e4^2/2)"
      "+ P4th(c0)*(gamma^3*e6/6+gamma^2*delta*e5/2+gamma^2*e4^2/4+gamma*delta^2*e4/2+delta^4/24)"
      "+ P5th(c0)*(-gamma^4*e5/24-gamma^3*delta*e4/6-gamma^2*delta^3/12)"
      "+ P6th(c0)*(gamma^5*e4/120+gamma^4*delta^2/48) + P7th(c0)*(-gamma^6*delta/720) - Q'(c0)*e8"
      "+ Q''(c0)*(gamma*e7+delta*e6+e4*e5) + Q3rd(c0)*(-gamma^2*e6/2-gamma*delta*e5-gamma*e4^2/2-delta^2*e4/2)"
      "+ Q4th(c0)*(gamma^3*e5/6+gamma^2*delta*e4/2+gamma*delta^3/6)"
      "+ Q5th(c0)*(-gamma^4*e4/24-gamma^3*delta^2/12) + Q6th(c0)*(gamma^5*delta/120) + Q7th(c0)*(-gamma^7/5040)"
      "- R'(c0)*e7 + R''(c0)*(gamma*e6+delta*e5+e4^2/2) + R3rd(c0)*(-gamma^2*e5/2-gamma*delta*e4-delta^3/6)"
      "+ R4th(c0)*(gamma^3*e4/6+gamma^2*delta^2/4) + R5th(c0)*(-gamma^4*delta/24) + R6th(c0)*(gamma^6/720)"
      "- S'(c0)*e6 + S''(c0)*(gamma*e5+delta*e4) + S3rd(c0)*(-gamma^2*e4/2-gamma*delta^2/2)"
      "+ S4th(c0)*(gamma^3*delta/6) + S5th(c0)*(-gamma^5/120) - T'(c0)*e5 + T''(c0)*(gamma*e4+delta^2/2)"
      "+ T3rd(c0)*(-gamma^2*delta/2) + T4th(c0)*(gamma^4/24) - U'(c0)*e4 + U''(c0)*(gamma*delta)"
      "+ U3rd(c0)*(-gamma^3/6) - V'(c0)*delta + V''(c0)*(gamma^2/2) - W'(c0)*gamma + X(c0))/G'(c0)")
    P(f"       = {str(E15)[:55]}")
    P(f"       = {float(E15):.12f}")
    P("    K2774 recorded: e15 ~= -1892.667 (prec130 e15_j 2-point flat)")
    P("    K2774 preview X(c0) ~= +153.4 is CORRECTED by this closed form: that preview")
    P("    was prec62 correlated noise (R15@j=1e4 and R14 excess share the same tLoX")
    P("    noise field; excess14*j = excess15 = +72.15); true X(c0) = +81.2261")
    P("")
    P("(4l) closed-form e16:")
    P(f"    Y(c0)    = {str(Y0)[:55]}")
    P(f"    X'(c0)   = {str(Xc0)[:55]}   (= -X_b(b0)/alpha, first alive)")
    P(f"    W''(c0)  = {str(Wcc0)[:55]}   (= W_bb(b0)/alpha^2, first alive)")
    P(f"    V3rd(c0) = {str(Vccc0)[:55]}   (= -V_bbb(b0)/alpha^3, first alive)")
    P(f"    U4th(c0) = {str(Ucccc0)[:55]}   (= U_bbbb(b0)/alpha^4, first alive)")
    P(f"    T5th(c0) = {str(Tccccc0)[:55]}   (= -T_bbbbb(b0)/alpha^5, first alive)")
    P(f"    S6th(c0) = {str(Scccccc0)[:55]}   (= S_bbbbbb(b0)/alpha^6, first alive)")
    P(f"    R7th(c0) = {str(Rccccccc0)[:55]}   (= R_bbbbbbb(b0)/alpha^7, first alive)")
    P(f"    Q8th(c0) = {str(Qcccccccc0)[:55]}   (= Q_bbbbbbbb(b0)/alpha^8, first alive)")
    P("    -- TOP derivative of Q (degree 8): r <= min(8, 16-8) = 8 admits it;")
    P("    this is the LAST order at which a new Q-derivative can appear)")
    P("    P8th(c0) = 0 identically (P is degree 7 in b; continues from n=15)")
    P("    N7th(c0) = 0 identically (N is degree 6 in b; continues from n=13)")
    P("e16 = (-H'(c0)*e15 + H''(c0)*(gamma*e14+delta*e13+e4*e12+e5*e11+e6*e10+e7*e9+e8^2/2) - K'(c0)*e14"
      "+ K''(c0)*(gamma*e13+delta*e12+e4*e11+e5*e10+e6*e9+e7*e8)"
      "+ K3rd(c0)*(-gamma^2*e12/2-gamma*delta*e11-gamma*e4*e10-gamma*e5*e9-gamma*e6*e8-gamma*e7^2/2-delta^2*e10/2-delta*e4*e9-delta*e5*e8-delta*e6*e7-e4^2*e8/2-e4*e5*e7-e4*e6^2/2-e5^2*e6/2)"
      "- L'(c0)*e13 + L''(c0)*(gamma*e12+delta*e11+e4*e10+e5*e9+e6*e8+e7^2/2)"
      "+ L3rd(c0)*(-gamma^2*e11/2-gamma*delta*e10-gamma*e4*e9-gamma*e5*e8-gamma*e6*e7-delta^2*e9/2-delta*e4*e8-delta*e5*e7-delta*e6^2/2-e4^2*e7/2-e4*e5*e6-e5^3/6)"
      "+ L4th(c0)*(gamma^3*e10/6+gamma^2*delta*e9/2+gamma^2*e4*e8/2+gamma^2*e5*e7/2+gamma^2*e6^2/4+gamma*delta^2*e8/2+gamma*delta*e4*e7+gamma*delta*e5*e6+gamma*e4^2*e6/2+gamma*e4*e5^2/2+delta^3*e7/6+delta^2*e4*e6/2+delta^2*e5^2/4+delta*e4^2*e5/2+e4^4/24)"
      "- M'(c0)*e12 + M''(c0)*(gamma*e11+delta*e10+e4*e9+e5*e8+e6*e7)"
      "+ M3rd(c0)*(-gamma^2*e10/2-gamma*delta*e9-gamma*e4*e8-gamma*e5*e7-gamma*e6^2/2-delta^2*e8/2-delta*e4*e7-delta*e5*e6-e4^2*e6/2-e4*e5^2/2)"
      "+ M4th(c0)*(gamma^3*e9/6+gamma^2*delta*e8/2+gamma^2*e4*e7/2+gamma^2*e5*e6/2+gamma*delta^2*e7/2+gamma*delta*e4*e6+gamma*delta*e5^2/2+gamma*e4^2*e5/2+delta^3*e6/6+delta^2*e4*e5/2+delta*e4^3/6)"
      "+ M5th(c0)*(-gamma^4*e8/24-gamma^3*delta*e7/6-gamma^3*e4*e6/6-gamma^3*e5^2/12-gamma^2*delta^2*e6/4-gamma^2*delta*e4*e5/2-gamma^2*e4^3/12-gamma*delta^3*e5/6-gamma*delta^2*e4^2/4-delta^4*e4/24)"
      "- N'(c0)*e11 + N''(c0)*(gamma*e10+delta*e9+e4*e8+e5*e7+e6^2/2)"
      "+ N3rd(c0)*(-gamma^2*e9/2-gamma*delta*e8-gamma*e4*e7-gamma*e5*e6-delta^2*e7/2-delta*e4*e6-delta*e5^2/2-e4^2*e5/2)"
      "+ N4th(c0)*(gamma^3*e8/6+gamma^2*delta*e7/2+gamma^2*e4*e6/2+gamma^2*e5^2/4+gamma*delta^2*e6/2+gamma*delta*e4*e5+gamma*e4^3/6+delta^3*e5/6+delta^2*e4^2/4)"
      "+ N5th(c0)*(-gamma^4*e7/24-gamma^3*delta*e6/6-gamma^3*e4*e5/6-gamma^2*delta^2*e5/4-gamma^2*delta*e4^2/4-gamma*delta^3*e4/6-delta^5/120)"
      "+ N6th(c0)*(gamma^5*e6/120+gamma^4*delta*e5/24+gamma^4*e4^2/48+gamma^3*delta^2*e4/12+gamma^2*delta^4/48)"
      "- P'(c0)*e10 + P''(c0)*(gamma*e9+delta*e8+e4*e7+e5*e6)"
      "+ P3rd(c0)*(-gamma^2*e8/2-gamma*delta*e7-gamma*e4*e6-gamma*e5^2/2-delta^2*e6/2-delta*e4*e5-e4^3/6)"
      "+ P4th(c0)*(gamma^3*e7/6+gamma^2*delta*e6/2+gamma^2*e4*e5/2+gamma*delta^2*e5/2+gamma*delta*e4^2/2+delta^3*e4/6)"
      "+ P5th(c0)*(-gamma^4*e6/24-gamma^3*delta*e5/6-gamma^3*e4^2/12-gamma^2*delta^2*e4/4-gamma*delta^4/24)"
      "+ P6th(c0)*(gamma^5*e5/120+gamma^4*delta*e4/24+gamma^3*delta^3/36)"
      "+ P7th(c0)*(-gamma^6*e4/720-gamma^5*delta^2/240) - Q'(c0)*e9 + Q''(c0)*(gamma*e8+delta*e7+e4*e6+e5^2/2)"
      "+ Q3rd(c0)*(-gamma^2*e7/2-gamma*delta*e6-gamma*e4*e5-delta^2*e5/2-delta*e4^2/2)"
      "+ Q4th(c0)*(gamma^3*e6/6+gamma^2*delta*e5/2+gamma^2*e4^2/4+gamma*delta^2*e4/2+delta^4/24)"
      "+ Q5th(c0)*(-gamma^4*e5/24-gamma^3*delta*e4/6-gamma^2*delta^3/12)"
      "+ Q6th(c0)*(gamma^5*e4/120+gamma^4*delta^2/48) + Q7th(c0)*(-gamma^6*delta/720) + Q8th(c0)*(gamma^8/40320)"
      "- R'(c0)*e8 + R''(c0)*(gamma*e7+delta*e6+e4*e5)"
      "+ R3rd(c0)*(-gamma^2*e6/2-gamma*delta*e5-gamma*e4^2/2-delta^2*e4/2)"
      "+ R4th(c0)*(gamma^3*e5/6+gamma^2*delta*e4/2+gamma*delta^3/6)"
      "+ R5th(c0)*(-gamma^4*e4/24-gamma^3*delta^2/12) + R6th(c0)*(gamma^5*delta/120) + R7th(c0)*(-gamma^7/5040)"
      "- S'(c0)*e7 + S''(c0)*(gamma*e6+delta*e5+e4^2/2) + S3rd(c0)*(-gamma^2*e5/2-gamma*delta*e4-delta^3/6)"
      "+ S4th(c0)*(gamma^3*e4/6+gamma^2*delta^2/4) + S5th(c0)*(-gamma^4*delta/24) + S6th(c0)*(gamma^6/720)"
      "- T'(c0)*e6 + T''(c0)*(gamma*e5+delta*e4) + T3rd(c0)*(-gamma^2*e4/2-gamma*delta^2/2)"
      "+ T4th(c0)*(gamma^3*delta/6) + T5th(c0)*(-gamma^5/120) - U'(c0)*e5 + U''(c0)*(gamma*e4+delta^2/2)"
      "+ U3rd(c0)*(-gamma^2*delta/2) + U4th(c0)*(gamma^4/24) - V'(c0)*e4 + V''(c0)*(gamma*delta)"
      "+ V3rd(c0)*(-gamma^3/6) - W'(c0)*delta + W''(c0)*(gamma^2/2) - X'(c0)*gamma + Y(c0))/G'(c0)")
    P(f"       = {str(E16)[:55]}")
    P(f"       = {float(E16):.12f}")
    P("    K2775 recorded: e16 ~= +3848.58 (prec130 e16_j 4-point flat)")
    P("")
    P("(4m) closed-form e17:")
    P(f"    Z(c0)    = {str(Z0)[:55]}")
    P(f"    Y'(c0)   = {str(Yc0)[:55]}   (= -Y_b(b0)/alpha, first alive)")
    P(f"    X''(c0)  = {str(Xcc0)[:55]}   (= X_bb(b0)/alpha^2, first alive)")
    P(f"    W3rd(c0) = {str(Wccc0)[:55]}   (= -W_bbb(b0)/alpha^3, first alive)")
    P(f"    V4th(c0) = {str(Vcccc0)[:55]}   (= V_bbbb(b0)/alpha^4, first alive)")
    P(f"    U5th(c0) = {str(Uccccc0)[:55]}   (= -U_bbbbb(b0)/alpha^5, first alive)")
    P(f"    T6th(c0) = {str(Tcccccc0)[:55]}   (= T_bbbbbb(b0)/alpha^6, first alive)")
    P(f"    S7th(c0) = {str(Sccccccc0)[:55]}   (= -S_bbbbbbb(b0)/alpha^7, first alive)")
    P(f"    R8th(c0) = {str(Rcccccccc0)[:55]}   (= R_bbbbbbbb(b0)/alpha^8, first alive)")
    P("    -- R 8th derivative FIRST ALIVE (R is degree 9 in b; r <= min(9,8) = 8;")
    P("    Q8th(c0) enters a SECOND time with d-multiset (1^7,2) (constant reused);")
    P("    P8th(c0) = 0 identically (P is degree 7 in b; continues from n=15)")
    P("    N7th(c0) = 0 identically (N is degree 6 in b; continues from n=13)")
    P("e17 = (-H'(c0)*e16 + H''(c0)*(gamma*e15+delta*e14+e4*e13+e5*e12+e6*e11+e7*e10+e8*e9) - K'(c0)*e15"
      "+ K''(c0)*(gamma*e14+delta*e13+e4*e12+e5*e11+e6*e10+e7*e9+e8^2/2)"
      "+ K3rd(c0)*(-gamma^2*e13/2-gamma*delta*e12-gamma*e4*e11-gamma*e5*e10-gamma*e6*e9-gamma*e7*e8-delta^2*e11/2-delta*e4*e10-delta*e5*e9-delta*e6*e8-delta*e7^2/2-e4^2*e9/2-e4*e5*e8-e4*e6*e7-e5^2*e7/2-e5*e6^2/2)"
      "- L'(c0)*e14 + L''(c0)*(gamma*e13+delta*e12+e4*e11+e5*e10+e6*e9+e7*e8)"
      "+ L3rd(c0)*(-gamma^2*e12/2-gamma*delta*e11-gamma*e4*e10-gamma*e5*e9-gamma*e6*e8-gamma*e7^2/2-delta^2*e10/2-delta*e4*e9-delta*e5*e8-delta*e6*e7-e4^2*e8/2-e4*e5*e7-e4*e6^2/2-e5^2*e6/2)"
      "+ L4th(c0)*(gamma^3*e11/6+gamma^2*delta*e10/2+gamma^2*e4*e9/2+gamma^2*e5*e8/2+gamma^2*e6*e7/2+gamma*delta^2*e9/2+gamma*delta*e4*e8+gamma*delta*e5*e7+gamma*delta*e6^2/2+gamma*e4^2*e7/2+gamma*e4*e5*e6+gamma*e5^3/6+delta^3*e8/6+delta^2*e4*e7/2+delta^2*e5*e6/2+delta*e4^2*e6/2+delta*e4*e5^2/2+e4^3*e5/6)"
      "- M'(c0)*e13 + M''(c0)*(gamma*e12+delta*e11+e4*e10+e5*e9+e6*e8+e7^2/2)"
      "+ M3rd(c0)*(-gamma^2*e11/2-gamma*delta*e10-gamma*e4*e9-gamma*e5*e8-gamma*e6*e7-delta^2*e9/2-delta*e4*e8-delta*e5*e7-delta*e6^2/2-e4^2*e7/2-e4*e5*e6-e5^3/6)"
      "+ M4th(c0)*(gamma^3*e10/6+gamma^2*delta*e9/2+gamma^2*e4*e8/2+gamma^2*e5*e7/2+gamma^2*e6^2/4+gamma*delta^2*e8/2+gamma*delta*e4*e7+gamma*delta*e5*e6+gamma*e4^2*e6/2+gamma*e4*e5^2/2+delta^3*e7/6+delta^2*e4*e6/2+delta^2*e5^2/4+delta*e4^2*e5/2+e4^4/24)"
      "+ M5th(c0)*(-gamma^4*e9/24-gamma^3*delta*e8/6-gamma^3*e4*e7/6-gamma^3*e5*e6/6-gamma^2*delta^2*e7/4-gamma^2*delta*e4*e6/2-gamma^2*delta*e5^2/4-gamma^2*e4^2*e5/4-gamma*delta^3*e6/6-gamma*delta^2*e4*e5/2-gamma*delta*e4^3/6-delta^4*e5/24-delta^3*e4^2/12)"
      "- N'(c0)*e12 + N''(c0)*(gamma*e11+delta*e10+e4*e9+e5*e8+e6*e7)"
      "+ N3rd(c0)*(-gamma^2*e10/2-gamma*delta*e9-gamma*e4*e8-gamma*e5*e7-gamma*e6^2/2-delta^2*e8/2-delta*e4*e7-delta*e5*e6-e4^2*e6/2-e4*e5^2/2)"
      "+ N4th(c0)*(gamma^3*e9/6+gamma^2*delta*e8/2+gamma^2*e4*e7/2+gamma^2*e5*e6/2+gamma*delta^2*e7/2+gamma*delta*e4*e6+gamma*delta*e5^2/2+gamma*e4^2*e5/2+delta^3*e6/6+delta^2*e4*e5/2+delta*e4^3/6)"
      "+ N5th(c0)*(-gamma^4*e8/24-gamma^3*delta*e7/6-gamma^3*e4*e6/6-gamma^3*e5^2/12-gamma^2*delta^2*e6/4-gamma^2*delta*e4*e5/2-gamma^2*e4^3/12-gamma*delta^3*e5/6-gamma*delta^2*e4^2/4-delta^4*e4/24)"
      "+ N6th(c0)*(gamma^5*e7/120+gamma^4*delta*e6/24+gamma^4*e4*e5/24+gamma^3*delta^2*e5/12+gamma^3*delta*e4^2/12+gamma^2*delta^3*e4/12+gamma*delta^5/120)"
      "- P'(c0)*e11 + P''(c0)*(gamma*e10+delta*e9+e4*e8+e5*e7+e6^2/2)"
      "+ P3rd(c0)*(-gamma^2*e9/2-gamma*delta*e8-gamma*e4*e7-gamma*e5*e6-delta^2*e7/2-delta*e4*e6-delta*e5^2/2-e4^2*e5/2)"
      "+ P4th(c0)*(gamma^3*e8/6+gamma^2*delta*e7/2+gamma^2*e4*e6/2+gamma^2*e5^2/4+gamma*delta^2*e6/2+gamma*delta*e4*e5+gamma*e4^3/6+delta^3*e5/6+delta^2*e4^2/4)"
      "+ P5th(c0)*(-gamma^4*e7/24-gamma^3*delta*e6/6-gamma^3*e4*e5/6-gamma^2*delta^2*e5/4-gamma^2*delta*e4^2/4-gamma*delta^3*e4/6-delta^5/120)"
      "+ P6th(c0)*(gamma^5*e6/120+gamma^4*delta*e5/24+gamma^4*e4^2/48+gamma^3*delta^2*e4/12+gamma^2*delta^4/48)"
      "+ P7th(c0)*(-gamma^6*e5/720-gamma^5*delta*e4/120-gamma^4*delta^3/144) - Q'(c0)*e10"
      "+ Q''(c0)*(gamma*e9+delta*e8+e4*e7+e5*e6)"
      "+ Q3rd(c0)*(-gamma^2*e8/2-gamma*delta*e7-gamma*e4*e6-gamma*e5^2/2-delta^2*e6/2-delta*e4*e5-e4^3/6)"
      "+ Q4th(c0)*(gamma^3*e7/6+gamma^2*delta*e6/2+gamma^2*e4*e5/2+gamma*delta^2*e5/2+gamma*delta*e4^2/2+delta^3*e4/6)"
      "+ Q5th(c0)*(-gamma^4*e6/24-gamma^3*delta*e5/6-gamma^3*e4^2/12-gamma^2*delta^2*e4/4-gamma*delta^4/24)"
      "+ Q6th(c0)*(gamma^5*e5/120+gamma^4*delta*e4/24+gamma^3*delta^3/36)"
      "+ Q7th(c0)*(-gamma^6*e4/720-gamma^5*delta^2/240) + Q8th(c0)*(gamma^7*delta/5040) - R'(c0)*e9"
      "+ R''(c0)*(gamma*e8+delta*e7+e4*e6+e5^2/2)"
      "+ R3rd(c0)*(-gamma^2*e7/2-gamma*delta*e6-gamma*e4*e5-delta^2*e5/2-delta*e4^2/2)"
      "+ R4th(c0)*(gamma^3*e6/6+gamma^2*delta*e5/2+gamma^2*e4^2/4+gamma*delta^2*e4/2+delta^4/24)"
      "+ R5th(c0)*(-gamma^4*e5/24-gamma^3*delta*e4/6-gamma^2*delta^3/12)"
      "+ R6th(c0)*(gamma^5*e4/120+gamma^4*delta^2/48) + R7th(c0)*(-gamma^6*delta/720) + R8th(c0)*(gamma^8/40320)"
      "- S'(c0)*e8 + S''(c0)*(gamma*e7+delta*e6+e4*e5)"
      "+ S3rd(c0)*(-gamma^2*e6/2-gamma*delta*e5-gamma*e4^2/2-delta^2*e4/2)"
      "+ S4th(c0)*(gamma^3*e5/6+gamma^2*delta*e4/2+gamma*delta^3/6)"
      "+ S5th(c0)*(-gamma^4*e4/24-gamma^3*delta^2/12) + S6th(c0)*(gamma^5*delta/120) + S7th(c0)*(-gamma^7/5040)"
      "- T'(c0)*e7 + T''(c0)*(gamma*e6+delta*e5+e4^2/2) + T3rd(c0)*(-gamma^2*e5/2-gamma*delta*e4-delta^3/6)"
      "+ T4th(c0)*(gamma^3*e4/6+gamma^2*delta^2/4) + T5th(c0)*(-gamma^4*delta/24) + T6th(c0)*(gamma^6/720)"
      "- U'(c0)*e6 + U''(c0)*(gamma*e5+delta*e4) + U3rd(c0)*(-gamma^2*e4/2-gamma*delta^2/2)"
      "+ U4th(c0)*(gamma^3*delta/6) + U5th(c0)*(-gamma^5/120) - V'(c0)*e5 + V''(c0)*(gamma*e4+delta^2/2)"
      "+ V3rd(c0)*(-gamma^2*delta/2) + V4th(c0)*(gamma^4/24) - W'(c0)*e4 + W''(c0)*(gamma*delta)"
      "+ W3rd(c0)*(-gamma^3/6) - X'(c0)*delta + X''(c0)*(gamma^2/2) - Y'(c0)*gamma + Z(c0))/G'(c0)")
    P(f"       = {str(E17)[:55]}")
    P(f"       = {float(E17):.12f}")
    P("    K2776 recorded: e17 ~= -7873.96 (prec130 e17_j 3-point flat)")
    P("")
    P("(4n) closed-form e18:")
    P(f"    J(c0)    = {str(J0)[:55]}")
    P(f"    Z'(c0)   = {str(Zc0)[:55]}   (= -Z_b(b0)/alpha, first alive)")
    P(f"    Y''(c0)  = {str(Ycc0)[:55]}   (= Y_bb(b0)/alpha^2, first alive)")
    P(f"    X3rd(c0) = {str(Xccc0)[:55]}   (= -X_bbb(b0)/alpha^3, first alive)")
    P(f"    W4th(c0) = {str(Wcccc0)[:55]}   (= W_bbbb(b0)/alpha^4, first alive)")
    P(f"    V5th(c0) = {str(Vccccc0)[:55]}   (= -V_bbbbb(b0)/alpha^5, first alive)")
    P(f"    U6th(c0) = {str(Ucccccc0)[:55]}   (= U_bbbbbb(b0)/alpha^6, first alive)")
    P(f"    T7th(c0) = {str(Tccccccc0)[:55]}   (= -T_bbbbbbb(b0)/alpha^7, first alive)")
    P(f"    S8th(c0) = {str(Scccccccc0)[:55]}   (= S_bbbbbbbb(b0)/alpha^8, first alive)")
    P(f"    R9th(c0) = {str(Rccccccccc0)[:55]}   (= -R_bbbbbbbbb(b0)/alpha^9, first alive)")
    P("    -- R 9th derivative FIRST ALIVE (R is degree 9 in b; r <= min(9,9) = 9:")
    P("    the R TOP derivative enters, and n=18 is the LAST order at which")
    P("    any new R-derivative can appear (r <= min(9, n-9) needs n >= 18)")
    P("    Q8th(c0) enters a THIRD time with d-multisets (1^7,3),(1^6,2^2)")
    P("    (constant reused); P8th(c0) = 0 identically (P deg 7; from n=15)")
    P("    N7th(c0) = 0 identically (N is degree 6 in b; continues from n=13)")
    P("e18 = (-H'(c0)*e17 + H''(c0)*(gamma*e16+delta*e15+e4*e14+e5*e13+e6*e12+e7*e11+e8*e10+e9^2/2) - K'(c0)*e16"
      "+ K''(c0)*(gamma*e15+delta*e14+e4*e13+e5*e12+e6*e11+e7*e10+e8*e9)"
      "+ K3rd(c0)*(-gamma^2*e14/2-gamma*delta*e13-gamma*e4*e12-gamma*e5*e11-gamma*e6*e10-gamma*e7*e9-gamma*e8^2/2-delta^2*e12/2-delta*e4*e11-delta*e5*e10-delta*e6*e9-delta*e7*e8-e4^2*e10/2-e4*e5*e9-e4*e6*e8-e4*e7^2/2-e5^2*e8/2-e5*e6*e7-e6^3/6)"
      "- L'(c0)*e15 + L''(c0)*(gamma*e14+delta*e13+e4*e12+e5*e11+e6*e10+e7*e9+e8^2/2)"
      "+ L3rd(c0)*(-gamma^2*e13/2-gamma*delta*e12-gamma*e4*e11-gamma*e5*e10-gamma*e6*e9-gamma*e7*e8-delta^2*e11/2-delta*e4*e10-delta*e5*e9-delta*e6*e8-delta*e7^2/2-e4^2*e9/2-e4*e5*e8-e4*e6*e7-e5^2*e7/2-e5*e6^2/2)"
      "+ L4th(c0)*(gamma^3*e12/6+gamma^2*delta*e11/2+gamma^2*e4*e10/2+gamma^2*e5*e9/2+gamma^2*e6*e8/2+gamma^2*e7^2/4+gamma*delta^2*e10/2+gamma*delta*e4*e9+gamma*delta*e5*e8+gamma*delta*e6*e7+gamma*e4^2*e8/2+gamma*e4*e5*e7+gamma*e4*e6^2/2+gamma*e5^2*e6/2+delta^3*e9/6+delta^2*e4*e8/2+delta^2*e5*e7/2+delta^2*e6^2/4+delta*e4^2*e7/2+delta*e4*e5*e6+delta*e5^3/6+e4^3*e6/6+e4^2*e5^2/4)"
      "- M'(c0)*e14 + M''(c0)*(gamma*e13+delta*e12+e4*e11+e5*e10+e6*e9+e7*e8)"
      "+ M3rd(c0)*(-gamma^2*e12/2-gamma*delta*e11-gamma*e4*e10-gamma*e5*e9-gamma*e6*e8-gamma*e7^2/2-delta^2*e10/2-delta*e4*e9-delta*e5*e8-delta*e6*e7-e4^2*e8/2-e4*e5*e7-e4*e6^2/2-e5^2*e6/2)"
      "+ M4th(c0)*(gamma^3*e11/6+gamma^2*delta*e10/2+gamma^2*e4*e9/2+gamma^2*e5*e8/2+gamma^2*e6*e7/2+gamma*delta^2*e9/2+gamma*delta*e4*e8+gamma*delta*e5*e7+gamma*delta*e6^2/2+gamma*e4^2*e7/2+gamma*e4*e5*e6+gamma*e5^3/6+delta^3*e8/6+delta^2*e4*e7/2+delta^2*e5*e6/2+delta*e4^2*e6/2+delta*e4*e5^2/2+e4^3*e5/6)"
      "+ M5th(c0)*(-gamma^4*e10/24-gamma^3*delta*e9/6-gamma^3*e4*e8/6-gamma^3*e5*e7/6-gamma^3*e6^2/12-gamma^2*delta^2*e8/4-gamma^2*delta*e4*e7/2-gamma^2*delta*e5*e6/2-gamma^2*e4^2*e6/4-gamma^2*e4*e5^2/4-gamma*delta^3*e7/6-gamma*delta^2*e4*e6/2-gamma*delta^2*e5^2/4-gamma*delta*e4^2*e5/2-gamma*e4^4/24-delta^4*e6/24-delta^3*e4*e5/6-delta^2*e4^3/12)"
      "- N'(c0)*e13 + N''(c0)*(gamma*e12+delta*e11+e4*e10+e5*e9+e6*e8+e7^2/2)"
      "+ N3rd(c0)*(-gamma^2*e11/2-gamma*delta*e10-gamma*e4*e9-gamma*e5*e8-gamma*e6*e7-delta^2*e9/2-delta*e4*e8-delta*e5*e7-delta*e6^2/2-e4^2*e7/2-e4*e5*e6-e5^3/6)"
      "+ N4th(c0)*(gamma^3*e10/6+gamma^2*delta*e9/2+gamma^2*e4*e8/2+gamma^2*e5*e7/2+gamma^2*e6^2/4+gamma*delta^2*e8/2+gamma*delta*e4*e7+gamma*delta*e5*e6+gamma*e4^2*e6/2+gamma*e4*e5^2/2+delta^3*e7/6+delta^2*e4*e6/2+delta^2*e5^2/4+delta*e4^2*e5/2+e4^4/24)"
      "+ N5th(c0)*(-gamma^4*e9/24-gamma^3*delta*e8/6-gamma^3*e4*e7/6-gamma^3*e5*e6/6-gamma^2*delta^2*e7/4-gamma^2*delta*e4*e6/2-gamma^2*delta*e5^2/4-gamma^2*e4^2*e5/4-gamma*delta^3*e6/6-gamma*delta^2*e4*e5/2-gamma*delta*e4^3/6-delta^4*e5/24-delta^3*e4^2/12)"
      "+ N6th(c0)*(gamma^5*e8/120+gamma^4*delta*e7/24+gamma^4*e4*e6/24+gamma^4*e5^2/48+gamma^3*delta^2*e6/12+gamma^3*delta*e4*e5/6+gamma^3*e4^3/36+gamma^2*delta^3*e5/12+gamma^2*delta^2*e4^2/8+gamma*delta^4*e4/24+delta^6/720)"
      "- P'(c0)*e12 + P''(c0)*(gamma*e11+delta*e10+e4*e9+e5*e8+e6*e7)"
      "+ P3rd(c0)*(-gamma^2*e10/2-gamma*delta*e9-gamma*e4*e8-gamma*e5*e7-gamma*e6^2/2-delta^2*e8/2-delta*e4*e7-delta*e5*e6-e4^2*e6/2-e4*e5^2/2)"
      "+ P4th(c0)*(gamma^3*e9/6+gamma^2*delta*e8/2+gamma^2*e4*e7/2+gamma^2*e5*e6/2+gamma*delta^2*e7/2+gamma*delta*e4*e6+gamma*delta*e5^2/2+gamma*e4^2*e5/2+delta^3*e6/6+delta^2*e4*e5/2+delta*e4^3/6)"
      "+ P5th(c0)*(-gamma^4*e8/24-gamma^3*delta*e7/6-gamma^3*e4*e6/6-gamma^3*e5^2/12-gamma^2*delta^2*e6/4-gamma^2*delta*e4*e5/2-gamma^2*e4^3/12-gamma*delta^3*e5/6-gamma*delta^2*e4^2/4-delta^4*e4/24)"
      "+ P6th(c0)*(gamma^5*e7/120+gamma^4*delta*e6/24+gamma^4*e4*e5/24+gamma^3*delta^2*e5/12+gamma^3*delta*e4^2/12+gamma^2*delta^3*e4/12+gamma*delta^5/120)"
      "+ P7th(c0)*(-gamma^6*e6/720-gamma^5*delta*e5/120-gamma^5*e4^2/240-gamma^4*delta^2*e4/48-gamma^3*delta^4/144)"
      "- Q'(c0)*e11 + Q''(c0)*(gamma*e10+delta*e9+e4*e8+e5*e7+e6^2/2)"
      "+ Q3rd(c0)*(-gamma^2*e9/2-gamma*delta*e8-gamma*e4*e7-gamma*e5*e6-delta^2*e7/2-delta*e4*e6-delta*e5^2/2-e4^2*e5/2)"
      "+ Q4th(c0)*(gamma^3*e8/6+gamma^2*delta*e7/2+gamma^2*e4*e6/2+gamma^2*e5^2/4+gamma*delta^2*e6/2+gamma*delta*e4*e5+gamma*e4^3/6+delta^3*e5/6+delta^2*e4^2/4)"
      "+ Q5th(c0)*(-gamma^4*e7/24-gamma^3*delta*e6/6-gamma^3*e4*e5/6-gamma^2*delta^2*e5/4-gamma^2*delta*e4^2/4-gamma*delta^3*e4/6-delta^5/120)"
      "+ Q6th(c0)*(gamma^5*e6/120+gamma^4*delta*e5/24+gamma^4*e4^2/48+gamma^3*delta^2*e4/12+gamma^2*delta^4/48)"
      "+ Q7th(c0)*(-gamma^6*e5/720-gamma^5*delta*e4/120-gamma^4*delta^3/144)"
      "+ Q8th(c0)*(gamma^7*e4/5040+gamma^6*delta^2/1440) - R'(c0)*e10 + R''(c0)*(gamma*e9+delta*e8+e4*e7+e5*e6)"
      "+ R3rd(c0)*(-gamma^2*e8/2-gamma*delta*e7-gamma*e4*e6-gamma*e5^2/2-delta^2*e6/2-delta*e4*e5-e4^3/6)"
      "+ R4th(c0)*(gamma^3*e7/6+gamma^2*delta*e6/2+gamma^2*e4*e5/2+gamma*delta^2*e5/2+gamma*delta*e4^2/2+delta^3*e4/6)"
      "+ R5th(c0)*(-gamma^4*e6/24-gamma^3*delta*e5/6-gamma^3*e4^2/12-gamma^2*delta^2*e4/4-gamma*delta^4/24)"
      "+ R6th(c0)*(gamma^5*e5/120+gamma^4*delta*e4/24+gamma^3*delta^3/36)"
      "+ R7th(c0)*(-gamma^6*e4/720-gamma^5*delta^2/240) + R8th(c0)*(gamma^7*delta/5040)"
      "+ R9th(c0)*(-gamma^9/362880) - S'(c0)*e9 + S''(c0)*(gamma*e8+delta*e7+e4*e6+e5^2/2)"
      "+ S3rd(c0)*(-gamma^2*e7/2-gamma*delta*e6-gamma*e4*e5-delta^2*e5/2-delta*e4^2/2)"
      "+ S4th(c0)*(gamma^3*e6/6+gamma^2*delta*e5/2+gamma^2*e4^2/4+gamma*delta^2*e4/2+delta^4/24)"
      "+ S5th(c0)*(-gamma^4*e5/24-gamma^3*delta*e4/6-gamma^2*delta^3/12)"
      "+ S6th(c0)*(gamma^5*e4/120+gamma^4*delta^2/48) + S7th(c0)*(-gamma^6*delta/720) + S8th(c0)*(gamma^8/40320)"
      "- T'(c0)*e8 + T''(c0)*(gamma*e7+delta*e6+e4*e5)"
      "+ T3rd(c0)*(-gamma^2*e6/2-gamma*delta*e5-gamma*e4^2/2-delta^2*e4/2)"
      "+ T4th(c0)*(gamma^3*e5/6+gamma^2*delta*e4/2+gamma*delta^3/6)"
      "+ T5th(c0)*(-gamma^4*e4/24-gamma^3*delta^2/12) + T6th(c0)*(gamma^5*delta/120) + T7th(c0)*(-gamma^7/5040)"
      "- U'(c0)*e7 + U''(c0)*(gamma*e6+delta*e5+e4^2/2) + U3rd(c0)*(-gamma^2*e5/2-gamma*delta*e4-delta^3/6)"
      "+ U4th(c0)*(gamma^3*e4/6+gamma^2*delta^2/4) + U5th(c0)*(-gamma^4*delta/24) + U6th(c0)*(gamma^6/720)"
      "- V'(c0)*e6 + V''(c0)*(gamma*e5+delta*e4) + V3rd(c0)*(-gamma^2*e4/2-gamma*delta^2/2)"
      "+ V4th(c0)*(gamma^3*delta/6) + V5th(c0)*(-gamma^5/120) - W'(c0)*e5 + W''(c0)*(gamma*e4+delta^2/2)"
      "+ W3rd(c0)*(-gamma^2*delta/2) + W4th(c0)*(gamma^4/24) - X'(c0)*e4 + X''(c0)*(gamma*delta)"
      "+ X3rd(c0)*(-gamma^3/6) - Y'(c0)*delta + Y''(c0)*(gamma^2/2) - Z'(c0)*gamma + J(c0))/G'(c0)")
    P(f"       = {str(E18)[:55]}")
    P(f"       = {float(E18):.12f}")
    P("    K2777 recorded: e18 ~= +16197.6 (prec130 e18_j 3-point flat)")
    P("")
    P("(4o) closed-form e19:")
    P(f"    E(c0)    = {str(E0)[:55]}")
    P(f"    J'(c0)   = {str(Jc0)[:55]}   (= -J_b(b0)/alpha, first alive)")
    P(f"    Z''(c0)  = {str(Zcc0)[:55]}   (= Z_bb(b0)/alpha^2, first alive)")
    P(f"    Y3rd(c0) = {str(Yccc0)[:55]}   (= -Y_bbb(b0)/alpha^3, first alive)")
    P(f"    X4th(c0) = {str(Xcccc0)[:55]}   (= X_bbbb(b0)/alpha^4, first alive)")
    P(f"    W5th(c0) = {str(Wccccc0)[:55]}   (= -W_bbbbb(b0)/alpha^5, first alive)")
    P(f"    V6th(c0) = {str(Vcccccc0)[:55]}   (= V_bbbbbb(b0)/alpha^6, first alive)")
    P(f"    U7th(c0) = {str(Uccccccc0)[:55]}   (= -U_bbbbbbb(b0)/alpha^7, first alive)")
    P(f"    T8th(c0) = {str(Tcccccccc0)[:55]}   (= T_bbbbbbbb(b0)/alpha^8, first alive)")
    P(f"    S9th(c0) = {str(Sccccccccc0)[:55]}   (= -S_bbbbbbbbb(b0)/alpha^9, first alive)")
    P("    -- S 9th derivative FIRST ALIVE (S is degree 10 in b; r <= min(10,9) = 9)")
    P("    R9th(c0) enters a SECOND time with d-multiset (1^8,2) (constant")
    P("    reused from n=18; no new R-derivative ever appears -- the R TOP")
    P("    derivative entered at n=18)")
    P("    Q8th(c0) enters a FOURTH time with d-multisets (1^7,4),(1^6,2,3),(1^5,2^3)")
    P("    (constant reused); P8th(c0) = 0 identically (P deg 7; from n=15)")
    P("    N7th(c0) = 0 identically (N is degree 6 in b; continues from n=13)")
    P("e19 = (-H'(c0)*e18 + H''(c0)*(gamma*e17+delta*e16+e4*e15+e5*e14+e6*e13+e7*e12+e8*e11+e9*e10) - K'(c0)*e17"
      "+ K''(c0)*(gamma*e16+delta*e15+e4*e14+e5*e13+e6*e12+e7*e11+e8*e10+e9^2/2)"
      "+ K3rd(c0)*(-gamma^2*e15/2-gamma*delta*e14-gamma*e4*e13-gamma*e5*e12-gamma*e6*e11-gamma*e7*e10-gamma*e8*e9-delta^2*e13/2-delta*e4*e12-delta*e5*e11-delta*e6*e10-delta*e7*e9-delta*e8^2/2-e4^2*e11/2-e4*e5*e10-e4*e6*e9-e4*e7*e8-e5^2*e9/2-e5*e6*e8-e5*e7^2/2-e6^2*e7/2)"
      "- L'(c0)*e16 + L''(c0)*(gamma*e15+delta*e14+e4*e13+e5*e12+e6*e11+e7*e10+e8*e9)"
      "+ L3rd(c0)*(-gamma^2*e14/2-gamma*delta*e13-gamma*e4*e12-gamma*e5*e11-gamma*e6*e10-gamma*e7*e9-gamma*e8^2/2-delta^2*e12/2-delta*e4*e11-delta*e5*e10-delta*e6*e9-delta*e7*e8-e4^2*e10/2-e4*e5*e9-e4*e6*e8-e4*e7^2/2-e5^2*e8/2-e5*e6*e7-e6^3/6)"
      "+ L4th(c0)*(gamma^3*e13/6+gamma^2*delta*e12/2+gamma^2*e4*e11/2+gamma^2*e5*e10/2+gamma^2*e6*e9/2+gamma^2*e7*e8/2+gamma*delta^2*e11/2+gamma*delta*e4*e10+gamma*delta*e5*e9+gamma*delta*e6*e8+gamma*delta*e7^2/2+gamma*e4^2*e9/2+gamma*e4*e5*e8+gamma*e4*e6*e7+gamma*e5^2*e7/2+gamma*e5*e6^2/2+delta^3*e10/6+delta^2*e4*e9/2+delta^2*e5*e8/2+delta^2*e6*e7/2+delta*e4^2*e8/2+delta*e4*e5*e7+delta*e4*e6^2/2+delta*e5^2*e6/2+e4^3*e7/6+e4^2*e5*e6/2+e4*e5^3/6)"
      "- M'(c0)*e15 + M''(c0)*(gamma*e14+delta*e13+e4*e12+e5*e11+e6*e10+e7*e9+e8^2/2)"
      "+ M3rd(c0)*(-gamma^2*e13/2-gamma*delta*e12-gamma*e4*e11-gamma*e5*e10-gamma*e6*e9-gamma*e7*e8-delta^2*e11/2-delta*e4*e10-delta*e5*e9-delta*e6*e8-delta*e7^2/2-e4^2*e9/2-e4*e5*e8-e4*e6*e7-e5^2*e7/2-e5*e6^2/2)"
      "+ M4th(c0)*(gamma^3*e12/6+gamma^2*delta*e11/2+gamma^2*e4*e10/2+gamma^2*e5*e9/2+gamma^2*e6*e8/2+gamma^2*e7^2/4+gamma*delta^2*e10/2+gamma*delta*e4*e9+gamma*delta*e5*e8+gamma*delta*e6*e7+gamma*e4^2*e8/2+gamma*e4*e5*e7+gamma*e4*e6^2/2+gamma*e5^2*e6/2+delta^3*e9/6+delta^2*e4*e8/2+delta^2*e5*e7/2+delta^2*e6^2/4+delta*e4^2*e7/2+delta*e4*e5*e6+delta*e5^3/6+e4^3*e6/6+e4^2*e5^2/4)"
      "+ M5th(c0)*(-gamma^4*e11/24-gamma^3*delta*e10/6-gamma^3*e4*e9/6-gamma^3*e5*e8/6-gamma^3*e6*e7/6-gamma^2*delta^2*e9/4-gamma^2*delta*e4*e8/2-gamma^2*delta*e5*e7/2-gamma^2*delta*e6^2/4-gamma^2*e4^2*e7/4-gamma^2*e4*e5*e6/2-gamma^2*e5^3/12-gamma*delta^3*e8/6-gamma*delta^2*e4*e7/2-gamma*delta^2*e5*e6/2-gamma*delta*e4^2*e6/2-gamma*delta*e4*e5^2/2-gamma*e4^3*e5/6-delta^4*e7/24-delta^3*e4*e6/6-delta^3*e5^2/12-delta^2*e4^2*e5/4-delta*e4^4/24)"
      "- N'(c0)*e14 + N''(c0)*(gamma*e13+delta*e12+e4*e11+e5*e10+e6*e9+e7*e8)"
      "+ N3rd(c0)*(-gamma^2*e12/2-gamma*delta*e11-gamma*e4*e10-gamma*e5*e9-gamma*e6*e8-gamma*e7^2/2-delta^2*e10/2-delta*e4*e9-delta*e5*e8-delta*e6*e7-e4^2*e8/2-e4*e5*e7-e4*e6^2/2-e5^2*e6/2)"
      "+ N4th(c0)*(gamma^3*e11/6+gamma^2*delta*e10/2+gamma^2*e4*e9/2+gamma^2*e5*e8/2+gamma^2*e6*e7/2+gamma*delta^2*e9/2+gamma*delta*e4*e8+gamma*delta*e5*e7+gamma*delta*e6^2/2+gamma*e4^2*e7/2+gamma*e4*e5*e6+gamma*e5^3/6+delta^3*e8/6+delta^2*e4*e7/2+delta^2*e5*e6/2+delta*e4^2*e6/2+delta*e4*e5^2/2+e4^3*e5/6)"
      "+ N5th(c0)*(-gamma^4*e10/24-gamma^3*delta*e9/6-gamma^3*e4*e8/6-gamma^3*e5*e7/6-gamma^3*e6^2/12-gamma^2*delta^2*e8/4-gamma^2*delta*e4*e7/2-gamma^2*delta*e5*e6/2-gamma^2*e4^2*e6/4-gamma^2*e4*e5^2/4-gamma*delta^3*e7/6-gamma*delta^2*e4*e6/2-gamma*delta^2*e5^2/4-gamma*delta*e4^2*e5/2-gamma*e4^4/24-delta^4*e6/24-delta^3*e4*e5/6-delta^2*e4^3/12)"
      "+ N6th(c0)*(gamma^5*e9/120+gamma^4*delta*e8/24+gamma^4*e4*e7/24+gamma^4*e5*e6/24+gamma^3*delta^2*e7/12+gamma^3*delta*e4*e6/6+gamma^3*delta*e5^2/12+gamma^3*e4^2*e5/12+gamma^2*delta^3*e6/12+gamma^2*delta^2*e4*e5/4+gamma^2*delta*e4^3/12+gamma*delta^4*e5/24+gamma*delta^3*e4^2/12+delta^5*e4/120)"
      "- P'(c0)*e13 + P''(c0)*(gamma*e12+delta*e11+e4*e10+e5*e9+e6*e8+e7^2/2)"
      "+ P3rd(c0)*(-gamma^2*e11/2-gamma*delta*e10-gamma*e4*e9-gamma*e5*e8-gamma*e6*e7-delta^2*e9/2-delta*e4*e8-delta*e5*e7-delta*e6^2/2-e4^2*e7/2-e4*e5*e6-e5^3/6)"
      "+ P4th(c0)*(gamma^3*e10/6+gamma^2*delta*e9/2+gamma^2*e4*e8/2+gamma^2*e5*e7/2+gamma^2*e6^2/4+gamma*delta^2*e8/2+gamma*delta*e4*e7+gamma*delta*e5*e6+gamma*e4^2*e6/2+gamma*e4*e5^2/2+delta^3*e7/6+delta^2*e4*e6/2+delta^2*e5^2/4+delta*e4^2*e5/2+e4^4/24)"
      "+ P5th(c0)*(-gamma^4*e9/24-gamma^3*delta*e8/6-gamma^3*e4*e7/6-gamma^3*e5*e6/6-gamma^2*delta^2*e7/4-gamma^2*delta*e4*e6/2-gamma^2*delta*e5^2/4-gamma^2*e4^2*e5/4-gamma*delta^3*e6/6-gamma*delta^2*e4*e5/2-gamma*delta*e4^3/6-delta^4*e5/24-delta^3*e4^2/12)"
      "+ P6th(c0)*(gamma^5*e8/120+gamma^4*delta*e7/24+gamma^4*e4*e6/24+gamma^4*e5^2/48+gamma^3*delta^2*e6/12+gamma^3*delta*e4*e5/6+gamma^3*e4^3/36+gamma^2*delta^3*e5/12+gamma^2*delta^2*e4^2/8+gamma*delta^4*e4/24+delta^6/720)"
      "+ P7th(c0)*(-gamma^6*e7/720-gamma^5*delta*e6/120-gamma^5*e4*e5/120-gamma^4*delta^2*e5/48-gamma^4*delta*e4^2/48-gamma^3*delta^3*e4/36-gamma^2*delta^5/240)"
      "- Q'(c0)*e12 + Q''(c0)*(gamma*e11+delta*e10+e4*e9+e5*e8+e6*e7)"
      "+ Q3rd(c0)*(-gamma^2*e10/2-gamma*delta*e9-gamma*e4*e8-gamma*e5*e7-gamma*e6^2/2-delta^2*e8/2-delta*e4*e7-delta*e5*e6-e4^2*e6/2-e4*e5^2/2)"
      "+ Q4th(c0)*(gamma^3*e9/6+gamma^2*delta*e8/2+gamma^2*e4*e7/2+gamma^2*e5*e6/2+gamma*delta^2*e7/2+gamma*delta*e4*e6+gamma*delta*e5^2/2+gamma*e4^2*e5/2+delta^3*e6/6+delta^2*e4*e5/2+delta*e4^3/6)"
      "+ Q5th(c0)*(-gamma^4*e8/24-gamma^3*delta*e7/6-gamma^3*e4*e6/6-gamma^3*e5^2/12-gamma^2*delta^2*e6/4-gamma^2*delta*e4*e5/2-gamma^2*e4^3/12-gamma*delta^3*e5/6-gamma*delta^2*e4^2/4-delta^4*e4/24)"
      "+ Q6th(c0)*(gamma^5*e7/120+gamma^4*delta*e6/24+gamma^4*e4*e5/24+gamma^3*delta^2*e5/12+gamma^3*delta*e4^2/12+gamma^2*delta^3*e4/12+gamma*delta^5/120)"
      "+ Q7th(c0)*(-gamma^6*e6/720-gamma^5*delta*e5/120-gamma^5*e4^2/240-gamma^4*delta^2*e4/48-gamma^3*delta^4/144)"
      "+ Q8th(c0)*(gamma^7*e5/5040+gamma^6*delta*e4/720+gamma^5*delta^3/720) - R'(c0)*e11"
      "+ R''(c0)*(gamma*e10+delta*e9+e4*e8+e5*e7+e6^2/2)"
      "+ R3rd(c0)*(-gamma^2*e9/2-gamma*delta*e8-gamma*e4*e7-gamma*e5*e6-delta^2*e7/2-delta*e4*e6-delta*e5^2/2-e4^2*e5/2)"
      "+ R4th(c0)*(gamma^3*e8/6+gamma^2*delta*e7/2+gamma^2*e4*e6/2+gamma^2*e5^2/4+gamma*delta^2*e6/2+gamma*delta*e4*e5+gamma*e4^3/6+delta^3*e5/6+delta^2*e4^2/4)"
      "+ R5th(c0)*(-gamma^4*e7/24-gamma^3*delta*e6/6-gamma^3*e4*e5/6-gamma^2*delta^2*e5/4-gamma^2*delta*e4^2/4-gamma*delta^3*e4/6-delta^5/120)"
      "+ R6th(c0)*(gamma^5*e6/120+gamma^4*delta*e5/24+gamma^4*e4^2/48+gamma^3*delta^2*e4/12+gamma^2*delta^4/48)"
      "+ R7th(c0)*(-gamma^6*e5/720-gamma^5*delta*e4/120-gamma^4*delta^3/144)"
      "+ R8th(c0)*(gamma^7*e4/5040+gamma^6*delta^2/1440) + R9th(c0)*(-gamma^8*delta/40320) - S'(c0)*e10"
      "+ S''(c0)*(gamma*e9+delta*e8+e4*e7+e5*e6)"
      "+ S3rd(c0)*(-gamma^2*e8/2-gamma*delta*e7-gamma*e4*e6-gamma*e5^2/2-delta^2*e6/2-delta*e4*e5-e4^3/6)"
      "+ S4th(c0)*(gamma^3*e7/6+gamma^2*delta*e6/2+gamma^2*e4*e5/2+gamma*delta^2*e5/2+gamma*delta*e4^2/2+delta^3*e4/6)"
      "+ S5th(c0)*(-gamma^4*e6/24-gamma^3*delta*e5/6-gamma^3*e4^2/12-gamma^2*delta^2*e4/4-gamma*delta^4/24)"
      "+ S6th(c0)*(gamma^5*e5/120+gamma^4*delta*e4/24+gamma^3*delta^3/36)"
      "+ S7th(c0)*(-gamma^6*e4/720-gamma^5*delta^2/240) + S8th(c0)*(gamma^7*delta/5040)"
      "+ S9th(c0)*(-gamma^9/362880) - T'(c0)*e9 + T''(c0)*(gamma*e8+delta*e7+e4*e6+e5^2/2)"
      "+ T3rd(c0)*(-gamma^2*e7/2-gamma*delta*e6-gamma*e4*e5-delta^2*e5/2-delta*e4^2/2)"
      "+ T4th(c0)*(gamma^3*e6/6+gamma^2*delta*e5/2+gamma^2*e4^2/4+gamma*delta^2*e4/2+delta^4/24)"
      "+ T5th(c0)*(-gamma^4*e5/24-gamma^3*delta*e4/6-gamma^2*delta^3/12)"
      "+ T6th(c0)*(gamma^5*e4/120+gamma^4*delta^2/48) + T7th(c0)*(-gamma^6*delta/720) + T8th(c0)*(gamma^8/40320)"
      "- U'(c0)*e8 + U''(c0)*(gamma*e7+delta*e6+e4*e5)"
      "+ U3rd(c0)*(-gamma^2*e6/2-gamma*delta*e5-gamma*e4^2/2-delta^2*e4/2)"
      "+ U4th(c0)*(gamma^3*e5/6+gamma^2*delta*e4/2+gamma*delta^3/6)"
      "+ U5th(c0)*(-gamma^4*e4/24-gamma^3*delta^2/12) + U6th(c0)*(gamma^5*delta/120) + U7th(c0)*(-gamma^7/5040)"
      "- V'(c0)*e7 + V''(c0)*(gamma*e6+delta*e5+e4^2/2) + V3rd(c0)*(-gamma^2*e5/2-gamma*delta*e4-delta^3/6)"
      "+ V4th(c0)*(gamma^3*e4/6+gamma^2*delta^2/4) + V5th(c0)*(-gamma^4*delta/24) + V6th(c0)*(gamma^6/720)"
      "- W'(c0)*e6 + W''(c0)*(gamma*e5+delta*e4) + W3rd(c0)*(-gamma^2*e4/2-gamma*delta^2/2)"
      "+ W4th(c0)*(gamma^3*delta/6) + W5th(c0)*(-gamma^5/120) - X'(c0)*e5 + X''(c0)*(gamma*e4+delta^2/2)"
      "+ X3rd(c0)*(-gamma^2*delta/2) + X4th(c0)*(gamma^4/24) - Y'(c0)*e4 + Y''(c0)*(gamma*delta)"
      "+ Y3rd(c0)*(-gamma^3/6) - Z'(c0)*delta + Z''(c0)*(gamma^2/2) - J'(c0)*gamma + E(c0))/G'(c0)")
    P(f"       = {str(E19)[:55]}")
    P(f"       = {float(E19):.12f}")
    P("    K2788 recorded: e19 ~= -33483 (prec130 e19_j 3-point trend)")
    P("    K2789 3rd independent estimate: -33482.85 (D-corrected C18 inversion)")
    P("(5) 60-digit Newton crossings: gamma_j = gamma + delta/j + e4/j^2"
      " + e5/j^3 + e6/j^4 + e7/j^5 + e8/j^6 + e9/j^7 + e10/j^8 + e11/j^9"
      " + e12/j^10 + e13/j^11 + e14/j^12 + e15/j^13 + e16/j^14 + e17/j^15"
      " + e18/j^16 + e19/j^17:")
    for j in (52404, 2781506, 12404542, 17216060, 10 ** 8, 10 ** 9,
              23588138, 31585695, 39583252, 58764405):
        x, res = newton_crossing(j)
        gj = -j * (x - ALPHA * j - C0)
        e5j = (gj - GAMMA - DELTA / j - E4 / (j * j)) * j ** 3
        e6j = (gj - GAMMA - DELTA / j - E4 / (j * j) - E5 / (j ** 3)) * j ** 4
        e7j = (gj - GAMMA - DELTA / j - E4 / (j * j) - E5 / (j ** 3)
               - E6 / (j ** 4)) * j ** 5
        e8j = (gj - GAMMA - DELTA / j - E4 / (j * j) - E5 / (j ** 3)
               - E6 / (j ** 4) - E7 / (j ** 5)) * j ** 6
        e9j = (gj - GAMMA - DELTA / j - E4 / (j * j) - E5 / (j ** 3)
               - E6 / (j ** 4) - E7 / (j ** 5) - E8 / (j ** 6)) * j ** 7
        e10j = (gj - GAMMA - DELTA / j - E4 / (j * j) - E5 / (j ** 3)
                - E6 / (j ** 4) - E7 / (j ** 5) - E8 / (j ** 6)
                - E9 / (j ** 7)) * j ** 8
        e11j = (gj - GAMMA - DELTA / j - E4 / (j * j) - E5 / (j ** 3)
                - E6 / (j ** 4) - E7 / (j ** 5) - E8 / (j ** 6)
                - E9 / (j ** 7) - E10 / (j ** 8)) * j ** 9
        e12j = (gj - GAMMA - DELTA / j - E4 / (j * j) - E5 / (j ** 3)
                - E6 / (j ** 4) - E7 / (j ** 5) - E8 / (j ** 6)
                - E9 / (j ** 7) - E10 / (j ** 8) - E11 / (j ** 9)) * j ** 10
        e13j = (gj - GAMMA - DELTA / j - E4 / (j * j) - E5 / (j ** 3)
                - E6 / (j ** 4) - E7 / (j ** 5) - E8 / (j ** 6)
                - E9 / (j ** 7) - E10 / (j ** 8) - E11 / (j ** 9)
                - E12 / (j ** 10)) * j ** 11
        e14j = (gj - GAMMA - DELTA / j - E4 / (j * j) - E5 / (j ** 3)
                - E6 / (j ** 4) - E7 / (j ** 5) - E8 / (j ** 6)
                - E9 / (j ** 7) - E10 / (j ** 8) - E11 / (j ** 9)
                - E12 / (j ** 10) - E13 / (j ** 11)) * j ** 12
        e15j = (gj - GAMMA - DELTA / j - E4 / (j * j) - E5 / (j ** 3)
                - E6 / (j ** 4) - E7 / (j ** 5) - E8 / (j ** 6)
                - E9 / (j ** 7) - E10 / (j ** 8) - E11 / (j ** 9)
                - E12 / (j ** 10) - E13 / (j ** 11) - E14 / (j ** 12)) * j ** 13
        e16j = (gj - GAMMA - DELTA / j - E4 / (j * j) - E5 / (j ** 3)
                - E6 / (j ** 4) - E7 / (j ** 5) - E8 / (j ** 6)
                - E9 / (j ** 7) - E10 / (j ** 8) - E11 / (j ** 9)
                - E12 / (j ** 10) - E13 / (j ** 11) - E14 / (j ** 12)
                - E15 / (j ** 13)) * j ** 14
        e17j = (gj - GAMMA - DELTA / j - E4 / (j * j) - E5 / (j ** 3)
                - E6 / (j ** 4) - E7 / (j ** 5) - E8 / (j ** 6)
                - E9 / (j ** 7) - E10 / (j ** 8) - E11 / (j ** 9)
                - E12 / (j ** 10) - E13 / (j ** 11) - E14 / (j ** 12)
                - E15 / (j ** 13) - E16 / (j ** 14)) * j ** 15
        e18j = (gj - GAMMA - DELTA / j - E4 / (j * j) - E5 / (j ** 3)
                - E6 / (j ** 4) - E7 / (j ** 5) - E8 / (j ** 6)
                - E9 / (j ** 7) - E10 / (j ** 8) - E11 / (j ** 9)
                - E12 / (j ** 10) - E13 / (j ** 11) - E14 / (j ** 12)
                - E15 / (j ** 13) - E16 / (j ** 14) - E17 / (j ** 15)) * j ** 16
        e19j = (gj - GAMMA - DELTA / j - E4 / (j * j) - E5 / (j ** 3)
                - E6 / (j ** 4) - E7 / (j ** 5) - E8 / (j ** 6)
                - E9 / (j ** 7) - E10 / (j ** 8) - E11 / (j ** 9)
                - E12 / (j ** 10) - E13 / (j ** 11) - E14 / (j ** 12)
                - E15 / (j ** 13) - E16 / (j ** 14) - E17 / (j ** 15)
                - E18 / (j ** 16)) * j ** 17
        e20j = (gj - GAMMA - DELTA / j - E4 / (j * j) - E5 / (j ** 3)
                - E6 / (j ** 4) - E7 / (j ** 5) - E8 / (j ** 6)
                - E9 / (j ** 7) - E10 / (j ** 8) - E11 / (j ** 9)
                - E12 / (j ** 10) - E13 / (j ** 11) - E14 / (j ** 12)
                - E15 / (j ** 13) - E16 / (j ** 14) - E17 / (j ** 15)
                - E18 / (j ** 16) - E19 / (j ** 17)) * j ** 18
        P(f"    j={j:>11}: T_lo(x*)-1 = {float(res):+.2e}  gamma_j = {float(gj):.12f}"
          f"  e18_j = {float(e18j):+.4f}  e19_j = {float(e19j):+.4f}"
          f"  e20_j = {float(e20j):+.2f}")
    P("")
    P(f"SUMMARY: e19 = {str(E19)[:55]}")
    P(f"  x*(j) = alpha* j + c0 - gamma/j + d2/j^2 + d3/j^3 + d4/j^4 + d5/j^5"
      f" + d6/j^6 + d7/j^7 + d8/j^8 + d9/j^9 + d10/j^10 + d11/j^11"
      f" + d12/j^12 + d13/j^13 + d14/j^14 + d15/j^15 + d16/j^16"
      f" + d17/j^17 + d18/j^18 + O(j^-19),")
    P(f"  d18 = -e19 = {float(D18):.12f}")
    P(f"  gamma_j = gamma + delta/j + e4/j^2 + e5/j^3 + e6/j^4 + e7/j^5"
      f" + e8/j^6 + e9/j^7 + e10/j^8 + e11/j^9 + e12/j^10 + e13/j^11"
      f" + e14/j^12 + e15/j^13 + e16/j^14 + e17/j^15 + e18/j^16"
      f" + e19/j^17 + O(j^-18)"
      "  [PROVED-level derivation, 60-digit]")
    sys.stdout.write("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
