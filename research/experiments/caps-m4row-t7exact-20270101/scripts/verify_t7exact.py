#!/usr/bin/env python3
"""verify_t7exact.py - Theorem T7-EXACT verification kit (K8420 candidate).

Theorem T7-EXACT (universal, hand proof):
    (1) For all integers a >= 9, v >= 0:
        d_7(0)|(a,v) = 0  <=>  0 <= v <= (a-8)//7,
        strictly positive outside that band.
    (2) a = 8 exception (fully characterized):
        d_7(0)|(8,0) = 0;  d_7(0)|(8,v) < 0 for v in {1, 2}
        (-17670240, -1048320);  d_7(0)|(8,v) > 0 for all v >= 3.

d_k(0)|(a,v) = sum_{j=0}^{k} (-1)^(k-j) C(k,j) NumL_a(a,j,v), NumL(0)=0,
so d_7 = NumL(7) - 7NumL(6) + 21NumL(5) - 35NumL(4) + 35NumL(3)
         - 21NumL(2) + 7NumL(1).

Proof (band7 := (a-8)//7, band6 := (a-7)//6, band5 := (a-6)//5):
(i)    v <= band7 (a >= 8): DK-ZEROS k=7 (K8406): all six summands
       of NumL(7) vanish; NumL(t) = 0 for t <= 6 (BOARD-ZEROS;
       band7 <= band_t)  ->  d_7 = 0.
(ii)   band7 < v <= band6 (a >= 9): NumL(1..6) = 0, so
       d_7 = NumL(7) > 0 by TT-POSITIVITY-T18 t=7 (K8407; the
       t=7 sign determination is clean for a >= 9).
(iii)  v >= band6+1, a >= 13: BRACKET DECOMPOSITION (K8419):
       d_7 = [NumL(7) - 7NumL(6)] + B7,
       B7 = 21NumL(5)-35NumL(4)+35NumL(3)-21NumL(2)+7NumL(1)
          = 21 d_5 + 70 d_4 + 105 d_3 + 84 d_2 + 35 d_1  >= 0
       by T5/T4/T3/T2/T1-EXACT (K8414/K8413/K8411/K8409/K8404),
       with B7 = 0 for v <= band5 and B7 >= 21 d_5 > 0 for
       v >= band5+1.  Main comparison PAIR-76
       (6(7v-m) - 7(6v-m) = m >= 0) gives
       NumL(7) - 7NumL(6) >= W_6 G7_a(v)/(6^(a-7)(6v-a+7)),
       G7_a(v) := 7^(a-7) Q_7(v) - 7*6^(a-7)(6v-a+7) Q_6(v),
       using Q_7 > 0 (TT-POSITIVITY t=7 + W_7 > 0 + T-FACTOR),
       W_6 > 0, 6v-a+7 = s+1 >= 1 (s := 6v-a+6 >= 0).
       Lemma G7-POS (new, universal for a >= 10): with
       s = 6v-a+6, u = a-6+s = 6v,
       6^6 G7 = 7^(a-7) R7(a,s) - 7*6^(a-7) R6(a,s),
       R7 = 6^6 Q_7(a,u/6), R6 = 6^6 (s+1) Q_6(a,u/6), both
       degree 6 in s with coefficients P_i/S_i (integer polys
       in a, deg <= 7 / <= 6).  For a >= 13,
       7(6/7)^(a-7) <= 326592/117649 (equality exactly at a=13)
       and S_i(a) > 0 give
       c_i = 7^(a-7)P_i - 7*6^(a-7)S_i >= 7^(a-7) E13_i(a)/117649,
       E13_i = 117649 P_i - 326592 S_i; S_i and E13_i have
       all-positive Taylor certificates at a = 13  ->  positive
       for all real a >= 13  ->  all c_i > 0  ->  6^6 G7 > 0 for
       s >= 0  ->  NumL(7) - 7NumL(6) > 0 in the regime.
       NOTE: the out-regime threshold is a >= 13 = 2k-1 here,
       NOT 2k-2 = 12: M76 < 0 at a=12 (first at v=18), so the
       K8414/K8418 pattern "threshold = 2k-2" breaks at k=7;
       a in {9,10,11,12} are closed explicitly.
(iv)   a = 9, 10, 11, 12 (genuinely outside the G7-POS regime:
       M76 < 0 there): per-a complete polynomial identities with
       all-positive shift at v=1 (see G6-SMALL gate data).
(v)    a = 8: d_7(0)|(8,v) = 443520v + 564480v^2 - 4536000v^3
       - 12035520v^4 - 8694000v^5 + 5317200v^6 + 1270080v^7;
       p(w+3) all positive  ->  d_7(8,v) > 0 for v >= 3;
       d_7(8,1) = -17670240, d_7(8,2) = -1048320 explicit.

Gates (exact integer/Fraction, stdlib only, deterministic, fail-closed):
  G1-REG    engine regression; T-FACTOR t in {2,..,7} per-a complete
            (t=7 new, a >= 7); Q7 closed form vs K8406 Q_poly(a,7)
            bivariate complete grid (deg_a 7, deg_v 6 -> 8x7);
            Q6 re-tie.
  G2-BAND   regime (i) incl. six-summand vanishing mechanism.
  G3-MID    regime (ii).
  G4-OUT    regime (iii): PAIR-76, product inequality,
            s-decomposition (complete bivariate grids), P/S/E13
            identities, Taylor certificates at 13, exponential
            bound, main chain, B7 decomposition + d_j
            nonnegativity re-tie, sub-ranges.
  G5-CENSUS zero set exact match a in [8,30] x v in [0,50] + sparse,
            a=8 exception values.
  G5X-EXT   extended census a in [8,60] x v in [0,150].
  G6-SMALL  a=8,9,10,11,12 explicit polynomials (per-a complete
            identities, shifted all-positive forms, exception values).
  G7-DKX    DK-ZEROS cross-tie k in {1,..,7} + EXACT converse
            cross-tie k in {2,..,7}.

Usage:
  python3 verify_t7exact.py [output.json]
  python3 verify_t7exact.py --tamper NAME        (tamper test, exit 1)
"""
import sys, json, hashlib, time
from fractions import Fraction as Fr
from math import comb

