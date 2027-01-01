#!/usr/bin/env python3
"""verify_t6exact.py - Theorem T6-EXACT verification kit (K8418 candidate, fast lane).

Theorem T6-EXACT (universal, hand proof):
    (1) For all integers a >= 8, v >= 0:
        d_6(0)|(a,v) = 0  <=>  0 <= v <= (a-7)//6,
        strictly positive outside that band.
    (2) a = 7 exception (fully characterized):
        d_6(0)|(7,0) = 0;  d_6(0)|(7,v) < 0 for v in {1, 2}
        (-643680, -924480);  d_6(0)|(7,v) > 0 for all v >= 3.
    In particular the zero set is exactly the band for every a >= 7
    (no extra zeros anywhere), and the only non-positive out-of-band
    values in the whole plane are the two points (7,1), (7,2).

d_k(0)|(a,v) = sum_{j=0}^{k} (-1)^(k-j) C(k,j) NumL_a(a,j,v), NumL(0) = 0,
so d_6 = NumL(6) - 6 NumL(5) + 15 NumL(4) - 20 NumL(3) + 15 NumL(2)
         - 6 NumL(1).

Proof (band := (a-7)//6, band5 := (a-6)//5, band4 := (a-5)//4):
(i)    v <= band, a >= 7: DK-ZEROS k=6 (K8406): all six summands of
       NumL(6) vanish (v = 0 via the tv factor, v >= 1 via
       j = 6v+6 in [4,a-1] (t1/t2), [1,a-1] (t3/t4), i = 6v in
       [0,a-1] (t5), [0,a-2) (t6)); NumL(t) = 0 for t <= 5
       (band <= band_t for t in [1,5], BOARD-ZEROS K8406)  ->  d_6 = 0.
(ii)   band < v <= band5 (a >= 8): NumL(1..5) = 0, so d_6 = NumL(6) > 0
       by TT-POSITIVITY-T18 t=6 (K8407; a >= 7).
(iii)  v >= band5+1, a >= 10: BRACKET DECOMPOSITION (new):
       d_6 = [NumL(6) - 6 NumL(5)] + B6 with
       B6 = 15 NumL(4) - 20 NumL(3) + 15 NumL(2) - 6 NumL(1)
       B6 = 15 d_4 + 40 d_3 + 45 d_2 + 24 d_1   (exact integer
       combination; d_j := d_j(0)|(a,v)).  By T4-EXACT (K8413),
       T3-EXACT (K8411), T2-EXACT (K8409), T1-CLOSED-FORM (K8404),
       each d_j >= 0 on the whole plane a >= 6, so B6 >= 0, with
       B6 = 0 for v <= band4 and B6 >= 15 d_4 > 0 for v >= band4+1.
       Main comparison: PAIR-65 (5(6v-m) - 6(5v-m) = m >= 0) gives
       NumL(6) - 6 NumL(5) >= W_5 G6_a(v)/(5^(a-6)(5v-a+6)),
       G6_a(v) := 6^(a-6) Q_6(v) - 6*5^(a-6) Q_5(v)(5v-a+6),
       using Q_6 > 0 (TT-POSITIVITY t=6 + W_6 > 0 + T-FACTOR) and
       W_5 > 0, 5v-a+6 = s+1 >= 1 in the regime (s := 5v-a+5 >= 0).
       Lemma G6-POS (new, universal for a >= 10): with s = 5v-a+5,
       5^5 G6 = 6^(a-6) R6(a,s) - 6*5^(a-6) R5(a,s),
       R6 = 5^5 Q_6(a,(a-5+s)/5), R5 = 5^5 (s+1) Q_5(a,(a-5+s)/5),
       both quintic in s with coefficients P_i/S_i (integer polys
       in a).  For a >= 10, 6(5/6)^(a-6) <= 625/216 (exact at a=10)
       and S_i(a) > 0 give
       c_i = 6^(a-6)P_i - 6*5^(a-6)S_i >= 6^(a-6) E10_i(a)/216 with
       E10_i = 216 P_i - 625 S_i; S_i and E10_i have all-positive
       Taylor certificates at a = 10  ->  positive for all real
       a >= 10  ->  all c_i > 0  ->  5^5 G6 > 0 for all s >= 0.
       Hence NumL(6) - 6 NumL(5) > 0 in the regime, and
       d_6 > 0 for v >= band5+1 (B6 > 0 or M65 > 0).
(iv)   a = 8: d_6(0)|(8,v) = -187200v + 352800v^2 + 2109600v^3
       + 735120v^4 - 5184000v^5 + 4147920v^6 + 1723680v^7 (per-a
       complete identity), and as p(w+1) = 3697920 + 20820960w +
       57668400w^2 + 96497280w^3 + 97362720w^4 + 55900800w^5 +
       16213680w^6 + 1723680w^7 all coefficients positive
       ->  d_6(8,v) > 0 for v >= 1.
       a = 9: d_6(0)|(9,v) = 1071360v - 3366720v^2 - 8029440v^3 +
       11550240v^4 + 51187680v^5 - 55046880v^6 + 43535520v^7 +
       22861440v^8, p(w+1) = 63763200 + 429747840w + 1282386240w^2 +
       2253094560w^3 + 2565829440w^4 + 1915392960w^5 + 889822080w^6 +
       226427040w^7 + 22861440w^8 all positive  ->  v >= 1 positive.
       (a = 8, 9 are genuinely outside the G6-POS regime: M65 < 0
       there for v >= 2 (a=8) / v >= 8 (a=9), so the explicit
       polynomials are load-bearing, exactly like a = 7 in T5.)
(v)    a = 7: d_6(0)|(7,v) = 43200v + 32400v^2 - 362880v^3
       - 641520v^4 + 194400v^5 + 90720v^6 (per-a complete identity);
       p(w+3) = 52034400 + 132157440w + 124837200w^2 + 58423680w^3 +
       14521680w^4 + 1827360w^5 + 90720w^6 all positive
       ->  d_6(7,v) > 0 for v >= 3;  d_6(7,1) = -643680 < 0,
       d_6(7,2) = -924480 < 0 explicit.

Structural notes:
- The certificate constant 625/216 = 6(5/6)^4 is EXACT at a = 10
  (a - t + 1 = 4), mirroring T5's 320/125 = 5(4/5)^3 exact at a = 8.
- The bracket decomposition B6 = 15 d_4 + 40 d_3 + 45 d_2 + 24 d_1
  replaces T5's three E_a sub-ranges by a single positive
  combination of the already-proven T_j-EXACT theorems (j <= 4).

Gates (exact integer/Fraction, stdlib only, deterministic, fail-closed):
  G1-REG    engine regression; T-FACTOR t in {2,..,6} per-a complete
            (t=6 new); Q6 closed form vs K8406 Q_poly bivariate
            complete grid (deg_a 6, deg_v 5 -> 7x6); Q2..Q5 re-tie.
  G2-BAND   regime (i) incl. six-summand vanishing mechanism.
  G3-MID    regime (ii).
  G4-OUT    regime (iii): PAIR-65, product inequality, s-decomposition
            (complete bivariate grids), P/S/E10 identities, Taylor
            certificates at 10, exponential bound, main chain,
            B6 decomposition + d_j nonnegativity re-tie, sub-ranges.
  G5-CENSUS zero set exact match a in [7,30] x v in [0,50] + sparse,
            a=7 exception values.
  G5X-EXT   extended census a in [7,60] x v in [0,150].
  G6-SMALL  a=7,8,9 explicit polynomials (per-a complete identities,
            shifted all-positive coefficient forms, exception values).
  G7-DKX    DK-ZEROS cross-tie k in {1,..,6} + EXACT converse
            cross-tie k in {2,..,6}.

Usage:
  python3 verify_t6exact.py [output.json]        run gates, write report
  python3 verify_t6exact.py --tamper NAME        tamper test (expect exit 1)
"""
import sys, json, hashlib, time
from fractions import Fraction as Fr
from math import comb

