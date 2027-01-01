#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""verify_rawstep3_m6.py - Theorem RAW-STEP-3-M6 machine-verification kit.

THEOREM (RAW-STEP-3-M6, universal): s3 > 10*s2 for every M=6 board,
i.e. every v >= 2, c in [0,v], a = 7v - c + 7 (equivalently
a - 1 = M(v+1) + r, r = (a-1) mod (v+1), c = v - r), where
s_u := NumL_a(M+1+u, v) is the CAPS cross-divisor tail sequence.
Uniform sharp attained constant: margin := s3/(10*s2) >= 73445564/30731139
(equality only at (v,c) = (2,2), board a = 19). Slice fully clean.

Proof chain (all steps machine-verified here, exact integer/Fraction):
  P1  closed forms  s2 = (T2 v)!/(2v+c+2)! * Psi2,  s3 = (T3 v)!/(3v+c+3)! * Psi3
      (general-M closed form recorded in K8384 scope; Psi built parametrically)
  P2  margin identity
  P3  Psi2, Psi3 > 0 on the domain: quadrant 2D Newton certificates
      (v = c + e0 + e, e0 = 1) cover c <= v-1, strip c = v covers the diagonal
  P4  R-MONO: margin(v,c+1) < margin(v,c)  <=>  Delta > 0 with the M-independent
      comparison polynomial Delta; Delta quadrant certificate at offset e0 = 0
      (covers c <= v, i.e. every step with c+1 <= v)
  P5  V-MONO: margin(v+1,v+1) > margin(v,v)  <=>  D_exact(v) > 0; 1D Newton
      certificate of D_exact at v0 = 2 (all coefficients >= 0, b0 > 0)
  P6  FINAL: margin(v,c) > margin(v,v) >= ... > margin(2,2) > 1, equality
      only at (2,2)

Gates (fail-closed; any failure aborts without printing ALL GATES PASS):
  G1-REG    engine vs K8365 TAIL-5TERM general-u identity; engine connection to
            published anchor values of the K8381/K8382/K8383/K8384 kits;
            cross-M closed-form regression
  G2-CF     closed forms s2, s3 vs raw engine (grid + spots)
  G3-POS    Psi2/Psi3: pinned quadrant tables re-derived by inclusion-exclusion,
            strips c=v, coverage machine check, positivity grids
  G4-RMONO  margin identity, step-ratio identity, Delta pinned quadrant,
            step coverage, strict R-MONO grid
  G5-VMONO  corner ratio identity, D_exact pinned 1D certificate,
            strict V-MONO grid, corner chain
  G6-FINAL  anchor, assembly chain, strict-uniform, direct census +
            uniform integer form
  G7-CONSEQ slice cleanliness; TRUE row-0 entry d_{M+4}(0) identity vs an
            independent divided-difference route; row-0 positivity census
            (orders 0..3); G-STEP bracket census; K8384-G7 erratum numerics
            (K8384 recorded d8(0) = s3-8s2+24s1-40s0 for M=4; TAIL-BINOMIAL
            (K8365) gives d8(0) = s3-8s2+28s1-56s0; the kit polynomial is
            numerically different from the true row-0 entry - both positive
            on the census - and the corrected identity is what is verified
            here).

Stdlib only. Exact arithmetic. Deterministic: no randomness, no time or
environment dependence in any checked value; re-running reproduces every
number (only elapsed time varies).