def prodr(xs):
    r = 1
    for x in xs:
        r *= x
    return r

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
    if TAMPER == "engine-t7" and t == 7:
        return r + 1
    return r

def NumL7sum(a, t, v):
    N = t * (v + 1); tv = t * v
    t1 = prodr(N - j for j in range(4, a)) * prodr(tv - i for i in range(0, 4))
    t2 = (t - 1) * t * prodr(N - j for j in range(4, a)) * prodr(tv - i for i in range(0, 3))
    t3 = tv * prodr(N - j for j in range(1, a))
    t4 = (t - a) * t * prodr(N - j for j in range(1, a))
    t5 = prodr(tv - i for i in range(0, a))
    t6 = (t - 1) * t * prodr(tv - i for i in range(0, a - 1))
    return (4 * t1, 2 * t2, -2 * t3, -t4, -2 * t5, -t6)

def diff(k, t0, a, v):
    return sum((-1) ** (k - j) * comb(k, j) * NumL_a(a, t0 + j, v)
               for j in range(k + 1))

def d7(a, v):
    return diff(7, 0, a, v)

def band7(a): return (a - 8) // 7
def band6(a): return (a - 7) // 6
def band5(a): return (a - 6) // 5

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
Q6C = [[-27360, 35568, -20648, 6120, -950, 72, -2],
       [-268560, 257640, -110160, 22800, -2160, 72],
       [-1054080, 709560, -205200, 25920, -1080],
       [-2131920, 930960, -155520, 8640],
       [-2177280, 583200, -38880],
       [-699840, 139968]]
def Q6(a, v):
    return sum(poly_eval_int(Q6C[i], a) * v ** i for i in range(6))
Q7C = [[-257040, 368352, -240632, 83468, -16310, 1778, -98, 2],
       [-3152268, 3455284, -1752828, 456680, -62230, 4116, -98],
       [-15846600, 12826828, -4795140, 871220, -72030, 2058],
       [-42461685, 24142055, -6098540, 672280, -24010],
       [-64286775, 24286115, -3529470, 168070],
       [-49765527, 12353145, -705894],
       [-12353145, 2470629]]
def Q7(a, v):
    return sum(poly_eval_int(Q7C[i], a) * v ** i for i in range(7))