def prodr(xs):
    r = 1
    for x in xs:
        r *= x
    return r

# ---------------- engine (independent integer implementation) ----------------
TAMPER = None

def NumL_a(a, t, v):
    N = t * (v + 1); tv = t * v
    t1 = prodr(N - j for j in range(4, a)) * prodr(tv - i for i in range(0, 4))
    t2 = (t - 1) * t * prodr(N - j for j in range(4, a)) * prodr(tv - i for i in range(0, 3))
    t3 = tv * prodr(N - j for j in range(1, a))
    t4 = (t - a) * t * prodr(N - j for j in range(1, a))
    t5 = prodr(tv - i for i in range(0, a))
    t6 = (t - 1) * t * prodr(tv - i for i in range(0, a - 1))
    r = 4 * t1 + 2 * t2 - 2 * t3 - t4 - 2 * t5 - t6
    if TAMPER == "engine-t6" and t == 6:
        return r + 1
    return r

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

def d6(a, v):
    return diff(6, 0, a, v)

def band6(a): return (a - 7) // 6
def band5(a): return (a - 6) // 5
def band4(a): return (a - 5) // 4

# ---------------- polynomial utilities ----------------
def ptrim(p):
    while len(p) > 1 and p[-1] == 0: p.pop()
    return p
def padd(p, q):
    n = max(len(p), len(q)); r = [Fr(0)] * n
    for i, c in enumerate(p): r[i] += c
    for i, c in enumerate(q): r[i] += c
    return ptrim(r)
