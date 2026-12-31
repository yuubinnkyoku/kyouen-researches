"""verify_exitL31_phase.py — CAPS cross-divisor m=4 row L(31)=(31,1), d=2 side:
the twenty-fourth finite-v PHASE-TRANSITION EXIT theorem EXITL31-P. L(31)
exits for v in [2,3] with e(v) = 71, 189 and NEVER EXITS for v >= 4
(below-Phi(5) for every t >= 4). Twenty-fourth instance; the boundary
REPEATS at v=4 for the THIRTEENTH time — the 2-element finite class is
maintained thirteen times in a row (support 24 instances, a=8..31).
EIGHTEENTH CONSECUTIVE VSTAR-A HIT (v_A(a) = 4 for all a >= 18, K8310).
OBSERVATIONS AT a=31 (ALL THIRTEEN K8325 SHARP PREDICTIONS CONFIRMED by the
constructor precheck): (i) THE L2 TRIPLE ADVANCE — the K8325 L2
lifetime(v)=v+1 law fires for THREE values at once: the v=2 front
ADVANCES to the 7-LEVEL FRONT {0,1,2,3,4,5,6} (FIRST 7-level instance;
the every-3 advance rule fired at a=31 exactly as predicted: 16, 19,
22, 25, 28, 31), the v=4 t-deepened front ADVANCES to {0,1,2} (d_1(4)
= d_2(4) = 0, Num(4,4) = Num(5,4) = Num(6,4) = 0, SIXTH deepened
instance — the FIRST THREE-POINT t-deepened seed; d_1 positivity moves
to v = 6, d_2 positivity to v = 5), and the v=5 front ADVANCES to {0,1}
(d_1(5) = 0, Num(4,5) = Num(5,5) = 0, FIRST v=5 two-point seed). The
d_0 equality set KEEPS {4,5,6} (third year of the three-value pattern;
d_0 positivity stays from v = 7); v=6 KEEPS its seed {0} (THIRD
instance; next advance a=36); v=3 KEEPS {0,1,2,3} (THIRD 4-level
instance; next advance a=33); v=7 has NO seed yet (seed(7) = 33).
Num(4,2) = Num(4,3) = 0 seeds both finite single crossings from
equality at t=4. (ii) e(2) = 71 (+3, a NON-glitch year — 31 is off the
K8325 L5 even chain 28..38; the next glitch years are 32, 34, 36, 38).
The e(2) sequence 12, 15, 18, 21, 23, 26, 29, 31, 34, 36, 39, 41, 44,
46, 49, 51, 54, 56, 58, 61, 63, 66, 68, 71 for a=8..31 (increments
+3,3,3,2,3,3,2,3,2,3,2,3,2,3,2,3,2,2,3,2,3,2,3). (iii) THE m(2) STALL
ENDS: m(2) = 25 = a-5-floor((a-22)/8) (the K8325 L3 law resumes its
+1 increments after the CONFIRMED a=30 stall; the next stall is a=38),
and m(3) = 29 = a-2 continues for the TWELFTH time. e(3) = 189
(previous 182, +7 — the K8325 L6 alternation continues; the next
double-6 pair is predicted at (63,64)). Final sequential ratio
e(3)/e(2) = 189/71 = 2.6620 (the increase at a=30 REVERSES back to a
decrease). A32(3) = -180349876226914489 < 0 < A32(4) =
+21198820286164637399 (sign flip stays at v=4). Degenerate region
tv <= 29: the ALL-v tracked set (K8323 lesson) KEEPS TWENTY-FIVE
points — a-2 = 29 is PRIME so no new (t,v) with v >= 2 appears (the
FIRST growth stall of the degenerate region); the legacy v in {2,3,4}
subset KEEPS TWENTY-ONE points.

THEOREM EXITL31-P (universal, hand proof + machine corroboration).
For q >= 4 (t = q-1 >= 4), w >= 4 (v = w-2 >= 2), N = t(w-1):
    V(L31) = 42 + 4C(N-4,t) + 2(t-1)C(N-4,t-1) - 2C(N-1,t) - (t-31)C(N-1,t-1)
             - 2C(N-31,t) - (t-1)C(N-31,t-1)            (raw, 3 base levels)
    V*D* = C(N-31,t-1)*NumL31 + 42*D*,  D* = t(tv)(tv-1)...(tv-29) > 0
    NumL31 = A32(v) t^32 + ... (degree 32 in t; closed form below)
    A32(v) = 2v^3(v+1)^27 - (v+1)^30 - v^30
           = 24*v**29 + 267*v**28 + 1790*v**27 + 7695*v**26 + 18954*v**25 - 1755*v**24
             - 259740*v**23 - 1412775*v**22 - 4933500*v**21 - 13172445*v**20
             - 28551510*v**19 - 51725505*v**18 - 79643250*v**17 - 105306075*v**16
             - 120349800*v**15 - 119346885*v**14 - 102887280*v**13 - 77119575*v**12
             - 50187150*v**11 - 28268955*v**10 - 13715130*v**9 - 5691465*v**8 - 2000700*v**7
             - 587925*v**6 - 141804*v**5 - 27351*v**4 - 4058*v**3 - 435*v**2 - 30*v**1 - 1
    A32 < 0 for v in [2,3], A32 > 0 for v >= 4.  D^32 NumL31 = 32!*A32(v).

  (a) Lemma U31-up (v >= 4): d_k(v) := D^k NumL31(4,v) > 0 for k =
      3..32 and d_0, d_1, d_2 >= 0 with equality ONLY at v=4 (d_0 =
      d_1 = d_2 = 0 — the KEPT three-point t-deepened seed Num(4,4) =
      Num(5,4) = Num(6,4) = 0, SIXTH deepened instance, FIRST three-
      point seed), at v=5 (d_0 = d_1 = 0, seventh d_0 seed + FIRST v=5
      two-point seed) and at v=6 (d_0 = 0, THIRD v=6 seed instance);
      D^32 = 32!*A32(v) > 0. Ascending induction => NumL31 non-negative
      and strictly increasing from t=7 (v=4) / t=6 (v=5) / t=5 (v >= 6)
      => V >= 42 => below for ALL t >= 4. NEVER EXIT.
  (b) Lemma U31-down (v in [2,3]): m(2) = 25 (the L3 stall law resumes
      after the confirmed a=30 stall; next stall a=38), m(3) = 29 (a-2
      rule TWELFTH instance). Descending induction above m; single
      crossings below. NumL31 >= 0 <=> [4, e_num(v)]. Zero fronts: v=2
      ADVANCES to {0,1,2,3,4,5,6} (FIRST 7-level instance), v=3 KEEPS
      {0,1,2,3}; both seed single crossings from equality at t=4.
  (c) Assembly: chain R(t) = C(N-31,t-1)/D*(t,v) non-decreasing from
      t0(v) = max(e+1, nb_H) via H31(t,v) = (tv-30)t^30 - (t+1)(t+2)^30
      >= 0; base C > 41 D* at t0 => NOT beyond; window scanned.
      below <=> [4,e(v)].
  (d) Lead structure: A32(v) = A_a(v), a=31 in the K8303 general ladder
      lead lemma (v^{a-2} coefficient a-7 = 24); hardcoded table
      cross-checked against build_NumL_a(31).

Gates: G1 engine regression; G2 Pascal identity + closed form (hardcoded ==
constructor) + D^32 constant + t^32 lead + t^0 zero; G3 U31-up (v >= 4,
with the d_0(4)/d_0(5)/d_0(6) = 0, d_1(4)/d_1(5) = 0 and d_2(4) = 0
equality-seed exceptions — the FIRST three-point t-deepened seed); G4
U31-down (v in [2,3], v=2 ADVANCES to the 7-level front k_lo=7 — the
branch fires for the first time, v=3 KEEPS the 4-level front) + chain
H31; G5 assembly + phase-boundary contrast; G6 lead structure (A32
sign grid, closed values A_a(2), A_a(3), v^{a-1}=0, v^{a-2} = a-7 = 24).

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

DEFS = (1, 31)

def V_raw(t, w):
    """Raw 3-base-level closed form of V(L31)."""
    N = t * (w - 1)
    return (42 + 4 * C(N - 4, t) + 2 * (t - 1) * C(N - 4, t - 1)
            - 2 * C(N - 1, t) - (t - 31) * C(N - 1, t - 1)
            - 2 * C(N - 31, t) - (t - 1) * C(N - 31, t - 1))

# ------------------------------------------------ L(31) machinery ----------
NUML31_TPOLY = [
    [0],  # t^0
    [8222838654177922817725562880000000, 0],  # t^1
    [-33115387462887740717065450291200000, -32856317009350828611191871897600000, 0],  # t^2
    [60049389103858308369894040535040000, 117028800285808318708558198210560000, 59661955931231825607881869885440000, 0],  # t^3
    [-66097452048003363403485082460160000, -192986932636852162642286909890560000, -188931365743189614721698761809920000, -66210703751252180658443232337920000, 0],  # t^4
    [50052436434920906534126085488640000, 195091052236936320272637219102720000, 284557266721930937794076293816320000, 187120556996150618974914456084480000, 50790602454145981101966230728704000, 0],  # t^5
    [-27956691518922836224710493046906880, -136402812130114680691621724356239360, -265132450329211488536938458036633600, -258060064889274306515713184185958400, -128512448777986904008373931353088000, -28824923849268623633181108344954880, 0],  # t^6
    [12040754321429364309477234956660736, 70580419582835127702675319598850048, 171634285162746855757705334005297152, 222074414372902213034155860607180800, 162527753180092883351509686142586880, 65483054949016392748296926895415296, 12634347631726475943043902309679104, 0],  # t^7
    [-4123257155075936045020928754053376, -28222781131898441508792617745032448, -82445278221431822942389807008544512, -133315382943087032060983898467948800, -129319124848293169561058047694695680, -76007273112143070327765209325678336, -25835681064560025913820769714511104, -4405022871739542219437497239098112, 0],  # t^8
    [1147918889470810069896739759779840, 8985192863923631434096238844430080, 30651812060739957110918795990978304, 59513951770921581659422149061649664, 72043792698436671729615473075178240, 55939831131903506259166915277541120, 27532624499955756484861287373712640, 8126409552529240775753625925396224, 1248001314955270293583957684224384, 0],  # t^9
    [-264193635390025479555092700460800, -2327331306662468493374499988729344, -9080489256087933224267564613305088, -20585479483187229787258886255372544, -29899508376759894112521191576290560, -28922588514782483812214385873864960, -18740932115477403687203083214778624, -7951033765809580985168030055353088, -2081025726416872046261105353087104, -291931508578666603078910953076160, 0],  # t^10
    [50914227818381693252565064589824, 498448170538502316910590286985472, 2189100518223076688884473312761216, 5675809969994470130254416443139072, 9621688888195393052821274934787584, 11156472777409848543030812218378752, 8988628759548743222525475567448320, 5002709986909970719666814714996736, 1868744477049848735833286160294912, 440671795700296254258506185614784, 57074117824456714239546423926752, 0],  # t^11
    [-8298117744742631456501637595744, -89366733122960209195014829165280, -436255563833990267959578189634080, -1273258934638339197433359667057632, -2468117704983106494680482145685504, -3338202484159376169310631522124480, -3220173660736612829301050721253440, -2223836148890097237052874161291200, -1085834436384054112465444304779872, -362946093856582415589031097348704, -78076254459835769994201952189440, -9414037097939388681446218865040, 0],  # t^12
    [1152659345980219696844471916800, 13541152769962041322498650879200, 72728637084100379266951192164480, 235957716118514350666792311940000, 514824941610411886625124856302400, 795944003664957457902613781760000, 894959383921308394271417132812800, 739026906328440814238647639248960, 446770482493523657793073899177600, 194500305261433683142494868690400, 58919047183005564568792419555200, 11678097392599095678497104011600, 1319600958940506367814702150280, 0],  # t^13
    [-137274763061867556879319950800, -1746761107350377913815113295280, -10235379609164216139340440716880, -36539014714845164426168083128400, -88618607873239962125544190768800, -154182236657630389106066212730400, -198072728721188449420775890080960, -190484976057844919438379626451360, -137498640201388969769438056170000, -73945900264700797507221668706800, -29071318618295198487130876587600, -8063210882763099331085185489680, -1484594284216603080717383246280, -158064619518158067514739826900, 0],  # t^14
    [14079738142414966158145113840, 192890778424987241520075409920, 1224404039025782161443820585800, 4769124774973157010536563083840, 12727288612474077931479177755040, 24611326401365969689995242031360, 35569201922283259455984479274840, 39059092247976100253614470638400, 32802922247696176001371732266480, 21031749624101919294014177863680, 10190476720874124736107588055800, 3655398243869475769500765577920, 936148924587596010741533865600, 161207781606623711369154209940, 16244576149243775510117143530, 0],  # t^15
    [-1247677142707273537964543265, -18307987363893218803653002805, -125133964510589044114014133695, -528044740094476218702495471345, -1537595587172602847117978094735, -3271449965405709160067923389825, -5253825552963067817096064968835, -6487694149223719839183173647965, -6217105037481275434764471025965, -4632653764320613792694825443695, -2671695957577415930401380831405, -1178310515633651012417647153155, -388932999867159104842234212645, -92621413395545154786068035995, -15004016924215654230661883475, -1436335816531385126869200720, 0],  # t^16
    [95719591334993282994134400, 1497612323630494358056984275, 10964672527569626603151436665, 49825090252901604730693170585, 157187510133536835078801135165, 364900526873585465872169065785, 644680351246918748647643270565, 884348370038033222287538578005, 952496951311966726448668573545, 809212950951152708055217505955, 541724151287365441568614435995, 283881614381551204805418342555, 114927497191554342450083619015, 35155865917472171436140834835, 7831721343871764452478641415, 1199453521637380647841998360, 109433072437017926058681540, 0],  # t^17
    [-6363613319405364461146200, -105740000022819326182857615, -825523324263655601951415150, -4018603438411686098208027300, -13652747105909146890877286700, -34337423311885419091785704700, -66183633214006864819262784720, -99854103737989639993495745100, -119426436837796394344809899700, -113966107262563594341867070650, -86906578678643701044163539300, -52795937984082347775225452220, -25349869531839205779324424500, -9487049359646130644084473500, -2705699059465374980778805200, -566755547941659413108073300, -82427016732143856575589765, -7187084135057774925268200, 0],  # t^18
    [366569999121426867151680, 6446192064324893916247515, 53451241865433996537723075, 277475649872959452537666480, 1009905092947061543063348580, 2735273020503547248097799970, 5711392207705718427879235740, 9399292653387035357051249130, 12360439130106064987432027260, 13091665951844402033753619120, 11205659032820968579204705650, 7746417569336386293556740810, 4305672859856065471660221660, 1907364255482457487913446830, 663797711581470343154461500, 177420052606368523757116110, 35101358394552792195539460, 4867114768198807731003630, 406557788286074169567780, 0],  # t^19
    [-18273558548021511001980, -339015100627434794500395, -2975133342222192839191380, -16404431985206593108942665, -63672787472732157271535280, -184750076654817711524944290, -415406836609478050459168410, -740501548293964403765937690, -1061932153495092142583222370, -1236215439994964263025738040, -1173741030035306414230438890, -910001228669301279448639260, -574903078034198509525445490, -294349754588624927284899870, -121000020888244093400466990, -39357433541608633738435830, -9902779786793732219819370, -1857828689571208646579805, -246501542442762743284395, -19768074700118493696480, 0],  # t^20
    [786398529118973097600, 15348517008814301396175, 142108604466035089311585, 829328983878648196676655, 3419168522821748169632055, 10580074851747823984122210, 25484056379377327670573700, 48912522766414198671468780, 75963110890858677898988940, 96403648669046019103089690, 100554391064789652575097630, 86418963389251195969014450, 61171789284355838541720930, 35551698924057299879351040, 16861233531191071955636340, 6463190494437321649602780, 1973329719240034364917500, 469238675082649147488735, 83775372486586563482505, 10673579472178570241580, 823330517872629379860, 0],  # t^21
    [-29104756501288595400, -596091093843771706635, -5806396946000749312890, -35751513592025346132810, -156009230265108416545440, -512766284650692275356335, -1317102547595375421081630, -2707823989883035251254520, -4527181914857872213441680, -6220317734251307025968070, -7070298271635850687558980, -6671490892236493907891580, -5230575863287280030790720, -3402204844813402480607430, -1828811165072976972629820, -807158259817051411858680, -289673237130201687283560, -83323761590292886048815, -18789947238464808579810, -3202858004982247119690, -393191698347245854485, -29223294502598539200, 0],  # t^22
    [921370268452052640, 19756368495360927495, 201945497509024018035, 1308195451681804364250, 6023059359405162227010, 20953040792259523492545, 57165239595542216155875, 125318764943435362346190, 224392036442636607625080, 331828444322441877898230, 408206039347150079362470, 419529656182276858756980, 360876538755070878927660, 259734008511500119572690, 156048249338880973790430, 77920081533377627569740, 32122662931003517884440, 10828972728313871074515, 2943763400321444859015, 631470657993509544210, 103082134499044894050, 12236807207832468690, 877656111450011400, 0],  # t^23
    [-24764667228756390, -554775775689717465, -5937079430647477710, -40359983431477446165, -195501636905859797370, -717572068587323099865, -2072025145586089259280, -4824244012067280974745, -9209670140295156705030, -14582801419198159328610, -19301502046670639461380, -21459479741502609415050, -20092738021588092623100, -15852558717483295319850, -10526123003843572056360, -5865082967722418861850, -2729561117326965863370, -1054033047076259912805, -334631495169713154270, -86187270282398315745, -17635097497045884570, -2765149991781633885, -318654520400357505, -22086077735414160, 0],  # t^24
    [559517574595200, 13070003523617625, 146131377700807395, 1040046649531998615, 5286798020111860395, 20415353347099693125, 62194840764165176925, 153249596089943944305, 310676187078509909085, 524374980513411721980, 742945074912750373950, 888362319735849810150, 899300772880374794670, 771690632999439765690, 561081496707002256570, 344998725572927990850, 178798200441489850650, 77730816075523973505, 28167847842405892335, 8436226028941723155, 2062665941740521975, 403573041812365425, 60967790407190745, 6852241725114240, 459550204408620, 0],  # t^25
    [-10483481622120, -254904198459885, -2971793182074210, -22097318453411760, -117600215801241420, -476545288308739650, -1527325922981438580, -3970183418411221440, -8516774900743763940, -15262323871193983155, -23043777072700076550, -29483845831977844320, -32082718788612961560, -29742797284324111260, -23496166796431675320, -15797435291258899200, -9017130888200944080, -4353720346269952515, -1769787317853258990, -602184239659482480, -170242188401785500, -39560795779331970, -7418143399935060, -1083402719156160, -119474047723095, -7762307899320, 0],  # t^26
    [159899390784, 4040357605137, 49030283412513, 380149928802540, 2113630669079280, 8966897541058860, 30156461954228610, 82462022811858690, 186594058514223360, 353768251578415245, 566955126174068775, 772746377560256970, 899287914929021280, 895518225487095840, 763548685255557180, 557015388033211380, 346992341835597120, 184030249171580955, 82774448355591135, 31433736831045120, 10028987764876080, 2673198389321460, 590402872585890, 106321528400490, 15076474433280, 1645705166274, 103696231356, 0],  # t^27
    [-1933889244, -50705021577, -639421858188, -5160279589335, -29916271972080, -132590197888200, -466812720821070, -1339336073815740, -3187663178189490, -6373711614872745, -10804005149819310, -15624749346342435, -19360487637865530, -20604787685471160, -18853037376406380, -14824475794159920, -10001225802887280, -5773273379782155, -2841330416993640, -1187276006332845, -419476384924740, -124871889542400, -31237025445990, -6542022869460, -1133688452130, -157105663299, -17227134081, -1053805488, 0],  # t^28
    [17836160, 484572645, 6340581571, 53173544481, 320857463745, 1482715962000, 5453219871450, 16377701908230, 40893219969030, 85986184873875, 153676167527025, 234985506503475, 308794572830835, 349677093411810, 341621753010300, 287882959731300, 208944188691300, 130261665953835, 69491780861685, 31577813241975, 12163148829975, 3955093213500, 1084047902730, 251145951030, 49464832950, 8266015485, 1134117495, 128717996, 7651316, 0],  # t^29
    [-117800, -3311881, -44902182, -390708786, -2449819080, -11782580355, -45180063630, -141731808660, -370388917080, -816895590225, -1534920880350, -2473703929710, -3435310471320, -4122784928835, -4281534397350, -3847222056600, -2986651451160, -1997344218195, -1145699825010, -560446272750, -232160643000, -80819758305, -23493802410, -5699109780, -1168900200, -209473875, -33860106, -4789682, -611271, -35340, 0],  # t^30
    [496, 14413, 202209, 1823018, 11859626, 59267457, 236509767, 773453070, 2110963140, 4871844705, 9598962945, 16257918690, 23784197190, 30143764005, 33144157935, 31613886630, 26115906600, 18623364615, 11404133355, 5951083710, 2617939350, 956161635, 283707645, 66265290, 11646180, 1467531, 147123, 23734, 5818, 1386, 78, 0],  # t^31
    [-1, -30, -435, -4058, -27351, -141804, -587925, -2000700, -5691465, -13715130, -28268955, -50187150, -77119575, -102887280, -119346885, -120349800, -105306075, -79643250, -51725505, -28551510, -13172445, -4933500, -1412775, -259740, -1755, 18954, 7695, 1790, 267, 24, 0],  # t^32
]

A32_CS = [-1, -30, -435, -4058, -27351, -141804, -587925, -2000700, -5691465, -13715130, -28268955, -50187150, -77119575, -102887280, -119346885, -120349800, -105306075, -79643250, -51725505, -28551510, -13172445, -4933500, -1412775, -259740, -1755, 18954, 7695, 1790, 267, 24, 0]   # v^0..v^30 (v^30 coeff 0)

def A32(v):
    return (24*v**29 + 267*v**28 + 1790*v**27 + 7695*v**26 + 18954*v**25 - 1755*v**24
            - 259740*v**23 - 1412775*v**22 - 4933500*v**21 - 13172445*v**20
            - 28551510*v**19 - 51725505*v**18 - 79643250*v**17 - 105306075*v**16
            - 120349800*v**15 - 119346885*v**14 - 102887280*v**13 - 77119575*v**12
            - 50187150*v**11 - 28268955*v**10 - 13715130*v**9 - 5691465*v**8
            - 2000700*v**7 - 587925*v**6 - 141804*v**5 - 27351*v**4 - 4058*v**3 - 435*v**2
            - 30*v**1 - 1)

def pval(cs, x):
    r = 0
    for c in reversed(cs):
        r = r * x + c
    return r

def NumL31(t, v):
    r = 0
    for k in range(32, -1, -1):
        r = r * t + pval(NUML31_TPOLY[k], v)
    return r

def Dstar(t, v):
    p = t
    for i in range(30):
        p *= (t * v - i)
    return p

def dNum(t, v, k):
    """D^k NumL31 at t via binomial sum (k <= 32)."""
    s = 0
    for j in range(k + 1):
        if (k - j) % 2 == 0:
            s += comb(k, j) * NumL31(t + j, v)
        else:
            s -= comb(k, j) * NumL31(t + j, v)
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

# D_K_CS[k] = d_k(v) = D^k NumL31(4, v) as v-polynomial, k = 0..32.
def _build_dk():
    cs = list(NUML31_TPOLY)
    res = []
    for k in range(33):
        val = [0]
        for j, c in enumerate(cs):
            if any(x != 0 for x in c):
                val = vadd(val, vscale(c, 4**j))
        res.append(val)
        cs = tpoly_delta(cs)
    return res
D_K_CS = _build_dk()

E_TABLE = {2: 71, 3: 189}
M_TABLE = {2: 25, 3: 29}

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

# below(t, v) via the Pascal form: V >= 1 <=> C*Num + 41 D* >= 0
def below_fast(t, v):
    N = t * (v + 1)
    return C(N - 31, t - 1) * NumL31(t, v) + 41 * Dstar(t, v) >= 0

# H31(t, v) = (tv-30)t^30 - (t+1)(t+2)^30 as t-poly at fixed v (ascending)
def H31_cs(v):
    h = [0]*32
    b30 = [comb(30, j) * 2**(30 - j) for j in range(31)]   # (t+2)^30
    for j in range(31):
        h[j + 1] += b30[j]
        h[j] += b30[j]
    cs = [0]*32
    cs[31] += v
    cs[30] += -30
    for j in range(32):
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
    for t in range(4, 43):
        for w in range(4, 32):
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

@gate("G2_lemma_P_L31")
def g2():
    # hardcoded table == independent constructor (build_NumL_a(31), K8303 G6)
    built = build_NumL_a(31)
    assert len(built) == len(NUML31_TPOLY), (len(built), len(NUML31_TPOLY))
    for k in range(len(NUML31_TPOLY)):
        assert built[k] == NUML31_TPOLY[k], (k, built[k], NUML31_TPOLY[k])
        CHECKS[0] += 1
    # Pascal identity on grid
    for t in range(31, 44):
        for w in range(4, 16):
            v = w - 2
            N = t * (w - 1)
            V = V_raw(t, w)
            Ds = Dstar(t, v)
            assert Ds > 0, (t, w)
            n = N - 31
            assert n - t + 1 == t * v - 30, (t, w)
            lhs = V * Ds
            rhs = C(n, t - 1) * NumL31(t, v) + 42 * Ds
            assert lhs == rhs, (t, w)
            CHECKS[0] += 2
    # t^32 lead: A32(v) and its structural form
    for v in range(1, 15):
        assert pval(NUML31_TPOLY[32], v) == A32(v), v
        assert A32(v) == 2*v**3*(v+1)**27 - (v+1)**30 - v**30, v
        CHECKS[0] += 2
    # D^32 constant
    for v in range(1, 15):
        assert dNum(4, v, 32) == 263130836933693530167218012160000000 * A32(v), v
        assert dNum(9, v, 32) == dNum(4, v, 32), v
        CHECKS[0] += 2
    # t^0 coefficient zero
    for v in range(2, 5):
        assert NumL31(0, v) == 0, v
        CHECKS[0] += 1

@gate("G3_lemma_U31up_never_exit")
def g3():
    # d_k identities: symbolic v-polys match binomial-sum evaluation
    for k in range(0, 33):
        for v in range(2, 41):
            assert pval(D_K_CS[k], v) == dNum(4, v, k), (k, v)
            CHECKS[0] += 1
    # universal positivity for v >= 4 (sound dominance bound + grid); the
    # a=31 TRIPLE ADVANCE (K8325 L2 lifetime(v)=v+1 law fires for v=2,
    # v=4 AND v=5 at once): d_0 equality KEEPS {4,5,6} (ELEVENTH, SEVENTH,
    # THIRD instances; d_0 positivity from v = 7); the v=4 t-deepened
    # front ADVANCES to {0,1,2} (d_1(4) = d_2(4) = 0, Num(4,4) = Num(5,4)
    # = Num(6,4) = 0, SIXTH deepened instance, FIRST three-point seed —
    # d_1 positivity moves to v = 6, d_2 positivity to v = 5) AND the
    # v=5 front ADVANCES to {0,1} (d_1(5) = 0, Num(4,5) = Num(5,5) = 0,
    # FIRST v=5 two-point seed)
    assert pval(D_K_CS[0], 4) == 0, "d0(4) must be 0 (v=4 equality seed)"
    assert pval(D_K_CS[0], 5) == 0, "d0(5) must be 0 (v=5 equality seed)"
    assert pval(D_K_CS[0], 6) == 0, "d0(6) must be 0 (v=6 seed {0}, second instance: seed(6)=29)"
    assert pval(D_K_CS[1], 4) == 0, "d1(4) must be 0 (v=4 front {0,1,2}, first t-deepening)"
    assert pval(D_K_CS[1], 5) == 0, "d1(5) must be 0 (v=5 front {0,1}, first instance)"
    assert pval(D_K_CS[2], 4) == 0, "d2(4) must be 0 (v=4 front {0,1,2}, second t-deepening)"
    CHECKS[0] += 6
    nb = positive_forall_ge(D_K_CS[0], 7)
    BOUNDS["up_d0_nb"] = nb
    assert nb <= 4000, (0, nb)
    CHECKS[0] += 1
    for k in range(1, 33):
        nb = positive_forall_ge(D_K_CS[k], 6 if k == 1 else (5 if k == 2 else 4))
        BOUNDS[f"up_d{k}_nb"] = nb
        assert nb <= 4000, (k, nb)
        CHECKS[0] += 1
    # D^32 > 0 for v >= 4
    nbA = positive_forall_ge(A32_CS, 4)
    BOUNDS["up_A32_nb"] = nbA
    # direct grid corroboration far beyond nb
    for v in range(4, 2001):
        assert A32(v) > 0, v
        CHECKS[0] += 1
    assert pval(D_K_CS[0], 4) == 0
    assert pval(D_K_CS[0], 5) == 0
    assert pval(D_K_CS[0], 6) == 0
    assert pval(D_K_CS[1], 4) == 0
    assert pval(D_K_CS[1], 5) == 0
    assert pval(D_K_CS[2], 4) == 0
    for v in range(7, 2001):
        assert pval(D_K_CS[0], v) > 0, (0, v)
        CHECKS[0] += 1
    for k in range(1, 33):
        for v in range(6 if k == 1 else (5 if k == 2 else 4), 2001):
            assert pval(D_K_CS[k], v) > 0, (k, v)
            CHECKS[0] += 1
    # step identity D^k(t+1) = D^k(t) + D^{k+1}(t)
    for k in range(0, 32):
        for v in range(4, 25):
            for t in range(4, 30):
                assert dNum(t + 1, v, k) == dNum(t, v, k) + dNum(t, v, k + 1), (k, v, t)
                CHECKS[0] += 1
    # ascending corroboration: Num non-negative and increasing on [4, 300]
    # (v=4 keeps the DEEPENED three-point equality Num(4,4) = Num(5,4) =
    # Num(6,4) = 0 — sixth deepened instance: flat at t=5,6, strictly
    # increasing from t=7; v=5 keeps the two-point seed Num(4,5) =
    # Num(5,5) = 0, strictly increasing from t=6; v=6 keeps its seed
    # Num(4,6) = 0, strictly increasing from t=5)
    for v in range(4, 41):
        prev = NumL31(4, v)
        if v in (4, 5, 6):
            assert prev == 0, v
        else:
            assert prev > 0, v
        if v == 4:
            assert NumL31(5, v) == 0, v
            assert NumL31(6, v) == 0, v
            prev = NumL31(6, v)
            lo = 7
        elif v == 5:
            assert NumL31(5, v) == 0, v
            prev = NumL31(5, v)
            lo = 6
        else:
            lo = 5
        for t in range(lo, 301):
            cur = NumL31(t, v)
            assert cur > prev, (v, t)
            prev = cur
        CHECKS[0] += 1
    # V-level: V >= 42 on a grid
    for v in range(4, 26):
        w = v + 2
        for t in range(4, 81):
            assert V_raw(t, w) >= 42, (v, t)
            CHECKS[0] += 1
    # engine end-to-end
    for v in range(4, 21):
        w = v + 2
        for t in (4, 10, 50, 100):
            rows = profile_of(DEFS, t, w)
            assert B_of(rows, t) is not None and B_of(rows, t) < phi5(t, w), (v, t)
            CHECKS[0] += 1

@gate("G4_lemma_U31down_finite_classes")
def g4():
    for v in range(2, 4):
        e = E_TABLE[v]
        m = M_TABLE[v]
        BOUNDS[f"v{v}_m"] = m
        # (1) m(v) structure (zero fronts at a=31: v=2 ADVANCES to the
        # 7-level front {0,1,2,3,4,5,6} (FIRST 7-level instance; the
        # every-3 advance rule FIRED at a=31 as predicted: 16, 19, 22,
        # 25, 28, 31); v=3 KEEPS the 4-level front {0,1,2,3} (THIRD
        # 4-level instance; the every-4 advance rule fires next at a=33);
        # Num(4,v) = 0 for both seeds the single crossing Num >= 0 on
        # [4, e] from equality at t=4)
        assert dNum(4, v, 0) >= 0, (v, 0)
        k_lo = 1
        if dNum(4, v, 0) == 0:
            if dNum(4, v, 1) == 0:
                if dNum(4, v, 2) == 0:
                    if dNum(4, v, 3) == 0:
                        if dNum(4, v, 4) == 0:
                            if dNum(4, v, 5) == 0:
                                if dNum(4, v, 6) == 0:
                                    assert v == 2, (v, 6)
                                    k_lo = 7
                                else:
                                    assert v == 2, (v, 5)
                                    k_lo = 6
                            else:
                                assert v == 2, (v, 4)
                                k_lo = 5
                        else:
                            assert v == 3, (v, 3)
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
        for k in range(m + 1, 33):
            assert dNum(4, v, k) < 0, (v, k)
            CHECKS[0] += 1
        assert A32(v) < 0, v
        CHECKS[0] += 1
        # (2) D^k < 0 on [4, 400] for k > m (descending induction corroboration)
        for k in range(m + 1, 33):
            for t in range(4, 401):
                assert dNum(t, v, k) < 0, (v, k, t)
                CHECKS[0] += 1
        # (3) tail dominations
        cs_t = [pval(NUML31_TPOLY[k], v) for k in range(33)]
        nb_num = nb_per_term(cs_t, False)
        BOUNDS[f"v{v}_nbNum"] = nb_num
        assert nb_num <= 500000, (v, nb_num)
        cs_m = list(NUML31_TPOLY)
        for _ in range(m):
            cs_m = tpoly_delta(cs_m)
        cs_m_v = [pval(c, v) for c in cs_m]
        nb_m = nb_per_term(cs_m_v, False)
        BOUNDS[f"v{v}_nbDm"] = nb_m
        assert nb_m <= 500000, (v, nb_m)
        # (4) single crossings: Num >= 0 exactly on [4, e]; D^m + then -
        states = [1 if NumL31(t, v) >= 0 else 0 for t in range(4, nb_num + 1)]
        trans = [i for i in range(1, len(states)) if states[i] != states[i - 1]]
        assert len(trans) == 1 and states[0] == 1, (v, trans)
        assert trans[0] + 4 - 1 == e, (v, trans, e)
        assert NumL31(e, v) >= 0 and NumL31(e + 1, v) < 0, (v, e)
        CHECKS[0] += 4
        stm = [1 if tpoly_at(cs_m, t, v) >= 0 else 0 for t in range(4, nb_m + 1)]
        transm = [i for i in range(1, len(stm)) if stm[i] != stm[i - 1]]
        assert len(transm) == 1 and stm[0] == 1, (v, "Dm", transm)
        CHECKS[0] += 1
        # intermediate D^k (k < m) single crossing
        cs_k = list(NUML31_TPOLY)
        for k in range(0, m):
            stk = [1 if tpoly_at(cs_k, t, v) >= 0 else 0
                   for t in range(4, min(nb_num, 4000) + 1)]
            trk = [i for i in range(1, len(stk)) if stk[i] != stk[i - 1]]
            assert len(trk) == 1 and stk[0] == 1, (v, k, trk)
            CHECKS[0] += 1
            cs_k = tpoly_delta(cs_k)
        # (5) chain: H31 >= 0 for t >= nb_H; t0 = max(e+1, nb_H); C > 41 D* at t0
        hcs = H31_cs(v)
        nb_h = nb_per_term(hcs, True)
        BOUNDS[f"v{v}_nbH"] = nb_h
        t0 = max(e + 1, nb_h)
        n0 = t0 * (v + 1) - 31
        assert C(n0, t0 - 1) > 41 * Dstar(t0, v), (v, t0)
        BOUNDS[f"v{v}_t0"] = t0
        CHECKS[0] += 1
        # ratio step identities on a grid
        for t in range(t0, t0 + 40):
            n = t * (v + 1) - 31
            assert C(n + v + 1, t) >= C(n, t), (v, t)
            assert C(n, t) * t == C(n, t - 1) * (t * v - 30), (v, t)
            assert Dstar(t + 1, v) * t**31 <= Dstar(t, v) * (t + 1) * (t + 2)**30, (v, t)
            assert (t * v - 30) * t**30 >= (t + 1) * (t + 2)**30, (v, t)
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
        assert E_TABLE[v] == {2: 71, 3: 189}[v]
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
    for t in range(4, 43):
        for w in range(4, 17):
            v = w - 2
            rows = profile_of(DEFS, t, w)
            below = (B_of(rows, t) is not None and B_of(rows, t) < phi5(t, w))
            expected = (t <= E_TABLE[v]) if v <= 3 else True
            assert below == expected, (t, w)
            assert below == (V_cf(DEFS, t, w) >= 1), (t, w)
            assert below == (V_raw(t, w) >= 1), (t, w)
            CHECKS[0] += 3
    # phase-boundary contrast: v=3 exits at 189; v=4 never exits
    assert below_fast(189, 3) and not below_fast(190, 3)
    CHECKS[0] += 2
    for t in (190, 1900, 19000):
        assert NumL31(t, 4) > 0, t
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
    (Same constructor as K8303 G6 / K8305-K8328 G2; independence check for a=31.)"""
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
    # A32 = A_a with a=31: structural form already asserted in G2; here the
    # v*(31) = 4 observation grid and the universal small-v closed values.
    for v in range(2, 4):
        assert A32(v) < 0, v
        CHECKS[0] += 1
    for v in range(4, 2001):
        assert A32(v) > 0, v
        CHECKS[0] += 1
    # universal closed values (general ladder lead lemma, K8303):
    # A_a(2) = -11*3^{a-4} - 2^{a-1}, A_a(3) = -10*4^{a-4} - 3^{a-1}
    assert A32(2) == -11 * 3**27 - 2**30, A32(2)
    assert A32(3) == -10 * 4**27 - 3**30, A32(3)
    CHECKS[0] += 2
    # v^{a-1} coefficient 0 and v^{a-2} coefficient a-7 (a=31: v^30 -> 0, v^29 -> 24)
    assert A32_CS[30] == 0 and A32_CS[29] == 24, A32_CS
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
