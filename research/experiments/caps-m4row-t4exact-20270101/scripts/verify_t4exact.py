#!/usr/bin/env python3
"""verify_t4exact.py - Theorem T4-EXACT verification kit (K8413, fast lane).

Theorem T4-EXACT (universal, hand proof):
    For all integers a >= 6, v >= 0:
        d_4(0)|(a,v) = 0  <=>  0 <= v <= (a-5)//4,
    strictly positive outside that band.

d_k(0)|(a,v) = sum_{j=0}^{k} (-1)^(k-j) C(k,j) NumL_a(a,j,v), NumL(0) = 0,
so d_4 = NumL(4) - 4 NumL(3) + 6 NumL(2) - 4 NumL(1).

Proof regimes (band := (a-5)//4, v1 := (a-4)//3 + 1):
(i)   v <= band: DK-ZEROS k=4 (K8406): all four NumL vanish -> d_4 = 0.
(ii)  band < v < v1: NumL(1)=NumL(2)=NumL(3)=0 (T1 K8404 / BOARD-ZEROS
      K8406), so d_4 = NumL(4) > 0 by TT-POSITIVITY-T18 t=4 (K8407).
(iii) v >= v1: tail bracket 6NumL(2)-4NumL(1) >= 0 (three sub-ranges;
      v >= a-1 via K8409-method certificate B_4), and PAIR-43
      (3(4v-m) - 4(3v-m) = m >= 0) gives
      NumL(4) - 4 NumL(3) >= W_3 F_a(v) / (3^(a-4) (3v-a+4)),
      F_a(v) := 4^(a-4) Q_4(v) - 4*3^(a-4) Q_3(v)(3v-a+4) > 0
      by Lemma F-POS: with s = 3v-a+3 >= 0, u = a-3+s:
      27 F = 4^(a-4) R_4(a,s) - 4*3^(a-4) R_3(a,s),
      R_4/R_3 cubic in s with coefficients P_i/S_i (polys in a);
      for a >= 6, (3/4)^(a-4) <= 9/16 and S_i(a) > 0 give
      27F >= 4^(a-4) * sum_i (E_i(a)/4) s^i, E_i = 4P_i - 9S_i,
      and S_i, E_i have all-positive Taylor certificates at a = 6
      -> positive for all real a >= 6 -> F > 0 for all s >= 0.

Gates (exact integer/Fraction, stdlib only, deterministic, fail-closed):
  G1-REG    engine regression; T-FACTOR product forms per-a complete;
            Q closed forms vs K8406 Q_poly bivariate grids (complete).
  G2-BAND   regime (i) incl. six-summand vanishing mechanism.
  G3-MID1   regime (ii).
  G4-OUT    regime (iii): PAIR-43, s-decomposition, P/S/E identities,
            Taylor certificates, exponential bound, tail bracket B_4.
  G5-CENSUS zero set exact match, a in [6,30] x v in [0,50] + sparse.
  G5X-EXT   extended census a in [6,60] x v in [0,150].
  G6-DKX    DK-ZEROS cross-tie k in {1,..,5} + EXACT converse k=2,3,4.

Usage:
  python3 verify_t4exact.py [output.json]        run gates, write report
  python3 verify_t4exact.py --tamper NAME         tamper test (expect exit 1)
"""
import sys, json
from fractions import Fraction as Fr
from math import comb

def prodr(xs):
    r = 1
    for x in xs:
        r *= x
    return r

# ---------------- engine (independent integer implementation) ----------------
def NumL_a(a, t, v):
    N = t * (v + 1); tv = t * v
    t1 = prodr(N - j for j in range(4, a)) * prodr(tv - i for i in range(0, 4))
    t2 = (t - 1) * t * prodr(N - j for j in range(4, a)) * prodr(tv - i for i in range(0, 3))
    t3 = tv * prodr(N - j for j in range(1, a))
    t4 = (t - a) * t * prodr(N - j for j in range(1, a))
    t5 = prodr(tv - i for i in range(0, a))
    t6 = (t - 1) * t * prodr(tv - i for i in range(0, a - 1))
    return 4 * t1 + 2 * t2 - 2 * t3 - t4 - 2 * t5 - t6

