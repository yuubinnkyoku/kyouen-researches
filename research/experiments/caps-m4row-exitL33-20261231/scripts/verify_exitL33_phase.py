"""verify_exitL33_phase.py — CAPS cross-divisor m=4 row L(33)=(33,1), d=2 side:
the twenty-sixth finite-v PHASE-TRANSITION EXIT theorem EXITL33-P. L(33)
exits for v in [2,3] with e(v) = 76, 202 and NEVER EXITS for v >= 4
(below-Phi(5) for every t >= 4). Twenty-sixth instance; the boundary
REPEATS at v=4 for the FIFTEENTH time — the 2-element finite class is
maintained fifteen times in a row (support 26 instances, a=8..33).
TWENTIETH CONSECUTIVE VSTAR-A HIT (v_A(a) = 4 for all a >= 18, K8310).
OBSERVATIONS AT a=33 (ALL FIFTEEN K8330 HANDOFF PREDICTIONS CONFIRMED by
the constructor precheck, 15/15 checks PASS): (i) DOUBLE JUDGMENT YEAR —
BOTH scheduled events fire: the v=3 front ADVANCES to the 5-LEVEL FRONT
{0,1,2,3,4} (FIRST 5-level instance; the every-4 advance rule fires at
a=33: 17, 21, 25, 29, 33) AND v=7 SEEDS {0} for the FIRST time (seed(7)
= 33, the K8331 SEED-T law fires exactly on schedule; the d_0 equality
set becomes the FOUR-VALUE {4,5,6,7} — the FIRST four-value pattern;
d_0 positivity moves to v = 8). The v=2 front KEEPS the 7-LEVEL FRONT
{0,1,2,3,4,5,6} (THIRD 7-level instance; the every-3 advance rule fires
next at a=34: 16, 19, 22, 25, 28, 31, 34), the v=4 t-deepened front
KEEPS {0,1,2} (EIGHTH deepened instance, THIRD three-point seed year;
next advance a=36), the v=5 front KEEPS {0,1} (THIRD v=5 two-point seed
year; next advance a=37), v=6 KEEPS its seed {0} (FIFTH instance; next
advance a=36). Num(4,2) = Num(4,3) = 0 seeds both finite single
crossings from equality at t=4. (ii) e(2) = 76 (+3, a NON-GLITCH year —
33 is outside the K8325 L5 even chain 28..38; the next glitch year is
34). The e(2) sequence 12, 15, 18, 21, 23, 26, 29, 31, 34, 36, 39, 41,
44, 46, 49, 51, 54, 56, 58, 61, 63, 66, 68, 71, 73, 76 for a=8..33
(increments +3,3,3,2,3,3,2,3,2,3,2,3,2,3,2,3,2,2,3,2,3,2,3,2,3). (iii)
m(2) = 27 = a-5-floor((a-22)/8) (the K8325 L3 stall law continues its
+1 increments; the next stall judgment point is a=38), and m(3) = 31 =
a-2 continues for the FOURTEENTH time. e(3) = 202 (previous 195, +7 —
the K8325 L6 alternation continues; the next double-6 pair is predicted
at (63,64)). Final sequential ratio e(3)/e(2) = 202/76 = 2.6579 (the
decrease continues for the second year). A34(3) = -2884156781705969281
< 0 < A34(4) = +540346800695577559 (sign flip stays at v=4). Degenerate
region tv <= 31: the ALL-v tracked set (K8323 lesson) is UNCHANGED at
TWENTY-NINE points — a-2 = 31 is PRIME so ZERO new (t,v) with v >= 2
appear (the growth pattern by a-2: 27 -> 0, 28 -> 3, 29 -> 0, 30 -> 4,
31 -> 0 — prime a-2 years give zero growth, supporting the a-2
factorization law); the legacy v in {2,3,4} subset stays at
TWENTY-THREE points (the K8330 kit facts file also counts 23; the
K8330 verifier docstring said twenty-four — minor erratum, docstring
only, recorded in the L(33) log).

THEOREM EXITL33-P (universal, hand proof + machine corroboration).
For q >= 4 (t = q-1 >= 4), w >= 4 (v = w-2 >= 2), N = t(w-1):
    V(L33) = 44 + 4C(N-4,t) + 2(t-1)C(N-4,t-1) - 2C(N-1,t) - (t-33)C(N-1,t-1)
             - 2C(N-33,t) - (t-1)C(N-33,t-1)            (raw, 3 base levels)
    V*D* = C(N-33,t-1)*NumL33 + 44*D*,  D* = t(tv)(tv-1)...(tv-31) > 0
    NumL33 = A34(v) t^34 + ... (degree 34 in t; closed form below)
    A34(v) = 2v^3(v+1)^29 - (v+1)^32 - v^32
           = 26*v**31 + ... (machine-embedded expanded form, G2-checked)
    A34 < 0 for v in [2,3], A34 > 0 for v >= 4.  D^34 NumL33 = 34!*A34(v).

  (a) Lemma U33-up (v >= 4): d_k(v) := D^k NumL33(4,v) > 0 for k =
      3..34 and d_0, d_1, d_2 >= 0 with equality ONLY at v=4 (d_0 = d_1
      = d_2 = 0 — the KEPT three-point t-deepened seed Num(4,4) =
      Num(5,4) = Num(6,4) = 0, EIGHTH deepened instance, THIRD
      three-point seed year), at v=5 (d_0 = d_1 = 0, ninth d_0 seed +
      THIRD v=5 two-point seed year), at v=6 (d_0 = 0, FIFTH v=6 seed
      instance, seed(6) = 29) and at v=7 (d_0 = 0, FIRST v=7 seed
      instance, seed(7) = 33); D^34 = 34!*A34(v) > 0. Ascending
      induction => NumL33 non-negative and strictly increasing from
      t=7 (v=4) / t=6 (v=5) / t=5 (v >= 6, including the freshly
      seeded v=7) => V >= 44 => below for ALL t >= 4. NEVER EXIT.
  (b) Lemma U33-down (v in [2,3]): m(2) = 27 (the L3 stall law
      continues; next stall judgment a=38), m(3) = 31 (a-2 rule
      FOURTEENTH instance). Descending induction above m; single
      crossings below. NumL33 >= 0 <=> [4, e_num(v)]. Zero fronts:
      v=2 KEEPS {0,1,2,3,4,5,6} (THIRD 7-level instance), v=3 ADVANCES
      to {0,1,2,3,4} (FIRST 5-level instance); both seed single
      crossings from equality at t=4.
  (c) Assembly: chain R(t) = C(N-33,t-1)/D*(t,v) non-decreasing from
      t0(v) = max(e+1, nb_H) via H33(t,v) = (tv-32)t^32 - (t+1)(t+2)^32
      >= 0; base C > 43 D* at t0 => NOT beyond; window scanned.
      below <=> [4,e(v)].
  (d) Lead structure: A34(v) = A_a(v), a=33 in the K8303 general ladder
      lead lemma (v^{a-2} coefficient a-7 = 26); hardcoded table
      cross-checked against build_NumL_a(33).

Gates: G1 engine regression; G2 Pascal identity + closed form (hardcoded ==
constructor) + D^34 constant + t^34 lead + t^0 zero; G3 U33-up (v >= 4,
with the d_0(4)/d_0(5)/d_0(6)/d_0(7) = 0, d_1(4)/d_1(5) = 0 and d_2(4) = 0
equality-seed exceptions — the KEPT three-point t-deepened seed and the
NEW v=7 seed); G4 U33-down (v in [2,3], v=2 KEEPS the 7-level front
k_lo=7 — the branch fires for the third time, v=3 ADVANCES to the
5-level front k_lo=5 — the branch fires for the FIRST time) + chain H33;
G5 assembly + phase-boundary contrast; G6 lead structure (A34 sign
grid, closed values A_a(2), A_a(3), v^{a-1}=0, v^{a-2} = a-7 = 26).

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

DEFS = (1, 33)

def V_raw(t, w):
    """Raw 3-base-level closed form of V(L33)."""
    N = t * (w - 1)
    return (44 + 4 * C(N - 4, t) + 2 * (t - 1) * C(N - 4, t - 1)
            - 2 * C(N - 1, t) - (t - 33) * C(N - 1, t - 1)
            - 2 * C(N - 33, t) - (t - 1) * C(N - 33, t - 1))

# ------------------------------------------------ L(33) machinery ----------
NUML33_TPOLY = [
    [0],  # t^0
    [8683317618811886495518194401280000000, 0],  # t^1
    [-35504333673331019180373277094707200000, -35280209454515126583213680492544000000, 0],  # t^2
    [65572877917416254708035086636810240000, 128083441583197059225793048703139840000, 65304614265449549588706706729205760000, 0],  # t^3
    [-73735235041905229538840425162997760000, -215748491454313665439899837709025280000, -211698973104716333550742614156902400000, -74062986403228800091898863559639040000, 0],  # t^4
    [57211756647500554229633570676449280000, 223431962134642038027050307148431360000, 326706475871767799000054946281472000000, 215271981875668606047465114829455360000, 58215020668895278488240608368803840000, 0],  # t^5
    [-32841772064300377341415961296755425280, -160527476906538144081612714455352606720, -312763533776860384644947630117299814400, -305237624096740917028401300218904576000, -152236294317376325598558610326395289600, -33949787269725847349488551795201146880, 0],  # t^6
    [14582273948594313971948268247771324416, 85624750838824538309659520268458065920, 208680549118153028881755919991317684224, 270740644589354206962541160854109306880, 198684604004592575997823751011080069120, 80115934307222084813229797678249312256, 15338328578754238151849087981525975040, 0],  # t^7
    [-5164765278172019979882831529510219776, -35410238799953907775130987821728583680, -103658506458662488348505734242960936960, -168056184557836191345174781221452599296, -163503155313101108439651199378541506560, -96351881987782582319037191940476891136, -32750506484900111220622350043354583040, -5530682218633271712904214862791663616, 0],  # t^8
    [1492254816682540641046794790297641216, 11699480247207591757342817769701349888, 39991494232779634653704601250437946368, 77842631315632016051163816481897095168, 94511659841334635382585042789566817792, 73616385269803922200979350867309925376, 36320760073514167684949294164459035648, 10710243402037733871556776349960126464, 1626367096440215807056005370038465024, 0],  # t^9
    [-357726463942545496998486904826347776, -3156406066110198131259770827279331328, -12339343045913857508741866106847869952, -28040822846522131080777681471195469824, -40846578416203093584502053845919942144, -39641870049659281201267072412258789376, -25770067321504974623141652608648076288, -10956614176239207446260292809740429312, -2862188104318586593094799108110430720, -396419105530538071770236277233424384, 0],  # t^10
    [72085929766033534315686473496585984, 706876665677931463516503117819260416, 3110460929510666983361201338687078912, 8083590031703952285526825440369126912, 13742241669310379164971841608174285312, 15986852726148870785795863193217991680, 12926226157383786288668996308778022912, 7217830250041979332765959292281971712, 2701000689925743233330099881938546432, 635062981835864012997381195898732032, 81100452109064370691639330987914496, 0],  # t^11
    [-12336430782033054359037551199905024, -133079336836205949411151767359232256, -650890371741616767856230149634172800, -1904065831785511645142815124139299712, -3701125785137521604076120902681137152, -5022231625951455693790554155990737920, -4862442777781648284792052032641273088, -3370714924366518603594361566805081344, -1651199561858853179574829219371670272, -552680551887777180689484130834525952, -118420526498839211159975909180446336, -14062811556771677203297726879163776, 0],  # t^12
    [1807500150581764737792933852453984, 21270382982229521538512513228676288, 114462108402560394661242427302047232, 372202542369390369178577896902376192, 814306864368035645275479964332635872, 1263020499512127015070511997579458880, 1425399253857119722315399869570919680, 1181793964804431031833535490273969664, 717299743364214102086045254048404000, 313277981012696900407721342951084352, 94987678190684782998823014280079616, 18732776645092169505504889716618496, 2082749316329175721295653316516096, 0],  # t^13
    [-228183125026789051815954180232544, -2908641896271342326272777698324928, -17076870956099245341816469601871584, -61101078053305520466846220413298912, -148589853607732944104722674300987648, -259348911985914535479283669128378720, -334411747097302818741261088384703424, -322936608943549715850256939100679360, -234131559810895473589866748411466592, -126442839829123065052962797390661248, -49865752800428404962876352695911776, -13836966386812955894723039561830496, -2532183199397958712451202378089120, -265048947035656985739354915094880, 0],  # t^14
    [24943722423391815157001508933840, 342347522236817390228170676479520, 2177431675642684669366936263769120, 8500652369517378513630794424769120, 22746697957560720488838685375417520, 44126097438615232123542005550958240, 64008868718648809126712846814034240, 70585484886069230147520358208483040, 59553735633134649016478480067624240, 38365226693060743572714531643398240, 18670556256940807315337600875561760, 6717544981541247996079865127634720, 1720281399518682198855230408195920, 294118070440133898029585195645920, 29116865795358951806444289053520, 0],  # t^15
    [-2370004805017721213249310038240, -34842138843473956745715739925920, -238629778289729664740009660261240, -1009314152601410976035743310090200, -2946935643112192606693565400982640, -6289926051367882567277892179555920, -10138818163996521571438306485868680, -12573237383259566097891084836037480, -12106266015792490041748104353296800, -9067199140012220213370891674026880, -5256140881693913742681154360762120, -2328760662987183203872519522639400, -770910164981471455976096659552240, -183482313132182109452626091699600, -29477004637842190429210949828040, -2770630893758513121248672774280, 0],  # t^16
    [196258640868140652967646352465, 3076631073760764469551658450890, 22572632425162117827287813866260, 102815560105725517650262075356000, 325246255669895188940204397651840, 757444531587888505036628177163120, 1343174645743545395425177466633700, 1850427055826376268336023165666000, 2002727155773909819064181958465450, 1710599647241503979896697748738180, 1151661525085296300354564126433020, 606887381304086440975538388146880, 246872803621928110665053841582120, 75728642478918385093426424755200, 16851572085175112186588505299340, 2556512155030025962661923630080, 228902074640848729331178739710, 0],  # t^17
    [-14189426244773901803553666465, -236255409711673066994724955140, -1848465318851459198195440112190, -9019953418429740035409855487890, -30729068820846032894159261767770, -77533776309157053940580975985690, -150001720885778908737030867901110, -227294596111650074205831077243370, -273193250154606818553063872676780, -262151310913117510124688416572890, -201118192555997926342590760742010, -122950730257405778717727066336150, -59394114765874640838877421246070, -22340133604967539492425990846990, -6388485627532346688665521556370, -1335956956795282412147994380910, -192220371285250543139395202820, -16441698667245351356524279290, 0],  # t^18
    [896452376168568744680811480, 15797580393157408071095026860, 131285557233859107048400001970, 683217046925580607833182985420, 2493657681805308268339755241560, 6775928480053700258643809849700, 14201985131301966229191917739720, 23474722913825266171771698154620, 31025605380615313825279572163800, 33048664420210584682164728640540, 28467141643996723298781070952460, 19813885220724962183745735523860, 11090616812721350162321995375080, 4945779976283869074689185559340, 1730435812805914952715656051400, 463704803575954698563444746740, 91534670229198719131927626000, 12539030385067697268859543080, 1027161020906645326651078410, 0],  # t^19
    [-49487541089008826444096280, -920124523642171958933862660, -8093590315137000418827816390, -44740646461016971578953128380, -174158531938453506604826693070, -507003806133620050185710369970, -1144357356863392777791244723830, -2048980090225339185041852625570, -2953423998041470595293489484790, -3458244214730852729722504403010, -3305110599287332331046971349930, -2581083169266284899399863180930, -1643304489218691204363464300970, -848021659851569728553205491190, -351168879939299563596878625810, -114879158904473862482062880070, -28977018024311038644826406010, -5420643582304643353259014290, -709435687010108303746368480, -55778781507924907219345050, 0],  # t^20
    [2384788151492460673345980, 46651778922558427887213300, 432979841885373447804612330, 2533470643477794187650457140, 10475904873287269522634507910, 32525568711606639696271190280, 78649250711569133479050348360, 151635476734334413074594141840, 236722994055256255137745722720, 302219352327314812019348866680, 317377620966328669820835478860, 274844573159654236738814494680, 196179401517979315289270759940, 115030017144266326639566527520, 55044916506303059431514891880, 21273319493180838367217902800, 6535592934603762947945464980, 1557883846406972036363544180, 277142890829718506414385690, 34765314803426978123523540, 2628647956354373892443970, 0],  # t^21
    [-100124085806115519088380, -2055529792667024384910900, -20072636834980626295337910, -123929000280128757642896460, -542434760454287748179425200, -1789025590057804553321939730, -4613609824169865672886022760, -9528691293750553352459402880, -16015561661649160973297041080, -22140039288277405396143543600, -25341952790231138236602419460, -24102895362454453741795736280, -19065392188573332410668030080, -12521814297520707720124326780, -6800278139966711047405722600, -3032270989262348615664756000, -1098383311954034747102206380, -318121278468474602626959660, -71910749387143254751025910, -12204100122906461077616700, -1471802343544293149008620, -107208004010318491635810, 0],  # t^22
    [3651174705188099386440, 78484868810226275009340, 804346652604329792626890, 5225225865466129801141500, 24132888135066792744865020, 84251759439859373827199280, 230795971899396991280042850, 508331167195480713617045760, 915144241453217620106895360, 1361794975768399036326213960, 1687346172953329259494605300, 1748498084178825683951225160, 1518156013427001029222636040, 1104121849825252117561818480, 670960049131053873964567860, 339084021263595444027893520, 141469953357960308776457880, 48205985126851072165504860, 13206110683714892399768130, 2839730959539817982331420, 461096667301167149676060, 53619773283748295470080, 3768613449476623383090, 0],  # t^23
    [-115145312544238764840, -2586172340960290198740, -27751687091272892880990, -189206801874151765863900, -919477430970418345959570, -3387200039097867529639830, -9821558892209078610381240, -22977257274979823018886930, -44108344827372676651683480, -70291600047657986937841200, -93728869433346638834549700, -105102047582528855674823280, -99375932008709281614971100, -79280541466030592541393540, -53301058180137275918206680, -30105791702367368189443020, -14213538010810658261242800, -5567396261098693089376620, -1790085505593065980470990, -465196131532352680545540, -95423483063831795955810, -14864615041816882833270, -1671783403843588044360, -113537763124840237170, 0],  # t^24
    [3121924197093749190, 73123723453116103560, 819882224194565297610, 5853009093329595851940, 29851987945276047721170, 115710254800325233988940, 354022502329180444149390, 876626823274061653304940, 1787286137055293139639660, 3036617347867695016090380, 4335338162296594970920260, 5229984536012113465147560, 5348806482800722319310660, 4644104627681077303038840, 3422213163492632808490620, 2136215677498802911766040, 1125605429482237103876190, 498005764121917157689440, 183638958267852837960210, 55855514502323645889780, 13803567102914132153610, 2707908298383345374460, 405746433158546161110, 44275088774610517980, 2909340861053643510, 0],  # t^25
    [-72203866170403110, -1760579353531996140, -20586094894913885610, -153555623027827347600, -820052532820383685680, -3336005317672930775730, -10739225563293245908890, -28057730256323611555140, -60542143777320265481850, -109231714799773344048270, -166228373772372156865620, -214644273999103181822160, -236070453877413676709760, -221583250431663443477700, -177575467910841625630980, -121375005904500645949080, -70586930486021132473290, -34794452299678325294040, -14459945964413235965250, -5029911826354567701120, -1450053107984921359920, -341483202003727851210, -64218011618097003810, -9279908785406559300, -986026390063126620, -62765837662967790, 0],  # t^26
    [1409797636700904, 35727710892885060, 434891048824183926, 3382963533926448420, 18877136816249980320, 80407695641970093540, 271654738747446628860, 746723750957030237820, 1699893699205004383080, 3245485877017376987280, 5243803984348616084970, 7215492342082744931640, 8491082973063508072320, 8566520263334752875720, 7416583871539257262920, 5507968790913322875960, 3503140137401760930360, 1902735175540441971300, 879064715073020177130, 343642917703531797780, 112897883371741010400, 30886902245307905940, 6942580471274988540, 1254342676093079820, 175302750684979320, 18216685670953224, 1124574468941790, 0],  # t^27
    [-22919129064744, -602763061567500, -7625534188358130, -61750595240751924, -359336378368376370, -1599255011779175790, -5657167055517167190, -16318867896749739750, -39081916203300257430, -78710528702489828430, -134550409099351837020, -196517858944531405710, -246348870367689472500, -265802030783923275180, -247185122468067755820, -198144901452279031260, -136765060254474742740, -81108991316619637800, -41200578770070741450, -17853126233121688080, -6566571627540574650, -2037640527242287110, -529185151973713950, -113648422262383710, -19770012187853070, -2680931821675614, -274042964003760, -16423686932814, 0],  # t^28
    [304437176604, 8297364028652, 108932261008382, 916790643528732, 5553639431106858, 25775383932829440, 95263066638934740, 287707101578119080, 723011000952137040, 1531681982719548660, 2761466101699274970, 4266112490910209940, 5674521418571391750, 6519091194748734840, 6479560601695357560, 5574452949639160560, 4148255115047817900, 2665613795724128340, 1475220673837760850, 700738962062439300, 284531561845480950, 98313507471001680, 28763225522228340, 7081855779496680, 1453326599972520, 243970213192524, 32240594831382, 3269725021836, 190420751606, 0],  # t^29
    [-3217636444, -90763074812, -1234837347858, -10784696278356, -67896743866056, -328028051013390, -1264218305428260, -3988941415842240, -10494112040163180, -23324900564531280, -44225988450033390, -72041072511828420, -101322466699151880, -123456532850536410, -130573641740893560, -119962011324227040, -95698586278088820, -66194037319980780, -39605105844013710, -20432084528916060, -9054106371830520, -3432193224212610, -1108672607954340, -304185029222880, -70684372083780, -13837663783944, -2247696723762, -291459287308, -29755812500, -1685450966, 0],  # t^30
    [26016936, 758632884, 10681934958, 96676621748, 631589701148, 3171137039784, 12721515702714, 41853829928040, 115024269194640, 267607051337340, 532260720621630, 911599525696860, 1351427028986580, 1740331447018080, 1950999514511130, 1905745929566400, 1621650751125480, 1200516185273580, 771407421215130, 428818001009580, 205374142193220, 84350412449160, 29575319849790, 8823482520840, 2238784460640, 484733113956, 89933530554, 14194944708, 1831907148, 193943408, 10693654, 0],  # t^31
    [-151096, -4549244, -66213490, -620186588, -4198504638, -21874029114, -91189742868, -312263700606, -894727246140, -2174216575440, -4525640549430, -8128624441080, -12665818404330, -17184438785430, -20347978664880, -21049590035250, -19021441007520, -14995482114060, -10287887032830, -6119915188380, -3141082496370, -1382485597350, -518096238660, -164142923490, -43747916940, -9831258216, -1895223834, -324199120, -50304038, -6760138, -805984, -43294, 0],  # t^32
    [561, 17422, 261818, 2534828, 17758558, 95869244, 414689618, 1475555148, 4400022042, 11145937140, 24227637330, 45528472860, 74370906870, 106005256140, 132159506730, 144278303100, 137906318700, 115252317360, 83985871950, 53134914180, 29004434970, 13541847540, 5342810070, 1751308260, 465395190, 96673356, 14861862, 1590708, 142738, 27908, 7214, 1604, 84, 0],  # t^33
    [-1, -32, -496, -4958, -35902, -200564, -898884, -3318354, -10280790, -27098760, -61390680, -120440190, -205762830, -307313580, -402241020, -461930850, -465352560, -410605200, -316318080, -211645770, -122000970, -59829900, -24452220, -8018790, -1934010, -244296, 43848, 36134, 11542, 2348, 316, 26, 0],  # t^34
]

# A34_CS: v^0..v^32 (published convention: v^{a-1} coefficient 0 kept at
# the tail, 33 elements) — identical to NUML33_TPOLY[34].
A34_CS = [-1, -32, -496, -4958, -35902, -200564, -898884, -3318354, -10280790, -27098760, -61390680, -120440190, -205762830, -307313580, -402241020, -461930850, -465352560, -410605200, -316318080, -211645770, -122000970, -59829900, -24452220, -8018790, -1934010, -244296, 43848, 36134, 11542, 2348, 316, 26, 0]   # v^0..v^32 (v^32 coeff 0)

def A34(v):
    return (26*v**31 + 316*v**30 + 2348*v**29 + 11542*v**28 + 36134*v**27
            + 43848*v**26 - 244296*v**25 - 1934010*v**24 - 8018790*v**23 - 24452220*v**22
            - 59829900*v**21 - 122000970*v**20 - 211645770*v**19 - 316318080*v**18 - 410605200*v**17
            - 465352560*v**16 - 461930850*v**15 - 402241020*v**14 - 307313580*v**13 - 205762830*v**12
            - 120440190*v**11 - 61390680*v**10 - 27098760*v**9 - 10280790*v**8 - 3318354*v**7
            - 898884*v**6 - 200564*v**5 - 35902*v**4 - 4958*v**3 - 496*v**2
            - 32*v**1 - 1)

def pval(cs, x):
    r = 0
    for c in reversed(cs):
        r = r * x + c
    return r

def NumL33(t, v):
    r = 0
    for k in range(34, -1, -1):
        r = r * t + pval(NUML33_TPOLY[k], v)
    return r

def Dstar(t, v):
    p = t
    for i in range(32):
        p *= (t * v - i)
    return p

def dNum(t, v, k):
    """D^k NumL33 at t via binomial sum (k <= 34)."""
    s = 0
    for j in range(k + 1):
        if (k - j) % 2 == 0:
            s += comb(k, j) * NumL33(t + j, v)
        else:
            s -= comb(k, j) * NumL33(t + j, v)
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

# D_K_CS[k] = d_k(v) = D^k NumL33(4, v) as v-polynomial, k = 0..34.
def _build_dk():
    cs = list(NUML33_TPOLY)
    res = []
    for k in range(35):
        val = [0]
        for j, c in enumerate(cs):
            if any(x != 0 for x in c):
                val = vadd(val, vscale(c, 4**j))
        res.append(val)
        cs = tpoly_delta(cs)
    return res
D_K_CS = _build_dk()

E_TABLE = {2: 76, 3: 202}
M_TABLE = {2: 27, 3: 31}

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

# below(t, v) via the Pascal form: V >= 1 <=> C*Num + 43 D* >= 0
def below_fast(t, v):
    N = t * (v + 1)
    return C(N - 33, t - 1) * NumL33(t, v) + 43 * Dstar(t, v) >= 0

# H33(t, v) = (tv-31)t^31 - (t+1)(t+2)^31 as t-poly at fixed v (ascending)
def H33_cs(v):
    h = [0]*34
    b32 = [comb(32, j) * 2**(32 - j) for j in range(33)]   # (t+2)^32
    for j in range(33):
        h[j + 1] += b32[j]
        h[j] += b32[j]
    cs = [0]*34
    cs[33] += v
    cs[32] += -32
    for j in range(34):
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
    for t in range(4, 44):
        for w in range(4, 33):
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

@gate("G2_lemma_P_L33")
def g2():
    # hardcoded table == independent constructor (build_NumL_a(32), K8303 G6)
    built = build_NumL_a(33)
    assert len(built) == len(NUML33_TPOLY), (len(built), len(NUML33_TPOLY))
    for k in range(len(NUML33_TPOLY)):
        assert built[k] == NUML33_TPOLY[k], (k, built[k], NUML33_TPOLY[k])
        CHECKS[0] += 1
    # Pascal identity on grid
    for t in range(33, 46):
        for w in range(4, 16):
            v = w - 2
            N = t * (w - 1)
            V = V_raw(t, w)
            Ds = Dstar(t, v)
            assert Ds > 0, (t, w)
            n = N - 33
            assert n - t + 1 == t * v - 32, (t, w)
            lhs = V * Ds
            rhs = C(n, t - 1) * NumL33(t, v) + 44 * Ds
            assert lhs == rhs, (t, w)
            CHECKS[0] += 2
    # t^34 lead: A34(v) and its structural form
    for v in range(1, 15):
        assert pval(NUML33_TPOLY[34], v) == A34(v), v
        assert A34(v) == 2*v**3*(v+1)**29 - (v+1)**32 - v**32, v
        CHECKS[0] += 2
    # D^34 constant
    for v in range(1, 15):
        assert dNum(4, v, 34) == 295232799039604140847618609643520000000 * A34(v), v
        assert dNum(9, v, 34) == dNum(4, v, 34), v
        CHECKS[0] += 2
    # t^0 coefficient zero
    for v in range(2, 5):
        assert NumL33(0, v) == 0, v
        CHECKS[0] += 1

@gate("G3_lemma_U33up_never_exit")
def g3():
    # d_k identities: symbolic v-polys match binomial-sum evaluation
    for k in range(0, 35):
        for v in range(2, 41):
            assert pval(D_K_CS[k], v) == dNum(4, v, k), (k, v)
            CHECKS[0] += 1
    # universal positivity for v >= 4 (sound dominance bound + grid); the
    # a=33 DOUBLE JUDGMENT YEAR (both scheduled events fire; K8330
    # handoff): d_0 equality becomes {4,5,6,7} (NINTH, EIGHTH, FIFTH and
    # the NEW FIRST v=7 instances; d_0 positivity moves to v = 8); the
    # v=4 t-deepened front KEEPS {0,1,2} (d_1(4) = d_2(4) = 0, Num(4,4)
    # = Num(5,4) = Num(6,4) = 0, EIGHTH deepened instance, THIRD
    # three-point seed year — d_1 positivity stays from v = 6, d_2
    # positivity from v = 5) AND the v=5 front KEEPS {0,1} (d_1(5) = 0,
    # Num(4,5) = Num(5,5) = 0, THIRD v=5 two-point seed year); v=6 KEEPS
    # its seed {0} (d_0(6) = 0, FIFTH instance, seed(6) = 29); v=7 SEEDS
    # {0} for the FIRST time (d_0(7) = 0, seed(7) = 33 — the K8331
    # SEED-T law fires exactly on schedule)
    assert pval(D_K_CS[0], 4) == 0, "d0(4) must be 0 (v=4 equality seed)"
    assert pval(D_K_CS[0], 5) == 0, "d0(5) must be 0 (v=5 equality seed)"
    assert pval(D_K_CS[0], 6) == 0, "d0(6) must be 0 (v=6 seed {0}, fifth instance: seed(6)=29)"
    assert pval(D_K_CS[0], 7) == 0, "d0(7) must be 0 (v=7 seed {0}, FIRST v=7 instance: seed(7)=33)"
    assert pval(D_K_CS[1], 4) == 0, "d1(4) must be 0 (v=4 front {0,1,2}, first t-deepening)"
    assert pval(D_K_CS[1], 5) == 0, "d1(5) must be 0 (v=5 front {0,1}, first instance)"
    assert pval(D_K_CS[2], 4) == 0, "d2(4) must be 0 (v=4 front {0,1,2}, second t-deepening)"
    CHECKS[0] += 7
    nb = positive_forall_ge(D_K_CS[0], 8)
    BOUNDS["up_d0_nb"] = nb
    assert nb <= 4000, (0, nb)
    CHECKS[0] += 1
    for k in range(1, 35):
        nb = positive_forall_ge(D_K_CS[k], 6 if k == 1 else (5 if k == 2 else 4))
        BOUNDS[f"up_d{k}_nb"] = nb
        assert nb <= 4000, (k, nb)
        CHECKS[0] += 1
    # D^33 > 0 for v >= 4
    nbA = positive_forall_ge(A34_CS, 4)
    BOUNDS["up_A34_nb"] = nbA
    # direct grid corroboration far beyond nb
    for v in range(4, 2001):
        assert A34(v) > 0, v
        CHECKS[0] += 1
    assert pval(D_K_CS[0], 4) == 0
    assert pval(D_K_CS[0], 5) == 0
    assert pval(D_K_CS[0], 6) == 0
    assert pval(D_K_CS[0], 7) == 0
    assert pval(D_K_CS[1], 4) == 0
    assert pval(D_K_CS[1], 5) == 0
    assert pval(D_K_CS[2], 4) == 0
    for v in range(8, 2001):
        assert pval(D_K_CS[0], v) > 0, (0, v)
        CHECKS[0] += 1
    for k in range(1, 35):
        for v in range(6 if k == 1 else (5 if k == 2 else 4), 2001):
            assert pval(D_K_CS[k], v) > 0, (k, v)
            CHECKS[0] += 1
    # step identity D^k(t+1) = D^k(t) + D^{k+1}(t)
    for k in range(0, 34):
        for v in range(4, 25):
            for t in range(4, 30):
                assert dNum(t + 1, v, k) == dNum(t, v, k) + dNum(t, v, k + 1), (k, v, t)
                CHECKS[0] += 1
    # ascending corroboration: Num non-negative and increasing on [4, 300]
    # (v=4 keeps the DEEPENED three-point equality Num(4,4) = Num(5,4) =
    # Num(6,4) = 0 — eighth deepened instance: flat at t=5,6, strictly
    # increasing from t=7; v=5 keeps the two-point seed Num(4,5) =
    # Num(5,5) = 0, strictly increasing from t=6; v=6 keeps its seed
    # Num(4,6) = 0 and the NEWLY SEEDED v=7 has Num(4,7) = 0, both
    # strictly increasing from t=5)
    for v in range(4, 41):
        prev = NumL33(4, v)
        if v in (4, 5, 6, 7):
            assert prev == 0, v
        else:
            assert prev > 0, v
        if v == 4:
            assert NumL33(5, v) == 0, v
            assert NumL33(6, v) == 0, v
            prev = NumL33(6, v)
            lo = 7
        elif v == 5:
            assert NumL33(5, v) == 0, v
            prev = NumL33(5, v)
            lo = 6
        else:
            lo = 5
        for t in range(lo, 301):
            cur = NumL33(t, v)
            assert cur > prev, (v, t)
            prev = cur
        CHECKS[0] += 1
    # V-level: V >= 43 on a grid
    for v in range(4, 26):
        w = v + 2
        for t in range(4, 81):
            assert V_raw(t, w) >= 44, (v, t)
            CHECKS[0] += 1
    # engine end-to-end
    for v in range(4, 21):
        w = v + 2
        for t in (4, 10, 50, 100):
            rows = profile_of(DEFS, t, w)
            assert B_of(rows, t) is not None and B_of(rows, t) < phi5(t, w), (v, t)
            CHECKS[0] += 1

@gate("G4_lemma_U33down_finite_classes")
def g4():
    for v in range(2, 4):
        e = E_TABLE[v]
        m = M_TABLE[v]
        BOUNDS[f"v{v}_m"] = m
        # (1) m(v) structure (zero fronts at a=33: v=2 KEEPS the 7-level
        # front {0,1,2,3,4,5,6} (THIRD 7-level instance; the every-3
        # advance rule fires next at a=34); v=3 ADVANCES to the 5-level
        # front {0,1,2,3,4} (FIRST 5-level instance; the every-4 advance
        # rule FIRES at a=33: 17, 21, 25, 29, 33); Num(4,v) = 0 for both
        # seeds the single crossing Num >= 0 on [4, e] from equality at
        # t=4)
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
                                assert v == 3, (v, 4)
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
        for k in range(m + 1, 35):
            assert dNum(4, v, k) < 0, (v, k)
            CHECKS[0] += 1
        assert A34(v) < 0, v
        CHECKS[0] += 1
        # (2) D^k < 0 on [4, 400] for k > m (descending induction corroboration)
        for k in range(m + 1, 35):
            for t in range(4, 401):
                assert dNum(t, v, k) < 0, (v, k, t)
                CHECKS[0] += 1
        # (3) tail dominations
        cs_t = [pval(NUML33_TPOLY[k], v) for k in range(35)]
        nb_num = nb_per_term(cs_t, False)
        BOUNDS[f"v{v}_nbNum"] = nb_num
        assert nb_num <= 500000, (v, nb_num)
        cs_m = list(NUML33_TPOLY)
        for _ in range(m):
            cs_m = tpoly_delta(cs_m)
        cs_m_v = [pval(c, v) for c in cs_m]
        nb_m = nb_per_term(cs_m_v, False)
        BOUNDS[f"v{v}_nbDm"] = nb_m
        assert nb_m <= 500000, (v, nb_m)
        # (4) single crossings: Num >= 0 exactly on [4, e]; D^m + then -
        states = [1 if NumL33(t, v) >= 0 else 0 for t in range(4, nb_num + 1)]
        trans = [i for i in range(1, len(states)) if states[i] != states[i - 1]]
        assert len(trans) == 1 and states[0] == 1, (v, trans)
        assert trans[0] + 4 - 1 == e, (v, trans, e)
        assert NumL33(e, v) >= 0 and NumL33(e + 1, v) < 0, (v, e)
        CHECKS[0] += 4
        stm = [1 if tpoly_at(cs_m, t, v) >= 0 else 0 for t in range(4, nb_m + 1)]
        transm = [i for i in range(1, len(stm)) if stm[i] != stm[i - 1]]
        assert len(transm) == 1 and stm[0] == 1, (v, "Dm", transm)
        CHECKS[0] += 1
        # intermediate D^k (k < m) single crossing
        cs_k = list(NUML33_TPOLY)
        for k in range(0, m):
            stk = [1 if tpoly_at(cs_k, t, v) >= 0 else 0
                   for t in range(4, min(nb_num, 4000) + 1)]
            trk = [i for i in range(1, len(stk)) if stk[i] != stk[i - 1]]
            assert len(trk) == 1 and stk[0] == 1, (v, k, trk)
            CHECKS[0] += 1
            cs_k = tpoly_delta(cs_k)
        # (5) chain: H33 >= 0 for t >= nb_H; t0 = max(e+1, nb_H); C > 42 D* at t0
        hcs = H33_cs(v)
        nb_h = nb_per_term(hcs, True)
        BOUNDS[f"v{v}_nbH"] = nb_h
        t0 = max(e + 1, nb_h)
        n0 = t0 * (v + 1) - 33
        assert C(n0, t0 - 1) > 43 * Dstar(t0, v), (v, t0)
        BOUNDS[f"v{v}_t0"] = t0
        CHECKS[0] += 1
        # ratio step identities on a grid
        for t in range(t0, t0 + 40):
            n = t * (v + 1) - 33
            assert C(n + v + 1, t) >= C(n, t), (v, t)
            assert C(n, t) * t == C(n, t - 1) * (t * v - 32), (v, t)
            assert Dstar(t + 1, v) * t**33 <= Dstar(t, v) * (t + 1) * (t + 2)**32, (v, t)
            assert (t * v - 32) * t**32 >= (t + 1) * (t + 2)**32, (v, t)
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
        assert E_TABLE[v] == {2: 76, 3: 202}[v]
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
    # B-level sweep: t=4..43, w=4..16
    for t in range(4, 44):
        for w in range(4, 17):
            v = w - 2
            rows = profile_of(DEFS, t, w)
            below = (B_of(rows, t) is not None and B_of(rows, t) < phi5(t, w))
            expected = (t <= E_TABLE[v]) if v <= 3 else True
            assert below == expected, (t, w)
            assert below == (V_cf(DEFS, t, w) >= 1), (t, w)
            assert below == (V_raw(t, w) >= 1), (t, w)
            CHECKS[0] += 3
    # phase-boundary contrast: v=3 exits at 202; v=4 never exits
    assert below_fast(202, 3) and not below_fast(203, 3)
    CHECKS[0] += 2
    for t in (203, 2030, 20300):
        assert NumL33(t, 4) > 0, t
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
    (Same constructor as K8303 G6 / K8305-K8330 G2; independence check for a=33.)"""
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
    # A34 = A_a with a=33: structural form already asserted in G2; here the
    # v*(33) = 4 observation grid and the universal small-v closed values.
    for v in range(2, 4):
        assert A34(v) < 0, v
        CHECKS[0] += 1
    for v in range(4, 2001):
        assert A34(v) > 0, v
        CHECKS[0] += 1
    # universal closed values (general ladder lead lemma, K8303):
    # A_a(2) = -11*3^{a-4} - 2^{a-1}, A_a(3) = -10*4^{a-4} - 3^{a-1}
    assert A34(2) == -11 * 3**29 - 2**32, A34(2)
    assert A34(3) == -10 * 4**29 - 3**32, A34(3)
    CHECKS[0] += 2
    # v^{a-1} coefficient 0 and v^{a-2} coefficient a-7 (a=33: v^32 -> 0, v^31 -> 26)
    assert A34_CS[32] == 0 and A34_CS[31] == 26, A34_CS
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