def pmul(p, q):
    r = [Fr(0)] * (len(p) + len(q) - 1)
    for i, c in enumerate(p):
        if c == 0: continue
        for j, d in enumerate(q): r[i + j] += c * d
    return ptrim(r)
def peval(p, x):
    r = Fr(0)
    for c in reversed(p): r = r * x + c
    return r
def plin(c1, c0): return ptrim([Fr(c0), Fr(c1)])
def pscale(p, s): return ptrim([c * s for c in p])
def poly_eval_int(p, x):
    r = 0
    for c in reversed(p): r = r * x + c
    return r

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

# ---------------- K8406 Q_poly (integer construction) ----------------
def prodterm(terms, t_):
    p = [Fr(1)]
    for c in terms: p = pmul(p, plin(t_, c))
    return p
def Q_poly(a_, t_):
    A = prodterm([-i for i in range(max(0, 4 - t_), 4)], t_)
    B = prodterm([-i for i in range(max(0, 4 - t_), 3)], t_)
    L = prodterm([s for s in range(1, max(0, t_ - 4) + 1)], t_)
    C = prodterm([s for s in range(1, t_)], t_)
    D = prodterm([t_ - a_ - s for s in range(0, t_)], t_)
    E = prodterm([t_ - a_ - s for s in range(0, t_ - 1)], t_)
    q1 = pmul(padd(pscale(A, 4), pscale(B, 2 * (t_ - 1) * t_)), L)
    q2 = pmul(C, ptrim([Fr(t_ * (a_ - t_)), Fr(-2 * t_)]))
    q3 = pscale(D, -2)
    q4 = pscale(E, -(t_ - 1) * t_)
    return ptrim(padd(padd(q1, q2), padd(q3, q4)))

# ---------------- closed forms (Q2..Q5 from K8414 kit; Q6 new) ----------------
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
Q6C = [[-27360, 35568, -20648, 6120, -950, 72, -2],
       [-268560, 257640, -110160, 22800, -2160, 72],
       [-1054080, 709560, -205200, 25920, -1080],
       [-2131920, 930960, -155520, 8640],
       [-2177280, 583200, -38880],
       [-699840, 139968]]
def Q6(a, v):
    return sum(poly_eval_int(Q6C[i], a) * v ** i for i in range(6))

def W2(a, v): return prodr(2 * v - m for m in range(0, a - 2))
def W3(a, v): return prodr(3 * v - m for m in range(0, a - 3))
def W4(a, v): return prodr(4 * v - m for m in range(0, a - 4))
def W5(a, v): return prodr(5 * v - m for m in range(0, a - 5))
def W6(a, v): return prodr(6 * v - m for m in range(0, a - 6))
def T1(a, v): return 3 * (a - 5) * prodr(v - i for i in range(0, a - 1))

