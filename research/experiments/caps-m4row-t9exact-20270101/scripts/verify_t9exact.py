#!/usr/bin/env python3
"""verify_t9exact.py - Theorem T9-EXACT verification kit (K8425 candidate).

Theorem T9-EXACT (universal, hand proof):
    (1) For all integers a >= 10, v >= 0:
        d_9(0)|(a,v) = 0  <=>  0 <= v <= (a-10)//9.
        For a >= 12 the value is strictly positive outside that band.
    (2) a = 10 exception (exception row 1):
        d_9(0)|(10,0) = 0;  d_9(0)|(10,v) < 0 for v in {1, 2}
        (-16016071680, -67010146560);  d_9(0)|(10,v) > 0 for v >= 3.
    (3) a = 11 exception (NEW - the first k with a SECOND exception
        row; the K8411 near-diagonal census observation "a=k+2, v=1
        negative for k >= 9" becomes load-bearing at k=9):
        d_9(0)|(11,0) = 0;  d_9(0)|(11,1) = -22678548480 < 0;
        d_9(0)|(11,v) > 0 for all v >= 2.

Component lemma TT-POS-T9 (extends K8407 TT-POSITIVITY-T18 from
t in [1,8] to t=9, same certificate method):
    For all integers a >= 10, v >= 0:
    NumL_a(a,9,v) = 0  iff  0 <= v <= (a-10)//9,
    NumL_a(a,9,v) > 0  for  v >= (a-10)//9 + 1.
    Proof: threshold substitution s := 9v-(a-9); P_9(a,s) :=
    9^8 Q_9(a,(a-9+s)/9) has degree 8 in s with coefficients
    C9_i(a) (integer polys, deg_a <= 9); all C9_i have
    all-nonnegative Taylor certificates at a=11 (positive
    constant terms) -> P_9 > 0 for a >= 11, s >= 0; the single
    exception (a,t)=(10,9) is closed by an all-positive Taylor
    certificate of P_9(10,8+w) at s_min = 8.

d_9 = NumL(9) - 9NumL(8) + 36NumL(7) - 84NumL(6) + 126NumL(5)
      - 126NumL(4) + 84NumL(3) - 36NumL(2) + 9NumL(1), NumL(0)=0.

Proof (band9 := (a-10)//9, band8 := (a-9)//8, band7 := (a-8)//7):
(i)    v <= band9 (a >= 10): DK-ZEROS k=9 (K8406); NumL(t)=0 for
       t <= 8 (BOARD-ZEROS; band9 <= band_t)  ->  d_9 = 0.
(ii)   band9 < v <= band8: NumL(1..8) = 0, so d_9 = NumL(9) > 0
       by TT-POS-T9 (above; regime nonempty iff a >= 19).
(iii)  v >= band8+1, a >= 19: BRACKET DECOMPOSITION (K8419):
       d_9 = [NumL(9) - 9NumL(8)] + B9,
       B9 = 36 d_7 + 168 d_6 + 378 d_5 + 504 d_4 + 420 d_3
           + 216 d_2 + 63 d_1  >= 0
       by T7/T6/T5/T4/T3/T2/T1-EXACT
       (K8420/K8418/K8414/K8413/K8411/K8409/K8404; d_7 needs
       a >= 9 per the K8420 a=8 exception), with B9 = 0 for
       v <= band7 and B9 >= 36 d_7 > 0 for v >= band7+1.
       PAIR-98 (8(9v-m) - 9(8v-m) = m >= 0) gives
       NumL(9) - 9NumL(8) >= W_8 G9_a(v)/(8^(a-9)(8v-a+9)),
       G9_a(v) := 9^(a-9) Q_9(v) - 9*8^(a-9)(8v-a+9) Q_8(v).
       Lemma G9-POS (new, universal for a >= 19): with
       s = 8v-a+8, u = a-8+s = 8v,
       8^8 G9 = 9^(a-9) R9(a,s) - 9*8^(a-9) R8(a,s),
       R9 = 8^8 Q_9(a,u/8), R8 = 8^8 (s+1) Q_8(a,u/8), both
       degree 8 in s with coefficients P_i/S_i (deg_a <= 9/8).
       For a >= 19, 9(8/9)^(a-9) <= 9663676416/3486784401
       (equality exactly at a=19 = a0(9), the K8422 THRESH-FLIP
       base) and S_i(a) > 0 give
       c_i = 9^(a-9)P_i - 9*8^(a-9)S_i >= 9^(a-9) E19_i/9^10,
       E19_i = 3486784401 P_i - 9663676416 S_i; S_i and E19_i
       have all-positive Taylor certificates at a = 19.
(iv)   a in {12..18}: per-a complete polynomial identities,
       all-positive shift at v=1 (G6-SMALL data).
(v)    a = 11: p(w+2) all positive -> d_9(11,v) > 0 for v >= 2;
       d_9(11,1) = -22678548480 explicit.
(vi)   a = 10: p(w+3) all positive -> d_9(10,v) > 0 for v >= 3;
       d_9(10,1) = -16016071680, d_9(10,2) = -67010146560.

T-FACTOR t=9 note (K8423 tie-in): for t=9 the corrected lower
limit max(0,min(4-t,a-t)) = 0 always, so Q* == Q_pub; the identity
NumL(9) = W_9 Q_9 holds for all a >= 9 (machine-complete here,
including the t=a borderline a=9, outside the K8423 UNIV scope
t <= a-1), and fails for all a in {2..8} (finite observation).

Gates (exact integer/Fraction, stdlib only, deterministic, fail-closed):
  G1-REG    engine regression; T-FACTOR t in {2,..,9} per-a complete
            (t=9 new, a >= 9); Q9 closed form vs K8406 Q_poly(a,9)
            bivariate complete grid (deg_a 9, deg_v 8 -> 10x9);
            Q8 re-tie; K8423 Qstar(t=9) == Q_pub cross-tie.
  G2-BAND   regime (i) incl. six-summand vanishing mechanism.
  G3-TTPOS  Lemma TT-POS-T9: s-substitution complete grid, Taylor
            certificates at a=11, exception (10,9) at s_min=8,
            full engine sign census.
  G4-OUT    regime (iii): PAIR-98, product inequality,
            s-decomposition (complete bivariate grids), P/S/E19
            identities, Taylor certificates at 19, exponential
            bound, main chain, B9 decomposition + d_j
            nonnegativity re-tie, sub-ranges.
  G5-CENSUS zero set exact match a in [10,30] x v in [0,50] + sparse,
            a=10 and a=11 exception values.
  G5X-EXT   extended census a in [10,60] x v in [0,150].
  G6-SMALL  a=10,11,12,13,14,15,16,17,18 explicit polynomials (per-a
            complete identities, shifted all-positive forms,
            exception values).
  G7-DKX    DK-ZEROS cross-tie k in {1,..,9} + EXACT converse
            cross-tie k in {2,..,9}.

Usage:
  python3 verify_t9exact.py [output.json]
  python3 verify_t9exact.py --tamper NAME        (tamper test, exit 1)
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
    if TAMPER == "engine-t9" and t == 9:
        return r + 1
    return r

def NumL9sum(a, t, v):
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

def d9(a, v):
    return diff(9, 0, a, v)

def band9(a): return (a - 10) // 9
def band8(a): return (a - 9) // 8
def band7(a): return (a - 8) // 7
def band6(a): return (a - 7) // 6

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
def Qstar_poly(a_, t_):
    # K8423 T-FACTOR-UNIV corrected form; for t=9 lo = 0 always.
    lo = max(0, min(4 - t_, a_ - t_))
    A = prodterm([-i for i in range(lo, 4)], t_)
    B = prodterm([-i for i in range(lo, 3)], t_)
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
Q8C = [[-2661120, 4138272, -2972408, 1166312, -270298, 37688, -3052, 128, -2],
       [-39516672, 48394880, -27991488, 8649536, -1507520, 146496, -7168, 128],
       [-245504000, 230655488, -103794432, 24120320, -2929920, 172032, -3584],
       [-835215360, 581296128, -192962560, 31252480, -2293760, 57344],
       [-1691648000, 836075520, -187514880, 18350080, -573440],
       [-2020343808, 684457984, -88080384, 3670016],
       [-1247805440, 293601280, -14680064],
       [-251658240, 50331648]]
def Q8(a, v):
    return sum(poly_eval_int(Q8C[i], a) * v ** i for i in range(8))
# Q9 closed form: deg_a <= 9, deg_v = 8,
# lead 1162261467(a-5) = 3*9^9*(a-5) (K8417 Q-LEAD t=9 instance).
Q9C = [[-30119040, 50202144, -38993688, 16904032, -4473378, 747474, -78372, 4908, -162, 2],
       [-528880752, 710762688, -456408864, 161041608, -33636330, 4232088, -309204, 11664, -162],
       [-3949165044, 4193792172, -2174061708, 605453940, -95221980, 8348508, -367416, 5832],
       [-16492018284, 13485820572, -5449085460, 1142663760, -125227620, 6613488, -122472],
       [-42369724215, 25846475571, -7712980380, 1127048580, -74401740, 1653372],
       [-68538882888, 30177345744, -6086062332, 535692528, -14880348],
       [-67028527566, 20869688070, -2410616376, 89282088],
       [-34265189916, 7748409780, -344373768],
       [-5811307335, 1162261467]]
def Q9(a, v):
    return sum(poly_eval_int(Q9C[i], a) * v ** i for i in range(9))

def W2(a, v): return prodr(2 * v - m for m in range(0, a - 2))
def W3(a, v): return prodr(3 * v - m for m in range(0, a - 3))
def W4(a, v): return prodr(4 * v - m for m in range(0, a - 4))
def W5(a, v): return prodr(5 * v - m for m in range(0, a - 5))
def W6(a, v): return prodr(6 * v - m for m in range(0, a - 6))
def W7(a, v): return prodr(7 * v - m for m in range(0, a - 7))
def W8(a, v): return prodr(8 * v - m for m in range(0, a - 8))
def W9(a, v): return prodr(9 * v - m for m in range(0, a - 9))
def T1(a, v): return 3 * (a - 5) * prodr(v - i for i in range(0, a - 1))

# ---------------- TT-POS-T9 objects ----------------
# P_9(a,s) := 9^8 Q_9(a,(a-9+s)/9) = sum C9_i(a) s^i, deg_s 8,
# C9_i integer polys in a, deg_a <= 9.
C9 = [[27383252086189440, -31166317080993168, 14933713177330236, -3863096080991856, 562465201760469, -39551886862173, -330857097606, 281783835666, -19758444939, 473513931],
      [-31169788368574608, 29909881441527048, -11635051900818204, 2275928007223752, -206456636868426, -227803247532, 1760955262668, -144120421908, 3874204890],
      [14945100240342924, -11680815558660840, 3452992811108442, -430307678851974, 3823840226430, 4648271027022, -455606495064, 13947137604],
      [-3878328593684916, 2328062407587504, -447702083967096, 10956251428920, 6689460443400, -813583026900, 28927396512],
      [573345518773545, -232548244541109, 12610536916950, 5631802508430, -894941329590, 37967207922],
      [-44107047831672, 6801554104884, 2744486744076, -618323100444, 32543321076],
      [819006913746, 703297327698, -260346568608, 18079622820],
      [110027418876, -60437596284, 6198727824],
      [-5811307335, 1162261467]]
C9_TAY11 = [[1093455588153600, 2139614883010080, 1813378936996872, 881644197473100, 272414716840350, 55431219584979, 7365638336868, 605667364470, 27119434230, 473513931],
            [1448828654303520, 2622285023753664, 2032611410190888, 881370764701308, 233854497289854, 38552987701368, 3789488943072, 196809608412, 3874204890],
            [777838062902904, 1420290227962476, 1009623993061824, 381105793309626, 82280363453820, 10017919004562, 618323100444, 13947137604],
            [299854160394264, 464794559381124, 294502592039544, 90904343538960, 14445618633180, 1095625142892, 28927396512],
            [48939731011458, 103949695384731, 54076151854620, 12194705592090, 1193255106120, 37967207922],
            [16271660538000, 15989618422008, 5966275530600, 813583026900, 32543321076],
            [1117320690276, 1538575901982, 336280984452, 18079622820],
            [195259926456, 75934415844, 6198727824],
            [6973568802, 1162261467]]
# exception (a,t) = (10,9): P_9(10, 8+w) all-positive
EXC109_TAY8 = [495772763668842240, 406133673459678000, 147402854398508148,
               30771630133301484, 4023398583211455, 335847073504320,
               17340166246662, 497447907876, 5811307335]

def P9_direct(a, s):
    u = Fr(a - 9 + s, 9)
    return Fr(9) ** 8 * Q9(a, u)

# ---------------- G9-POS objects ----------------
# s := 8v - a + 8 (>= 0 iff v >= band8+1); u := a - 8 + s = 8v.
# 8^8 G9 = 9^(a-9) R9(a,s) - 9*8^(a-9) R8(a,s)
# R9 = sum P_i s^i, R8 = sum S_i s^i (deg 8 in s; deg_a 9 / 8)
P = [[10672467597066240, -13665426865127424, 7368493124026368, -2146542370291712, 352950991884288, -28457207611392, -107139408768, 229582519392, -18208762983, 484275611],
     [-13666779779825664, 14752574060101632, -6461643177197568, 1426223169552384, -147713688170496, 591355779840, 1439941980960, -133272648216, 3971059992],
     [7371972349526016, -6479196990603264, 2160408650932224, -306251146543104, 4563002989440, 3818428913376, -423063173988, 14334557364],
     [-2152196842586112, 1450992259842048, -316791146520576, 10186417543680, 5528535495840, -759344158440, 29831362344],
     [357936784773120, -162388607238144, 10646392982400, 4694364007200, -840702461130, 39322972962],
     [-30977789423616, 5208359885568, 2323358015328, -585779779368, 33897432744],
     [647116573824, 631760054688, -249498794916, 18972443700],
     [97802150112, -58887914328, 6543101592],
     [-5811307335, 1162261467]]
S = [[-685927752007680, 704354772320256, -292690344280064, 60795664728064, -5694690426880, -71403831296, 67175972864, -5771362304, 167772160],
     [18596134649856, 117220126490624, -108540802891776, 37108383219712, -5788642836480, 288433897472, 30534533120, -4563402752, 167772160],
     [411298416295936, -401222557237248, 147255839424512, -23349052833792, 697596641280, 261187698688, -32883343360, 1207959552],
     [-231752408760320, 160407767482368, -36029339795456, 1249567047680, 645922816000, -92073361408, 3758096384],
     [55333271633920, -24809073278976, 1439820677120, 784502620160, -138579804160, 6576668672],
     [-6046777081856, 882213126144, 510631346176, -122138132480, 7046430720],
     [125896228864, 169114337280, -62948114432, 4697620480],
     [30870077440, -17448304640, 1879048192],
     [-2013265920, 402653184]]
def E19_of(i):
    n = max(len(P[i]), len(S[i]))
    PP = P[i] + [0] * (n - len(P[i])); SS = S[i] + [0] * (n - len(S[i]))
    return [3486784401 * PP[k] - 9663676416 * SS[k] for k in range(n)]
E19 = [E19_of(i) for i in range(9)]
S_TAY = [[255956578845327360, 149765932128927744, 38160914750373888, 5524438325919744, 496274243584000, 28275917193216, 995425779712, 19730006016, 167772160],
         [384194424952848384, 215857194627760128, 52656998323322880, 7275939545219072, 621940289044480, 33616172154880, 1119442960384, 20937965568, 167772160],
         [156169412687167488, 78510114666971136, 16772941769342976, 1971406229209088, 137435933573120, 5670027919360, 127775277056, 1207959552],
         [31377688350425088, 13703161877364736, 2465336125292544, 233490528337920, 12249045401600, 336349626368, 3758096384],
         [3709263679586304, 1362835133169664, 197086318428160, 13994211409920, 486203719680, 6576668672],
         [275605635465216, 81336480038912, 8811326734336, 413390602240, 7046430720],
         [12835778199552, 2864608968704, 204816252928, 4697620480],
         [377688686592, 53955526656, 1879048192],
         [5637144576, 402653184]]
E19_TAY = [[33855151207122271998494545050, 22643365363263787446391529403, 6687102003613982490516164352, 1143839307518652650665680324, 124785622563263472439372212, 8993775644814416831947026, 427593508430201964185328, 12903941824747286768676, 223633227907058019138, 1688564646219544011],
           [17165913098381008193988419760, 10280057499550583634743508888, 2668860025425954972587983896, 392075246142252056008639224, 35613357721387440886372824, 2045128362854501146089672, 72356358114507802522824, 1437596250464188365480, 12224934169687406232],
           [3800983158500799347703150552, 2005067082170852051803511076, 447585750184679268726752496, 54773064294594472485406188, 3963589544149610881385880, 169265729641667013484668, 3937631957467798429728, 38308180777890553332],
           [480045245258157039580608720, 218088545530401166351840200, 40576771550509155160312680, 3954942429023414578090320, 212621499224673164791200, 5959726974004813706088, 67698501486522316200],
           [37799013792419974978150428, 14318777066337431061606162, 2120657298460219822494240, 153319969848424324323420, 5395655582266920847380, 73555930783393926210],
           [1891761412577960014917840, 570720800183455501874280, 62535557739503878341480, 2945310208570873991736, 50098613359883926824],
           [59759746618543626108888, 13105618600638249802116, 921484283079399799536, 20756536498116124020],
           [1025886825562990803120, 140208401930725580472, 4655870867586026520],
           [2260231049592148122, 161445074970867723]]

def pair98_gap(m):
    return 8 * (9 * 8 - m) - 9 * (8 * 8 - m) - m

def G9fun(a, v):
    return (Fr(9) ** (a - 9) * Q9(a, v)
            - 9 * Fr(8) ** (a - 9) * (8 * v - a + 9) * Q8(a, v))

def R9_direct(a, s):
    u = Fr(a - 8 + s, 8)
    return Fr(8) ** 8 * Q9(a, u)

def R8_direct(a, s):
    u = Fr(a - 8 + s, 8)
    return Fr(8) ** 8 * (s + 1) * Q8(a, u)

# ---------------- small-case polynomials ----------------
D9_10 = [0, 61326720, 128459520, -918086400, -4372704000, -7402752000,
         -5274823680, -548674560, 2066238720, 244944000]
D9_10_SHIFT3 = [11156021291520, 36629708855040, 50009195335680,
                37993231906560, 17869256294400, 5418002338560,
                1059428160000, 128402910720, 8679726720, 244944000]
D9_11 = [0, -366508800, 463034880, 8910881280, 15164755200, -15113952000,
         -60557414400, -38691717120, 6287258880, 53680838400, 7544275200]
D9_11_SHIFT2 = [27822646817280, 139169153168640, 304212274490880,
                383904145175040, 310274828640000, 167882390242560,
                61524219617280, 15034449346560, 2330511886080,
                204566342400, 7544275200]
D9_12 = [0, 2828286720, -8017833600, -53799500160, 40925243520,
         412987559040, 493677555840, -25376198400, 324180662400,
         111943762560, 1032128697600, 169746192000]
D9_12_SHIFT1 = [2501224427520, 20627899084800, 79967139840000,
                192646119778560, 318183689738880, 373620356403840,
                313966145969280, 186469731624960, 75785587597440,
                19769271298560, 2899336809600, 169746192000]
D9_13 = [0, -26022850560, 97363607040, 344548028160, -990481685760,
         -2730076151040, 1835882496000, 9719205914880, 1600703596800,
         18324480545280, -2313625628160, 15950106627840, 3130946058240]
D9_13_SHIFT1 = [44943030558720, 430252000335360, 1883815069167360,
                5017808134967040, 9101495486603520, 11876537375055360,
                11430028428376320, 8147815524253440, 4243993767659520,
                1561252221607680, 379779987121920, 53521459326720,
                3130946058240]
D9_14 = [0, 274467916800, -1186092875520, -2306671032960,
         12578773979520, 13350259036800, -48661478974080,
         -77493451472640, 153899202441600, -200671720099200,
         456493414608000, -127259648208000, 205066796014080,
         50312771308800]
D9_14_SHIFT1 = [434396622643200, 4978719359631360, 25930307912463360,
                81543456998680320, 173475073193224320, 264835559635194240,
                299749732219244160, 255462662097861120, 164152816125984000,
                78453308383430400, 26980498415566080, 6257938066047360,
                859132823028480, 50312771308800]
D9_15 = [0, -3241882828800, 15288294067200, 14666142839040,
         -150401732342400, -11610619574400, 622109574979200,
         386573171846400, -3323820399419520, 5823179520681600,
         -9757140666134400, 9225577729589760, -3054389611553280,
         2184842615155200, 730787593536000]
D9_15_SHIFT1 = [2702419730841600, 37559648582184960, 236723067709793280,
                898551745787646720, 2300905545578640000, 4218695859495680640,
                5734114671433357440, 5895190619821198080, 4626758522067454080,
                2768892065540092800, 1246517869060759680, 408997310420160000,
                91850235397240320, 12415868924659200, 730787593536000]
D9_16 = [0, 42219201024000, -210872119772160, -59900363550720,
         1846243912423680, -1188731588647680, -6975079873977600,
         -348788703352320, 57072542657961600, -147092009055868800,
         242489306011075200, -275410232026997760, 164605038404526720,
         -51536202024827520, 17875171175621760, 9828924225120000]
D9_16_SHIFT1 = [10937629830758400, 187698953351669760, 1456810088304130560,
                6792568122581176320, 21318568798251795840, 47822333944583721600,
                79447950497081738880, 99902041984131045120, 96283243380525949440,
                71474820731134571520, 40746861304144934400, 17603070346105896960,
                5593435511492949120, 1230753238071477120, 165309034552421760,
                9828924225120000]
D9_17 = [0, -599437930291200, 3115126934599680, -649545521264640,
         -23803101887685120, 29496529898035200, 74590929603590400,
         -21512596796570880, -1001497516503644160, 3364606613508940800,
         -6220555439563745280, 7702876552942771200, -6017383627271976960,
         2603280906684057600, -658745114746118400, 68886916695717120,
         124481485343255040]
D9_17_SHIFT1 = [26588681389670400, 585101066755645440, 5771226218804766720,
                33972952581547499520, 133881867446361914880, 375480359840034408960,
                777504090354643491840, 1216579425606497272320, 1459299675585057546240,
                1352378203576162963200, 970213392159657085440, 536532731248440326400,
                225779313138999459840, 70323607345511520000, 15312336876880243200,
                2060590682187797760, 124481485343255040]
D9_18 = [0, 9199560506572800, -49175929482301440, 28691000940026880,
         324119881881169920, -574810824959804160, -755465468032154880,
         245325489904535040, 18984997569569391360, -75497551765663547520,
         157605017883654781440, -214251307106241000960, 194153221835759047680,
         -110272896598492293120, 35639456496647028480, -5842815442968591360,
         -1218844891631727360, 1502628176851401600]
D9_18_SHIFT1 = [29789868242534400, 935973359311011840, 12743014904664145920,
                100731670026028554240, 523419166194362081280, 1909572771098127582720,
                5090996674205551549440, 10180569918498819840000, 15534021758239827722880,
                18277524505392793280640, 16668628922834486357760, 11784232335433420961280,
                6425280536286259065600, 2668885794435432499200, 823522998115263962880,
                179013098342714388480, 24325834114842099840, 1502628176851401600]

# K8419 BRACKET-DECOMP k=9 instance:
# B9 = sum_{j=1}^{8} (8-j) C(9,j) d_j
#    = 36 d_7 + 168 d_6 + 378 d_5 + 504 d_4 + 420 d_3 + 216 d_2 + 63 d_1
B9_COEFF = [36, 168, 378, 504, 420, 216, 63]  # d_7..d_1

def B9_of(a, v):
    c = B9_COEFF
    return (c[0] * diff(7, 0, a, v) + c[1] * diff(6, 0, a, v)
            + c[2] * diff(5, 0, a, v) + c[3] * diff(4, 0, a, v)
            + c[4] * diff(3, 0, a, v) + c[5] * diff(2, 0, a, v)
            + c[6] * diff(1, 0, a, v))

def B9_raw(a, v):
    return (36 * NumL_a(a, 7, v) - 84 * NumL_a(a, 6, v)
            + 126 * NumL_a(a, 5, v) - 126 * NumL_a(a, 4, v)
            + 84 * NumL_a(a, 3, v) - 36 * NumL_a(a, 2, v)
            + 9 * NumL_a(a, 1, v))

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
    global TAMPER, Q9C, P, S_TAY, E19_TAY, D9_10, E19, B9_COEFF, C9_TAY11
    if TAMPER == "band":
        def band9t(a): return (a - 10) // 9 + 1
        globals()["band9"] = band9t
    elif TAMPER == "q9lead":
        Q9C[8][1] += 1
    elif TAMPER == "p0lead":
        P[0][9] += 1
    elif TAMPER == "tay-e19":
        E19_TAY[0][0] += 1
    elif TAMPER == "tay-s":
        S_TAY[0][0] += 1
    elif TAMPER == "engine-t9":
        pass
    elif TAMPER == "d910":
        D9_10[1] += 1
    elif TAMPER == "e19id":
        E19[8][0] += 1
    elif TAMPER == "b9coeff":
        B9_COEFF[1] += 1  # 168 -> 169
    elif TAMPER == "c9tt":
        C9_TAY11[0][0] += 1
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
    for t in (2, 3, 4, 5, 6, 7, 8, 9):
        Wf = {2: W2, 3: W3, 4: W4, 5: W5, 6: W6, 7: W7, 8: W8, 9: W9}[t]
        Qf = {2: Q2, 3: Q3, 4: Q4, 5: Q5, 6: Q6, 7: Q7, 8: Q8, 9: Q9}[t]
        alo = 9 if t == 9 else (8 if t == 8 else (7 if t == 7 else 6))
        for a in range(alo, 41):
            for v in range(0, a + 1):
                g.check(NumL_a(a, t, v) == Wf(a, v) * Qf(a, v),
                        "TFACTOR t=%d %d %d" % (t, a, v))
    # Q9 closed form == K8406 Q_poly(a,9), bivariate complete grid
    # (deg_a <= 9, deg_v <= 8 -> 90 pts <= 10*9)
    for a in range(6, 16):
        Qp = Q_poly(a, 9)
        for v in range(0, 9):
            g.check(Q9(a, v) == peval(Qp, Fr(v)), "Qpoly t=9 %d %d" % (a, v))
    for a in range(16, 31):
        Qp = Q_poly(a, 9)
        for v in range(0, 9):
            g.check(Q9(a, v) == peval(Qp, Fr(v)), "Qpoly9s %d %d" % (a, v))
    # Q8 re-tie (K8424)
    for a in range(6, 15):
        Qp = Q_poly(a, 8)
        for v in range(0, 8):
            g.check(Q8(a, v) == peval(Qp, Fr(v)), "Qpoly t=8 %d %d" % (a, v))
    # K8423 Qstar cross-tie: for t=9 lo=0 always -> Qstar == Q_pub
    for a in range(2, 13):
        g.check(Qstar_poly(a, 9) == Q_poly(a, 9), "Qstar9 %d" % a)
    gates.append(g)

    # ============ G2-BAND ============
    g = Gate("G2-BAND")
    for a in range(10, 61):
        for v in range(0, band9(a) + 1):
            for t in (1, 2, 3, 4, 5, 6, 7, 8, 9):
                g.check(NumL_a(a, t, v) == 0, "band NumL t=%d %d %d" % (t, a, v))
            g.check(d9(a, v) == 0, "band d9 %d %d" % (a, v))
            s9 = NumL9sum(a, 9, v)
            for i in range(6):
                g.check(s9[i] == 0, "band summand %d %d %d" % (i, a, v))
    gates.append(g)

    # ============ G3-TTPOS ============
    g = Gate("G3-TTPOS")
    # (1) s-substitution complete grid: P_9(a,s) == sum C9_i(a) s^i
    #     (deg_a <= 9, deg_s 8 -> 10x9 complete)
    for a in range(6, 16):
        for s in range(0, 9):
            p9 = sum(Fr(poly_eval_int(C9[i], a)) * s ** i for i in range(9))
            g.check(p9 == P9_direct(a, s), "P9id %d %d" % (a, s))
    for a in range(16, 41):
        for s in (0, 1, 2, 9, 20):
            p9 = sum(Fr(poly_eval_int(C9[i], a)) * s ** i for i in range(9))
            g.check(p9 == P9_direct(a, s), "P9sup %d %d" % (a, s))
    # (2) Taylor certificates at a = 11 (all coefs >= 0, const > 0)
    for i in range(9):
        for a in range(11, 41):
            x = a - 11
            g.check(poly_eval_int(C9[i], a)
                    == sum(C9_TAY11[i][k] * x ** k
                           for k in range(len(C9_TAY11[i]))),
                    "C9tay %d %d" % (i, a))
        for k in range(len(C9_TAY11[i])):
            g.check(C9_TAY11[i][k] >= 0, "C9taypos %d %d" % (i, k))
        g.check(C9_TAY11[i][0] > 0, "C9tayconst %d" % i)
    # (3) exception (10,9): P_9(10, 8+w) all-positive certificate
    for w in range(0, 21):
        lhs = P9_direct(10, 8 + w)
        rhs = sum(Fr(EXC109_TAY8[k]) * w ** k for k in range(len(EXC109_TAY8)))
        g.check(lhs == rhs, "EXC109 %d" % w)
    for k in range(len(EXC109_TAY8)):
        g.check(EXC109_TAY8[k] > 0, "EXC109pos %d" % k)
    # (4) full engine sign census: NumL(9) = 0 iff v <= band9, > 0 beyond
    for a in range(10, 46):
        for v in range(0, 71):
            n = NumL_a(a, 9, v)
            if v <= band9(a):
                g.check(n == 0, "TTP zero %d %d" % (a, v))
            else:
                g.check(n > 0, "TTP pos %d %d" % (a, v))
    # (5) W9 > 0 beyond threshold
    for a in range(10, 46):
        for v in range(band9(a) + 1, band9(a) + 21):
            g.check(W9(a, v) > 0, "W9pos %d %d" % (a, v))
    gates.append(g)

    # ============ G4-OUT ============
    g = Gate("G4-OUT")
    # (1) PAIR-98 factor identity: 8(9v-m) - 9(8v-m) = m
    for m in range(0, 201):
        g.check(pair98_gap(m) == 0, "pair98 %d" % m)
    # (2) signs on v >= band8+1, a >= 19
    for a in range(19, 41):
        for v in range(band8(a) + 1, band8(a) + 41):
            g.check(8 * v - a + 9 >= 1, "denom %d %d" % (a, v))
            g.check(W8(a, v) > 0, "W8pos %d %d" % (a, v))
            g.check(W9(a, v) > 0, "W9pos %d %d" % (a, v))
            g.check(NumL_a(a, 9, v) > 0, "TT9 %d %d" % (a, v))
            g.check(NumL_a(a, 8, v) > 0, "TT8 %d %d" % (a, v))
            g.check(Q9(a, v) > 0, "Q9pos %d %d" % (a, v))
            g.check(Q8(a, v) > 0, "Q8pos %d %d" % (a, v))
    # (3) product inequality: W9 * 8^(a-9) * (8v-a+9) >= 9^(a-9) * W8
    for a in range(19, 41):
        for v in range(band8(a) + 1, band8(a) + 21):
            lhs = Fr(W9(a, v)) * Fr(8) ** (a - 9) * (8 * v - a + 9)
            rhs = Fr(9) ** (a - 9) * W8(a, v)
            g.check(lhs >= rhs, "prodineq %d %d" % (a, v))
    # (4) s-decomposition per-a complete: R9 == sum P_i s^i,
    #     R8 == sum S_i s^i (deg_a 9/8, deg_s 8 -> 10x9 complete)
    for a in range(19, 29):
        for s in range(0, 9):
            r9 = sum(Fr(poly_eval_int(P[i], a)) * s ** i for i in range(9))
            r8 = sum(Fr(poly_eval_int(S[i], a)) * s ** i for i in range(9))
            g.check(r9 == R9_direct(a, s), "R9id %d %d" % (a, s))
            g.check(r8 == R8_direct(a, s), "R8id %d %d" % (a, s))
    # (5) P/S support beyond completeness
    for a in range(29, 41):
        for s in (0, 1, 2, 9, 20):
            r9 = sum(Fr(poly_eval_int(P[i], a)) * s ** i for i in range(9))
            r8 = sum(Fr(poly_eval_int(S[i], a)) * s ** i for i in range(9))
            g.check(r9 == R9_direct(a, s), "R9sup %d %d" % (a, s))
            g.check(r8 == R8_direct(a, s), "R8sup %d %d" % (a, s))
    # (6) E19_i == 3486784401 P_i - 9663676416 S_i (identity)
    for i in range(9):
        n = len(E19[i])
        PP = (P[i] + [0] * n)[:n]; SS = (S[i] + [0] * n)[:n]
        g.check(E19[i] == [3486784401 * PP[k] - 9663676416 * SS[k]
                           for k in range(n)], "E19id %d" % i)
    # (7) Taylor certificates at a = 19
    for i in range(9):
        for a in range(19, 37):
            x = a - 19
            g.check(poly_eval_int(S[i], a)
                    == sum(S_TAY[i][k] * x ** k for k in range(len(S_TAY[i]))),
                    "Stay %d %d" % (i, a))
            g.check(poly_eval_int(E19[i], a)
                    == sum(E19_TAY[i][k] * x ** k
                           for k in range(len(E19_TAY[i]))),
                    "E19tay %d %d" % (i, a))
        for k in range(len(S_TAY[i])):
            g.check(S_TAY[i][k] > 0, "Staypos %d %d" % (i, k))
        for k in range(len(E19_TAY[i])):
            g.check(E19_TAY[i][k] > 0, "E19taypos %d %d" % (i, k))
    # (8) support: S_i, E19_i > 0 direct on [19,41)
    for i in range(9):
        for a in range(19, 41):
            g.check(poly_eval_int(S[i], a) > 0, "Spre %d %d" % (i, a))
            g.check(poly_eval_int(E19[i], a) > 0, "E19pre %d %d" % (i, a))
    # (9) exponential bound: 9*8^(a-9) <= 9^(a-9)*9663676416/3486784401
    #     <=> 3486784401*9*8^(a-9) <= 9663676416*9^(a-9)
    #     (equality at a = 19)
    for a in range(19, 301):
        g.check(3486784401 * 9 * 8 ** (a - 9) <= 9663676416 * 9 ** (a - 9),
                "expo %d" % a)
    # (10) c_i > 0 directly (support) and 8^8 G9 > 0 on s-grid
    for a in range(19, 61):
        ci = []
        for i in range(9):
            ci.append(Fr(9) ** (a - 9) * poly_eval_int(P[i], a)
                      - 9 * Fr(8) ** (a - 9) * poly_eval_int(S[i], a))
            g.check(ci[i] > 0, "cipos %d %d" % (a, i))
        for s in range(0, 9):
            g.check(sum(ci[i] * s ** i for i in range(9)) > 0,
                    "G9pos %d %d" % (a, s))
    # (11) main chain: NumL(9)-9NumL(8) >= W8*G9/(8^(a-9)(8v-a+9)) > 0
    for a in range(19, 41):
        for v in range(band8(a) + 1, band8(a) + 41):
            lhs = Fr(NumL_a(a, 9, v) - 9 * NumL_a(a, 8, v))
            rhs = (Fr(W8(a, v)) * G9fun(a, v)
                   / (Fr(8) ** (a - 9) * (8 * v - a + 9)))
            g.check(lhs >= rhs, "chain %d %d" % (a, v))
            g.check(rhs > 0, "chainpos %d %d" % (a, v))
    # (12) B9 decomposition: B9_raw == 36 d7 + 168 d6 + 378 d5 + 504 d4
    #     + 420 d3 + 216 d2 + 63 d1  (K8419 instance)
    for a in range(9, 41):
        for v in range(0, a + 1):
            g.check(B9_raw(a, v) == B9_of(a, v), "B9id %d %d" % (a, v))
    # (13) d_j >= 0 everywhere (T_j-EXACT re-tie, support).
    #     NOTE: a starts at 9 because d_7 has the known a=8 exception
    #     (K8420: d_7(8,1), d_7(8,2) < 0); d_6 the a=7 (K8418) and
    #     d_5 the a=6 (K8414).  The B9 >= 0 use needs a >= 19.
    for a in range(9, 51):
        for v in range(0, 81):
            for j in (1, 2, 3, 4, 5, 6, 7):
                g.check(diff(j, 0, a, v) >= 0, "dj %d %d %d" % (j, a, v))
    # (14) sub-range structure and d9 = M98 + B9 split
    for a in range(19, 61):
        for v in range(band8(a) + 1, band8(a) + 41):
            m98 = NumL_a(a, 9, v) - 9 * NumL_a(a, 8, v)
            g.check(d9(a, v) == m98 + B9_raw(a, v), "split %d %d" % (a, v))
            if v <= band7(a):
                g.check(B9_raw(a, v) == 0, "B9zero %d %d" % (a, v))
                g.check(m98 > 0, "M98sub %d %d" % (a, v))
            else:
                g.check(diff(7, 0, a, v) > 0, "d7pos %d %d" % (a, v))
                g.check(B9_raw(a, v) > 0, "B9pos %d %d" % (a, v))
    gates.append(g)

    # ============ G5-CENSUS ============
    g = Gate("G5-CENSUS")
    for a in range(10, 31):
        for v in range(0, 51):
            d = d9(a, v)
            if a == 10:
                if v == 0:
                    g.check(d == 0, "census a10 zero %d" % v)
                elif v in (1, 2):
                    g.check(d < 0, "census a10 neg %d" % v)
                else:
                    g.check(d > 0, "census a10 pos %d" % v)
            elif a == 11:
                if v == 0:
                    g.check(d == 0, "census a11 zero %d" % v)
                elif v == 1:
                    g.check(d < 0, "census a11 neg %d" % v)
                else:
                    g.check(d > 0, "census a11 pos %d" % v)
            else:
                if v <= band9(a):
                    g.check(d == 0, "census zero %d %d" % (a, v))
                else:
                    g.check(d > 0, "census pos %d %d" % (a, v))
    for a in range(10, 31):
        for v in (50, 100):
            d = d9(a, v)
            if a in (10, 11):
                g.check(d > 0, "census exc far %d %d" % (a, v))
            else:
                g.check(d > 0 if v > band9(a) else d == 0,
                        "census far %d %d" % (a, v))
    g.check(d9(10, 1) == -16016071680, "a10 v1")
    g.check(d9(10, 2) == -67010146560, "a10 v2")
    g.check(d9(11, 1) == -22678548480, "a11 v1")
    gates.append(g)

    # ============ G5X-EXT ============
    g = Gate("G5X-EXT")
    for a in range(10, 61):
        for v in range(0, 151):
            d = d9(a, v)
            if a == 10:
                if v == 0:
                    g.check(d == 0, "ext a10 zero %d" % v)
                elif v in (1, 2):
                    g.check(d < 0, "ext a10 neg %d" % v)
                else:
                    g.check(d > 0, "ext a10 pos %d" % v)
            elif a == 11:
                if v == 0:
                    g.check(d == 0, "ext a11 zero %d" % v)
                elif v == 1:
                    g.check(d < 0, "ext a11 neg %d" % v)
                else:
                    g.check(d > 0, "ext a11 pos %d" % v)
            else:
                if v <= band9(a):
                    g.check(d == 0, "ext zero %d %d" % (a, v))
                else:
                    g.check(d > 0, "ext pos %d %d" % (a, v))
    gates.append(g)

    # ============ G6-SMALL ============
    g = Gate("G6-SMALL")
    for (a, D9X, SHIFT, c) in ((10, D9_10, D9_10_SHIFT3, 3),
                               (11, D9_11, D9_11_SHIFT2, 2),
                               (12, D9_12, D9_12_SHIFT1, 1),
                               (13, D9_13, D9_13_SHIFT1, 1),
                               (14, D9_14, D9_14_SHIFT1, 1),
                               (15, D9_15, D9_15_SHIFT1, 1),
                               (16, D9_16, D9_16_SHIFT1, 1),
                               (17, D9_17, D9_17_SHIFT1, 1),
                               (18, D9_18, D9_18_SHIFT1, 1)):
        for v in range(0, 36):
            g.check(sum(D9X[i] * v ** i for i in range(len(D9X))) == d9(a, v),
                    "small id a=%d v=%d" % (a, v))
        g.check(taylor_shift([Fr(x) for x in D9X], c)
                == [Fr(x) for x in SHIFT], "small taylor %d" % a)
        for k, cc in enumerate(SHIFT):
            g.check(cc > 0, "small shift pos a=%d k=%d" % (a, k))
    # a=12..18: zero set {0}, positivity for v >= 1
    for a in (12, 13, 14, 15, 16, 17, 18):
        g.check(d9(a, 0) == 0, "small a%d zero0" % a)
        for v in range(1, 21):
            g.check(d9(a, v) > 0, "small a%d pos %d" % (a, v))
    # a=11 exception values (second exception row)
    g.check(d9(11, 0) == 0, "a11 zero0")
    g.check(d9(11, 1) == -22678548480, "a11 v1 small")
    for v in range(2, 21):
        g.check(d9(11, v) > 0, "a11 pos %d" % v)
    # a=10 exception values
    g.check(d9(10, 0) == 0, "a10 zero0")
    g.check(d9(10, 1) == -16016071680, "a10 v1 small")
    g.check(d9(10, 2) == -67010146560, "a10 v2 small")
    for v in range(3, 21):
        g.check(d9(10, v) > 0, "a10 pos %d" % v)
    gates.append(g)

    # ============ G7-DKX ============
    g = Gate("G7-DKX")
    for k in (1, 2, 3, 4, 5, 6, 7, 8, 9):
        for a in range(10, 41):
            b = (a - 1 - k) // k
            for v in range(0, b + 1):
                g.check(diff(k, 0, a, v) == 0, "dkx %d %d %d" % (k, a, v))
    for k in (2, 3, 4, 5, 6, 7, 8, 9):
        for a in range(10, 31):
            b = (a - 1 - k) // k
            for v in range(0, 51):
                d = diff(k, 0, a, v)
                if k == 9 and a in (10, 11):
                    continue  # exceptions handled in G5/G6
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
        "theorem": "T9-EXACT",
        "kit": "caps-m4row-t9exact-20270101",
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