def W2(a, v): return prodr(2 * v - m for m in range(0, a - 2))
def W3(a, v): return prodr(3 * v - m for m in range(0, a - 3))
def W4(a, v): return prodr(4 * v - m for m in range(0, a - 4))
def W5(a, v): return prodr(5 * v - m for m in range(0, a - 5))
def W6(a, v): return prodr(6 * v - m for m in range(0, a - 6))
def W7(a, v): return prodr(7 * v - m for m in range(0, a - 7))
def T1(a, v): return 3 * (a - 5) * prodr(v - i for i in range(0, a - 1))

# ---------------- G7-POS objects ----------------
# s := 6v - a + 6 (>= 0 iff v >= band6+1); u := a - 6 + s = 6v.
# 6^6 G7 = 7^(a-7) R7(a,s) - 7*6^(a-7) R6(a,s)
P = [[122981483520, -127504222848, 49300259904, -7492142952,
      -226970100, 223770078, -27176919, 1098057],
     [-127571407488, 99148541184, -23174228952, -528512040,
      1013016690, -148237740, 6862842],
     [49475966400, -23727348792, -240045120, 1814970780,
      -333534915, 18117603],
     [-7755902280, 132247080, 1608141780, -395300640, 26074860],
     [-27227340, 715473990, -259416045, 21933135],
     [146120058, -88942644, 10588410],
     [-12353145, 2470629]]
S = [[-7390310400, 5072440320, -905499648, -125971200, 65318400,
      -8398080, 373248],
     [-2306672640, 3184738560, -1220427648, 111507840, 27527040,
      -6438528, 373248],
     [4145852160, -2139644160, 5598720, 170294400, -33592320, 1959552],
     [-1028764800, -62052480, 261740160, -62519040, 4199040],
     [-43390080, 164695680, -55987200, 4665600],
     [43390080, -24354432, 2799360],
     [-4199040, 839808]]
def E13_of(i):
    n = max(len(P[i]), len(S[i]))
    PP = P[i] + [0] * (n - len(P[i])); SS = S[i] + [0] * (n - len(S[i]))
    return [117649 * PP[k] - 326592 * SS[k] for k in range(n)]
E13 = [E13_of(i) for i in range(7)]
S_TAY = [[177770557440, 123898553856, 35813705472, 5478347520,
          465626880, 20715264, 373248],
         [275041598976, 181947949056, 49491378432, 7062318720,
          555206400, 22674816, 373248],
         [119551147776, 68969698560, 15635825280, 1735136640,
          93778560, 1959552],
         [24973090560, 11947201920, 2081324160, 155831040, 4199040],
         [2886140160, 1074487680, 125971200, 4665600],
         [199874304, 48428928, 2799360],
         [6718464, 839808]]
E13_TAY = [[490462855554278040, 415289121090868227, 148530444046709004,
            29079469792669107, 3360892457166720, 228647231685873,
            8436625873116, 129185307993],
           [275183871922288224, 205371549562490640, 62281809917435178,
            9832509697253040, 851028483802140, 38132271499392,
            685506687642],
           [65521050241683960, 41758594391609487, 10232911693914840,
            1208630401930350, 68681285215200, 1491543868563],
           [8548715908931520, 4412674095748800, 806318918391420,
            62119526604240, 1696308332460],
           [659756212322760, 248003303434425, 28974820156380,
            1056663764415],
           [26407337727456, 6108098473008, 331467266970],
           [131139655080, 16392456885]]

def pair76_gap(m):
    return 6 * (7 * 7 - m) - 7 * (6 * 7 - m) - m

def G7fun(a, v):
    return (Fr(7) ** (a - 7) * Q7(a, v)
            - 7 * Fr(6) ** (a - 7) * Q6(a, v) * (6 * v - a + 7))

def R7_direct(a, s):
    u = Fr(a - 6 + s, 6)
    return Fr(6) ** 6 * Q7(a, u)

def R6_direct(a, s):
    u = Fr(a - 6 + s, 6)
    return Fr(6) ** 6 * (s + 1) * Q6(a, u)

# ---------------- small-case polynomials ----------------
D7_8 = [0, 443520, 564480, -4536000, -12035520, -8694000, 5317200,
        1270080]
D7_8_SHIFT3 = [3450323520, 9294148080, 9904058640, 5540542560,
               1775602080, 327060720, 31988880, 1270080]
D7_9 = [0, -2177280, 3487680, 33344640, 22952160, -43545600,
        -80871840, 107815680, 27941760]