# ---------------- G6-POS objects ----------------
# s := 5v - a + 5 (>= 0 iff v >= band5+1);  u := a - 5 + s = 5v.
# 5^5 G6 = 6^(a-6) R6(a,s) - 6*5^(a-6) R5(a,s),
# R6 = 5^5 Q6(a, u/5)          (quintic in s, coeffs P_i(a))
# R5 = 5^5 (s+1) Q5(a, u/5)    (quintic in s, coeffs S_i(a))
P = [[-495000000, 407850000, -88450000, -13380000, 8521850, -1283040, 65318],
     [408600000, -181875000, -34290000, 31346400, -5832000, 345240],
     [-90450000, -29565000, 43005600, -10497600, 746280],
     [-10530000, 26384400, -9331200, 838080],
     [6609600, -4082400, 505440],
     [-699840, 139968]]
S = [[19875000, -2881250, -5609375, 2484375, -390625, 21875],
     [16843750, -13318750, 1296875, 1078125, -296875, 21875],
     [-8234375, -4078125, 5031250, -1250000, 93750],
     [-3109375, 5265625, -1750000, 156250],
     [1859375, -1046875, 125000],
     [-234375, 46875]]
def E10_of(i):
    n = max(len(P[i]), len(S[i]))
    PP = P[i] + [0] * (n - len(P[i])); SS = S[i] + [0] * (n - len(S[i]))
    return [216 * PP[k] - 625 * SS[k] for k in range(n)]
E10 = [E10_of(i) for i in range(6)]
# Taylor certificates at a = 10 (all coefficients positive):
S_TAY = [[195750000, 161493750, 53296875, 8734375, 703125, 21875],
         [310218750, 242306250, 74265625, 11078125, 796875, 21875],
         [141609375, 96546875, 23781250, 2500000, 93750],
         [30796875, 17140625, 2937500, 156250],
         [3890625, 1453125, 125000],
         [234375, 46875]]
E10_TAY = [[653312250000, 709293206250, 310250413125, 70316839625,
            8707466475, 555712765, 14108688],
           [391743281250, 382131513750, 139193216375, 24030354275,
            1970833125, 60899965],
           [101500700625, 83597795125, 23119368350, 2617877600, 102602730],
           [14939137125, 8982939775, 1579281700, 83369030],
           [1095552975, 393499275, 31050040],
           [4681065, 936213]]

def pair65_gap(m):
    """PAIR-65 factor gap: 5(6v-m) - 6(5v-m) = m (independent of v)."""
    return 5 * (6 * 7 - m) - 6 * (5 * 7 - m) - m

def G6fun(a, v):
    """G6_a(v) at integer v."""
    return (Fr(6) ** (a - 6) * Q6(a, v)
            - 6 * Fr(5) ** (a - 6) * Q5(a, v) * (5 * v - a + 6))

def R6_direct(a, s):
    """5^5 Q6(a,(a-5+s)/5) computed directly (independent of P_i)."""
    u = Fr(a - 5 + s, 5)
    return Fr(5) ** 5 * Q6(a, u)

def R5_direct(a, s):
    """5^5 (s+1) Q5(a,(a-5+s)/5) computed directly."""
    u = Fr(a - 5 + s, 5)
    return Fr(5) ** 5 * (s + 1) * Q5(a, u)

# ---------------- small-case polynomials ----------------
D6_7 = [0, 43200, 32400, -362880, -641520, 194400, 90720]
D6_7_SHIFT3 = [52034400, 132157440, 124837200, 58423680, 14521680,
               1827360, 90720]
D6_8 = [0, -187200, 352800, 2109600, 735120, -5184000, 4147920, 1723680]
D6_8_SHIFT1 = [3697920, 20820960, 57668400, 96497280, 97362720,
               55900800, 16213680, 1723680]
D6_9 = [0, 1071360, -3366720, -8029440, 11550240, 51187680, -55046880,
        43535520, 22861440]
D6_9_SHIFT1 = [63763200, 429747840, 1282386240, 2253094560, 2565829440,
               1915392960, 889822080, 226427040, 22861440]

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

