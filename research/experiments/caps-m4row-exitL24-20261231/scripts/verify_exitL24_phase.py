#!/usr/bin/env python3
"""verify_exitL24_phase.py — CAPS cross-divisor m=4 row L(24)=(24,1), d=2 side:
the seventeenth finite-v PHASE-TRANSITION EXIT theorem EXITL24-P. L(24) exits
for v in [2,3] with e(v) = 54, 143 and NEVER EXITS for v >= 4 (below-Phi(5)
for every t >= 4). Seventeenth instance; the boundary REPEATS at v=4 for the
SIXTH time — the 2-element finite class is maintained six times in a row
(support 17 instances, a=8..24). ELEVENTH CONSECUTIVE VSTAR-A HIT (v_A(a) = 4
for all a >= 18, K8310). OBSERVATIONS AT a=24: (i) e(2) = 54 is a CLEAN
PASS-THROUGH (+3 exactly as the base increment predicts; the interval-2
glitch law keeps the next glitch candidate at a=25; surviving glitches stay
a = 12, 15, 17, 19, 21, 23 — a=18, 20, 24 are the clean instances, grade:
observation). (ii) THE m(2) SHIFTED a-5 RULE GETS A SECOND SUPPORT POINT:
m(2) = 19 = a-5 (d_18(4,2), d_19(4,2) > 0, d_20(4,2) < 0) — the m(2)
sequence 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 17, 18, 19 for a=12..24 shows
the shifted rule holding twice after the one-instance stall (a=22), while
m(3) = 22 = a-2 continues the SAME-rule restart for the fifth time
(sequence 10, 11, 13, 14, 15, 16, 16, 17, 18, 19, 20, 21, 22). (iii) v=2
KEEPS the 4-LEVEL FRONT {0,1,2,3} (THIRD instance — its lifetime is now 3,
so the lifetime-3 advance rule predicts a 5-level front at a=25); v=3 KEEPS
{0,1} (FOURTH instance — lifetime 4 EXCEEDS v=2's maximum front lifetime 3,
confirming the v-dependence of front lifetimes); v=4 KEEPS the equality seed
d_0(4,4) = 0 (FOURTH instance) with d_1(4,4) = 7.19e25 > 0. Num(4,2) =
Num(4,3) = 0 seeds both finite single crossings from equality at t=4.
e(3) = 143 (previous 136, +7). Final sequential ratio e(3)/e(2) = 143/54 =
2.648 (second decrease: 2.67 -> 2.65 -> 2.648). A25(3) = -11089259456587 <
0 < A25(4) = +215733550744211 (sign flip stays at v=4). Degenerate region
tv <= 22 grows to FOURTEEN tracked points: (4,2),(4,3),(4,4),(5,2),(5,3),
(5,4),(6,2),(6,3),(7,2),(7,3),(8,2),(9,2),(10,2),(11,2).

THEOREM EXITL24-P (universal, hand proof + machine corroboration).
For q >= 4 (t = q-1 >= 4), w >= 4 (v = w-2 >= 2), N = t(w-1):
    V(L24) = 35 + 4C(N-4,t) + 2(t-1)C(N-4,t-1) - 2C(N-1,t) - (t-24)C(N-1,t-1)
             - 2C(N-24,t) - (t-1)C(N-24,t-1)            (raw, 3 base levels)
    V*D* = C(N-24,t-1)*NumL24 + 35*D*,  D* = t(tv)(tv-1)...(tv-22) > 0
    NumL24 = A25(v) t^25 + ... (degree 25 in t; closed form below)
    A25(v) = 2v^3(v+1)^20 - (v+1)^23 - v^23
           = 17v^22 + 127v^21 + 509v^20 + 835v^19 - 2641v^18 - 23427v^17
             - 90117v^16 - 238374v^15 - 481270v^14 - 774554v^13 - 1016158v^12
             - 1100138v^11 - 989026v^10 - 739670v^9 - 459306v^8 - 235467v^7
             - 98667v^6 - 33269v^5 - 8815v^4 - 1769v^3 - 253v^2 - 23v - 1
    A25 < 0 for v in [2,3], A25 > 0 for v >= 4.  D^25 NumL24 = 25!*A25(v).

  (a) Lemma U24-up (v >= 4): d_k(v) := D^k NumL24(4,v) > 0 for k = 1..25
      and d_0(4,v) >= 0 with equality ONLY at v=4 (Num(4,4) = 0, fourth
      equality-seed instance in the never-exit class); D^25 = 25!*A25(v) > 0.
      Ascending induction => NumL24 non-negative and strictly increasing
      from t=5 => V >= 35 => below for ALL t >= 4. NEVER EXIT.
  (b) Lemma U24-down (v in [2,3]): m(v) = 19 (v=2, shifted a-5 rule SECOND
      support point), 22 (v=3). Descending induction above m; single
      crossings below. NumL24 >= 0 <=> [4, e_num(v)]. Zero fronts: v=2
      KEEPS {0,1,2,3} (third 4-level instance), v=3 KEEPS {0,1} (fourth
      instance); both seed single crossings from equality at t=4.
  (c) Assembly: chain R(t) = C(N-24,t-1)/D*(t,v) non-decreasing from
      t0(v) = max(e+1, nb_H) via H24(t,v) = (tv-23)t^23 - (t+1)(t+2)^23 >= 0;
      base C > 34 D* at t0 => NOT beyond; window scanned. below <=> [4,e(v)].
  (d) Lead structure: A25(v) = A_a(v), a=24 in the K8303 general ladder lead
      lemma (v^{a-2} coefficient a-7 = 17); hardcoded table cross-checked
      against build_NumL_a(24).

Gates: G1 engine regression; G2 Pascal identity + closed form (hardcoded ==
constructor) + D^25 constant + t^25 lead + t^0 zero; G3 U24-up (v >= 4,
with the d_0(4)=0 equality-seed exception); G4 U24-down (v in [2,3], v=2
keeps the 4-level front k_lo=4, 5-level branch kept for L(25)+) + chain
H24; G5 assembly + phase-boundary contrast; G6 lead structure (A25 sign
grid, closed values A_a(2), A_a(3), v^{a-1}=0, v^{a-2} = a-7 = 17).

Standard library only. Exact integer arithmetic throughout.
Conventions (K8069/K8086/K8287): t >= 4, w >= 4, N = t(w-1),
below <=> B < Phi(5) <=> V >= 1 (proposition delta_5).
"""
import json
import sys
import time
from math import comb