D7_9_SHIFT1 = [68947200, 471925440, 1639199520, 3410547840, 4321618560,
               3300091200, 1456207200, 331349760, 27941760]
D7_10 = [0, 13970880, -41459040, -155917440, 228276720, 588843360,
         811964160, -1060164000, 1423442160, 444528000]
D7_10_SHIFT1 = [2253484800, 16159550400, 52524289440, 102832279200,
                133897695120, 118920473280, 70587548640, 26330381280,
                5424194160, 444528000]
D7_11 = [0, -108380160, 408401280, 743561280, -2885480640,
         -1524096000, -3428369280, 23883078240, -16842319200,
         13711148640, 5804900640]
D7_11_SHIFT1 = [19762444800, 177098826240, 703441287360, 1646455718880,
                2541647757600, 2726720146080, 2062933860960,
                1079333952480, 367778547360, 71760155040, 5804900640]
D7_12 = [0, 976872960, -4185034560, -3204028800, 28305330480,
         -16435082160, 57690244080, -323704765440, 427799297520,
         -230112666000, 90807781680, 66403592640]
D7_12_SHIFT1 = [94341542400, 1084146456960, 5492109752640,
                16250627867040, 31416391424880, 42056491836240,
                40188767225040, 27624753011520, 13399728264720,
                4330162746000, 821247300720, 66403592640]

B7_COEFF = [21, 70, 105, 84, 35]  # d_5, d_4, d_3, d_2, d_1

def B7_of(a, v):
    c = B7_COEFF
    return (c[0] * diff(5, 0, a, v) + c[1] * diff(4, 0, a, v)
            + c[2] * diff(3, 0, a, v) + c[3] * diff(2, 0, a, v)
            + c[4] * diff(1, 0, a, v))

def B7_raw(a, v):
    return (21 * NumL_a(a, 5, v) - 35 * NumL_a(a, 4, v)
            + 35 * NumL_a(a, 3, v) - 21 * NumL_a(a, 2, v)
            + 7 * NumL_a(a, 1, v))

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
    global TAMPER, Q7C, P, S_TAY, E13_TAY, D7_8, E13, B7_COEFF
    if TAMPER == "band":
        def band7t(a): return (a - 8) // 7 + 1
        globals()["band7"] = band7t
    elif TAMPER == "q7lead":
        Q7C[6][1] += 1
    elif TAMPER == "p0lead":
        P[0][7] += 1
    elif TAMPER == "tay-e13":
        E13_TAY[0][0] += 1
    elif TAMPER == "tay-s":
        S_TAY[0][0] += 1
    elif TAMPER == "engine-t7":
        pass
    elif TAMPER == "d78":
        D7_8[1] += 1
    elif TAMPER == "e13id":
        E13[6][0] += 1
    elif TAMPER == "b7coeff":
        B7_COEFF[1] += 1  # 70 -> 71
    else:
        raise SystemExit("unknown tamper: %s" % TAMPER)