def apply_tamper():
    global TAMPER, Q6C, P, S_TAY, E10_TAY, D6_7, E10, B6_COEFF
    if TAMPER == "band":
        def band6t(a): return (a - 7) // 6 + 1
        globals()["band6"] = band6t
    elif TAMPER == "q6lead":
        Q6C[5][1] += 1
    elif TAMPER == "p0lead":
        P[0][6] += 1
    elif TAMPER == "tay-e10":
        E10_TAY[0][0] += 1
    elif TAMPER == "tay-s":
        S_TAY[0][0] += 1
    elif TAMPER == "engine-t6":
        pass  # handled inside NumL_a
    elif TAMPER == "d67":
        D6_7[1] += 1
    elif TAMPER == "e10id":
        E10[5][0] += 1
    elif TAMPER == "b6coeff":
        B6_COEFF[1] += 1  # 40 -> 41
    else:
        raise SystemExit("unknown tamper: %s" % TAMPER)

B6_COEFF = [15, 40, 45, 24]  # d_4, d_3, d_2, d_1

def B6_of(a, v):
    c = B6_COEFF
    return (c[0] * diff(4, 0, a, v) + c[1] * diff(3, 0, a, v)
            + c[2] * diff(2, 0, a, v) + c[3] * diff(1, 0, a, v))

def B6_raw(a, v):
    return (15 * NumL_a(a, 4, v) - 20 * NumL_a(a, 3, v)
            + 15 * NumL_a(a, 2, v) - 6 * NumL_a(a, 1, v))