def C(n, k):
    if k < 0 or n < 0 or k > n:
        return 0
    return comb(n, k)

# ------------------------------------------------ engine (K8300 kit) --------
def raw_S(rows, t):
    D = [r for r in rows if r <= t - 1]
    h = sum(1 for r in rows if r == t)
    d = len(D)
    if d == 0:
        return None
    k = sum(rows)
    total = 0
    for r in D:
        total += 2 * C(k - r, t) + r * C(k - r, t - 1) - 2 * h
    total += sum(D)
    return total

def B_of(rows, t):
    S = raw_S(rows, t)
    if S is None:
        return None
    d = sum(1 for r in rows if r <= t - 1)
    return S // d

def profile_of(deficits, t, w):
    return tuple([t - a for a in deficits] + [t] * (w - len(deficits)))

def phi(d, t, w):
    N = t * (w - 1)
    return 2 * C(N - d + 1, t) + (t - 1) * C(N - d + 1, t - 1) - 2 * (w - d) + (t - 1)

def phi5(t, w):
    return phi(5, t, w)

def S_cf(defs, t, w):
    N = t * (w - 1)
    d = len(defs)
    E = sum(defs)
    s = sum(2 * C(N + a - E, t) + (t - a) * C(N + a - E, t - 1) for a in defs)
    return s - 2 * d * (w - d) + d * t - E

def V_cf(defs, t, w):
    return len(defs) * phi5(t, w) - S_cf(defs, t, w)

DEFS = (1, 24)

def V_raw(t, w):
    """Raw 3-base-level closed form of V(L24)."""
    N = t * (w - 1)
    return (35 + 4 * C(N - 4, t) + 2 * (t - 1) * C(N - 4, t - 1)
            - 2 * C(N - 1, t) - (t - 24) * C(N - 1, t - 1)
            - 2 * C(N - 24, t) - (t - 1) * C(N - 24, t - 1))

