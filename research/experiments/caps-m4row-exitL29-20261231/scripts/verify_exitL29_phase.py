"""verify_exitL29_phase.py — CAPS cross-divisor m=4 row L(29)=(29,1), d=2 side:
the twenty-second finite-v PHASE-TRANSITION EXIT theorem EXITL29-P. L(29)
exits for v in [2,3] with e(v) = 66, 176 and NEVER EXITS for v >= 4
(below-Phi(5) for every t >= 4). Twenty-second instance; the boundary
REPEATS at v=4 for the ELEVENTH time — the 2-element finite class is
maintained eleven times in a row (support 22 instances, a=8..29).
SIXTEENTH CONSECUTIVE VSTAR-A HIT (v_A(a) = 4 for all a >= 18, K8310).
OBSERVATIONS AT a=29 (ALL TWELVE K8325 SHARP PREDICTIONS CONFIRMED by the
constructor precheck): (i) e(2) = 66 (+3, a NON-glitch year — the
K8325 L5 chain structure keeps a=29 off the glitch-year list; the next
predicted glitch years are 30, 32, 34, ... of the even chain 28..38).
The e(2) sequence 12, 15, 18, 21, 23, 26, 29, 31, 34, 36, 39, 41, 44,
46, 49, 51, 54, 56, 58, 61, 63, 66 for a=8..29 (increments +3,3,3,2,3,
3,2,3,2,3,2,3,2,3,2,3,2,2,3,2,3). (ii) THE m(2) SHIFTED a-5 RULE GETS A
SEVENTH SUPPORT POINT: m(2) = 24 = a-5 (no stall at a=29; the K8325 L3
stall law predicts the next stall at a=30 — the FIRST stall-judgment
year), and m(3) = 27 = a-2 continues for the TENTH time. (iii) THE v=6
SEED {0} APPEARS (FIRST instance; the K8325 L1 seed(v)=4v+5 law fires
exactly at a=29=4*6+5; the G3 d_0 equality set EXTENDS to v in {4,5,6}
and d_0 positivity starts from v=7); the v=2 front KEEPS the 6-level
front {0,1,2,3,4,5} (SECOND 6-level instance; the every-3 advance rule
fires next at a=31); v=3 ADVANCES to the 4-LEVEL FRONT {0,1,2,3} (the
every-4 advance rule FIRED at a=29 exactly as the K8325 L2
lifetime(v)=v+1 law predicted; the G4 k_lo=4 branch fires for v=3); the
deepened v=4 FRONT {0,1} IS KEPT (FOURTH deepened instance): d_0(4,4) =
d_1(4,4) = 0 (Num(4,4) = Num(5,4) = 0) with d_2(4,4) > 0; the v=5 seed
{0} is kept (FIFTH instance, d_1(4,5) > 0). Num(4,2) = Num(4,3) = 0
seeds both finite single crossings from equality at t=4. e(3) = 176
(previous 169, +7 — the K8325 L6 alternation continues; the next
double-6 pair is predicted at (63,64)). Final sequential ratio
e(3)/e(2) = 176/66 = 2.6667 (the increase at a=28 REVERSES back to a
decrease). A30(3) = -11281875860881201 < 0 < A30(4) = +822012077592931439
(sign flip stays at v=4). Degenerate region tv <= 27: the ALL-v tracked
set (K8323 lesson) is TWENTY-TWO points — (4,2),(4,3),(4,4),(4,5),(4,6),
(5,2),(5,3),(5,4),(5,5),(6,2),(6,3),(6,4),(7,2),(7,3),(8,2),(8,3),(9,2),
(9,3),(10,2),(11,2),(12,2),(13,2) — the growth vs L(28) is exactly the
new (9,3) (tv = 27) as predicted; the legacy v in {2,3,4} subset KEEPS
NINETEEN points (growth +1: a-2 = 27 = 9*3 admits the new v=3 point).

THEOREM EXITL29-P (universal, hand proof + machine corroboration).
For q >= 4 (t = q-1 >= 4), w >= 4 (v = w-2 >= 2), N = t(w-1):
    V(L29) = 40 + 4C(N-4,t) + 2(t-1)C(N-4,t-1) - 2C(N-1,t) - (t-29)C(N-1,t-1)
             - 2C(N-29,t) - (t-1)C(N-29,t-1)            (raw, 3 base levels)
    V*D* = C(N-29,t-1)*NumL29 + 40*D*,  D* = t(tv)(tv-1)...(tv-27) > 0
    NumL29 = A30(v) t^30 + ... (degree 30 in t; closed form below)
    A30(v) = 2v^3(v+1)^25 - (v+1)^28 - v^28
           = 22*v**27 + 222*v**26 + 1324*v**25 + 4825*v**24 + 7980*v**23 - 22540*v**22
             - 222640*v**21 - 944955*v**20 - 2820950*v**19 - 6585590*v**18 - 12559380*v**17
             - 20021155*v**16 - 27041560*v**15 - 31201800*v**14 - 30904640*v**13
             - 26335805*v**12 - 19311030*v**11 - 12161710*v**10 - 6552700*v**9
             - 3001845*v**8 - 1158740*v**7 - 372140*v**6 - 97680*v**5 - 20425*v**4
             - 3274*v**3 - 378*v**2 - 28*v**1 - 1
    A30 < 0 for v in [2,3], A30 > 0 for v >= 4.  D^30 NumL29 = 30!*A30(v).

  (a) Lemma U29-up (v >= 4): d_k(v) := D^k NumL29(4,v) > 0 for k = 2..30
      and d_0, d_1 >= 0 with equality ONLY at v=4 (d_0 = d_1 = 0 — the
      KEPT deepened two-point seed Num(4,4) = Num(5,4) = 0), at v=5
      (d_0 = 0, fifth seed instance) and at v=6 (d_0 = 0, FIRST v=6 seed
      instance — the seed(v)=4v+5 law fires at a=29); D^30 = 30!*A30(v)
      > 0. Ascending induction => NumL29 non-negative and strictly
      increasing from t=6 (v=4) / t=5 (v >= 5) => V >= 40 => below for
      ALL t >= 4. NEVER EXIT.
  (b) Lemma U29-down (v in [2,3]): m(v) = 24 (v=2, shifted a-5 rule
      SEVENTH support point), 27 (v=3, a-2 rule TENTH instance).
      Descending induction above m; single crossings below. NumL29 >= 0
      <=> [4, e_num(v)]. Zero fronts: v=2 KEEPS {0,1,2,3,4,5} (SECOND
      6-level instance), v=3 ADVANCES to {0,1,2,3}; both seed single
      crossings from equality at t=4.
  (c) Assembly: chain R(t) = C(N-29,t-1)/D*(t,v) non-decreasing from
      t0(v) = max(e+1, nb_H) via H29(t,v) = (tv-28)t^28 - (t+1)(t+2)^28
      >= 0; base C > 39 D* at t0 => NOT beyond; window scanned.
      below <=> [4,e(v)].
  (d) Lead structure: A30(v) = A_a(v), a=29 in the K8303 general ladder
      lead lemma (v^{a-2} coefficient a-7 = 22); hardcoded table
      cross-checked against build_NumL_a(29).

Gates: G1 engine regression; G2 Pascal identity + closed form (hardcoded ==
constructor) + D^30 constant + t^30 lead + t^0 zero; G3 U29-up (v >= 4,
with the d_0(4)=0 / d_0(5)=0 / d_0(6)=0 and d_1(4)=0 equality-seed
exceptions, fourth deepened instance); G4 U29-down (v in [2,3], v=2 KEEPS
the 6-level front, v=3 ADVANCES to the 4-level front k_lo=4 — the branch
fires for v=3) + chain H29; G5 assembly + phase-boundary contrast; G6
lead structure (A30 sign grid, closed values A_a(2), A_a(3), v^{a-1}=0,
v^{a-2} = a-7 = 22).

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

DEFS = (1, 29)

def V_raw(t, w):
    """Raw 3-base-level closed form of V(L29)."""
    N = t * (w - 1)
    return (40 + 4 * C(N - 4, t) + 2 * (t - 1) * C(N - 4, t - 1)
            - 2 * C(N - 1, t) - (t - 29) * C(N - 1, t - 1)
            - 2 * C(N - 29, t) - (t - 1) * C(N - 29, t - 1))

# ------------------------------------------------ L(29) machinery ----------
NUML29_TPOLY = [
    [0],  # t^0
    [8841761993739701954543616000000, 0],  # t^1
    [-35027999979859805266492784640000, -34689591101959839660760104960000, 0],  # t^2
    [62262192842035613491057459200000, 121019388469041658544172564480000, 61678866058563535570637291520000, 0],  # t^3
    [-66951000306085302338993639424000, -194993648124662507058826481664000, -190374269996444260088614146048000, -66835029042085710817068134400000, 0],  # t^4
    [49361465831621147825759587123200, 191963707232414688682870638182400, 279176556558049088166461192601600, 183129943962251545578270226022400, 49910824571091938554895646105600, 0],  # t^5
    [-26751280755793398822580822142976, -130249117684535059886027453779968, -252471157244228008031041515110400, -244951623561546467492922564157440, -121752710858728299877429055016960, -27485304697063676626489854498816, 0],  # t^6
    [11139316913434780466101123891200, 65167287331096609081454789701632, 158061379149804862934565363929088, 203857316901569823059118987509760, 148705410958847183369124419788800, 59847606206709633948433491671040, 11648270194948933130100220945920, 0],  # t^7
    [-3674201658710345201899117607040, -25100947895205213513370786914432, -73146805546379596359597477369216, -117915472589757733893448578204288, -113975055573632253656732451899520, -66773366081100850848560410976640, -22693636317708222554741045811840, -3911522825269688765604238579968, 0],  # t^8
    [981347603630155088295475765440, 7666872462991732568125796771328, 26093379390775379985295795929984, 50514128119981980755399112107904, 60933013730366403531754011333888, 47133075003908859169182214819200, 23128105657076713380042785443968, 6832751148594926499488539401216, 1062821240671766094414079181568, 0],  # t^9
    [-215760462268683520394805979744, -1897082833366344051868921947232, -7384956169837293844387812992832, -16694284346242290075641850913536, -24164052310831914511885904721600, -23282300734225372096975266135744, -15026479166253537599480541935232, -6357846401276144394527620442112, -1667520343372779956381102881440, -237335278073365389826254026560, 0],  # t^10
    [39539238727270799376544542000, 386347236717295973986770972640, 1692962481546965951314115269520, 4377358609655651040543305326880, 7395607556264885156803459287520, 8541434660490912649732848390080, 6852034107941112143073726349600, 3798114170002197742081926643520, 1415472047992095385448418768880, 334888084610798009584822569920, 44071251725658573879805608640, 0],  # t^11
    [-6097272817323042122728617800, -65536510347579187455903232440, -319208151264821059726300115080, -929123863294947232515186710280, -1795118649054765642426344349120, -2418461660446505357773144828080, -2322589898130338188453082058000, -1596508500782113104045609924240, -776340093426740009735685518280, -259009007395244194020091268120, -55971488766671582946749450840, -6866084834614482611069069200, 0],  # t^12
    [796974693974455191377937300, 9343882208946679834347022960, 50072006960039599846528946720, 162015667183834707410571170360, 352350457039614417159706056500, 542646482093563592494573720600, 607419303195091982519461533920, 499110535799913843547794107440, 300232451079393781818236092220, 130171071639354068526280660000, 39377722990692370391829004800, 7850514436315601008083729600, 903492381405784099148597200, 0],  # t^13
    [-88776380550648116217781890, -1127301810601108402264694170, -6590416310551350537533041200, -23463785113772300821620883540, -56724426987518054596898302390, -98313643055759318924573284470, -125734002563062753661988723900, -120303370469465770803557150040, -86366358636755425597262481390, -46201970334778806793040016870, -18090268256889089280435617080, -5013270570859183992493960980, -929659184033900840610537070, -100902581332750611727940500, 0],  # t^14
    [8459574446076318147830625, 115646611908064094499115870, 732362466747224155230300865, 2844870134117267099371654450, 7567721775904462452106277885, 14578267235940798993966032230, 20974587403528390803251592765, 22913718354870772191202110330, 19133446366981136060241342675, 12194077005742369786232609370, 5875252840831245266532405235, 2099034402028522414247761270, 537412113010519626757763215, 93335079327315223368483500, 9595082310583266955258390, 0],  # t^15
    [-691254538651580660999025, -10120633884054962854538920, -69007147506254984995816145, -290398431548135083703711720, -842875708048682749567481865, -1786496419155051535074702600, -2856157856793094891717700845, -3508541368198208181245969640, -3342353007194121401481193215, -2474514654126296438855113080, -1417685611688499245436542275, -621521156243857178420476280, -204335194761515942592330995, -48675849386559087455772120, -7964020087504712959716870, -778277472401893151022670, 0],  # t^16
    [48487623689430693038025, 756869979209066107329880, 5527593311139805366770780, 25047735827492148904244950, 78762639492943421636703500, 182140867104036721143490650, 320340734704968141340380340, 437117409909085741340290390, 467958250397354186717001150, 394879611602183043853448250, 262435650877763218435284100, 136526852779221365952202290, 54919797352598773911210940, 16733595004588953771429950, 3731217263182132593883500, 578063163943378814987320, 53866243518284401756420, 0],  # t^17
    [-2918939500751087661105, -48384897694532342306890, -376773724540691574474280, -1828838803378655931682090, -6192677694118729781751510, -15514532720969862604583000, -29767286122856529946635040, -44672060884092512654233190, -53099248114663389857175100, -50317101090002866157644320, -38073429344288658204716260, -22940333169350102322422710, -10926008467246930917999490, -4060926627528346141242480, -1153620422679970453761560, -242027333491006071882490, -35668697342404772579150, -3177800479670319139480, 0],  # t^18
    [150566737512021319125, 2641064993879565372730, 21840993244503711079655, 113045128233244580554070, 410048221130855736185620, 1106220032633165547225800, 2299193272206551785422540, 3763389219465774578610840, 4917970375756527595213110, 5171398692804610820614060, 4390460626859185319862850, 3008097703765528000845140, 1656399895188229399366340, 727141088157077834454760, 251164676140709286579260, 66865121975929867471800, 13259015514914909042205, 1866679605030818232180, 159375122487240317290, 0],  # t^19
    [-6634460278534540725, -122760035673920086780, -1074328804643904026175, -5905579091922502259080, -22842583222142900353380, -66012887902812564980820, -147732986602339618962440, -261904219338071662524900, -373188809719163585179890, -431223227924179424073340, -405969715038834278785310, -311764341722889492561540, -194926748201484669432400, -98731995194132431944540, -40170331442509785557040, -12957904844572929278060, -3247108804215061451505, -611047188670794211800, -82514034626105676550, -6765281284972875610, 0],  # t^20
    [248526574856284725, 4837279284766605820, 44657902365866473750, 259793621965367850250, 1067256183954389813725, 3288884766593356997550, 7884013174358433159080, 15047561256163612253000, 23216989205671731434250, 29240701697434854140800, 30232482532708264251300, 25723031129291915095820, 18004666170789113637250, 10337058568806068456500, 4841233044492314269800, 1833768144567707882600, 554649865453261278305, 131329849362329920500, 23540100666326653750, 3061407353597296880, 241482764218561360, 0],  # t^21
    [-7860403394108265, -160525709740794970, -1558937526595074890, -9567282804173257130, -41595043155582642935, -136136459386035315790, -347972316720041184380, -711310592400090790360, -1181295457444717469690, -1610443183671965680180, -1813916574808797581980, -1693701821938333055420, -1312061197038587728590, -842042640485355477740, -446084008284506843680, -193952090616217069400, -68634148436310552205, -19529028522580635410, -4383796283410033930, -751046644330440810, -94476149818155930, -7181482393899220, 0],  # t^22
    [207912996295875, 4444772967208210, 45290802940474575, 292391428589670190, 1341069059538515725, 4645044608285437950, 12609224842916687865, 27480474504100135650, 48869025164638637310, 71688016622955549300, 87362500221836475350, 88806211332928952460, 75426145290590500250, 53502771710651660540, 31623744818811052050, 15512725035137804100, 6279193479743390415, 2080971248591381850, 558398110567453035, 119175456208565350, 19581977978970825, 2394552169346260, 175669397926090, 0],  # t^23
    [-4539323721075, -101370715803760, -1081287577484815, -7324450382314120, -35339126388925865, -129127336351941400, -370934156486239665, -858444360197711760, -1627280180326997130, -2555417267569013760, -3349532893394789750, -3681686487176400560, -3401341614225639890, -2642018645899019920, -1723045749802181090, -940737419170929600, -428163350575463415, -161567424044423760, -50202241558980555, -12722850863764360, -2587985651703925, -409311539748760, -48965323081730, -3471655344130, 0],  # t^24
    [80328850875, 1870288675840, 20839452943760, 147770097003290, 748069081685310, 2875311735516990, 8712831512437360, 21335644157309790, 42939523956273285, 71858740409132490, 100789860425972960, 119090567578669540, 118870877152633060, 100320402227785740, 71527569674739360, 42988904304406940, 21704381985958485, 9165899700255540, 3222111876374160, 937891920147490, 224495881011710, 43608998253590, 6667435019760, 787399121400, 54021517780, 0],  # t^25
    [-1122686019, -27204516742, -316028086020, -2340822262990, -12404541278180, -50024297007300, -159442959948580, -411809973543430, -876801635866035, -1557433849197270, -2327038018745660, -2940643400831100, -3152850085983920, -2871674651340040, -2221081056219480, -1456065314430620, -806558875789865, -376003081364130, -146879916342060, -47893237954870, -13000847137740, -2931075379540, -544438587620, -80964308190, -9581629450, -636855424, 0],  # t^26
    [11921175, 300148918, 3628726297, 28021604650, 155107914450, 654741402500, 2189357467990, 5947092134060, 13352864315725, 25085344642050, 39768128934875, 53505456338030, 61306814979020, 59915038037400, 49935459525700, 35430929117000, 21335179024705, 10856149518170, 4644506214975, 1662752520550, 496800477250, 124104843940, 26097275910, 4634669900, 678238075, 82897100, 5343670, 0],  # t^27
    [-90335, -2359668, -29640569, -238200512, -1374552250, -6060377900, -21210131490, -60436118820, -142685483985, -282600241000, -473651135375, -675785950780, -823786654840, -859454175320, -767382269500, -585359140200, -380154150705, -209117793540, -96780220295, -37387075000, -11965040450, -3161482940, -695754370, -131454260, -22197375, -3310560, -454170, -28422, 0],  # t^28
    [435, 11772, 153406, 1280846, 7691477, 35350450, 129210460, 385288180, 953995955, 1986232160, 3508262450, 5289015370, 6831754285, 7574534110, 7208210120, 5876339000, 4087472945, 2410308460, 1193503810, 489527170, 163102775, 42926510, 8580380, 1247380, 138985, 19960, 4622, 1184, 72, 0],  # t^29
    [-1, -28, -378, -3274, -20425, -97680, -372140, -1158740, -3001845, -6552700, -12161710, -19311030, -26335805, -30904640, -31201800, -27041560, -20021155, -12559380, -6585590, -2820950, -944955, -222640, -22540, 7980, 4825, 1324, 222, 22, 0],  # t^30
]

A30_CS = [-1, -28, -378, -3274, -20425, -97680, -372140, -1158740, -3001845, -6552700, -12161710, -19311030, -26335805, -30904640, -31201800, -27041560, -20021155, -12559380, -6585590, -2820950, -944955, -222640, -22540, 7980, 4825, 1324, 222, 22, 0]   # v^0..v^28 (v^28 coeff 0)

def A30(v):
    return (22*v**27 + 222*v**26 + 1324*v**25 + 4825*v**24 + 7980*v**23 - 22540*v**22
            - 222640*v**21 - 944955*v**20 - 2820950*v**19 - 6585590*v**18 - 12559380*v**17
            - 20021155*v**16 - 27041560*v**15 - 31201800*v**14 - 30904640*v**13
            - 26335805*v**12 - 19311030*v**11 - 12161710*v**10 - 6552700*v**9
            - 3001845*v**8 - 1158740*v**7 - 372140*v**6 - 97680*v**5 - 20425*v**4
            - 3274*v**3 - 378*v**2 - 28*v**1 - 1)

def pval(cs, x):
    r = 0
    for c in reversed(cs):
        r = r * x + c
    return r

def NumL29(t, v):
    r = 0
    for k in range(30, -1, -1):
        r = r * t + pval(NUML29_TPOLY[k], v)
    return r

def Dstar(t, v):
    p = t
    for i in range(28):
        p *= (t * v - i)
    return p

def dNum(t, v, k):
    """D^k NumL29 at t via binomial sum (k <= 30)."""
    s = 0
    for j in range(k + 1):
        if (k - j) % 2 == 0:
            s += comb(k, j) * NumL29(t + j, v)
        else:
            s -= comb(k, j) * NumL29(t + j, v)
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

# D_K_CS[k] = d_k(v) = D^k NumL29(4, v) as v-polynomial, k = 0..30.
def _build_dk():
    cs = list(NUML29_TPOLY)
    res = []
    for k in range(31):
        val = [0]
        for j, c in enumerate(cs):
            if any(x != 0 for x in c):
                val = vadd(val, vscale(c, 4**j))
        res.append(val)
        cs = tpoly_delta(cs)
    return res
D_K_CS = _build_dk()

E_TABLE = {2: 66, 3: 176}
M_TABLE = {2: 24, 3: 27}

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

# below(t, v) via the Pascal form: V >= 1 <=> C*Num + 39 D* >= 0
def below_fast(t, v):
    N = t * (v + 1)
    return C(N - 29, t - 1) * NumL29(t, v) + 39 * Dstar(t, v) >= 0

# H29(t, v) = (tv-28)t^28 - (t+1)(t+2)^28 as t-poly at fixed v (ascending)
def H29_cs(v):
    h = [0]*30
    b28 = [comb(28, j) * 2**(28 - j) for j in range(29)]   # (t+2)^28
    for j in range(29):
        h[j + 1] += b28[j]
        h[j] += b28[j]
    cs = [0]*30
    cs[29] += v
    cs[28] += -28
    for j in range(30):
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
    for t in range(4, 41):
        for w in range(4, 30):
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

@gate("G2_lemma_P_L29")
def g2():
    # hardcoded table == independent constructor (build_NumL_a(29), K8303 G6)
    built = build_NumL_a(29)
    assert len(built) == len(NUML29_TPOLY), (len(built), len(NUML29_TPOLY))
    for k in range(len(NUML29_TPOLY)):
        assert built[k] == NUML29_TPOLY[k], (k, built[k], NUML29_TPOLY[k])
        CHECKS[0] += 1
    # Pascal identity on grid
    for t in range(29, 42):
        for w in range(4, 16):
            v = w - 2
            N = t * (w - 1)
            V = V_raw(t, w)
            Ds = Dstar(t, v)
            assert Ds > 0, (t, w)
            n = N - 29
            assert n - t + 1 == t * v - 28, (t, w)
            lhs = V * Ds
            rhs = C(n, t - 1) * NumL29(t, v) + 40 * Ds
            assert lhs == rhs, (t, w)
            CHECKS[0] += 2
    # t^30 lead: A30(v) and its structural form
    for v in range(1, 15):
        assert pval(NUML29_TPOLY[30], v) == A30(v), v
        assert A30(v) == 2*v**3*(v+1)**25 - (v+1)**28 - v**28, v
        CHECKS[0] += 2
    # D^30 constant
    for v in range(1, 15):
        assert dNum(4, v, 30) == 265252859812191058636308480000000 * A30(v), v
        assert dNum(9, v, 30) == dNum(4, v, 30), v
        CHECKS[0] += 2
    # t^0 coefficient zero
    for v in range(2, 5):
        assert NumL29(0, v) == 0, v
        CHECKS[0] += 1

@gate("G3_lemma_U29up_never_exit")
def g3():
    # d_k identities: symbolic v-polys match binomial-sum evaluation
    for k in range(0, 31):
        for v in range(2, 41):
            assert pval(D_K_CS[k], v) == dNum(4, v, k), (k, v)
            CHECKS[0] += 1
    # universal positivity for v >= 4 (sound dominance bound + grid); d_0
    # EXCEPTION at a=29: the equality seed WIDENS to the three-value
    # pattern (d_0(4) = 0 at v=4, NINTH instance; d_0(5) = 0 at v=5,
    # FIFTH instance; d_0(6) = 0 at v=6, FIRST v=6 seed — the K8325 L1
    # seed(v)=4v+5 law fires exactly at a=29=4*6+5) AND KEEPS the
    # t-deepened v=4 front {0,1} (d_1(4) = 0 at v=4, FOURTH deepened
    # instance, Num(4,4) = Num(5,4) = 0) — d_0 positivity starts from
    # v = 7, d_1 positivity from v = 5
    assert pval(D_K_CS[0], 4) == 0, "d0(4) must be 0 (v=4 equality seed)"
    assert pval(D_K_CS[0], 5) == 0, "d0(5) must be 0 (v=5 equality seed)"
    assert pval(D_K_CS[0], 6) == 0, "d0(6) must be 0 (v=6 seed {0}, first instance: seed(6)=29)"
    assert pval(D_K_CS[1], 4) == 0, "d1(4) must be 0 (v=4 front {0,1}, t-deepening)"
    CHECKS[0] += 4
    nb = positive_forall_ge(D_K_CS[0], 7)
    BOUNDS["up_d0_nb"] = nb
    assert nb <= 4000, (0, nb)
    CHECKS[0] += 1
    for k in range(1, 31):
        nb = positive_forall_ge(D_K_CS[k], 5 if k == 1 else 4)
        BOUNDS[f"up_d{k}_nb"] = nb
        assert nb <= 4000, (k, nb)
        CHECKS[0] += 1
    # D^30 > 0 for v >= 4
    nbA = positive_forall_ge(A30_CS, 4)
    BOUNDS["up_A30_nb"] = nbA
    # direct grid corroboration far beyond nb
    for v in range(4, 2001):
        assert A30(v) > 0, v
        CHECKS[0] += 1
    assert pval(D_K_CS[0], 4) == 0
    assert pval(D_K_CS[0], 5) == 0
    assert pval(D_K_CS[0], 6) == 0
    assert pval(D_K_CS[1], 4) == 0
    for v in range(7, 2001):
        assert pval(D_K_CS[0], v) > 0, (0, v)
        CHECKS[0] += 1
    for k in range(1, 31):
        for v in range(5 if k == 1 else 4, 2001):
            assert pval(D_K_CS[k], v) > 0, (k, v)
            CHECKS[0] += 1
    # step identity D^k(t+1) = D^k(t) + D^{k+1}(t)
    for k in range(0, 30):
        for v in range(4, 25):
            for t in range(4, 30):
                assert dNum(t + 1, v, k) == dNum(t, v, k) + dNum(t, v, k + 1), (k, v, t)
                CHECKS[0] += 1
    # ascending corroboration: Num non-negative and increasing on [4, 300]
    # (v=4 keeps the DEEPENED two-point equality Num(4,4) = Num(5,4) = 0
    # — fourth deepened instance: flat at t=5, strictly increasing from
    # t=6; v=5 and v=6 keep their seeds Num(4,5) = Num(4,6) = 0, strictly
    # increasing from t=5)
    for v in range(4, 41):
        prev = NumL29(4, v)
        if v in (4, 5, 6):
            assert prev == 0, v
        else:
            assert prev > 0, v
        if v == 4:
            assert NumL29(5, v) == 0, v
            prev = NumL29(5, v)
            lo = 6
        else:
            lo = 5
        for t in range(lo, 301):
            cur = NumL29(t, v)
            assert cur > prev, (v, t)
            prev = cur
        CHECKS[0] += 1
    # V-level: V >= 40 on a grid
    for v in range(4, 26):
        w = v + 2
        for t in range(4, 81):
            assert V_raw(t, w) >= 40, (v, t)
            CHECKS[0] += 1
    # engine end-to-end
    for v in range(4, 21):
        w = v + 2
        for t in (4, 10, 50, 100):
            rows = profile_of(DEFS, t, w)
            assert B_of(rows, t) is not None and B_of(rows, t) < phi5(t, w), (v, t)
            CHECKS[0] += 1

@gate("G4_lemma_U29down_finite_classes")
def g4():
    for v in range(2, 4):
        e = E_TABLE[v]
        m = M_TABLE[v]
        BOUNDS[f"v{v}_m"] = m
        # (1) m(v) structure (zero fronts at a=29: v=2 KEEPS the 6-level
        # front {0,1,2,3,4,5} (SECOND 6-level instance; the every-3
        # advance rule fires next at a=31); v=3 ADVANCES to the 4-level
        # front {0,1,2,3} (the every-4 advance rule FIRED at a=29 exactly
        # as the K8325 L2 lifetime(v)=v+1 law predicted; the k_lo=4
        # branch fires for v=3); Num(4,v) = 0 for both seeds the single
        # crossing Num >= 0 on [4, e] from equality at t=4)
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
        for k in range(m + 1, 31):
            assert dNum(4, v, k) < 0, (v, k)
            CHECKS[0] += 1
        assert A30(v) < 0, v
        CHECKS[0] += 1
        # (2) D^k < 0 on [4, 400] for k > m (descending induction corroboration)
        for k in range(m + 1, 31):
            for t in range(4, 401):
                assert dNum(t, v, k) < 0, (v, k, t)
                CHECKS[0] += 1
        # (3) tail dominations
        cs_t = [pval(NUML29_TPOLY[k], v) for k in range(31)]
        nb_num = nb_per_term(cs_t, False)
        BOUNDS[f"v{v}_nbNum"] = nb_num
        assert nb_num <= 500000, (v, nb_num)
        cs_m = list(NUML29_TPOLY)
        for _ in range(m):
            cs_m = tpoly_delta(cs_m)
        cs_m_v = [pval(c, v) for c in cs_m]
        nb_m = nb_per_term(cs_m_v, False)
        BOUNDS[f"v{v}_nbDm"] = nb_m
        assert nb_m <= 500000, (v, nb_m)
        # (4) single crossings: Num >= 0 exactly on [4, e]; D^m + then -
        states = [1 if NumL29(t, v) >= 0 else 0 for t in range(4, nb_num + 1)]
        trans = [i for i in range(1, len(states)) if states[i] != states[i - 1]]
        assert len(trans) == 1 and states[0] == 1, (v, trans)
        assert trans[0] + 4 - 1 == e, (v, trans, e)
        assert NumL29(e, v) >= 0 and NumL29(e + 1, v) < 0, (v, e)
        CHECKS[0] += 4
        stm = [1 if tpoly_at(cs_m, t, v) >= 0 else 0 for t in range(4, nb_m + 1)]
        transm = [i for i in range(1, len(stm)) if stm[i] != stm[i - 1]]
        assert len(transm) == 1 and stm[0] == 1, (v, "Dm", transm)
        CHECKS[0] += 1
        # intermediate D^k (k < m) single crossing
        cs_k = list(NUML29_TPOLY)
        for k in range(0, m):
            stk = [1 if tpoly_at(cs_k, t, v) >= 0 else 0
                   for t in range(4, min(nb_num, 4000) + 1)]
            trk = [i for i in range(1, len(stk)) if stk[i] != stk[i - 1]]
            assert len(trk) == 1 and stk[0] == 1, (v, k, trk)
            CHECKS[0] += 1
            cs_k = tpoly_delta(cs_k)
        # (5) chain: H29 >= 0 for t >= nb_H; t0 = max(e+1, nb_H); C > 39 D* at t0
        hcs = H29_cs(v)
        nb_h = nb_per_term(hcs, True)
        BOUNDS[f"v{v}_nbH"] = nb_h
        t0 = max(e + 1, nb_h)
        n0 = t0 * (v + 1) - 29
        assert C(n0, t0 - 1) > 39 * Dstar(t0, v), (v, t0)
        BOUNDS[f"v{v}_t0"] = t0
        CHECKS[0] += 1
        # ratio step identities on a grid
        for t in range(t0, t0 + 40):
            n = t * (v + 1) - 29
            assert C(n + v + 1, t) >= C(n, t), (v, t)
            assert C(n, t) * t == C(n, t - 1) * (t * v - 28), (v, t)
            assert Dstar(t + 1, v) * t**29 <= Dstar(t, v) * (t + 1) * (t + 2)**28, (v, t)
            assert (t * v - 28) * t**28 >= (t + 1) * (t + 2)**28, (v, t)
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
        assert E_TABLE[v] == {2: 66, 3: 176}[v]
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
    # phase-boundary contrast: v=3 exits at 176; v=4 never exits
    assert below_fast(176, 3) and not below_fast(177, 3)
    CHECKS[0] += 2
    for t in (177, 1770, 17700):
        assert NumL29(t, 4) > 0, t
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
    (Same constructor as K8303 G6 / K8305-K8326 G2; independence check for a=29.)"""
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
    # A30 = A_a with a=29: structural form already asserted in G2; here the
    # v*(29) = 4 observation grid and the universal small-v closed values.
    for v in range(2, 4):
        assert A30(v) < 0, v
        CHECKS[0] += 1
    for v in range(4, 2001):
        assert A30(v) > 0, v
        CHECKS[0] += 1
    # universal closed values (general ladder lead lemma, K8303):
    # A_a(2) = -11*3^{a-4} - 2^{a-1}, A_a(3) = -10*4^{a-4} - 3^{a-1}
    assert A30(2) == -11 * 3**25 - 2**28, A30(2)
    assert A30(3) == -10 * 4**25 - 3**28, A30(3)
    CHECKS[0] += 2
    # v^{a-1} coefficient 0 and v^{a-2} coefficient a-7 (a=29: v^28 -> 0, v^27 -> 22)
    assert A30_CS[28] == 0 and A30_CS[27] == 22, A30_CS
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