def NumL6(a, t, v):
    """the six summands of NumL_a (for the band mechanism gate)"""
    N = t * (v + 1); tv = t * v
    t1 = prodr(N - j for j in range(4, a)) * prodr(tv - i for i in range(0, 4))
    t2 = (t - 1) * t * prodr(N - j for j in range(4, a)) * prodr(tv - i for i in range(0, 3))
    t3 = tv * prodr(N - j for j in range(1, a))
    t4 = (t - a) * t * prodr(N - j for j in range(1, a))
    t5 = prodr(tv - i for i in range(0, a))
    t6 = (t - 1) * t * prodr(tv - i for i in range(0, a - 1))
    return (4 * t1, 2 * t2, -2 * t3, -t4, -2 * t5, -t6)

def diff(k, t0, a, v):
    return sum((-1) ** (k - j) * comb(k, j) * NumL_a(a, t0 + j, v) for j in range(k + 1))

# ---------------- closed forms ----------------
def Q2(a, v): return 12 * (a - 5) * v - 2 * a * a + 10 * a + 4
def Q3(a, v):
    return (81 * (a - 5) * v * v - 9 * (2 * a * a - 15 * a + 25) * v
            + 2 * (a ** 3 - 9 * a * a + 29 * a - 33))
def Q4(a, v):
    return (768 * (a - 5) * v ** 3 - 192 * ((a - 5) ** 2 + 2) * v * v
            + 32 * (a - 4) * ((a - 4) ** 2 + 2) * v
            - (2 * a ** 4 - 32 * a ** 3 + 178 * a * a - 436 * a + 432))
def W1(a, v): return prodr(v - m for m in range(0, a - 1))
def W2(a, v): return prodr(2 * v - m for m in range(0, a - 2))
def W3(a, v): return prodr(3 * v - m for m in range(0, a - 3))
def W4(a, v): return prodr(4 * v - m for m in range(0, a - 4))
def T1(a, v): return 3 * (a - 5) * W1(a, v)

def band4(a): return (a - 5) // 4
def v1(a): return (a - 4) // 3 + 1

# K8406 T-FACTOR Q_poly (published product formula), used to tie the
# closed forms to the T-FACTOR theorem statement.
def ptrim(p):
    while p and p[-1] == 0: p = p[:-1]
    return p if p else [Fr(0)]
def padd(p, q):
    r = [Fr(0)] * max(len(p), len(q))
    for i, c in enumerate(p): r[i] += c
    for i, c in enumerate(q): r[i] += c
    return ptrim(r)
def pmul(p, q):
    r = [Fr(0)] * (len(p) + len(q) - 1)
    for i, c in enumerate(p):
        if c == 0: continue
        for j, d in enumerate(q): r[i + j] += c * d
    return ptrim(r)
def pscale(p, s): return ptrim([c * s for c in p])
def peval(p, x):
    r = Fr(0)
    for c in reversed(p): r = r * x + c
    return r
def plin(c1, c0): return ptrim([Fr(c0), Fr(c1)])
def Q_poly(a_, t_):
    A = [Fr(1)]
    for i in range(max(0, 4 - t_), 4): A = pmul(A, plin(t_, -i))
    B = [Fr(1)]
    for i in range(max(0, 4 - t_), 3): B = pmul(B, plin(t_, -i))
    L = [Fr(1)]
    for s in range(1, max(0, t_ - 4) + 1): L = pmul(L, plin(t_, s))
    C = [Fr(1)]
    for s in range(1, t_): C = pmul(C, plin(t_, s))
    D = [Fr(1)]
    for s in range(0, t_): D = pmul(D, padd(plin(t_, t_), plin(0, -a_ - s)))
    E = [Fr(1)]
    for s in range(0, t_ - 1): E = pmul(E, padd(plin(t_, t_), plin(0, -a_ - s)))
    q1 = pmul(padd(pscale(A, 4), pscale(B, 2 * (t_ - 1) * t_)), L)
    q2 = pmul(C, ptrim([Fr(t_ * (a_ - t_)), Fr(-2 * t_)]))
    q3 = pscale(D, -2)
    q4 = pscale(E, -(t_ - 1) * t_)
    return ptrim(padd(padd(q1, q2), padd(q3, q4)))

# ---------------- F-POS objects ----------------
def Ffun(a, v):
    """F_a(v) at rational v."""
    v = Fr(v)
    return (Fr(4) ** (a - 4) * Q4(a, v)
            - 4 * Fr(3) ** (a - 4) * Q3(a, v) * (3 * v - a + 4))
