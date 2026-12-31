#!/usr/bin/env python3
"""verify_exitL25_phase.py — CAPS cross-divisor m=4 row L(25)=(25,1), d=2 side:
the eighteenth finite-v PHASE-TRANSITION EXIT theorem EXITL25-P. L(25) exits
for v in [2,3] with e(v) = 56, 150 and NEVER EXITS for v >= 4 (below-Phi(5)
for every t >= 4). Eighteenth instance; the boundary REPEATS at v=4 for the
SEVENTH time — the 2-element finite class is maintained seven times in a row
(support 18 instances, a=8..25). TWELFTH CONSECUTIVE VSTAR-A HIT (v_A(a) = 4
for all a >= 18, K8310). OBSERVATIONS AT a=25: (i) e(2) = 56 IS THE GLITCH:
the interval-2 glitch law's a=25 candidate FIRES (+2 instead of the base +3;
grade: observation). Since a=15 the glitch pattern is an exact PARITY LAW:
+2 at every ODD a (15, 17, 19, 21, 23, 25), +3 at every EVEN a (16, 18, 20,
22, 24) — the e(2) sequence 12, 15, 18, 21, 23, 26, 29, 31, 34, 36, 39, 41,
44, 46, 49, 51, 54, 56 for a=8..25 predicts e(2)(26) = 59, e(2)(27) = 61.
(ii) THE m(2) SHIFTED a-5 RULE GETS A THIRD SUPPORT POINT: m(2) = 20 = a-5
(d_19(4,2), d_20(4,2) > 0, d_21(4,2) < 0) — the m(2) sequence 8, 9, 10, 11,
12, 13, 14, 15, 16, 17, 17, 18, 19, 20 for a=12..25 holds the shifted rule
three times in a row after the one-instance stall (a=22), while m(3) = 23 =
a-2 continues the SAME-rule restart for the sixth time (sequence 10, 11, 13,
14, 15, 16, 16, 17, 18, 19, 20, 21, 22, 23). (iii) v=2 ADVANCES to the
5-LEVEL FRONT {0,1,2,3,4} — the lifetime-3 advance rule is CONFIRMED (the
fronts {0}, {0,1}, {0,1,2}, {0,1,2,3} each lived exactly 3 instances and
advanced at a=16, 19, 22, 25); v=3 ADVANCES to {0,1,2} (its front {0,1}
lived 4 instances a=21..24 — v=3's front lifetime 4 exceeds v=2's 3, and its
advance fires at lifetime 4); v=4 KEEPS the equality seed d_0(4,4) = 0
(FIFTH instance) with d_1(4,4) = 7.50e25 > 0 — AND THE SEED WIDENS for the
first time: d_0(4,5) = 0 as well (first v=5 instance; d_1(4,5) = 9.62e30
> 0 and Num(5,5) > 0, so v=5 STAYS never-exit; d_0 positivity starts at
v=6). Num(4,2) = Num(4,3) = 0 seeds both finite single crossings from
equality at t=4. e(3) = 150 (previous
143, +7). Final sequential ratio e(3)/e(2) = 150/56 = 2.679 (the decreasing
streak 2.67 -> 2.65 -> 2.648 REVERSES to an increase). A26(3) =
-44262894647521 < 0 < A26(4) = +1149036497898719 (sign flip stays at v=4).
Degenerate region tv <= 23 KEEPS FOURTEEN tracked points (no growth from
L(24): (12,2) has tv = 24 > 23; the tracked set grows only when a-2 crosses
a multiple of 2): (4,2),(4,3),(4,4),(5,2),(5,3),(5,4),(6,2),(6,3),(7,2),
(7,3),(8,2),(9,2),(10,2),(11,2).

THEOREM EXITL25-P (universal, hand proof + machine corroboration).
For q >= 4 (t = q-1 >= 4), w >= 4 (v = w-2 >= 2), N = t(w-1):
    V(L25) = 36 + 4C(N-4,t) + 2(t-1)C(N-4,t-1) - 2C(N-1,t) - (t-25)C(N-1,t-1)
             - 2C(N-25,t) - (t-1)C(N-25,t-1)            (raw, 3 base levels)
    V*D* = C(N-25,t-1)*NumL25 + 36*D*,  D* = t(tv)(tv-1)...(tv-23) > 0
    NumL25 = A26(v) t^26 + ... (degree 26 in t; closed form below)
    A26(v) = 2v^3(v+1)^21 - (v+1)^24 - v^24
           =            113544*v**17 - 328491*v**16 - 719644*v**15 - 1255824*v**14 -
           1790712*v**13 - 2116296*v**12 - 2089164*v**11 - 1728696*v**10 -
           1198976*v**9 - 694773*v**8 - 334134*v**7 - 131936*v**6 -
           42084*v**5 - 10584*v**4 - 2022*v**3 - 276*v**2 - 24*v - 1)
    A26 < 0 for v in [2,3], A26 > 0 for v >= 4.  D^26 NumL25 = 26!*A26(v).

  (a) Lemma U25-up (v >= 4): d_k(v) := D^k NumL25(4,v) > 0 for k = 1..26
      and d_0(4,v) >= 0 with equality ONLY at v in {4,5} (Num(4,4) =
      Num(4,5) = 0 — the equality seed WIDENS to two never-exit values
      for the first time: fifth v=4 instance, FIRST v=5 instance);
      D^26 = 26!*A26(v) > 0.
      Ascending induction => NumL25 non-negative and strictly increasing
      from t=5 (v=4, v=5 seed from equality) => V >= 36 => below for ALL t >= 4.
      NEVER EXIT.
  (b) Lemma U25-down (v in [2,3]): m(v) = 20 (v=2, shifted a-5 rule THIRD
      support point), 23 (v=3). Descending induction above m; single
      crossings below. NumL25 >= 0 <=> [4, e_num(v)]. Zero fronts: v=2
      ADVANCES to {0,1,2,3,4} (first 5-level instance), v=3 ADVANCES to
      {0,1,2} (after its {0,1} lifetime of 4); both seed single crossings
      from equality at t=4.
  (c) Assembly: chain R(t) = C(N-25,t-1)/D*(t,v) non-decreasing from
      t0(v) = max(e+1, nb_H) via H25(t,v) = (tv-24)t^24 - (t+1)(t+2)^24 >= 0;
      base C > 35 D* at t0 => NOT beyond; window scanned. below <=> [4,e(v)].
  (d) Lead structure: A26(v) = A_a(v), a=25 in the K8303 general ladder lead
      lemma (v^{a-2} coefficient a-7 = 18); hardcoded table cross-checked
      against build_NumL_a(25).

Gates: G1 engine regression; G2 Pascal identity + closed form (hardcoded ==
constructor) + D^26 constant + t^26 lead + t^0 zero; G3 U25-up (v >= 4,
with the d_0(4)=0 and d_0(5)=0 equality-seed exceptions); G4 U25-down (v in [2,3], v=2
advances to the 5-level front k_lo=5, 6-level branch kept for L(26)+) + chain
H25; G5 assembly + phase-boundary contrast; G6 lead structure (A26 sign
grid, closed values A_a(2), A_a(3), v^{a-1}=0, v^{a-2} = a-7 = 18).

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

DEFS = (1, 25)

def V_raw(t, w):
    """Raw 3-base-level closed form of V(L25)."""
    N = t * (w - 1)
    return (36 + 4 * C(N - 4, t) + 2 * (t - 1) * C(N - 4, t - 1)
            - 2 * C(N - 1, t) - (t - 25) * C(N - 1, t - 1)
            - 2 * C(N - 25, t) - (t - 1) * C(N - 25, t - 1))

# ------------------------------------------------ L(25) machinery ----------
NUML25_TPOLY = [
    [0],  # t^0
    [15511210043330985984000000, 0],  # t^1
    [-59190128811701203599360000, -58317519645638370754560000, 0],  # t^2
    [100480171548351161548800000, 193956584929741330808832000, 98709481337015935217664000, 0],  # t^3
    [-102339530601744675672576000, -296165196008930025611366400, -287024421248486732866867200, -101134879543202282958643200, 0],  # t^4
    [70874145319837672677196800, 274041986282285969925531648, 395480819443288913828923392, 257639991748291516402188288, 70886672162227775049633792, 0],  # t^5
    [-35770355645907606826362624, -173238625458392018776245504, -333387260230360406938776576, -320679246423000954939922944, -158506006000357636461017856, -36340807590861024167760384, 0],  # t^6
    [13746468217967926978680000, 80015332648055696925200640, 192778498830060426104191296, 246518742498570842131200384, 178200469087082665526765376, 71459677707090603065429760, 14207911270495608199082112, 0],  # t^7
    [-4144457803247115877036800, -28175301911490698831334336, -81589156477595594648236800, -130457499242293232371114560, -124886832518465868625983360, -72502955884478434379964480, -24612818984558229122776512, -4357121800480517089773696, 0],  # t^8
    [1001369304512841374110000, 7785440333161703289490336, 26337074401236967764130112, 50591621357151118280037568, 60446685002393458654275488, 46266721246780323215312512, 22504495140891908960911424, 6659804444927572291790080, 1069116862264828117225632, 0],  # t^9
    [-196928100451110820242880, -1723070144347057045336368, -6668105064698934971339264, -14961720721300651350780512, -21456150028207782561770208, -20449663890897173014774720, -13050876840962391392267488, -5477007325631554395298464, -1443408142628397889368528, -212922882676154414317824, 0],  # t^10
    [31882014375298512782500, 309983276108201835842560, 1350429070955049557397396, 3466447367235102007497128, 5803978525837743725601928, 6630909140569539744728096, 5255190363533038145305480, 2878887108448352350233776, 1065050571534307736827348, 254033020124137812994704, 34775492500364198741112, 0],  # t^11
    [-4284218746244111474800, -45814667793978614922996, -221846797656467567655024, -641136698306201839858196, -1227820426551853301698424, -1636536802319341158156936, -1552199221934822091785056, -1052760118862164545077224, -505719059181051124353696, -167656291748231874638724, -36652805365892413094532, -4691589520275229642056, 0],  # t^12
    [480544558742733545125, 5604380557947198436906, 29855249128076348210106, 95917088954978518036172, 206791063657897016513411, 315116890545181229791566, 348330234101034897450444, 282191294590622728321992, 167274575332725072610587, 71617849109741224503526, 21552412067533380670426, 4362888091966136861424, 525283567516498529742, 0],  # t^13
    [-45145946926994481865, -570144381034848857448, -3313051711371453893256, -11711495295359036529446, -28068790605849729648657, -48139217020710669553578, -60796042298615592484488, -57328038280662044907420, -40500810497338430644539, -21320812183497407666332, -8240589664199648325888, -2274603103104099567390, -429969942674421736860, -48925775403598308474, 0],  # t^14
    [3557372853474553750, 48354552994920268180, 304317949890850663796, 1173606569166576260352, 3094966700485456495426, 5899794631790833875920, 8382052800087019551680, 9022143790728716761932, 7407526511082717992154, 4635898183368236578612, 2194589111575138516420, 773615470907646512600, 197538045330585518286, 35120877635712804208, 3791824202299507542, 0],  # t^15
    [-234961569422786050, -3419635411558317396, -23167167044566000448, -96776198322747139588, -278440565179401307956, -583972849597373826590, -921875445397697692902, -1115543807393926153386, -1044302724862358433186, -758152891329044191552, -425461192864553986140, -182920824428386027256, -59303356354242870688, -14108667269317127598, -2374385870064563052, -244030802188526406, 0],  # t^16
    [12972753318542875, 201240667086644086, 1459930680838126230, 6565631359718039872, 20462641737761634894, 46819280315696291312, 81298182600446930118, 109256732757099733520, 114886634358156413324, 94966230185959548988, 61687485622180898194, 31337550346656441888, 12333436112997009010, 3702730705181350752, 825766875660411794, 132323943749216988, 12982539620191512, 0],  # t^17
    [-595667304367135, -9809628959050008, -75858884253788868, -365351607202565098, -1225922400250142174, -3038276239695136104, -5754480788875166712, -8503187347358357654, -9923396073666737376, -9203670261587441068, -6795305488920771108, -3985349650148565270, -1846234392600832234, -669307265226764528, -187123785331578144, -39327941916857514, -6035614094689272, -566663731831044, 0],  # t^18
    [22563937825000, 393089315205400, 3227278488401436, 16569385420506136, 59543203719829360, 158871415342046520, 325880948906554160, 525070704741302408, 673380311844391008, 692505106553780520, 572869600467776040, 381061109397316920, 203144320539139408, 86283642658676008, 28948042083491760, 7571119865386520, 1506748636231160, 222838164484032, 20063338200132, 0],  # t^19
    [-696829576300, -12801418230876, -111185229133632, -606076541683516, -2321807674487220, -6634303006576980, -14648648167303388, -25554579689346996, -35717739554409588, -40334064947670780, -36952245337438860, -27489178951296348, -16574540656069396, -8067846157380828, -3152595760583700, -981802441133180, -241050326976336, -45629073031032, -6550870158252, -566691697236, 0],  # t^20
    [17247104875, 333173289526, 3051557195414, 17597703958268, 71575758673251, 218014993305606, 515449235723688, 967684845804432, 1463766420586134, 1800241543120748, 1809086930278628, 1488009544309288, 1000889643976222, 548949909544764, 244449356424168, 87957024534288, 25447991216991, 5877947879454, 1063135793398, 149638370392, 12458519262, 0],  # t^21
    [-333685495, -6760830648, -65113717760, -395977957578, -1703838495681, -5509768664778, -13884322825632, -27903700630920, -45404433005814, -60394953122168, -66034757281584, -59487718958668, -44140466580210, -26912163431244, -13429522427568, -5460919322664, -1803540206307, -483356260800, -105047573008, -18251771706, -2558375484, -205322274, 0],  # t^22
    [4858750, 103011220, 1040534076, 6653791200, 30190904030, 103275079880, 276253603080, 591600000204, 1030101167100, 1473034742840, 1740289981640, 1703343161520, 1381250317356, 925832471200, 510800623840, 230733977640, 84923615430, 25439440404, 6242527900, 1270731280, 213864630, 30787296, 2385102, 0],  # t^23
    [-50050, -1107996, -11710896, -78539340, -374701880, -1351495110, -3823595454, -8689615914, -16116117300, -24645830240, -31274009880, -33029085936, -29037697416, -21198819460, -12787175940, -6326620380, -2544812994, -825663924, -216039880, -46548180, -8680560, -1445766, -232452, -17406, 0],  # t^24
    [325, 7498, 82746, 580632, 2905044, 11016012, 32855942, 78952904, 155330073, 252857966, 342817988, 388328688, 367584336, 289932552, 189377484, 101390992, 43808167, 14930694, 3885538, 741496, 103068, 13548, 2766, 828, 60, 0],  # t^25
    [-1, -24, -276, -2022, -10584, -42084, -131936, -334134, -694773, -1198976, -1728696, -2089164, -2116296, -1790712, -1255824, -719644, -328491, -113544, -26068, -1806, 1344, 636, 144, 18, 0],  # t^26
]

A26_CS = [-1, -24, -276, -2022, -10584, -42084, -131936, -334134, -694773, -1198976, -1728696, -2089164, -2116296, -1790712, -1255824, -719644, -328491, -113544, -26068, -1806, 1344, 636, 144, 18, 0]   # v^0..v^24 (v^24 coeff 0)

def A26(v):
    return (18*v**23 + 144*v**22 + 636*v**21 + 1344*v**20 - 1806*v**19 - 26068*v**18 -
            113544*v**17 - 328491*v**16 - 719644*v**15 - 1255824*v**14 -
            1790712*v**13 - 2116296*v**12 - 2089164*v**11 - 1728696*v**10 -
            1198976*v**9 - 694773*v**8 - 334134*v**7 - 131936*v**6 -
            42084*v**5 - 10584*v**4 - 2022*v**3 - 276*v**2 - 24*v - 1)

def pval(cs, x):
    r = 0
    for c in reversed(cs):
        r = r * x + c
    return r

def NumL25(t, v):
    r = 0
    for k in range(26, -1, -1):
        r = r * t + pval(NUML25_TPOLY[k], v)
    return r

def Dstar(t, v):
    p = t
    for i in range(24):
        p *= (t * v - i)
    return p

def dNum(t, v, k):
    """D^k NumL25 at t via binomial sum (k <= 26)."""
    s = 0
    for j in range(k + 1):
        if (k - j) % 2 == 0:
            s += comb(k, j) * NumL25(t + j, v)
        else:
            s -= comb(k, j) * NumL25(t + j, v)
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

# D_K_CS[k] = d_k(v) = D^k NumL25(4, v) as v-polynomial, k = 0..26.
def _build_dk():
    cs = list(NUML25_TPOLY)
    res = []
    for k in range(27):
        val = [0]
        for j, c in enumerate(cs):
            if any(x != 0 for x in c):
                val = vadd(val, vscale(c, 4**j))
        res.append(val)
        cs = tpoly_delta(cs)
    return res
D_K_CS = _build_dk()

E_TABLE = {2: 56, 3: 150}
M_TABLE = {2: 20, 3: 23}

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

# below(t, v) via the Pascal form: V >= 1 <=> C*Num + 35 D* >= 0
def below_fast(t, v):
    N = t * (v + 1)
    return C(N - 25, t - 1) * NumL25(t, v) + 35 * Dstar(t, v) >= 0

# H25(t, v) = (tv-24)t^24 - (t+1)(t+2)^24 as t-poly at fixed v (ascending)
def H25_cs(v):
    h = [0]*26
    b24 = [comb(24, j) * 2**(24 - j) for j in range(25)]   # (t+2)^24
    for j in range(25):
        h[j + 1] += b24[j]
        h[j] += b24[j]
    cs = [0]*26
    cs[25] += v
    cs[24] += -24
    for j in range(26):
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
    for t in range(4, 37):
        for w in range(4, 26):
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

@gate("G2_lemma_P_L25")
def g2():
    # hardcoded table == independent constructor (build_NumL_a(25), K8303 G6)
    built = build_NumL_a(25)
    assert len(built) == len(NUML25_TPOLY), (len(built), len(NUML25_TPOLY))
    for k in range(len(NUML25_TPOLY)):
        assert built[k] == NUML25_TPOLY[k], (k, built[k], NUML25_TPOLY[k])
        CHECKS[0] += 1
    # Pascal identity on grid
    for t in range(25, 41):
        for w in range(4, 16):
            v = w - 2
            N = t * (w - 1)
            V = V_raw(t, w)
            Ds = Dstar(t, v)
            assert Ds > 0, (t, w)
            n = N - 25
            assert n - t + 1 == t * v - 24, (t, w)
            lhs = V * Ds
            rhs = C(n, t - 1) * NumL25(t, v) + 36 * Ds
            assert lhs == rhs, (t, w)
            CHECKS[0] += 2
    # t^26 lead: A26(v) and its structural form
    for v in range(1, 15):
        assert pval(NUML25_TPOLY[26], v) == A26(v), v
        assert A26(v) == 2*v**3*(v+1)**21 - (v+1)**24 - v**24, v
        CHECKS[0] += 2
    # D^26 constant
    for v in range(1, 15):
        assert dNum(4, v, 26) == 403291461126605635584000000 * A26(v), v
        assert dNum(9, v, 26) == dNum(4, v, 26), v
        CHECKS[0] += 2
    # t^0 coefficient zero
    for v in range(2, 5):
        assert NumL25(0, v) == 0, v
        CHECKS[0] += 1

@gate("G3_lemma_U25up_never_exit")
def g3():
    # d_k identities: symbolic v-polys match binomial-sum evaluation
    for k in range(0, 27):
        for v in range(2, 41):
            assert pval(D_K_CS[k], v) == dNum(4, v, k), (k, v)
            CHECKS[0] += 1
    # universal positivity for v >= 4 (sound dominance bound + grid); d_0
    # EXCEPTION at a=25: the equality seed WIDENS to TWO never-exit values
    # for the first time — d_0(4) = 0 EXACTLY at v=4 (fifth instance) AND
    # at v=5 (FIRST v=5 instance; Num(4,4) = Num(4,5) = 0) — d_0 positivity
    # starts from v = 6
    assert pval(D_K_CS[0], 4) == 0, "d0(4) must be 0 (v=4 equality seed)"
    assert pval(D_K_CS[0], 5) == 0, "d0(5) must be 0 (v=5 equality seed, first widening)"
    CHECKS[0] += 2
    nb = positive_forall_ge(D_K_CS[0], 6)
    BOUNDS["up_d0_nb"] = nb
    assert nb <= 4000, (0, nb)
    CHECKS[0] += 1
    for k in range(1, 27):
        nb = positive_forall_ge(D_K_CS[k], 4)
        BOUNDS[f"up_d{k}_nb"] = nb
        assert nb <= 4000, (k, nb)
        CHECKS[0] += 1
    # D^26 > 0 for v >= 4
    nbA = positive_forall_ge(A26_CS, 4)
    BOUNDS["up_A26_nb"] = nbA
    # direct grid corroboration far beyond nb
    for v in range(4, 2001):
        assert A26(v) > 0, v
        CHECKS[0] += 1
    assert pval(D_K_CS[0], 4) == 0
    assert pval(D_K_CS[0], 5) == 0
    for v in range(6, 2001):
        assert pval(D_K_CS[0], v) > 0, (0, v)
        CHECKS[0] += 1
    for k in range(1, 27):
        for v in range(4, 2001):
            assert pval(D_K_CS[k], v) > 0, (k, v)
            CHECKS[0] += 1
    # step identity D^k(t+1) = D^k(t) + D^{k+1}(t)
    for k in range(0, 26):
        for v in range(4, 25):
            for t in range(4, 30):
                assert dNum(t + 1, v, k) == dNum(t, v, k) + dNum(t, v, k + 1), (k, v, t)
                CHECKS[0] += 1
    # ascending corroboration: Num non-negative and increasing on [4, 300]
    # (v=4 AND v=5 seed from EXACT EQUALITY Num(4,4) = Num(4,5) = 0 — the
    # equality seed widens to two never-exit values for the first time;
    # strictly increasing from t=5)
    for v in range(4, 41):
        prev = NumL25(4, v)
        if v in (4, 5):
            assert prev == 0, v
        else:
            assert prev > 0, v
        for t in range(5, 301):
            cur = NumL25(t, v)
            assert cur > prev, (v, t)
            prev = cur
        CHECKS[0] += 1
    # V-level: V >= 35 on a grid
    for v in range(4, 26):
        w = v + 2
        for t in range(4, 81):
            assert V_raw(t, w) >= 36, (v, t)
            CHECKS[0] += 1
    # engine end-to-end
    for v in range(4, 21):
        w = v + 2
        for t in (4, 10, 50, 100):
            rows = profile_of(DEFS, t, w)
            assert B_of(rows, t) is not None and B_of(rows, t) < phi5(t, w), (v, t)
            CHECKS[0] += 1

@gate("G4_lemma_U25down_finite_classes")
def g4():
    for v in range(2, 4):
        e = E_TABLE[v]
        m = M_TABLE[v]
        BOUNDS[f"v{v}_m"] = m
        # (1) m(v) structure (zero fronts at a=25: v=2 ADVANCES to the
        # 5-level front {0,1,2,3,4} (lifetime-3 advance rule CONFIRMED, the
        # fourth every-3 advance); v=3 ADVANCES to {0,1,2} (its {0,1} lived
        # 4 instances a=21..24 — v=3 front lifetime 4 > v=2's 3); Num(4,v)
        # = 0 for both seeds the single crossing Num >= 0 on [4, e] from
        # equality at t=4)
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
        for k in range(m + 1, 27):
            assert dNum(4, v, k) < 0, (v, k)
            CHECKS[0] += 1
        assert A26(v) < 0, v
        CHECKS[0] += 1
        # (2) D^k < 0 on [4, 400] for k > m (descending induction corroboration)
        for k in range(m + 1, 27):
            for t in range(4, 401):
                assert dNum(t, v, k) < 0, (v, k, t)
                CHECKS[0] += 1
        # (3) tail dominations
        cs_t = [pval(NUML25_TPOLY[k], v) for k in range(27)]
        nb_num = nb_per_term(cs_t, False)
        BOUNDS[f"v{v}_nbNum"] = nb_num
        assert nb_num <= 500000, (v, nb_num)
        cs_m = list(NUML25_TPOLY)
        for _ in range(m):
            cs_m = tpoly_delta(cs_m)
        cs_m_v = [pval(c, v) for c in cs_m]
        nb_m = nb_per_term(cs_m_v, False)
        BOUNDS[f"v{v}_nbDm"] = nb_m
        assert nb_m <= 500000, (v, nb_m)
        # (4) single crossings: Num >= 0 exactly on [4, e]; D^m + then -
        states = [1 if NumL25(t, v) >= 0 else 0 for t in range(4, nb_num + 1)]
        trans = [i for i in range(1, len(states)) if states[i] != states[i - 1]]
        assert len(trans) == 1 and states[0] == 1, (v, trans)
        assert trans[0] + 4 - 1 == e, (v, trans, e)
        assert NumL25(e, v) >= 0 and NumL25(e + 1, v) < 0, (v, e)
        CHECKS[0] += 4
        stm = [1 if tpoly_at(cs_m, t, v) >= 0 else 0 for t in range(4, nb_m + 1)]
        transm = [i for i in range(1, len(stm)) if stm[i] != stm[i - 1]]
        assert len(transm) == 1 and stm[0] == 1, (v, "Dm", transm)
        CHECKS[0] += 1
        # intermediate D^k (k < m) single crossing
        cs_k = list(NUML25_TPOLY)
        for k in range(0, m):
            stk = [1 if tpoly_at(cs_k, t, v) >= 0 else 0
                   for t in range(4, min(nb_num, 4000) + 1)]
            trk = [i for i in range(1, len(stk)) if stk[i] != stk[i - 1]]
            assert len(trk) == 1 and stk[0] == 1, (v, k, trk)
            CHECKS[0] += 1
            cs_k = tpoly_delta(cs_k)
        # (5) chain: H25 >= 0 for t >= nb_H; t0 = max(e+1, nb_H); C > 34 D* at t0
        hcs = H25_cs(v)
        nb_h = nb_per_term(hcs, True)
        BOUNDS[f"v{v}_nbH"] = nb_h
        t0 = max(e + 1, nb_h)
        n0 = t0 * (v + 1) - 25
        assert C(n0, t0 - 1) > 35 * Dstar(t0, v), (v, t0)
        BOUNDS[f"v{v}_t0"] = t0
        CHECKS[0] += 1
        # ratio step identities on a grid
        for t in range(t0, t0 + 40):
            n = t * (v + 1) - 25
            assert C(n + v + 1, t) >= C(n, t), (v, t)
            assert C(n, t) * t == C(n, t - 1) * (t * v - 24), (v, t)
            assert Dstar(t + 1, v) * t**25 <= Dstar(t, v) * (t + 1) * (t + 2)**24, (v, t)
            assert (t * v - 24) * t**24 >= (t + 1) * (t + 2)**24, (v, t)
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
        assert E_TABLE[v] == {2: 56, 3: 150}[v]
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
    # phase-boundary contrast: v=3 exits at 143; v=4 never exits
    assert below_fast(150, 3) and not below_fast(151, 3)
    CHECKS[0] += 2
    for t in (151, 1510, 15100):
        assert NumL25(t, 4) > 0, t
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
    (Same constructor as K8303 G6 / K8305-K8321 G2; independence check for a=25.)"""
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
    # A26 = A_a with a=25: structural form already asserted in G2; here the
    # v*(25) = 4 observation grid and the universal small-v closed values.
    for v in range(2, 4):
        assert A26(v) < 0, v
        CHECKS[0] += 1
    for v in range(4, 2001):
        assert A26(v) > 0, v
        CHECKS[0] += 1
    # universal closed values (general ladder lead lemma, K8303):
    # A_a(2) = -11*3^{a-4} - 2^{a-1}, A_a(3) = -10*4^{a-4} - 3^{a-1}
    assert A26(2) == -11 * 3**21 - 2**24, A26(2)
    assert A26(3) == -10 * 4**21 - 3**24, A26(3)
    CHECKS[0] += 2
    # v^{a-1} coefficient 0 and v^{a-2} coefficient a-7 (a=25: v^24 -> 0, v^23 -> 18)
    assert A26_CS[24] == 0 and A26_CS[23] == 18, A26_CS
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