# ------------------------------------------------ L(24) machinery ----------
NUML24_TPOLY = [
    [0],  # t^0
    [-620448401733239439360000, 0],  # t^1
    [2342787216398718566400000, 2304320999781517516800000, 0],  # t^2
    [-3925495373278097719296000, -7560863915352518937600000, -3845447312809611220992000, 0],  # t^3
    [3936561409138663118131200, 11369594853900466550323200, 10992363447769470177638400, 3876689469473985242880000, 0],  # t^4
    [-2677503356427960382362624, -10334409024730624946984448, -14877416228326272927562752, -9669768237445156721399808, -2667678176025277061317632, 0],  # t^5
    [1323714091579185857760000, 6400339275805729339920768, 12289095585896318770276224, 11787569882837976568502016, 5815128604112361646953984, 1339320226025420145410688, 0],  # t^6
    [-496910165055549644836800, -2887909095430728494104128, -6943142145521880555060096, -8854328072030231412320256, -6381277783714657737810624, -2555513722181259904097088, -511339312571789307965760, 0],  # t^7
    [145901905527662649288000, 990382054679615922807392, 2862256884190086248501024, 4564727597136371986610592, 4356027498718866114615520, 2521104378556956593756320, 855362332744390113799200, 152642639078641756567520, 0],  # t^8
    [-34218695959407148992880, -265641950219965313560496, -896929665645994392542544, -1718682912587410820888528, -2047109216224155005147824, -1561389266490737506805808, -757163609587669698512368, -224145438410923544949488, -36326892573914557757360, 0],  # t^9
    [6508376179668146850000, 56859754689611302547208, 219634662765205082443176, 491641855998963408414560, 702929270864917926359744, 667546250397670583321712, 424400848574660827147888, 177588210140889532912096, 46864961249291191553600, 6988409567995742869096, 0],  # t^10
    [-1014945527825214637300, -9852737081694593336348, -42844254364504104738688, -109724057713829490006808, -183177868255440304874776, -208527806095624881101960, -164587695988225485875120, -89796024433074009737408, -33130173890425559159188, -7921567603662413376028, -1097411495653569631708, 0],  # t^11
    [130770928736755873500, 1396187707014770514202, 6748225213739470689062, 19457965957762646916050, 37156837254143919523410, 49350623287162281609300, 46611147948941271302124, 31467582998238983800404, 15050652400666118180400, 4977327641802996811410, 1092115035528112925018, 141597787667872569858, 0],  # t^12
    [-13990945200239106865, -162897107491366781951, -866143076004430248073, -2776370409975991538365, -5968780940494670507324, -9063691725220235667574, -9976701229162933741490, -8042988960202212524266, -4742950919154233863817, -2021327546800812750059, -606969767003657801749, -123478766172068915985, -15070128049757918553, 0],  # t^13
    [1246200069070215000, 15710655310222090568, 91116996770340837218, 321357024567688885542, 768025258583077661582, 1312620202754266528070, 1650715417737830588976, 1548744532198850404236, 1087958797045359064644, 569395861173214888644, 218994963776712345170, 60335591475920084558, 11478269203096615413, 1324795704250609709, 0],  # t^14
    [-92446911376173550, -1254310035681730538, -7878234536460664290, -30311744670317473558, -79710210793630842698, -151419602244932926632, -214212462697178052666, -229391918372875339380, -187216879457327473026, -116394367023940132426, -54735788680735898294, -19193093329753621278, -4893355099006473190, -877011752533055075, -96089551009843991, 0],  # t^15
    [5700586321864500, 82807069569685242, 559835871192826380, 2333018847480027260, 6693221224421164550, 13988507326427123490, 21987997746443953796, 26469006389278112660, 24625443918789898470, 17750425429451865150, 9883840684804952580, 4217110087022977716, 1359297547876434530, 323004245826204710, 54904928025649013, 5728789799831281, 0],  # t^16
    [-290886679867135, -4503284346550841, -32599222437148267, -146245004179982943, -454457829520927391, -1036123281132848233, -1791344041466659823, -2394666041820735111, -2502019686674932281, -2052609050834906707, -1321824957314502641, -665250273215369413, -259483946697475461, -77397182114713163, -17246772945226741, -2798366828279434, -278815591999786, 0],  # t^17
    [12191224980000, 200341962832168, 1545765453033740, 7425722816626412, 24841852129034660, 61343992869380020, 115672286080132444, 170003430027496780, 197097569412802916, 181361368533908420, 132657355723346740, 76974825802758884, 35252536354656140, 12642125873423996, 3507908220218260, 736965748437220, 114903876331538, 10958018814042, 0],  # t^18
    [-414908513800, -7211990589368, -59070419580172, -302472158482716, -1083583696747512, -2880443091558060, -5881762846119104, -9424622503770916, -12005156069051288, -12244721527754716, -10028971227652520, -6592703305335004, -3467274863814216, -1451418511848228, -480349497400896, -124486689561260, -24777254164768, -3740889616914, -342183501354, 0],  # t^19
    [11276842500, 206677463342, 1790603287358, 9733612634922, 37168449071958, 105797878903392, 232519955788176, 403332366648624, 559818111323016, 626768966433324, 568200851065276, 417299087853076, 247764372792924, 118466228792016, 45404192781024, 13885717193376, 3369130119492, 638304439158, 94276213620, 8286621284, 0],  # t^20
    [-238810495, -4601782241, -42037602111, -241718502987, -979860838254, -2972756142324, -6994796093580, -13054997241468, -19605541023306, -23897660609342, -23749810040242, -19266624777114, -12739301053128, -6841946599476, -2971776669372, -1040191526892, -293171127327, -66594556521, -12071966407, -1772213285, -149936669, 0],  # t^21
    [3795000, 76689288, 736557642, 4465604270, 19147753310, 61663634550, 154618279572, 308859362328, 498818757960, 657345297480, 710363725500, 630530288388, 459128183332, 273277967860, 132271523280, 51792468600, 16373045712, 4203229248, 888904170, 155314110, 23375465, 1906465, 0],  # t^22
    [-42550, -899618, -9060754, -57754262, -261095550, -889299180, -2366537742, -5036071296, -8700701388, -12321061100, -14377757140, -13851375668, -11003210764, -7177545792, -3818538300, -1642222440, -565971582, -155943906, -34964218, -6707750, -1149430, -192895, -15187, 0],  # t^23
    [300, 6622, 69776, 466376, 2216482, 7958570, 22394768, 50560824, 93010434, 140787948, 176332160, 183097072, 157395316, 111451796, 64413952, 29948560, 10961328, 3061014, 626544, 92488, 12170, 2402, 749, 57, 0],  # t^24
    [-1, -23, -253, -1769, -8815, -33269, -98667, -235467, -459306, -739670, -989026, -1100138, -1016158, -774554, -481270, -238374, -90117, -23427, -2641, 835, 509, 127, 17, 0],  # t^25
]
A25_CS = [-1, -23, -253, -1769, -8815, -33269, -98667, -235467, -459306, -739670, -989026, -1100138, -1016158, -774554, -481270, -238374, -90117, -23427, -2641, 835, 509, 127, 17, 0]   # v^0..v^23 (v^23 coeff 0)
def A25(v):
    return (17*v**22 + 127*v**21 + 509*v**20 + 835*v**19 - 2641*v**18 - 23427*v**17 -
            90117*v**16 - 238374*v**15 - 481270*v**14 - 774554*v**13 -
            1016158*v**12 - 1100138*v**11 - 989026*v**10 - 739670*v**9 -
            459306*v**8 - 235467*v**7 - 98667*v**6 - 33269*v**5 - 8815*v**4 -
            1769*v**3 - 253*v**2 - 23*v - 1)

