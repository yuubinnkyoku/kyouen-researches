#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""verify_rawstep3_m5.py - Theorem RAW-STEP-3-M5 machine-verification kit.

THEOREM (RAW-STEP-3-M5, universal): s3 > 9*s2 for every M=5 board,
i.e. every v >= 2, c in [0,v], a = 6v - c + 6 (equivalently
a - 1 = M(v+1) + r, r = (a-1) mod (v+1), c = v - r), where
s_u := NumL_a(M+1+u, v) is the CAPS cross-divisor tail sequence.
Uniform sharp attained constant: margin := s3/(9*s2) >= 24416913/12848650
(equality only at (v,c) = (2,2), board a = 16). Slice fully clean.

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

Usage: python3 verify_rawstep3_m5.py [--json OUT.json]
"""
import json, sys, time
from fractions import Fraction
from math import comb, factorial

M = 5
MP4 = M + 4
T2 = M + 3
T3 = M + 4

PINNED = {"M": 5, "psi2_quad": {"e0": 1, "deg": 8, "b": {"0,0": 1045820160, "0,1": 112452480000, "0,2": 1791849507840, "0,3": 10699699328640, "0,4": 31711248898560, "0,5": 51927483565440, "0,6": 47962875824640, "0,7": 23462057082240, "0,8": 4734672364800, "1,0": 122337492480, "1,1": 1888015570560, "1,2": 11117966227200, "1,3": 32695781771520, "1,4": 53275053081600, "1,5": 49038880947840, "1,6": 23928032701440, "1,7": 4819405893120, "2,0": 1984163569920, "2,1": 11536083538560, "2,2": 33679824675840, "2,3": 54621814826880, "2,4": 50114171923200, "2,5": 24393684994560, "2,6": 4904080634880, "3,0": 11954130854400, "3,1": 34663603605120, "3,2": 55968103134720, "3,3": 51189019822080, "3,4": 24859128268800, "3,5": 4988716185600, "4,0": 35647242543360, "4,1": 57314115855360, "4,2": 52263593625600, "4,3": 25324436551680, "4,4": 5073325608960, "5,0": 58659969392640, "5,1": 53337998407680, "5,2": 25789657743360, "5,3": 5157917614080, "6,0": 54412299325440, "6,1": 26254822809600, "6,2": 5242498007040, "7,0": 26719951749120, "7,1": 5327070658560, "8,0": 5411638149120}, "b00": 1045820160, "nz": 45}, "psi3_quad": {"e0": 1, "deg": 9, "b": {"0,0": 29163214080, "0,1": 6271342237440, "0,2": 148986215481600, "0,3": 1240469048609280, "0,4": 5052824389347840, "0,5": 11548204646952960, "0,6": 15612592553832960, "0,7": 12423695084317440, "0,8": 5388127575223680, "0,9": 983919775708800, "1,0": 6838371630720, "1,1": 156965780119680, "1,2": 1288331167173120, "1,3": 5206846345747200, "1,4": 11841572317236480, "1,5": 15954820586369280, "1,6": 12664472483456640, "1,7": 5482131774940800, "1,8": 999588133232640, "2,0": 164942087546880, "2,1": 1336164992709120, "2,2": 5360759362667520, "2,3": 12134713016240640, "2,4": 16296773550059520, "2,5": 12905055541486080, "2,6": 5576061656833920, "2,7": 1015244599904640, "3,0": 1383982875475200, "3,1": 5514604537720320, "3,2": 12427703146172160, "3,3": 16638535789827840, "3,4": 13145499346492800, "3,5": 5669936915126400, "3,6": 1030892148437760, "4,0": 5668407866903040, "4,1": 12720593862950400, "4,2": 16980166103846400, "4,3": 13385843484330240, "4,4": 5763772041793920, "4,5": 1046533008366720, "5,0": 13013419280924160, "5,1": 17321705396674560, "5,2": 13626116372856960, "5,3": 5857577696799360, "5,4": 1062168851842560, "6,0": 17663182062220800, "6,1": 13866338391413760, "6,2": 5951361718350720, "6,3": 1077800932978560, "7,0": 14106524138663040, "7,1": 6045129867530880, "7,2": 1093430192359680, "8,0": 6138886376972160, "8,1": 1109057335424640, "9,0": 1124682891252480}, "b00": 29163214080, "nz": 55}, "delta_quad": {"e0": 0, "deg": 18, "b": {"0,0": 175575859200, "0,1": 31404685771623628800, "0,2": 1631031670464625336320000, "0,3": 1101633333750809299412582400, "0,4": 120112264642172766451310592000, "0,5": 4519916378290079266381907558400, "0,6": 81755599207449002227696720281600, "0,7": 846299678812609304507744894976000, "0,8": 5554393862165941512950413192396800, "0,9": 24635952299519708421959085477888000, "0,10": 76892621225371190346614390076211200, "0,11": 173083281257543648668393637626675200, "0,12": 284473194202345804381562174624563200, "0,13": 341837663432728554776133539035545600, "0,14": 297152037578699978188469813880422400, "0,15": 181971925249934906865680413704192000, "0,16": 74476694177561361797418181754880000, "0,17": 18289656780630557084937902407680000, "0,18": 2038482957934241283899853619200000, "1,0": 54161407442335334400, "1,1": 1975095250645998587904000, "1,2": 1231119328609999914843340800, "1,3": 129906993144434763764853964800, "1,4": 4802578234913761010902351872000, "1,5": 85906904194645072255841402880000, "1,6": 882502885481176209208201283174400, "1,7": 5759808519753814326733978782105600, "1,8": 25438793375646966542722464562790400, "1,9": 79133373742103527100689768170700800, "1,10": 177646584168051962128224090277478400, "1,11": 291323325334769765051326534501171200, "1,12": 349415143482884311870673552385638400, "1,13": 303255931201308545339392458404659200, "1,14": 185455392736131800587965210885734400, "1,15": 75811838313879013093411337017344000, "1,16": 18598021251678078748937266323456000, "1,17": 2070927784251042950929275740160000, "2,0": 2352786351524218242662400, "2,1": 1367764924502683553778892800, "2,2": 140080983099127541289662054400, "2,3": 5093696067461742057279904972800, "2,4": 90159715144790552212518673612800, "2,5": 919456477692049031269497325977600, "2,6": 5968925323921678703977021464576000, "2,7": 26254454461968488185784129332838400, "2,8": 81406288375061881303670252433408000, "2,9": 182269435591822268254882511351808000, "2,10": 298255480818431381155900602534297600, "2,11": 357076518718674451114854604320768000, "2,12": 309422713685625198543817838274969600, "2,13": 188972442215967847373224620517785600, "2,14": 77159082756037962686555318766796800, "2,15": 18909023796310053672705709670400000, "2,16": 2103635568708851539483382317056000, "3,0": 1511601236802789501461299200, "3,1": 150636370953753620331850137600, "3,2": 5393320867138118363078418432000, "3,3": 94514645483776147303545377587200, "3,4": 957164874923375384201490788352000, "3,5": 6181765250089369025012997604147200, "3,6": 27083004998628538078047646186291200, "3,7": 83711531194382601766267311915417600, "3,8": 186952128333368972219565393258086400, "3,9": 305270044688977419566792855996006400, "3,10": 364822163327058112901424785054515200, "3,11": 315652652444715255775830849133363200, "3,12": 192523209952790597723519136200294400, "3,13": 78518474404213406065077558561177600, "3,14": 19222674191979896206508907250483200, "3,15": 2136607244221067402080691146752000, "4,0": 161574556380221316997531238400, "4,1": 5701489773748399143445576089600, "4,2": 98972169536895544837618591334400, "4,3": 995631630317112389900361508454400, "4,4": 6398345634607458079673808420864000, "4,5": 27924503580923202434020974730444800, "4,6": 86049244621072440752865224992358400, "4,7": 191694916792324846289923143502233600, "4,8": 312367354209490630302435723337728000, "4,9": 372652408893570741020316920345395200, "4,10": 321945986271611376498156539299430400, "4,11": 196107818434924551553005765908889600, "4,12": 79890055661806758200575567989964800, "4,13": 19538981323815896631007182633369600, "4,14": 2169843662403193489050222659174400, "5,0": 6018228882122480044502468198400, "5,1": 103532645954230306960456448409600, "5,2": 1034859556448808081684124542566400, "5,3": 6618680641441276098107037968793600, "5,4": 28778999209593791506296371052134400, "5,5": 88419549910673468019829193481830400, "5,6": 196498020675636325571176857824870400, "5,7": 319547704066125849820197477557452800, "5,8": 380567547972966088542725875077120000, "5,9": 328302927593440916899103258215219200, "5,10": 199726377400108278543216956903424000, "5,11": 81273864752536944344437750321152000, "5,12": 19857953244499267700421773586432000, "5,13": 2203345598780762553464318619648000, "6,0": 108196339361891897761192009728000, "6,1": 1074850843227822252141113991168000, "6,2": 6842781703965690111476857024512000, "6,3": 29646532483005794286313679346892800, "6,4": 90822549534619226133442998848716800, "6,5": 201361628572458111962510333858611200, "6,6": 326811350422936233474848579919052800, "6,7": 388567837550172413996080278913843200, "6,8": 334723664661707190705625938006835200, "6,9": 203378984833008581117943975331430400, "6,10": 82669936029757076777697268088832000, "6,11": 20179597232765894173960610267136000, "6,12": 2237113757884564537077425356800000, "7,0": 1115607165900579368396808280473600, "7,1": 7070657935471626509866850535014400, "7,2": 30527136716353727523971100327936000, "7,3": 93258329433308096312485562159923200, "7,4": 206285901357166680743031639851827200, "7,5": 334158514800724456010615263083724800, "7,6": 396653502364409981276425787196211200, "7,7": 341208363663061525666379305827532800, "7,8": 207065727929267710922417814827827200, "7,9": 84078300276124680565542174297292800, "7,10": 20503919850203649034461762072576000, "7,11": 2271148778206573594865854230528000, "8,0": 7302316504053079075497247973376000, "8,1": 31420838977372643136596894645452800, "8,2": 95726961121883706452421573702451200, "8,3": 211270975394519735631945980994355200, "8,4": 341589387752951663295282229508505600, "8,5": 404824738075287085490772458092953600, "8,6": 347757170738169442034542246104268800, "8,7": 210786684020840118410529915735244800, "8,8": 85498984992109502682915496869888000, "8,9": 20830926996077022590862616908595200, "8,10": 2305451236994647352205701750784000, "9,0": 32327661031788138865372878700953600, "9,1": 98228503635757558576797051861811200, "9,2": 216316965528488972868135649313587200, "9,3": 349104132318903836956637800056422400, "9,4": 413081714254926326173919762138726400, "9,5": 354370213899145867299853221155635200, "9,6": 214541921458521298751774000213606400, "9,7": 86932014672137285726489383048396800, "9,8": 21160623959963820870072235713331200, "9,9": 2340021654868216367443484926771200, "10,0": 100763005308169801151718863400960000, "10,1": 221423967842853187037623790215987200, "10,2": 356702887240608993047438980209868800, "10,3": 421424577194785548375460020572160000, "10,4": 361047604838572366751266644440678400, "10,5": 218331500448586962803420870774784000, "10,6": 88377411067447132774638818942976000, "10,7": 21493015472035884306466499125248000, "10,8": 2374860500240879920622317977600000, "11,0": 226592062187373320194753985853849600, "11,1": 364385769935531245768847239122124800, "11,2": 429853452519910892094105060700569600, "11,3": 367789440625358834639879475664896000, "11,4": 222155473841363796539780395988582400, "11,5": 89835193434989055680226709401600000, "11,6": 21828105750857958156595517227008000, "11,7": 2409968193539136803474288099328000, "12,0": 372152879221919017734612935280230400, "12,1": 438368447606952296564466550308864000, "12,2": 374595805284706027986002106723532800, "12,3": 226013887870356739845456234292838400, "12,4": 91305378771910621318277101014220800, "12,5": 22165898548616622682007381803008000, "12,6": 2445345111209454110220586057728000, "13,0": 446969653805428180953555273250406400, "13,1": 381466771261188281247923683282944000, "13,2": 229906782841271981304262931310182400, "13,3": 92787982035380050130530307525836800, "13,4": 22506397193725031815584807164313600, "13,5": 2480991589508549734776007360512000, "14,0": 388402400765526152001168813716275200, "14,1": 233834193770907298125885039968256000, "14,2": 94283016347669796054391362630451200, "14,3": 22849604630779475614811860264550400, "14,4": 2516907928074163901781720485068800, "15,0": 237796150976437802252878588870656000, "15,1": 95790493186581191790526030872576000, "15,2": 23195523457870757537895111720960000, "15,3": 2553094393275744077924430249984000, "16,0": 97310422561428478190469085396992000, "16,1": 23544155961277287505881836027904000, "16,2": 2589551221346383982617297944576000, "17,0": 23895504147587817938739995344896000, "17,1": 2626278621299055723930873495552000, "18,0": 2663276777631666393880259985408000}, "b00": 175575859200, "nz": 190}, "psi2_strip": {"deg": 8, "v0": 2, "b": [103611513600, 1808095363200, 12073066790400, 41425933086720, 82290631691520, 98814070131840, 70958898501120, 28111995918720, 4734672364800]}, "psi3_strip": {"deg": 9, "v0": 2, "b": [5733206075520, 147272036042880, 1341555286982400, 6139161276353280, 16307490435022080, 26818422762136320, 27795444839326080, 17717806568972160, 6356378993408640, 983919775708800]}, "anchor": {"num": 24416913, "den": 12848650, "v": 2, "c": 2, "a": 16}, "uniform_ratio": {"num": 219752217, "den": 12848650}, "d_exact": {"deg": 29, "v0": 2, "b": [16045096712752437817599790975077580800000, 138837099292077822545805945111481260441600000, 129606175865822808621581506776016045316505600000, 31674623167555661944632869929001189815300915200000, 3115844660213038286767157874523803309686390784000000, 156914633022654278206941604357971339259041955184640000, 4689009031309880473886642505288972804827494911836160000, 91606690572569096101162552162556410544734345982115840000, 1251074655295164179292443835384528366794616982040739840000, 12532046676964292296875315193827224606215065416572600320000, 95402426663171430046237328865206260669549903627545477120000, 566912920827635488119297802752054430517176657948736225280000, 2683900795693713658109352348054566380693179267664387768320000, 10282976643944384421287719331274929232104962115825691525120000, 32268063056160830847144348783086377391064424575729307484160000, 83680404956787986580761702269973846836788762358157798277120000, 180494894521111609756116544176934731514651337582510478458880000, 325172983124857258737775330659770163896405566638724868997120000, 490320607039149912107666071687252102304593684316125019504640000, 618826047047034984127690772246447716623817163444116028129280000, 652282493806188904951598013275938173906492763811096549130240000, 571565521555027219829133741762733953112451952644577181040640000, 413192407136925488731415934835581322466595494849653222932480000, 243624762604059091751968412876909749122452375151028375388160000, 115211344150812980920248395594653572490604292821842447564800000, 42633706211719816884750651120439993349329439931933130752000000, 11888821317285050611576993795602253261917206307902324736000000, 2348947370841503670512737879781183652194456664222990336000000, 293052848444582164517620926052499001138672330662215680000000, 17356619802819780851952681929399336681862282529996800000000]}}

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
