#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""verify_rawstep4_m5.py - Theorem RAW-STEP-4-M5 machine-verification kit.

THEOREM (RAW-STEP-4-M5, universal): s4 > 10*s3 for every M=5 board,
i.e. every v >= 2, c in [0,v], a = 6v - c + 6 (equivalently
a - 1 = M(v+1) + r, r = (a-1) mod (v+1), c = v - r), where
s_u := NumL_a(6+u, v) is the CAPS cross-divisor tail sequence.
Uniform sharp attained constant: margin := s4/(10*s3) >= 10795325/10054023
(equality only at (v,c) = (2,2), board a = 16). Slice fully clean.
This is the FIRST slice of the new RAW-STEP-4 family (K8389 landscape
census): the all-M version is FALSE (refuted at M=0, K8389), and
RAW-STEP-4-M5 is the base case of the new conjecture RAW-STEP-4-M>=5.

Proof chain (all steps machine-verified here, exact integer/Fraction):
  P1  closed forms  s3 = (9v)!/(3v+c+3)! * Psi3,  s4 = (10v)!/(4v+c+4)! * Psi4
      (general-M closed form recorded in K8384 scope; Psi built parametrically)
  P2  margin identity
  P3  Psi3, Psi4 > 0 on the domain: quadrant 2D Newton certificates
      (v = c + 1 + e, e0 = 1 - stagnation continues from RAW-STEP-3) cover
      c <= v-1, strips c = v cover the diagonal. The Psi3 certificate is
      IDENTICAL to the published K8387 (RAW-STEP-3-M5) pins.
  P4  R-MONO: margin(v,c+1) < margin(v,c)  <=>  Delta4 > 0 with
      Delta4 = (4v+c+5)*Psi4(v,c)*Psi3(v,c+1)
             - (3v+c+4)*Psi4(v,c+1)*Psi3(v,c);
      Delta4 quadrant certificate at offset e0 = 0 (covers c <= v, i.e.
      every step with c+1 <= v) - the strong single-certificate form
      continues from RAW-STEP-3.
  P5  V-MONO: margin(v+1,v+1) > margin(v,v)  <=>  D4_exact(v) > 0; 1D Newton
      certificate of D4_exact at v0 = 2 (all coefficients >= 0, b0 > 0)
  P6  FINAL: margin(v,c) > margin(v,v) >= ... > margin(2,2) > 1, equality
      only at (2,2)

Gates (fail-closed; any failure aborts without printing ALL GATES PASS):
  G1-REG    engine vs K8365 TAIL-5TERM general-u identity; engine connection
            to the published K8389 census values (M=0 refutation board,
            M=5 worst margin, M=1..4 boundary sets all violate); cross-kit
            consistency with the published K8387 Psi3 pins; cross-M
            closed-form regression (u = 4 included)
  G2-CF     closed forms s3, s4 vs raw engine (grid + spots)
  G3-POS    Psi3/Psi4: pinned quadrant tables re-derived by inclusion-exclusion,
            strips c=v, coverage machine check, positivity grids
  G4-RMONO  margin identity, step-ratio identity, Delta4 pinned quadrant,
            step coverage, strict R-MONO grid
  G5-VMONO  corner ratio identity, D4_exact pinned 1D certificate,
            strict V-MONO grid, corner chain
  G6-FINAL  anchor, assembly chain, strict-uniform, direct census +
            uniform integer form
  G7-CONSEQ slice cleanliness; TRUE row-0 order-4 entry d10(0) =
            s4-10*s3+45*s2-120*s1+210*s0 identity vs an independent
            divided-difference route (nodes 6..10, x 10!); row-0 positivity
            census (orders 0..4); RAW-STEP-2-M5 bracket (unconditional via
            K8374: s2 > 8*s1) and G-STEP bracket censuses

Stdlib only. Exact arithmetic. Deterministic: no randomness, no time or
environment dependence in any checked value; re-running reproduces every
number (only elapsed time varies).