def run_gates():
    gates = []

    # ============ G1-REG ============
    g = Gate("G1-REG")
    for a in range(6, 31):
        for v in range(0, 51):
            g.check(NumL_a(a, 0, v) == 0, "NumL(0) nonzero %d %d" % (a, v))
    for a in range(6, 41):                       # T1 closed form, per-a complete
        for v in range(0, a + 1):
            g.check(NumL_a(a, 1, v) == T1(a, v), "T1 %d %d" % (a, v))
    for t in (2, 3, 4, 5, 6):                     # T-FACTOR per-a complete
        Wf = {2: W2, 3: W3, 4: W4, 5: W5, 6: W6}[t]
        Qf = {2: Q2, 3: Q3, 4: Q4, 5: Q5, 6: Q6}[t]
        for a in range(6, 41):
            for v in range(0, a + 1):
                g.check(NumL_a(a, t, v) == Wf(a, v) * Qf(a, v),
                        "TFACTOR t=%d %d %d" % (t, a, v))
    # Q6 closed form == K8406 Q_poly(a,6), bivariate complete grid
    # (deg_a <= 6, deg_v <= 5 -> 42 pts <= 7*6)
    for a in range(6, 13):
        Qp = Q_poly(a, 6)
        for v in range(0, 6):
            g.check(Q6(a, v) == peval(Qp, Fr(v)), "Qpoly t=6 %d %d" % (a, v))
    # Q6 support grid (beyond completeness)
    for a in range(13, 31):
        Qp = Q_poly(a, 6)
        for v in range(0, 8):
            g.check(Q6(a, v) == peval(Qp, Fr(v)), "Qpoly6s %d %d" % (a, v))
    # Q2..Q5 re-tie (K8414 G1 objects)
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
    for a in range(7, 61):
        for v in range(0, band6(a) + 1):
            for t in (1, 2, 3, 4, 5, 6):
                g.check(NumL_a(a, t, v) == 0, "band NumL t=%d %d %d" % (t, a, v))
            g.check(d6(a, v) == 0, "band d6 %d %d" % (a, v))
            s6 = NumL6(a, 6, v)                   # six-summand mechanism
            for i in range(6):
                g.check(s6[i] == 0, "band summand %d %d %d" % (i, a, v))
    gates.append(g)

    # ============ G3-MID ============
    g = Gate("G3-MID")
    for a in range(8, 61):
        for v in range(band6(a) + 1, band5(a) + 1):
            for t in (1, 2, 3, 4, 5):
                g.check(NumL_a(a, t, v) == 0, "mid NumL t=%d %d %d" % (t, a, v))
            g.check(NumL_a(a, 6, v) > 0, "mid NumL6 %d %d" % (a, v))
            g.check(d6(a, v) == NumL_a(a, 6, v), "mid d6 %d %d" % (a, v))
            g.check(d6(a, v) > 0, "mid sign %d %d" % (a, v))
    gates.append(g)

    # ============ G4-OUT ============
    g = Gate("G4-OUT")
    # (1) PAIR-65 factor identity: 5(6v-m) - 6(5v-m) = m
    for m in range(0, 201):
        g.check(pair65_gap(m) == 0, "pair65 %d" % m)
    # (2) signs on v >= band5+1, a >= 10
    for a in range(10, 41):
        for v in range(band5(a) + 1, band5(a) + 41):
            g.check(5 * v - a + 6 >= 1, "denom %d %d" % (a, v))
            g.check(W5(a, v) > 0, "W5pos %d %d" % (a, v))
            g.check(W6(a, v) > 0, "W6pos %d %d" % (a, v))
            g.check(NumL_a(a, 6, v) > 0, "TT6 %d %d" % (a, v))
            g.check(Q6(a, v) > 0, "Q6pos %d %d" % (a, v))
    # (3) product inequality: W6 * 5^(a-6) * (5v-a+6) >= 6^(a-6) * W5
    for a in range(10, 41):
        for v in range(band5(a) + 1, band5(a) + 21):
            lhs = Fr(W6(a, v)) * Fr(5) ** (a - 6) * (5 * v - a + 6)
            rhs = Fr(6) ** (a - 6) * W5(a, v)
            g.check(lhs >= rhs, "prodineq %d %d" % (a, v))
    # (4) s-decomposition per-a complete: R6 == sum P_i s^i,
    #     R5 == sum S_i s^i  (deg_a<=6, deg_s<=5 -> 7x6 complete)
    for a in range(10, 17):
        for s in range(0, 6):
            r6 = sum(Fr(poly_eval_int(P[i], a)) * s ** i for i in range(6))
            r5 = sum(Fr(poly_eval_int(S[i], a)) * s ** i for i in range(6))
            g.check(r6 == R6_direct(a, s), "R6id %d %d" % (a, s))
            g.check(r5 == R5_direct(a, s), "R5id %d %d" % (a, s))
    # (5) P/S support beyond completeness
    for a in range(17, 41):
        for s in (0, 1, 2, 7, 20):
            r6 = sum(Fr(poly_eval_int(P[i], a)) * s ** i for i in range(6))
            r5 = sum(Fr(poly_eval_int(S[i], a)) * s ** i for i in range(6))
            g.check(r6 == R6_direct(a, s), "R6sup %d %d" % (a, s))
            g.check(r5 == R5_direct(a, s), "R5sup %d %d" % (a, s))
    # (6) E10_i == 216 P_i - 625 S_i (identity, complete grids)
    for i in range(6):
        n = len(E10[i])
        for a in range(10, 10 + 8):
            PP = (P[i] + [0] * n)[:n]; SS = (S[i] + [0] * n)[:n]
            g.check(E10[i] == [216 * PP[k] - 625 * SS[k] for k in range(n)],
                    "E10id %d %d" % (i, a))
    # (7) Taylor certificates at a = 10: S_i(10+x) == S_TAY, E10_i likewise
    for i in range(6):
        for a in range(10, 31):
            x = a - 10
            g.check(poly_eval_int(S[i], a)
                    == sum(S_TAY[i][k] * x ** k for k in range(len(S_TAY[i]))),
                    "Stay %d %d" % (i, a))
            g.check(poly_eval_int(E10[i], a)
                    == sum(E10_TAY[i][k] * x ** k
                           for k in range(len(E10_TAY[i]))),
                    "E10tay %d %d" % (i, a))
        for k in range(len(S_TAY[i])):
            g.check(S_TAY[i][k] > 0, "Staypos %d %d" % (i, k))
        for k in range(len(E10_TAY[i])):
            g.check(E10_TAY[i][k] > 0, "E10taypos %d %d" % (i, k))
    # (8) support: S_i, E10_i > 0 direct on [10,30)
    for i in range(6):
        for a in range(10, 30):
            g.check(poly_eval_int(S[i], a) > 0, "Spre %d %d" % (i, a))
            g.check(poly_eval_int(E10[i], a) > 0, "E10pre %d %d" % (i, a))
    # (9) exponential bound: 6*5^(a-6) <= 6^(a-6)*625/216 for a >= 10
    #     <=> 216*6*5^(a-6) <= 625*6^(a-6)  (equality at a = 10)
    for a in range(10, 301):
        g.check(216 * 6 * 5 ** (a - 6) <= 625 * 6 ** (a - 6), "expo %d" % a)
    # (10) c_i > 0 directly (support) and 5^5 G6 > 0 on s-grid
    for a in range(10, 61):
        ci = []
        for i in range(6):
            ci.append(Fr(6) ** (a - 6) * poly_eval_int(P[i], a)
                      - 6 * Fr(5) ** (a - 6) * poly_eval_int(S[i], a))
            g.check(ci[i] > 0, "cipos %d %d" % (a, i))
        for s in range(0, 6):
            g.check(sum(ci[i] * s ** i for i in range(6)) > 0,
                    "G6pos %d %d" % (a, s))
    # (11) main chain: NumL(6)-6NumL(5) >= W5*G6/(5^(a-6)(5v-a+6)) > 0
    for a in range(10, 41):
        for v in range(band5(a) + 1, band5(a) + 41):
            lhs = Fr(NumL_a(a, 6, v) - 6 * NumL_a(a, 5, v))
            rhs = (Fr(W5(a, v)) * G6fun(a, v)
                   / (Fr(5) ** (a - 6) * (5 * v - a + 6)))
            g.check(lhs >= rhs, "chain %d %d" % (a, v))
            g.check(rhs > 0, "chainpos %d %d" % (a, v))
    # (12) B6 decomposition: B6_raw == 15 d4 + 40 d3 + 45 d2 + 24 d1
    for a in range(6, 41):
        for v in range(0, a + 1):
            g.check(B6_raw(a, v) == B6_of(a, v), "B6id %d %d" % (a, v))
    # (13) d_j >= 0 everywhere (T_j-EXACT re-tie, support)
    for a in range(6, 51):
        for v in range(0, 81):
            for j in (1, 2, 3, 4):
                g.check(diff(j, 0, a, v) >= 0, "dj %d %d %d" % (j, a, v))
    # (14) sub-range structure: B6 = 0 on band5 < v <= band4;
    #      d4 > 0 on v >= band4+1; d6 = M65 + B6 identity
    for a in range(10, 61):
        for v in range(band5(a) + 1, band5(a) + 41):
            m65 = NumL_a(a, 6, v) - 6 * NumL_a(a, 5, v)
            g.check(d6(a, v) == m65 + B6_raw(a, v), "split %d %d" % (a, v))
            if v <= band4(a):
                g.check(B6_raw(a, v) == 0, "B6zero %d %d" % (a, v))
                g.check(m65 > 0, "M65sub %d %d" % (a, v))
            else:
                g.check(diff(4, 0, a, v) > 0, "d4pos %d %d" % (a, v))
                g.check(B6_raw(a, v) > 0, "B6pos %d %d" % (a, v))
    gates.append(g)

    # ============ G5-CENSUS ============
    g = Gate("G5-CENSUS")
    for a in range(7, 31):
        for v in range(0, 51):
            d = d6(a, v)
            if a == 7:
                if v == 0:
                    g.check(d == 0, "census a7 zero %d" % v)
                elif v in (1, 2):
                    g.check(d < 0, "census a7 neg %d" % v)
                else:
                    g.check(d > 0, "census a7 pos %d" % v)
            else:
                if v <= band6(a):
                    g.check(d == 0, "census zero %d %d" % (a, v))
                else:
                    g.check(d > 0, "census pos %d %d" % (a, v))
    for a in range(7, 31):                          # sparse far check
        for v in (50, 100):
            d = d6(a, v)
            if a == 7:
                g.check(d > 0, "census a7 far %d" % v)
            else:
                g.check(d > 0 if v > band6(a) else d == 0,
                        "census far %d %d" % (a, v))
    g.check(d6(7, 1) == -643680, "a7 v1")
    g.check(d6(7, 2) == -924480, "a7 v2")
    gates.append(g)

    # ============ G5X-EXT ============
    g = Gate("G5X-EXT")
    for a in range(7, 61):
        for v in range(0, 151):
            d = d6(a, v)
            if a == 7:
                if v == 0:
                    g.check(d == 0, "ext a7 zero %d" % v)
                elif v in (1, 2):
                    g.check(d < 0, "ext a7 neg %d" % v)
                else:
                    g.check(d > 0, "ext a7 pos %d" % v)
            else:
                if v <= band6(a):
                    g.check(d == 0, "ext zero %d %d" % (a, v))
                else:
                    g.check(d > 0, "ext pos %d %d" % (a, v))
    gates.append(g)

    # ============ G6-SMALL ============
    g = Gate("G6-SMALL")
    for (a, D6, SHIFT, c) in ((7, D6_7, D6_7_SHIFT3, 3),
                              (8, D6_8, D6_8_SHIFT1, 1),
                              (9, D6_9, D6_9_SHIFT1, 1)):
        # per-a complete identity on v in [0, 30]
        for v in range(0, 31):
            g.check(sum(D6[i] * v ** i for i in range(len(D6))) == d6(a, v),
                    "small id a=%d v=%d" % (a, v))
        # taylor_shift reproduction
        g.check(taylor_shift([Fr(x) for x in D6], c)
                == [Fr(x) for x in SHIFT], "small taylor %d" % a)
        # all shifted coefficients positive
        for k, cc in enumerate(SHIFT):
            g.check(cc > 0, "small shift pos a=%d k=%d" % (a, k))
    # a=8,9: positivity for v >= 1 via shift at 1; band = 0 zero only at 0
    for a in (8, 9):
        g.check(d6(a, 0) == 0, "small a%d zero0" % a)
        for v in range(1, 21):
            g.check(d6(a, v) > 0, "small a%d pos %d" % (a, v))
    # a=7 exception values
    g.check(d6(7, 0) == 0, "a7 zero0")
    g.check(d6(7, 1) == -643680, "a7 v1 small")
    g.check(d6(7, 2) == -924480, "a7 v2 small")
    for v in range(3, 21):
        g.check(d6(7, v) > 0, "a7 pos %d" % v)
    gates.append(g)

    # ============ G7-DKX ============
    g = Gate("G7-DKX")
    # DK-ZEROS cross-tie: d_k = 0 on v <= (a-1-k)//k for k in {1..6}
    for k in (1, 2, 3, 4, 5, 6):
        for a in range(7, 41):
            b = (a - 1 - k) // k
            for v in range(0, b + 1):
                g.check(diff(k, 0, a, v) == 0, "dkx %d %d %d" % (k, a, v))
    # EXACT converse cross-tie k in {2..6}: zero set == band on census
    for k in (2, 3, 4, 5, 6):
        for a in range(7, 31):
            b = (a - 1 - k) // k
            for v in range(0, 51):
                d = diff(k, 0, a, v)
                if k == 6 and a == 7:
                    continue  # a=7 exception handled in G5/G6
                if v <= b:
                    g.check(d == 0, "xk zero %d %d %d" % (k, a, v))
                else:
                    g.check(d > 0, "xk pos %d %d %d" % (k, a, v))
    gates.append(g)

    return gates

