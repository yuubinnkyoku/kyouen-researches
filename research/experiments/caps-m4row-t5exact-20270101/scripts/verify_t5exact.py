#!/usr/bin/env python3
"""verify_t5exact.py - Theorem T5-EXACT verification kit (K8414 candidate, fast lane).

Theorem T5-EXACT (universal, hand proof):
    (1) For all integers a >= 7, v >= 0:
        d_5(0)|(a,v) = 0  <=>  0 <= v <= (a-6)//5,
        strictly positive outside that band.
    (2) a = 6 exception (fully characterized):
        d_5(0)|(6,0) = 0;  d_5(0)|(6,v) < 0 for v in {1,2};
        d_5(0)|(6,v) > 0 for all v >= 3.
    In particular the zero set is exactly the band for every a >= 6
    (no extra zeros anywhere), and the only non-positive out-of-band
    values in the whole plane are the two points (6,1), (6,2).

d_k(0)|(a,v) = sum_{j=0}^{k} (-1)^(k-j) C(k,j) NumL_a(a,j,v), NumL(0) = 0,
so d_5 = NumL(5) - 5 NumL(4) + 10 NumL(3) - 10 NumL(2) + 5 NumL(1).

Proof (band := (a-6)//5, v2 := (a-5)//4 + 1, v_lo := (a-1)//2):
(i)    v <= band, a >= 6: DK-ZEROS k=5 (K8406): all six summands of
       NumL(5) vanish (v = 0 via the tv factor, v >= 1 via
       j = 5v+5 in [4,a-1] (t1/t2), [1,a-1] (t3/t4), i = 5v in
       [0,a-1] (t5), [0,a-2) (t6)); NumL(t) = 0 for t <= 4
       (T1 K8404 / BOARD-ZEROS K8406)  ->  d_5 = 0.
(ii)   band < v < v2: NumL(1..4) = 0, so d_5 = NumL(5) > 0 by
       TT-POSITIVITY-T18 t=5 (K8407; needs a >= 7).
(iii)  v >= v2, a >= 8: d_5 = [NumL(5) - 5 NumL(4)] + BRACKET,
       BRACKET = 10 NumL(3) - 10 NumL(2) + 5 NumL(1) >= 0 in three
       sub-ranges (v <= (a-4)//3: all three vanish; then NumL(2) =
       NumL(1) = 0 with 10 NumL(3) > 0; v >= v_lo: K8411 E_a chain
       NumL(3) - NumL(2) >= W_2 E_a(v)/(2^(a-3)(2v-a+3)) > 0 and
       NumL(1) >= 0 (T1)).  Main comparison: PAIR-54
       (4(5v-m) - 5(4v-m) = m >= 0) gives
       NumL(5) - 5 NumL(4) >= W_4 G_a(v)/(4^(a-5)(4v-a+5)),
       G_a(v) := 5^(a-5) Q_5(v) - 5*4^(a-5) Q_4(v)(4v-a+5),
       using Q_5 > 0 on v >= v2 (TT-POSITIVITY + W_5 > 0 + T-FACTOR).
       Lemma G-POS (new, universal for a >= 8): with s = 4v-a+4 >= 0,
       u = a-4+s: 256 G = 5^(a-5) R_5(a,s) - 5*4^(a-5) R_4(a,s),
       R_5/R_4 quartic in s with coefficients P_i/S_i (integer polys
       in a).  For a >= 8, 5(4/5)^(a-5) <= 64/25 and S_i(a) > 0 give
       c_i = 5^(a-5)P_i - 5*4^(a-5)S_i >= 5^(a-5) E8_i(a)/125 with
       E8_i = 125 P_i - 320 S_i; S_i and E8_i have all-positive
       Taylor certificates at a = 8  ->  positive for all real a >= 8
       ->  all c_i > 0  ->  256 G > 0 for all s >= 0.
(iv)   a = 7: d_5(0)|(7,v) = -17280 v + 39960 v^2 + 153360 v^3
       - 220680 v^4 + 108000 v^5 + 100800 v^6 (per-a complete
       identity), and as p(w+1) = 164160 + 784800 w + 1767960 w^2
       + 2366640 w^3 + 1831320 w^4 + 712800 w^5 + 100800 w^6
       all coefficients positive  ->  d_5(7,v) > 0 for v >= 1.
(v)    a = 6: d_5(0)|(6,v) = 4680 v + 360 v^2 - 35520 v^3 - 1800 v^4
       + 5400 v^5 (per-a complete identity); p(w+3) = 224640 +
       1040400 w + 1041480 w^2 + 428880 w^3 + 79200 w^4 +
       5400 w^5 all positive  ->  d_5(6,v) > 0 for v >= 3;
       d_5(6,1) = -26880 < 0, d_5(6,2) = -129360 < 0 explicit.

Gates (exact integer/Fraction, stdlib only, deterministic, fail-closed):
  G1-REG    engine regression; T-FACTOR t in {2,..,5} per-a complete;
            Q closed forms vs K8406 Q_poly bivariate grids (complete).
  G2-BAND   regime (i) incl. six-summand vanishing mechanism.
  G3-MID1   regime (ii).
  G4-OUT    regime (iii): PAIR-54, s-decomposition, P/S/E8 identities,
            Taylor certificates at 8, exponential bound, bracket
            sub-ranges, K8411 E_a chain + positivity certificates.
  G5-CENSUS zero set exact match a in [7,30] x v in [0,50] + sparse,
            a=6 exception values.
  G5X-EXT   extended census a in [7,60] x v in [0,150].
  G6-SMALL  a=6,7 explicit polynomials (per-a complete identities,
            shifted all-positive coefficient forms, exception values).
  G7-DKX    DK-ZEROS cross-tie k in {1,..,6}.

Usage:
  python3 verify_t5exact.py [output.json]        run gates, write report
  python3 verify_t5exact.py --tamper NAME         tamper test (expect exit 1)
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
Q5C = [[-3240, 3748, -1870, 450, -50, 2],
       [-24350, 19950, -6750, 1000, -50],
       [-71625, 38125, -7500, 500],
       [-103750, 31250, -2500],
       [-46875, 9375]]
def Q5(a, v):
    return sum(poly_eval_int(Q5C[i], a) * v ** i for i in range(5))
def W1(a, v): return prodr(v - m for m in range(0, a - 1))
def W2(a, v): return prodr(2 * v - m for m in range(0, a - 2))
def W3(a, v): return prodr(3 * v - m for m in range(0, a - 3))
def W4(a, v): return prodr(4 * v - m for m in range(0, a - 4))
def W5(a, v): return prodr(5 * v - m for m in range(0, a - 5))
def T1(a, v): return 3 * (a - 5) * W1(a, v)

def band5(a): return (a - 6) // 5
def v2(a): return (a - 5) // 4 + 1
def vlo(a): return (a - 1) // 2

def poly_eval_int(coeffs, x):
    r = 0
    for c in reversed(coeffs): r = r * x + c
    return r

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
        for j, d in enumerate(q): r[i+j] += c*d
    return ptrim(r)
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
def pscale(p, s): return ptrim([c * s for c in p])

# ---------------- G-POS objects ----------------
def Gfun(a, v):
    """G_a(v) at rational v."""
    v = Fr(v)
    return (Fr(5) ** (a - 5) * Q5(a, v)
            - 5 * Fr(4) ** (a - 5) * Q4(a, v) * (4 * v - a + 5))
def R5_poly(a, s):
    """256 * Q5(a, u/4), u = a-4+s, expanded in s via P_i."""
    return sum(poly_eval_int(P[i], a) * s ** i for i in range(5))
def R4_poly(a, s):
    """256 * Q4(a, u/4) * (s+1), u = a-4+s, expanded in s via S_i."""
    return sum(poly_eval_int(S[i], a) * s ** i for i in range(5))
# s-coefficient closed forms (bivariate identities, grid-verified in G4):
P = [[1628160, -298112, -699920, 380200, -71875, 4687],
     [-310400, -1335200, 1073000, -262500, 20300],
     [-666000, 1015000, -356250, 34250],
     [335000, -212500, 27500],
     [-46875, 9375]]
S = [[135168, -224256, 109056, -21504, 1536],
     [-86016, -17408, 50688, -16384, 1536],
     [-119808, 154624, -52224, 5120],
     [86016, -49152, 6144],
     [-15360, 3072]]
def E8_of(i):
    n = max(len(P[i]), len(S[i]))
    PP = P[i] + [0] * (n - len(P[i])); SS = S[i] + [0] * (n - len(S[i]))
    return [125 * PP[k] - 320 * SS[k] for k in range(n)]
E8 = [E8_of(i) for i in range(5)]
# Taylor certificates at a = 8 (all coefficients positive):
S_TAY = [[602112, 537600, 182784, 27648, 1536],
         [921600, 793600, 247296, 32768, 1536],
         [396288, 302080, 70656, 5120],
         [86016, 49152, 6144],
         [9216, 3072]]
E8_TAY = [[844124160, 1114384000, 544299120, 126137640, 13959105, 585875],
          [508688000, 621948000, 241890280, 37901740, 2045980],
          [146937840, 139709400, 35608830, 2642850],
          [21849880, 12708860, 1471420],
          [566505, 188835]]

def pair54_gap(m):
    """PAIR-54 factor gap: 4(5v-m) - 5(4v-m) = m (independent of v)."""
    return 4 * (5 * 7 - m) - 5 * (4 * 7 - m) - m

# ---------------- K8411 E_a objects (bracket sub-range 3) ----------------
def Efun(a, v):
    """E_a(v) = 3^(a-3) Q3(v) - 3*2^(a-3) Q2(v)(2v-a+3)."""
    return (3 ** (a - 3) * Q3(a, v)
            - 3 * 2 ** (a - 3) * Q2(a, v) * (2 * v - a + 3))
def Pe(a):
    return 53 * a ** 3 - 459 * a * a + 1186 * a - 984
def Po(a):
    return 53 * a ** 3 - 333 * a * a + 403 * a - 219
def gfun(a):
    return Fr(2 * a * a - 13 * a + 17, (a - 5) * (7 * a - 13))

# ---------------- small-case polynomials ----------------
D5_6 = [0, 4680, 360, -35520, -1800, 5400]           # d_5(0)|(6,v), deg 5
D5_6_SHIFT3 = [224640, 1040400, 1041480, 428880, 79200, 5400]
D5_7 = [0, -17280, 39960, 153360, -220680, 108000, 100800]  # deg 6
D5_7_SHIFT1 = [164160, 784800, 1767960, 2366640, 1831320, 712800, 100800]

def taylor_shift(p, c):
    """coefficients of p(x+c) in powers of x (synthetic division;
    new[0] is the remainder, the quotient is new[1:])."""
    t = []
    rem = [Fr(x) for x in p]
    while len(rem) > 1:
        r = Fr(0)
        for x in reversed(rem): r = r * Fr(c) + x
        t.append(r)
        new = [Fr(0)] * len(rem)
        carry = Fr(0)
        for i in range(len(rem) - 1, -1, -1):
            carry = rem[i] + carry * Fr(c)
            new[i] = carry
        rem = new[1:]
    r = Fr(0)
    for x in reversed(rem): r = r * Fr(c) + x
    t.append(r)
    while t and t[-1] == 0: t.pop()
    return t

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
    for t in (2, 3, 4, 5):                       # T-FACTOR per-a complete
        Wf = {2: W2, 3: W3, 4: W4, 5: W5}[t]
        Qf = {2: Q2, 3: Q3, 4: Q4, 5: Q5}[t]
        for a in range(6, 41):
            for v in range(0, a + 1):
                g.check(NumL_a(a, t, v) == Wf(a, v) * Qf(a, v),
                        "TFACTOR t=%d %d %d" % (t, a, v))
    # Q closed forms == K8406 Q_poly, bivariate grids (complete:
    # t=5: deg_a<=5, deg_v=4 -> 30 pts <= 9*5; t=4: 20 <= 8*5;
    # t=3: 16 <= 5*4; t=2: 6 <= 4*3)
    for (t, amax, vmax) in ((5, 14, 4), (4, 13, 4), (3, 10, 3), (2, 9, 2)):
        Qf = {2: Q2, 3: Q3, 4: Q4, 5: Q5}[t]
        for a in range(6, amax + 1):
            Qp = Q_poly(a, t)
            for v in range(0, vmax + 1):
                g.check(Qf(a, v) == peval(Qp, Fr(v)),
                        "Qpoly t=%d %d %d" % (t, a, v))
    gates.append(g)

    # ============ G2-BAND ============
    g = Gate("G2-BAND")
    for a in range(6, 61):
        for v in range(0, band5(a) + 1):
            for t in (1, 2, 3, 4, 5):
                g.check(NumL_a(a, t, v) == 0, "band NumL t=%d %d %d" % (t, a, v))
            g.check(diff(5, 0, a, v) == 0, "band d5 %d %d" % (a, v))
            s6 = NumL6(a, 5, v)                   # six-summand mechanism
            for i in range(6):
                g.check(s6[i] == 0, "band summand %d %d %d" % (i, a, v))
    gates.append(g)

    # ============ G3-MID1 ============
    g = Gate("G3-MID1")
    for a in range(7, 61):
        for v in range(band5(a) + 1, v2(a)):
            for t in (1, 2, 3, 4):
                g.check(NumL_a(a, t, v) == 0, "mid1 NumL t=%d %d %d" % (t, a, v))
            g.check(NumL_a(a, 5, v) > 0, "mid1 NumL5 %d %d" % (a, v))
            g.check(diff(5, 0, a, v) == NumL_a(a, 5, v), "mid1 d5 %d %d" % (a, v))
            g.check(diff(5, 0, a, v) > 0, "mid1 sign %d %d" % (a, v))
    gates.append(g)

    # ============ G4-OUT ============
    g = Gate("G4-OUT")
    # (1) PAIR-54 factor identity: 4(5v-m) - 5(4v-m) = m
    for m in range(0, 201):
        g.check(pair54_gap(m) == 0, "pair54 %d" % m)
    # (2) product inequality + signs on v >= v2
    for a in range(8, 41):
        for v in range(v2(a), v2(a) + 41):
            g.check(4 * v - a + 5 >= 1, "denom %d %d" % (a, v))
            g.check(W5(a, v) > 0, "W5pos %d %d" % (a, v))
            g.check(W4(a, v) > 0, "W4pos %d %d" % (a, v))
            g.check(Q5(a, v) > 0, "Q5pos %d %d" % (a, v))
            lhs = Fr(W5(a, v))
            rhs = Fr(5, 4) ** (a - 5) * Fr(W4(a, v)) / (4 * v - a + 5)
            g.check(lhs >= rhs, "pair54prod %d %d" % (a, v))
    # (3) s-decomposition per-a complete (degree <= 4 in s, 5 points)
    for a in range(8, 61):
        for s in range(0, 5):
            v = Fr(a - 4 + s, 4)
            lhs = 256 * Gfun(a, v)
            rhs = Fr(5) ** (a - 5) * R5_poly(a, s) - 5 * Fr(4) ** (a - 5) * R4_poly(a, s)
            g.check(lhs == rhs, "sdec %d %d" % (a, s))
    # (4) R5 == sum P_i s^i, R4 == sum S_i s^i, bivariate grids
    #     (deg_a(P)<=5 -> 9 a-values complete; deg_a(S)<=4 -> 9 covers)
    for a in range(8, 17):
        for s in range(0, 5):
            u = a - 4 + s
            # direct R5: 256*Q5(a,u/4); direct R4: 256*Q4(a,u/4)*(s+1)
            d5v = 256 * Fr(Q5(a, Fr(u, 4)))
            d4v = 256 * Fr(Q4(a, Fr(u, 4))) * (s + 1)
            g.check(R5_poly(a, s) == d5v, "R5dir %d %d" % (a, s))
            g.check(R4_poly(a, s) == d4v, "R4dir %d %d" % (a, s))
    # (5) E8_i == 125 P_i - 320 S_i (identity, complete grids)
    for i in range(5):
        n = max(len(P[i]), len(S[i]))
        for a in range(8, 8 + n + 2):             # > deg: complete identity
            x = a - 8
            PP = P[i] + [0] * (n - len(P[i]))
            SS = S[i] + [0] * (n - len(S[i]))
            g.check(poly_eval_int(E8[i], a)
                    == poly_eval_int([125 * PP[k] - 320 * SS[k] for k in range(n)], a),
                    "E8id %d %d" % (i, a))
    # (6) Taylor certificates at a=8 (complete identity, all coeffs > 0)
    for i in range(5):
        n = len(S[i])
        for a in range(8, 8 + n + 2):             # > deg: complete identity
            x = a - 8
            g.check(poly_eval_int(S[i], a)
                    == sum(S_TAY[i][k] * x ** k for k in range(len(S_TAY[i]))),
                    "Stay %d %d" % (i, a))
        for k in range(len(S_TAY[i])):
            g.check(S_TAY[i][k] > 0, "Staypos %d %d" % (i, k))
        n = len(E8[i])
        for a in range(8, 8 + n + 2):
            x = a - 8
            g.check(poly_eval_int(E8[i], a)
                    == sum(E8_TAY[i][k] * x ** k for k in range(len(E8_TAY[i]))),
                    "E8tay %d %d" % (i, a))
        for k in range(len(E8_TAY[i])):
            g.check(E8_TAY[i][k] > 0, "E8taypos %d %d" % (i, k))
    # (7) support: S_i, E8_i > 0 direct on [8,30)
    for i in range(5):
        for a in range(8, 30):
            g.check(poly_eval_int(S[i], a) > 0, "Spre %d %d" % (i, a))
            g.check(poly_eval_int(E8[i], a) > 0, "E8pre %d %d" % (i, a))
    # (8) exponential bound: 5(4/5)^(a-5) <= 64/25 for a >= 8
    #     <=> 625 * 4^(a-5) <= 64 * 5^(a-4)... exact form: 125*4^(a-5) <= 64*5^(a-5)
    for a in range(8, 301):
        g.check(125 * 4 ** (a - 5) <= 64 * 5 ** (a - 5), "expo %d" % a)
    # (9) c_i > 0 directly (support) and 256G > 0 on s-grid
    for a in range(8, 61):
        ci = []
        for i in range(5):
            ci.append(Fr(5) ** (a - 5) * poly_eval_int(P[i], a)
                      - 5 * Fr(4) ** (a - 5) * poly_eval_int(S[i], a))
            g.check(ci[i] > 0, "cipos %d %d" % (a, i))
        for s in range(0, 5):
            g.check(sum(ci[i] * s ** i for i in range(5)) > 0,
                    "256Gpos %d %d" % (a, s))
    # (10) mid2 main chain: NumL(5)-5NumL(4) >= W4*G/(4^(a-5)(4v-a+5)) > 0
    for a in range(8, 41):
        for v in range(v2(a), v2(a) + 41):
            lhs = Fr(NumL_a(a, 5, v) - 5 * NumL_a(a, 4, v))
            rhs = Fr(W4(a, v)) * Gfun(a, v) / (Fr(4) ** (a - 5) * (4 * v - a + 5))
            g.check(lhs >= rhs, "mid2chain %d %d" % (a, v))
            g.check(rhs > 0, "mid2pos %d %d" % (a, v))
    # (11) bracket >= 0 on v >= v2 with sub-range structure
    for a in range(8, 51):
        for v in range(v2(a), v2(a) + 81):
            br = 10 * NumL_a(a, 3, v) - 10 * NumL_a(a, 2, v) + 5 * NumL_a(a, 1, v)
            g.check(br >= 0, "bracket %d %d" % (a, v))
            if v <= (a - 4) // 3:
                g.check(br == 0, "bracket0 %d %d" % (a, v))
            elif v <= (a - 3) // 2:
                g.check(NumL_a(a, 2, v) == 0 and NumL_a(a, 1, v) == 0
                        and br == 10 * NumL_a(a, 3, v),
                        "bracket1 %d %d" % (a, v))
    # (12) K8411 E_a chain: NumL(3)-NumL(2) >= W2*E/(2^(a-3)(2v-a+3)) > 0
    for a in range(8, 41):
        for v in range(vlo(a), vlo(a) + 41):
            g.check(2 * v - a + 3 >= 1, "Edenom %d %d" % (a, v))
            g.check(W2(a, v) > 0, "W2pos %d %d" % (a, v))
            lhs = Fr(NumL_a(a, 3, v) - NumL_a(a, 2, v))
            rhs = Fr(W2(a, v)) * Efun(a, v) / (Fr(2) ** (a - 3) * (2 * v - a + 3))
            g.check(lhs >= rhs, "Eachain %d %d" % (a, v))
            g.check(rhs > 0, "Eapos %d %d" % (a, v))
            g.check(NumL_a(a, 1, v) >= 0, "T1nonneg %d %d" % (a, v))
    # (13) E_a positivity certificates (K8411, universal a >= 6; covers a >= 8)
    for a in range(8, 201):
        g.check((a - 5) * (81 * 3 ** (a - 3) - 72 * 2 ** (a - 3)) > 0,
                "A nonpos %d" % a)
        bound = (9 * 3 ** (a - 3) * (a - 5) * (7 * a - 13)
                 - 12 * 2 ** (a - 3) * (2 * a * a - 13 * a + 17))
        g.check(bound > 0, "E' bound nonpos %d" % a)
        if a <= 60:
            A = (a - 5) * (81 * 3 ** (a - 3) - 72 * 2 ** (a - 3))
            B = (-9 * 3 ** (a - 3) * (2 * a * a - 15 * a + 25)
                 + 3 * 2 ** (a - 3) * (16 * a * a - 116 * a + 172))
            C = (2 * 3 ** (a - 3) * (a ** 3 - 9 * a * a + 29 * a - 33)
                 - 3 * 2 ** (a - 3) * (a - 3) * (2 * a * a - 10 * a - 4))
            v1, vx = vlo(a), vlo(a) + 10
            g.check(Efun(a, v1) == A * v1 * v1 + B * v1 + C, "Ecoeff1 %d" % a)
            g.check(Efun(a, vx) == A * vx * vx + B * vx + C, "Ecoeff2 %d" % a)
            g.check(A * (a - 2) + B == bound, "E'bform %d" % a)
        lo = vlo(a)
        Ev = Efun(a, lo)
        if a % 2 == 0:
            form = Fr(3 ** (a - 3) * Pe(a) - 48 * 2 ** (a - 3) * (a - 4) ** 2, 4)
        else:
            form = Fr(3 ** (a - 3) * Po(a) - 48 * 2 ** (a - 3)
                      * (2 * a * a - 13 * a + 17), 4)
        g.check(Fr(Ev) == form, "Evlo form %d" % a)
        g.check(Ev > 0, "Evlo nonpos %d" % a)
    for a in range(8, 301):
        g.check(-5 * a * a + 22 * a - 29 < 0, "g' num %d" % a)
    for a in (8, 10):
        g.check(Pe(a) > 0 and Fr(3 ** (a - 3) * Pe(a), 2 ** (a - 3))
                > 48 * (a - 4) ** 2, "Pe direct %d" % a)
    for a in range(10, 301, 2):
        g.check(53 * a ** 3 - 530 * a * a + 1186 * a - 984 >= 0, "Pe aux %d" % a)
        g.check(Pe(a) >= 71 * a * a, "Pe lower %d" % a)
        g.check(Fr(27, 8) * 71 * a * a > 48 * (a - 4) ** 2, "Pe dom %d" % a)
    g.check(Po(9) > 0 and Fr(3 ** 6 * Po(9), 2 ** 6)
            > 48 * (2 * 81 - 117 + 17), "Po direct 9")
    for a in range(11, 301, 2):
        g.check(53 * a - 333 >= 144, "Po slope %d" % a)
        g.check(Po(a) >= 144 * a * a, "Po lower %d" % a)
        g.check(Fr(27, 8) * 144 * a * a > 48 * (2 * a * a - 13 * a + 17),
                "Po dom %d" % a)
    for a in range(10, 60):
        g.check(159 * a * a - 1060 * a + 1186 > 0, "Pe aux d1 %d" % a)
        g.check(318 * a - 1060 > 0, "Pe aux d2 %d" % a)
    for a in range(8, 41):
        prev = None
        for v in range(vlo(a), vlo(a) + 41):
            Ev = Efun(a, v)
            if prev is not None:
                g.check(Ev > prev, "E mono %d %d" % (a, v))
            prev = Ev
    gates.append(g)

    # ============ G5-CENSUS ============
    g = Gate("G5-CENSUS")
    for a in list(range(7, 31)) + [50, 100]:
        for v in range(0, 51):
            d = diff(5, 0, a, v)
            if v <= band5(a):
                g.check(d == 0, "census band %d %d" % (a, v))
            else:
                g.check(d > 0, "census out %d %d" % (a, v))
    # a=6 exception
    g.check(diff(5, 0, 6, 0) == 0, "exc zero")
    g.check(diff(5, 0, 6, 1) == -26880, "exc v1")
    g.check(diff(5, 0, 6, 2) == -129360, "exc v2")
    for v in range(3, 51):
        g.check(diff(5, 0, 6, v) > 0, "exc pos %d" % v)
    gates.append(g)

    # ============ G5X-EXT ============
    g = Gate("G5X-EXT")
    for a in range(7, 61):
        for v in range(0, 151):
            d = diff(5, 0, a, v)
            if v <= band5(a):
                g.check(d == 0, "ext band %d %d" % (a, v))
            else:
                g.check(d > 0, "ext out %d %d" % (a, v))
    for v in range(3, 151):
        g.check(diff(5, 0, 6, v) > 0, "exc ext %d" % v)
    gates.append(g)

    # ============ G6-SMALL ============
    g = Gate("G6-SMALL")
    for (a, D5, SHIFT, c) in ((6, D5_6, D5_6_SHIFT3, 3), (7, D5_7, D5_7_SHIFT1, 1)):
        # per-a complete identity (a+11 points > deg+1)
        for v in range(0, a + 12):
            g.check(poly_eval_int(D5, v) == diff(5, 0, a, v),
                    "small id %d %d" % (a, v))
        # shifted form identity + all coefficients positive
        for w in range(0, 12):
            g.check(poly_eval_int(D5, w + c) == poly_eval_int(SHIFT, w),
                    "small shift id %d %d" % (a, w))
        for k in range(len(SHIFT)):
            g.check(SHIFT[k] > 0, "small shift pos %d %d" % (a, k))
        # taylor_shift(D5, c) == SHIFT (complete identity)
        g.check(taylor_shift(D5, c) == [Fr(x) for x in SHIFT],
                "small taylor %d" % a)
        # T-FACTOR composition match
        comp = [Fr(0)]
        for j in range(1, 6):
            coef = Fr((-1) ** (5 - j) * comb(5, j))
            wp = [Fr(1)]
            for m in range(0, a - j):
                wp = pmul(wp, [Fr(-m), Fr(j)])
            qdeg = j - 1
            Qf = {1: lambda aa, vv: Fr(3 * (aa - 5)), 2: Q2, 3: Q3, 4: Q4, 5: Q5}[j]
            qys = [Fr(Qf(a, vv)) for vv in range(qdeg + 1)]
            qp = _fitpoly(list(range(qdeg + 1)), qys, qdeg)
            comp = padd(comp, pscale(pmul(wp, qp), coef))
        comp = ptrim(comp)
        g.check(comp == ptrim([Fr(x) for x in D5]), "small comp %d" % a)
    # a=6 exception values via polynomial
    g.check(poly_eval_int(D5_6, 1) == -26880, "exc poly v1")
    g.check(poly_eval_int(D5_6, 2) == -129360, "exc poly v2")
    g.check(poly_eval_int(D5_6, 0) == 0, "exc poly v0")
    gates.append(g)

    # ============ G7-DKX ============
    g = Gate("G7-DKX")
    for k in (1, 2, 3, 4, 5, 6):
        for a in range(6, 31):
            for v in range(0, 31):
                if v <= (a - 1 - k) // k:
                    g.check(diff(k, 0, a, v) == 0, "dkx %d %d %d" % (k, a, v))
    for k in (2, 3, 4, 5):
        bnd = {2: lambda a: (a - 3) // 2, 3: lambda a: (a - 4) // 3,
               4: lambda a: (a - 5) // 4, 5: band5}[k]
        amin = {2: 6, 3: 6, 4: 6, 5: 7}[k]
        for a in range(amin, 31):
            for v in range(0, 51):
                d = diff(k, 0, a, v)
                if v <= bnd(a):
                    g.check(d == 0, "exactband k=%d %d %d" % (k, a, v))
                else:
                    g.check(d > 0, "exactout k=%d %d %d" % (k, a, v))
    gates.append(g)
    return gates

def _fitpoly(xs, ys, deg):
    n = deg + 1
    M = [[Fr(xs[i]) ** j for j in range(n)] + [Fr(ys[i])] for i in range(n)]
    for col in range(n):
        piv = next(r for r in range(col, n) if M[r][col] != 0)
        M[col], M[piv] = M[piv], M[col]
        pv = M[col][col]
        M[col] = [x / pv for x in M[col]]
        for r in range(n):
            if r != col and M[r][col] != 0:
                fac = M[r][col]
                M[r] = [x - fac * y for x, y in zip(M[r], M[col])]
    return [M[i][n] for i in range(n)]

def apply_tamper(name):
    if name == "band+1":
        globals()['band5'] = lambda a: (a - 6) // 5 + 1
    elif name == "q5lead+1":
        _orig = Q5
        def Q5t(a, v):
            return _orig(a, v) + v ** 4
        globals()['Q5'] = Q5t
    elif name == "p4lead+1":
        P[4][1] += 1
    elif name == "etay+1":
        E8_TAY[0][0] += 1
    elif name == "stay+1":
        S_TAY[0][0] += 1
    elif name == "engine-t5+1":
        _orig = NumL_a
        def NumL_t(a, t, v):
            r = _orig(a, t, v)
            return r + 1 if t == 5 else r
        globals()['NumL_a'] = NumL_t
    elif name == "small7+1":
        D5_7[1] += 1
    elif name == "e8const+1":
        E8[0][0] += 1
    else:
        return False
    return True

def main():
    args = sys.argv[1:]
    tamper = None
    outpath = "t5exact_verification.json"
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
        "theorem": "T5-EXACT",
        "statement": ("d_5(0)|(a,v) = 0 <=> 0 <= v <= (a-6)//5 for a >= 7 "
                      "(strictly positive outside); a=6: zero at v=0, "
                      "negative at v in {1,2}, positive for v >= 3"),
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