def pval(cs, x):
    r = 0
    for c in reversed(cs):
        r = r * x + c
    return r

def NumL24(t, v):
    r = 0
    for k in range(25, -1, -1):
        r = r * t + pval(NUML24_TPOLY[k], v)
    return r

def Dstar(t, v):
    p = t
    for i in range(23):
        p *= (t * v - i)
    return p

def dNum(t, v, k):
    """D^k NumL24 at t via binomial sum (k <= 25)."""
    s = 0
    for j in range(k + 1):
        if (k - j) % 2 == 0:
            s += comb(k, j) * NumL24(t + j, v)
        else:
            s -= comb(k, j) * NumL24(t + j, v)
    return s

# v-polynomial arithmetic (lists, ascending)
def vadd(a, b):
    n = max(len(a), len(b)); r = [0]*n
    for i in range(n):
        r[i] = (a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0)
    return r
def vmul(a, b):
    r = [0]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                r[i+j] += x*y
    return r
def vscale(a, c):
    return [c*x for x in a]

def tpoly_delta(cs):
    out = [None]*len(cs)
    for j in range(len(cs)):
        acc = [0]
        for i in range(j + 1, len(cs)):
            if any(x != 0 for x in cs[i]):
                acc = vadd(acc, vscale(cs[i], comb(i, j)))
        out[j] = acc
    while len(out) > 1 and all(x == 0 for x in out[-1]):
        out.pop()
    return out

def tpoly_at(cs, t, v):
    r = 0
    for j, c in enumerate(cs):
        r += pval(c, v) * t**j
    return r

# D_K_CS[k] = d_k(v) = D^k NumL24(4, v) as v-polynomial, k = 0..25.
def _build_dk():
    cs = list(NUML24_TPOLY)
    res = []
    for k in range(26):
        val = [0]
        for j, c in enumerate(cs):
            if any(x != 0 for x in c):
                val = vadd(val, vscale(c, 4**j))
        res.append(val)
        cs = tpoly_delta(cs)
    return res
D_K_CS = _build_dk()

E_TABLE = {2: 54, 3: 143}
M_TABLE = {2: 19, 3: 22}

# ------------------------------------------------ integer polynomial kit ---
def nb_per_term(cs, want_pos):
    cs = list(cs)
    while cs and cs[-1] == 0:
        cs.pop()
    lead = cs[-1]
    assert lead != 0 and ((lead > 0) == want_pos), ("nb_per_term lead", lead, want_pos)
    n = len(cs) - 1
    rest = [abs(c) for c in cs[:-1]]
    x = 1
    while True:
        lhs = abs(lead) * x ** n
        rhs = sum(c * x ** j for j, c in enumerate(rest))
        if lhs > rhs:
            return x
        x += 1