def R4(a, s):
    u = a - 3 + s
    return (768 * (a - 5) * u ** 3 - 576 * ((a - 5) ** 2 + 2) * u * u
            + 288 * (a - 4) * ((a - 4) ** 2 + 2) * u
            - 27 * (2 * a ** 4 - 32 * a ** 3 + 178 * a * a - 436 * a + 432))
def R3(a, s):
    u = a - 3 + s
    return ((243 * (a - 5) * u * u - 81 * (2 * a * a - 15 * a + 25) * u
             + 54 * (a ** 3 - 9 * a * a + 29 * a - 33)) * (s + 1))
# s-coefficient closed forms (bivariate identities, grid-verified in G4):
P = [[14256, -31428, 19962, -4992, 426],
     [-31104, 38592, -13824, 1440],
     [19008, -12672, 1728],
     [-3840, 768]]
S = [[-6642, 5373, -1458, 135],
     [-1377, 2700, -1134, 135],
     [4050, -2430, 324],
     [-1215, 243]]
# Taylor certificates at a = 6 (all coefficients positive):
P_TAY = [[18144, 37044, 22122, 5232, 426],
         [13824, 28224, 12096, 1440],
         [5184, 8064, 1728],
         [768, 768]]
S_TAY = [[2268, 2457, 972, 135],
         [3159, 3672, 1296, 135],
         [1134, 1458, 324],
         [243, 243]]
E_TAY = [[52164, 126063, 79740, 19713, 1704],
         [26865, 79848, 36720, 4545],
         [10530, 19134, 3996],
         [885, 885]]

def B4(a, v):
    """tail certificate: 6 NumL(2) - 4 NumL(1) >= 6*prod(v-m)*B_4(v), v >= a-1."""
    return 2 ** (a - 2) * Q2(a, v) - 2 * (a - 5) * (v - a + 2)

def pair43_gap(m):
    """PAIR-43 factor gap: 3(4v-m) - 4(3v-m) = m (independent of v)."""
    return 3 * (4 * 7 - m) - 4 * (3 * 7 - m) - m

# ---------------- gate framework ----------------
class Gate:
    def __init__(self, name):
        self.name = name; self.checks = 0; self.errors = []
    def check(self, cond, msg):
        self.checks += 1
        if not cond:
            self.errors.append(msg)
            if len(self.errors) > 5:
                raise SystemExit("GATE %s FAILED (first errors: %s)"
                                 % (self.name, self.errors[:3]))
        return cond

def poly_eval_int(coeffs, x):
    r = 0
    for c in reversed(coeffs): r = r * x + c
    return r