def main():
    global TAMPER
    args = sys.argv[1:]
    if args and args[0] == "--tamper":
        TAMPER = args[1]
        apply_tamper()
    outpath = None
    for a in args:
        if a.endswith(".json"):
            outpath = a
    t0 = time.time()
    gates = run_gates()
    dt = time.time() - t0
    total = sum(g.checks for g in gates)
    failed = [g.name for g in gates if g.errors]
    report = {
        "theorem": "T6-EXACT",
        "kit": "caps-m4row-t6exact-20270101",
        "gates": [{"name": g.name, "checks": g.checks,
                   "errors": g.errors[:10]} for g in gates],
        "total_checks": total,
        "failed_gates": failed,
        "seconds": round(dt, 3),
        "tamper": TAMPER,
        "all_pass": not failed,
    }
    det = {k: report[k] for k in ("theorem", "kit", "gates", "total_checks",
                                  "failed_gates", "tamper", "all_pass")}
    report["md5"] = hashlib.md5(json.dumps(det, sort_keys=True,
                                           indent=1).encode()).hexdigest()
    if outpath:
        with open(outpath, "w") as f:
            json.dump(report, f, sort_keys=True, indent=1)
    print(json.dumps(report, sort_keys=True, indent=1))
    if failed:
        sys.exit(1)

if __name__ == "__main__":
    main()
