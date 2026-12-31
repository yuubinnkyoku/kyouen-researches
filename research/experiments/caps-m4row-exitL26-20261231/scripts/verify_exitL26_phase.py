#!/usr/bin/env python3
"""verify_exitL26_phase.py — CAPS cross-divisor m=4 row L(26)=(26,1), d=2 side:
the nineteenth finite-v PHASE-TRANSITION EXIT theorem EXITL26-P. L(26) exits
for v in [2,3] with e(v) = 58, 156 and NEVER EXITS for v >= 4 (below-Phi(5)
for every t >= 4). Nineteenth instance; the boundary REPEATS at v=4 for the
EIGHTH time — the 2-element finite class is maintained eight times in a row
(support 19 instances, a=8..26). THIRTEENTH CONSECUTIVE VSTAR-A HIT (v_A(a)
= 4 for all a >= 18, K8310). OBSERVATIONS AT a=26: (i) THE e(2) PARITY LAW
OF K8322 IS REFUTED: it predicted e(2)(26) = 59 (+3 at even a); the actual
value is e(2) = 58 (+2) — the interval-2 glitch fires at an EVEN a for the
first time, and the glitch gap SHRINKS to 1 (a=25 and a=26 both +2). The
e(2) sequence 12, 15, 18, 21, 23, 26, 29, 31, 34, 36, 39, 41, 44, 46, 49,
51, 54, 56, 58 for a=8..26 (increments +3,3,3,2,3,3,2,3,2,3,2,3,2,3,2,3,2,2)
kills the odd/even parity refinement of K8322; the surviving glitch years
are a=12, 15, 17, 19, 21, 23, 25, 26 with gaps 3,2,2,2,2,2,1 (grade:
observation; the base +3 law with interval-2 glitches survives, but the
next glitch point is genuinely uncertain — NO prediction is recorded for
e(2)(27)). (ii) THE m(2) SHIFTED a-5 RULE GETS A FOURTH SUPPORT POINT:
m(2) = 21 = a-5, and m(3) = 24 = a-2 continues for the SEVENTH time.
(iii) THE v=4 FRONT ADVANCES TO {0,1} ONE YEAR EARLY — the equality seed
DEEPENS IN t FOR THE FIRST TIME: d_0(4,4) = d_1(4,4) = 0 (Num(4,4) =
Num(5,4) = 0), refuting the lifetime(v) = v+1 law of K8322 (which
predicted the advance at a=27); the v=4 front {0} lived exactly 4
instances (a=22..25), the SAME lifetime as each v=3 front. New candidate:
lifetime(v) = min(v+1, 4) (v=2: 3, v=3: 4, v=4: 4; predicts the v=5 seed
{0} (alive since a=25) advances at a=29; grade: conjecture). v=5 KEEPS its
seed d_0(4,5) = 0 (second instance) with d_1(4,5) > 0; v=2 KEEPS the
5-level front {0,1,2,3,4} (second instance; the every-3 advance rule next
fires at a=28); v=3 KEEPS {0,1,2} (second instance). Num(4,2) = Num(4,3)
= 0 seeds both finite single crossings from equality at t=4. e(3) = 156
(previous 150, +6 — the +7 increment streak breaks). Final sequential
ratio e(3)/e(2) = 156/58 = 2.690 (second consecutive increase). A27(3) =
-176769149053603 < 0 < A27(4) = +6026657466204251 (sign flip stays at
v=4). Degenerate region tv <= 24 JUMPS from 14 to SEVENTEEN tracked
points (a-2 = 24 crosses the tv = 24 boundary, admitting (6,4), (8,3),
(12,2)): (4,2),(4,3),(4,4),(5,2),(5,3),(5,4),(6,2),(6,3),(6,4),(7,2),
(7,3),(8,2),(8,3),(9,2),(10,2),(11,2),(12,2).

THEOREM EXITL26-P (universal, hand proof + machine corroboration).
For q >= 4 (t = q-1 >= 4), w >= 4 (v = w-2 >= 2), N = t(w-1):
    V(L26) = 37 + 4C(N-4,t) + 2(t-1)C(N-4,t-1) - 2C(N-1,t) - (t-26)C(N-1,t-1)
             - 2C(N-26,t) - (t-1)C(N-26,t-1)            (raw, 3 base levels)
    V*D* = C(N-26,t-1)*NumL26 + 37*D*,  D* = t(tv)(tv-1)...(tv-24) > 0
    NumL26 = A27(v) t^27 + ... (degree 27 in t; closed form below)
    A27(v) = 2v^3(v+1)^22 - (v+1)^25 - v^25
           =            = 19*v**24 + 162*v**23 + 780*v**22 + 1980*v**21 - 462*v**20 - 27874*v**19 -
           139612*v**18 - 442035*v**17 - 1048135*v**16 - 1975468*v**15 -
           3046536*v**14 - 3907008*v**13 - 4205460*v**12 - 3817860*v**11 -
           2927672*v**10 - 1893749*v**9 - 1028907*v**8 - 466070*v**7 -
           174020*v**6 - 52668*v**5 - 12606*v**4 - 2298*v**3 - 300*v**2 -
           25*v - 1)
    A27 < 0 for v in [2,3], A27 > 0 for v >= 4.  D^27 NumL26 = 27!*A27(v).

  (a) Lemma U26-up (v >= 4): d_k(v) := D^k NumL26(4,v) > 0 for k = 2..27
      and d_0, d_1 >= 0 with equality ONLY at v=4 (d_0 = d_1 = 0 — the
      DEEPENED two-point seed Num(4,4) = Num(5,4) = 0, first t-deepening
      of an equality seed) and at v=5 (d_0 = 0, second widening instance);
      D^27 = 27!*A27(v) > 0. Ascending induction => NumL26 non-negative
      and strictly increasing from t=6 (v=4) / t=5 (v=5) => V >= 37 =>
      below for ALL t >= 4. NEVER EXIT.
  (b) Lemma U26-down (v in [2,3]): m(v) = 21 (v=2, shifted a-5 rule
      FOURTH support point), 24 (v=3, a-2 rule SEVENTH instance).
      Descending induction above m; single crossings below. NumL26 >= 0
      <=> [4, e_num(v)]. Zero fronts: v=2 KEEPS {0,1,2,3,4}, v=3 KEEPS
      {0,1,2}; both seed single crossings from equality at t=4.
  (c) Assembly: chain R(t) = C(N-26,t-1)/D*(t,v) non-decreasing from
      t0(v) = max(e+1, nb_H) via H26(t,v) = (tv-25)t^25 - (t+1)(t+2)^25
      >= 0; base C > 36 D* at t0 => NOT beyond; window scanned.
      below <=> [4,e(v)].
  (d) Lead structure: A27(v) = A_a(v), a=26 in the K8303 general ladder
      lead lemma (v^{a-2} coefficient a-7 = 19); hardcoded table
      cross-checked against build_NumL_a(26).

Gates: G1 engine regression; G2 Pascal identity + closed form (hardcoded ==
constructor) + D^27 constant + t^27 lead + t^0 zero; G3 U26-up (v >= 4,
with the d_0(4)=0 / d_0(5)=0 and NEW d_1(4)=0 equality-seed exceptions);
G4 U26-down (v in [2,3], v=2 keeps the 5-level front k_lo=5, 6-level branch
kept for L(27)+) + chain H26; G5 assembly + phase-boundary contrast; G6
lead structure (A27 sign grid, closed values A_a(2), A_a(3), v^{a-1}=0,
v^{a-2} = a-7 = 19).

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

DEFS = (1, 26)

def V_raw(t, w):
    """Raw 3-base-level closed form of V(L26)."""
    N = t * (w - 1)
    return (37 + 4 * C(N - 4, t) + 2 * (t - 1) * C(N - 4, t - 1)
            - 2 * C(N - 1, t) - (t - 26) * C(N - 1, t - 1)
            - 2 * C(N - 26, t) - (t - 1) * C(N - 26, t - 1))

# ------------------------------------------------ L(25) machinery ----------
NUML26_TPOLY = [
    [0],  # t^0
    [-403291461126605635584000000, 0],  # t^1
    [1554454559147562279567360000, 1533854374782719052349440000, 0],  # t^2
    [-2671674589068831403868160000, -5167330910764097397719040000, -2631123760085532856811520000, 0],  # t^3
    [2761307967193712729035776000, 8005559396489838274682880000, 7775102111350854628583424000, 2737112451415097813434368000, 0],  # t^4
    [-1945067308917524165279692800, -7533050964947174640131020800, -10895358436292013147198259200, -7112336596077775482867916800, -1951891575838725716602214400, 0],  # t^5
    [1000903392113435450162625024, 4854733546291462146140679168, 9361907867943661125487495680, 9027645988375404305132267520, 4469713840352426354087616000, 1020427218981760989381746688, 0],  # t^6
    [-393178529313073708272042624, -2291871106613499610604704128, -5532285379709781983000004480, -7091964433476990954732309120, -5140236626971658192739542400, -2063607554954779464230633088, -407881706221843224988814208, 0],  # t^7
    [121502371102392939781636800, 827155553276020905826496640, 2399556357286195422653084736, 3845790745499611133209543680, 3691946047660949279003837760, 2149162652463567644056095360, 729897709149203144772784320, 128255645639511698660358336, 0],  # t^8
    [-30180059720580991603896800, -234966722479883127938509536, -796229658946370046057903936, -1532913870701385900970450560, -1836607308136494463541685120, -1410134500625171500338920640, -687715714385159643150407616, -203438828791620680600629056, -32372911758953861247287520, 0],  # t^9
    [6121499916241722700424880, 53635916150410968179195456, 207914552968112034865845728, 467513674228797678714082400, 672254997721579104329171136, 642767944178443070589558880, 411585097849625325883313056, 173160305566493278714130208, 45575868349531294133788880, 6656349672278451855767376, 0],  # t^10
    [-1025860474208872152587880, -9988400291256198889468248, -43586592629810664026823032, -112116851691912958043447976, -188212556914264714736923920, -215712810055918674415937328, -171575522838998205724004208, -94325903602838576077310352, -34976065689790553334750216, -8323567173640659281113960, -1126987977464914755610728, 0],  # t^11
    [143271701777645411127300, 1534358391541650947922760, 7442214319518366715729556, 21552189988975475954691424, 41379728743129735062243656, 55327616785155591925611024, 52670389113237909686017576, 35866872629796060909153856, 17293810252639216589245524, 5744918167147506809271656, 1251813084070538697887124, 158346258597770906336916, 0],  # t^12
    [-16778377273555183648050, -195974935193815489861946, -1045758634529375301808920, -3366630522760533738345020, -7276603272883133659228770, -11122870783024970172383510, -12341015049058321481898592, -10040332996086799812651080, -5978213117938995589532470, -2569541381596214991508070, -774614355224499784754760, -156116968467496718403696, -18561694740346930608210, 0],  # t^13
    [1654339178844590073615, 20925431952612081682476, 121807306330615463563882, 431471461288151201295818, 1036707269811919830299483, 1783491213415886883304682, 2260818627038328470234550, 2141192930634931279338276, 1520088966051850465206309, 804192081082702543305888, 312096743603386235134542, 86268679886039002097074, 16216176768280091937869, 1821142433219627623131, 0],  # t^14
    [-137637641117332879365, -1873957372783493796313, -11814865769343753736854, -45659594954559634496502, -120715383639673206867503, -230824733873987302707735, -329169370000485835741316, -355886578980620224910208, -293699802234052510267059, -184840937717697809383671, -87987059863403547206470, -31150463258659648273278, -7962674724652336083129, -1405894165490881274922, -149736451646252276568, 0],  # t^15
    [9666373658466991050, 140927234678694547580, 956522643789313478426, 4004236991213473066598, 11550309941399168412928, 24299672165187262544246, 38504716221781339930400, 46804769474899518380012, 44049216122606023815486, 32173229632638103539816, 18172606709533851256682, 7861947735454538668670, 2560644939181671450836, 609633212774317733638, 101727368518070770388, 10310043603149156286, 0],  # t^16
    [-572253155704900800, -8893177711243891596, -64641799875302618594, -291348891218648146836, -910393217985937352394, -2089560409164577695346, -3642188668581136115442, -4917245869683247674288, -5198971726419841720922, -4325019668804521839438, -2829687033323011975542, -1448485762454746338596, -574170494647302155694, -173245033111477777086, -38649253622668426294, -6129267227002911046, -592830946143785250, 0],  # t^17
    [28460103232088385, 469580488555678456, 3638654207663422376, 17564405987589945352, 59094021288127010416, 146924817325260160186, 279351461196870051990, 414719136776837646468, 486708941126089633094, 454425293252967040862, 338120890766491766362, 200030755781399134592, 93512835554098088128, 34186536633241254262, 9611645981100867946, 2019894074686352436, 306048634887279933, 28320172989732921, 0],  # t^18
    [-1182329687817135, -20638680024402143, -169802757910099776, -873857300234207366, -3148899750192941272, -8429311842781041278, -17358657693017456816, -28102510512108884566, -36248444008481220230, -37536752656150191444, -31308068553548963176, -21025257631345059378, -11329068998011182704, -4865960543579096962, -1649177752390136672, -434141897148298658, -86347281892749955, -12566581638798924, -1114952298175848, 0],  # t^19
    [40681506808800, 748928470752000, 6519156389494936, 35623805310430172, 136858692440254796, 392374928539516780, 869874948495356980, 1524927994572135868, 2144062278481839716, 2438608764689382428, 2253552563056969460, 1693827956683408260, 1033680795028795628, 510030497196507716, 202149313069976668, 63765134414946580, 15779354535460780, 2983070893702196, 419430465703172, 35750042565336, 0],  # t^20
    [-1145254303050, -22172522142826, -203552527176108, -1176866069331348, -4800840406121386, -14673884627686350, -34837679851927568, -65732344571671184, -100039097559513684, -123954666814904068, -125699989650360840, -104538486631272408, -71258578507875044, -39703130121979324, -18000173613523728, -6600722929056080, -1942614771653666, -453289796551218, -81794011506988, -11188993873596, -917787044790, 0],  # t^21
    [25922927745, 526448555996, 5082647382890, 30992511801482, 133766532711119, 434125134736062, 1098679409370774, 2219527546659720, 3634463752913466, 4871961969306432, 5377893618493396, 4901985661609036, 3690491030336110, 2290545300679636, 1167938276016732, 487036473725736, 165283687046709, 45406953304020, 10011074706402, 1731907740794, 232726824407, 18399949821, 0],  # t^22
    [-460012995, -9776689143, -99010271558, -634918930338, -2890130810259, -9923434479959, -26662957481160, -57406654121652, -100614345301734, -145042094123982, -173078851197252, -171533573008252, -141301334725278, -96615281216454, -54665383942312, -25487421851232, -9750075828471, -3050832799707, -780008787558, -162550101714, -27110710319, -3634407106, -277362648, 0],  # t^23
    [6160050, 136721020, 1448980346, 9746447326, 46655434980, 168937494110, 480170966660, 1097364108984, 2049144315504, 3160182025440, 4052435474780, 4337031795460, 3878207418176, 2894313778356, 1797212853040, 924240326680, 391548025770, 136057051284, 38767097754, 9120156430, 1790248460, 290525950, 40062996, 2955126, 0],  # t^24
    [-58500, -1353296, -14977242, -105423836, -529320770, -2015411090, -6040232814, -14599517768, -28928013114, -47508335490, -65127698020, -74822559816, -72135242452, -58296077476, -39357840700, -22073509920, -10205665624, -3856228068, -1182585954, -294939260, -61258890, -11122826, -1801142, -277806, -19830, 0],  # t^25
    [351, 8448, 97444, 716228, 3762926, 15026286, 47347454, 120642896, 252733877, 440205414, 642162114, 787833176, 814020724, 707484988, 515163036, 312028336, 155454409, 62659036, 19948632, 4849284, 864094, 113366, 15014, 3168, 911, 63, 0],  # t^26
    [-1, -25, -300, -2298, -12606, -52668, -174020, -466070, -1028907, -1893749, -2927672, -3817860, -4205460, -3907008, -3046536, -1975468, -1048135, -442035, -139612, -27874, -462, 1980, 780, 162, 19, 0],  # t^27
]

A27_CS = [-1, -25, -300, -2298, -12606, -52668, -174020, -466070, -1028907, -1893749, -2927672, -3817860, -4205460, -3907008, -3046536, -1975468, -1048135, -442035, -139612, -27874, -462, 1980, 780, 162, 19, 0]   # v^0..v^25 (v^25 coeff 0)

def A27(v):
    return (19*v**24 + 162*v**23 + 780*v**22 + 1980*v**21 - 462*v**20 - 27874*v**19 -
            139612*v**18 - 442035*v**17 - 1048135*v**16 - 1975468*v**15 -
            3046536*v**14 - 3907008*v**13 - 4205460*v**12 - 3817860*v**11 -
            2927672*v**10 - 1893749*v**9 - 1028907*v**8 - 466070*v**7 -
            174020*v**6 - 52668*v**5 - 12606*v**4 - 2298*v**3 - 300*v**2 -
            25*v - 1)

def pval(cs, x):
    r = 0
    for c in reversed(cs):
        r = r * x + c
    return r

def NumL26(t, v):
    r = 0
    for k in range(27, -1, -1):
        r = r * t + pval(NUML26_TPOLY[k], v)
    return r

def Dstar(t, v):
    p = t
    for i in range(25):
        p *= (t * v - i)
    return p

def dNum(t, v, k):
    """D^k NumL26 at t via binomial sum (k <= 27)."""
    s = 0
    for j in range(k + 1):
        if (k - j) % 2 == 0:
            s += comb(k, j) * NumL26(t + j, v)
        else:
            s -= comb(k, j) * NumL26(t + j, v)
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

# D_K_CS[k] = d_k(v) = D^k NumL26(4, v) as v-polynomial, k = 0..27.
def _build_dk():
    cs = list(NUML26_TPOLY)
    res = []
    for k in range(28):
        val = [0]
        for j, c in enumerate(cs):
            if any(x != 0 for x in c):
                val = vadd(val, vscale(c, 4**j))
        res.append(val)
        cs = tpoly_delta(cs)
    return res
D_K_CS = _build_dk()

E_TABLE = {2: 58, 3: 156}
M_TABLE = {2: 21, 3: 24}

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

# below(t, v) via the Pascal form: V >= 1 <=> C*Num + 36 D* >= 0
def below_fast(t, v):
    N = t * (v + 1)
    return C(N - 26, t - 1) * NumL26(t, v) + 36 * Dstar(t, v) >= 0

# H26(t, v) = (tv-25)t^25 - (t+1)(t+2)^25 as t-poly at fixed v (ascending)
def H26_cs(v):
    h = [0]*27
    b25 = [comb(25, j) * 2**(25 - j) for j in range(26)]   # (t+2)^25
    for j in range(26):
        h[j + 1] += b25[j]
        h[j] += b25[j]
    cs = [0]*27
    cs[26] += v
    cs[25] += -25
    for j in range(27):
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
    for t in range(4, 38):
        for w in range(4, 27):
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

@gate("G2_lemma_P_L26")
def g2():
    # hardcoded table == independent constructor (build_NumL_a(26), K8303 G6)
    built = build_NumL_a(26)
    assert len(built) == len(NUML26_TPOLY), (len(built), len(NUML26_TPOLY))
    for k in range(len(NUML26_TPOLY)):
        assert built[k] == NUML26_TPOLY[k], (k, built[k], NUML26_TPOLY[k])
        CHECKS[0] += 1
    # Pascal identity on grid
    for t in range(26, 41):
        for w in range(4, 16):
            v = w - 2
            N = t * (w - 1)
            V = V_raw(t, w)
            Ds = Dstar(t, v)
            assert Ds > 0, (t, w)
            n = N - 26
            assert n - t + 1 == t * v - 25, (t, w)
            lhs = V * Ds
            rhs = C(n, t - 1) * NumL26(t, v) + 37 * Ds
            assert lhs == rhs, (t, w)
            CHECKS[0] += 2
    # t^27 lead: A27(v) and its structural form
    for v in range(1, 15):
        assert pval(NUML26_TPOLY[27], v) == A27(v), v
        assert A27(v) == 2*v**3*(v+1)**22 - (v+1)**25 - v**25, v
        CHECKS[0] += 2
    # D^27 constant
    for v in range(1, 15):
        assert dNum(4, v, 27) == 10888869450418352160768000000 * A27(v), v
        assert dNum(9, v, 27) == dNum(4, v, 27), v
        CHECKS[0] += 2
    # t^0 coefficient zero
    for v in range(2, 5):
        assert NumL26(0, v) == 0, v
        CHECKS[0] += 1

@gate("G3_lemma_U26up_never_exit")
def g3():
    # d_k identities: symbolic v-polys match binomial-sum evaluation
    for k in range(0, 28):
        for v in range(2, 41):
            assert pval(D_K_CS[k], v) == dNum(4, v, k), (k, v)
            CHECKS[0] += 1
    # universal positivity for v >= 4 (sound dominance bound + grid); d_0
    # EXCEPTION at a=26: the equality seed KEEPS the widened two-value
    # pattern (d_0(4) = 0 at v=4, SIXTH instance; d_0(5) = 0 at v=5, second
    # instance) AND DEEPENS IN t FOR THE FIRST TIME: d_1(4) = 0 at v=4
    # (Num(5,4) = 0 — the v=4 front ADVANCES to {0,1} one year early,
    # killing the lifetime(v) = v+1 law of K8322) — d_0 positivity starts
    # from v = 6, d_1 positivity from v = 5
    assert pval(D_K_CS[0], 4) == 0, "d0(4) must be 0 (v=4 equality seed)"
    assert pval(D_K_CS[0], 5) == 0, "d0(5) must be 0 (v=5 equality seed)"
    assert pval(D_K_CS[1], 4) == 0, "d1(4) must be 0 (v=4 front {0,1}, first t-deepening)"
    CHECKS[0] += 3
    nb = positive_forall_ge(D_K_CS[0], 6)
    BOUNDS["up_d0_nb"] = nb
    assert nb <= 4000, (0, nb)
    CHECKS[0] += 1
    for k in range(1, 28):
        nb = positive_forall_ge(D_K_CS[k], 5 if k == 1 else 4)
        BOUNDS[f"up_d{k}_nb"] = nb
        assert nb <= 4000, (k, nb)
        CHECKS[0] += 1
    # D^27 > 0 for v >= 4
    nbA = positive_forall_ge(A27_CS, 4)
    BOUNDS["up_A27_nb"] = nbA
    # direct grid corroboration far beyond nb
    for v in range(4, 2001):
        assert A27(v) > 0, v
        CHECKS[0] += 1
    assert pval(D_K_CS[0], 4) == 0
    assert pval(D_K_CS[0], 5) == 0
    assert pval(D_K_CS[1], 4) == 0
    for v in range(6, 2001):
        assert pval(D_K_CS[0], v) > 0, (0, v)
        CHECKS[0] += 1
    for k in range(1, 28):
        for v in range(5 if k == 1 else 4, 2001):
            assert pval(D_K_CS[k], v) > 0, (k, v)
            CHECKS[0] += 1
    # step identity D^k(t+1) = D^k(t) + D^{k+1}(t)
    for k in range(0, 27):
        for v in range(4, 25):
            for t in range(4, 30):
                assert dNum(t + 1, v, k) == dNum(t, v, k) + dNum(t, v, k + 1), (k, v, t)
                CHECKS[0] += 1
    # ascending corroboration: Num non-negative and increasing on [4, 300]
    # (v=4 seeds from the DEEPENED two-point equality Num(4,4) = Num(5,4)
    # = 0 — first t-deepening of an equality seed: flat at t=5, strictly
    # increasing from t=6; v=5 seeds from equality Num(4,5) = 0, strictly
    # increasing from t=5)
    for v in range(4, 41):
        prev = NumL26(4, v)
        if v in (4, 5):
            assert prev == 0, v
        else:
            assert prev > 0, v
        if v == 4:
            assert NumL26(5, v) == 0, v
            prev = NumL26(5, v)
            lo = 6
        else:
            lo = 5
        for t in range(lo, 301):
            cur = NumL26(t, v)
            assert cur > prev, (v, t)
            prev = cur
        CHECKS[0] += 1
    # V-level: V >= 35 on a grid
    for v in range(4, 26):
        w = v + 2
        for t in range(4, 81):
            assert V_raw(t, w) >= 37, (v, t)
            CHECKS[0] += 1
    # engine end-to-end
    for v in range(4, 21):
        w = v + 2
        for t in (4, 10, 50, 100):
            rows = profile_of(DEFS, t, w)
            assert B_of(rows, t) is not None and B_of(rows, t) < phi5(t, w), (v, t)
            CHECKS[0] += 1

@gate("G4_lemma_U26down_finite_classes")
def g4():
    for v in range(2, 4):
        e = E_TABLE[v]
        m = M_TABLE[v]
        BOUNDS[f"v{v}_m"] = m
        # (1) m(v) structure (zero fronts at a=26: v=2 KEEPS the 5-level
        # front {0,1,2,3,4} (second 5-level instance; the every-3 advance
        # rule next fires at a=28); v=3 KEEPS {0,1,2} (second 3-level
        # instance, lifetime 4 so far); Num(4,v) = 0 for both seeds the
        # single crossing Num >= 0 on [4, e] from equality at t=4)
        assert dNum(4, v, 0) >= 0, (v, 0)
        k_lo = 1
        if dNum(4, v, 0) == 0:
            if dNum(4, v, 1) == 0:
                if dNum(4, v, 2) == 0:
                    if dNum(4, v, 3) == 0:
                        if dNum(4, v, 4) == 0:
                            if dNum(4, v, 5) == 0:
                                assert v == 2, (v, 5)
                                k_lo = 6
                            else:
                                assert v == 2, (v, 4)
                                k_lo = 5
                        else:
                            assert v in (2, 3), (v, 3)
                            k_lo = 4
                    else:
                        assert v in (2, 3), (v, 2)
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
        for k in range(m + 1, 28):
            assert dNum(4, v, k) < 0, (v, k)
            CHECKS[0] += 1
        assert A27(v) < 0, v
        CHECKS[0] += 1
        # (2) D^k < 0 on [4, 400] for k > m (descending induction corroboration)
        for k in range(m + 1, 28):
            for t in range(4, 401):
                assert dNum(t, v, k) < 0, (v, k, t)
                CHECKS[0] += 1
        # (3) tail dominations
        cs_t = [pval(NUML26_TPOLY[k], v) for k in range(28)]
        nb_num = nb_per_term(cs_t, False)
        BOUNDS[f"v{v}_nbNum"] = nb_num
        assert nb_num <= 500000, (v, nb_num)
        cs_m = list(NUML26_TPOLY)
        for _ in range(m):
            cs_m = tpoly_delta(cs_m)
        cs_m_v = [pval(c, v) for c in cs_m]
        nb_m = nb_per_term(cs_m_v, False)
        BOUNDS[f"v{v}_nbDm"] = nb_m
        assert nb_m <= 500000, (v, nb_m)
        # (4) single crossings: Num >= 0 exactly on [4, e]; D^m + then -
        states = [1 if NumL26(t, v) >= 0 else 0 for t in range(4, nb_num + 1)]
        trans = [i for i in range(1, len(states)) if states[i] != states[i - 1]]
        assert len(trans) == 1 and states[0] == 1, (v, trans)
        assert trans[0] + 4 - 1 == e, (v, trans, e)
        assert NumL26(e, v) >= 0 and NumL26(e + 1, v) < 0, (v, e)
        CHECKS[0] += 4
        stm = [1 if tpoly_at(cs_m, t, v) >= 0 else 0 for t in range(4, nb_m + 1)]
        transm = [i for i in range(1, len(stm)) if stm[i] != stm[i - 1]]
        assert len(transm) == 1 and stm[0] == 1, (v, "Dm", transm)
        CHECKS[0] += 1
        # intermediate D^k (k < m) single crossing
        cs_k = list(NUML26_TPOLY)
        for k in range(0, m):
            stk = [1 if tpoly_at(cs_k, t, v) >= 0 else 0
                   for t in range(4, min(nb_num, 4000) + 1)]
            trk = [i for i in range(1, len(stk)) if stk[i] != stk[i - 1]]
            assert len(trk) == 1 and stk[0] == 1, (v, k, trk)
            CHECKS[0] += 1
            cs_k = tpoly_delta(cs_k)
        # (5) chain: H26 >= 0 for t >= nb_H; t0 = max(e+1, nb_H); C > 34 D* at t0
        hcs = H26_cs(v)
        nb_h = nb_per_term(hcs, True)
        BOUNDS[f"v{v}_nbH"] = nb_h
        t0 = max(e + 1, nb_h)
        n0 = t0 * (v + 1) - 26
        assert C(n0, t0 - 1) > 36 * Dstar(t0, v), (v, t0)
        BOUNDS[f"v{v}_t0"] = t0
        CHECKS[0] += 1
        # ratio step identities on a grid
        for t in range(t0, t0 + 40):
            n = t * (v + 1) - 26
            assert C(n + v + 1, t) >= C(n, t), (v, t)
            assert C(n, t) * t == C(n, t - 1) * (t * v - 25), (v, t)
            assert Dstar(t + 1, v) * t**26 <= Dstar(t, v) * (t + 1) * (t + 2)**25, (v, t)
            assert (t * v - 25) * t**25 >= (t + 1) * (t + 2)**25, (v, t)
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
        assert E_TABLE[v] == {2: 58, 3: 156}[v]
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
    assert below_fast(156, 3) and not below_fast(157, 3)
    CHECKS[0] += 2
    for t in (157, 1570, 15700):
        assert NumL26(t, 4) > 0, t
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
    (Same constructor as K8303 G6 / K8305-K8322 G2; independence check for a=26.)"""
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
    # A27 = A_a with a=26: structural form already asserted in G2; here the
    # v*(26) = 4 observation grid and the universal small-v closed values.
    for v in range(2, 4):
        assert A27(v) < 0, v
        CHECKS[0] += 1
    for v in range(4, 2001):
        assert A27(v) > 0, v
        CHECKS[0] += 1
    # universal closed values (general ladder lead lemma, K8303):
    # A_a(2) = -11*3^{a-4} - 2^{a-1}, A_a(3) = -10*4^{a-4} - 3^{a-1}
    assert A27(2) == -11 * 3**22 - 2**25, A27(2)
    assert A27(3) == -10 * 4**22 - 3**25, A27(3)
    CHECKS[0] += 2
    # v^{a-1} coefficient 0 and v^{a-2} coefficient a-7 (a=26: v^25 -> 0, v^24 -> 19)
    assert A27_CS[25] == 0 and A27_CS[24] == 19, A27_CS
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