def run_gates():
    gates = []

    # ============ G1-REG ============
    g = Gate("G1-REG")
    for a in range(6, 31):
        for v in range(0, 51):
            g.check(NumL_a(a, 0, v) == 0, "NumL(0) nonzero %d %d" % (a, v))
    for a in range(6, 41):
        for v in range(0, a + 1):
            g.check(NumL_a(a, 1, v) == T1(a, v), "T1 %d %d" % (a, v))
    for t in (2, 3, 4, 5, 6, 7):
        Wf = {2: W2, 3: W3, 4: W4, 5: W5, 6: W6, 7: W7}[t]
        Qf = {2: Q2, 3: Q3, 4: Q4, 5: Q5, 6: Q6, 7: Q7}[t]
        alo = 7 if t == 7 else 6     # t=7: T-FACTOR holds from a=7
        for a in range(alo, 41):
            for v in range(0, a + 1):
                g.check(NumL_a(a, t, v) == Wf(a, v) * Qf(a, v),
                        "TFACTOR t=%d %d %d" % (t, a, v))
    # Q7 closed form == K8406 Q_poly(a,7), bivariate complete grid
    # (deg_a <= 7, deg_v <= 6 -> 56 pts <= 8*7)
    for a in range(6, 14):
        Qp = Q_poly(a, 7)
        for v in range(0, 7):
            g.check(Q7(a, v) == peval(Qp, Fr(v)), "Qpoly t=7 %d %d" % (a, v))
    for a in range(14, 31):
        Qp = Q_poly(a, 7)
        for v in range(0, 8):
            g.check(Q7(a, v) == peval(Qp, Fr(v)), "Qpoly7s %d %d" % (a, v))
    # Q6 re-tie (K8418)
    for a in range(6, 13):
        Qp = Q_poly(a, 6)
        for v in range(0, 6):
            g.check(Q6(a, v) == peval(Qp, Fr(v)), "Qpoly t=6 %d %d" % (a, v))
    gates.append(g)

    # ============ G2-BAND ============
    g = Gate("G2-BAND")
    for a in range(8, 61):
        for v in range(0, band7(a) + 1):
            for t in (1, 2, 3, 4, 5, 6, 7):
                g.check(NumL_a(a, t, v) == 0, "band NumL t=%d %d %d" % (t, a, v))
            g.check(d7(a, v) == 0, "band d7 %d %d" % (a, v))
            s7 = NumL7sum(a, 7, v)
            for i in range(6):
                g.check(s7[i] == 0, "band summand %d %d %d" % (i, a, v))
    gates.append(g)

    # ============ G3-MID ============
    g = Gate("G3-MID")
    for a in range(9, 61):
        for v in range(band7(a) + 1, band6(a) + 1):
            for t in (1, 2, 3, 4, 5, 6):
                g.check(NumL_a(a, t, v) == 0, "mid NumL t=%d %d %d" % (t, a, v))
            g.check(NumL_a(a, 7, v) > 0, "mid NumL7 %d %d" % (a, v))
            g.check(d7(a, v) == NumL_a(a, 7, v), "mid d7 %d %d" % (a, v))
            g.check(d7(a, v) > 0, "mid sign %d %d" % (a, v))
    gates.append(g)

    # ============ G4-OUT ============
    g = Gate("G4-OUT")
    # (1) PAIR-76 factor identity: 6(7v-m) - 7(6v-m) = m
    for m in range(0, 201):
        g.check(pair76_gap(m) == 0, "pair76 %d" % m)
    # (2) signs on v >= band6+1, a >= 13
    for a in range(13, 41):
        for v in range(band6(a) + 1, band6(a) + 41):
            g.check(6 * v - a + 7 >= 1, "denom %d %d" % (a, v))
            g.check(W6(a, v) > 0, "W6pos %d %d" % (a, v))
            g.check(W7(a, v) > 0, "W7pos %d %d" % (a, v))
            g.check(NumL_a(a, 7, v) > 0, "TT7 %d %d" % (a, v))
            g.check(Q7(a, v) > 0, "Q7pos %d %d" % (a, v))
    # (3) product inequality: W7 * 6^(a-7) * (6v-a+7) >= 7^(a-7) * W6
    for a in range(13, 41):
        for v in range(band6(a) + 1, band6(a) + 21):
            lhs = Fr(W7(a, v)) * Fr(6) ** (a - 7) * (6 * v - a + 7)
            rhs = Fr(7) ** (a - 7) * W6(a, v)
            g.check(lhs >= rhs, "prodineq %d %d" % (a, v))
    # (4) s-decomposition per-a complete: R7 == sum P_i s^i,
    #     R6 == sum S_i s^i (deg_a 7/6, deg_s 6 -> 8x7 / 7x7 complete)
    for a in range(13, 21):
        for s in range(0, 7):
            r7 = sum(Fr(poly_eval_int(P[i], a)) * s ** i for i in range(7))
            r6 = sum(Fr(poly_eval_int(S[i], a)) * s ** i for i in range(7))
            g.check(r7 == R7_direct(a, s), "R7id %d %d" % (a, s))
            g.check(r6 == R6_direct(a, s), "R6id %d %d" % (a, s))
    # (5) P/S support beyond completeness
    for a in range(21, 41):
        for s in (0, 1, 2, 7, 20):
            r7 = sum(Fr(poly_eval_int(P[i], a)) * s ** i for i in range(7))
            r6 = sum(Fr(poly_eval_int(S[i], a)) * s ** i for i in range(7))
            g.check(r7 == R7_direct(a, s), "R7sup %d %d" % (a, s))
            g.check(r6 == R6_direct(a, s), "R6sup %d %d" % (a, s))
    # (6) E13_i == 117649 P_i - 326592 S_i (identity)
    for i in range(7):
        n = len(E13[i])
        for a in range(13, 21):
            PP = (P[i] + [0] * n)[:n]; SS = (S[i] + [0] * n)[:n]
            g.check(E13[i] == [117649 * PP[k] - 326592 * SS[k]
                               for k in range(n)],
                    "E13id %d %d" % (i, a))
    # (7) Taylor certificates at a = 13
    for i in range(7):
        for a in range(13, 31):
            x = a - 13
            g.check(poly_eval_int(S[i], a)
                    == sum(S_TAY[i][k] * x ** k for k in range(len(S_TAY[i]))),
                    "Stay %d %d" % (i, a))
            g.check(poly_eval_int(E13[i], a)
                    == sum(E13_TAY[i][k] * x ** k
                           for k in range(len(E13_TAY[i]))),
                    "E13tay %d %d" % (i, a))
        for k in range(len(S_TAY[i])):
            g.check(S_TAY[i][k] > 0, "Staypos %d %d" % (i, k))
        for k in range(len(E13_TAY[i])):
            g.check(E13_TAY[i][k] > 0, "E13taypos %d %d" % (i, k))
    # (8) support: S_i, E13_i > 0 direct on [13,35)
    for i in range(7):
        for a in range(13, 35):
            g.check(poly_eval_int(S[i], a) > 0, "Spre %d %d" % (i, a))
            g.check(poly_eval_int(E13[i], a) > 0, "E13pre %d %d" % (i, a))
    # (9) exponential bound: 7*6^(a-7) <= 7^(a-7)*326592/117649
    #     <=> 117649*7*6^(a-7) <= 326592*7^(a-7)  (equality at a = 13)
    for a in range(13, 301):
        g.check(117649 * 7 * 6 ** (a - 7) <= 326592 * 7 ** (a - 7),
                "expo %d" % a)
    # (10) c_i > 0 directly (support) and 6^6 G7 > 0 on s-grid
    for a in range(13, 61):
        ci = []
        for i in range(7):
            ci.append(Fr(7) ** (a - 7) * poly_eval_int(P[i], a)
                      - 7 * Fr(6) ** (a - 7) * poly_eval_int(S[i], a))
            g.check(ci[i] > 0, "cipos %d %d" % (a, i))
        for s in range(0, 7):
            g.check(sum(ci[i] * s ** i for i in range(7)) > 0,
                    "G7pos %d %d" % (a, s))
    # (11) main chain: NumL(7)-7NumL(6) >= W6*G7/(6^(a-7)(6v-a+7)) > 0
    for a in range(13, 41):
        for v in range(band6(a) + 1, band6(a) + 41):
            lhs = Fr(NumL_a(a, 7, v) - 7 * NumL_a(a, 6, v))
            rhs = (Fr(W6(a, v)) * G7fun(a, v)
                   / (Fr(6) ** (a - 7) * (6 * v - a + 7)))
            g.check(lhs >= rhs, "chain %d %d" % (a, v))
            g.check(rhs > 0, "chainpos %d %d" % (a, v))
    # (12) B7 decomposition: B7_raw == 21 d5 + 70 d4 + 105 d3 + 84 d2
    #     + 35 d1  (K8419 instance)
    for a in range(6, 41):
        for v in range(0, a + 1):
            g.check(B7_raw(a, v) == B7_of(a, v), "B7id %d %d" % (a, v))
    # (13) d_j >= 0 everywhere (T_j-EXACT re-tie, support).
    #     NOTE: a starts at 7 because d_5 has the known a=6 exception
    #     (K8414: d_5(6,1) = -26880, d_5(6,2) = -129360 < 0); the
    #     B7 >= 0 use in the theorem only needs a >= 13 anyway.
    for a in range(7, 51):
        for v in range(0, 81):
            for j in (1, 2, 3, 4, 5):
                g.check(diff(j, 0, a, v) >= 0, "dj %d %d %d" % (j, a, v))
    # (14) sub-range structure and d7 = M76 + B7 split
    for a in range(13, 61):
        for v in range(band6(a) + 1, band6(a) + 41):
            m76 = NumL_a(a, 7, v) - 7 * NumL_a(a, 6, v)
            g.check(d7(a, v) == m76 + B7_raw(a, v), "split %d %d" % (a, v))
            if v <= band5(a):
                g.check(B7_raw(a, v) == 0, "B7zero %d %d" % (a, v))
                g.check(m76 > 0, "M76sub %d %d" % (a, v))
            else:
                g.check(diff(5, 0, a, v) > 0, "d5pos %d %d" % (a, v))
                g.check(B7_raw(a, v) > 0, "B7pos %d %d" % (a, v))
    gates.append(g)

    # ============ G5-CENSUS ============
    g = Gate("G5-CENSUS")
    for a in range(8, 31):
        for v in range(0, 51):
            d = d7(a, v)
            if a == 8:
                if v == 0:
                    g.check(d == 0, "census a8 zero %d" % v)
                elif v in (1, 2):
                    g.check(d < 0, "census a8 neg %d" % v)
                else:
                    g.check(d > 0, "census a8 pos %d" % v)
            else:
                if v <= band7(a):
                    g.check(d == 0, "census zero %d %d" % (a, v))
                else:
                    g.check(d > 0, "census pos %d %d" % (a, v))
    for a in range(8, 31):
        for v in (50, 100):
            d = d7(a, v)
            if a == 8:
                g.check(d > 0, "census a8 far %d" % v)
            else:
                g.check(d > 0 if v > band7(a) else d == 0,
                        "census far %d %d" % (a, v))
    g.check(d7(8, 1) == -17670240, "a8 v1")
    g.check(d7(8, 2) == -1048320, "a8 v2")
    gates.append(g)

    # ============ G5X-EXT ============
    g = Gate("G5X-EXT")
    for a in range(8, 61):
        for v in range(0, 151):
            d = d7(a, v)
            if a == 8:
                if v == 0:
                    g.check(d == 0, "ext a8 zero %d" % v)
                elif v in (1, 2):
                    g.check(d < 0, "ext a8 neg %d" % v)
                else:
                    g.check(d > 0, "ext a8 pos %d" % v)
            else:
                if v <= band7(a):
                    g.check(d == 0, "ext zero %d %d" % (a, v))
                else:
                    g.check(d > 0, "ext pos %d %d" % (a, v))
    gates.append(g)

    # ============ G6-SMALL ============
    g = Gate("G6-SMALL")
    for (a, D7, SHIFT, c) in ((8, D7_8, D7_8_SHIFT3, 3),
                              (9, D7_9, D7_9_SHIFT1, 1),
                              (10, D7_10, D7_10_SHIFT1, 1),
                              (11, D7_11, D7_11_SHIFT1, 1),
                              (12, D7_12, D7_12_SHIFT1, 1)):
        for v in range(0, 36):
            g.check(sum(D7[i] * v ** i for i in range(len(D7))) == d7(a, v),
                    "small id a=%d v=%d" % (a, v))
        g.check(taylor_shift([Fr(x) for x in D7], c)
                == [Fr(x) for x in SHIFT], "small taylor %d" % a)
        for k, cc in enumerate(SHIFT):
            g.check(cc > 0, "small shift pos a=%d k=%d" % (a, k))
    # a=9..12: zero set {0}, positivity for v >= 1
    for a in (9, 10, 11, 12):
        g.check(d7(a, 0) == 0, "small a%d zero0" % a)
        for v in range(1, 21):
            g.check(d7(a, v) > 0, "small a%d pos %d" % (a, v))
    # a=8 exception values
    g.check(d7(8, 0) == 0, "a8 zero0")
    g.check(d7(8, 1) == -17670240, "a8 v1 small")
    g.check(d7(8, 2) == -1048320, "a8 v2 small")
    for v in range(3, 21):
        g.check(d7(8, v) > 0, "a8 pos %d" % v)
    gates.append(g)

    # ============ G7-DKX ============
    g = Gate("G7-DKX")
    for k in (1, 2, 3, 4, 5, 6, 7):
        for a in range(8, 41):
            b = (a - 1 - k) // k
            for v in range(0, b + 1):
                g.check(diff(k, 0, a, v) == 0, "dkx %d %d %d" % (k, a, v))
    for k in (2, 3, 4, 5, 6, 7):
        for a in range(8, 31):
            b = (a - 1 - k) // k
            for v in range(0, 51):
                d = diff(k, 0, a, v)
                if k == 7 and a == 8:
                    continue  # a=8 exception handled in G5/G6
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
        "theorem": "T7-EXACT",
        "kit": "caps-m4row-t7exact-20270101",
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
