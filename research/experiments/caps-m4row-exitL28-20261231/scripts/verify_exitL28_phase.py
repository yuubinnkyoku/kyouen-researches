"""verify_exitL28_phase.py — CAPS cross-divisor m=4 row L(28)=(28,1), d=2 side:
the twenty-first finite-v PHASE-TRANSITION EXIT theorem EXITL28-P. L(28)
exits for v in [2,3] with e(v) = 63, 169 and NEVER EXITS for v >= 4
(below-Phi(5) for every t >= 4). Twenty-first instance; the boundary
REPEATS at v=4 for the TENTH time — the 2-element finite class is
maintained ten times in a row (support 21 instances, a=8..28). FIFTEENTH
CONSECUTIVE VSTAR-A HIT (v_A(a) = 4 for all a >= 18, K8310). OBSERVATIONS
AT a=28 (ALL ELEVEN K8325 SHARP PREDICTIONS CONFIRMED by the constructor
precheck): (i) e(2) = 63 IS A GLITCH YEAR (+2, an even year) — the FIRST
CONFIRMED sharp e(2) prediction since the K8322 parity law died:
K8325's L5 chain structure (isolated 12 -> odd chain 15..25 -> pair
(25,26) -> even chain 28..38 -> pair (38,39) -> ...) placed a=28 at the
START of the even chain, and the actual +2 confirms it. The e(2)
sequence 12, 15, 18, 21, 23, 26, 29, 31, 34, 36, 39, 41, 44, 46, 49,
51, 54, 56, 58, 61, 63 for a=8..28 (increments +3,3,3,2,3,3,2,3,2,3,2,3,
2,3,2,3,2,2,3,2). K8325 L5 predicts the glitch years 30, 32, ... and the
next PAIR at (60,61) — no new prediction is recorded beyond K8325's law
(grade: observation). (ii) THE m(2) SHIFTED a-5 RULE GETS A SIXTH
SUPPORT POINT: m(2) = 23 = a-5 (no stall at a=28; the K8325 L3 stall law
predicts the next stall at a=30), and m(3) = 26 = a-2 continues for the
NINTH time. (iii) THE v=2 FRONT ADVANCES TO THE 6-LEVEL FRONT
{0,1,2,3,4,5} (FIRST 6-level instance; the every-3 advance rule FIRED at
a=28 exactly as predicted; the G4 k_lo=6 branch fires for the first
time); the deepened v=4 FRONT {0,1} IS KEPT (THIRD deepened instance):
d_0(4,4) = d_1(4,4) = 0 (Num(4,4) = Num(5,4) = 0) with d_2(4,4) > 0 —
no further t-deepening at a=28; the v=5 seed {0} is kept (FOURTH
instance, d_1(4,5) > 0); v=3 KEEPS {0,1,2} (FOURTH instance; the K8325
L2 lifetime(v)=v+1 law advances it at a=29). Num(4,2) = Num(4,3) = 0
seeds both finite single crossings from equality at t=4. e(3) = 169
(previous 163, +6 — the K8325 L6 double-6 structure continues). Final
sequential ratio e(3)/e(2) = 169/63 = 2.6825 (the decrease at a=27
REVERSES back to an increase). A29(3) = -2822375364591547 < 0 < A29(4)
= +160799535816689891 (sign flip stays at v=4). Degenerate region
tv <= 26: the ALL-v tracked set (K8323 lesson) is TWENTY-ONE points —
(4,2),(4,3),(4,4),(4,5),(4,6),(5,2),(5,3),(5,4),(5,5),(6,2),(6,3),(6,4),
(7,2),(7,3),(8,2),(8,3),(9,2),(10,2),(11,2),(12,2),(13,2) — the growth
vs L(27) is exactly the new (13,2) (tv = 26) as predicted; the legacy
v in {2,3,4} subset KEEPS EIGHTEEN points (growth +1: a-2 = 26 = 13*2
admits the new v=2 point).

THEOREM EXITL28-P (universal, hand proof + machine corroboration).
For q >= 4 (t = q-1 >= 4), w >= 4 (v = w-2 >= 2), N = t(w-1):
    V(L28) = 39 + 4C(N-4,t) + 2(t-1)C(N-4,t-1) - 2C(N-1,t) - (t-28)C(N-1,t-1)
             - 2C(N-28,t) - (t-1)C(N-28,t-1)            (raw, 3 base levels)
    V*D* = C(N-28,t-1)*NumL28 + 39*D*,  D* = t(tv)(tv-1)...(tv-26) > 0
    NumL28 = A29(v) t^29 + ... (degree 29 in t; closed form below)
    A29(v) = 2v^3(v+1)^24 - (v+1)^27 - v^27
           = 21*v**26 + 201*v**25 + 1123*v**24 + 3702*v**23 + 4278*v**22 -
             26818*v**21 - 195822*v**20 - 749133*v**19 - 2071817*v**18 -
             4513773*v**17 - 8045607*v**16 - 11975548*v**15 - 15066012*v**14 -
             16135788*v**13 - 14768852*v**12 - 11566953*v**11 - 7744077*v**10 -
             4417633*v**9 - 2135067*v**8 - 866778*v**7 - 291962*v**6 -
             80178*v**5 - 17502*v**4 - 2923*v**3 - 351*v**2 - 27*v - 1
    A29 < 0 for v in [2,3], A29 > 0 for v >= 4.  D^29 NumL28 = 29!*A29(v).

  (a) Lemma U28-up (v >= 4): d_k(v) := D^k NumL28(4,v) > 0 for k = 2..29
      and d_0, d_1 >= 0 with equality ONLY at v=4 (d_0 = d_1 = 0 — the
      KEPT deepened two-point seed Num(4,4) = Num(5,4) = 0) and at v=5
      (d_0 = 0, fourth seed instance); D^29 = 29!*A29(v) > 0.
      Ascending induction => NumL28 non-negative and strictly increasing
      from t=6 (v=4) / t=5 (v=5) => V >= 39 => below for ALL t >= 4.
      NEVER EXIT.
  (b) Lemma U28-down (v in [2,3]): m(v) = 23 (v=2, shifted a-5 rule SIXTH
      support point), 26 (v=3, a-2 rule NINTH instance). Descending
      induction above m; single crossings below. NumL28 >= 0 <=> [4,
      e_num(v)]. Zero fronts: v=2 ADVANCES to {0,1,2,3,4,5} (FIRST
      6-level instance), v=3 KEEPS {0,1,2}; both seed single crossings
      from equality at t=4.
  (c) Assembly: chain R(t) = C(N-28,t-1)/D*(t,v) non-decreasing from
      t0(v) = max(e+1, nb_H) via H28(t,v) = (tv-27)t^27 - (t+1)(t+2)^27
      >= 0; base C > 38 D* at t0 => NOT beyond; window scanned.
      below <=> [4,e(v)].
  (d) Lead structure: A29(v) = A_a(v), a=28 in the K8303 general ladder
      lead lemma (v^{a-2} coefficient a-7 = 21); hardcoded table
      cross-checked against build_NumL_a(28).

Gates: G1 engine regression; G2 Pascal identity + closed form (hardcoded ==
constructor) + D^29 constant + t^29 lead + t^0 zero; G3 U28-up (v >= 4,
with the d_0(4)=0 / d_0(5)=0 and d_1(4)=0 equality-seed exceptions, third
deepened instance); G4 U28-down (v in [2,3], v=2 ADVANCES to the 6-level
front k_lo=6 — the 6-level branch fires for the first time) + chain H28;
G5 assembly + phase-boundary contrast; G6 lead structure (A29 sign grid,
closed values A_a(2), A_a(3), v^{a-1}=0, v^{a-2} = a-7 = 21).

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

DEFS = (1, 28)

def V_raw(t, w):
    """Raw 3-base-level closed form of V(L28)."""
    N = t * (w - 1)
    return (39 + 4 * C(N - 4, t) + 2 * (t - 1) * C(N - 4, t - 1)
            - 2 * C(N - 1, t) - (t - 28) * C(N - 1, t - 1)
            - 2 * C(N - 28, t) - (t - 1) * C(N - 28, t - 1))

# ------------------------------------------------ L(28) machinery ----------
NUML28_TPOLY = [
    [0],  # t^0
    [-304888344611713860501504000000, 0],  # t^1
    [1197348677077520393310044160000, 1184499272601103403866521600000, 0],  # t^2
    [-2105684281550279072336117760000, -4086677804970883207628390400000, -2082338922494824252940943360000, 0],  # t^3
    [2236045380156380112643362816000, 6503341185326190394520266752000, 6339293787058132407666923520000, 2227569181324841545089988608000, 0],  # t^4
    [-1625014498326371300452283596800, -6311580809772379749067781222400, -9163763894652345897279995289600, -6002441655347900860232568422400, -1639519579285761473996669337600, 0],  # t^5
    [866422974395414742142363398144, 4213585982302115540206984713216, 8154699385566040534402503736320, 7897280712220755076621079808000, 3920862763144712544926645422080, 888241105716981578719033089024, 0],  # t^6
    [-354237722035840197377888292864, -2070066144363715629101361136896, -5013554569692825139260269681664, -6454306512966650839304915646720, -4699159391461118089272764497920, -1889891647866097631744680099584, -369601905457009436671932894720, 0],  # t^7
    [114481515057741551880042390144, 781259765121480957990401455488, 2273538322003945821491248441344, 3658598517145617985681496757888, 3529097737220840371869760289280, 2063648153316785002222405567104, 701241927348755410502302190592, 121592826282754214271911420928, 0],  # t^8
    [-29891934088703915048808047424, -233285561075102812066603162368, -792914541041651556587411453760, -1532430106138035632339039866176, -1844745788921095397170935391680, -1423799314442993376869885653824, -697401511618556313621486249408, -206127402832586132205014481984, -32289660627616249709585317056, 0],  # t^9
    [6409259592413089839517170080, 56293642923957839864209150240, 218857954371202437196827866208, 493948639046425119292712760960, 713546775254597648664170215488, 685935318650615500112688630720, 441675019086760298659633133760, 186570618572408706720956201088, 48987962440109448278228993760, 7028350355212159708663633408, 0],  # t^10
    [-1142413073615783087483702480, -11150721552313114764578843840, -48800081997824836975582558624, -125980801693004625484132871504, -212435907018019569302678528224, -244788016858375791532503447104, -195875608026586496283208109440, -108313534411040527364403321824, -40308085037070335159008878544, -9553857185669990453796453984, -1268417452922452064190284304, 0],  # t^11
    [170857232541629621904997080, 1834426648703298705817347080, 8923578568746195670762995472, 25933983436955317230040955784, 50011394771607274014674425464, 67225060540567039700637650064, 64392508278969393404187923232, 44140588271633868041762480592, 21411679664616437842783885704, 7135003480086957864075535464, 1545786698926917786900306944, 191435590863744544838777872, 0],  # t^12
    [-21590257290787088602515180, -252839830007582372978374880, -1353180170049934200792235796, -4371723163362858393471924268, -9489925052575436323455202184, -14582519393110210878788200804, -16280440594245295698068283368, -13338498409821685997451845752, -7999750206578709538408739708, -3459804710381339761673853544, -1045646333228671021992413764, -209152170713711119907844228, -24315050432450696950442196, 0],  # t^13
    [2316762871029690607422990, 29384064499262605813832330, 171560314519768503442265618, 609867414258750596915491012, 1471653332814054681987990646, 2544983028394944996806303334, 3246267053179296357242656746, 3096745227811137143774970360, 2215944150190707794630303850, 1181640355894018882451785206, 461507965434449535108799094, 127813943694667673405974916, 23798592463139583452785942, 2610534665364875307659788, 0],  # t^14
    [-211821088794711294496815, -2892153189094494284103755, -18290798880281225649106884, -70940697464909753136323470, -188363147105291113121838729, -362055894820170975128182665, -519544235439415408279596330, -565847717754888911695407648, -470880652118884753730790465, -299015238567522539198853453, -143573986057831101542161040, -51164629163504653376290950, -13095254624077545982532839, -2285500489651139887584945, -237553208049921668282289, 0],  # t^15
    [16532187926098943672490, 241738456688366897173250, 1646011275165674142035502, 6915885346306038769546372, 20035908105691315185584672, 42372543460268368534864062, 67564790212977974829611050, 82741599489266327097803304, 78544286000567894054375784, 57924112959634426173023454, 33051793811466802744537154, 14436289446549870192466980, 4734041623841382995090152, 1127714032780841702988962, 185581866045352015318197, 18342450110320168439797, 0],  # t^16
    [-1101911578045922391915, -17177455333780911007625, -125271935354294772876151, -566741740082668551899667, -1778763106032231747438827, -4104259491613301729112757, -7199260468383216123623211, -9793041134071288830334587, -10446098674931033727888429, -8778762292469120409376479, -5808415578202508678688149, -3008057848153575143118337, -1205142400362997927513161, -366241745152179019067087, -81690939791759742093577, -12742269207900233525622, -1201224597992317665726, 0],  # t^17
    [62656135265695354110, 1037156302971024567410, 8064396409160047229698, 39079248427179277361124, 132073258788266947843972, 330135498510721652742812, 631726208314705942551204, 945043670106813016198004, 1119176344905429044304928, 1056038195510487784355904, 795275534106063781068584, 476729550462349028505388, 225896144775222678433404, 83586460002886223281444, 23681484491262816135932, 4971804562011745035132, 738549356582583369644, 66580627922964728398, 0],  # t^18
    [-3031400077459516035, -53095976937449077235, -438415582875761904614, -2265280747632081817096, -8200701059942263996908, -22072794266803707616112, -45752023369398776230528, -74648145177827999341564, -97182227005529001144666, -101742767165093297226126, -85946389023327151849244, -58557905111858698320476, -32053546032596401312636, -13988765982689135691144, -4807880264626218860528, -1276364659266012186292, -253375848504562202683, -36004604480086023111, -3111078668003770959, 0],  # t^19
    [124243455209483610, 2295429750358260890, 20056129071066833822, 110053244761309604260, 424822635077735573822, 1224810345674668498240, 2733471269264050921760, 4830131127491050957576, 6855995310862978374380, 7886459708864837456356, 7385828462324005456620, 5638195669859301863600, 3501961351283361059236, 1761382491146542344080, 711749367786376985296, 228289010296026419960, 57034871012374908730, 10749762785751042482, 1467665929839281095, 121799124351469147, 0],  # t^20
    [-4285624815406935, -83281913674668665, -767574101054073621, -4457094137265268081, -18272016138739215556, -56171694953674421616, -134272169341947890660, -255419186561363027588, -392535807475746089298, -492086897632546053838, -506014266540146344838, -427828337611173534750, -297308892558915682588, -169339038953064980428, -78642513132650790708, -29545908548115548468, -8877218996936191055, -2094985831237145121, -376316547822896461, -49592659374072936, -3959901279113736, 0],  # t^21
    [123268226851770, 2513197803101150, 24364113722409318, 149238136576466476, 647434733638225566, 2113727255193393246, 5387122334376229458, 10974485967087716304, 18152021854483631268, 24628151737326170748, 27583454811923438428, 25585019353027295304, 19667562033927062684, 12511102053261004908, 6563172385016687748, 2824094352627367248, 989379847966148034, 279252262739266278, 62448112951326366, 10729765685086316, 1372011407667846, 105580407009088, 0],  # t^22
    [-2918785153245, -62289059424425, -633544715877304, -4081937469814182, -18680188425994161, -64536404686723761, -174664140596714142, -379324460980756236, -671756336236219146, -980570747150664978, -1187981176013628568, -1199240454276938996, -1010219398551102714, -709723054019159466, -414861801860007348, -200988464368526208, -80283570089671641, -26266994630729061, -6976672195745472, -1482237444148406, -244522965093781, -30537056782287, -2268063642399, 0],  # t^23
    [55880640270, 1245629160710, 13261285721242, 89642985096588, 431506336554524, 1572514841956366, 4503308150338074, 10384151017627464, 19600011530595606, 30622324419996012, 39894636772834228, 43532495448244712, 39868813466522040, 30648037597772140, 19742706910741892, 10624574738894688, 4756849499664042, 1763424154667406, 538508823859314, 134611362652844, 27223593876556, 4330677506694, 533099778083, 38267304187, 0],  # t^24
    [-843041745, -19590924035, -217852090721, -1541411060485, -7784342801851, -29837782524165, -90126374051175, -219871602472599, -440547451886190, -733361571599514, -1022124234018250, -1198538634430690, -1185351851602646, -989257056070010, -695835874485486, -411405078607710, -203675892577245, -84065925921879, -28811030397765, -8176395975209, -1917955817855, -369586084945, -57032183611, -7025680830, -488023686, 0],  # t^25
    [9642906, 233195654, 2703292838, 19977872428, 105600166248, 424637288768, 1348965882880, 3470594718052, 7355466266082, 12993736065222, 19286852418262, 24178508684920, 25671914138528, 23104276414128, 17607351302128, 11332286282888, 6134917454270, 2779704886002, 1048843396722, 328501890332, 85505991032, 18626811280, 3415772688, 516913748, 65684728, 4420294, 0],  # t^26
    [-78561, -1973849, -23810910, -183435028, -1012692458, -4262007318, -14202399904, -38423360976, -85859623047, -160381233507, -252508758502, -336897156396, -382059770924, -368634498148, -302325472848, -210154167008, -123238574079, -60573550191, -24758001642, -8347493132, -2310910602, -528724966, -102864464, -17775888, -2723833, -388089, -25329, 0],  # t^27
    [406, 10582, 132618, 1063108, 6117838, 26889348, 93769436, 266064920, 625041054, 1230590482, 2047714702, 2895951804, 3491852870, 3593437016, 3152808168, 2350773328, 1481000866, 781447770, 340922054, 120722492, 33789162, 7202404, 1121020, 131736, 18218, 4094, 1089, 69, 0],  # t^28
    [-1, -27, -351, -2923, -17502, -80178, -291962, -866778, -2135067, -4417633, -7744077, -11566953, -14768852, -16135788, -15066012, -11975548, -8045607, -4513773, -2071817, -749133, -195822, -26818, 4278, 3702, 1123, 201, 21, 0],  # t^29
]

A29_CS = [-1, -27, -351, -2923, -17502, -80178, -291962, -866778, -2135067, -4417633, -7744077, -11566953, -14768852, -16135788, -15066012, -11975548, -8045607, -4513773, -2071817, -749133, -195822, -26818, 4278, 3702, 1123, 201, 21, 0]   # v^0..v^27 (v^27 coeff 0)

def A29(v):
    return (21*v**26 + 201*v**25 + 1123*v**24 + 3702*v**23 + 4278*v**22 -
            26818*v**21 - 195822*v**20 - 749133*v**19 - 2071817*v**18 -
            4513773*v**17 - 8045607*v**16 - 11975548*v**15 - 15066012*v**14 -
            16135788*v**13 - 14768852*v**12 - 11566953*v**11 - 7744077*v**10 -
            4417633*v**9 - 2135067*v**8 - 866778*v**7 - 291962*v**6 -
            80178*v**5 - 17502*v**4 - 2923*v**3 - 351*v**2 - 27*v - 1)

def pval(cs, x):
    r = 0
    for c in reversed(cs):
        r = r * x + c
    return r

def NumL28(t, v):
    r = 0
    for k in range(29, -1, -1):
        r = r * t + pval(NUML28_TPOLY[k], v)
    return r

def Dstar(t, v):
    p = t
    for i in range(27):
        p *= (t * v - i)
    return p

def dNum(t, v, k):
    """D^k NumL28 at t via binomial sum (k <= 29)."""
    s = 0
    for j in range(k + 1):
        if (k - j) % 2 == 0:
            s += comb(k, j) * NumL28(t + j, v)
        else:
            s -= comb(k, j) * NumL28(t + j, v)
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

# D_K_CS[k] = d_k(v) = D^k NumL28(4, v) as v-polynomial, k = 0..29.
def _build_dk():
    cs = list(NUML28_TPOLY)
    res = []
    for k in range(30):
        val = [0]
        for j, c in enumerate(cs):
            if any(x != 0 for x in c):
                val = vadd(val, vscale(c, 4**j))
        res.append(val)
        cs = tpoly_delta(cs)
    return res
D_K_CS = _build_dk()

E_TABLE = {2: 63, 3: 169}
M_TABLE = {2: 23, 3: 26}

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

# below(t, v) via the Pascal form: V >= 1 <=> C*Num + 38 D* >= 0
def below_fast(t, v):
    N = t * (v + 1)
    return C(N - 28, t - 1) * NumL28(t, v) + 38 * Dstar(t, v) >= 0

# H28(t, v) = (tv-27)t^27 - (t+1)(t+2)^27 as t-poly at fixed v (ascending)
def H28_cs(v):
    h = [0]*29
    b27 = [comb(27, j) * 2**(27 - j) for j in range(28)]   # (t+2)^27
    for j in range(28):
        h[j + 1] += b27[j]
        h[j] += b27[j]
    cs = [0]*29
    cs[28] += v
    cs[27] += -27
    for j in range(29):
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
    for t in range(4, 40):
        for w in range(4, 29):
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

@gate("G2_lemma_P_L28")
def g2():
    # hardcoded table == independent constructor (build_NumL_a(28), K8303 G6)
    built = build_NumL_a(28)
    assert len(built) == len(NUML28_TPOLY), (len(built), len(NUML28_TPOLY))
    for k in range(len(NUML28_TPOLY)):
        assert built[k] == NUML28_TPOLY[k], (k, built[k], NUML28_TPOLY[k])
        CHECKS[0] += 1
    # Pascal identity on grid
    for t in range(28, 41):
        for w in range(4, 16):
            v = w - 2
            N = t * (w - 1)
            V = V_raw(t, w)
            Ds = Dstar(t, v)
            assert Ds > 0, (t, w)
            n = N - 28
            assert n - t + 1 == t * v - 27, (t, w)
            lhs = V * Ds
            rhs = C(n, t - 1) * NumL28(t, v) + 39 * Ds
            assert lhs == rhs, (t, w)
            CHECKS[0] += 2
    # t^29 lead: A29(v) and its structural form
    for v in range(1, 15):
        assert pval(NUML28_TPOLY[29], v) == A29(v), v
        assert A29(v) == 2*v**3*(v+1)**24 - (v+1)**27 - v**27, v
        CHECKS[0] += 2
    # D^29 constant
    for v in range(1, 15):
        assert dNum(4, v, 29) == 8841761993739701954543616000000 * A29(v), v
        assert dNum(9, v, 29) == dNum(4, v, 29), v
        CHECKS[0] += 2
    # t^0 coefficient zero
    for v in range(2, 5):
        assert NumL28(0, v) == 0, v
        CHECKS[0] += 1

@gate("G3_lemma_U28up_never_exit")
def g3():
    # d_k identities: symbolic v-polys match binomial-sum evaluation
    for k in range(0, 30):
        for v in range(2, 41):
            assert pval(D_K_CS[k], v) == dNum(4, v, k), (k, v)
            CHECKS[0] += 1
    # universal positivity for v >= 4 (sound dominance bound + grid); d_0
    # EXCEPTION at a=28: the equality seed KEEPS the widened two-value
    # pattern (d_0(4) = 0 at v=4, EIGHTH instance; d_0(5) = 0 at v=5,
    # fourth instance) AND KEEPS the t-deepened v=4 front {0,1}
    # (d_1(4) = 0 at v=4, THIRD deepened instance, Num(4,4) = Num(5,4)
    # = 0) — d_0 positivity starts from v = 6, d_1 positivity from v = 5
    assert pval(D_K_CS[0], 4) == 0, "d0(4) must be 0 (v=4 equality seed)"
    assert pval(D_K_CS[0], 5) == 0, "d0(5) must be 0 (v=5 equality seed)"
    assert pval(D_K_CS[1], 4) == 0, "d1(4) must be 0 (v=4 front {0,1}, first t-deepening)"
    CHECKS[0] += 3
    nb = positive_forall_ge(D_K_CS[0], 6)
    BOUNDS["up_d0_nb"] = nb
    assert nb <= 4000, (0, nb)
    CHECKS[0] += 1
    for k in range(1, 30):
        nb = positive_forall_ge(D_K_CS[k], 5 if k == 1 else 4)
        BOUNDS[f"up_d{k}_nb"] = nb
        assert nb <= 4000, (k, nb)
        CHECKS[0] += 1
    # D^29 > 0 for v >= 4
    nbA = positive_forall_ge(A29_CS, 4)
    BOUNDS["up_A29_nb"] = nbA
    # direct grid corroboration far beyond nb
    for v in range(4, 2001):
        assert A29(v) > 0, v
        CHECKS[0] += 1
    assert pval(D_K_CS[0], 4) == 0
    assert pval(D_K_CS[0], 5) == 0
    assert pval(D_K_CS[1], 4) == 0
    for v in range(6, 2001):
        assert pval(D_K_CS[0], v) > 0, (0, v)
        CHECKS[0] += 1
    for k in range(1, 30):
        for v in range(5 if k == 1 else 4, 2001):
            assert pval(D_K_CS[k], v) > 0, (k, v)
            CHECKS[0] += 1
    # step identity D^k(t+1) = D^k(t) + D^{k+1}(t)
    for k in range(0, 29):
        for v in range(4, 25):
            for t in range(4, 30):
                assert dNum(t + 1, v, k) == dNum(t, v, k) + dNum(t, v, k + 1), (k, v, t)
                CHECKS[0] += 1
    # ascending corroboration: Num non-negative and increasing on [4, 300]
    # (v=4 keeps the DEEPENED two-point equality Num(4,4) = Num(5,4) = 0
    # — third deepened instance: flat at t=5, strictly increasing from
    # t=6; v=5 keeps its seed Num(4,5) = 0, strictly increasing from t=5)
    for v in range(4, 41):
        prev = NumL28(4, v)
        if v in (4, 5):
            assert prev == 0, v
        else:
            assert prev > 0, v
        if v == 4:
            assert NumL28(5, v) == 0, v
            prev = NumL28(5, v)
            lo = 6
        else:
            lo = 5
        for t in range(lo, 301):
            cur = NumL28(t, v)
            assert cur > prev, (v, t)
            prev = cur
        CHECKS[0] += 1
    # V-level: V >= 39 on a grid
    for v in range(4, 26):
        w = v + 2
        for t in range(4, 81):
            assert V_raw(t, w) >= 39, (v, t)
            CHECKS[0] += 1
    # engine end-to-end
    for v in range(4, 21):
        w = v + 2
        for t in (4, 10, 50, 100):
            rows = profile_of(DEFS, t, w)
            assert B_of(rows, t) is not None and B_of(rows, t) < phi5(t, w), (v, t)
            CHECKS[0] += 1

@gate("G4_lemma_U28down_finite_classes")
def g4():
    for v in range(2, 4):
        e = E_TABLE[v]
        m = M_TABLE[v]
        BOUNDS[f"v{v}_m"] = m
        # (1) m(v) structure (zero fronts at a=28: v=2 ADVANCES to the
        # 6-level front {0,1,2,3,4,5} (FIRST 6-level instance; the
        # every-3 advance rule FIRED at a=28 as predicted; the k_lo=6
        # branch fires for the first time); v=3 KEEPS {0,1,2} (fourth
        # 3-level instance; the K8325 L2 lifetime(v)=v+1 law advances it
        # at a=29); Num(4,v) = 0 for both seeds the single crossing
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
        for k in range(m + 1, 30):
            assert dNum(4, v, k) < 0, (v, k)
            CHECKS[0] += 1
        assert A29(v) < 0, v
        CHECKS[0] += 1
        # (2) D^k < 0 on [4, 400] for k > m (descending induction corroboration)
        for k in range(m + 1, 30):
            for t in range(4, 401):
                assert dNum(t, v, k) < 0, (v, k, t)
                CHECKS[0] += 1
        # (3) tail dominations
        cs_t = [pval(NUML28_TPOLY[k], v) for k in range(30)]
        nb_num = nb_per_term(cs_t, False)
        BOUNDS[f"v{v}_nbNum"] = nb_num
        assert nb_num <= 500000, (v, nb_num)
        cs_m = list(NUML28_TPOLY)
        for _ in range(m):
            cs_m = tpoly_delta(cs_m)
        cs_m_v = [pval(c, v) for c in cs_m]
        nb_m = nb_per_term(cs_m_v, False)
        BOUNDS[f"v{v}_nbDm"] = nb_m
        assert nb_m <= 500000, (v, nb_m)
        # (4) single crossings: Num >= 0 exactly on [4, e]; D^m + then -
        states = [1 if NumL28(t, v) >= 0 else 0 for t in range(4, nb_num + 1)]
        trans = [i for i in range(1, len(states)) if states[i] != states[i - 1]]
        assert len(trans) == 1 and states[0] == 1, (v, trans)
        assert trans[0] + 4 - 1 == e, (v, trans, e)
        assert NumL28(e, v) >= 0 and NumL28(e + 1, v) < 0, (v, e)
        CHECKS[0] += 4
        stm = [1 if tpoly_at(cs_m, t, v) >= 0 else 0 for t in range(4, nb_m + 1)]
        transm = [i for i in range(1, len(stm)) if stm[i] != stm[i - 1]]
        assert len(transm) == 1 and stm[0] == 1, (v, "Dm", transm)
        CHECKS[0] += 1
        # intermediate D^k (k < m) single crossing
        cs_k = list(NUML28_TPOLY)
        for k in range(0, m):
            stk = [1 if tpoly_at(cs_k, t, v) >= 0 else 0
                   for t in range(4, min(nb_num, 4000) + 1)]
            trk = [i for i in range(1, len(stk)) if stk[i] != stk[i - 1]]
            assert len(trk) == 1 and stk[0] == 1, (v, k, trk)
            CHECKS[0] += 1
            cs_k = tpoly_delta(cs_k)
        # (5) chain: H28 >= 0 for t >= nb_H; t0 = max(e+1, nb_H); C > 38 D* at t0
        hcs = H28_cs(v)
        nb_h = nb_per_term(hcs, True)
        BOUNDS[f"v{v}_nbH"] = nb_h
        t0 = max(e + 1, nb_h)
        n0 = t0 * (v + 1) - 28
        assert C(n0, t0 - 1) > 38 * Dstar(t0, v), (v, t0)
        BOUNDS[f"v{v}_t0"] = t0
        CHECKS[0] += 1
        # ratio step identities on a grid
        for t in range(t0, t0 + 40):
            n = t * (v + 1) - 28
            assert C(n + v + 1, t) >= C(n, t), (v, t)
            assert C(n, t) * t == C(n, t - 1) * (t * v - 27), (v, t)
            assert Dstar(t + 1, v) * t**28 <= Dstar(t, v) * (t + 1) * (t + 2)**27, (v, t)
            assert (t * v - 27) * t**27 >= (t + 1) * (t + 2)**27, (v, t)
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
        assert E_TABLE[v] == {2: 63, 3: 169}[v]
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
    # phase-boundary contrast: v=3 exits at 169; v=4 never exits
    assert below_fast(169, 3) and not below_fast(170, 3)
    CHECKS[0] += 2
    for t in (170, 1700, 17000):
        assert NumL28(t, 4) > 0, t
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
    (Same constructor as K8303 G6 / K8305-K8324 G2; independence check for a=28.)"""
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
    # A29 = A_a with a=28: structural form already asserted in G2; here the
    # v*(28) = 4 observation grid and the universal small-v closed values.
    for v in range(2, 4):
        assert A29(v) < 0, v
        CHECKS[0] += 1
    for v in range(4, 2001):
        assert A29(v) > 0, v
        CHECKS[0] += 1
    # universal closed values (general ladder lead lemma, K8303):
    # A_a(2) = -11*3^{a-4} - 2^{a-1}, A_a(3) = -10*4^{a-4} - 3^{a-1}
    assert A29(2) == -11 * 3**24 - 2**27, A29(2)
    assert A29(3) == -10 * 4**24 - 3**27, A29(3)
    CHECKS[0] += 2
    # v^{a-1} coefficient 0 and v^{a-2} coefficient a-7 (a=28: v^27 -> 0, v^26 -> 21)
    assert A29_CS[27] == 0 and A29_CS[26] == 21, A29_CS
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