def run_gates():
    gates = []

    # ============ G1-REG ============
    g = Gate("G1-REG")
    for a in range(6, 31):                       # NumL(0) == 0
        for v in range(0, 51):
            g.check(NumL_a(a, 0, v) == 0, "NumL(0) nonzero %d %d" % (a, v))
    for a in range(6, 41):                       # T1 closed form, per-a complete
        for v in range(0, a + 1):
            g.check(NumL_a(a, 1, v) == T1(a, v), "T1 %d %d" % (a, v))
    for t in (2, 3, 4):                          # T-FACTOR per-a complete
        Wf = {2: W2, 3: W3, 4: W4}[t]
        Qf = {2: Q2, 3: Q3, 4: Q4}[t]
        for a in range(6, 41):
            for v in range(0, a + 1):
                g.check(NumL_a(a, t, v) == Wf(a, v) * Qf(a, v),
                        "TFACTOR t=%d %d %d" % (t, a, v))
    # Q closed forms == K8406 Q_poly, bivariate grids (complete:
    # t=4: deg_a<=4, deg_v=3 -> 20 pts <= 8*5; t=3: 16 <= 5*4; t=2: 6 <= 4*3)
    for (t, amax, vmax) in ((4, 13, 4), (3, 10, 3), (2, 9, 2)):
        Qf = {2: Q2, 3: Q3, 4: Q4}[t]
        for a in range(6, amax + 1):
            Qp = Q_poly(a, t)
            for v in range(0, vmax + 1):
                g.check(Qf(a, v) == peval(Qp, Fr(v)),
                        "Qpoly t=%d %d %d" % (t, a, v))
    gates.append(g)

    # ============ G2-BAND ============
    g = Gate("G2-BAND")
    for a in range(6, 61):
        for v in range(0, band4(a) + 1):
            for t in (1, 2, 3, 4):
                g.check(NumL_a(a, t, v) == 0, "band NumL t=%d %d %d" % (t, a, v))
            g.check(diff(4, 0, a, v) == 0, "band d4 %d %d" % (a, v))
            s6 = NumL6(a, 4, v)                   # six-summand mechanism
            for i in range(6):
                g.check(s6[i] == 0, "band summand %d %d %d" % (i, a, v))
    gates.append(g)

    # ============ G3-MID1 ============
    g = Gate("G3-MID1")
    for a in range(6, 61):
        for v in range(band4(a) + 1, v1(a)):
            for t in (1, 2, 3):
                g.check(NumL_a(a, t, v) == 0, "mid1 NumL t=%d %d %d" % (t, a, v))
            g.check(NumL_a(a, 4, v) > 0, "mid1 NumL4 %d %d" % (a, v))
            g.check(diff(4, 0, a, v) == NumL_a(a, 4, v), "mid1 d4 %d %d" % (a, v))
            g.check(diff(4, 0, a, v) > 0, "mid1 sign %d %d" % (a, v))
    gates.append(g)

    # ============ G4-OUT ============
    g = Gate("G4-OUT")
    # (1) PAIR-43 factor identity: 3(4v-m) - 4(3v-m) = m
    for m in range(0, 201):
        g.check(pair43_gap(m) == 0, "pair43 %d" % m)
    # (2) product inequality + positivity on v >= v1
    for a in range(6, 41):
        for v in range(v1(a), v1(a) + 41):
            g.check(3 * v - a + 4 >= 1, "denom %d %d" % (a, v))
            g.check(W3(a, v) > 0, "W3pos %d %d" % (a, v))
            lhs = Fr(W4(a, v))
            rhs = Fr(4, 3) ** (a - 4) * Fr(W3(a, v)) / (3 * v - a + 4)
            g.check(lhs >= rhs, "pair43prod %d %d" % (a, v))
    # (3) s-decomposition per-a complete (degree <= 3 in s, 4 points)
    for a in range(6, 61):
        for s in range(0, 4):
            v = Fr(a - 3 + s, 3)
            lhs = 27 * Ffun(a, v)
            rhs = Fr(4) ** (a - 4) * R4(a, s) - 4 * Fr(3) ** (a - 4) * R3(a, s)
            g.check(lhs == rhs, "sdec %d %d" % (a, s))
    # (4) R4 == sum P_i s^i, R3 == sum S_i s^i, bivariate grids
    #     (deg_a(R4)<=4, deg_s<=3 -> 20 <= 6*5; deg_a(R3)<=3 -> 16 <= 6*5)
    for a in range(6, 12):
        for s in range(0, 5):
            v4 = (poly_eval_int(P[0], a) + poly_eval_int(P[1], a) * s
                  + poly_eval_int(P[2], a) * s * s
                  + poly_eval_int(P[3], a) * s ** 3)
            v3 = (poly_eval_int(S[0], a) + poly_eval_int(S[1], a) * s
                  + poly_eval_int(S[2], a) * s * s
                  + poly_eval_int(S[3], a) * s ** 3)
            g.check(R4(a, s) == v4, "R4coeff %d %d" % (a, s))
            g.check(R3(a, s) == v3, "R3coeff %d %d" % (a, s))
    # (5) E_i = 4 P_i - 9 S_i and Taylor certificates at a=6 (complete grids)
    for i in range(4):
        n = max(len(P[i]), len(S[i]))
        PP = P[i] + [0] * (n - len(P[i])); SS = S[i] + [0] * (n - len(S[i]))
        E = [4 * PP[j] - 9 * SS[j] for j in range(n)]
        for a in range(6, 6 + n + 2):             # > deg: complete identity
            x = a - 6
            g.check(poly_eval_int(E, a)
                    == sum(E_TAY[i][k] * x ** k for k in range(len(E_TAY[i]))),
                    "Etay %d %d" % (i, a))
            g.check(poly_eval_int(SS, a)
                    == sum(S_TAY[i][k] * x ** k for k in range(len(S_TAY[i]))),
                    "Stay %d %d" % (i, a))
            g.check(poly_eval_int(PP, a)
                    == sum(P_TAY[i][k] * x ** k for k in range(len(P_TAY[i]))),
                    "Ptay %d %d" % (i, a))
        for k in range(len(E_TAY[i])):
            g.check(E_TAY[i][k] > 0, "Etaypos %d %d" % (i, k))
        for k in range(len(S_TAY[i])):
            g.check(S_TAY[i][k] > 0, "Staypos %d %d" % (i, k))
        for k in range(len(P_TAY[i])):
            g.check(P_TAY[i][k] > 0, "Ptaypos %d %d" % (i, k))
    # (6) exponential bound: (3/4)^(a-4) <= 9/16 for a >= 6
    for a in range(6, 301):
        g.check(16 * 3 ** (a - 4) <= 9 * 4 ** (a - 4), "expo %d" % a)
    # (7) c_i > 0 directly (support) and 27F > 0 on s-grid
    for a in range(6, 61):
        ci = []
        for i in range(4):
            ci.append(Fr(4) ** (a - 4) * poly_eval_int(P[i], a)
                      - 4 * Fr(3) ** (a - 4) * poly_eval_int(S[i], a))
            g.check(ci[i] > 0, "cipos %d %d" % (a, i))
        for s in range(0, 4):
            g.check(sum(ci[i] * s ** i for i in range(4)) > 0,
                    "27Fpos %d %d" % (a, s))
    # (8) mid2 main chain: NumL(4)-4NumL(3) >= W3*F/(3^(a-4)(3v-a+4)) > 0
    for a in range(6, 41):
        for v in range(v1(a), v1(a) + 41):
            lhs = Fr(NumL_a(a, 4, v) - 4 * NumL_a(a, 3, v))
            rhs = Fr(W3(a, v)) * Ffun(a, v) / (Fr(3) ** (a - 4) * (3 * v - a + 4))
            g.check(lhs >= rhs, "mid2chain %d %d" % (a, v))
            g.check(rhs > 0, "mid2pos %d %d" % (a, v))
    # (9) tail bracket: pairing 2v-m >= 2(v-m), B_4 chain
    for m in range(0, 201):
        g.check((2 * 7 - m) - 2 * (7 - m) == m, "pair21 %d" % m)
    for a in range(6, 41):
        for v in range(a - 1, a + 31):
            g.check(prodr(2 * v - m for m in range(0, a - 2))
                    >= 2 ** (a - 2) * prodr(v - m for m in range(0, a - 2)),
                    "pair21prod %d %d" % (a, v))
            g.check(Q2(a, v) > 0, "Q2tail %d %d" % (a, v))
            g.check(prodr(v - m for m in range(0, a - 2)) > 0,
                    "vprod %d %d" % (a, v))
            lhs = Fr(6 * NumL_a(a, 2, v) - 4 * NumL_a(a, 1, v))
            rhs = 6 * prodr(v - m for m in range(0, a - 2)) * B4(a, v)
            g.check(lhs >= rhs, "B4chain %d %d" % (a, v))
            g.check(rhs > 0, "B4pos %d %d" % (a, v))
    # (10) B_4 structure pins
    for a in range(6, 101):
        g.check((a - 5) * (12 * 2 ** (a - 2) - 2) > 0, "B4slope %d" % a)
        g.check(Q2(a, a - 1) == 2 * (5 * a * a - 31 * a + 32), "Q2a1 %d" % a)
        g.check(B4(a, a - 1) == 2 ** (a - 1) * (5 * a * a - 31 * a + 32)
                - 2 * (a - 5), "B4a1 %d" % a)
        g.check(5 * a * a - 31 * a + 32 >= 26, "quad %d" % a)
        g.check(2 ** (a - 2) >= a, "expo2 %d" % a)
        g.check(B4(a, a - 1) >= 50 * a + 10, "B4bound %d" % a)
    # (11) full bracket >= 0 on v >= v1 with sub-range structure
    for a in range(6, 51):
        for v in range(v1(a), v1(a) + 81):
            br = 6 * NumL_a(a, 2, v) - 4 * NumL_a(a, 1, v)
            g.check(br >= 0, "bracket %d %d" % (a, v))
            if v <= (a - 3) // 2:
                g.check(br == 0, "bracket0 %d %d" % (a, v))
            elif v <= a - 2:
                g.check(NumL_a(a, 1, v) == 0 and br == 6 * NumL_a(a, 2, v),
                        "bracket1 %d %d" % (a, v))
    gates.append(g)

    # ============ G5-CENSUS ============
    g = Gate("G5-CENSUS")
    for a in list(range(6, 31)) + [50, 100]:
        for v in range(0, 51):
            d = diff(4, 0, a, v)
            if v <= band4(a):
                g.check(d == 0, "census band %d %d" % (a, v))
            else:
                g.check(d > 0, "census out %d %d" % (a, v))
    gates.append(g)

    # ============ G5X-EXT ============
    g = Gate("G5X-EXT")
    for a in range(6, 61):
        for v in range(0, 151):
            d = diff(4, 0, a, v)
            if v <= band4(a):
                g.check(d == 0, "ext band %d %d" % (a, v))
            else:
                g.check(d > 0, "ext out %d %d" % (a, v))
    gates.append(g)

    # ============ G6-DKX ============
    g = Gate("G6-DKX")
    for k in (1, 2, 3, 4, 5):
        for a in range(6, 31):
            for v in range(0, 31):
                if v <= (a - 1 - k) // k:
                    g.check(diff(k, 0, a, v) == 0, "dkx %d %d %d" % (k, a, v))
    for k, bnd in ((2, lambda a: (a - 3) // 2), (3, lambda a: (a - 4) // 3),
                   (4, band4)):
        for a in range(6, 31):
            for v in range(0, 51):
                d = diff(k, 0, a, v)
                if v <= bnd(a):
                    g.check(d == 0, "exactband k=%d %d %d" % (k, a, v))
                else:
                    g.check(d > 0, "exactout k=%d %d %d" % (k, a, v))
    gates.append(g)
    return gates

def apply_tamper(name):
    if name == "band+1":
        globals()['band4'] = lambda a: (a - 4) // 4
    elif name == "q4lead+1":
        _orig = Q4
        globals()['Q4'] = lambda a, v: _orig(a, v) + v ** 3
    elif name == "p3lead+1":
        P[3][1] += 1
    elif name == "etay+1":
        E_TAY[0][0] += 1
    elif name == "engine-t4+1":
        _orig = NumL_a
        def NumL_t(a, t, v):
            r = _orig(a, t, v)
            return r + 1 if t == 4 else r
        globals()['NumL_a'] = NumL_t
    elif name == "engine-t1const+1":
        def NumL_c(a, t, v):
            N = t * (v + 1); tv = t * v
            t1 = prodr(N - j for j in range(4, a)) * prodr(tv - i for i in range(0, 4))
            t2 = (t - 1) * t * prodr(N - j for j in range(4, a)) * prodr(tv - i for i in range(0, 3))
            t3 = tv * prodr(N - j for j in range(1, a))
            t4 = (t - a) * t * prodr(N - j for j in range(1, a))
            t5 = prodr(tv - i for i in range(0, a))
            t6 = (t - 1) * t * prodr(tv - i for i in range(0, a - 1))
            return 5 * t1 + 2 * t2 - 2 * t3 - t4 - 2 * t5 - t6
        globals()['NumL_a'] = NumL_c
    elif name == "pair43m+1":
        globals()['pair43_gap'] = lambda m: 1
    elif name == "b4slope-3":
        _orig = B4
        globals()['B4'] = lambda a, v: _orig(a, v) - (v - a + 2)
    else:
        return False
    return True

def main():
    args = sys.argv[1:]
    tamper = None
    outpath = "t4exact_verification.json"
    if args and args[0] == "--tamper":
        if len(args) < 2 or not apply_tamper(args[1]):
            print("unknown tamper"); sys.exit(2)
        tamper = args[1]
    elif args:
        outpath = args[0]
    try:
        gates = run_gates()
    except SystemExit as e:
        if tamper:
            print("tamper detected: %s" % tamper); sys.exit(1)
        raise
    ok = all(not g.errors for g in gates)
    if tamper:
        if ok:
            print("TAMPER NOT DETECTED: %s" % tamper); sys.exit(1)
        print("tamper detected: %s" % tamper); sys.exit(1)
    report = {
        "theorem": "T4-EXACT",
        "statement": ("d_4(0)|(a,v) = 0 <=> 0 <= v <= (a-5)//4; "
                      "strictly positive outside; all a >= 6, v >= 0"),
        "gates": [{"name": g.name, "checks": g.checks, "errors": g.errors[:3]}
                  for g in gates],
        "all_pass": ok,
    }
    out = json.dumps(report, indent=1, sort_keys=True)
    with open(outpath, "w") as f:
        f.write(out + "\n")
    print("gates:", ", ".join("%s=%d" % (g.name, g.checks) for g in gates))
    print("ALL PASS" if ok else "FAILED")
    sys.exit(0 if ok else 1)

if __name__ == "__main__":
    main()
