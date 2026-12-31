#!/usr/bin/env python3
"""verify_exitL27_phase.py — CAPS cross-divisor m=4 row L(27)=(27,1), d=2 side:
the twentieth finite-v PHASE-TRANSITION EXIT theorem EXITL27-P. L(27) exits
for v in [2,3] with e(v) = 61, 163 and NEVER EXITS for v >= 4 (below-Phi(5)
for every t >= 4). Twentieth instance; the boundary REPEATS at v=4 for the
NINTH time — the 2-element finite class is maintained nine times in a row
(support 20 instances, a=8..27). FOURTEENTH CONSECUTIVE VSTAR-A HIT (v_A(a)
= 4 for all a >= 18, K8310). OBSERVATIONS AT a=27: (i) e(2) = 61 IS A
GLITCH-FREE YEAR (+3, the base increment RETURNS after the a=25, 26
consecutive glitches) — the K8323 prediction stop was correct: no parity
or interval law survived a=26 to make a prediction, and the actual +3
confirms the base law with glitches as deviations. The e(2) sequence 12,
15, 18, 21, 23, 26, 29, 31, 34, 36, 39, 41, 44, 46, 49, 51, 54, 56, 58,
61 for a=8..27 (increments +3,3,3,2,3,3,2,3,2,3,2,3,2,3,2,3,2,2,3) has
surviving glitch years a = 12, 15, 17, 19, 21, 23, 25, 26 with gaps 3,2,2,
2,2,2,1, then a=27 clean. NO prediction is recorded for e(2)(28) (grade:
observation; the glitch cluster 25, 26 vs the every-2 chain 15..25 leaves
the next glitch point genuinely uncertain). (ii) THE m(2) SHIFTED a-5
RULE GETS A FIFTH SUPPORT POINT: m(2) = 22 = a-5, and m(3) = 25 = a-2
continues for the EIGHTH time. (iii) THE DEEPENED v=4 FRONT {0,1} IS KEPT
(SECOND deepened instance): d_0(4,4) = d_1(4,4) = 0 (Num(4,4) = Num(5,4) =
0) with d_2(4,4) > 0 — no further t-deepening at a=27; the v=5 seed {0}
is kept (THIRD instance, d_1(4,5) > 0), consistent with the lifetime(v) =
min(v+1, 4) conjecture of K8323 (v=5 advance predicted at a=29); v=2
KEEPS the 5-level front {0,1,2,3,4} (third instance; the every-3 advance
rule fires next at a=28); v=3 KEEPS {0,1,2} (third instance). Num(4,2) =
Num(4,3) = 0 seeds both finite single crossings from equality at t=4.
e(3) = 163 (previous 156, +7 — the +7 increment returns after the +6 at
a=26). Final sequential ratio e(3)/e(2) = 163/61 = 2.672 (the increase
streak 2.648 -> 2.679 -> 2.690 REVERSES to a decrease). A28(3) =
-706229307604969 < 0 < A28(4) = +31259187237863879 (sign flip stays at
v=4). Degenerate region tv <= 25: the ALL-v tracked set (K8323 lesson)
is TWENTY points — (4,2),(4,3),(4,4),(4,5),(4,6),(5,2),(5,3),(5,4),(5,5),
(6,2),(6,3),(6,4),(7,2),(7,3),(8,2),(8,3),(9,2),(10,2),(11,2),(12,2) —
of which the legacy v in {2,3,4} subset KEEPS SEVENTEEN points (no growth:
a-2 = 25 admits no new v <= 4 point); the growth vs L(26) is exactly the
new (5,5) (tv = 25); at L(26) the all-v set was 19 (the unlisted (4,5),
(4,6) existed already and were covered by the G3 V-raw/engine grids).

THEOREM EXITL27-P (universal, hand proof + machine corroboration).
For q >= 4 (t = q-1 >= 4), w >= 4 (v = w-2 >= 2), N = t(w-1):
    V(L27) = 38 + 4C(N-4,t) + 2(t-1)C(N-4,t-1) - 2C(N-1,t) - (t-27)C(N-1,t-1)
             - 2C(N-27,t) - (t-1)C(N-27,t-1)            (raw, 3 base levels)
    V*D* = C(N-27,t-1)*NumL27 + 38*D*,  D* = t(tv)(tv-1)...(tv-25) > 0
    NumL27 = A28(v) t^28 + ... (degree 28 in t; closed form below)
    A28(v) = 2v^3(v+1)^23 - (v+1)^26 - v^26
           =            = 20*v**25 + 181*v**24 + 942*v**23 + 2760*v**22 + 1518*v**21 - 28336*v**20 -
           167486*v**19 - 581647*v**18 - 1490170*v**17 - 3023603*v**16 -
           5022004*v**15 - 6953544*v**14 - 8112468*v**13 - 8023320*v**12 -
           6745532*v**11 - 4821421*v**10 - 2922656*v**9 - 1494977*v**8 -
           640090*v**7 - 226688*v**6 - 65274*v**5 - 14904*v**4 - 2598*v**3 -
           325*v**2 - 26*v - 1)
    A28 < 0 for v in [2,3], A28 > 0 for v >= 4.  D^28 NumL27 = 28!*A28(v).

  (a) Lemma U27-up (v >= 4): d_k(v) := D^k NumL27(4,v) > 0 for k = 2..28
      and d_0, d_1 >= 0 with equality ONLY at v=4 (d_0 = d_1 = 0 — the
      KEPT deepened two-point seed Num(4,4) = Num(5,4) = 0) and at v=5
      (d_0 = 0, third seed instance); D^28 = 28!*A28(v) > 0.
      Ascending induction => NumL27 non-negative and strictly increasing
      from t=6 (v=4) / t=5 (v=5) => V >= 38 => below for ALL t >= 4.
      NEVER EXIT.
  (b) Lemma U27-down (v in [2,3]): m(v) = 22 (v=2, shifted a-5 rule FIFTH
      support point), 25 (v=3, a-2 rule EIGHTH instance). Descending
      induction above m; single crossings below. NumL27 >= 0 <=> [4,
      e_num(v)]. Zero fronts: v=2 KEEPS {0,1,2,3,4}, v=3 KEEPS {0,1,2};
      both seed single crossings from equality at t=4.
  (c) Assembly: chain R(t) = C(N-27,t-1)/D*(t,v) non-decreasing from
      t0(v) = max(e+1, nb_H) via H27(t,v) = (tv-26)t^26 - (t+1)(t+2)^26
      >= 0; base C > 37 D* at t0 => NOT beyond; window scanned.
      below <=> [4,e(v)].
  (d) Lead structure: A28(v) = A_a(v), a=27 in the K8303 general ladder
      lead lemma (v^{a-2} coefficient a-7 = 20); hardcoded table
      cross-checked against build_NumL_a(27).

Gates: G1 engine regression; G2 Pascal identity + closed form (hardcoded ==
constructor) + D^28 constant + t^28 lead + t^0 zero; G3 U27-up (v >= 4,
with the d_0(4)=0 / d_0(5)=0 and d_1(4)=0 equality-seed exceptions, second
deepened instance); G4 U27-down (v in [2,3], v=2 keeps the 5-level front
k_lo=5, 6-level branch kept for L(28)+) + chain H27; G5 assembly +
phase-boundary contrast; G6 lead structure (A28 sign grid, closed values
A_a(2), A_a(3), v^{a-1}=0, v^{a-2} = a-7 = 20).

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

DEFS = (1, 27)

def V_raw(t, w):
    """Raw 3-base-level closed form of V(L27)."""
    N = t * (w - 1)
    return (38 + 4 * C(N - 4, t) + 2 * (t - 1) * C(N - 4, t - 1)
            - 2 * C(N - 1, t) - (t - 27) * C(N - 1, t - 1)
            - 2 * C(N - 27, t) - (t - 1) * C(N - 27, t - 1))

# ------------------------------------------------ L(27) machinery ----------
NUML27_TPOLY = [
    [0],  # t^0
    [10888869450418352160768000000, 0],  # t^1
    [-42373564558110787183902720000, -41868361736309792008765440000, 0],  # t^2
    [73689668464006010184007680000, 142781020895131010001469440000, 72730784196482408421949440000, 0],  # t^3
    [-77226989703299075087834112000, -224266853261748128891010048000, -218230347893120191347674112000, -76754390311795212960519168000, 0],  # t^4
    [55278125307966865191587481600, 214406461687980188308243968000, 310728041917721781003532800000, 203205384305711655462263808000, 55632103231933841298598656000, 0],  # t^5
    [-28969458895980281319670568448, -140705707438009891855881497088, -271847047888908731551630417920, -262731599155891376967412085760, -130273431858828486330325009920, -29622973448761194275662284288, 0],  # t^6
    [11616723683566425573507775872, 67803356886234329721657867264, 163953739226385560453708930688, 210644199712982304419100652800, 153037253508277910631410494080, 61497653657324039742333353472, 12088747107262994575157923968, 0],  # t^7
    [-3673742549077683082376236224, -25041610618819867448837116992, -72764171568914614317999284544, -116867392184760415293537737280, -112475381288217083293928921280, -65630945435773020177460665024, -22296698868589496660067777216, -3891026890222420634252290944, 0],  # t^8
    [936363983558079713086850400, 7299233186620023104840555776, 24773724715344105290894194112, 47791191085374375510912563776, 57402130985150085876569970560, 44194689060731511461690090560, 21603386893711610089790828096, 6388009560805389372590998912, 1008274424793859651798516256, 0],  # t^9
    [-195460557459107504515368560, -1714774101357324796505312112, -6657348755581868097723698080, -14998705052560800300430186816, -21619460109045394137324120096, -20730017346847642859462671520, -13313268752064894323291157632, -5613199574725252037888880960, -1475586013073508368331675376, -213528023067501607796891296, 0],  # t^10
    [33819732719881270820297640, 329714428381402583531673584, 1440965598832999514608894616, 3713569628091711281020121104, 6248725851305122518246730256, 7182072842854543492185246304, 5730747335425884897340436144, 3160322153994986240918058016, 1174131701284450543768591304, 278835131886636794526412256, 37371245385297661147869944, 0],  # t^11
    [-4894196422205298253024980, -52483567665102095210448188, -254952508826314895137261236, -739700214828397489728252532, -1423482017514173770070715952, -1908634929605500959159560472, -1822909976060374711917211112, -1245719776403157351111323816, -602580866654560253568448692, -200513230111077480119935852, -43560667304134343410490212, -5450011486007375542425544, 0],  # t^12
    [596287888163635369624650, 6974318935641161299237256, 37273670108878417631455536, 120218040900449860269962500, 260428900577476502062667850, 399190460687590256919081540, 444367617774674849831790192, 362874394441946471173355112, 216899520699258978732028350, 93538047341470453580298000, 28237569010930013884703840, 5668511159050236057222136, 666166365684097752874526, 0],  # t^13
    [-61445535102359115635655, -778320952560264468211367, -4537761990269070870073768, -16103788155931393034899098, -38780475323627464887995073, -66899380127894150222276517, -85084016165977148446703742, -80891210272550651123668188, -57669993754546894922290089, -30639601120559358609628353, -11931812075658309650814812, -3301740511151063368787050, -617544126650632198606495, -68512835355187066866616, 0],  # t^14
    [5370555489012577816470, 73229589799470170771339, 462444273627842434426777, 1790528337804026329857612, 4744553984490024622394744, 9097192121468377008494005, 13016039296742197719546543, 14127434995484072039218914, 11710802591047497648221214, 7405695985311596476976373, 3541727659893031218053015, 1258377569581285260425704, 321908653908220368345012, 56489512589504814806352, 5940973510924438441994, 0],  # t^15
    [-398629729895941637715, -5820698720423889778508, -39573381114788432032493, -165982822510056168892654, -479877637114418662883383, -1012359713904905709848784, -1609496925801415266844701, -1964183069820728625938586, -1857069114894664441786653, -1363424910560968301891196, -774343892125357863387023, -336742764287688643648418, -110088106416637923005893, -26220010711214273386024, -4343045403345838017328, -434486257782170265004, 0],  # t^16
    [25117208862499312650, 390972279320781132926, 2846807053910464205450, 12856292573882382810760, 40266271343629932097770, 92678154528984457730570, 162083897040962987082538, 219704454409709362993900, 233392148598343500235470, 195219533245425760332690, 128500302479455111766990, 66194786052930801423248, 26392526278848985623550, 7995110780049155836710, 1783665354097285468670, 280369516691821679570, 26760123911116181186, 0],  # t^17
    [-1340675942971287195, -22158345324341934797, -172010561025359512326, -832018116969109446382, -2805921708388258126346, -6996109996407442138956, -13347109306464661015288, -19895624182119817509378, -23462515174953488495004, -22030914129373575262122, -16499341949713974651872, -9831194683694461666290, -4630101100308761711998, -1704000525915422899892, -481149952440588871776, -101073893919704347486, -15151783262517748099, -1383270167066148196, 0],  # t^18
    [60383004803151030, 1055928206802930989, 8704002844117716663, 44888131026601541404, 162147749625453861940, 435311147290911456510, 899550146865221383532, 1462362331273631201414, 1895624004602941198872, 1974574672860630755200, 1658292348891234043130, 1122434804947954949022, 610048153608425267164, 264344547085613076082, 90294733021206108780, 23884010406901767650, 4746167894699288354, 681800091506759038, 59670405813876374, 0],  # t^19
    [-2280730371654735, -42066098581138478, -366896041725675055, -2009299376313218814, -7738764574264682134, -22253004296174145230, -49508488839414141174, -87159155829083688350, -123171363408740659012, -140947100782538681202, -131195264085163686980, -99447642706285358914, -61279887065186742810, -30559593111435841882, -12244064996961353402, -3898894664717955210, -970172777060756093, -183139357752243640, -25335292224664444, -2129847878819584, 0],  # t^20
    [71603372991150, 1389000639335276, 12778048884405244, 74047069408017156, 302853105408118254, 928510644014103876, 2212419609971208528, 4192624015503379632, 6414274494156539868, 7997849293099005912, 8171953662670039528, 6857738084893738328, 4724499477472163532, 2664772788969201768, 1224574381004319312, 455289266354868528, 135601230111679926, 31853550044971644, 5734552751186556, 768169618015404, 62140142343026, 0],  # t^21
    [-1845173352165, -37549820384417, -363317696100524, -2220701397246838, -9610785048495653, -31289484193628353, -79483910874408722, -161292058674940072, -265542556273765034, -358284301728472834, -398623321928598624, -366833534865973604, -279369358079974162, -175790943014354954, -91084016950126684, -38670526610603624, -13368219220607185, -3731634076663229, -829849244325508, -143041512953878, -18679506150613, -1456364067136, 0],  # t^22
    [38343278610, 816685687349, 8289626001239, 53291471385460, 243267440637760, 838014946136445, 2260364388212931, 4889232419412726, 8617062632829420, 12506339833416330, 15047371282093150, 15064260065405824, 12563776957967144, 8721853306616450, 5026881914607630, 2396100174093780, 940145081908626, 302126275353441, 79063251545355, 16677705104060, 2764499192840, 355264023884, 26734967654, 0],  # t^23
    [-626334345, -13933129808, -148018942347, -998246280922, -4792638292827, -17413219659528, -49692675661629, -114111257814246, -214319110382190, -332855103346656, -430531771428814, -465704118971364, -421997168690006, -320216277942288, -203042130597306, -107203413042924, -46927925727573, -16960230528912, -5046065651319, -1234230199202, -247116720543, -39618474280, -5087498800, -370030924, 0],  # t^24
    [7739550, 179470766, 1991255658, 14054851408, 70785843326, 270480101430, 814028379934, 1977369621612, 3941661818952, 6521032047684, 9020671124740, 10480878249456, 10248948643388, 8434243634908, 5829563965596, 3371853421640, 1624160712174, 648114090822, 213445249842, 58042158944, 13124757030, 2488371886, 389769638, 51559978, 3629006, 0],  # t^25
    [-67977, -1640219, -18969382, -139830306, -737020832, -2954063926, -9348839808, -23945191578, -50478244509, -88598773593, -130479583234, -161998467812, -169947646392, -150651234916, -112612704512, -70691422116, -37038074403, -16070661453, -5726204154, -1665768698, -397313224, -79769382, -14121632, -2224066, -329497, -22468, 0],  # t^26
    [378, 9475, 114017, 876020, 4821860, 20224360, 67128490, 180765970, 401690630, 745301315, 1163798735, 1536985810, 1720853560, 1633488520, 1311515660, 886279700, 500045990, 232730905, 87799855, 26180440, 5955620, 991760, 123050, 16570, 3610, 998, 66, 0],  # t^27
    [-1, -26, -325, -2598, -14904, -65274, -226688, -640090, -1494977, -2922656, -4821421, -6745532, -8023320, -8112468, -6953544, -5022004, -3023603, -1490170, -581647, -167486, -28336, 1518, 2760, 942, 181, 20, 0],  # t^28
]

A28_CS = [-1, -26, -325, -2598, -14904, -65274, -226688, -640090, -1494977, -2922656, -4821421, -6745532, -8023320, -8112468, -6953544, -5022004, -3023603, -1490170, -581647, -167486, -28336, 1518, 2760, 942, 181, 20, 0]   # v^0..v^26 (v^26 coeff 0)

def A28(v):
    return (20*v**25 + 181*v**24 + 942*v**23 + 2760*v**22 + 1518*v**21 - 28336*v**20 -
            167486*v**19 - 581647*v**18 - 1490170*v**17 - 3023603*v**16 -
            5022004*v**15 - 6953544*v**14 - 8112468*v**13 - 8023320*v**12 -
            6745532*v**11 - 4821421*v**10 - 2922656*v**9 - 1494977*v**8 -
            640090*v**7 - 226688*v**6 - 65274*v**5 - 14904*v**4 - 2598*v**3 -
            325*v**2 - 26*v - 1)

def pval(cs, x):
    r = 0
    for c in reversed(cs):
        r = r * x + c
    return r

def NumL27(t, v):
    r = 0
    for k in range(28, -1, -1):
        r = r * t + pval(NUML27_TPOLY[k], v)
    return r

def Dstar(t, v):
    p = t
    for i in range(26):
        p *= (t * v - i)
    return p

def dNum(t, v, k):
    """D^k NumL27 at t via binomial sum (k <= 28)."""
    s = 0
    for j in range(k + 1):
        if (k - j) % 2 == 0:
            s += comb(k, j) * NumL27(t + j, v)
        else:
            s -= comb(k, j) * NumL27(t + j, v)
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

# D_K_CS[k] = d_k(v) = D^k NumL27(4, v) as v-polynomial, k = 0..28.
def _build_dk():
    cs = list(NUML27_TPOLY)
    res = []
    for k in range(29):
        val = [0]
        for j, c in enumerate(cs):
            if any(x != 0 for x in c):
                val = vadd(val, vscale(c, 4**j))
        res.append(val)
        cs = tpoly_delta(cs)
    return res
D_K_CS = _build_dk()

E_TABLE = {2: 61, 3: 163}
M_TABLE = {2: 22, 3: 25}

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

# below(t, v) via the Pascal form: V >= 1 <=> C*Num + 37 D* >= 0
def below_fast(t, v):
    N = t * (v + 1)
    return C(N - 27, t - 1) * NumL27(t, v) + 37 * Dstar(t, v) >= 0

# H27(t, v) = (tv-26)t^26 - (t+1)(t+2)^26 as t-poly at fixed v (ascending)
def H27_cs(v):
    h = [0]*28
    b26 = [comb(26, j) * 2**(26 - j) for j in range(27)]   # (t+2)^26
    for j in range(27):
        h[j + 1] += b26[j]
        h[j] += b26[j]
    cs = [0]*28
    cs[27] += v
    cs[26] += -26
    for j in range(28):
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
    for t in range(4, 39):
        for w in range(4, 28):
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

@gate("G2_lemma_P_L27")
def g2():
    # hardcoded table == independent constructor (build_NumL_a(27), K8303 G6)
    built = build_NumL_a(27)
    assert len(built) == len(NUML27_TPOLY), (len(built), len(NUML27_TPOLY))
    for k in range(len(NUML27_TPOLY)):
        assert built[k] == NUML27_TPOLY[k], (k, built[k], NUML27_TPOLY[k])
        CHECKS[0] += 1
    # Pascal identity on grid
    for t in range(27, 41):
        for w in range(4, 16):
            v = w - 2
            N = t * (w - 1)
            V = V_raw(t, w)
            Ds = Dstar(t, v)
            assert Ds > 0, (t, w)
            n = N - 27
            assert n - t + 1 == t * v - 26, (t, w)
            lhs = V * Ds
            rhs = C(n, t - 1) * NumL27(t, v) + 38 * Ds
            assert lhs == rhs, (t, w)
            CHECKS[0] += 2
    # t^28 lead: A28(v) and its structural form
    for v in range(1, 15):
        assert pval(NUML27_TPOLY[28], v) == A28(v), v
        assert A28(v) == 2*v**3*(v+1)**23 - (v+1)**26 - v**26, v
        CHECKS[0] += 2
    # D^28 constant
    for v in range(1, 15):
        assert dNum(4, v, 28) == 304888344611713860501504000000 * A28(v), v
        assert dNum(9, v, 28) == dNum(4, v, 28), v
        CHECKS[0] += 2
    # t^0 coefficient zero
    for v in range(2, 5):
        assert NumL27(0, v) == 0, v
        CHECKS[0] += 1

@gate("G3_lemma_U27up_never_exit")
def g3():
    # d_k identities: symbolic v-polys match binomial-sum evaluation
    for k in range(0, 29):
        for v in range(2, 41):
            assert pval(D_K_CS[k], v) == dNum(4, v, k), (k, v)
            CHECKS[0] += 1
    # universal positivity for v >= 4 (sound dominance bound + grid); d_0
    # EXCEPTION at a=27: the equality seed KEEPS the widened two-value
    # pattern (d_0(4) = 0 at v=4, SEVENTH instance; d_0(5) = 0 at v=5,
    # third instance) AND KEEPS the t-deepened v=4 front {0,1}
    # (d_1(4) = 0 at v=4, SECOND deepened instance, Num(4,4) = Num(5,4)
    # = 0) — d_0 positivity starts from v = 6, d_1 positivity from v = 5
    assert pval(D_K_CS[0], 4) == 0, "d0(4) must be 0 (v=4 equality seed)"
    assert pval(D_K_CS[0], 5) == 0, "d0(5) must be 0 (v=5 equality seed)"
    assert pval(D_K_CS[1], 4) == 0, "d1(4) must be 0 (v=4 front {0,1}, first t-deepening)"
    CHECKS[0] += 3
    nb = positive_forall_ge(D_K_CS[0], 6)
    BOUNDS["up_d0_nb"] = nb
    assert nb <= 4000, (0, nb)
    CHECKS[0] += 1
    for k in range(1, 29):
        nb = positive_forall_ge(D_K_CS[k], 5 if k == 1 else 4)
        BOUNDS[f"up_d{k}_nb"] = nb
        assert nb <= 4000, (k, nb)
        CHECKS[0] += 1
    # D^28 > 0 for v >= 4
    nbA = positive_forall_ge(A28_CS, 4)
    BOUNDS["up_A28_nb"] = nbA
    # direct grid corroboration far beyond nb
    for v in range(4, 2001):
        assert A28(v) > 0, v
        CHECKS[0] += 1
    assert pval(D_K_CS[0], 4) == 0
    assert pval(D_K_CS[0], 5) == 0
    assert pval(D_K_CS[1], 4) == 0
    for v in range(6, 2001):
        assert pval(D_K_CS[0], v) > 0, (0, v)
        CHECKS[0] += 1
    for k in range(1, 29):
        for v in range(5 if k == 1 else 4, 2001):
            assert pval(D_K_CS[k], v) > 0, (k, v)
            CHECKS[0] += 1
    # step identity D^k(t+1) = D^k(t) + D^{k+1}(t)
    for k in range(0, 28):
        for v in range(4, 25):
            for t in range(4, 30):
                assert dNum(t + 1, v, k) == dNum(t, v, k) + dNum(t, v, k + 1), (k, v, t)
                CHECKS[0] += 1
    # ascending corroboration: Num non-negative and increasing on [4, 300]
    # (v=4 keeps the DEEPENED two-point equality Num(4,4) = Num(5,4) = 0
    # — second deepened instance: flat at t=5, strictly increasing from
    # t=6; v=5 keeps its seed Num(4,5) = 0, strictly increasing from t=5)
    for v in range(4, 41):
        prev = NumL27(4, v)
        if v in (4, 5):
            assert prev == 0, v
        else:
            assert prev > 0, v
        if v == 4:
            assert NumL27(5, v) == 0, v
            prev = NumL27(5, v)
            lo = 6
        else:
            lo = 5
        for t in range(lo, 301):
            cur = NumL27(t, v)
            assert cur > prev, (v, t)
            prev = cur
        CHECKS[0] += 1
    # V-level: V >= 38 on a grid
    for v in range(4, 26):
        w = v + 2
        for t in range(4, 81):
            assert V_raw(t, w) >= 38, (v, t)
            CHECKS[0] += 1
    # engine end-to-end
    for v in range(4, 21):
        w = v + 2
        for t in (4, 10, 50, 100):
            rows = profile_of(DEFS, t, w)
            assert B_of(rows, t) is not None and B_of(rows, t) < phi5(t, w), (v, t)
            CHECKS[0] += 1

@gate("G4_lemma_U27down_finite_classes")
def g4():
    for v in range(2, 4):
        e = E_TABLE[v]
        m = M_TABLE[v]
        BOUNDS[f"v{v}_m"] = m
        # (1) m(v) structure (zero fronts at a=27: v=2 KEEPS the 5-level
        # front {0,1,2,3,4} (third 5-level instance; the every-3 advance
        # rule fires next at a=28); v=3 KEEPS {0,1,2} (third 3-level
        # instance); Num(4,v) = 0 for both seeds the single crossing
        # Num >= 0 on [4, e] from equality at t=4)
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
        for k in range(m + 1, 29):
            assert dNum(4, v, k) < 0, (v, k)
            CHECKS[0] += 1
        assert A28(v) < 0, v
        CHECKS[0] += 1
        # (2) D^k < 0 on [4, 400] for k > m (descending induction corroboration)
        for k in range(m + 1, 29):
            for t in range(4, 401):
                assert dNum(t, v, k) < 0, (v, k, t)
                CHECKS[0] += 1
        # (3) tail dominations
        cs_t = [pval(NUML27_TPOLY[k], v) for k in range(29)]
        nb_num = nb_per_term(cs_t, False)
        BOUNDS[f"v{v}_nbNum"] = nb_num
        assert nb_num <= 500000, (v, nb_num)
        cs_m = list(NUML27_TPOLY)
        for _ in range(m):
            cs_m = tpoly_delta(cs_m)
        cs_m_v = [pval(c, v) for c in cs_m]
        nb_m = nb_per_term(cs_m_v, False)
        BOUNDS[f"v{v}_nbDm"] = nb_m
        assert nb_m <= 500000, (v, nb_m)
        # (4) single crossings: Num >= 0 exactly on [4, e]; D^m + then -
        states = [1 if NumL27(t, v) >= 0 else 0 for t in range(4, nb_num + 1)]
        trans = [i for i in range(1, len(states)) if states[i] != states[i - 1]]
        assert len(trans) == 1 and states[0] == 1, (v, trans)
        assert trans[0] + 4 - 1 == e, (v, trans, e)
        assert NumL27(e, v) >= 0 and NumL27(e + 1, v) < 0, (v, e)
        CHECKS[0] += 4
        stm = [1 if tpoly_at(cs_m, t, v) >= 0 else 0 for t in range(4, nb_m + 1)]
        transm = [i for i in range(1, len(stm)) if stm[i] != stm[i - 1]]
        assert len(transm) == 1 and stm[0] == 1, (v, "Dm", transm)
        CHECKS[0] += 1
        # intermediate D^k (k < m) single crossing
        cs_k = list(NUML27_TPOLY)
        for k in range(0, m):
            stk = [1 if tpoly_at(cs_k, t, v) >= 0 else 0
                   for t in range(4, min(nb_num, 4000) + 1)]
            trk = [i for i in range(1, len(stk)) if stk[i] != stk[i - 1]]
            assert len(trk) == 1 and stk[0] == 1, (v, k, trk)
            CHECKS[0] += 1
            cs_k = tpoly_delta(cs_k)
        # (5) chain: H27 >= 0 for t >= nb_H; t0 = max(e+1, nb_H); C > 37 D* at t0
        hcs = H27_cs(v)
        nb_h = nb_per_term(hcs, True)
        BOUNDS[f"v{v}_nbH"] = nb_h
        t0 = max(e + 1, nb_h)
        n0 = t0 * (v + 1) - 27
        assert C(n0, t0 - 1) > 37 * Dstar(t0, v), (v, t0)
        BOUNDS[f"v{v}_t0"] = t0
        CHECKS[0] += 1
        # ratio step identities on a grid
        for t in range(t0, t0 + 40):
            n = t * (v + 1) - 27
            assert C(n + v + 1, t) >= C(n, t), (v, t)
            assert C(n, t) * t == C(n, t - 1) * (t * v - 26), (v, t)
            assert Dstar(t + 1, v) * t**27 <= Dstar(t, v) * (t + 1) * (t + 2)**26, (v, t)
            assert (t * v - 26) * t**26 >= (t + 1) * (t + 2)**26, (v, t)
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
        assert E_TABLE[v] == {2: 61, 3: 163}[v]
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
    # phase-boundary contrast: v=3 exits at 163; v=4 never exits
    assert below_fast(163, 3) and not below_fast(164, 3)
    CHECKS[0] += 2
    for t in (164, 1640, 16400):
        assert NumL27(t, 4) > 0, t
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
    (Same constructor as K8303 G6 / K8305-K8323 G2; independence check for a=27.)"""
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
    # A28 = A_a with a=27: structural form already asserted in G2; here the
    # v*(27) = 4 observation grid and the universal small-v closed values.
    for v in range(2, 4):
        assert A28(v) < 0, v
        CHECKS[0] += 1
    for v in range(4, 2001):
        assert A28(v) > 0, v
        CHECKS[0] += 1
    # universal closed values (general ladder lead lemma, K8303):
    # A_a(2) = -11*3^{a-4} - 2^{a-1}, A_a(3) = -10*4^{a-4} - 3^{a-1}
    assert A28(2) == -11 * 3**23 - 2**26, A28(2)
    assert A28(3) == -10 * 4**23 - 3**26, A28(3)
    CHECKS[0] += 2
    # v^{a-1} coefficient 0 and v^{a-2} coefficient a-7 (a=27: v^26 -> 0, v^25 -> 20)
    assert A28_CS[26] == 0 and A28_CS[25] == 20, A28_CS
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