Usage: python3 verify_rawstep4_m5.py [--json OUT.json]
"""
import json, sys, time
from fractions import Fraction
from math import comb, factorial

M = 5
T3 = M + 4
T4 = M + 5
MP5 = M + 5

PINNED = {"M":5,"psi3_quad":{"e0":1,"deg":9,"b":{"0,0":29163214080,"0,1":6271342237440,"0,2":148986215481600,"0,3":1240469048609280,"0,4":5052824389347840,"0,5":11548204646952960,"0,6":15612592553832960,"0,7":12423695084317440,"0,8":5388127575223680,"0,9":983919775708800,"1,0":6838371630720,"1,1":156965780119680,"1,2":1288331167173120,"1,3":5206846345747200,"1,4":11841572317236480,"1,5":15954820586369280,"1,6":12664472483456640,"1,7":5482131774940800,"1,8":999588133232640,"2,0":164942087546880,"2,1":1336164992709120,"2,2":5360759362667520,"2,3":12134713016240640,"2,4":16296773550059520,"2,5":12905055541486080,"2,6":5576061656833920,"2,7":1015244599904640,"3,0":1383982875475200,"3,1":5514604537720320,"3,2":12427703146172160,"3,3":16638535789827840,"3,4":13145499346492800,"3,5":5669936915126400,"3,6":1030892148437760,"4,0":5668407866903040,"4,1":12720593862950400,"4,2":16980166103846400,"4,3":13385843484330240,"4,4":5763772041793920,"4,5":1046533008366720,"5,0":13013419280924160,"5,1":17321705396674560,"5,2":13626116372856960,"5,3":5857577696799360,"5,4":1062168851842560,"6,0":17663182062220800,"6,1":13866338391413760,"6,2":5951361718350720,"6,3":1077800932978560,"7,0":14106524138663040,"7,1":6045129867530880,"7,2":1093430192359680,"8,0":6138886376972160,"8,1":1109057335424640,"9,0":1124682891252480},"b00":29163214080,"nz":55},"psi4_quad":{"e0":1,"deg":10,"b":{"0,0":863480217600,"0,1":389329945804800,"0,2":13671418418380800,"0,3":156010166484480000,"0,4":850925126620800000,"0,5":2609582754240000000,"0,6":4846380857640000000,"0,7":5580932238000000000,"0,8":3903840360000000000,"0,9":1521849262500000000,"0,10":253945125000000000,"1,0":425690158924800,"1,1":14405026213670400,"1,2":161975852793216000,"1,3":876495712942080000,"1,4":2674734211296000000,"1,5":4950569046780000000,"1,6":5686851353400000000,"1,7":3970456623000000000,"1,8":1545528600000000000,"1,9":257588100000000000,"2,0":15138166982400000,"2,1":167936731667712000,"2,2":902043559569600000,"2,3":2739825643736160000,"2,4":5054661223315200000,"2,5":5792674986000000000,"2,6":4037015052000000000,"2,7":1569188376000000000,"2,8":261228240000000000,"3,0":173894631587712000,"3,1":927576110696256000,"3,2":2804874501933504000,"3,3":5158682690051520000,"3,4":5898426283008000000,"3,5":4103528688000000000,"3,6":1592832729600000000,"3,7":264866112000000000,"4,0":953098445524377600,"4,1":2869893275303174400,"4,2":5262652188307584000,"4,3":6004122841382400000,"4,4":4170007650816000000,"4,5":1616464926720000000,"4,6":268502169600000000,"5,0":2934890874276480000,"5,1":5366583574844889600,"5,2":6109778025630720000,"5,3":4236459789542400000,"5,4":1640087543808000000,"5,5":272136775680000000,"6,0":5470487075825049600,"6,1":6215401975491072000,"6,2":4302891188951040000,"6,3":1663702612992000000,"6,4":275770220544000000,"7,0":6321002375890944000,"7,1":4369306563578880000,"7,2":1687311736750080000,"7,3":279402736435200000,"8,0":4435709564289024000,"8,1":1710916178485248000,"8,2":283034509148160000,"9,0":1734516934056345600,"9,1":286665687318528000,"10,0":290296389854822400},"b00":863480217600,"nz":66},"psi3_strip":{"deg":9,"v0":2,"b":[5733206075520,147272036042880,1341555286982400,6139161276353280,16307490435022080,26818422762136320,27795444839326080,17717806568972160,6356378993408640,983919775708800]},"psi4_strip":{"deg":10,"v0":2,"b":[353803754304000,13326358439116800,163709601718924800,981340858491840000,3395306492424000000,7351714027980000000,10321349754240000000,9418139041500000000,5402007450000000000,1772151412500000000,253945125000000000]},"delta4_quad":{"e0":0,"deg":20,"b":{"0,0":26336378880000,"0,1":29477040899620995072000,"0,2":5578895371964802299854848000,"0,3":7902918002351471478045327360000,"0,4":1472276236263054822980720492544000,"0,5":85898632287748639838552280023040000,"0,6":2284759355184878494790121708109824000,"0,7":33750004124711847429302190399258624000,"0,8":311050605425751203959292237343277056000,"0,9":1925275781725611784333335437311328256000,"0,10":8400268628689086241200444534119792640000,"0,11":26679133668418956329838679379941539840000,"0,12":62954618020698811706409579801757286400000,"0,13":111631974990630557672863739927761920000000,"0,14":149225296816503026261515006541107200000000,"0,15":149596760778851168535595273022592000000000,"0,16":110744404290951890692573118338560000000000,"0,17":58741953155106892334770762656000000000000,"0,18":21120742270723096616629734720000000000000,"0,19":4611366933157138438811086560000000000000,"0,20":461634353921579964901776000000000000000,"1,0":50247701698830999552000,"1,1":6798183454685056781426688000,"1,2":8839044112638033513060065280000,"1,3":1592293004211240029961250136064000,"1,4":91253774190276763342307837485056000,"1,5":2400309976737432691921391912853504000,"1,6":35187851162805578826351035106484224000,"1,7":322509479360748677485128828047056896000,"1,8":1987798451000011034164454193899175936000,"1,9":8644322018433636223610924054321676288000,"1,10":27380730030285311552973902243186626560000,"1,11":64467435786199575656273252390050467840000,"1,12":114102567020510622191714641031351808000000,"1,13":152287103017334857832415932275699200000000,"1,14":152458488050804639406249493250304000000000,"1,15":112729181133657218632543590861312000000000,"1,16":59732476010870528610732869481600000000000,"1,17":21457077278789645181822173040000000000000,"1,18":4680945553193883706018366080000000000000,"1,19":468253614388814488791516960000000000000,"2,0":8140775884560364096880640000,"2,1":9826940456330620050932023296000,"2,2":1716905811639223372596430159872000,"2,3":96766574308608371013576571355136000,"2,4":2518634304482566867057700733763584000,"2,5":36654917670170464960518378335502336000,"2,6":334170699693379430555534349409320960000,"2,7":2051299007874572908729578551053074432000,"2,8":8891806088554680767923422849626210304000,"2,9":28091293072324011862582526343530717184000,"2,10":65997996530693487851110033182141849600000,"2,11":116599955355333927390331889236917043200000,"2,12":155379818281666442156164228976980992000000,"2,13":155347251963842660466406313563591680000000,"2,14":114731590038797669594484647723904000000000,"2,15":60731307055315249743933709246080000000000,"2,16":21796085474614575229076081510400000000000,"2,17":4751049867318237565527629184000000000000,"2,18":474920550841409538753888000000000000000,"3,0":10866909339854572790515064832000,"3,1":1846146597855660673730180997120000,"3,2":102438155028140785962689765990400000,"3,3":2639751554193201981331762115174400000,"3,4":38151396654744923121308831064907776000,"3,5":346035530178009487789896785285799936000,"3,6":2115783209105549616877986085656367104000,"3,7":9142739864594055614914614874096570368000,"3,8":28810869669178549067387981763060830208000,"3,9":67546387798438491570502025362847010816000,"3,10":119124264974791760749719980144683683840000,"3,11":158503579108896769428945228056831692800000,"3,12":158263165758699182182470420584134656000000,"3,13":116751701162976013469696156008012800000000,"3,14":61738477742154384934762294053158400000000,"3,15":22137776502002018731515677555520000000000,"3,16":4821681685306563656056096819200000000000,"3,17":481635320116916390918613120000000000000,"4,0":1980038240969929123945550561280000,"4,1":108269382635934093928549056282624000,"4,2":2763677241328357736315280360308736000,"4,3":39677448784753987339164360332820480000,"4,4":358105046375810632788269055792119808000,"4,5":2181256037582764940159688461621993472000,"4,6":9397140035607830986360606408978907136000,"4,7":29539501386486251330541868730332323840000,"4,8":69112687918794192902735794017956265984000,"4,9":121675608554294732956144003357434372096000,"4,10":161658509361773337777980272019292979200000,"4,11":161206332772816742226962143723626700800000,"4,12":118789578843873590928363332360675328000000,"4,13":62754017042273836902001397078860800000000,"4,14":22482159278066812648635485061888000000000,"4,15":4892842686399902870991896661120000000000,"4,16":488398068198415674656182425600000000000,"5,0":114260911045952424733350230630400000,"5,1":2890423713823091004437409986445312000,"5,2":41233206440281623061123147533852672000,"5,3":370380156615420570065996984038883328000,"5,4":2247721780170918478308983620513763328000,"5,5":9655021168981209903781799591417671680000,"5,6":30277224931265514649640095887236861952000,"5,7":70696966733108578645816365017186070528000,"5,8":124254087373191681475675395003870105600000,"5,9":164844721143880811253883501153609641984000,"5,10":164176847090238660605303123319433666560000,"5,11":120845281962546807251211735262717132800000,"5,12":63777951590901802089584273254033920000000,"5,13":22829242034366867657441538502848000000000,"5,14":4964534426378404698847765324185600000000,"5,15":495208930779119852358617473920000000000,"6,0":3020000650283429441961122794364928000,"6,1":42818777540894305697386971852251136000,"6,2":382861621943089428866858724864466944000,"6,3":2315184102219606037082698277039874048000,"6,4":9916395916972417734062542350098202624000,"6,5":31024072586535055256441368875866628096000,"6,6":72299286298265165939878335980706299904000,"6,7":126859792196050817511855460324137836544000,"6,8":168062315652942262798123991064365826048000,"6,9":167174794174766068829352241121311752192000,"6,10":122918864296968425542491873773291151360000,"6,11":64810305831427509801589116742609920000000,"6,12":23179032357149940865131718775992320000000,"6,13":5036758344491271066895840527513600000000,"6,14":502068033816005265320812862361600000000,"7,0":44434249096967499443082740803584000000,"7,1":395550074835279742945884538001743872000,"7,2":2383646118018390180922314840881614848000,"7,3":10181275213240431808477494314687557632000,"7,4":31780072626922434053812513949510455296000,"7,5":73919701562199504313678521049831256064000,"7,6":129492804121700221011975878970968223744000,"7,7":171311384005261566114723646625679642624000,"7,8":170200251483204437118893165606341115904000,"7,9":125010374865179865347434493312637788160000,"7,10":65851102155253442652087954177570508800000,"7,11":23531537226554571109776125513393664000000,"7,12":5109515770216445339658853087088640000000,"7,13":508975494070544633711733535180800000000,"8,0":408446036521673098742363537765941248000,"8,1":2453110456690998815220768473516335104000,"8,2":10449668458095515792561720779886739456000,"8,3":32545249712856125446766833079893057536000,"8,4":75558261007828900806758430324647657472000,"8,5":132153195395934491456558057546738589696000,"8,6":174592008027645261277792149266815549440000,"8,7":173253289056177341427603038006324649984000,"8,8":127119858256741577623723332738626568192000,"8,9":66900361037181288710541569070781095936000,"8,10":23886763054633884452761007557053235200000,"8,11":5182807929828760447885139375342592000000,"8,12":515931419634934555833539174092800000000,"9,0":2523579323205253006160180333654372352000,"9,1":10721583691621170379011350782153666560000,"9,2":33319625261649323588776048405669097472000,"9,3":77215007262813940132026186939614687232000,"9,4":134841030184839543258946283043083882496000,"9,5":177904261014019343129907351734030290944000,"9,6":176333970084555249539277738657662287872000,"9,7":129247354951449862681896057503366971392000,"9,8":67958101165933792069066557594606366720000,"9,9":24244715722096552400380530241384550400000,"9,10":5256635952759232662985910925857587200000,"9,11":522935910442500373619626011411456000000,"10,0":10997027754162443009757056405825003520000,"10,1":34103217794392658703414131562261970944000,"10,2":78889977673408071962503035178712997888000,"10,3":137556365306591642293770870554075234304000,"10,4":181248208444719470735234921482952417280000,"10,5":179442351450045509618340565254740385792000,"10,6":131392901624535559022399429752575737856000,"10,7":69024339569504548921515428678141214720000,"10,8":24605400613681824558505518470982451200000,"10,9":5331000877731716176792061654729048064000,"10,10":529989058761217245978536942265139200000,"11,0":34896043258091232574224398334129672192000,"11,1":80583204841370562720294791655865159680000,"11,2":140299250920368444247453163137496788992000,"11,3":184623908667096926178412335309536243712000,"11,4":182578484238925687927825245481014312960000,"11,5":133556531437777184791208985718627762176000,"11,6":70099091735107138364286720550683279360000,"11,7":24968822652105620439908800607477760000000,"11,8":5405903658666271917700619280043474944000,"11,9":537090949669515119310592024460918784000,"12,0":82294717123533124337936595410152488960000,"12,1":143069731171684007893324280125190479872000,"12,2":188031413536659284073288228312164499456000,"12,3":185742414228283405115067710463828123648000,"12,4":135738274316151899439061580627979337728000,"12,5":71182371723565012477417012126901207040000,"12,6":25334986330532449127503027546844037120000,"12,7":5481345170341396355256568564315324416000,"12,8":544241661513739606639066581549711360000,"13,0":145867844794038764675932598379479396352000,"13,1":191470769018464046366144304814269911040000,"13,2":188934182344458019361582575245922738176000,"13,3":137938157209814996134517455015954808832000,"13,4":72274192278045320552922021316835672064000,"13,5":25703895743543677934969153490058739712000,"13,6":5557326213809739561016662263183966208000,"13,7":551441266346823186184133428836827136000,"14,0":194942015748913653598977778107908947968000,"14,1":192153825093668034096374729325577666560000,"14,2":140156204341344980842782205237955690496000,"14,3":73374564927094164110910840131249897472000,"14,4":26075554616586600165437122864182460416000,"14,5":5633847521564147825313106705696948224000,"14,6":558689830347883808177968391456292864000,"15,0":195401374965057311730688328576600408064000,"15,1":142392437438318712372036986085896847360000,"15,2":74483500081978398867916880310959996928000,"15,3":26449966333901034291026346827172544512000,"15,4":5710909762452821336011403625014231040000,"15,5":565987414222612832920599188817838080000,"16,0":144646875951391346844456481027365273600000,"16,1":75601007128380640650026475809855766528000,"16,2":26827133964930974188327266725262262272000,"16,3":5788513546344104729343259604517126144000,"16,4":573334073584442830052207782652805120000,"17,0":76727094512530136755475538002709577728000,"17,1":27207060289238234448124955227745943552000,"17,2":5866659428542947649461545314874818560000,"17,3":580729859316599554402922543229960192000,"18,0":27589747819943212369694097501012885504000,"18,1":5945347913962401317399047332824088576000,"18,2":588174817915242612531952271725953024000,"19,0":6024579461054671083518466964120928256000,"19,1":595668991813987042680341149545136128000,"20,0":603212419690174233149585111509893120000},"b00":26336378880000,"nz":231},"d4_exact":{"deg":33,"v0":2,"b":[151666961655790878975538768315172121477120000000,4435939292954537615250604883094306978464268288000000,10393264485223720804325093102159586488869667733504000000,5361296985977638763664619935091385926237918070833152000000,995793649594202703172207413263255283457590491785199616000000,87784170416861787715800189321871788583519128394640916480000000,4353652797537346472352565452064273771918690526461150887936000000,135847048833336911931999831682825772387376994260500934033408000000,2881390398248918215176312066801713833495172899720562730860544000000,43921723595995871021502753194300328310747526040811650963996672000000,501432158086918112032927369048216020300229036790302254972272640000000,4424079821926544311899136308212305984899310475164976277734031360000000,30906501870335908713505457914544206385511589182542104383140659200000000,174240809690888346738736720325351416495486856600940044585650461081600000,804713900346664102379082414740846982897871387815312894406712465817600000,3080913080315407847996566679579796807434026128678187023363172466688000000,9870002878810917786069751832857629293766596642933563972528229056512000000,26649685046531244608651949577320319294045781457765717032572658122752000000,60975116755613643845271735533432163486700693276910293971701449359360000000,118670989603372209564086586507924535587040571877858992939855876456448000000,196906537922536283878060408308182700681249936221919247827092153303040000000,278776842965521411571129123861206413151520178055607070238501188403200000000,336545380134298077133728756553876439322746977040018673278983864320000000000,345648151958446421251054224457470421746927768834832001281150156800000000000,300783115176221226133854265620174225497570071835623910756922163200000000000,220386308598714422773281115540563735598177693475785229313638400000000000000,134748657249445806894618302418884904131788015260149871329280000000000000000,67887424348077783020207926378549980640427878287010937241600000000000000000,27686071924594230675310327201200806046512974304253958963200000000000000000,8909195126947352063075089672220655753792354507148314624000000000000000000,2176868289109679469957458100382967875747304145745152000000000000000000000,379465291684663221944704943608767306109187957036160000000000000000000000,42033078708191934623917815115735564629236465111040000000000000000000000,2223162676026357793824057911738865943474377369600000000000000000000000]},"anchor":{"num":10795325,"den":10054023,"v":2,"c":2,"a":16},"uniform_ratio":{"num":107953250,"den":10054023}}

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

PSI3 = build_psi(M, 3)[1]
PSI4 = build_psi(M, 4)[1]

def s_cf(u, v, c):
    PSI = PSI3 if u == 3 else PSI4
    t = M+1+u
    return Fraction(factorial(t*v), factorial(u*v+c+u)) * pev2(PSI, v, c)

def margin(v, c):
    a = a_of(v, c)
    return Fraction(NumL_a(a, T4, v), MP5*NumL_a(a, T3, v))

# ------------------------------------------------------------------ kit
COUNTS = {}
TOTAL = [0]
def check(cond, msg=""):
    TOTAL[0] += 1
    if not cond:
        raise AssertionError("CHECK FAILED: " + msg)

GATES = []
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

# published K8389 (RAW-STEP-4 landscape census) connection values:
#  - M=0 refutation board (v,c,a)=(5,0,6): s3, s4, 5*s3 - s4
#  - M=5 worst margin = 10795325/10054023 at (2,2) a=16
#  - boundary boards of M in {1,2,3,4} (each must violate its slice)
K8389_REFUT = (5, 0, 6, 31774080, 124347000, 34523400)
K8389_BOUNDARY = {
    1: [(2,0,6),(3,0,8),(3,1,7),(3,2,6),(4,2,8),(4,3,7),(4,4,6),(5,4,8),(5,5,7),(6,6,8)],
    2: [(2,0,9),(2,1,8),(2,2,7),(3,2,10),(3,3,9)],
    3: [(2,1,11),(2,2,10)],
    4: [(2,2,13)],
}
# published K8387 (RAW-STEP-3-M5) Psi3 certificate pins for the SAME M=5
# Psi3 polynomial: quadrant b00 and strip b0
K8387_PSI3_B00 = 29163214080
K8387_PSI3_STRIP_B0 = 5733206075520

@gate("G1-REG")
def g1():
    # (a) engine vs TAIL-5TERM general-u identity on this slice
    for v in range(2, 26):
        for c in range(0, v+1):
            a = a_of(v, c)
            for u in range(0, 5):
                check(NumL_a(a, M+1+u, v) == tail5(a, v, u),
                      "TAIL-5TERM a=%d v=%d u=%d" % (a, v, u))
    # (b) K8389 connections: M=0 refutation board exact values
    v0, c0, a0, s3r, s4r, gap = K8389_REFUT
    check(NumL_a(a0, 4, v0) == s3r, "K8389 refutation s3")
    check(NumL_a(a0, 5, v0) == s4r, "K8389 refutation s4")
    check(5*s3r - s4r == gap and s4r <= 5*s3r, "K8389 refutation violation")
    check(margin(2, 2) == Fraction(PINNED["anchor"]["num"], PINNED["anchor"]["den"]),
          "K8389 M=5 worst margin value")
    check(PINNED["anchor"]["num"] == 10795325 and PINNED["anchor"]["den"] == 10054023,
          "K8389 M=5 worst margin fraction")
    # (c) K8389 boundary sets: every pinned boundary board violates its slice
    for Mp, boards in K8389_BOUNDARY.items():
        for (v, c, a) in boards:
            check((a-1) % (v+1) == v - c and (Mp+1)*v - c + (Mp+1) == a,
                  "K8389 boundary board form M=%d" % Mp)
            check(NumL_a(a, Mp+5, v) <= (Mp+5)*NumL_a(a, Mp+4, v),
                  "K8389 boundary violation M=%d v=%d c=%d" % (Mp, v, c))
    # (d) cross-kit consistency with K8387 Psi3 pins
    check(PINNED["psi3_quad"]["b00"] == K8387_PSI3_B00, "K8387 psi3 quadrant b00")
    check(PINNED["psi3_strip"]["b"][0] == K8387_PSI3_STRIP_B0, "K8387 psi3 strip b0")
    # (e) cross-M closed-form regression (valid u >= max(0, 3-Mp), a >= 6)
    for Mp in (0, 1, 2, 3, 4):
        umin = max(0, 3-Mp)
        for v in range(2, 13):
            for c in range(0, v+1):
                a = (Mp+1)*v - c + (Mp+1)
                if a < 6: continue
                for u in range(umin, 5):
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
            check(s_cf(3, v, c) == NumL_a(a, T3, v), "s3 cf v=%d c=%d" % (v, c))
            check(s_cf(4, v, c) == NumL_a(a, T4, v), "s4 cf v=%d c=%d" % (v, c))
    for v in (60, 80, 100):
        for c in (0, v//2, v-1, v):
            a = a_of(v, c)
            check(s_cf(3, v, c) == NumL_a(a, T3, v), "s3 cf spot v=%d c=%d" % (v, c))
            check(s_cf(4, v, c) == NumL_a(a, T4, v), "s4 cf spot v=%d c=%d" % (v, c))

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
    for name, P in (("psi3", PSI3), ("psi4", PSI4)):
        pin = PINNED[name + "_quad"]
        e0 = pin["e0"]
        check(e0 == 1, "quadrant offset expected 1 (stagnation), got %d" % e0)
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
            check(pev2(PSI3, v, c) > 0 and pev2(PSI4, v, c) > 0,
                  "psi spot v=%d c=%d" % (v, c))

@gate("G4-RMONO")
def g4():
    # Delta4 comparison polynomial (u=3 -> u=4 rung)
    Cp = padd(C, K(1))
    DELTA4 = padd(
        pmul(pmul(padd(pcon(4, V), C, K(5)), PSI4), subst(PSI3, V, Cp)),
        pcon(-1, pmul(pmul(padd(pcon(3, V), C, K(4)), subst(PSI4, V, Cp)), PSI3)),
    )
    pin = PINNED["delta4_quad"]
    e0 = pin["e0"]
    check(e0 == 0, "delta4 offset expected 0")
    tab = quad_tab(DELTA4, e0)
    pin_match(tab, pin["b"])
    check(tab[(0,0)] == pin["b00"] and pin["b00"] > 0, "delta4 b00")
    check(all(x >= 0 for x in tab.values()), "delta4 all b >= 0")
    # margin identity
    for v in range(2, 31):
        for c in range(0, v+1):
            mcf = (Fraction(factorial(T4*v), 1) * Fraction(factorial(3*v+c+3), 1)
                   * pev2(PSI4, v, c))
            mcf = Fraction(mcf, MP5 * factorial(T3*v) * factorial(4*v+c+4) * pev2(PSI3, v, c))
            check(margin(v, c) == mcf, "margin identity v=%d c=%d" % (v, c))
    # step identity + equivalence + coverage + strictness
    for v in range(2, 31):
        for c in range(0, v):
            a = a_of(v, c)
            lhs = Fraction(NumL_a(a, T4, v), MP5*NumL_a(a, T3, v))
            a2 = a_of(v, c+1)
            rhs = Fraction(NumL_a(a2, T4, v), MP5*NumL_a(a2, T3, v))
            dval = pev2(DELTA4, v, c)
            check(dval > 0, "delta4 step v=%d c=%d" % (v, c))
            check((rhs < lhs) == (dval > 0), "step equivalence v=%d c=%d" % (v, c))
            check(recon2d(tab, v-c, c) == dval, "delta4 recon v=%d c=%d" % (v, c))
            check(rhs < lhs, "R-MONO strict v=%d c=%d" % (v, c))
    for v in range(31, 46):
        for c in range(0, v):
            check(margin(v, c+1) < margin(v, c), "R-MONO grid v=%d c=%d" % (v, c))

@gate("G5-VMONO")
def g5():
    # corner identity grid
    Vp = padd(V, K(1))
    P31 = to1d(subst(PSI3, Vp, Vp)); P41 = to1d(subst(PSI4, Vp, Vp))
    P30 = to1d(subst(PSI3, V, V));   P40 = to1d(subst(PSI4, V, V))
    for v in range(2, 26):
        rat = Fraction(margin(v+1, v+1), margin(v, v))
        NUM_X = mul1(*[lin1(k, T4) for k in range(1, T4+1)],
                     lin1(4,4), lin1(5,4), lin1(6,4), lin1(7,4), P41, P30)
        DEN_X = mul1(*[lin1(k, T3) for k in range(1, T3+1)],
                     lin1(5,5), lin1(6,5), lin1(7,5), lin1(8,5), lin1(9,5), P40, P31)
        check(rat == Fraction(ev1(NUM_X, v), ev1(DEN_X, v)),
              "corner identity v=%d" % v)
    # D4_exact pinned certificate
    NUM_X = mul1(*[lin1(k, T4) for k in range(1, T4+1)],
                 lin1(4,4), lin1(5,4), lin1(6,4), lin1(7,4), P41, P30)
    DEN_X = mul1(*[lin1(k, T3) for k in range(1, T3+1)],
                 lin1(5,5), lin1(6,5), lin1(7,5), lin1(8,5), lin1(9,5), P40, P31)
    DEX = {}
    for (i,), x in NUM_X.items(): DEX[(i,)] = DEX.get((i,), 0) + x
    for (i,), x in DEN_X.items(): DEX[(i,)] = DEX.get((i,), 0) - x
    DEX = {k: x for k, x in DEX.items() if x != 0}
    pin = PINNED["d4_exact"]
    bE, dE = newton1d(DEX, pin["v0"])
    check(bE == pin["b"], "D4_exact pins")
    check(all(x >= 0 for x in bE) and bE[0] > 0, "D4_exact nonneg")
    check(dE == pin["deg"], "D4_exact degree")
    for v in range(2, 41):
        dv = ev1(DEX, v)
        check(dv > 0, "D4_exact v=%d" % v)
        check(recon1d(bE, pin["v0"], v) == dv, "D4_exact recon v=%d" % v)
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
            s3 = NumL_a(a, T3, v); s4 = NumL_a(a, T4, v)
            check(s4 > MP5*s3, "census v=%d c=%d" % (v, c))
            check(den*s4 >= num*MP5*s3, "uniform int v=%d c=%d" % (v, c))
            m = Fraction(s4, MP5*s3)
            if worst is None or m < worst[0]: worst = (m, v, c)
    for v in (100, 150, 200):
        for c in (0, v//2, v-1, v):
            a = a_of(v, c)
            s3 = NumL_a(a, T3, v); s4 = NumL_a(a, T4, v)
            check(s4 > MP5*s3, "census spot v=%d c=%d" % (v, c))
            check(den*s4 >= num*MP5*s3, "uniform int spot v=%d c=%d" % (v, c))
    check(worst[0] == a0 and worst[1] == 2 and worst[2] == 2, "census worst = anchor")
    # slice cleanliness: min board is the anchor board
    check(min(a_of(2, c) for c in range(0, 3)) == anc["a"], "min a")

@gate("G7-CONSEQ")
def g7():
    # true row-0 order-4 identity d10(0) =
    #   s4-10*s3+45*s2-120*s1+210*s0
    # (K8365 TAIL-BINOMIAL D(M+1,4)) vs independent divided differences of
    # g(t) = NumL/t^{(M+1)} over the nodes M+1..M+5 (x (M+5)!).
    def d_true(v, c, M_):
        a = (M_+1)*v - c + (M_+1)
        s = [NumL_a(a, M_+1+u, v) for u in range(5)]
        return (s[4]-(M_+5)*s[3]+comb(M_+5,2)*s[2]
                -comb(M_+5,3)*s[1]+comb(M_+5,4)*s[0])
    def d_dd(v, c, M_):
        a = (M_+1)*v - c + (M_+1)
        nodes = list(range(M_+1, M_+6))
        gs = []
        for tt in nodes:
            fall = prodr(tt-i for i in range(0, M_+1))
            gs.append(Fraction(NumL_a(a, tt, v), fall))
        dd = gs
        for k in range(1, 5):
            dd = [(dd[j+1]-dd[j])/(nodes[j+k]-nodes[j]) for j in range(len(dd)-1)]
        return factorial(M_+5)*dd[0]
    for v in range(2, 21):
        for c in range(0, v+1):
            check(d_true(v, c, M) == d_dd(v, c, M),
                  "row0 order-4 identity v=%d c=%d" % (v, c))
    # row-0 positivity, orders 0..4, full slice census (corroboration of the
    # unconditional system: RAW-STEP-4-M5 + RAW-STEP-3-M5 + G-STEP +
    # RAW-STEP-2-M5 + BFP-ALL). Order 4 splits as
    #   d10(0) = (s4-10*s3) + 15*(3*s2-8*s1+14*s0),
    # both parts unconditionally positive: the first by this theorem, the
    # second by RAW-STEP-2-M5 (K8374: s2 > 8*s1 => 3*s2-8*s1+14*s0
    # > 16*s1+14*s0 > 0).
    for v in range(2, 41):
        for c in range(0, v+1):
            a = a_of(v, c)
            s = [NumL_a(a, M+1+u, v) for u in range(5)]
            check(s[0] > 0, "d(M+1)(0) v=%d c=%d" % (v, c))
            check(s[1]-(M+2)*s[0] > 0, "d(M+2)(0) v=%d c=%d" % (v, c))
            check(s[2]-(M+3)*s[1]+comb(M+3,2)*s[0] > 0, "d(M+3)(0) v=%d c=%d" % (v, c))
            check(s[3]-(M+4)*s[2]+comb(M+4,2)*s[1]-comb(M+4,3)*s[0] > 0,
                  "d(M+4)(0) v=%d c=%d" % (v, c))
            check(s[4]-10*s[3]+45*s[2]-120*s[1]+210*s[0] > 0,
                  "d(M+5)(0) v=%d c=%d" % (v, c))
            check(3*s[2]-8*s[1]+14*s[0] > 0, "RAW-STEP-2-M5 bracket v=%d c=%d" % (v, c))
            check(45*s[2]-120*s[1]+210*s[0] == 15*(3*s[2]-8*s[1]+14*s[0]),
                  "bracket split v=%d c=%d" % (v, c))
            check(comb(M+4,2)*s[1]-comb(M+4,3)*s[0] > 0,
                  "G-STEP bracket v=%d c=%d" % (v, c))

def main():
    t0 = time.time()
    for g in GATES:
        g()
    elapsed = time.time() - t0
    total = TOTAL[0]
    sys.stderr.write("\n")
    print("KIT: verify_rawstep4_m%d" % M)
    print("THEOREM: RAW-STEP-4-M%d  s4 > %d*s3  all v>=2, c in [0,v], a = %dv-c+%d" % (M, MP5, M+1, M+1))
    print("ANCHOR: %d/%d at (v,c)=(2,2), a=%d" % (PINNED["anchor"]["num"], PINNED["anchor"]["den"], PINNED["anchor"]["a"]))
    print("UNIFORM: s4/s3 >= %d/%d (sharp, attained only at (2,2))" % (PINNED["anchor"]["num"]*MP5, PINNED["anchor"]["den"]))
    for name in ("G1-REG", "G2-CF", "G3-POS", "G4-RMONO", "G5-VMONO", "G6-FINAL", "G7-CONSEQ"):
        print("%-9s %6d checks" % (name, COUNTS.get(name, 0)))
    print("TOTAL     %6d checks, 0 failures" % total)
    print("ELAPSED   %.1f s" % elapsed)
    print("ALL GATES PASS")
    if "--json" in sys.argv:
        out = {
            "kit": "verify_rawstep4_m%d" % M,
            "theorem": "RAW-STEP-4-M%d" % M,
            "claim": "s4 > %d*s3 for all v>=2, c in [0,v], a=%dv-c+%d" % (MP5, M+1, M+1),
            "anchor": PINNED["anchor"],
            "uniform_ratio": {"num": PINNED["anchor"]["num"]*MP5, "den": PINNED["anchor"]["den"]},
            "gates": {k: v for k, v in COUNTS.items()},
            "total_checks": total,
            "failures": 0,
            "all_gates_pass": True,
            "certificates": {
                "psi3_quadrant_e0": PINNED["psi3_quad"]["e0"],
                "psi3_quadrant_b00": PINNED["psi3_quad"]["b00"],
                "psi3_quadrant_nz": PINNED["psi3_quad"]["nz"],
                "psi4_quadrant_e0": PINNED["psi4_quad"]["e0"],
                "psi4_quadrant_b00": PINNED["psi4_quad"]["b00"],
                "psi4_quadrant_nz": PINNED["psi4_quad"]["nz"],
                "delta4_quadrant_e0": PINNED["delta4_quad"]["e0"],
                "delta4_quadrant_b00": PINNED["delta4_quad"]["b00"],
                "delta4_quadrant_nz": PINNED["delta4_quad"]["nz"],
                "d4_exact_deg": PINNED["d4_exact"]["deg"],
                "d4_exact_b0": PINNED["d4_exact"]["b"][0],
                "psi3_strip_b0": PINNED["psi3_strip"]["b"][0],
                "psi4_strip_b0": PINNED["psi4_strip"]["b"][0],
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
