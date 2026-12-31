#!/usr/bin/env python3
"""verify_exitL23_phase.py — CAPS cross-divisor m=4 row L(23)=(23,1), d=2 side:
the sixteenth finite-v PHASE-TRANSITION EXIT theorem EXITL23-P. L(23) exits
for v in [2,3] with e(v) = 51, 136 and NEVER EXITS for v >= 4 (below-Phi(5)
for every t >= 4). Sixteenth instance; the boundary REPEATS at v=4 for the
fifth time — the 2-element finite class is maintained five times in a row
(support 16 instances, a=8..23). TENTH CONSECUTIVE VSTAR-A HIT (v_A(a) = 4
for all a >= 18, K8310). THREE OBSERVATIONS AT a=23: (i) e(2) = 51 — the
+2 GLITCH LANDS AT a=23 as the interval law predicted out-of-sample (the
49+3 = 52 clean prediction FAILS; surviving glitches a = 12, 15, 17, 19,
21, 23, intervals 3, 2, 2, 2, 2 — interval 2 now FOUR consecutive; the
K8318 "next glitch at a=23" prediction is 1-for-1 out-of-sample, grade:
observation). (ii) THE m(2) STALL ENDS AT a SHIFTED RULE: m(2) = 18 = a-5
(NOT a-4 = 19; d_17(4,2), d_18(4,2) > 0, d_19(4,2) < 0) — the m(2)
sequence 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 17, 18 for a=12..23 shows
the a-4 rule (ten support points a=12..21) is replaced by a-5 after the
one-instance stall, UNLIKE m(3) whose a=17..18 stall resumed the SAME a-2
rule (grade: observation). (iii) v=2 KEEPS the 4-LEVEL FRONT {0,1,2,3}
(second instance); v=3 KEEPS {0,1} (THIRD instance — its lifetime is now
3, at least as long as v=2's lifetime-3 rule); v=4 KEEPS the equality seed
d_0(4,4) = 0 (third instance) with d_1(4,4) > 0. Num(4,2) = Num(4,3) = 0
seeds both finite single crossings from equality at t=4. m(3) = 21 = a-2
(sequence 10, 11, 13, 14, 15, 16, 16, 17, 18, 19, 20, 21). e(3) = 136
(previous 130, +6). A24(3) = -2780160129049 < 0 < A24(4) = +39628272939959
(sign flip stays at v=4). Degenerate region tv <= 21 grows to THIRTEEN
points: (4,2),(4,3),(4,4),(5,2),(5,3),(5,4),(6,2),(6,3),(7,2),(7,3),(8,2),
(9,2),(10,2).

THEOREM EXITL23-P (universal, hand proof + machine corroboration).
For q >= 4 (t = q-1 >= 4), w >= 4 (v = w-2 >= 2), N = t(w-1):
    V(L23) = 34 + 4C(N-4,t) + 2(t-1)C(N-4,t-1) - 2C(N-1,t) - (t-23)C(N-1,t-1)
             - 2C(N-23,t) - (t-1)C(N-23,t-1)            (raw, 3 base levels)
    V*D* = C(N-23,t-1)*NumL23 + 34*D*,  D* = t(tv)(tv-1)...(tv-21) > 0
    NumL23 = A24(v) t^24 + ... (degree 24 in t; closed form below)
    A24(v) = 2v^3(v+1)^19 - (v+1)^22 - v^22
           = 16v^21 + 111v^20 + 398v^19 + 437v^18 - 3078v^17 - 20349v^16
             - 69768v^15 - 168606v^14 - 312664v^13 - 461890v^12 - 554268v^11
             - 545870v^10 - 443156v^9 - 296514v^8 - 162792v^7 - 72675v^6
             - 25992v^5 - 7277v^4 - 1538v^3 - 231v^2 - 22v - 1
    A24 < 0 for v in [2,3], A24 > 0 for v >= 4.  D^24 NumL23 = 24!*A24(v).

  (a) Lemma U23-up (v >= 4): d_k(v) := D^k NumL23(4,v) > 0 for k = 1..24
      and d_0(4,v) >= 0 with equality ONLY at v=4 (Num(4,4) = 0, third
      equality-seed instance in the never-exit class); D^24 = 24!*A24(v) > 0.
      Ascending induction => NumL23 non-negative and strictly increasing
      from t=5 => V >= 34 => below for ALL t >= 4. NEVER EXIT.
  (b) Lemma U23-down (v in [2,3]): m(v) = 18 (v=2, stall ENDED at the
      shifted a-5 rule), 21 (v=3). Descending induction above m; single
      crossings below. NumL23 >= 0 <=> [4, e_num(v)]. Zero fronts: v=2
      KEEPS {0,1,2,3} (second 4-level instance), v=3 KEEPS {0,1} (third
      instance); both seed single crossings from equality at t=4.
  (c) Assembly: chain R(t) = C(N-23,t-1)/D*(t,v) non-decreasing from
      t0(v) = max(e+1, nb_H) via H23(t,v) = (tv-22)t^22 - (t+1)(t+2)^22 >= 0;
      base C > 33 D* at t0 => NOT beyond; window scanned. below <=> [4,e(v)].
  (d) Lead structure: A24(v) = A_a(v), a=23 in the K8303 general ladder lead
      lemma (v^{a-2} coefficient a-7 = 16); hardcoded table cross-checked
      against build_NumL_a(23).

Gates: G1 engine regression; G2 Pascal identity + closed form (hardcoded ==
constructor) + D^24 constant + t^24 lead + t^0 zero; G3 U23-up (v >= 4,
with the d_0(4)=0 equality-seed exception); G4 U23-down (v in [2,3], v=2
keeps the 4-level front k_lo=4) + chain H23; G5 assembly + phase-boundary
contrast; G6 lead structure (A24 sign grid, closed values A_a(2), A_a(3),
v^{a-1}=0, v^{a-2} = a-7 = 16).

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

DEFS = (1, 23)

def V_raw(t, w):
    """Raw 3-base-level closed form of V(L23)."""
    N = t * (w - 1)
    return (34 + 4 * C(N - 4, t) + 2 * (t - 1) * C(N - 4, t - 1)
            - 2 * C(N - 1, t) - (t - 23) * C(N - 1, t - 1)
            - 2 * C(N - 23, t) - (t - 1) * C(N - 23, t - 1))

# ------------------------------------------------ L(23) machinery ----------
NUML23_TPOLY = [
    [0],  # t^0
    [25852016738884976640000, 0],  # t^1
    [-96538966652493066240000, -94771004603337216000000, 0],  # t^2
    [159539850276066860544000, 306546801105604276224000, 155783728225318104576000, 0],  # t^3
    [-157375898285941510732800, -453540504287093156121600, -437316422313142765440000, -154361573109480303590400, 0],  # t^4
    [105005310755917452984576, 404498755614518281225728, 580726681826144019927552, 376463750556721316226048, 104152087642190216470272, 0],  # t^5
    [-50779532534302850198976, -245084241163642580639808, -469394557526635998571008, -448820989435432432467072, -220921012603206064617408, -51130818482510151370944, 0],  # t^6
    [18588776355051949776576, 107848376678368320200256, 258688334848079249095680, 328884217302918434163072, 236216879550701817632448, 94447502735837973200064, 19028694798352408092960, 0],  # t^7
    [-5304713715525445812976, -35948343723370327484336, -103666138462504535527504, -164847394127912334778160, -156750496600950228668080, -90400985792343614692496, -30648713650648726148752, -5517284944142582121824, 0],  # t^8
    [1204749260161737632496, 9336995595642419095792, 31460095833721342426992, 60117540062084201876656, 71355603360172643801168, 54207470675147232870672, 26194111662689054294096, 7756492387027522022368, 1270172133368620665440, 0],  # t^9
    [-220984454979433717396, -1927354336477923580972, -7429657867677465525832, -16587022864560236167376, -23635308091967497056088, -22353875436301828619912, -14149416174719656857472, -5900482838926551226832, -1559344606204368894036, -235280847871554184524, 0],  # t^10
    [33081711368574204996, 320590485937021477740, 1391241962989690278568, 3553807461624473204960, 5913407735283129939224, 6704436143585863294216, 5266836738687105102112, 2859840002399952045808, 1051713656000824756100, 252147608578053974540, 35387397970440067626, 0],  # t^11
    [-4070384057007569521, -43380055873134415945, -209240071377275765613, -601795789727923237459, -1145495448627122540752, -1515315737998077880746, -1424319897057861121178, -956420848623453422198, -455108059689525756849, -150053488468954275677, -33059036633525464731, -4346571496223473608, 0],  # t^12
    [413356714301314056, 4803755956069957731, 25488756765657971253, 81495481379326236651, 174646875154803229191, 264152261776886717988, 289353216960546980514, 231950856382359010806, 135948279880961053350, 57618587891132331531, 17254422515937668217, 3529916458299040368, 437232232323821688, 0],  # t^13
    [-34701806448704206, -436626919826854961, -2526858397635390442, -8889046512103272814, -21177004801657595150, -36050427866221489903, -45115723440626977086, -42082267782172521540, -29365149386198116842, -15261617469143391151, -5834662466317954022, -1603570092772665550, -307317681580150423, -36022116294944084, 0],  # t^14
    [2406046038644556, 32578115863702069, 204165175194859317, 783479956630964866, 2053726408486381486, 3885881104682062629, 5470476310273042783, 5823320745454248894, 4719308958039444912, 2910899826053574927, 1357872028721363155, 473002609243321014, 120333563434279702, 21771022265936602, 2423742450706322, 0],  # t^15
    [-137272511800831, -1989731303927224, -13420824625877293, -55778900990644564, -159505994812855821, -332029150448729734, -519330061301116923, -621385248700542326, -573889808776428573, -410137727121551572, -226210412047483435, -95602542193485184, -30587060101280683, -7254745538552334, -1248063167640582, -132374335776912, 0],  # t^16
    [6400590336096, 98863960236750, 713938942044010, 3193954259793362, 9892341708944882, 22462189447095450, 38640387056754626, 51335999059745114, 53233436155321994, 43276467890956014, 27574821336261342, 13716501755927542, 5288924782218038, 1563958516811582, 347960087416182, 57335622446168, 5808859710816, 0],  # t^17
    [-241276443496, -3955465770430, -30441258888588, -145815723183120, -486144270642432, -1195497525260280, -2242768361372864, -3275421723386384, -3767943645928176, -3434175397662724, -2483205314044312, -1421628932428848, -641482225398144, -226739332124952, -62257462365792, -13063311332528, -2078620607514, -201619135284, 0],  # t^18
    [7234669596, 125435840118, 1024643064042, 5230942870464, 18673287563400, 49426723763340, 100399676221992, 159834621469068, 201965914241520, 203950123843752, 165000688859292, 106853605810380, 55211273895960, 22661317618548, 7357157128104, 1880975020548, 374074236756, 58087398120, 5405101038, 0],  # t^19
    [-168423871, -3078560873, -26596691359, -144122781279, -548322074526, -1553888469768, -3396690405864, -5852675084592, -8055989678022, -8925837738818, -7986581652478, -5770216528934, -3357084829332, -1566259165632, -583795011408, -173685831336, -41342527443, -7831934349, -1206221935, -107869256, 0],  # t^20
    [2932776, 56353999, 513266193, 2941550683, 11878551423, 35872862562, 83936644356, 155577519804, 231627585564, 279271484154, 273719247230, 218140762554, 140980778354, 73532774304, 30784699764, 10314822828, 2779716036, 612031743, 111143673, 17515048, 1507784, 0],  # t^21
    [-35926, -723829, -6930130, -41869818, -178810178, -573094017, -1428664530, -2833379256, -4534916124, -5908108634, -6291361700, -5478200156, -3888996228, -2237123194, -1033764084, -380150328, -110758638, -25933233, -5128138, -904378, -158619, -13164, 0],  # t^22
    [276, 5817, 58393, 370838, 1669418, 5657687, 14964609, 31606842, 54093456, 75684714, 86948370, 82048460, 63371308, 39745150, 19973674, 7879908, 2368236, 521037, 81909, 10878, 2074, 674, 54, 0],  # t^23
    [-1, -22, -231, -1538, -7277, -25992, -72675, -162792, -296514, -443156, -545870, -554268, -461890, -312664, -168606, -69768, -20349, -3078, 437, 398, 111, 16, 0],  # t^24
]
A24_CS = [-1, -22, -231, -1538, -7277, -25992, -72675, -162792, -296514, -443156, -545870, -554268, -461890, -312664, -168606, -69768, -20349, -3078, 437, 398, 111, 16, 0]   # v^0..v^22 (v^22 coeff 0)
def A24(v):
    return (16*v**21 + 111*v**20 + 398*v**19 + 437*v**18 - 3078*v**17 - 20349*v**16
            - 69768*v**15 - 168606*v**14 - 312664*v**13 - 461890*v**12 - 554268*v**11
            - 545870*v**10 - 443156*v**9 - 296514*v**8 - 162792*v**7 - 72675*v**6
            - 25992*v**5 - 7277*v**4 - 1538*v**3 - 231*v**2 - 22*v - 1)

def pval(cs, x):
    r = 0
    for c in reversed(cs):
        r = r * x + c
    return r

def NumL23(t, v):
    r = 0
    for k in range(24, -1, -1):
        r = r * t + pval(NUML23_TPOLY[k], v)
    return r

def Dstar(t, v):
    p = t
    for i in range(22):
        p *= (t * v - i)
    return p

def dNum(t, v, k):
    """D^k NumL23 at t via binomial sum (k <= 24)."""
    s = 0
    for j in range(k + 1):
        if (k - j) % 2 == 0:
            s += comb(k, j) * NumL23(t + j, v)
        else:
            s -= comb(k, j) * NumL23(t + j, v)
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

# D_K_CS[k] = d_k(v) = D^k NumL23(4, v) as v-polynomial, k = 0..24.
def _build_dk():
    cs = list(NUML23_TPOLY)
    res = []
    for k in range(25):
        val = [0]
        for j, c in enumerate(cs):
            if any(x != 0 for x in c):
                val = vadd(val, vscale(c, 4**j))
        res.append(val)
        cs = tpoly_delta(cs)
    return res
D_K_CS = _build_dk()

E_TABLE = {2: 51, 3: 136}
M_TABLE = {2: 18, 3: 21}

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

# below(t, v) via the Pascal form: V >= 1 <=> C*Num + 33 D* >= 0
def below_fast(t, v):
    N = t * (v + 1)
    return C(N - 23, t - 1) * NumL23(t, v) + 33 * Dstar(t, v) >= 0

# H23(t, v) = (tv-22)t^22 - (t+1)(t+2)^22 as t-poly at fixed v (ascending)
def H23_cs(v):
    h = [0]*24
    b22 = [comb(22, j) * 2**(22 - j) for j in range(23)]   # (t+2)^22
    for j in range(23):
        h[j + 1] += b22[j]
        h[j] += b22[j]
    cs = [0]*24
    cs[23] += v
    cs[22] += -22
    for j in range(24):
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

@gate("G2_lemma_P_L23")
def g2():
    # hardcoded table == independent constructor (build_NumL_a(23), K8303 G6)
    built = build_NumL_a(23)
    assert len(built) == len(NUML23_TPOLY), (len(built), len(NUML23_TPOLY))
    for k in range(len(NUML23_TPOLY)):
        assert built[k] == NUML23_TPOLY[k], (k, built[k], NUML23_TPOLY[k])
        CHECKS[0] += 1
    # Pascal identity on grid
    for t in range(23, 41):
        for w in range(4, 16):
            v = w - 2
            N = t * (w - 1)
            V = V_raw(t, w)
            Ds = Dstar(t, v)
            assert Ds > 0, (t, w)
            n = N - 23
            assert n - t + 1 == t * v - 22, (t, w)
            lhs = V * Ds
            rhs = C(n, t - 1) * NumL23(t, v) + 34 * Ds
            assert lhs == rhs, (t, w)
            CHECKS[0] += 2
    # t^24 lead: A24(v) and its structural form
    for v in range(1, 15):
        assert pval(NUML23_TPOLY[24], v) == A24(v), v
        assert A24(v) == 2*v**3*(v+1)**19 - (v+1)**22 - v**22, v
        CHECKS[0] += 2
    # D^24 constant
    for v in range(1, 15):
        assert dNum(4, v, 24) == 620448401733239439360000 * A24(v), v
        assert dNum(9, v, 24) == dNum(4, v, 24), v
        CHECKS[0] += 2
    # t^0 coefficient zero
    for v in range(2, 5):
        assert NumL23(0, v) == 0, v
        CHECKS[0] += 1

@gate("G3_lemma_U23up_never_exit")
def g3():
    # d_k identities: symbolic v-polys match binomial-sum evaluation
    for k in range(0, 25):
        for v in range(2, 41):
            assert pval(D_K_CS[k], v) == dNum(4, v, k), (k, v)
            CHECKS[0] += 1
    # universal positivity for v >= 4 (sound dominance bound + grid); d_0
    # EXCEPTION at a=23: d_0(4) = 0 EXACTLY (Num(4,4) = 0, third
    # equality-seed instance in the never-exit class) — d_0 positivity
    # starts from v = 5
    assert pval(D_K_CS[0], 4) == 0, "d0(4) must be 0 (v=4 equality seed)"
    CHECKS[0] += 1
    nb = positive_forall_ge(D_K_CS[0], 5)
    BOUNDS["up_d0_nb"] = nb
    assert nb <= 4000, (0, nb)
    CHECKS[0] += 1
    for k in range(1, 25):
        nb = positive_forall_ge(D_K_CS[k], 4)
        BOUNDS[f"up_d{k}_nb"] = nb
        assert nb <= 4000, (k, nb)
        CHECKS[0] += 1
    # D^24 > 0 for v >= 4
    nbA = positive_forall_ge(A24_CS, 4)
    BOUNDS["up_A24_nb"] = nbA
    # direct grid corroboration far beyond nb
    for v in range(4, 2001):
        assert A24(v) > 0, v
        CHECKS[0] += 1
    assert pval(D_K_CS[0], 4) == 0
    for v in range(5, 2001):
        assert pval(D_K_CS[0], v) > 0, (0, v)
        CHECKS[0] += 1
    for k in range(1, 25):
        for v in range(4, 2001):
            assert pval(D_K_CS[k], v) > 0, (k, v)
            CHECKS[0] += 1
    # step identity D^k(t+1) = D^k(t) + D^{k+1}(t)
    for k in range(0, 24):
        for v in range(4, 25):
            for t in range(4, 30):
                assert dNum(t + 1, v, k) == dNum(t, v, k) + dNum(t, v, k + 1), (k, v, t)
                CHECKS[0] += 1
    # ascending corroboration: Num non-negative and increasing on [4, 300]
    # (v=4 seeds from EXACT EQUALITY Num(4,4) = 0 — third equality-seed
    # instance in the never-exit class; strictly increasing from t=5)
    for v in range(4, 41):
        prev = NumL23(4, v)
        if v == 4:
            assert prev == 0, v
        else:
            assert prev > 0, v
        for t in range(5, 301):
            cur = NumL23(t, v)
            assert cur > prev, (v, t)
            prev = cur
        CHECKS[0] += 1
    # V-level: V >= 34 on a grid
    for v in range(4, 26):
        w = v + 2
        for t in range(4, 81):
            assert V_raw(t, w) >= 34, (v, t)
            CHECKS[0] += 1
    # engine end-to-end
    for v in range(4, 21):
        w = v + 2
        for t in (4, 10, 50, 100):
            rows = profile_of(DEFS, t, w)
            assert B_of(rows, t) is not None and B_of(rows, t) < phi5(t, w), (v, t)
            CHECKS[0] += 1

@gate("G4_lemma_U23down_finite_classes")
def g4():
    for v in range(2, 4):
        e = E_TABLE[v]
        m = M_TABLE[v]
        BOUNDS[f"v{v}_m"] = m
        # (1) m(v) structure (zero fronts at a=23: v=2 KEEPS {0,1,2,3}
        # (second 4-level instance); v=3 KEEPS {0,1} (THIRD instance —
        # lifetime now 3); Num(4,v) = 0 for both seeds the single
        # crossing Num >= 0 on [4, e] from equality at t=4)
        assert dNum(4, v, 0) >= 0, (v, 0)
        k_lo = 1
        if dNum(4, v, 0) == 0:
            if dNum(4, v, 1) == 0:
                if dNum(4, v, 2) == 0:
                    if dNum(4, v, 3) == 0:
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
        for k in range(m + 1, 25):
            assert dNum(4, v, k) < 0, (v, k)
            CHECKS[0] += 1
        assert A24(v) < 0, v
        CHECKS[0] += 1
        # (2) D^k < 0 on [4, 400] for k > m (descending induction corroboration)
        for k in range(m + 1, 25):
            for t in range(4, 401):
                assert dNum(t, v, k) < 0, (v, k, t)
                CHECKS[0] += 1
        # (3) tail dominations
        cs_t = [pval(NUML23_TPOLY[k], v) for k in range(25)]
        nb_num = nb_per_term(cs_t, False)
        BOUNDS[f"v{v}_nbNum"] = nb_num
        assert nb_num <= 500000, (v, nb_num)
        cs_m = list(NUML23_TPOLY)
        for _ in range(m):
            cs_m = tpoly_delta(cs_m)
        cs_m_v = [pval(c, v) for c in cs_m]
        nb_m = nb_per_term(cs_m_v, False)
        BOUNDS[f"v{v}_nbDm"] = nb_m
        assert nb_m <= 500000, (v, nb_m)
        # (4) single crossings: Num >= 0 exactly on [4, e]; D^m + then -
        states = [1 if NumL23(t, v) >= 0 else 0 for t in range(4, nb_num + 1)]
        trans = [i for i in range(1, len(states)) if states[i] != states[i - 1]]
        assert len(trans) == 1 and states[0] == 1, (v, trans)
        assert trans[0] + 4 - 1 == e, (v, trans, e)
        assert NumL23(e, v) >= 0 and NumL23(e + 1, v) < 0, (v, e)
        CHECKS[0] += 4
        stm = [1 if tpoly_at(cs_m, t, v) >= 0 else 0 for t in range(4, nb_m + 1)]
        transm = [i for i in range(1, len(stm)) if stm[i] != stm[i - 1]]
        assert len(transm) == 1 and stm[0] == 1, (v, "Dm", transm)
        CHECKS[0] += 1
        # intermediate D^k (k < m) single crossing
        cs_k = list(NUML23_TPOLY)
        for k in range(0, m):
            stk = [1 if tpoly_at(cs_k, t, v) >= 0 else 0
                   for t in range(4, min(nb_num, 4000) + 1)]
            trk = [i for i in range(1, len(stk)) if stk[i] != stk[i - 1]]
            assert len(trk) == 1 and stk[0] == 1, (v, k, trk)
            CHECKS[0] += 1
            cs_k = tpoly_delta(cs_k)
        # (5) chain: H23 >= 0 for t >= nb_H; t0 = max(e+1, nb_H); C > 33 D* at t0
        hcs = H23_cs(v)
        nb_h = nb_per_term(hcs, True)
        BOUNDS[f"v{v}_nbH"] = nb_h
        t0 = max(e + 1, nb_h)
        n0 = t0 * (v + 1) - 23
        assert C(n0, t0 - 1) > 33 * Dstar(t0, v), (v, t0)
        BOUNDS[f"v{v}_t0"] = t0
        CHECKS[0] += 1
        # ratio step identities on a grid
        for t in range(t0, t0 + 40):
            n = t * (v + 1) - 23
            assert C(n + v + 1, t) >= C(n, t), (v, t)
            assert C(n, t) * t == C(n, t - 1) * (t * v - 22), (v, t)
            assert Dstar(t + 1, v) * t**23 <= Dstar(t, v) * (t + 1) * (t + 2)**22, (v, t)
            assert (t * v - 22) * t**22 >= (t + 1) * (t + 2)**22, (v, t)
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
        assert E_TABLE[v] == {2: 51, 3: 136}[v]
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
    # phase-boundary contrast: v=3 exits at 136; v=4 never exits
    assert below_fast(136, 3) and not below_fast(137, 3)
    CHECKS[0] += 2
    for t in (137, 1370, 13700):
        assert NumL23(t, 4) > 0, t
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
    (Same constructor as K8303 G6 / K8305-K8319 G2; independence check for a=23.)"""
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
    # A24 = A_a with a=23: structural form already asserted in G2; here the
    # v*(23) = 4 observation grid and the universal small-v closed values.
    for v in range(2, 4):
        assert A24(v) < 0, v
        CHECKS[0] += 1
    for v in range(4, 2001):
        assert A24(v) > 0, v
        CHECKS[0] += 1
    # universal closed values (general ladder lead lemma, K8303):
    # A_a(2) = -11*3^{a-4} - 2^{a-1}, A_a(3) = -10*4^{a-4} - 3^{a-1}
    assert A24(2) == -11 * 3**19 - 2**22, A24(2)
    assert A24(3) == -10 * 4**19 - 3**22, A24(3)
    CHECKS[0] += 2
    # v^{a-1} coefficient 0 and v^{a-2} coefficient a-7 (a=23: v^22 -> 0, v^21 -> 16)
    assert A24_CS[22] == 0 and A24_CS[21] == 16, A24_CS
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