Usage: python3 verify_rawstep3_m6.py [--json OUT.json]
"""
import json, sys, time
from fractions import Fraction
from math import comb, factorial

M = 6
MP4 = M + 4
T2 = M + 3
T3 = M + 4

PINNED = {"M": 6, "psi2_quad": {"e0": 1, "deg": 9, "b": {"0,0": 46806439680, "0,1": 7954591962240, "0,2": 179774819159040, "0,3": 1464764786150400, "0,4": 5895175532843520, "0,5": 13372219463904000, "0,6": 17987268370014720, "0,7": 14262781284178560, "0,8": 6170137488627840, "0,9": 1124682891252480, "1,0": 8521510314240, "1,1": 187748690209920, "1,2": 1512566959841280, "1,3": 6048932616599040, "1,4": 13664972868341760, "1,5": 18328683662392320, "1,6": 14502940048396800, "1,7": 6263889236357760, "1,8": 1140308447080320, "2,0": 195722474169600, "2,1": 1560367639918080, "2,2": 6202681566036480, "2,3": 13957705201063680, "2,4": 18670069326343680, "2,5": 14743075591923840, "2,6": 6357631460664960, "2,7": 1155932415671040, "3,0": 1608167710356480, "3,1": 6356426478796800, "3,2": 14250425875176960, "3,3": 19011437393518080, "3,4": 14983196634766080, "3,5": 6451367512383360, "3,6": 1171555326103680, "4,0": 6510169440714240, "4,1": 14543140173488640, "4,2": 19352795066357760, "4,3": 15223308644073600, "4,4": 6545099566615680, "4,5": 1187177531097600, "5,0": 14835851031697920, "5,1": 19694146636281600, "5,2": 15463415040353280, "5,3": 6638829034239360, "5,4": 1202799265799040, "6,0": 20035494647078400, "6,1": 15703517958791040, "6,2": 6732556829712000, "6,3": 1218420686972160, "7,0": 15943618728979200, "7,1": 6826283545253760, "7,2": 1234041899126400, "8,0": 6920009564065920, "8,1": 1249662971934720, "9,0": 1265283951845760}, "b00": 46806439680, "nz": 55}, "psi3_quad": {"e0": 1, "deg": 10, "b": {"0,0": 1533922790400, "0,1": 497711946816000, "0,2": 16531807317580800, "0,3": 184412312841254400, "0,4": 993609734257728000, "0,5": 3024343906407936000, "0,6": 5588805103696281600, "0,7": 6413860542187929600, "0,8": 4475648243456409600, "0,9": 1741778339128934400, "0,10": 290296389854822400, "1,0": 534054698150400, "1,1": 17264509418822400, "1,2": 190366744869504000, "1,3": 1019119076036812800, "1,4": 3089314571788972800, "1,5": 5692675869532915200, "1,6": 6519437703404236800, "1,7": 4542042326027673600, "1,8": 1765377667797811200, "1,9": 293927092391116800, "2,0": 17997182061465600, "2,1": 196320739329792000, "2,2": 1044625876429363200, "2,3": 3154277562258009600, "2,4": 5796533135885184000, "2,5": 6625000478547763200, "2,6": 4608427245211238400, "2,7": 1788973785936691200, "2,8": 297557319293337600, "3,0": 202274506384070400, "3,1": 1070131177078790400, "3,2": 3219235660465977600, "3,3": 5900381332124428800, "3,4": 6730553208243916800, "3,5": 4674805574261760000, "3,6": 1812567540768768000, "3,7": 301187189470003200, "4,0": 1095635605074393600, "4,1": 3284190662059238400, "4,2": 6004223456945817600, "4,3": 6836098937201049600, "4,4": 4741179168337920000, "4,5": 1836159556563763200, "4,6": 304816792102502400, "5,0": 3349143718829798400, "5,1": 6108061533953299200, "5,2": 6941639797455283200, "5,3": 4807549363767091200, "5,4": 1859750293163212800, "5,5": 308446194076876800, "6,0": 6211896924023078400, "6,1": 7047177279245913600, "6,2": 4873917122297395200, "6,3": 1883340089177702400, "6,4": 312075445557657600, "7,0": 7152712422213254400, "7,1": 4940283135454732800, "7,2": 1906929193862246400, "7,3": 315704584168243200, "8,0": 5006647899985536000, "8,1": 1930517790630912000, "8,2": 319333638126182400, "9,0": 1954106014398854400, "9,1": 322962628594636800, "10,0": 326591571445977600}, "b00": 1533922790400, "nz": 66}, "delta_quad": {"e0": 0, "deg": 20, "b": {"0,0": 15801827328000, "0,1": 82869029138513608704000, "0,2": 9606941981415629061636096000, "0,3": 11957546590063676160059031552000, "0,4": 2117453611078232791165023731712000, "0,5": 120271182039541685483325456924672000, "0,6": 3146248746942980449846297894060032000, "0,7": 45950755503316089643002310043860992000, "0,8": 420006092931766331968753574864142336000, "0,9": 2583313591501535848917056277937864704000, "0,10": 11215445434141476602900081996765577216000, "0,11": 35476985937655640525717568665854623744000, "0,12": 83437053066698975273001737654756425728000, "0,13": 147539509387049072912415208895280365568000, "0,14": 196757620617912944821409078849666285568000, "0,15": 196845216938228190922098900531594854400000, "0,16": 145463787107700268885875425667515940864000, "0,17": 77038538516414304067236207986523242496000, "0,18": 27661485193136737705665128254490542080000, "0,19": 6032122888930858273987710926085685248000, "0,20": 603212419690174233149585111509893120000, "1,0": 127325793262105460736000, "1,1": 11196843170846093298155520000, "1,2": 13101887538395966232085266432000, "1,3": 2260584227102647091546970832896000, "1,4": 126575359187904180803864295088128000, "1,5": 3281193733144487427341968200523776000, "1,6": 47620839607054129839894501036367872000, "1,7": 433263525561066707468366602818281472000, "1,8": 2655434429995110373482591546483425280000, "1,9": 11496308211112459596732219332638900224000, "1,10": 36282887154118912419596296053072728064000, "1,11": 85172106903046691352926129308731838464000, "1,12": 150369406547884925306434175391739416576000, "1,13": 200260920537698226909450851144782540800000, "1,14": 200116565100666818145272911241191882752000, "1,15": 147730856496370010556001702332783427584000, "1,16": 78169161826235961942026987984545382400000, "1,17": 28045160455264486467860883390628626432000, "1,18": 6111452943978013560748840725673672704000, "1,19": 610755847566361423618829073474650112000, "2,0": 12910447463118859804114944000, "2,1": 14298638973896769120674906112000, "2,2": 2408398155034923319198715215872000, "2,3": 133040893944446830693023649579008000, "2,4": 3418986027905255753332146652225536000, "2,5": 49320981473892664290639786926825472000, "2,6": 446729420421983378618064532044914688000, "2,7": 2728563790707219882313859971627229184000, "2,8": 11780711857615062634532930517974138880000, "2,9": 37098048081675774208364134937338650624000, "2,10": 86925490431393478184833179633625128960000, "2,11": 153226992891958562736411375905393762304000, "2,12": 203796164051558476679465312705857437696000, "2,13": 203415856625379587853175759896338866176000, "2,14": 150016149280907156101956236017256005632000, "2,15": 79308371523214391910837905127894810624000, "2,16": 28431598160576902878374418930858983424000, "2,17": 6191326176730009110596375943076380672000, "2,18": 618348529419991374408928119584980992000, "3,0": 15547818608035706944636747776000, "3,1": 2560899163628362103356342321152000, "3,2": 139667955094669970744784804225024000, "3,3": 3559628925360198110392999909392384000, "3,4": 51051217089791101000921498850918400000, "3,5": 460404027494090793312295212390629376000, "3,6": 2802702863803837823230542921393758208000, "3,7": 12068660444572683221594309255073742848000, "3,8": 37922479030062788681540922188724670464000, "3,9": 88697223345096571864178108960676974592000, "3,10": 156112297065665357835453477238268301312000, "3,11": 207363382944199494957435924828403126272000, "3,12": 206743118237753641332259470313619644416000, "3,13": 152319682210374518502641420306540003328000, "3,14": 80456175191451554914230358120438824960000, "3,15": 28820800654438804537344435675878916096000, "3,16": 6271743030613955674134824897721925632000, "3,17": 625990503928405473821378184663269376000, "4,0": 2718089198294702793985455833088000, "4,1": 146456650489058399068475009089536000, "4,2": 3703124751333245770915960882937856000, "4,3": 52811573432605502867245041260249088000, "4,4": 474287541945422543945804808528003072000, "4,5": 2877852606346021492044380419536420864000, "4,6": 12360157320288370785974898401816100864000, "4,7": 38756188631746005390902706873566920704000, "4,8": 90487322374772578927137588041700114432000, "4,9": 159025343700879024331803087194987397120000, "4,10": 210962604825715726799036187305337815040000, "4,11": 210098373356466306386676442034587090944000, "4,12": 154641470072911302682748466855527251968000, "4,13": 81612579571629699641054596446993776640000, "4,14": 29212770033623740000144080530344771584000, "4,15": 6352703904127472723191692504009277440000, "4,16": 633681806012671460218126956949929984000, "5,0": 153407045358079181121887527919616000, "5,1": 3849475101038346797317156170424320000, "5,2": 54602070357234161707210343133683712000, "5,3": 488380114185784842338103642142629888000, "5,4": 2954013780499044214506189028874403840000, "5,5": 12655205217839844598236843744135659520000, "5,6": 39599184070476378350997678189414494208000, "5,7": 92295801661778049372284997743764893696000, "5,8": 161966153886531635189141943054995017728000, "5,9": 214593853591334775123549542431269089280000, "5,10": 213481642436649092271674576996169375744000, "5,11": 156981525888343678854021645728071090176000, "5,12": 82777590639721807061530624198843170816000, "5,13": 29607508168429327567325291594058301440000, "5,14": 6434209154660237033822647637482930176000, "5,15": 641422467143854340400190251293736960000, "6,0": 3998681032647247823990905077694464000, "6,1": 56422722183985308282507447381983232000, "6,2": 502681858538979652133084018157256704000, "6,3": 3031186987067503179135235341794033664000, "6,4": 12953806350599297817893899788202156032000, "6,5": 40451471286734199280603150083074899968000, "6,6": 94122673096834503180332719321656066048000, "6,7": 164934745599267366606983112774580076544000, "6,8": 218257149843826543906794637327592202240000, "6,9": 216892943286836369467042745973302575104000, "6,10": 159339861086891166825237097151783878656000, "6,11": 83951213680311768234555030541370327040000, "6,12": 30005016723350905266723940702704893952000, "6,13": 6516259102077666227893620983627513856000, "6,14": 649212515631036646412129806212661248000, "7,0": 58273539013559215012348967851302912000, "7,1": 517192860624883942103913021944832000000, "7,2": 3109372694619919347101073512449277952000, "7,3": 13255962496461735427900001440630480896000, "7,4": 41313055161067145272424182421320814592000, "7,5": 95967946625152853336756660468861276160000, "7,6": 167931134094605854834626600128251392000000, "7,7": 221952511279768367167711468022970740736000, "7,8": 220332291360464528749156639946799587328000, "7,9": 161716485674342754497003453899496718336000, "7,10": 85133453354658405911575799691969429504000, "7,11": 30405297176346821579316355583992725504000, "7,12": 6598854032071866865630979200752549888000, "7,13": 657051976891456455784633001746366464000, "8,0": 531913183557079728741783749183913984000, "8,1": 3188571264511068581703330040203264000000, "8,2": 13561675071468147869322334388147896320000, "8,3": 42183939676507982976686716110073577472000, "8,4": 97831630519662601740035745172812054528000, "8,5": 170955332260321763784715411407043608576000, "8,6": 225679953041086040133357459323370110976000, "8,7": 223799700022836638720213981747060932608000, "8,8": 164111408384150572222905404882264309760000, "8,9": 86324313763664297909272363217116741632000, "8,10": 30808350836735447865331482017111801856000, "8,11": 6681994199286027098016442399988908032000, "8,12": 664940873703207802515396421147951104000, "9,0": 3268782972141025077220445991886344192000, "9,1": 13870945193583779512733752141779431424000, "9,2": 43064128061393495854821511808736718848000, "9,3": 99713731624143348484783560589133746176000, "9,4": 174007350933959381108340860645182451712000, "9,5": 229439488033473004228341629874716725248000, "9,6": 227295180794588413365868262269845749760000, "9,7": 166524636816949507187118589750684704768000, "9,8": 87523798505932598056781539499411484672000, "9,9": 31214178861769637744207806198582530048000, "9,10": 6765679830219319251899114572673040384000, "9,11": 672879226441012802052010998905438208000, "10,0": 14183773737440185862804432353949835264000, "10,1": 43953622914000561349838720681469468672000, "10,2": 101614255568195895121090680050958213120000, "10,3": 177087199186560498041585316966646947840000, "10,4": 233231127213430452542381397090777858048000, "10,5": 230818743572786312640593139946642415616000, "10,6": 168956177568059587717427224661365137408000, "10,7": 88731910731113092571156252211559219200000, "10,8": 31622782271938993577096500315863859200000, "10,9": 6849911125920112364600954216744067072000, "10,10": 680867053295628986993499754263183360000, "11,0": 44852426310472840652322638922110963712000, "11,1": 103533206956082832961795710751577174016000, "11,2": 180194884574795623745841906425128071168000, "11,3": 237054879845773763526218576287647461376000, "11,4": 234370396830860196186084489942452084736000, "11,5": 171406036343565381850745048250780745728000, "11,6": 89948653188752943566853166735398604800000, "11,7": 32034161965054012351327683261368709120000, "11,8": 6934688264475891307350979706159382528000, "11,9": 688904370477499872301293967843221504000, "12,0": 105470589531518898867093487615615107072000, "12,1": 183330413363757472554557687857986502656000, "12,2": 240910753733519052438965474074507051008000, "12,3": 237950147798623290706738581974936076288000, "12,4": 173874218065594023225580105304931434496000, "12,5": 91174028272878289900374207819634360320000, "12,6": 32448318729169050947508464377653166080000, "12,7": 7020011403308749186668352987574452224000, "12,8": 696991192405292423733247793160880128000, "13,0": 186493790722706084886191908781095563264000, "13,1": 244798755422101123978547376272255619072000, "13,2": 241558002623663317609490038186200932352000, "13,3": 176360726967431711373349546846716223488000, "13,4": 92408038062540405150863808544505499648000, "13,5": 32865253254403145837113132921665024000000, "13,6": 7105880681285673673370859878087884800000, "13,7": 705127531879992607647218009374113792000, "14,0": 248718890379883905734153291388546048000000, "14,1": 245193966515402344396803121742993670144000, "14,2": 178865566679128486516765502535448289280000, "14,3": 93650684358564739407552006378397483008000, "14,4": 33284966143719111589202043100446130176000, "14,5": 7192296220653095510229145110123503616000, "14,6": 713313400245250217831652600465555456000, "15,0": 248858043873121065767715013648809811968000, "15,1": 181388740304243560490137697080199528448000, "15,2": 94901968716743165953510107341356363776000, "15,3": 33707457922722089115345671314363944960000, "15,4": 7279258128805317824401152125308207104000, "15,5": 721548807534677326891197000294604800000, "16,0": 183930250488379269511508862539471290368000, "16,1": 96161892477709373477086751633980293120000, "16,2": 34132729048538878158354544552367357952000, "16,3": 7366766499896506671162727595997462528000, "16,4": 729833762606811582995004981572665344000, "17,0": 97430456793734836275087816334539300864000, "17,1": 34560779917839026352680965141004673024000, "17,2": 7454821416305904716251084558773387264000, "17,3": 738168273268456726292396622941454336000, "18,0": 34991610874057814294885949090410397696000, "18,1": 7543422949965839046780290756626563072000, "18,2": 746552346387108668030075846160678912000, "19,0": 7632571163561938418834328441033719808000, "19,1": 754985987993166773887597243174797312000, "20,0": 763469203372617117749414067525058560000}, "b00": 15801827328000, "nz": 231}, "psi2_strip": {"deg": 9, "v0": 2, "b": [7434477146880, 179755272990720, 1596734711470080, 7206172999845120, 18974622937374720, 31018054788000000, 32009882424710400, 20339165437839360, 7279194824052480, 1124682891252480]}, "psi3_strip": {"deg": 10, "v0": 2, "b": [462901877222400, 16296753020486400, 194989006068595200, 1152509670714124800, 3952975914975225600, 8509268909948889600, 11897081417042841600, 10823111849268633600, 6193826778282393600, 2028444026447462400, 290296389854822400]}, "anchor": {"num": 73445564, "den": 30731139, "v": 2, "c": 2, "a": 19}, "uniform_ratio": {"num": 734455640, "den": 30731139}, "d_exact": {"deg": 32, "v0": 2, "b": [8620998872266262537021915860249301483520000000, 182177912930236643017225803209402902783721472000000, 337790207841052943133601397952834150705674059776000000, 144592370239393477921109179252557589092823988699136000000, 22948213502116548446118074432581533362982992670621696000000, 1762805286555330475942643347656229979520587492315627520000000, 77232909880506964968451617873369672720918950001231003648000000, 2150048798603040618901615130132848982773305145752455479296000000, 40982071669987027676161732727662465604654479214799298756608000000, 564394689706758653700476255506229063792045422539206341165056000000, 5844175503322197143257776090344242248295041101305437762355200000000, 46897430137151214958718046803443687127774521220827944958033920000000, 298537905656688468956093248516072141947834587966596089886801920000000, 1535295150458126489637109744541671633023855790783644972929777664000000, 6470578503182574205654356766925421504015789021676942437220299571200000, 22601041297211962223111938670009210956796156444887146945440120832000000, 65998060728344508496378276994901032637026101985048139857451496243200000, 162186874865586628531674784905793010475616791042231006561662769561600000, 337011283856536416774323915113533403460357930910611127575878041600000000, 593950842949635393919058720708429319616815053793925674268135469875200000, 889145562777726746185196580184335485675907950973604568760097701888000000, 1130461705438695121296972001021021860780948604005694248533355606835200000, 1218457608778875611948697480564439637867065791344374629202702997913600000, 1109249198194802715717950038147107965034980911734038329440157984358400000, 847887905090025157380974931235232471444838977715917653184297828352000000, 539458670511583838704440369394890698862588860079028843158668574720000000, 282170207678559156027853483813579702891070494765133064520480063488000000, 119226295054664817235925429458000046539747835114848992334964588544000000, 39675261908384927713463139223034674099715614593149754834111430656000000, 10007762495041193867610573263467245266781211114079154471205601280000000, 1798109203178189036527432227003447177622036026633932089180815360000000, 204996139526862324172799071988677631592542230349694737716346880000000, 11144408544439912318628304003331478034856462966045073190420480000000]}}

# ---------------------------------------------------------------- engine
def prodr(xs):
    r = 1
    for x in xs: r *= x
    return r

def NumL_a(a, t, v):
    """CAPS cross-divisor counting engine (K8331 lineage, 6-term form)."""
    N = t*(v+1); tv = t*v
    t1 = prodr(N-j for j in range(4,a)) * prodr(tv-i for i in range(0,4))
    t2 = (t-1)*t*prodr(N-j for j in range(4,a)) * prodr(tv-i for i in range(0,3))
    t3 = tv*prodr(N-j for j in range(1,a))
    t4 = (t-a)*t*prodr(N-j for j in range(1,a))
    t5 = prodr(tv-i for i in range(0,a))
    t6 = (t-1)*t*prodr(tv-i for i in range(0,a-1))
    return 4*t1+2*t2-2*t3-t4-2*t5-t6

def tail5(a, v, u):
    """K8365 Lemma TAIL-5TERM general-u identity (M fixed to this slice)."""
    r = (a-1) % (v+1)
    t = M+1+u
    N = t*(v+1); tv = t*v
    P = prodr(N-j for j in range(4, a))
    R3 = prodr(N-j for j in range(1, 4))
    Q3 = prodr(tv-i for i in range(0, 4))
    Q2 = prodr(tv-i for i in range(0, 3))
    w = (M-2)*v + r - u
    t5 = prodr(tv-i for i in range(0, a))
    t6 = (t-1)*t*prodr(tv-i for i in range(0, a-1))
    return P*(4*Q3 + 2*(t-1)*t*Q2 + t*R3*w) - 2*t5 - t6

def a_of(v, c):
    return (M+1)*v - c + (M+1)

# ------------------------------------------------------- polynomial tools
def padd(*ps):
    r = {}
    for p in ps:
        for k, x in p.items(): r[k] = r.get(k, 0) + x
    return {k: x for k, x in r.items() if x != 0}
def pmul(p, q):
    r = {}
    for (i, j), a in p.items():
        for (k, l), b in q.items():
            r[(i+k, j+l)] = r.get((i+k, j+l), 0) + a*b
    return {k: x for k, x in r.items() if x != 0}
def pcon(cc, p): return {(i,j): cc*a for (i,j),a in p.items()}
def K(n): return {(0,0): n}
V = {(1,0): 1}; C = {(0,1): 1}
def pev2(p, v, c): return sum(a*(v**i)*(c**j) for (i,j),a in p.items())
def subst(p, vexpr, cexpr):
    r = {}
    for (i, j), a in p.items():
        t = {(0,0): a}
        for _ in range(i): t = pmul(t, vexpr)
        for _ in range(j): t = pmul(t, cexpr)
        for k, x in t.items(): r[k] = r.get(k, 0) + x
    return {k: x for k, x in r.items() if x != 0}
def to1d(p):
    r = {}
    for (i,j), a in p.items():
        if j != 0: raise AssertionError("stray c-degree %d,%d" % (i,j))
        r[(i,)] = r.get((i,), 0) + a
    return {k: x for k, x in r.items() if x != 0}
def mul1(*ps):
    r = {(0,): 1}
    for p in ps:
        t = {}
        for (i,), a in r.items():
            for (k,), b in p.items():
                t[(i+k,)] = t.get((i+k,), 0) + a*b
        r = {k: x for k, x in t.items() if x != 0}
    return r
def lin1(c, k): return {(0,): c, (1,): k}
def ev1(p, v): return sum(a*(v**i) for (i,),a in p.items())
def newton2d(p, N):
    vals = [[pev2(p, i, j) for j in range(N)] for i in range(N)]
    tab = {}
    for i in range(N):
        for j in range(N):
            s = 0
            for m in range(i+1):
                ci = (-1)**(i-m)*comb(i, m)
                for n in range(j+1):
                    s += ci*(-1)**(j-n)*comb(j, n)*vals[m][n]
            tab[(i,j)] = s
    return tab
def recon2d(tab, x, y):
    return sum(b*comb(x, i)*comb(y, j) for (i,j), b in tab.items())
def newton1d(p, v0):
    d = max(i for (i,) in p)
    vals = [ev1(p, v0+m) for m in range(d+1)]
    b = []
    for i in range(d+1):
        s = 0
        for m in range(i+1):
            s += (-1)**(i-m)*comb(i, m)*vals[m]
        b.append(s)
    return b, d
def recon1d(b, v0, v):
    return sum(bi*comb(v-v0, i) for i, bi in enumerate(b))

# --------------------------------------------- general-M closed form (K8384 scope)
def build_psi(M_, u):
    t = M_+1+u
    T = pcon(t, V)
    A = {(0,0): 1}
    for k in range(1, t-3):
        A = pmul(A, padd(T, K(k)))
    Q4 = pmul(pmul(pmul(T, padd(T, K(-1))), padd(T, K(-2))), padd(T, K(-3)))
    Q3 = pmul(pmul(T, padd(T, K(-1))), padd(T, K(-2)))
    R3 = pmul(pmul(padd(T, K(t-1)), padd(T, K(t-2))), padd(T, K(t-3)))
    w = padd(pcon(M_-1, V), pcon(-1, C), K(-u))
    Br = padd(pcon(4, Q4), pcon(2*(t-1)*t, Q3), pcon(t, pmul(w, R3)))
    L = padd(pcon(2*u, V), pcon(2, C), K(2*(-M_) + (t-1)*t))
    UVC = padd(pcon(u, V), C)
    B = {(0,0): 1}
    for k in range(-M_+1, u+1):
        B = pmul(B, padd(UVC, K(k)))
    AB = pmul(A, Br)
    return AB, padd(pcon(1, AB), pcon(-1, pmul(L, B)))

PSI2 = build_psi(M, 2)[1]
PSI3 = build_psi(M, 3)[1]

def s_cf(u, v, c):
    PSI = PSI2 if u == 2 else PSI3
    t = M+1+u
    return Fraction(factorial(t*v), factorial(u*v+c+u)) * pev2(PSI, v, c)

def margin(v, c):
    a = a_of(v, c)
    return Fraction(NumL_a(a, T3, v), MP4*NumL_a(a, T2, v))

# ------------------------------------------------------------------ kit
COUNTS = {}
TOTAL = [0]
def check(cond, msg=""):
    TOTAL[0] += 1
    if not cond:
        raise AssertionError("CHECK FAILED: " + msg)

def gate(name):
    def deco(fn):
        def run():
            t0 = time.time()
            n0 = TOTAL[0]
            fn()
            COUNTS[name] = TOTAL[0] - n0
            sys.stderr.write("%s: %d checks (%.1fs)\n" % (name, COUNTS[name], time.time()-t0))
        run.__name__ = name
        GATES.append(run)
        return run
    return deco
GATES = []

# published engine-connection anchors (boards and exact values verified
# against the published kits K8381/K8382/K8383/K8384 value lists)
PUB_ANCHORS = [
    # (M_pub, v, c, a, numerator, denominator)  margin = s3/((M_pub+4) s2)
    (1, 2, 0, 6, 3645, 5488),
    (2, 2, 0, 9, 19679, 13248),
    (2, 2, 1, 8, 16478, 16525),
    (2, 2, 2, 7, 10234, 15705),
    (3, 2, 2, 10, 149591, 140085),
    (4, 2, 2, 13, 610559, 417505),
]

@gate("G1-REG")
def g1():
    # (a) engine vs TAIL-5TERM general-u identity on this slice
    for v in range(2, 26):
        for c in range(0, v+1):
            a = a_of(v, c)
            for u in range(0, 4):
                check(NumL_a(a, M+1+u, v) == tail5(a, v, u),
                      "TAIL-5TERM a=%d v=%d u=%d" % (a, v, u))
    # (b) engine connection to published anchor values
    for (Mp, v, c, a, num, den) in PUB_ANCHORS:
        s2 = NumL_a(a, Mp+3, v); s3 = NumL_a(a, Mp+4, v)
        check((a-1) % (v+1) == v-c, "anchor board consistency M=%d" % Mp)
        check(Fraction(s3, (Mp+4)*s2) == Fraction(num, den),
              "published anchor M=%d (v,c)=(%d,%d)" % (Mp, v, c))
    # (c) cross-M closed-form regression (valid u >= max(0, 3-Mp), a >= 6)
    for Mp in (1, 2, 3, 4):
        umin = max(0, 3-Mp)
        for v in range(2, 13):
            for c in range(0, v+1):
                a = (Mp+1)*v - c + (Mp+1)
                if a < 6: continue
                for u in range(umin, 4):
                    t = Mp+1+u
                    PSI = build_psi(Mp, u)[1]
                    cf = Fraction(factorial(t*v), factorial(u*v+c+u)) * pev2(PSI, v, c)
                    check(cf == NumL_a(a, t, v),
                          "cross-M regression M=%d u=%d v=%d c=%d" % (Mp, u, v, c))

@gate("G2-CF")
def g2():
    for v in range(2, 41):
        for c in range(0, v+1):
            a = a_of(v, c)
            check(s_cf(2, v, c) == NumL_a(a, T2, v), "s2 cf v=%d c=%d" % (v, c))
            check(s_cf(3, v, c) == NumL_a(a, T3, v), "s3 cf v=%d c=%d" % (v, c))
    for v in (60, 80, 100):
        for c in (0, v//2, v-1, v):
            a = a_of(v, c)
            check(s_cf(2, v, c) == NumL_a(a, T2, v), "s2 cf spot v=%d c=%d" % (v, c))
            check(s_cf(3, v, c) == NumL_a(a, T3, v), "s3 cf spot v=%d c=%d" % (v, c))

def quad_tab(P, e0):
    return newton2d(subst(P, padd(C, K(e0), V), C), max(i+j for (i,j) in P) + 1)

def pin_match(tab, pin):
    for key, val in pin.items():
        i, j = key.split(",")
        check(tab.get((int(i), int(j))) == val, "pin mismatch %s" % key)
    for (i, j), val in tab.items():
        if val != 0:
            check("%d,%d" % (i, j) in pin, "unpinned nonzero entry %d,%d" % (i, j))

@gate("G3-POS")
def g3():
    for name, P in (("psi2", PSI2), ("psi3", PSI3)):
        pin = PINNED[name + "_quad"]
        e0 = pin["e0"]
        check(e0 == 1, "quadrant offset expected 1 (M3/M4 stagnation), got %d" % e0)
        tab = quad_tab(P, e0)
        pin_match(tab, pin["b"])
        check(tab[(0,0)] == pin["b00"] and pin["b00"] > 0, "b00")
        check(all(x >= 0 for x in tab.values()), "all b >= 0")
        # strips c = v
        spin = PINNED[name + "_strip"]
        Pk = to1d(subst(P, V, V))
        b, d = newton1d(Pk, spin["v0"])
        check(b == spin["b"], "strip pins %s" % name)
        check(all(x >= 0 for x in b) and b[0] > 0, "strip nonneg %s" % name)
        check(d == spin["deg"], "strip degree")
        # coverage + per-point certificate equality + positivity
        for v in range(2, 41):
            for c in range(0, v+1):
                val = pev2(P, v, c)
                check(val > 0, "%s positivity v=%d c=%d" % (name, v, c))
                if c <= v - e0:
                    check(recon2d(tab, v-c-e0, c) == val,
                          "%s quadrant recon v=%d c=%d" % (name, v, c))
                elif c == v:
                    check(recon1d(b, spin["v0"], v) == val,
                          "%s strip recon v=%d" % (name, v))
                else:
                    raise AssertionError("uncovered point v=%d c=%d" % (v, c))
    # spots
    for v in (60, 80, 100):
        for c in (0, v//2, v-1, v):
            check(pev2(PSI2, v, c) > 0 and pev2(PSI3, v, c) > 0,
                  "psi spot v=%d c=%d" % (v, c))

@gate("G4-RMONO")
def g4():
    # Delta (M-independent comparison polynomial)
    Cp = padd(C, K(1))
    DELTA = padd(
        pmul(pmul(padd(pcon(3, V), C, K(4)), PSI3), subst(PSI2, V, Cp)),
        pcon(-1, pmul(pmul(padd(pcon(2, V), C, K(3)), subst(PSI3, V, Cp)), PSI2)),
    )
    pin = PINNED["delta_quad"]
    e0 = pin["e0"]
    check(e0 == 0, "delta offset expected 0")
    tab = quad_tab(DELTA, e0)
    pin_match(tab, pin["b"])
    check(tab[(0,0)] == pin["b00"] and pin["b00"] > 0, "delta b00")
    check(all(x >= 0 for x in tab.values()), "delta all b >= 0")
    # margin identity
    for v in range(2, 31):
        for c in range(0, v+1):
            mcf = (Fraction(factorial(T3*v), 1) * Fraction(factorial(2*v+c+2), 1)
                   * pev2(PSI3, v, c))
            mcf = Fraction(mcf, MP4 * factorial(T2*v) * factorial(3*v+c+3) * pev2(PSI2, v, c))
            check(margin(v, c) == mcf, "margin identity v=%d c=%d" % (v, c))
    # step identity + equivalence + coverage + strictness
    for v in range(2, 31):
        for c in range(0, v):
            a = a_of(v, c)
            lhs = Fraction(NumL_a(a, T3, v), MP4*NumL_a(a, T2, v))
            a2 = a_of(v, c+1)
            rhs = Fraction(NumL_a(a2, T3, v), MP4*NumL_a(a2, T2, v))
            dval = pev2(DELTA, v, c)
            check(dval > 0, "delta step v=%d c=%d" % (v, c))
            check((rhs < lhs) == (dval > 0), "step equivalence v=%d c=%d" % (v, c))
            check(recon2d(tab, v-c, c) == dval, "delta recon v=%d c=%d" % (v, c))
            check(rhs < lhs, "R-MONO strict v=%d c=%d" % (v, c))
    for v in range(31, 46):
        for c in range(0, v):
            check(margin(v, c+1) < margin(v, c), "R-MONO grid v=%d c=%d" % (v, c))

@gate("G5-VMONO")
def g5():
    # corner identity grid
    for v in range(2, 26):
        rat = Fraction(margin(v+1, v+1), margin(v, v))
        Vp = padd(V, K(1))
        P21 = to1d(subst(PSI2, Vp, Vp)); P31 = to1d(subst(PSI3, Vp, Vp))
        P20 = to1d(subst(PSI2, V, V));   P30 = to1d(subst(PSI3, V, V))
        NUM_X = mul1(*[lin1(k, T3) for k in range(1, T3+1)],
                     lin1(3,3), lin1(4,3), lin1(5,3), P31, P20)
        DEN_X = mul1(*[lin1(k, T2) for k in range(1, T2+1)],
                     lin1(4,4), lin1(5,4), lin1(6,4), lin1(7,4), P30, P21)
        check(rat == Fraction(ev1(NUM_X, v), ev1(DEN_X, v)),
              "corner identity v=%d" % v)
    # D_exact pinned certificate
    Vp = padd(V, K(1))
    P21 = to1d(subst(PSI2, Vp, Vp)); P31 = to1d(subst(PSI3, Vp, Vp))
    P20 = to1d(subst(PSI2, V, V));   P30 = to1d(subst(PSI3, V, V))
    NUM_X = mul1(*[lin1(k, T3) for k in range(1, T3+1)],
                 lin1(3,3), lin1(4,3), lin1(5,3), P31, P20)
    DEN_X = mul1(*[lin1(k, T2) for k in range(1, T2+1)],
                 lin1(4,4), lin1(5,4), lin1(6,4), lin1(7,4), P30, P21)
    DEX = {}
    for (i,), x in NUM_X.items(): DEX[(i,)] = DEX.get((i,), 0) + x
    for (i,), x in DEN_X.items(): DEX[(i,)] = DEX.get((i,), 0) - x
    DEX = {k: x for k, x in DEX.items() if x != 0}
    pin = PINNED["d_exact"]
    bE, dE = newton1d(DEX, pin["v0"])
    check(bE == pin["b"], "D_exact pins")
    check(all(x >= 0 for x in bE) and bE[0] > 0, "D_exact nonneg")
    check(dE == pin["deg"], "D_exact degree")
    for v in range(2, 41):
        dv = ev1(DEX, v)
        check(dv > 0, "D_exact v=%d" % v)
        check(recon1d(bE, pin["v0"], v) == dv, "D_exact recon v=%d" % v)
    # strict V-MONO grid
    for v in range(2, 46):
        check(margin(v+1, v+1) > margin(v, v), "V-MONO v=%d" % v)
    # corner chain
    anc = margin(2, 2)
    for v in range(2, 81):
        check(margin(v, v) >= anc, "chain v=%d" % v)

@gate("G6-FINAL")
def g6():
    anc = PINNED["anchor"]
    a0 = Fraction(anc["num"], anc["den"])
    check(margin(2, 2) == a0, "anchor value")
    check(a_of(2, 2) == anc["a"], "anchor board")
    check(a0 > 1, "anchor > 1")
    # assembly + strict-uniform
    for v in range(2, 81):
        for c in range(0, v+1):
            m = margin(v, c)
            if (v, c) == (2, 2):
                check(m == a0, "assembly equality anchor")
            else:
                check(m > a0, "assembly strict v=%d c=%d" % (v, c))
    # direct census + uniform integer form + worst point
    den, num = anc["den"], anc["num"]
    worst = None
    for v in range(2, 61):
        for c in range(0, v+1):
            a = a_of(v, c)
            s2 = NumL_a(a, T2, v); s3 = NumL_a(a, T3, v)
            check(s3 > MP4*s2, "census v=%d c=%d" % (v, c))
            check(den*s3 >= num*MP4*s2, "uniform int v=%d c=%d" % (v, c))
            m = Fraction(s3, MP4*s2)
            if worst is None or m < worst[0]: worst = (m, v, c)
    for v in (100, 150, 200):
        for c in (0, v//2, v-1, v):
            a = a_of(v, c)
            s2 = NumL_a(a, T2, v); s3 = NumL_a(a, T3, v)
            check(s3 > MP4*s2, "census spot v=%d c=%d" % (v, c))
            check(den*s3 >= num*MP4*s2, "uniform int spot v=%d c=%d" % (v, c))
    check(worst[0] == a0 and worst[1] == 2 and worst[2] == 2, "census worst = anchor")
    # slice cleanliness: min board is the anchor board
    check(min(a_of(2, c) for c in range(0, 3)) == anc["a"], "min a")

@gate("G7-CONSEQ")
def g7():
    # true row-0 identity d_{M+4}(0) = s3-(M+4)s2+C(M+4,2)s1-C(M+4,3)s0
    # (K8365 TAIL-BINOMIAL D(M+1,3)) vs independent divided differences of
    # g(t) = NumL/t^{(M+1)} over the nodes M+1..M+4.
    def d_true(v, c, M_):
        a = (M_+1)*v - c + (M_+1)
        s = [NumL_a(a, M_+1+u, v) for u in range(4)]
        return s[3]-(M_+4)*s[2]+comb(M_+4,2)*s[1]-comb(M_+4,3)*s[0]
    def d_dd(v, c, M_):
        a = (M_+1)*v - c + (M_+1)
        nodes = list(range(M_+1, M_+5))
        gs = []
        for tt in nodes:
            fall = prodr(tt-i for i in range(0, M_+1))
            gs.append(Fraction(NumL_a(a, tt, v), fall))
        dd = gs
        for k in range(1, 4):
            dd = [(dd[j+1]-dd[j])/(nodes[j+k]-nodes[j]) for j in range(len(dd)-1)]
        return factorial(M_+4)*dd[0]
    for v in range(2, 21):
        for c in range(0, v+1):
            check(d_true(v, c, M) == d_dd(v, c, M),
                  "row0 identity v=%d c=%d" % (v, c))
    # row-0 positivity, orders 0..3, full slice census (corroboration of the
    # unconditional system: RAW-STEP-3-M + G-STEP + RAW-STEP-2 + BFP-ALL)
    for v in range(2, 41):
        for c in range(0, v+1):
            a = a_of(v, c)
            s = [NumL_a(a, M+1+u, v) for u in range(4)]
            check(s[0] > 0, "d(M+1)(0) v=%d c=%d" % (v, c))
            check(s[1]-(M+2)*s[0] > 0, "d(M+2)(0) v=%d c=%d" % (v, c))
            check(s[2]-(M+3)*s[1]+comb(M+3,2)*s[0] > 0, "d(M+3)(0) v=%d c=%d" % (v, c))
            check(s[3]-MP4*s[2]+comb(MP4,2)*s[1]-comb(MP4,3)*s[0] > 0,
                  "d(M+4)(0) v=%d c=%d" % (v, c))
            check(comb(MP4,2)*s[1]-comb(MP4,3)*s[0] > 0,
                  "G-STEP bracket v=%d c=%d" % (v, c))
    # K8384-G7 erratum numerics (M=4): recorded kit polynomial differs from
    # the true row-0 entry; true identity holds; both positive on census.
    diffs = 0; nb = 0
    for v in range(2, 13):
        for c in range(0, v+1):
            a = 5*v - c + 5
            s = [NumL_a(a, 5+u, v) for u in range(4)]
            kit = s[3]-8*s[2]+24*s[1]-40*s[0]
            tru = s[3]-8*s[2]+28*s[1]-56*s[0]
            nb += 1
            if kit != tru: diffs += 1
            check(tru == d_dd(v, c, 4), "erratum true identity v=%d c=%d" % (v, c))
            check(tru > 0, "erratum true d8>0 v=%d c=%d" % (v, c))
    check(diffs == nb, "K8384 kit polynomial differs everywhere (erratum)")
    check(diffs > 0, "erratum established")

def main():
    t0 = time.time()
    for g in GATES:
        g()
    elapsed = time.time() - t0
    total = TOTAL[0]
    sys.stderr.write("\n")
    print("KIT: verify_rawstep3_m%d" % M)
    print("THEOREM: RAW-STEP-3-M%d  s3 > %d*s2  all v>=2, c in [0,v], a = %dv-c+%d" % (M, MP4, M+1, M+1))
    print("ANCHOR: %d/%d at (v,c)=(2,2), a=%d" % (PINNED["anchor"]["num"], PINNED["anchor"]["den"], PINNED["anchor"]["a"]))
    print("UNIFORM: s3/s2 >= %d/%d (sharp, attained only at (2,2))" % (PINNED["anchor"]["num"]*MP4, PINNED["anchor"]["den"]))
    for name in ("G1-REG", "G2-CF", "G3-POS", "G4-RMONO", "G5-VMONO", "G6-FINAL", "G7-CONSEQ"):
        print("%-9s %6d checks" % (name, COUNTS.get(name, 0)))
    print("TOTAL     %6d checks, 0 failures" % total)
    print("ELAPSED   %.1f s" % elapsed)
    print("ALL GATES PASS")
    if "--json" in sys.argv:
        out = {
            "kit": "verify_rawstep3_m%d" % M,
            "theorem": "RAW-STEP-3-M%d" % M,
            "claim": "s3 > %d*s2 for all v>=2, c in [0,v], a=%dv-c+%d" % (MP4, M+1, M+1),
            "anchor": PINNED["anchor"],
            "uniform_ratio": {"num": PINNED["anchor"]["num"]*MP4, "den": PINNED["anchor"]["den"]},
            "gates": {k: v for k, v in COUNTS.items()},
            "total_checks": total,
            "failures": 0,
            "all_gates_pass": True,
            "certificates": {
                "psi2_quadrant_e0": PINNED["psi2_quad"]["e0"],
                "psi2_quadrant_b00": PINNED["psi2_quad"]["b00"],
                "psi2_quadrand_nz": PINNED["psi2_quad"]["nz"],
                "psi3_quadrant_e0": PINNED["psi3_quad"]["e0"],
                "psi3_quadrant_b00": PINNED["psi3_quad"]["b00"],
                "psi3_quadrand_nz": PINNED["psi3_quad"]["nz"],
                "delta_quadrant_e0": PINNED["delta_quad"]["e0"],
                "delta_quadrant_b00": PINNED["delta_quad"]["b00"],
                "delta_quadrand_nz": PINNED["delta_quad"]["nz"],
                "d_exact_deg": PINNED["d_exact"]["deg"],
                "d_exact_b0": PINNED["d_exact"]["b"][0],
                "psi2_strip_b0": PINNED["psi2_strip"]["b"][0],
                "psi3_strip_b0": PINNED["psi3_strip"]["b"][0],
            },
            "erratum": {
                "k8384_g7_recorded": "d8(0)=s3-8s2+24s1-40s0",
                "true_identity": "d8(0)=s3-8s2+28s1-56s0 (TAIL-BINOMIAL D(M+1,3))",
                "boards_all_differ": True,
            },
            "elapsed_seconds": round(elapsed, 2),
        }
        path = sys.argv[sys.argv.index("--json") + 1]
        with open(path, "w") as f:
            json.dump(out, f, indent=1)
        print("JSON written to %s" % path)
    return 0

if __name__ == "__main__":
    sys.exit(main())