def positive_forall_ge(cs, n0):
    nb = nb_per_term(cs, True)
    for x in range(n0, nb):
        assert pval(cs, x) > 0, ("positive_forall_ge", n0, nb, x, pval(cs, x))
    return nb

CHECKS = [0]
BOUNDS = {}

# below(t, v) via the Pascal form: V >= 1 <=> C*Num + 34 D* >= 0
def below_fast(t, v):
    N = t * (v + 1)
    return C(N - 24, t - 1) * NumL24(t, v) + 34 * Dstar(t, v) >= 0

# H24(t, v) = (tv-23)t^23 - (t+1)(t+2)^23 as t-poly at fixed v (ascending)
def H24_cs(v):
    h = [0]*25
    b23 = [comb(23, j) * 2**(23 - j) for j in range(24)]   # (t+2)^23
    for j in range(24):
        h[j + 1] += b23[j]
        h[j] += b23[j]
    cs = [0]*25
    cs[24] += v
    cs[23] += -23
    for j in range(25):
        cs[j] -= h[j]
    return cs

# ------------------------------------------------ gates ---------------------
GATES = []

def gate(name):
    def deco(fn):
        GATES.append((name, fn))
        return fn
    return deco


@gate("G1_engine_regression")
def g1():
    for t in range(4, 36):
        for w in range(4, 25):
            rows = profile_of(DEFS, t, w)
            S = raw_S(rows, t)
            d = sum(1 for r in rows if r <= t - 1)
            assert S is not None and S_cf(DEFS, t, w) == S, (t, w)
            assert B_of(rows, t) == S // d, (t, w)
            vv = V_cf(DEFS, t, w)
            assert vv == 2 * phi5(t, w) - S, (t, w)
            assert vv == V_raw(t, w), (t, w)
            below_engine = (B_of(rows, t) is not None and B_of(rows, t) < phi5(t, w))
            assert below_engine == (vv >= 1), (t, w)
            CHECKS[0] += 6

@gate("G2_lemma_P_L24")
def g2():
    # hardcoded table == independent constructor (build_NumL_a(24), K8303 G6)
    built = build_NumL_a(24)
    assert len(built) == len(NUML24_TPOLY), (len(built), len(NUML24_TPOLY))
    for k in range(len(NUML24_TPOLY)):
        assert built[k] == NUML24_TPOLY[k], (k, built[k], NUML24_TPOLY[k])
        CHECKS[0] += 1
    # Pascal identity on grid
    for t in range(24, 41):
        for w in range(4, 16):
            v = w - 2
            N = t * (w - 1)
            V = V_raw(t, w)
            Ds = Dstar(t, v)
            assert Ds > 0, (t, w)
            n = N - 24
            assert n - t + 1 == t * v - 23, (t, w)
            lhs = V * Ds
            rhs = C(n, t - 1) * NumL24(t, v) + 35 * Ds
            assert lhs == rhs, (t, w)
            CHECKS[0] += 2
    # t^25 lead: A25(v) and its structural form
    for v in range(1, 15):
        assert pval(NUML24_TPOLY[25], v) == A25(v), v
        assert A25(v) == 2*v**3*(v+1)**20 - (v+1)**23 - v**23, v
        CHECKS[0] += 2
    # D^25 constant
    for v in range(1, 15):
        assert dNum(4, v, 25) == 15511210043330985984000000 * A25(v), v
        assert dNum(9, v, 25) == dNum(4, v, 25), v
        CHECKS[0] += 2
    # t^0 coefficient zero
    for v in range(2, 5):
        assert NumL24(0, v) == 0, v
        CHECKS[0] += 1

