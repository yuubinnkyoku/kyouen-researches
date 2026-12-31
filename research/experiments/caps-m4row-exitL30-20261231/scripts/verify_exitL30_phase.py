"""verify_exitL30_phase.py — CAPS cross-divisor m=4 row L(30)=(30,1), d=2 side:
the twenty-third finite-v PHASE-TRANSITION EXIT theorem EXITL30-P. L(30)
exits for v in [2,3] with e(v) = 68, 182 and NEVER EXITS for v >= 4
(below-Phi(5) for every t >= 4). Twenty-third instance; the boundary
REPEATS at v=4 for the TWELFTH time — the 2-element finite class is
maintained twelve times in a row (support 23 instances, a=8..30).
SEVENTEENTH CONSECUTIVE VSTAR-A HIT (v_A(a) = 4 for all a >= 18, K8310).
OBSERVATIONS AT a=30 (ALL THIRTEEN K8325 SHARP PREDICTIONS CONFIRMED by the
constructor precheck): (i) e(2) = 68 (+2, a GLITCH YEAR — the K8325 L5
even chain 28..38 fires its SECOND point; the next glitch years are 32,
34, 36, 38). The e(2) sequence 12, 15, 18, 21, 23, 26, 29, 31, 34, 36,
39, 41, 44, 46, 49, 51, 54, 56, 58, 61, 63, 66, 68 for a=8..30
(increments +3,3,3,2,3,3,2,3,2,3,2,3,2,3,2,3,2,2,3,2,3,2). (ii) THE L3
STALL LAW GETS ITS FIRST PREDICTION HIT: m(2) = 24 STALLS at a=30 (the
K8325 L3 law m(2)(a) = a-5-floor((a-22)/8) predicts the stall years 22,
30, 38, ... and a=30 is the first; the FIRST a-5 violation since a=22),
and m(3) = 28 = a-2 continues for the ELEVENTH time. (iii) THE v=6 SEED
{0} IS KEPT (SECOND instance; the K8325 L2 lifetime(v)=v+1 law advances
it at a=36); the v=2 front KEEPS the 6-level front {0,1,2,3,4,5} (THIRD
6-level instance; the every-3 advance rule fires next at a=31); v=3 KEEPS
the 4-LEVEL FRONT {0,1,2,3} (SECOND 4-level instance; the every-4 advance
rule fires next at a=33); the deepened v=4 FRONT {0,1} IS KEPT (FIFTH
deepened instance): d_0(4,4) = d_1(4,4) = 0 (Num(4,4) = Num(5,4) = 0)
with d_2(4,4) > 0; the v=5 seed {0} is kept (SIXTH instance, d_1(4,5) >
0); v=7 has NO seed yet (the K8325 L1 seed(v)=4v+5 law plants seed(7)
at a=33). Num(4,2) = Num(4,3) = 0 seeds both finite single crossings
from equality at t=4. e(3) = 182 (previous 176, +6 — the K8325 L6 +6/+7
alternation continues after the +7 at a=29; the next double-6 pair is
predicted at (63,64)). Final sequential ratio e(3)/e(2) = 182/68 = 2.6765
(the increase continues). A31(3) = -45104626651069843 < 0 < A31(4) =
+4182117982002585131 (sign flip stays at v=4). Degenerate region tv <=
28: the ALL-v tracked set (K8323 lesson) is TWENTY-FIVE points — the
L(29) 22 points plus exactly the three new (14,2), (7,4), (4,7) (tv =
28); the legacy v in {2,3,4} subset KEEPS TWENTY-ONE points (growth
+2: a-2 = 28 = 14*2 admits (14,2) and 28 = 7*4 admits (7,4)).

THEOREM EXITL30-P (universal, hand proof + machine corroboration).
For q >= 4 (t = q-1 >= 4), w >= 4 (v = w-2 >= 2), N = t(w-1):
    V(L30) = 41 + 4C(N-4,t) + 2(t-1)C(N-4,t-1) - 2C(N-1,t) - (t-30)C(N-1,t-1)
             - 2C(N-30,t) - (t-1)C(N-30,t-1)            (raw, 3 base levels)
    V*D* = C(N-30,t-1)*NumL30 + 41*D*,  D* = t(tv)(tv-1)...(tv-28) > 0
    NumL30 = A31(v) t^31 + ... (degree 31 in t; closed form below)
    A31(v) = 2v^3(v+1)^26 - (v+1)^29 - v^29
           = 23*v**28 + 244*v**27 + 1546*v**26 + 6149*v**25 + 12805*v**24 - 14560*v**23
             - 245180*v**22 - 1167595*v**21 - 3765905*v**20 - 9406540*v**19 - 19144970*v**18
             - 32580535*v**17 - 47062715*v**16 - 58243360*v**15 - 62106440*v**14
             - 57240445*v**13 - 45646835*v**12 - 31472740*v**11 - 18714410*v**10
             - 9554545*v**9 - 4160585*v**8 - 1530880*v**7 - 469820*v**6 - 118105*v**5
             - 23699*v**4 - 3652*v**3 - 406*v**2 - 29*v**1 - 1
    A31 < 0 for v in [2,3], A31 > 0 for v >= 4.  D^31 NumL30 = 31!*A31(v).

  (a) Lemma U30-up (v >= 4): d_k(v) := D^k NumL30(4,v) > 0 for k = 2..31
      and d_0, d_1 >= 0 with equality ONLY at v=4 (d_0 = d_1 = 0 — the
      KEPT deepened two-point seed Num(4,4) = Num(5,4) = 0, FIFTH
      deepened instance), at v=5 (d_0 = 0, sixth seed instance) and at
      v=6 (d_0 = 0, SECOND v=6 seed instance); D^31 = 31!*A31(v)
      > 0. Ascending induction => NumL30 non-negative and strictly
      increasing from t=6 (v=4) / t=5 (v >= 5) => V >= 41 => below for
      ALL t >= 4. NEVER EXIT.
  (b) Lemma U30-down (v in [2,3]): m(2) = 24 (STALLED — the K8325 L3
      stall law FIRST prediction hit; first a-5 violation since a=22),
      m(3) = 28 (a-2 rule ELEVENTH instance). Descending induction above
      m; single crossings below. NumL30 >= 0 <=> [4, e_num(v)]. Zero
      fronts: v=2 KEEPS {0,1,2,3,4,5} (THIRD 6-level instance), v=3
      KEEPS {0,1,2,3} (SECOND 4-level instance); both seed single
      crossings from equality at t=4.
  (c) Assembly: chain R(t) = C(N-30,t-1)/D*(t,v) non-decreasing from
      t0(v) = max(e+1, nb_H) via H30(t,v) = (tv-29)t^29 - (t+1)(t+2)^29
      >= 0; base C > 40 D* at t0 => NOT beyond; window scanned.
      below <=> [4,e(v)].
  (d) Lead structure: A31(v) = A_a(v), a=30 in the K8303 general ladder
      lead lemma (v^{a-2} coefficient a-7 = 23); hardcoded table
      cross-checked against build_NumL_a(30).

Gates: G1 engine regression; G2 Pascal identity + closed form (hardcoded ==
constructor) + D^31 constant + t^31 lead + t^0 zero; G3 U30-up (v >= 4,
with the d_0(4)=0 / d_0(5)=0 / d_0(6)=0 and d_1(4)=0 equality-seed
exceptions, fifth deepened instance); G4 U30-down (v in [2,3], v=2 KEEPS
the 6-level front, v=3 KEEPS the 4-level front k_lo=4 — the branch fires
again for v=3) + chain H30; G5 assembly + phase-boundary contrast; G6
lead structure (A31 sign grid, closed values A_a(2), A_a(3), v^{a-1}=0,
v^{a-2} = a-7 = 23).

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

DEFS = (1, 30)

def V_raw(t, w):
    """Raw 3-base-level closed form of V(L30)."""
    N = t * (w - 1)
    return (41 + 4 * C(N - 4, t) + 2 * (t - 1) * C(N - 4, t - 1)
            - 2 * C(N - 1, t) - (t - 30) * C(N - 1, t - 1)
            - 2 * C(N - 30, t) - (t - 1) * C(N - 30, t - 1))

# ------------------------------------------------ L(30) machinery ----------
NUML30_TPOLY = [
    [0],  # t^0
    [-265252859812191058636308480000000, 0],  # t^1
    [1059681761389533859949327155200000, 1050466791750207866751921684480000, 0],  # t^2
    [-1902893785240928209998216560640000, -3703782464629198132986050641920000, -1887991223431934914699735203840000, 0],  # t^3
    [2070792202024594683660866641920000, 6038939488975095465406018142208000, 5904320338213628422127233204224000, 2070983387479771003739095056384000, 0],  # t^4
    [-1547794975254719737111781253120000, -6026338021497258372504106976870400, -8777614479729699100142188833177600, -5765276157933381371958189168230400, -1568005271205982537885000350105600, 0],  # t^5
    [851899888505423112503184251412480, 4152305989694519567316330495639552, 8060316631431009997975343990415360, 7833342701694618173255109992939520, 3897471333236024576541336910110720, 876930692413076735281395228426240, 0],  # t^6
    [-360930788158836812805614538878976, -2113687632522738804867403920617472, -5133590023974625800010981381201920, -6632071309219994953560437194874880, -4846173778938661492991388817305600, -1951543940780364110074713736359936, -378128333753912367068462442049536, 0],  # t^7
    [121365366674745136523074652102400, 829953504816454997848602557360640, 2421644262158827015684228467085824, 3910064459209211050970162235609600, 3786436397550614444539953628631040, 2222083590225090774300499712048640, 755272802308377477016678523272704, 129453492506868366503704526181888, 0],  # t^8
    [-33114629767614997850763390570240, -258965231809717043897281817013504, -882433488675715171918819667685504, -1710927459418903457104166949567360, -2067642258598126546151730662367360, -1602563062571378705356123735497600, -787630829896782123615495885527424, -232582489833904887660729717598848, -35939975695947466012585719154944, 0],  # t^9
    [7454161471690660700139655157760, 65605466394664016844173262824192, 255691357420721240774881184764224, 578865632382353188647472286828928, 839390477110328028701589913815936, 810438628272665177082964497537408, 524152955312907578647324418683392, 222094162360668867629471825161344, 58188159022397307646343103489792, 8220152271261895670154781176000, 0],  # t^10
    [-1401937624086807501691142239744, -13712305547709318811645531553536, -60157216710792836456310582146144, -155767348843365960020970863425888, -263634195921482742003902428793216, -305111846358565994894002998753664, -245321009163498029714668226029376, -136274345144865912439569380079424, -50849648136597798817774995774848, -12010129734464879458506483154880, -1567563875472101903891680190720, 0],  # t^11
    [222457423246962063058403076000, 2393515276514916672934524051200, 11671696109896839974113663558480, 34020963141614388685048057131520, 65843507018225343728211194612880, 88889370411307698642658129115520, 85565515855815077718646575845280, 58960994830341193802978784670080, 28733498942228055360115447379520, 9596034988034184258652875242880, 2068811590445567737261346311600, 251535991161313296627684340560, 0],  # t^12
    [-30006513636556697864066736800, -352170063552049407071230763680, -1889433193255862685362486664200, -6122120795565354949251196971800, -13336908240015886292305085661400, -20581532247842383694113453416200, -23092615968466907636123825434960, -19024507894737721266956047439600, -11474092149028628106242221080400, -4985644611037632333121062132400, -1509339332136849453456310351400, -299998549116692194547141330760, -34201158858017730623313294480, 0],  # t^13
    [3460266110493898677911394000, 43986702357511704202232255760, 257462519857925998334321151900, 917927487280756392322391360280, 2222849618955186110976042047520, 3860347789518882384039190319160, 4948692128642387598641421970860, 4747667851634425346800126715760, 3418222589113899093258927452400, 1833735774521046650438391292800, 719556618917315389289028180660, 199503821932154978976404292600, 36858427709018524399263016440, 3961027847299610497312059300, 0],  # t^14
    [-342563613932937660652700640, -4688263978730683713026465040, -29726050931414904392929047330, -115634720412096177046742251290, -308120177623042160995579700220, -594743887926605333278443432780, -857714782382712589278793565430, -939568464822714841893761778510, -786943775810241325545753935880, -503132630179107745123005081240, -243142604996296403268893841390, -87054821584947203091925002390, -22292808110368893662279193180, -3854520532327534113354878520, -392191622992698693677474760, 0],  # t^15
    [29197210605623737977801375, 427973387071508045343560550, 2921798082895098784012982565, 12313307930846877882764151570, 35799549888692936891198575545, 76030222546912452688218757590, 121841161452420102865331069625, 150084228392370121804115548530, 143423624886704350447926782115, 106548177308337263781572351490, 61258049965110789895404812655, 26941963219191033457237647750, 8876687978209473576937679715, 2114332263218300720378911170, 344132671185104157839245185, 33274655170990159007092005, 0],  # t^16
    [-2145883249334501452139775, -33536919798800351716712865, -245246502256095986651270685, -1112942987317743575023925415, -3505638160006940922064800585, -8123251213496232464993506515, -14320824472897183515511937505, -19595802527361876700187097795, -21045719353798574016919577955, -17823074812790813240441311545, -11891123031774890008763398455, -6210279438805209303660978165, -2506777949345501425767130035, -765438368547235877520865665, -170602239413974969687037835, -26271190182317457678347280, -2421551904243873440704140, 0],  # t^17
    [136055808711963322871175, 2258141607552703217506500, 17607877074131075055765060, 85596533297123715899347740, 290345104461666322845172140, 728887353135753888760018890, 1401857694633139691830122630, 2109715445663343902486603280, 2515913274894937174956831990, 2392993212872879290183597230, 1818212248874924503058673930, 1100356960829433012631580460, 526363293312628866932316180, 196367340567297354412102710, 55904683386000969133950090, 11719678314977822837556840, 1715146342444378228502445, 151120102876704089933625, 0],  # t^18
    [-7435941626111727234855, -130604923293007209521415, -1081584137165170799917290, -5606783704493249738630400, -20373649127078987299339080, -55077647168453391918145710, -114753544652989558096708200, -188369270226039071840416590, -246980949195746231654860230, -260707466073834446348484660, -222302387913258927520654980, -153040231777421639011482030, -84697059512228849590282560, -37364082458333532920693010, -12959056875075671142325080, -3457598751282752078732250, -684845561875386526873995, -95640173225460205570800, -8074217363900729081040, 0],  # t^19
    [349600545868057540875, 6477727511227425482250, 56772086280685899675435, 312576707153400827109570, 1211243430845844306837810, 3507787507064385307405500, 7869676092584765441509800, 13992102036991203015306780, 20005280853850243801117710, 23207720849972805517048080, 21947859227400454028344950, 16941170017360706262069600, 10651670481311611251802380, 5426775020252346919163460, 2220390880249370541738480, 719524206648853982964900, 180719084822981528570175, 33955439090165666567910, 4542335125081336868805, 368205157180104131745, 0],  # t^20
    [-14090257524223082475, -274646126707811890785, -2539388058150645949455, -14797243228898238529005, -60902702903921406703110, -188086285372734656639550, -452015146602976341497580, -865282262452015228706340, -1339692608656361646106290, -1694134910381815361747430, -1759851712275701106798450, -1505444483024050891536630, -1060133301511904644282440, -612699221973852278497440, -288930974968348927266780, -110160668496118081806900, -33493971002111267293035, -7950041919729587944305, -1422103515900095657655, -182909894652919554120, -14263014202214752260, 0],  # t^21
    [484338676679532675, 9906119913382218240, 96355054634652987030, 592357062166422773220, 2580350571745392275115, 8464049621409480053670, 21690632055610875395610, 44473589316791587386720, 74121632214399241153110, 101470951599223832631720, 114849254943154539067260, 107845356541768128752040, 84087880383830315193630, 54360474800337581793060, 29028735560215990247220, 12726148746708208056960, 4538759663340684259335, 1299366056284167591720, 292454378761711550670, 49972162413466318740, 6203205473075344305, 466105803293569725, 0],  # t^22
    [-14097793282984515, -301858615102450575, -3080924423753979660, -19925757774164415030, -91574212254277181715, -317912977026351231525, -865289308943284569630, -1891674983779319614590, -3376292118444860690790, -4974111205799888222070, -6092318372316763432560, -6229667006205061951740, -5327567339806787676510, -3809104299750335504490, -2271699587340914779620, -1125363438960003937980, -460195862357710065015, -153986524012496833515, -41627253580351132980, -8911117172084517390, -1459147327311443055, -175530524295623640, -12728499210403080, 0],  # t^23
    [344092707928125, 7696841167397850, 82241364556174395, 558130434927278070, 2698490864957155125, 9883550125920706950, 28469591100974434125, 66097432778238048330, 125766318869196857280, 198373632498720864900, 261380256685516318350, 289075139421024687900, 269008783174206653370, 210740743664589129420, 138804333225351243450, 76643548980880982100, 35321502667057217325, 13503851137294419330, 4247978068259723655, 1086731953375303950, 221848160396973825, 34923410329471950, 4090930035522915, 286685953654815, 0],  # t^24
    [-6949189247325, -162076303545195, -1809173191499115, -12853656367065345, -65211154509511725, -251264800548450975, -763545548711236005, -1875914333849176335, -3790050275538521280, -6371631213595319100, -8985401554068718350, -10685358219491132970, -10747505282895135690, -9153164303868972270, -6596909357020341450, -4015491687635377950, -2057407387621076205, -883344002530538835, -316022852030626455, -93538255584613125, -22674791434205625, -4424543734977795, -671958067892865, -77122758810240, -5229743156820, 0],  # t^25
    [114009431445, 2767615662708, 32211361919880, 239075573417460, 1269772853896170, 5133733738603470, 16410816780428070, 42530640071839920, 90916684684698015, 162257465461793130, 243802494530196030, 310163347289835000, 335232401329441980, 308308148373885660, 241263583193980620, 160412159249100720, 90377113157938035, 42988640176773720, 17187204319882740, 5747735391177780, 1599060676343130, 367308043412310, 68647330158030, 10101261605760, 1146102375015, 75291355035, 0],  # t^26
    [-1480321269, -37341471933, -452340047250, -3500471938860, -19421714626470, -82200513849480, -275703235647840, -751560354294750, -1694468828238615, -3198958787029005, -5101069729542930, -6911444558817630, -7986522253004100, -7886048213113560, -6656015165602320, -4796748220481100, -2944666504425555, -1534638600527175, -676197831613590, -250834726307880, -78045911053110, -20315137883040, -4410556534800, -790803377910, -113462889345, -12916972224, -822960864, 0],  # t^27
    [14631225, 382939510, 4820159301, 38822375670, 224576913600, 992893020600, 3485932747050, 9969317237880, 23638385960475, 47057000283150, 79351448308275, 114049156090350, 140272455300510, 147957990631200, 133916549909100, 103912174701600, 68968356756975, 39017836361010, 18730666458075, 7592034385650, 2586759360900, 739328389800, 177671741130, 36129498600, 6220861725, 881109450, 103714791, 6414987, 0],  # t^28
    [-103385, -2803571, -36613441, -306410675, -1844712220, -8502845000, -31181494630, -93334664930, -232139511175, -485890959125, -863699540275, -1312159800185, -1710926943310, -1919189658950, -1853325259300, -1539442580300, -1097283469735, -668512157885, -346218177175, -151368084725, -55434121600, -16886449580, -4269950230, -906134450, -166588825, -27511835, -3995221, -528352, -31756, 0],  # t^29
    [465, 13048, 176546, 1532852, 9588399, 45993402, 175827990, 549662880, 1430629785, 3140271420, 5867214210, 9391894980, 12936403935, 15370386870, 15765155190, 13946313120, 10612289355, 6913899360, 3829391670, 1784868540, 690048645, 216777990, 53721330, 10071360, 1365195, 144300, 21798, 5196, 1283, 75, 0],  # t^30
    [-1, -29, -406, -3652, -23699, -118105, -469820, -1530880, -4160585, -9554545, -18714410, -31472740, -45646835, -57240445, -62106440, -58243360, -47062715, -32580535, -19144970, -9406540, -3765905, -1167595, -245180, -14560, 12805, 6149, 1546, 244, 23, 0],  # t^31
]

A31_CS = [-1, -29, -406, -3652, -23699, -118105, -469820, -1530880, -4160585, -9554545, -18714410, -31472740, -45646835, -57240445, -62106440, -58243360, -47062715, -32580535, -19144970, -9406540, -3765905, -1167595, -245180, -14560, 12805, 6149, 1546, 244, 23, 0]   # v^0..v^29 (v^29 coeff 0)

def A31(v):
    return (23*v**28 + 244*v**27 + 1546*v**26 + 6149*v**25 + 12805*v**24 - 14560*v**23
            - 245180*v**22 - 1167595*v**21 - 3765905*v**20 - 9406540*v**19
            - 19144970*v**18 - 32580535*v**17 - 47062715*v**16 - 58243360*v**15
            - 62106440*v**14 - 57240445*v**13 - 45646835*v**12 - 31472740*v**11
            - 18714410*v**10 - 9554545*v**9 - 4160585*v**8 - 1530880*v**7 - 469820*v**6
            - 118105*v**5 - 23699*v**4 - 3652*v**3 - 406*v**2 - 29*v**1 - 1)

def pval(cs, x):
    r = 0
    for c in reversed(cs):
        r = r * x + c
    return r

def NumL30(t, v):
    r = 0
    for k in range(31, -1, -1):
        r = r * t + pval(NUML30_TPOLY[k], v)
    return r

def Dstar(t, v):
    p = t
    for i in range(29):
        p *= (t * v - i)
    return p

def dNum(t, v, k):
    """D^k NumL30 at t via binomial sum (k <= 31)."""
    s = 0
    for j in range(k + 1):
        if (k - j) % 2 == 0:
            s += comb(k, j) * NumL30(t + j, v)
        else:
            s -= comb(k, j) * NumL30(t + j, v)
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

# D_K_CS[k] = d_k(v) = D^k NumL30(4, v) as v-polynomial, k = 0..31.
def _build_dk():
    cs = list(NUML30_TPOLY)
    res = []
    for k in range(32):
        val = [0]
        for j, c in enumerate(cs):
            if any(x != 0 for x in c):
                val = vadd(val, vscale(c, 4**j))
        res.append(val)
        cs = tpoly_delta(cs)
    return res
D_K_CS = _build_dk()

E_TABLE = {2: 68, 3: 182}
M_TABLE = {2: 24, 3: 28}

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

# below(t, v) via the Pascal form: V >= 1 <=> C*Num + 40 D* >= 0
def below_fast(t, v):
    N = t * (v + 1)
    return C(N - 30, t - 1) * NumL30(t, v) + 40 * Dstar(t, v) >= 0

# H30(t, v) = (tv-29)t^29 - (t+1)(t+2)^29 as t-poly at fixed v (ascending)
def H30_cs(v):
    h = [0]*31
    b29 = [comb(29, j) * 2**(29 - j) for j in range(30)]   # (t+2)^29
    for j in range(30):
        h[j + 1] += b29[j]
        h[j] += b29[j]
    cs = [0]*31
    cs[30] += v
    cs[29] += -29
    for j in range(31):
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
    for t in range(4, 42):
        for w in range(4, 31):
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

@gate("G2_lemma_P_L30")
def g2():
    # hardcoded table == independent constructor (build_NumL_a(30), K8303 G6)
    built = build_NumL_a(30)
    assert len(built) == len(NUML30_TPOLY), (len(built), len(NUML30_TPOLY))
    for k in range(len(NUML30_TPOLY)):
        assert built[k] == NUML30_TPOLY[k], (k, built[k], NUML30_TPOLY[k])
        CHECKS[0] += 1
    # Pascal identity on grid
    for t in range(30, 43):
        for w in range(4, 16):
            v = w - 2
            N = t * (w - 1)
            V = V_raw(t, w)
            Ds = Dstar(t, v)
            assert Ds > 0, (t, w)
            n = N - 30
            assert n - t + 1 == t * v - 29, (t, w)
            lhs = V * Ds
            rhs = C(n, t - 1) * NumL30(t, v) + 41 * Ds
            assert lhs == rhs, (t, w)
            CHECKS[0] += 2
    # t^31 lead: A31(v) and its structural form
    for v in range(1, 15):
        assert pval(NUML30_TPOLY[31], v) == A31(v), v
        assert A31(v) == 2*v**3*(v+1)**26 - (v+1)**29 - v**29, v
        CHECKS[0] += 2
    # D^31 constant
    for v in range(1, 15):
        assert dNum(4, v, 31) == 8222838654177922817725562880000000 * A31(v), v
        assert dNum(9, v, 31) == dNum(4, v, 31), v
        CHECKS[0] += 2
    # t^0 coefficient zero
    for v in range(2, 5):
        assert NumL30(0, v) == 0, v
        CHECKS[0] += 1

@gate("G3_lemma_U30up_never_exit")
def g3():
    # d_k identities: symbolic v-polys match binomial-sum evaluation
    for k in range(0, 32):
        for v in range(2, 41):
            assert pval(D_K_CS[k], v) == dNum(4, v, k), (k, v)
            CHECKS[0] += 1
    # universal positivity for v >= 4 (sound dominance bound + grid); d_0
    # EXCEPTION at a=30: the equality seed KEEPS the three-value pattern
    # (d_0(4) = 0 at v=4, TENTH instance; d_0(5) = 0 at v=5, SIXTH
    # instance; d_0(6) = 0 at v=6, SECOND v=6 seed — the K8325 L1
    # seed(v)=4v+5 law planted it at a=29=4*6+5) AND KEEPS the
    # t-deepened v=4 front {0,1} (d_1(4) = 0 at v=4, FIFTH deepened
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
    for k in range(1, 32):
        nb = positive_forall_ge(D_K_CS[k], 5 if k == 1 else 4)
        BOUNDS[f"up_d{k}_nb"] = nb
        assert nb <= 4000, (k, nb)
        CHECKS[0] += 1
    # D^31 > 0 for v >= 4
    nbA = positive_forall_ge(A31_CS, 4)
    BOUNDS["up_A31_nb"] = nbA
    # direct grid corroboration far beyond nb
    for v in range(4, 2001):
        assert A31(v) > 0, v
        CHECKS[0] += 1
    assert pval(D_K_CS[0], 4) == 0
    assert pval(D_K_CS[0], 5) == 0
    assert pval(D_K_CS[0], 6) == 0
    assert pval(D_K_CS[1], 4) == 0
    for v in range(7, 2001):
        assert pval(D_K_CS[0], v) > 0, (0, v)
        CHECKS[0] += 1
    for k in range(1, 32):
        for v in range(5 if k == 1 else 4, 2001):
            assert pval(D_K_CS[k], v) > 0, (k, v)
            CHECKS[0] += 1
    # step identity D^k(t+1) = D^k(t) + D^{k+1}(t)
    for k in range(0, 31):
        for v in range(4, 25):
            for t in range(4, 30):
                assert dNum(t + 1, v, k) == dNum(t, v, k) + dNum(t, v, k + 1), (k, v, t)
                CHECKS[0] += 1
    # ascending corroboration: Num non-negative and increasing on [4, 300]
    # (v=4 keeps the DEEPENED two-point equality Num(4,4) = Num(5,4) = 0
    # — fifth deepened instance: flat at t=5, strictly increasing from
    # t=6; v=5 and v=6 keep their seeds Num(4,5) = Num(4,6) = 0, strictly
    # increasing from t=5)
    for v in range(4, 41):
        prev = NumL30(4, v)
        if v in (4, 5, 6):
            assert prev == 0, v
        else:
            assert prev > 0, v
        if v == 4:
            assert NumL30(5, v) == 0, v
            prev = NumL30(5, v)
            lo = 6
        else:
            lo = 5
        for t in range(lo, 301):
            cur = NumL30(t, v)
            assert cur > prev, (v, t)
            prev = cur
        CHECKS[0] += 1
    # V-level: V >= 41 on a grid
    for v in range(4, 26):
        w = v + 2
        for t in range(4, 81):
            assert V_raw(t, w) >= 41, (v, t)
            CHECKS[0] += 1
    # engine end-to-end
    for v in range(4, 21):
        w = v + 2
        for t in (4, 10, 50, 100):
            rows = profile_of(DEFS, t, w)
            assert B_of(rows, t) is not None and B_of(rows, t) < phi5(t, w), (v, t)
            CHECKS[0] += 1

@gate("G4_lemma_U30down_finite_classes")
def g4():
    for v in range(2, 4):
        e = E_TABLE[v]
        m = M_TABLE[v]
        BOUNDS[f"v{v}_m"] = m
        # (1) m(v) structure (zero fronts at a=30: v=2 KEEPS the 6-level
        # front {0,1,2,3,4,5} (THIRD 6-level instance; the every-3
        # advance rule fires next at a=31); v=3 KEEPS the 4-level front
        # {0,1,2,3} (SECOND 4-level instance; the every-4 advance rule
        # fires next at a=33); Num(4,v) = 0 for both seeds the single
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
        for k in range(m + 1, 32):
            assert dNum(4, v, k) < 0, (v, k)
            CHECKS[0] += 1
        assert A31(v) < 0, v
        CHECKS[0] += 1
        # (2) D^k < 0 on [4, 400] for k > m (descending induction corroboration)
        for k in range(m + 1, 32):
            for t in range(4, 401):
                assert dNum(t, v, k) < 0, (v, k, t)
                CHECKS[0] += 1
        # (3) tail dominations
        cs_t = [pval(NUML30_TPOLY[k], v) for k in range(32)]
        nb_num = nb_per_term(cs_t, False)
        BOUNDS[f"v{v}_nbNum"] = nb_num
        assert nb_num <= 500000, (v, nb_num)
        cs_m = list(NUML30_TPOLY)
        for _ in range(m):
            cs_m = tpoly_delta(cs_m)
        cs_m_v = [pval(c, v) for c in cs_m]
        nb_m = nb_per_term(cs_m_v, False)
        BOUNDS[f"v{v}_nbDm"] = nb_m
        assert nb_m <= 500000, (v, nb_m)
        # (4) single crossings: Num >= 0 exactly on [4, e]; D^m + then -
        states = [1 if NumL30(t, v) >= 0 else 0 for t in range(4, nb_num + 1)]
        trans = [i for i in range(1, len(states)) if states[i] != states[i - 1]]
        assert len(trans) == 1 and states[0] == 1, (v, trans)
        assert trans[0] + 4 - 1 == e, (v, trans, e)
        assert NumL30(e, v) >= 0 and NumL30(e + 1, v) < 0, (v, e)
        CHECKS[0] += 4
        stm = [1 if tpoly_at(cs_m, t, v) >= 0 else 0 for t in range(4, nb_m + 1)]
        transm = [i for i in range(1, len(stm)) if stm[i] != stm[i - 1]]
        assert len(transm) == 1 and stm[0] == 1, (v, "Dm", transm)
        CHECKS[0] += 1
        # intermediate D^k (k < m) single crossing
        cs_k = list(NUML30_TPOLY)
        for k in range(0, m):
            stk = [1 if tpoly_at(cs_k, t, v) >= 0 else 0
                   for t in range(4, min(nb_num, 4000) + 1)]
            trk = [i for i in range(1, len(stk)) if stk[i] != stk[i - 1]]
            assert len(trk) == 1 and stk[0] == 1, (v, k, trk)
            CHECKS[0] += 1
            cs_k = tpoly_delta(cs_k)
        # (5) chain: H30 >= 0 for t >= nb_H; t0 = max(e+1, nb_H); C > 40 D* at t0
        hcs = H30_cs(v)
        nb_h = nb_per_term(hcs, True)
        BOUNDS[f"v{v}_nbH"] = nb_h
        t0 = max(e + 1, nb_h)
        n0 = t0 * (v + 1) - 30
        assert C(n0, t0 - 1) > 40 * Dstar(t0, v), (v, t0)
        BOUNDS[f"v{v}_t0"] = t0
        CHECKS[0] += 1
        # ratio step identities on a grid
        for t in range(t0, t0 + 40):
            n = t * (v + 1) - 30
            assert C(n + v + 1, t) >= C(n, t), (v, t)
            assert C(n, t) * t == C(n, t - 1) * (t * v - 29), (v, t)
            assert Dstar(t + 1, v) * t**30 <= Dstar(t, v) * (t + 1) * (t + 2)**29, (v, t)
            assert (t * v - 29) * t**29 >= (t + 1) * (t + 2)**29, (v, t)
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
        assert E_TABLE[v] == {2: 68, 3: 182}[v]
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
    for t in range(4, 42):
        for w in range(4, 17):
            v = w - 2
            rows = profile_of(DEFS, t, w)
            below = (B_of(rows, t) is not None and B_of(rows, t) < phi5(t, w))
            expected = (t <= E_TABLE[v]) if v <= 3 else True
            assert below == expected, (t, w)
            assert below == (V_cf(DEFS, t, w) >= 1), (t, w)
            assert below == (V_raw(t, w) >= 1), (t, w)
            CHECKS[0] += 3
    # phase-boundary contrast: v=3 exits at 182; v=4 never exits
    assert below_fast(182, 3) and not below_fast(183, 3)
    CHECKS[0] += 2
    for t in (183, 1830, 18300):
        assert NumL30(t, 4) > 0, t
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
    (Same constructor as K8303 G6 / K8305-K8327 G2; independence check for a=30.)"""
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
    # A31 = A_a with a=30: structural form already asserted in G2; here the
    # v*(30) = 4 observation grid and the universal small-v closed values.
    for v in range(2, 4):
        assert A31(v) < 0, v
        CHECKS[0] += 1
    for v in range(4, 2001):
        assert A31(v) > 0, v
        CHECKS[0] += 1
    # universal closed values (general ladder lead lemma, K8303):
    # A_a(2) = -11*3^{a-4} - 2^{a-1}, A_a(3) = -10*4^{a-4} - 3^{a-1}
    assert A31(2) == -11 * 3**26 - 2**29, A31(2)
    assert A31(3) == -10 * 4**26 - 3**29, A31(3)
    CHECKS[0] += 2
    # v^{a-1} coefficient 0 and v^{a-2} coefficient a-7 (a=30: v^29 -> 0, v^28 -> 23)
    assert A31_CS[29] == 0 and A31_CS[28] == 23, A31_CS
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
