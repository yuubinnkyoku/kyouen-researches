"""verify_exitL32_phase.py — CAPS cross-divisor m=4 row L(32)=(32,1), d=2 side:
the twenty-fifth finite-v PHASE-TRANSITION EXIT theorem EXITL32-P. L(32)
exits for v in [2,3] with e(v) = 73, 195 and NEVER EXITS for v >= 4
(below-Phi(5) for every t >= 4). Twenty-fifth instance; the boundary
REPEATS at v=4 for the FOURTEENTH time — the 2-element finite class is
maintained fourteen times in a row (support 25 instances, a=8..32).
NINETEENTH CONSECUTIVE VSTAR-A HIT (v_A(a) = 4 for all a >= 18, K8310).
OBSERVATIONS AT a=32 (ALL TWELVE K8329 SHARP PREDICTIONS CONFIRMED by the
constructor precheck, 13/13 checks PASS): (i) STABILITY YEAR — every
front KEEPS its a=31 level: the v=2 front KEEPS the 7-LEVEL FRONT
{0,1,2,3,4,5,6} (SECOND 7-level instance; the every-3 advance rule
fires next at a=34: 16, 19, 22, 25, 28, 31, 34), the v=3 front KEEPS
{0,1,2,3} (FOURTH 4-level instance; the every-4 rule fires next at
a=33), the v=4 t-deepened front KEEPS {0,1,2} (SEVENTH deepened
instance, SECOND three-point seed year; next advance a=36), the v=5
front KEEPS {0,1} (SECOND v=5 two-point seed year; next advance a=37),
v=6 KEEPS its seed {0} (FOURTH instance; next advance a=36). The d_0
equality set KEEPS {4,5,6} (FOURTH year of the three-value pattern; d_0
positivity stays from v = 7); v=7 has NO seed yet (seed(7) = 33, so a=33
is the next SEEDING year). Num(4,2) = Num(4,3) = 0 seeds both finite
single crossings from equality at t=4. (ii) e(2) = 73 (+2, a GLITCH year
— 32 is the THIRD point of the K8325 L5 even chain 28..38 after the a=31
non-glitch +3; the next glitch years are 34, 36, 38). The e(2) sequence
12, 15, 18, 21, 23, 26, 29, 31, 34, 36, 39, 41, 44, 46, 49, 51, 54, 56,
58, 61, 63, 66, 68, 71, 73 for a=8..32 (increments +3,3,3,2,3,3,2,3,2,3,
2,3,2,3,2,3,2,2,3,2,3,2,3,2). (iii) m(2) = 26 = a-5-floor((a-22)/8) (the
K8325 L3 stall law continues its +1 increments; the next stall judgment
point is a=38), and m(3) = 30 = a-2 continues for the THIRTEENTH time.
e(3) = 195 (previous 189, +6 — the K8325 L6 alternation continues; the
next double-6 pair is predicted at (63,64)). Final sequential ratio
e(3)/e(2) = 195/73 = 2.6712 (the a=31 decrease REVERSES back to an
increase). A33(3) = -721193613775563307 < 0 < A33(4) =
+107147022935430033971 (sign flip stays at v=4). Degenerate region
tv <= 30: the ALL-v tracked set (K8323 lesson) GROWS by FOUR points to
TWENTY-NINE — a-2 = 30 = 2*3*5 is highly composite so FOUR new (t,v)
with v >= 2 appear: (15,2), (10,3), (6,5), (5,6) (the FIRST four-point
growth of the degenerate region; the K8329 log prediction is confirmed
exactly); the legacy v in {2,3,4} subset grows to TWENTY-FOUR points.

THEOREM EXITL32-P (universal, hand proof + machine corroboration).
For q >= 4 (t = q-1 >= 4), w >= 4 (v = w-2 >= 2), N = t(w-1):
    V(L32) = 43 + 4C(N-4,t) + 2(t-1)C(N-4,t-1) - 2C(N-1,t) - (t-32)C(N-1,t-1)
             - 2C(N-32,t) - (t-1)C(N-32,t-1)            (raw, 3 base levels)
    V*D* = C(N-32,t-1)*NumL32 + 43*D*,  D* = t(tv)(tv-1)...(tv-30) > 0
    NumL32 = A33(v) t^33 + ... (degree 33 in t; closed form below)
    A33(v) = 2v^3(v+1)^28 - (v+1)^31 - v^31
           = 25*v**30 + 291*v**29 + 2057*v**28 + 9485*v**27 + 26649*v**26
             + 17199*v**25 - 261495*v**24 - 1672515*v**23 - 6346275*v**22
             - 18105945*v**21 - 41723955*v**20 - 80277015*v**19 - 131368755*v**18
             - 184949325*v**17 - 225655875*v**16 - 239696685*v**15 - 222234165*v**14
             - 180006855*v**13 - 127306725*v**12 - 78456105*v**11 - 41984085*v**10
             - 19406595*v**9 - 7692165*v**8 - 2588625*v**7 - 729729*v**6 - 169155*v**5
             - 31409*v**4 - 4493*v**3 - 465*v**2 - 31*v**1 - 1
    A33 < 0 for v in [2,3], A33 > 0 for v >= 4.  D^33 NumL32 = 33!*A33(v).

  (a) Lemma U32-up (v >= 4): d_k(v) := D^k NumL32(4,v) > 0 for k =
      3..33 and d_0, d_1, d_2 >= 0 with equality ONLY at v=4 (d_0 = d_1
      = d_2 = 0 — the KEPT three-point t-deepened seed Num(4,4) =
      Num(5,4) = Num(6,4) = 0, SEVENTH deepened instance, SECOND
      three-point seed year), at v=5 (d_0 = d_1 = 0, eighth d_0 seed +
      SECOND v=5 two-point seed year) and at v=6 (d_0 = 0, FOURTH v=6
      seed instance); D^33 = 33!*A33(v) > 0. Ascending induction =>
      NumL32 non-negative and strictly increasing from t=7 (v=4) / t=6
      (v=5) / t=5 (v >= 6) => V >= 43 => below for ALL t >= 4. NEVER
      EXIT.
  (b) Lemma U32-down (v in [2,3]): m(2) = 26 (the L3 stall law
      continues; next stall judgment a=38), m(3) = 30 (a-2 rule
      THIRTEENTH instance). Descending induction above m; single
      crossings below. NumL32 >= 0 <=> [4, e_num(v)]. Zero fronts:
      v=2 KEEPS {0,1,2,3,4,5,6} (SECOND 7-level instance), v=3 KEEPS
      {0,1,2,3} (FOURTH 4-level instance); both seed single crossings
      from equality at t=4.
  (c) Assembly: chain R(t) = C(N-32,t-1)/D*(t,v) non-decreasing from
      t0(v) = max(e+1, nb_H) via H32(t,v) = (tv-31)t^31 - (t+1)(t+2)^31
      >= 0; base C > 42 D* at t0 => NOT beyond; window scanned.
      below <=> [4,e(v)].
  (d) Lead structure: A33(v) = A_a(v), a=32 in the K8303 general ladder
      lead lemma (v^{a-2} coefficient a-7 = 25); hardcoded table
      cross-checked against build_NumL_a(32).

Gates: G1 engine regression; G2 Pascal identity + closed form (hardcoded ==
constructor) + D^33 constant + t^33 lead + t^0 zero; G3 U32-up (v >= 4,
with the d_0(4)/d_0(5)/d_0(6) = 0, d_1(4)/d_1(5) = 0 and d_2(4) = 0
equality-seed exceptions — the KEPT three-point t-deepened seed); G4
U32-down (v in [2,3], v=2 KEEPS the 7-level front k_lo=7 — the branch
fires for the second time, v=3 KEEPS the 4-level front) + chain H32;
G5 assembly + phase-boundary contrast; G6 lead structure (A33 sign
grid, closed values A_a(2), A_a(3), v^{a-1}=0, v^{a-2} = a-7 = 25).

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

DEFS = (1, 32)

def V_raw(t, w):
    """Raw 3-base-level closed form of V(L32)."""
    N = t * (w - 1)
    return (43 + 4 * C(N - 4, t) + 2 * (t - 1) * C(N - 4, t - 1)
            - 2 * C(N - 1, t) - (t - 32) * C(N - 1, t - 1)
            - 2 * C(N - 32, t) - (t - 1) * C(N - 32, t - 1))

# ------------------------------------------------ L(32) machinery ----------
NUML32_TPOLY = [
    [0],  # t^0
    [-263130836933693530167218012160000000, 0],  # t^1
    [1067915237466585625763819972198400000, 1060405717364571992897057115340800000, 0],  # t^2
    [-1954695838786353608553674747412480000, -3813945608016025586629440460554240000, -1944510675504194938740056040407040000, 0],  # t^3
    [2175167854639965937281416679260160000, 6357956615514100019497847149117440000, 6231785394399968571289023946014720000, 2182034749645692610229612530483200000, 0],  # t^4
    [-1667775417965472372495519818096640000, -6507116749769565080634030126489600000, -9503473157369446428379840800153600000, -6255964557729110538512012359802880000, -1694846449668441605418505210060800000, 0],  # t^5
    [944666565040451665724861862989660160, 4613414122300026509370589224869314560, 8978321194353651764958910642523750400, 8751044488281971385389713332675379200, 4361446627161892634855347036714598400, 975366161785073968281688885388328960, 0],  # t^6
    [-413260829804662494127982011660050432, -2424597036645502661556130534707462144, -5902809417325919162359584060906995712, -7648314447207041685301028020178411520, -5605477226071274973760706916669726720, -2259457879043676646399971664021635072, -434207503250473795003203102582349824, 0],  # t^7
    [143984983283859317750146955086368768, 986390189078647731099870205929890304, 2884606729866563151619904174704147968, 4670799571199004824258094553510758912, 4537809038277741114354197531677201920, 2670775313396307492058141846382028288, 907832813106123637537286029989026304, 154024036070132459635772373429640704, 0],  # t^8
    [-40856661618141858281716601067008256, -320070368184373432569970868754657024, -1093015962141451616846773813747739904, -2124976623873453250359677752935303936, -2576346403705873730132893394677758720, -2003744620859810297837215057171819776, -987469291299758435830572020076973824, -291320472546645643179862386471348480, -44480039056514511318281175396431616, 0],  # t^9
    [9602115221951625415659706174525440, 84658124978441194114598312558966784, 330643142737430435761292875064454912, 750507893183227802457994205807884032, 1091730902208058181301136241259896064, 1057872265847740386591370030700593920, 686633616584420917329951569148098304, 291640912349709490284341081107752192, 76256602701600353129023885624253952, 10627319628215560309198521235421184, 0],  # t^10
    [-1893448925578239663637174767335168, -18552560506929882729683542231638016, -81561076879492955269426165204174208, -211725785147309540239721168356767744, -359449331235864464120278264373941248, -417503138401479869458337152496532480, -337003000018131082980745875243404544, -187885682813701880172350177185809408, -70250604330940229693424535166517504, -16540962484681279153702767754588928, -2126835951436319075637299663731072, 0],  # t^11
    [316453995650145899860617467653632, 3411010420360819441230133069252160, 16667867643576122042649577546169088, 48705126889888596129895809637984640, 94547526568431232898816178300772800, 128096169072616998577385420908258944, 123804215417864685206792616713917440, 85668638217816796671476929689067776, 41901511419748031132251644526765440, 14016160310661414448371050955720000, 3008957576047293417299041529007872, 359971721614766739024886586276224, 0],  # t^12
    [-45183216816109661755524738933344, -531272498888288758011108307017824, -2856285563398756734421815122407040, -9277788754261922669369283348527712, -20271516205804422927430725956933536, -31393490504772497858872962660475584, -35367174282142272220909905411697920, -29266750107824709307652823457368000, -17730121918833593491041622939392672, -7731875049460729038777600153226976, -2343372567362016503687138396278400, -463264144402655219472438969331680, -51913143744751906864540534974720, 0],  # t^13
    [5545451763959981516982710342400, 70627978363608254587042794310080, 414273989256978790345590461429360, 1480656391598508948412439587013680, 3596110957388600366352500846897200, 6267090901722534952519476009384400, 8066721471357272511822996542655360, 7774584041457106438704746227626720, 5624927855125646080587986056376160, 3031745151549917366828154262600800, 1193890811847284522079829968390000, 331224574221359138148140685367280, 60792498536423929703736388921360, 6416094979644412958187712271280, 0],  # t^14
    [-587826383619146473939963593680, -8060766335580659484030802547360, -51219922097273602978305197531400, -199742287032016295573706800882080, -533797387455338923551870043257280, -1033939598734330173870069424379040, -1497181678611272025035270737192920, -1647711225771060640575958137021600, -1387155659579487488623251159743760, -891616414574364027639705756558560, -433015815110651243937991033978040, -155576899744851094354304616430560, -39843580727337617623058595311200, -6835622518145956816507179300480, -682557974127567223726121396280, 0],  # t^15
    [54005406709047719373010498320, 793233281988701093660931759690, 5427453817263293491984611183090, 22930608856859511411531610466910, 66864955889593351581994663332390, 142500338400966974018087568295770, 229293744564754235533470274381410, 283775615209515979941079168910430, 272621073070913119949486640620070, 203691562664987026926438037926030, 117791575489425880307072095117830, 52076580249182210269877016938250, 17216163264270813490125427221090, 4098829646746408786773696296910, 661114486786060574866822326390, 62695331257843786984184479770, 0],  # t^16
    [-4310704065427058593776844065, -67513160000505709969290208995, -494833151189339881574657801115, -2251359473592611247944713157175, -7112662797636408728312633364195, -16539065060610712109341521583095, -29276888894433884395457958021375, -40251351298238140704645832070955, -43464115817857327345990880181825, -37030392406159946334623936690265, -24864320899216984621940282066145, -13068439693990404951905375662965, -5304205584668682508261798163265, -1624989227851937812625383392525, -361806366559434052886646149445, -55138006223973579332243522505, -4982183820086530012977066585, 0],  # t^17
    [299355217555964945750812800, 4979453342102777948559190140, 38918959314812574188418173790, 189693726428429148211872869550, 645393160369806760844218149450, 1625926198896050688081899732250, 3140029586195677814488104033870, 4748265488998426338773921244270, 5693764303116432583475778164250, 5449358667197335269152229391650, 4168800593112268410033272957850, 2541035921616430217977167168570, 1224033106280601321700131806670, 459327292958241331270371088350, 131191515161966208126341853450, 27457588688693640155238964650, 3970923030123446162261449965, 342839572818193885414383465, 0],  # t^18
    [-18093853291291024209999960, -318533827320482085656407020, -2644337031980507131477895130, -13744993028020169052422874210, -50100112622991307037533260780, -135924405805876916071450384710, -284379220428459723537108584880, -469081532859034889501582317170, -618494523630629445801521703300, -657056821964820226013953844670, -564288485980212718194199698540, -391507184964194312539883020950, -218426671635149751537820535700, -97105982563913903946481343970, -33892181675448652476135726000, -9071597357487542953953248790, -1792718630231866557758594340, -246995943418171493384624685, -20426138248970676607102305, 0],  # t^19
    [951323872658115219215040, 17669427795309208121949060, 155251346050358546850241950, 857171361512830679613530790, 3332065467406849247662283220, 9684915428546351978365444980, 21820075353628004876716977780, 38987000926323358198042321500, 56060780644017518609114822220, 65462858513343490318324434060, 62371371707309000597442838800, 48543266793082256380220915880, 30794853916370313456873540900, 15833677698110815341911285820, 6534647553395888856413408460, 2132126516909837889446762820, 537214662624559858927974660, 100637453427481315658817600, 13256580105621433476103065, 1052362979052480418311225, 0],  # t^20
    [-43438311479828650125180, -848820657031079110735800, -7868930901829320290894910, -45985258150862509376374350, -189881544538994368296943650, -588597507327192971209458480, -1420643468013644317034873400, -2733158204639585407566590280, -4256352762118792602322489200, -5418744199181305719277636800, -5672434439684654900704389060, -4894813620722217490191422100, -3480292397231647824872105580, -2032317113245902527596179600, -968528821932443648573069400, -372908682552870257181779400, -114243535498424855928569700, -27203501727122693769813960, -4847863560130008658704750, -612577417887772333783605, -46770285914746558110765, 0],  # t^21
    [1717750737160208150400, 35224939333617257902860, 343567425666143224441350, 2118443835844182847987350, 9258975612578969522686350, 30487250888785754317595250, 78473650713367714049012040, 161723423918135457004044600, 271140799918314131465095800, 373751370400118971653010800, 426402999448655551207622100, 404055285407480667903857460, 318293365513936472311169700, 208114365298075831597848300, 112490379658480495859623800, 49925670586742911713643800, 18008643254758329948105240, 5199796971281975223388500, 1174211738108358608827350, 199698982240973378149350, 24283783604785812532425, 1786289392428062570685, 0],  # t^22
    [-58588605091754279880, -1257913419607194212460, -12875634994636689738450, -83530879753578191803050, -385215407512420556777160, -1342583144125262274392430, -3670737459547889400898410, -8066942421787793770504200, -14485785605205555173766480, -21492489422038297478443680, -26540803624262256205209060, -27397172576737595614857420, -23685039855544417216885200, -17142842970890606242340340, -10363138310134602513433380, -5208626123487621704586600, -2161380247648375157188200, -732958517947640930864100, -200110197752449250319690, -42987305854662012635610, -6997797944533774308840, -821529109048883511705, -58312821175965902325, 0],  # t^23
    [1713839619772257120, 38445375156455618520, 412016789163332121210, 2805158661228756780090, 13611096683479258143180, 50054140565452125582480, 144850978763711777987430, 338106800436863519022390, 647353038782822288433660, 1028524763172888859054320, 1366713460894116188645220, 1526463329253330312264420, 1436764835343901091279160, 1140372281286287561497440, 762329509382199261454380, 427928365919254046683980, 200730370625317317521880, 78126578981422717557240, 24979618766476847483010, 6466330565379940024770, 1325099040563104426620, 207055525686127095120, 23546619991166743185, 1615076862046279905, 0],  # t^24
    [-42669229615802790, -998138973940905030, -11176354765650499620, -79670972568597565740, -405697792708453510980, -1569731394243867764910, -4792946105332748383020, -11840657907079329608280, -24076384901901351200610, -40779667422262601795820, -58012957988444343953640, -69696850136704953899880, -70943564528829378324120, -61264342798774381588140, -44869565319524220901080, -27817737931180281015360, -14548897248840676434570, -6386900733382166055630, -2337176652830771268660, -706123507339899268620, -173710445721048976740, -34043475355991531430, -5120372461999071420, -566172687412006155, -37575297738811755, 0],  # t^25
    [894988986503040, 21793638291022260, 254472014355361530, 1895306907019446570, 10105067402002161030, 41032042683365718270, 131813922318966918030, 343559532440610069870, 739284476726954974530, 1329600698465885715870, 2015945130066985440180, 2592035686422351046020, 2836744624542737049180, 2647535371173372645420, 2107882371378261645180, 1430068701696077093820, 824745474415597714980, 402833018886826791120, 165801480387133978530, 57128409896069024370, 16333387189720831230, 3825239695231996470, 718615285348419030, 104342647916486070, 11268495802049655, 724483280553435, 0],  # t^26
    [-15600262127208, -394796150001636, -4798603468326798, -37269497844403110, -207610580888331660, -882637509808577250, -2975535168611465460, -8159013867817994610, -18521180953832983140, -35245528212342766890, -56731053045796241970, -77718168886145596380, -90988750329765102360, -91249630666825114260, -78453233670052695960, -57796487393819836740, -36420671966869404240, -19575402600264053400, -8939322383883610290, -3451599218532855390, -1120138685512626780, -303190316175854250, -67671924121650420, -12213251915544810, -1717675452594660, -182249942235543, -11363686639011, 0],  # t^27
    [221783846592, 5824327674396, 73571513746122, 594805505523138, 3455124785248500, 15346947223340460, 54167004395857080, 155855254719724560, 372167019013329540, 747011170609704000, 1271962378217701170, 1849282578375842610, 2305827869136311520, 2472345089288648280, 2282301600034176000, 1813741282780927920, 1239259574663215560, 726308906601243420, 363949740909985230, 155307120546327750, 56183844193937460, 17145665285128380, 4388071929401160, 933466866171840, 162198970888500, 22190921435592, 2333412191691, 141246812091, 0],  # t^28
    [-2504646364, -68160075296, -893426976946, -7506512586594, -45388328313510, -210223602487080, -775172329642620, -2334976280678340, -5850125729121960, -12350139097656360, -22175743847687430, -34096322108118270, -45100476031624650, -51473089575608400, -50763625501452840, -43269709278742200, -31845578736138300, -20195627737587120, -11002914893145630, -5130711207331710, -2039246663063610, -688074890972040, -196433994891420, -47317510602180, -9574316519040, -1605471855624, -215109822186, -22746767575, -1338004559, 0],  # t^29
    [21605760, 608493316, 8264948658, 72056539618, 452773267506, 2182822755750, 8392475161980, 26408467732140, 69258592987740, 153382935728880, 289604434869750, 469422056613510, 656388045088230, 794272368223530, 833162834667960, 757905018424200, 597407712595560, 407236866552180, 239345702152830, 120802963736910, 52117709593950, 19129269231930, 5951308874940, 1567823612940, 350836029180, 67022406360, 10880237466, 1447221258, 158554243, 9070991, 0],  # t^30
    [-133672, -3891364, -54698302, -494138286, -3221769152, -16140373578, -64588959162, -211898674260, -580463633880, -1345408039560, -2664286649310, -4539715430250, -6689225153520, -8551952969910, -9503917868970, -9185725229400, -7715596259160, -5620720858020, -3539472816810, -1917724833570, -888665363040, -349717758390, -116011548510, -32256892980, -7523553960, -1494550512, -261487674, -41399302, -5706736, -703587, -39183, 0],  # t^31
    [528, 15870, 230572, 2155520, 14561990, 75692918, 314739180, 1074614112, 3068740350, 7428136950, 15391497420, 27497355600, 42573943230, 57323719950, 67252857900, 68789428560, 61294821750, 47473394490, 31837241700, 18381434400, 9062041170, 3771391650, 1303825380, 365913600, 80595450, 13262418, 1546020, 146832, 25770, 6490, 1493, 81, 0],  # t^32
    [-1, -31, -465, -4493, -31409, -169155, -729729, -2588625, -7692165, -19406595, -41984085, -78456105, -127306725, -180006855, -222234165, -239696685, -225655875, -184949325, -131368755, -80277015, -41723955, -18105945, -6346275, -1672515, -261495, 17199, 26649, 9485, 2057, 291, 25, 0],  # t^33
]

# A33_CS: v^0..v^31 (published convention: v^{a-1} coefficient 0 kept at
# the tail, 32 elements) — identical to NUML32_TPOLY[33].
A33_CS = [-1, -31, -465, -4493, -31409, -169155, -729729, -2588625, -7692165, -19406595, -41984085, -78456105, -127306725, -180006855, -222234165, -239696685, -225655875, -184949325, -131368755, -80277015, -41723955, -18105945, -6346275, -1672515, -261495, 17199, 26649, 9485, 2057, 291, 25, 0]   # v^0..v^31 (v^31 coeff 0)

def A33(v):
    return (25*v**30 + 291*v**29 + 2057*v**28 + 9485*v**27 + 26649*v**26
            + 17199*v**25 - 261495*v**24 - 1672515*v**23 - 6346275*v**22
            - 18105945*v**21 - 41723955*v**20 - 80277015*v**19 - 131368755*v**18
            - 184949325*v**17 - 225655875*v**16 - 239696685*v**15 - 222234165*v**14
            - 180006855*v**13 - 127306725*v**12 - 78456105*v**11 - 41984085*v**10
            - 19406595*v**9 - 7692165*v**8 - 2588625*v**7 - 729729*v**6 - 169155*v**5
            - 31409*v**4 - 4493*v**3 - 465*v**2 - 31*v**1 - 1)

def pval(cs, x):
    r = 0
    for c in reversed(cs):
        r = r * x + c
    return r

def NumL32(t, v):
    r = 0
    for k in range(33, -1, -1):
        r = r * t + pval(NUML32_TPOLY[k], v)
    return r

def Dstar(t, v):
    p = t
    for i in range(31):
        p *= (t * v - i)
    return p

def dNum(t, v, k):
    """D^k NumL32 at t via binomial sum (k <= 33)."""
    s = 0
    for j in range(k + 1):
        if (k - j) % 2 == 0:
            s += comb(k, j) * NumL32(t + j, v)
        else:
            s -= comb(k, j) * NumL32(t + j, v)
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

# D_K_CS[k] = d_k(v) = D^k NumL32(4, v) as v-polynomial, k = 0..33.
def _build_dk():
    cs = list(NUML32_TPOLY)
    res = []
    for k in range(34):
        val = [0]
        for j, c in enumerate(cs):
            if any(x != 0 for x in c):
                val = vadd(val, vscale(c, 4**j))
        res.append(val)
        cs = tpoly_delta(cs)
    return res
D_K_CS = _build_dk()

E_TABLE = {2: 73, 3: 195}
M_TABLE = {2: 26, 3: 30}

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

# below(t, v) via the Pascal form: V >= 1 <=> C*Num + 42 D* >= 0
def below_fast(t, v):
    N = t * (v + 1)
    return C(N - 32, t - 1) * NumL32(t, v) + 42 * Dstar(t, v) >= 0

# H32(t, v) = (tv-31)t^31 - (t+1)(t+2)^31 as t-poly at fixed v (ascending)
def H32_cs(v):
    h = [0]*33
    b31 = [comb(31, j) * 2**(31 - j) for j in range(32)]   # (t+2)^31
    for j in range(32):
        h[j + 1] += b31[j]
        h[j] += b31[j]
    cs = [0]*33
    cs[32] += v
    cs[31] += -31
    for j in range(33):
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

@gate("G2_lemma_P_L32")
def g2():
    # hardcoded table == independent constructor (build_NumL_a(32), K8303 G6)
    built = build_NumL_a(32)
    assert len(built) == len(NUML32_TPOLY), (len(built), len(NUML32_TPOLY))
    for k in range(len(NUML32_TPOLY)):
        assert built[k] == NUML32_TPOLY[k], (k, built[k], NUML32_TPOLY[k])
        CHECKS[0] += 1
    # Pascal identity on grid
    for t in range(32, 45):
        for w in range(4, 16):
            v = w - 2
            N = t * (w - 1)
            V = V_raw(t, w)
            Ds = Dstar(t, v)
            assert Ds > 0, (t, w)
            n = N - 32
            assert n - t + 1 == t * v - 31, (t, w)
            lhs = V * Ds
            rhs = C(n, t - 1) * NumL32(t, v) + 43 * Ds
            assert lhs == rhs, (t, w)
            CHECKS[0] += 2
    # t^33 lead: A33(v) and its structural form
    for v in range(1, 15):
        assert pval(NUML32_TPOLY[33], v) == A33(v), v
        assert A33(v) == 2*v**3*(v+1)**28 - (v+1)**31 - v**31, v
        CHECKS[0] += 2
    # D^33 constant
    for v in range(1, 15):
        assert dNum(4, v, 33) == 8683317618811886495518194401280000000 * A33(v), v
        assert dNum(9, v, 33) == dNum(4, v, 33), v
        CHECKS[0] += 2
    # t^0 coefficient zero
    for v in range(2, 5):
        assert NumL32(0, v) == 0, v
        CHECKS[0] += 1

@gate("G3_lemma_U32up_never_exit")
def g3():
    # d_k identities: symbolic v-polys match binomial-sum evaluation
    for k in range(0, 34):
        for v in range(2, 41):
            assert pval(D_K_CS[k], v) == dNum(4, v, k), (k, v)
            CHECKS[0] += 1
    # universal positivity for v >= 4 (sound dominance bound + grid); the
    # a=32 STABILITY YEAR (every front KEEPS its a=31 level; K8329
    # handoff): d_0 equality KEEPS {4,5,6} (EIGHTH, SEVENTH, FOURTH
    # instances; d_0 positivity from v = 7); the v=4 t-deepened front
    # KEEPS {0,1,2} (d_1(4) = d_2(4) = 0, Num(4,4) = Num(5,4) =
    # Num(6,4) = 0, SEVENTH deepened instance, SECOND three-point seed
    # year — d_1 positivity stays from v = 6, d_2 positivity from v = 5)
    # AND the v=5 front KEEPS {0,1} (d_1(5) = 0, Num(4,5) = Num(5,5) =
    # 0, SECOND v=5 two-point seed year); v=6 KEEPS its seed {0} (d_0(6)
    # = 0, FOURTH instance, seed(6) = 29); v=7 has NO seed yet (seed(7)
    # = 33 — d_0(4,7) > 0 already at a=32)
    assert pval(D_K_CS[0], 4) == 0, "d0(4) must be 0 (v=4 equality seed)"
    assert pval(D_K_CS[0], 5) == 0, "d0(5) must be 0 (v=5 equality seed)"
    assert pval(D_K_CS[0], 6) == 0, "d0(6) must be 0 (v=6 seed {0}, third instance: seed(6)=29)"
    assert pval(D_K_CS[1], 4) == 0, "d1(4) must be 0 (v=4 front {0,1,2}, first t-deepening)"
    assert pval(D_K_CS[1], 5) == 0, "d1(5) must be 0 (v=5 front {0,1}, first instance)"
    assert pval(D_K_CS[2], 4) == 0, "d2(4) must be 0 (v=4 front {0,1,2}, second t-deepening)"
    CHECKS[0] += 6
    nb = positive_forall_ge(D_K_CS[0], 7)
    BOUNDS["up_d0_nb"] = nb
    assert nb <= 4000, (0, nb)
    CHECKS[0] += 1
    for k in range(1, 34):
        nb = positive_forall_ge(D_K_CS[k], 6 if k == 1 else (5 if k == 2 else 4))
        BOUNDS[f"up_d{k}_nb"] = nb
        assert nb <= 4000, (k, nb)
        CHECKS[0] += 1
    # D^33 > 0 for v >= 4
    nbA = positive_forall_ge(A33_CS, 4)
    BOUNDS["up_A33_nb"] = nbA
    # direct grid corroboration far beyond nb
    for v in range(4, 2001):
        assert A33(v) > 0, v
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
    for k in range(1, 34):
        for v in range(6 if k == 1 else (5 if k == 2 else 4), 2001):
            assert pval(D_K_CS[k], v) > 0, (k, v)
            CHECKS[0] += 1
    # step identity D^k(t+1) = D^k(t) + D^{k+1}(t)
    for k in range(0, 33):
        for v in range(4, 25):
            for t in range(4, 30):
                assert dNum(t + 1, v, k) == dNum(t, v, k) + dNum(t, v, k + 1), (k, v, t)
                CHECKS[0] += 1
    # ascending corroboration: Num non-negative and increasing on [4, 300]
    # (v=4 keeps the DEEPENED three-point equality Num(4,4) = Num(5,4) =
    # Num(6,4) = 0 — seventh deepened instance: flat at t=5,6, strictly
    # increasing from t=7; v=5 keeps the two-point seed Num(4,5) =
    # Num(5,5) = 0, strictly increasing from t=6; v=6 keeps its seed
    # Num(4,6) = 0, strictly increasing from t=5)
    for v in range(4, 41):
        prev = NumL32(4, v)
        if v in (4, 5, 6):
            assert prev == 0, v
        else:
            assert prev > 0, v
        if v == 4:
            assert NumL32(5, v) == 0, v
            assert NumL32(6, v) == 0, v
            prev = NumL32(6, v)
            lo = 7
        elif v == 5:
            assert NumL32(5, v) == 0, v
            prev = NumL32(5, v)
            lo = 6
        else:
            lo = 5
        for t in range(lo, 301):
            cur = NumL32(t, v)
            assert cur > prev, (v, t)
            prev = cur
        CHECKS[0] += 1
    # V-level: V >= 43 on a grid
    for v in range(4, 26):
        w = v + 2
        for t in range(4, 81):
            assert V_raw(t, w) >= 43, (v, t)
            CHECKS[0] += 1
    # engine end-to-end
    for v in range(4, 21):
        w = v + 2
        for t in (4, 10, 50, 100):
            rows = profile_of(DEFS, t, w)
            assert B_of(rows, t) is not None and B_of(rows, t) < phi5(t, w), (v, t)
            CHECKS[0] += 1

@gate("G4_lemma_U32down_finite_classes")
def g4():
    for v in range(2, 4):
        e = E_TABLE[v]
        m = M_TABLE[v]
        BOUNDS[f"v{v}_m"] = m
        # (1) m(v) structure (zero fronts at a=32: v=2 KEEPS the 7-level
        # front {0,1,2,3,4,5,6} (SECOND 7-level instance; the every-3
        # advance rule fires next at a=34); v=3 KEEPS the 4-level front
        # {0,1,2,3} (FOURTH 4-level instance; the every-4 advance rule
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
        for k in range(m + 1, 34):
            assert dNum(4, v, k) < 0, (v, k)
            CHECKS[0] += 1
        assert A33(v) < 0, v
        CHECKS[0] += 1
        # (2) D^k < 0 on [4, 400] for k > m (descending induction corroboration)
        for k in range(m + 1, 34):
            for t in range(4, 401):
                assert dNum(t, v, k) < 0, (v, k, t)
                CHECKS[0] += 1
        # (3) tail dominations
        cs_t = [pval(NUML32_TPOLY[k], v) for k in range(34)]
        nb_num = nb_per_term(cs_t, False)
        BOUNDS[f"v{v}_nbNum"] = nb_num
        assert nb_num <= 500000, (v, nb_num)
        cs_m = list(NUML32_TPOLY)
        for _ in range(m):
            cs_m = tpoly_delta(cs_m)
        cs_m_v = [pval(c, v) for c in cs_m]
        nb_m = nb_per_term(cs_m_v, False)
        BOUNDS[f"v{v}_nbDm"] = nb_m
        assert nb_m <= 500000, (v, nb_m)
        # (4) single crossings: Num >= 0 exactly on [4, e]; D^m + then -
        states = [1 if NumL32(t, v) >= 0 else 0 for t in range(4, nb_num + 1)]
        trans = [i for i in range(1, len(states)) if states[i] != states[i - 1]]
        assert len(trans) == 1 and states[0] == 1, (v, trans)
        assert trans[0] + 4 - 1 == e, (v, trans, e)
        assert NumL32(e, v) >= 0 and NumL32(e + 1, v) < 0, (v, e)
        CHECKS[0] += 4
        stm = [1 if tpoly_at(cs_m, t, v) >= 0 else 0 for t in range(4, nb_m + 1)]
        transm = [i for i in range(1, len(stm)) if stm[i] != stm[i - 1]]
        assert len(transm) == 1 and stm[0] == 1, (v, "Dm", transm)
        CHECKS[0] += 1
        # intermediate D^k (k < m) single crossing
        cs_k = list(NUML32_TPOLY)
        for k in range(0, m):
            stk = [1 if tpoly_at(cs_k, t, v) >= 0 else 0
                   for t in range(4, min(nb_num, 4000) + 1)]
            trk = [i for i in range(1, len(stk)) if stk[i] != stk[i - 1]]
            assert len(trk) == 1 and stk[0] == 1, (v, k, trk)
            CHECKS[0] += 1
            cs_k = tpoly_delta(cs_k)
        # (5) chain: H32 >= 0 for t >= nb_H; t0 = max(e+1, nb_H); C > 42 D* at t0
        hcs = H32_cs(v)
        nb_h = nb_per_term(hcs, True)
        BOUNDS[f"v{v}_nbH"] = nb_h
        t0 = max(e + 1, nb_h)
        n0 = t0 * (v + 1) - 32
        assert C(n0, t0 - 1) > 42 * Dstar(t0, v), (v, t0)
        BOUNDS[f"v{v}_t0"] = t0
        CHECKS[0] += 1
        # ratio step identities on a grid
        for t in range(t0, t0 + 40):
            n = t * (v + 1) - 32
            assert C(n + v + 1, t) >= C(n, t), (v, t)
            assert C(n, t) * t == C(n, t - 1) * (t * v - 31), (v, t)
            assert Dstar(t + 1, v) * t**32 <= Dstar(t, v) * (t + 1) * (t + 2)**31, (v, t)
            assert (t * v - 31) * t**31 >= (t + 1) * (t + 2)**31, (v, t)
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
        assert E_TABLE[v] == {2: 73, 3: 195}[v]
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
    # phase-boundary contrast: v=3 exits at 195; v=4 never exits
    assert below_fast(195, 3) and not below_fast(196, 3)
    CHECKS[0] += 2
    for t in (196, 1960, 19600):
        assert NumL32(t, 4) > 0, t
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
    (Same constructor as K8303 G6 / K8305-K8329 G2; independence check for a=32.)"""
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
    # A33 = A_a with a=32: structural form already asserted in G2; here the
    # v*(32) = 4 observation grid and the universal small-v closed values.
    for v in range(2, 4):
        assert A33(v) < 0, v
        CHECKS[0] += 1
    for v in range(4, 2001):
        assert A33(v) > 0, v
        CHECKS[0] += 1
    # universal closed values (general ladder lead lemma, K8303):
    # A_a(2) = -11*3^{a-4} - 2^{a-1}, A_a(3) = -10*4^{a-4} - 3^{a-1}
    assert A33(2) == -11 * 3**28 - 2**31, A33(2)
    assert A33(3) == -10 * 4**28 - 3**31, A33(3)
    CHECKS[0] += 2
    # v^{a-1} coefficient 0 and v^{a-2} coefficient a-7 (a=32: v^31 -> 0, v^30 -> 25)
    assert A33_CS[31] == 0 and A33_CS[30] == 25, A33_CS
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