@gate("G3_lemma_U24up_never_exit")
def g3():
    # d_k identities: symbolic v-polys match binomial-sum evaluation
    for k in range(0, 26):
        for v in range(2, 41):
            assert pval(D_K_CS[k], v) == dNum(4, v, k), (k, v)
            CHECKS[0] += 1
    # universal positivity for v >= 4 (sound dominance bound + grid); d_0
    # EXCEPTION at a=24: d_0(4) = 0 EXACTLY (Num(4,4) = 0, fourth
    # equality-seed instance in the never-exit class) — d_0 positivity
    # starts from v = 5
    assert pval(D_K_CS[0], 4) == 0, "d0(4) must be 0 (v=4 equality seed)"
    CHECKS[0] += 1
    nb = positive_forall_ge(D_K_CS[0], 5)
    BOUNDS["up_d0_nb"] = nb
    assert nb <= 4000, (0, nb)
    CHECKS[0] += 1
    for k in range(1, 26):
        nb = positive_forall_ge(D_K_CS[k], 4)
        BOUNDS[f"up_d{k}_nb"] = nb
        assert nb <= 4000, (k, nb)
        CHECKS[0] += 1
    # D^25 > 0 for v >= 4
    nbA = positive_forall_ge(A25_CS, 4)
    BOUNDS["up_A25_nb"] = nbA
    # direct grid corroboration far beyond nb
    for v in range(4, 2001):
        assert A25(v) > 0, v
        CHECKS[0] += 1
    assert pval(D_K_CS[0], 4) == 0
    for v in range(5, 2001):
        assert pval(D_K_CS[0], v) > 0, (0, v)
        CHECKS[0] += 1
    for k in range(1, 26):
        for v in range(4, 2001):
            assert pval(D_K_CS[k], v) > 0, (k, v)
            CHECKS[0] += 1
    # step identity D^k(t+1) = D^k(t) + D^{k+1}(t)
    for k in range(0, 25):
        for v in range(4, 25):
            for t in range(4, 30):
                assert dNum(t + 1, v, k) == dNum(t, v, k) + dNum(t, v, k + 1), (k, v, t)
                CHECKS[0] += 1
    # ascending corroboration: Num non-negative and increasing on [4, 300]
    # (v=4 seeds from EXACT EQUALITY Num(4,4) = 0 — fourth equality-seed
    # instance in the never-exit class; strictly increasing from t=5)
    for v in range(4, 41):
        prev = NumL24(4, v)
        if v == 4:
            assert prev == 0, v
        else:
            assert prev > 0, v
        for t in range(5, 301):
            cur = NumL24(t, v)
            assert cur > prev, (v, t)
            prev = cur
        CHECKS[0] += 1
    # V-level: V >= 35 on a grid
    for v in range(4, 26):
        w = v + 2
        for t in range(4, 81):
            assert V_raw(t, w) >= 35, (v, t)
            CHECKS[0] += 1
    # engine end-to-end
    for v in range(4, 21):
        w = v + 2
        for t in (4, 10, 50, 100):
            rows = profile_of(DEFS, t, w)
            assert B_of(rows, t) is not None and B_of(rows, t) < phi5(t, w), (v, t)
            CHECKS[0] += 1

