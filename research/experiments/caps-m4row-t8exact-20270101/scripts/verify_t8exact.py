#!/usr/bin/env python3
"""verify_t8exact.py - Theorem T8-EXACT verification kit (K8424 candidate).

Theorem T8-EXACT (universal, hand proof):
    (1) For all integers a >= 9, v >= 0:
        d_8(0)|(a,v) = 0  <=>  0 <= v <= (a-9)//8.
        For a >= 10 the value is strictly positive outside that band.
    (2) a = 9 exception (fully characterized):
        d_8(0)|(9,0) = 0;  d_8(0)|(9,v) < 0 for v in {1, 2}
        (-518999040, -446100480);  d_8(0)|(9,v) > 0 for all v >= 3.

d_k(0)|(a,v) = sum_{j=0}^{k} (-1)^(k-j) C(k,j) NumL_a(a,j,v), NumL(0)=0,
so d_8 = NumL(8) - 8NumL(7) + 28NumL(6) - 56NumL(5) + 70NumL(4)
         - 56NumL(3) + 28NumL(2) - 8NumL(1).

Proof (band8 := (a-9)//8, band7 := (a-8)//7, band6 := (a-7)//6):
(i)    v <= band8 (a >= 9): DK-ZEROS k=8 (K8406): all six summands
       of NumL(8) vanish; NumL(t) = 0 for t <= 7 (BOARD-ZEROS;
       band8 <= band_t)  ->  d_8 = 0.
(ii)   band8 < v <= band7 (nonempty iff a >= 15): NumL(1..7) = 0, so
       d_8 = NumL(8) > 0 by TT-POSITIVITY-T18 t=8 (K8407, a >= 10).
(iii)  v >= band7+1, a >= 16: BRACKET DECOMPOSITION (K8419):
       d_8 = [NumL(8) - 8NumL(7)] + B8,
       B8 = 28NumL(6)-56NumL(5)+70NumL(4)-56NumL(3)+28NumL(2)-8NumL(1)
          = 28 d_6 + 112 d_5 + 210 d_4 + 224 d_3 + 140 d_2 + 48 d_1
          >= 0 by T6/T5/T4/T3/T2/T1-EXACT
           (K8418/K8414/K8413/K8411/K8409/K8404), with B8 = 0 for
       v <= band6 and B8 >= 28 d_6 > 0 for v >= band6+1.  Main
       comparison PAIR-87 (7(8v-m) - 8(7v-m) = m >= 0) gives
       NumL(8) - 8NumL(7) >= W_7 G8_a(v)/(7^(a-8)(7v-a+8)),
       G8_a(v) := 8^(a-8) Q_8(v) - 8*7^(a-8)(7v-a+8) Q_7(v),
       using Q_8 > 0 (TT-POSITIVITY t=8 + W_8 > 0 + T-FACTOR),
       W_7 > 0, 7v-a+8 = s+1 >= 1 (s := 7v-a+7 >= 0).
       Lemma G8-POS (new, universal for a >= 16): with
       s = 7v-a+7, u = a-7+s = 7v,
       7^7 G8 = 8^(a-8) R8(a,s) - 8*7^(a-8) R7(a,s),
       R8 = 7^7 Q_8(a,u/7), R7 = 7^7 (s+1) Q_7(a,u/7), both
       degree 7 in s with coefficients P_i/S_i (integer polys
       in a, deg <= 8 / <= 7).  For a >= 16,
       8(7/8)^(a-8) <= 46118408/16777216 (equality exactly at
       a=16 = a0(8), the K8422 THRESH-FLIP base) and S_i(a) > 0
       give c_i = 8^(a-8)P_i - 8*7^(a-8)S_i >= 8^(a-8) E16_i/8^8,
       E16_i = 16777216 P_i - 46118408 S_i; S_i and E16_i have
       all-positive Taylor certificates at a = 16  ->  positive
       for all real a >= 16  ->  all c_i > 0  ->  7^7 G8 > 0 for
       s >= 0  ->  NumL(8) - 8NumL(7) > 0 in the regime.
       NOTE: the out-regime threshold is a >= 16 = 2k = a0(8)
       per K8422 THRESH-FLIP (the k=8 certificate base; the
       K8414/K8418 "2k-2" pattern already broke at k=7, and
       a0(8)=16 > 2k-2=14, so a in {14,15} must be - and are -
       closed explicitly); a in {9..15} are closed explicitly.
(iv)   a = 10, 11, 12, 13, 14, 15: per-a complete polynomial
       identities, all-positive shift at v=1 (G6-SMALL data).
(v)    a = 9: d_8(0)|(9,v) = 4999680v + 8547840v^2 - 61931520v^3
       - 230146560v^4 - 273772800v^5 - 93058560v^6 + 108944640v^7
       + 17418240v^8;  p(w+3) all positive  ->  d_8(9,v) > 0 for
       v >= 3; d_8(9,1) = -518999040, d_8(9,2) = -446100480.
       (Exception-row law, 7th consecutive: a=k+1 negatives
       exactly at v in {1,2}.)

T-FACTOR t=8 note (K8423 tie-in): for t=8 the corrected lower
limit max(0,min(4-t,a-t)) = 0 always, so Q* == Q_pub; the identity
NumL(8) = W_8 Q_8 holds for all a >= 8 (machine-complete here,
including the t=a borderline a=8 which lies outside the K8423
UNIV scope t <= a-1), and fails for all a in {2..7} (recorded as
finite observation; out of K8423 scope).

Gates (exact integer/Fraction, stdlib only, deterministic, fail-closed):
  G1-REG    engine regression; T-FACTOR t in {2,..,8} per-a complete
            (t=8 new, a >= 8); Q8 closed form vs K8406 Q_poly(a,8)
            bivariate complete grid (deg_a 8, deg_v 7 -> 9x8);
            Q7 re-tie; K8423 Qstar(t=8) == Q_pub cross-tie.
  G2-BAND   regime (i) incl. six-summand vanishing mechanism.
  G3-MID    regime (ii).
  G4-OUT    regime (iii): PAIR-87, product inequality,
            s-decomposition (complete bivariate grids), P/S/E16
            identities, Taylor certificates at 16, exponential
            bound, main chain, B8 decomposition + d_j
            nonnegativity re-tie, sub-ranges.
  G5-CENSUS zero set exact match a in [9,30] x v in [0,50] + sparse,
            a=9 exception values.
  G5X-EXT   extended census a in [9,60] x v in [0,150].
  G6-SMALL  a=9,10,11,12,13,14,15 explicit polynomials (per-a
            complete identities, shifted all-positive forms,
            exception values).
  G7-DKX    DK-ZEROS cross-tie k in {1,..,8} + EXACT converse
            cross-tie k in {2,..,8}.

Usage:
  python3 verify_t8exact.py [output.json]
  python3 verify_t8exact.py --tamper NAME        (tamper test, exit 1)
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
    if TAMPER == "engine-t8" and t == 8:
        return r + 1
    return r

def NumL8sum(a, t, v):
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

def d8(a, v):
    return diff(8, 0, a, v)

def band8(a): return (a - 9) // 8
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
def Qstar_poly(a_, t_):
    # K8423 T-FACTOR-UNIV corrected form; for t=8 lo = 0 always.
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
# Q8 closed form: Q8(a,v) = sum_i Q8C[i](a) v^i, deg_a <= 8, deg_v = 7,
# lead 50331648(a-5) = 3*8^8*(a-5) (K8417 Q-LEAD t=8 instance).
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

def W2(a, v): return prodr(2 * v - m for m in range(0, a - 2))
def W3(a, v): return prodr(3 * v - m for m in range(0, a - 3))
def W4(a, v): return prodr(4 * v - m for m in range(0, a - 4))
def W5(a, v): return prodr(5 * v - m for m in range(0, a - 5))
def W6(a, v): return prodr(6 * v - m for m in range(0, a - 6))
def W7(a, v): return prodr(7 * v - m for m in range(0, a - 7))
def W8(a, v): return prodr(8 * v - m for m in range(0, a - 8))
def T1(a, v): return 3 * (a - 5) * prodr(v - i for i in range(0, a - 1))

# ---------------- G8-POS objects ----------------
# s := 7v - a + 7 (>= 0 iff v >= band7+1); u := a - 7 + s = 7v.
# 7^7 G8 = 8^(a-8) R8(a,s) - 8*7^(a-8) R7(a,s)
# R8 = sum P_i s^i, R7 = sum S_i s^i (deg 7 in s; deg_a 8 / 7)
P = [[-33670127312640, 39515076458592, -18778272189320, 4470650840152,
      -486375194326, -3686819192, 6756503180, -662700032, 21570706],
     [39523377772032, -37637846425984, 13521694566464, -2011805199040,
      3585090880, 36403067456, -4227858432, 155788416],
     [-18799745484800, 13608608000512, -3114378973440, 51067376640,
      80670526720, -11450449920, 486538752],
     [4504297512960, -2125844324352, 93835141120, 93807042560,
      -17028874240, 855629824],
     [-514147450880, 63783731200, 60215214080, -14973665280, 922664960],
     [8901623808, 20590624768, -7751073792, 620232704],
     [3596615680, -2172649472, 249561088],
     [-251658240, 50331648]]
S = [[2170793464560, -1928938650492, 638025115476, -81958175817,
      -2767104480, 1971561942, -207532836, 7411887],
     [240668912148, -642719310576, 382788551201, -88789465002,
      6081865055, 847425747, -161414428, 7411887],
     [-1288502201112, 1021620738817, -259127804950, 8848969535,
      6341281100, -1003075374, 46118408],
     [555409752345, -262955632814, 9771337695, 12740210210,
      -2334744405, 121060821],
     [-86472015000, 7465417295, 11760194040, -2795928485, 172944030],
     [933897762, 5182556099, -1833206718, 144120025],
     [1106841792, -622598508, 69177612],
     [-86472015, 17294403]]
def E16_of(i):
    n = max(len(P[i]), len(S[i]))
    PP = P[i] + [0] * (n - len(P[i])); SS = S[i] + [0] * (n - len(S[i]))
    return [16777216 * PP[k] - 46118408 * SS[k] for k in range(n)]
E16 = [E16_of(i) for i in range(8)]
S_TAY = [[192719142166320, 121021261288452, 32406321519012, 4788145708983,
          420599880960, 21894714198, 622598508, 7411887],
         [292969331325972, 175669983683376, 44706821532737, 6247879794198,
          516612641615, 25197945171, 668716916, 7411887],
         [122486018162424, 64885285295425, 14156102983610, 1624837985855,
          103189937900, 3424291794, 46118408],
         [24965145212217, 11250966108466, 1993785249855, 173232270050,
          7350121275, 121060821],
         [2925521211480, 1070033537615, 143197656840, 8272489435, 172944030],
         [204869497938, 57204120323, 5084554482, 144120025],
         [8854734336, 1591085076, 69177612],
         [190238433, 17294403]]
E16_TAY = [[99672921378435229476480, 73243957371436201969632,
            23336123256186304109280, 4207686822001851230280,
            469071583863876818944, 33049079125888745808,
            1433470115281136800, 34862652402028680, 361896393834496],
           [52797198946466661001056, 34408008402934748333696,
            9478456132700512151544, 1429921281188373424976,
            127415904875258198920, 6690439561158390632,
            190962087719668832, 2271871476813960],
           [12030153656773103433792, 6802599996674337677304,
            1570516944727429924400, 189441835421928358920,
            12570957886796349600, 433595952856978800, 6035858178219968],
           [1531908384379031572536, 727542896879211883120,
            134321089709557527560, 12049031134916377840,
            523733916691952680, 8771954037597016],
           [117696255682207083840, 44735672052438696840,
            6124702658221676480, 357973497438007080, 7503845992847120],
           [5559801549552357744, 1537601882049086952,
            134944348833631344, 3759191931351864],
           [140615506862788608, 24152768732563296, 996578943889312],
           [515180561076984, 46834596461544]]

def pair87_gap(m):
    return 7 * (8 * 7 - m) - 8 * (7 * 7 - m) - m

def G8fun(a, v):
    return (Fr(8) ** (a - 8) * Q8(a, v)
            - 8 * Fr(7) ** (a - 8) * Q7(a, v) * (7 * v - a + 8))

def R8_direct(a, s):
    u = Fr(a - 7 + s, 7)
    return Fr(7) ** 7 * Q8(a, u)

def R7_direct(a, s):
    u = Fr(a - 7 + s, 7)
    return Fr(7) ** 7 * (s + 1) * Q7(a, u)

# ---------------- small-case polynomials ----------------
D8_9 = [0, 4999680, 8547840, -61931520, -230146560, -273772800,
        -93058560, 108944640, 17418240]
D8_9_SHIFT3 = [197954426880, 587664967680, 711524056320, 468170599680,
               184814461440, 44978088960, 6584175360, 526982400, 17418240]
D8_10 = [0, -27256320, 38304000, 535046400, 650764800, -922118400,
         -1694246400, -759225600, 2462503680, 453600000]
D8_10_SHIFT1 = [737372160, 7949329920, 40249117440, 109461703680,
                173582438400, 168022471680, 100043677440, 35270403840,
                6544903680, 453600000]
D8_11 = [0, 192890880, -554480640, -2888202240, 3092019840, 17566053120,
         10406753280, 12366063360, -12183696000, 39626012160, 8622028800]
D8_11_SHIFT1 = [76245442560, 585005460480, 2074166438400, 4507029192960,
                6630480662400, 6823035717120, 4895036778240,
                2376076389120, 732441709440, 125846300160, 8622028800]
D8_12 = [0, -1637314560, 6107028480, 16345082880, -52903307520,
         -96758565120, 142690101120, 16732033920, 616319020800,
         -313623394560, 497745198720, 134651341440]
D8_12_SHIFT1 = [965667225600, 8904029137920, 37032709109760,
                92392964616960, 154776494718720, 183748782026880,
                157907793254400, 97821208517760, 42409713749760,
                12069652371840, 1978909954560, 134651341440]
D8_13 = [0, 16024780800, -68588674560, -93072268800, 594557228160,
         318901363200, -2397420426240, 2554083705600, -8217754715520,
         13700769868800, -6448785235200, 4970054073600, 1838216540160]
D8_13_SHIFT1 = [6766986240000, 76872661770240, 391693516300800,
                1188201429112320, 2402464993004160, 3432611478562560,
                3576680868176640, 2752170877128960, 1554869948042880,
                626973530400000, 169544101224960, 27028652555520,
                1838216540160]
D8_14 = [0, -176591923200, 822012710400, 432672468480, -6480478811520,
         1880581651200, 28683960681600, -68562938263680,
         160752488803200, -291380631091200, 243090391420800,
         -99156961411200, 36521430865920, 22765988044800]
D8_14_SHIFT1 = [29191925145600, 416396224419840, 2655443888616960,
                10049195018419200, 25255168362506880, 44695404823224960,
                57624543699045120, 55168212688364160, 39494430682358400,
                20998286648035200, 8073850833861120, 2114847276474240,
                332479275448320, 22765988044800]
D8_15 = [0, 2156145868800, -10605925693440, 522056747520, 73305991503360,
         -68434927102080, -334029407120640, 1333732495011840,
         -3403013529041280, 6214982848905600, -6628076366123520,
         3671163247530240, -1142684049386880, 102500037319680,
         262033035264000]
D8_15_SHIFT1 = [73551653683200, 1367034673213440, 11272795957463040,
                54776564168578560, 175820044839183360, 395758945971607680,
                646892869330794240, 784145388525649920, 713184479959754880,
                488335370218819200, 249947651069867520, 93333982401918720,
                24034822644792960, 3770962531015680, 262033035264000]

# K8419 BRACKET-DECOMP k=8 instance:
# B8 = sum_{j=1}^{7} (7-j) C(8,j) d_j
#    = 28 d_6 + 112 d_5 + 210 d_4 + 224 d_3 + 140 d_2 + 48 d_1
B8_COEFF = [28, 112, 210, 224, 140, 48]  # d_6, d_5, d_4, d_3, d_2, d_1

def B8_of(a, v):
    c = B8_COEFF
    return (c[0] * diff(6, 0, a, v) + c[1] * diff(5, 0, a, v)
            + c[2] * diff(4, 0, a, v) + c[3] * diff(3, 0, a, v)
            + c[4] * diff(2, 0, a, v) + c[5] * diff(1, 0, a, v))

def B8_raw(a, v):
    return (28 * NumL_a(a, 6, v) - 56 * NumL_a(a, 5, v)
            + 70 * NumL_a(a, 4, v) - 56 * NumL_a(a, 3, v)
            + 28 * NumL_a(a, 2, v) - 8 * NumL_a(a, 1, v))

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
    global TAMPER, Q8C, P, S_TAY, E16_TAY, D8_9, E16, B8_COEFF
    if TAMPER == "band":
        def band8t(a): return (a - 9) // 8 + 1
        globals()["band8"] = band8t
    elif TAMPER == "q8lead":
        Q8C[7][1] += 1
    elif TAMPER == "p0lead":
        P[0][8] += 1
    elif TAMPER == "tay-e16":
        E16_TAY[0][0] += 1
    elif TAMPER == "tay-s":
        S_TAY[0][0] += 1
    elif TAMPER == "engine-t8":
        pass
    elif TAMPER == "d89":
        D8_9[1] += 1
    elif TAMPER == "e16id":
        E16[7][0] += 1
    elif TAMPER == "b8coeff":
        B8_COEFF[1] += 1  # 112 -> 113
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
    for t in (2, 3, 4, 5, 6, 7, 8):
        Wf = {2: W2, 3: W3, 4: W4, 5: W5, 6: W6, 7: W7, 8: W8}[t]
        Qf = {2: Q2, 3: Q3, 4: Q4, 5: Q5, 6: Q6, 7: Q7, 8: Q8}[t]
        alo = 8 if t == 8 else (7 if t == 7 else 6)
        # t=7: T-FACTOR holds from a=7 (K8420); t=8: from a=8 (new)
        for a in range(alo, 41):
            for v in range(0, a + 1):
                g.check(NumL_a(a, t, v) == Wf(a, v) * Qf(a, v),
                        "TFACTOR t=%d %d %d" % (t, a, v))
    # Q8 closed form == K8406 Q_poly(a,8), bivariate complete grid
    # (deg_a <= 8, deg_v <= 7 -> 72 pts <= 9*8)
    for a in range(6, 15):
        Qp = Q_poly(a, 8)
        for v in range(0, 8):
            g.check(Q8(a, v) == peval(Qp, Fr(v)), "Qpoly t=8 %d %d" % (a, v))
    for a in range(15, 31):
        Qp = Q_poly(a, 8)
        for v in range(0, 9):
            g.check(Q8(a, v) == peval(Qp, Fr(v)), "Qpoly8s %d %d" % (a, v))
    # Q7 re-tie (K8420)
    for a in range(6, 13):
        Qp = Q_poly(a, 7)
        for v in range(0, 7):
            g.check(Q7(a, v) == peval(Qp, Fr(v)), "Qpoly t=7 %d %d" % (a, v))
    # K8423 Qstar cross-tie: for t=8 lo=0 always -> Qstar == Q_pub
    for a in range(2, 13):
        g.check(Qstar_poly(a, 8) == Q_poly(a, 8), "Qstar8 %d" % a)
    gates.append(g)

    # ============ G2-BAND ============
    g = Gate("G2-BAND")
    for a in range(9, 61):
        for v in range(0, band8(a) + 1):
            for t in (1, 2, 3, 4, 5, 6, 7, 8):
                g.check(NumL_a(a, t, v) == 0, "band NumL t=%d %d %d" % (t, a, v))
            g.check(d8(a, v) == 0, "band d8 %d %d" % (a, v))
            s8 = NumL8sum(a, 8, v)
            for i in range(6):
                g.check(s8[i] == 0, "band summand %d %d %d" % (i, a, v))
    gates.append(g)

    # ============ G3-MID ============
    g = Gate("G3-MID")
    for a in range(9, 61):
        for v in range(band8(a) + 1, band7(a) + 1):
            for t in (1, 2, 3, 4, 5, 6, 7):
                g.check(NumL_a(a, t, v) == 0, "mid NumL t=%d %d %d" % (t, a, v))
            g.check(NumL_a(a, 8, v) > 0, "mid NumL8 %d %d" % (a, v))
            g.check(d8(a, v) == NumL_a(a, 8, v), "mid d8 %d %d" % (a, v))
            g.check(d8(a, v) > 0, "mid sign %d %d" % (a, v))
    gates.append(g)

    # ============ G4-OUT ============
    g = Gate("G4-OUT")
    # (1) PAIR-87 factor identity: 7(8v-m) - 8(7v-m) = m
    for m in range(0, 201):
        g.check(pair87_gap(m) == 0, "pair87 %d" % m)
    # (2) signs on v >= band7+1, a >= 16
    for a in range(16, 41):
        for v in range(band7(a) + 1, band7(a) + 41):
            g.check(7 * v - a + 8 >= 1, "denom %d %d" % (a, v))
            g.check(W7(a, v) > 0, "W7pos %d %d" % (a, v))
            g.check(W8(a, v) > 0, "W8pos %d %d" % (a, v))
            g.check(NumL_a(a, 8, v) > 0, "TT8 %d %d" % (a, v))
            g.check(NumL_a(a, 7, v) > 0, "TT7 %d %d" % (a, v))
            g.check(Q8(a, v) > 0, "Q8pos %d %d" % (a, v))
            g.check(Q7(a, v) > 0, "Q7pos %d %d" % (a, v))
    # (3) product inequality: W8 * 7^(a-8) * (7v-a+8) >= 8^(a-8) * W7
    for a in range(16, 41):
        for v in range(band7(a) + 1, band7(a) + 21):
            lhs = Fr(W8(a, v)) * Fr(7) ** (a - 8) * (7 * v - a + 8)
            rhs = Fr(8) ** (a - 8) * W7(a, v)
            g.check(lhs >= rhs, "prodineq %d %d" % (a, v))
    # (4) s-decomposition per-a complete: R8 == sum P_i s^i,
    #     R7 == sum S_i s^i (deg_a 8/7, deg_s 7 -> 9x8 complete)
    for a in range(16, 25):
        for s in range(0, 8):
            r8 = sum(Fr(poly_eval_int(P[i], a)) * s ** i for i in range(8))
            r7 = sum(Fr(poly_eval_int(S[i], a)) * s ** i for i in range(8))
            g.check(r8 == R8_direct(a, s), "R8id %d %d" % (a, s))
            g.check(r7 == R7_direct(a, s), "R7id %d %d" % (a, s))
    # (5) P/S support beyond completeness
    for a in range(25, 41):
        for s in (0, 1, 2, 8, 20):
            r8 = sum(Fr(poly_eval_int(P[i], a)) * s ** i for i in range(8))
            r7 = sum(Fr(poly_eval_int(S[i], a)) * s ** i for i in range(8))
            g.check(r8 == R8_direct(a, s), "R8sup %d %d" % (a, s))
            g.check(r7 == R7_direct(a, s), "R7sup %d %d" % (a, s))
    # (6) E16_i == 16777216 P_i - 46118408 S_i (identity)
    for i in range(8):
        n = len(E16[i])
        PP = (P[i] + [0] * n)[:n]; SS = (S[i] + [0] * n)[:n]
        g.check(E16[i] == [16777216 * PP[k] - 46118408 * SS[k]
                           for k in range(n)], "E16id %d" % i)
    # (7) Taylor certificates at a = 16
    for i in range(8):
        for a in range(16, 34):
            x = a - 16
            g.check(poly_eval_int(S[i], a)
                    == sum(S_TAY[i][k] * x ** k for k in range(len(S_TAY[i]))),
                    "Stay %d %d" % (i, a))
            g.check(poly_eval_int(E16[i], a)
                    == sum(E16_TAY[i][k] * x ** k
                           for k in range(len(E16_TAY[i]))),
                    "E16tay %d %d" % (i, a))
        for k in range(len(S_TAY[i])):
            g.check(S_TAY[i][k] > 0, "Staypos %d %d" % (i, k))
        for k in range(len(E16_TAY[i])):
            g.check(E16_TAY[i][k] > 0, "E16taypos %d %d" % (i, k))
    # (8) support: S_i, E16_i > 0 direct on [16,38)
    for i in range(8):
        for a in range(16, 38):
            g.check(poly_eval_int(S[i], a) > 0, "Spre %d %d" % (i, a))
            g.check(poly_eval_int(E16[i], a) > 0, "E16pre %d %d" % (i, a))
    # (9) exponential bound: 8*7^(a-8) <= 8^(a-8)*46118408/16777216
    #     <=> 16777216*8*7^(a-8) <= 46118408*8^(a-8)  (equality at a = 16)
    for a in range(16, 301):
        g.check(16777216 * 8 * 7 ** (a - 8) <= 46118408 * 8 ** (a - 8),
                "expo %d" % a)
    # (10) c_i > 0 directly (support) and 7^7 G8 > 0 on s-grid
    for a in range(16, 61):
        ci = []
        for i in range(8):
            ci.append(Fr(8) ** (a - 8) * poly_eval_int(P[i], a)
                      - 8 * Fr(7) ** (a - 8) * poly_eval_int(S[i], a))
            g.check(ci[i] > 0, "cipos %d %d" % (a, i))
        for s in range(0, 8):
            g.check(sum(ci[i] * s ** i for i in range(8)) > 0,
                    "G8pos %d %d" % (a, s))
    # (11) main chain: NumL(8)-8NumL(7) >= W7*G8/(7^(a-8)(7v-a+8)) > 0
    for a in range(16, 41):
        for v in range(band7(a) + 1, band7(a) + 41):
            lhs = Fr(NumL_a(a, 8, v) - 8 * NumL_a(a, 7, v))
            rhs = (Fr(W7(a, v)) * G8fun(a, v)
                   / (Fr(7) ** (a - 8) * (7 * v - a + 8)))
            g.check(lhs >= rhs, "chain %d %d" % (a, v))
            g.check(rhs > 0, "chainpos %d %d" % (a, v))
    # (12) B8 decomposition: B8_raw == 28 d6 + 112 d5 + 210 d4 + 224 d3
    #     + 140 d2 + 48 d1  (K8419 instance)
    for a in range(8, 41):
        for v in range(0, a + 1):
            g.check(B8_raw(a, v) == B8_of(a, v), "B8id %d %d" % (a, v))
    # (13) d_j >= 0 everywhere (T_j-EXACT re-tie, support).
    #     NOTE: a starts at 8 because d_6 has the known a=7 exception
    #     (K8418: d_6(7,1), d_6(7,2) < 0) and d_5 the a=6 exception
    #     (K8414); the B8 >= 0 use in the theorem only needs a >= 16.
    for a in range(8, 51):
        for v in range(0, 81):
            for j in (1, 2, 3, 4, 5, 6):
                g.check(diff(j, 0, a, v) >= 0, "dj %d %d %d" % (j, a, v))
    # (14) sub-range structure and d8 = M87 + B8 split
    for a in range(16, 61):
        for v in range(band7(a) + 1, band7(a) + 41):
            m87 = NumL_a(a, 8, v) - 8 * NumL_a(a, 7, v)
            g.check(d8(a, v) == m87 + B8_raw(a, v), "split %d %d" % (a, v))
            if v <= band6(a):
                g.check(B8_raw(a, v) == 0, "B8zero %d %d" % (a, v))
                g.check(m87 > 0, "M87sub %d %d" % (a, v))
            else:
                g.check(diff(6, 0, a, v) > 0, "d6pos %d %d" % (a, v))
                g.check(B8_raw(a, v) > 0, "B8pos %d %d" % (a, v))
    gates.append(g)

    # ============ G5-CENSUS ============
    g = Gate("G5-CENSUS")
    for a in range(9, 31):
        for v in range(0, 51):
            d = d8(a, v)
            if a == 9:
                if v == 0:
                    g.check(d == 0, "census a9 zero %d" % v)
                elif v in (1, 2):
                    g.check(d < 0, "census a9 neg %d" % v)
                else:
                    g.check(d > 0, "census a9 pos %d" % v)
            else:
                if v <= band8(a):
                    g.check(d == 0, "census zero %d %d" % (a, v))
                else:
                    g.check(d > 0, "census pos %d %d" % (a, v))
    for a in range(9, 31):
        for v in (50, 100):
            d = d8(a, v)
            if a == 9:
                g.check(d > 0, "census a9 far %d" % v)
            else:
                g.check(d > 0 if v > band8(a) else d == 0,
                        "census far %d %d" % (a, v))
    g.check(d8(9, 1) == -518999040, "a9 v1")
    g.check(d8(9, 2) == -446100480, "a9 v2")
    gates.append(g)

    # ============ G5X-EXT ============
    g = Gate("G5X-EXT")
    for a in range(9, 61):
        for v in range(0, 151):
            d = d8(a, v)
            if a == 9:
                if v == 0:
                    g.check(d == 0, "ext a9 zero %d" % v)
                elif v in (1, 2):
                    g.check(d < 0, "ext a9 neg %d" % v)
                else:
                    g.check(d > 0, "ext a9 pos %d" % v)
            else:
                if v <= band8(a):
                    g.check(d == 0, "ext zero %d %d" % (a, v))
                else:
                    g.check(d > 0, "ext pos %d %d" % (a, v))
    gates.append(g)

    # ============ G6-SMALL ============
    g = Gate("G6-SMALL")
    for (a, D8X, SHIFT, c) in ((9, D8_9, D8_9_SHIFT3, 3),
                               (10, D8_10, D8_10_SHIFT1, 1),
                               (11, D8_11, D8_11_SHIFT1, 1),
                               (12, D8_12, D8_12_SHIFT1, 1),
                               (13, D8_13, D8_13_SHIFT1, 1),
                               (14, D8_14, D8_14_SHIFT1, 1),
                               (15, D8_15, D8_15_SHIFT1, 1)):
        for v in range(0, 36):
            g.check(sum(D8X[i] * v ** i for i in range(len(D8X))) == d8(a, v),
                    "small id a=%d v=%d" % (a, v))
        g.check(taylor_shift([Fr(x) for x in D8X], c)
                == [Fr(x) for x in SHIFT], "small taylor %d" % a)
        for k, cc in enumerate(SHIFT):
            g.check(cc > 0, "small shift pos a=%d k=%d" % (a, k))
    # a=10..15: zero set {0}, positivity for v >= 1
    for a in (10, 11, 12, 13, 14, 15):
        g.check(d8(a, 0) == 0, "small a%d zero0" % a)
        for v in range(1, 21):
            g.check(d8(a, v) > 0, "small a%d pos %d" % (a, v))
    # a=9 exception values
    g.check(d8(9, 0) == 0, "a9 zero0")
    g.check(d8(9, 1) == -518999040, "a9 v1 small")
    g.check(d8(9, 2) == -446100480, "a9 v2 small")
    for v in range(3, 21):
        g.check(d8(9, v) > 0, "a9 pos %d" % v)
    gates.append(g)

    # ============ G7-DKX ============
    g = Gate("G7-DKX")
    for k in (1, 2, 3, 4, 5, 6, 7, 8):
        for a in range(9, 41):
            b = (a - 1 - k) // k
            for v in range(0, b + 1):
                g.check(diff(k, 0, a, v) == 0, "dkx %d %d %d" % (k, a, v))
    for k in (2, 3, 4, 5, 6, 7, 8):
        for a in range(9, 31):
            b = (a - 1 - k) // k
            for v in range(0, 51):
                d = diff(k, 0, a, v)
                if k == 8 and a == 9:
                    continue  # a=9 exception handled in G5/G6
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
        "theorem": "T8-EXACT",
        "kit": "caps-m4row-t8exact-20270101",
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