@gate("G4_lemma_U24down_finite_classes")
def g4():
    for v in range(2, 4):
        e = E_TABLE[v]
        m = M_TABLE[v]
        BOUNDS[f"v{v}_m"] = m
        # (1) m(v) structure (zero fronts at a=24: v=2 KEEPS {0,1,2,3}
        # (third 4-level instance, lifetime now 3); v=3 KEEPS {0,1} (FOURTH
        # instance — lifetime 4 exceeds v=2's maximum 3); Num(4,v) = 0 for
        # both seeds the single crossing Num >= 0 on [4, e] from equality
        # at t=4)
        assert dNum(4, v, 0) >= 0, (v, 0)
        k_lo = 1
        if dNum(4, v, 0) == 0:
            if dNum(4, v, 1) == 0:
                if dNum(4, v, 2) == 0:
                    if dNum(4, v, 3) == 0:
                        if dNum(4, v, 4) == 0:
                            assert v == 2, (v, 4)
                            k_lo = 5
                        else:
                            assert v == 2, (v, 3)
                            k_lo = 4
                    else:
                        assert v == 2, (v, 2)
                        k_lo = 3
                else:
                    assert v in (2, 3), (v, 1)
                    k_lo = 2
            else:
                assert v in (2, 3), (v, 0)
        CHECKS[0] += 1
        for k in range(k_lo, m + 1):
            assert dNum(4, v, k) > 0, (v, k)
            CHECKS[0] += 1
        for k in range(m + 1, 26):
            assert dNum(4, v, k) < 0, (v, k)
            CHECKS[0] += 1
        assert A25(v) < 0, v
        CHECKS[0] += 1
        # (2) D^k < 0 on [4, 400] for k > m (descending induction corroboration)
        for k in range(m + 1, 26):
            for t in range(4, 401):
                assert dNum(t, v, k) < 0, (v, k, t)
                CHECKS[0] += 1
        # (3) tail dominations
        cs_t = [pval(NUML24_TPOLY[k], v) for k in range(26)]
        nb_num = nb_per_term(cs_t, False)
        BOUNDS[f"v{v}_nbNum"] = nb_num
        assert nb_num <= 500000, (v, nb_num)
        cs_m = list(NUML24_TPOLY)
        for _ in range(m):
            cs_m = tpoly_delta(cs_m)
        cs_m_v = [pval(c, v) for c in cs_m]
        nb_m = nb_per_term(cs_m_v, False)
        BOUNDS[f"v{v}_nbDm"] = nb_m
        assert nb_m <= 500000, (v, nb_m)
        # (4) single crossings: Num >= 0 exactly on [4, e]; D^m + then -
        states = [1 if NumL24(t, v) >= 0 else 0 for t in range(4, nb_num + 1)]
        trans = [i for i in range(1, len(states)) if states[i] != states[i - 1]]
        assert len(trans) == 1 and states[0] == 1, (v, trans)
        assert trans[0] + 4 - 1 == e, (v, trans, e)
        assert NumL24(e, v) >= 0 and NumL24(e + 1, v) < 0, (v, e)
        CHECKS[0] += 4
        stm = [1 if tpoly_at(cs_m, t, v) >= 0 else 0 for t in range(4, nb_m + 1)]
        transm = [i for i in range(1, len(stm)) if stm[i] != stm[i - 1]]
        assert len(transm) == 1 and stm[0] == 1, (v, "Dm", transm)
        CHECKS[0] += 1
        # intermediate D^k (k < m) single crossing
        cs_k = list(NUML24_TPOLY)
        for k in range(0, m):
            stk = [1 if tpoly_at(cs_k, t, v) >= 0 else 0
                   for t in range(4, min(nb_num, 4000) + 1)]
            trk = [i for i in range(1, len(stk)) if stk[i] != stk[i - 1]]
            assert len(trk) == 1 and stk[0] == 1, (v, k, trk)
            CHECKS[0] += 1
            cs_k = tpoly_delta(cs_k)
        # (5) chain: H24 >= 0 for t >= nb_H; t0 = max(e+1, nb_H); C > 34 D* at t0
        hcs = H24_cs(v)
        nb_h = nb_per_term(hcs, True)
        BOUNDS[f"v{v}_nbH"] = nb_h
        t0 = max(e + 1, nb_h)
        n0 = t0 * (v + 1) - 24
        assert C(n0, t0 - 1) > 34 * Dstar(t0, v), (v, t0)
        BOUNDS[f"v{v}_t0"] = t0
        CHECKS[0] += 1
        # ratio step identities on a grid
        for t in range(t0, t0 + 40):
            n = t * (v + 1) - 24
            assert C(n + v + 1, t) >= C(n, t), (v, t)
            assert C(n, t) * t == C(n, t - 1) * (t * v - 23), (v, t)
            assert Dstar(t + 1, v) * t**24 <= Dstar(t, v) * (t + 1) * (t + 2)**23, (v, t)
            assert (t * v - 23) * t**23 >= (t + 1) * (t + 2)**23, (v, t)
            CHECKS[0] += 4
        # (6) window scan: below <=> t <= e on [4, max(t0, e+20)]
        hi = max(t0, e + 20)
        for t in range(4, hi + 1):
            assert below_fast(t, v) == (t <= e), (v, t)
            CHECKS[0] += 1
        # (7) V-level spot checks at the boundary
        w = v + 2
        for t in (e - 1, e, e + 1, e + 2):
            assert (V_raw(t, w) >= 1) == (t <= e), (v, t)
            CHECKS[0] += 1

@gate("G5_assembly_phase_boundary")
def g5():
    # e-table assertion
    for v in range(2, 4):
        assert E_TABLE[v] == {2: 54, 3: 143}[v]
        CHECKS[0] += 1
    # engine end-to-end at boundary points, v = 2..3
    for v in range(2, 4):
        w = v + 2
        e = E_TABLE[v]
        for t in (e - 2, e - 1, e, e + 1, e + 2):
            rows = profile_of(DEFS, t, w)
            below = (B_of(rows, t) is not None and B_of(rows, t) < phi5(t, w))
            assert below == (t <= e), (v, t)
            assert (V_cf(DEFS, t, w) >= 1) == (t <= e), (v, t)
            CHECKS[0] += 2
    # B-level sweep: t=4..40, w=4..16
    for t in range(4, 41):
        for w in range(4, 17):
            v = w - 2
            rows = profile_of(DEFS, t, w)
            below = (B_of(rows, t) is not None and B_of(rows, t) < phi5(t, w))
            expected = (t <= E_TABLE[v]) if v <= 3 else True
            assert below == expected, (t, w)
            assert below == (V_cf(DEFS, t, w) >= 1), (t, w)
            assert below == (V_raw(t, w) >= 1), (t, w)
            CHECKS[0] += 3
    # phase-boundary contrast: v=3 exits at 143; v=4 never exits
    assert below_fast(143, 3) and not below_fast(144, 3)
    CHECKS[0] += 2
    for t in (144, 1440, 14400):
        assert NumL24(t, 4) > 0, t
        assert below_fast(t, 4), t
        CHECKS[0] += 2
    # v >= 4 engine-level on a grid
    for v in range(4, 19):
        w = v + 2
        for t in range(4, 61):
            rows = profile_of(DEFS, t, w)
            assert B_of(rows, t) is not None and B_of(rows, t) < phi5(t, w), (v, t)
            CHECKS[0] += 1

# ------------------------------------------------ general ladder builder --
def build_NumL_a(a):
    """Construct NumL_a as t-poly (v-poly coeffs, ascending) for L(a)=(a,1),
    a >= 6. Base level N-a, D*_a = t * prod_{i=0}^{a-2}(tv-i), const a+11.
    (Same constructor as K8303 G6 / K8305-K8320 G2; independence check for a=24.)"""
    def lin(c1, c0, j):
        return [[-j], [c1, c0]]
    def NL(j):
        return lin(1, 1, j)
    def TV(i):
        return lin(0, 1, i)
    T1 = [[0], [1]]
    Tm1 = [[-1], [1]]
    Tma = [[-a], [1]]
    def prod(factors):
        r = [[1]]
        for f in factors:
            new = [[0]] * (len(r) + len(f) - 1)
            for i in range(len(new)):
                new[i] = [0]
            for i, x in enumerate(r):
                for jj, y in enumerate(f):
                    new[i + jj] = vadd(new[i + jj], vmul(x, y))
            r = new
        return r
    t1 = prod([NL(j) for j in range(4, a)] + [TV(i) for i in range(0, 4)])
    t2 = prod([Tm1, T1] + [NL(j) for j in range(4, a)] + [TV(i) for i in range(0, 3)])
    t3 = prod([TV(0)] + [NL(j) for j in range(1, a)])
    t4 = prod([Tma, T1] + [NL(j) for j in range(1, a)])
    t5 = prod([TV(a - 1)] + [TV(i) for i in range(0, a - 1)])
    t6 = prod([Tm1, T1] + [TV(i) for i in range(0, a - 1)])
    def tadd(p, q):
        n = max(len(p), len(q)); r = []
        for i in range(n):
            r.append(vadd(p[i] if i < len(p) else [0], q[i] if i < len(q) else [0]))
        return r
    def tscale(p, c):
        return [vscale(x, c) for x in p]
    num = tadd(tadd(tscale(t1, 4), tscale(t2, 2)),
               tadd(tadd(tscale(t3, -2), tscale(t4, -1)),
                    tadd(tscale(t5, -2), tscale(t6, -1))))
    while len(num) > 1 and all(x == 0 for x in num[-1]):
        num.pop()
    return num

@gate("G6_lead_structure")
def g6():
    # A25 = A_a with a=24: structural form already asserted in G2; here the
    # v*(24) = 4 observation grid and the universal small-v closed values.
    for v in range(2, 4):
        assert A25(v) < 0, v
        CHECKS[0] += 1
    for v in range(4, 2001):
        assert A25(v) > 0, v
        CHECKS[0] += 1
    # universal closed values (general ladder lead lemma, K8303):
    # A_a(2) = -11*3^{a-4} - 2^{a-1}, A_a(3) = -10*4^{a-4} - 3^{a-1}
    assert A25(2) == -11 * 3**20 - 2**23, A25(2)
    assert A25(3) == -10 * 4**20 - 3**23, A25(3)
    CHECKS[0] += 2
    # v^{a-1} coefficient 0 and v^{a-2} coefficient a-7 (a=24: v^23 -> 0, v^22 -> 17)
    assert A25_CS[23] == 0 and A25_CS[22] == 17, A25_CS
    CHECKS[0] += 1

def main():
    t0 = time.time()
    report = {"gates": {}, "status": None}
    for name, fn in GATES:
        g0 = CHECKS[0]
        t1 = time.time()
        try:
            fn()
        except AssertionError as e:
            report["gates"][name] = {"pass": False, "checks": CHECKS[0] - g0,
                                     "error": str(e)[:300]}
            report["status"] = "FAIL"
            print(json.dumps(report, indent=1))
            sys.exit(1)
        report["gates"][name] = {"pass": True, "checks": CHECKS[0] - g0,
                                 "seconds": round(time.time() - t1, 2)}
    report["status"] = "ALL GATES PASS"
    report["bounds"] = dict(sorted(BOUNDS.items()))
    report["total_checks"] = CHECKS[0]
    report["seconds"] = round(time.time() - t0, 2)
    out = sys.argv[sys.argv.index("--output") + 1] if "--output" in sys.argv else None
    if out:
        with open(out, "w") as f:
            json.dump(report, f, indent=1)
    print(json.dumps(report, indent=1))

if __name__ == "__main__":
    main()
