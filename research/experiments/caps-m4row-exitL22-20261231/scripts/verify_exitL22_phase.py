#!/usr/bin/env python3
"""verify_exitL22_phase.py — CAPS cross-divisor m=4 row L(22)=(22,1), d=2 side:
the fifteenth finite-v PHASE-TRANSITION EXIT theorem EXITL22-P. L(22) exits
for v in [2,3] with e(v) = 49, 130 and NEVER EXITS for v >= 4 (below-Phi(5)
for every t >= 4). Fifteenth instance; the boundary REPEATS at v=4 for the
fourth time — the 2-element finite class is maintained four times in a row
(support 15 instances, a=8..22). NINTH CONSECUTIVE VSTAR-A HIT (v_A(a) = 4
for all a >= 18, K8310). TWO NEW PHENOMENA AT a=22: (i) THE v=2 ZERO FRONT
ADVANCES to {0,1,2,3} — THE FIRST 4-LEVEL FRONT (d_0(4,2) = d_1(4,2) =
d_2(4,2) = d_3(4,2) = 0); the {0,1,2} lifetime was exactly 3 (a=19..21),
"advance at lifetime 3" now FOUR consecutive. (ii) m(2) STALLS at 17 — THE
m(2) = a-4 RULE DIES AT a=22: a-4 = 18 but d_17(4,2) = +2.33e34 > 0 and
d_18(4,2) = -9.27e32 < 0 (m(2) sequence 8, 9, 10, 11, 12, 13, 14, 15, 16,
17, 17 for a=12..22 — the stall mirrors m(3) at a=17..18; the a-4 rule had
ten support points a=12..21, grade: observation). e(2) = 49 — CLEAN +3, the
46+3 = 49 prediction HOLDS (glitches stay a = 12, 15, 17, 19, 21; a=22
passes through). v=3 KEEPS {0,1} (second instance); v=4 KEEPS the equality
seed d_0(4,4) = 0 (second instance). Num(4,2) = Num(4,3) = 0 seeds both
finite single crossings from equality at t=4. m(3) = 20 = a-2 (sequence 10,
11, 13, 14, 15, 16, 16, 17, 18, 19, 20). e(3) = 130 (previous 123, +7).
A23(3) = -697655120563 < 0 < A23(4) = +7046045285771 (sign flip stays at
v=4). Degenerate region tv <= 20 grows to TWELVE points: (4,2),(4,3),(4,4),
(5,2),(5,3),(5,4),(6,2),(6,3),(7,2),(8,2),(9,2),(10,2).

THEOREM EXITL22-P (universal, hand proof + machine corroboration).
For q >= 4 (t = q-1 >= 4), w >= 4 (v = w-2 >= 2), N = t(w-1):
    V(L22) = 33 + 4C(N-4,t) + 2(t-1)C(N-4,t-1) - 2C(N-1,t) - (t-22)C(N-1,t-1)
             - 2C(N-22,t) - (t-1)C(N-22,t-1)            (raw, 3 base levels)
    V*D* = C(N-22,t-1)*NumL22 + 33*D*,  D* = t(tv)(tv-1)...(tv-20) > 0
    NumL22 = A23(v) t^23 + ... (degree 23 in t; closed form below)
    A23(v) = 2v^3(v+1)^18 - (v+1)^21 - v^21
           = 15v^20 + 96v^19 + 302v^18 + 135v^17 - 3213v^16 - 17136v^15
             - 52632v^14 - 115974v^13 - 196690v^12 - 265200v^11 - 289068v^10
             - 256802v^9 - 186354v^8 - 110160v^7 - 52632v^6 - 20043v^5
             - 5949v^4 - 1328v^3 - 210v^2 - 21v - 1
    A23 < 0 for v in [2,3], A23 > 0 for v >= 4.  D^23 NumL22 = 23!*A23(v).

  (a) Lemma U22-up (v >= 4): d_k(v) := D^k NumL22(4,v) > 0 for k = 1..23
      and d_0(4,v) >= 0 with equality ONLY at v=4 (Num(4,4) = 0, second
      equality-seed instance in the never-exit class); D^23 = 23!*A23(v) > 0.
      Ascending induction => NumL22 non-negative and strictly increasing
      from t=5 => V >= 33 => below for ALL t >= 4. NEVER EXIT.
  (b) Lemma U22-down (v in [2,3]): m(v) = 17 (v=2, STALLED — the a-4 rule
      dies), 20 (v=3). Descending induction above m; single crossings below.
      NumL22 >= 0 <=> [4, e_num(v)]. Zero fronts: v=2 ADVANCES to {0,1,2,3}
      (FIRST 4-LEVEL FRONT), v=3 KEEPS {0,1} (second instance); both seed
      single crossings from equality at t=4.
  (c) Assembly: chain R(t) = C(N-22,t-1)/D*(t,v) non-decreasing from
      t0(v) = max(e+1, nb_H) via H22(t,v) = (tv-21)t^21 - (t+1)(t+2)^21 >= 0;
      base C > 32 D* at t0 => NOT beyond; window scanned. below <=> [4,e(v)].
  (d) Lead structure: A23(v) = A_a(v), a=22 in the K8303 general ladder lead
      lemma (v^{a-2} coefficient a-7 = 15); hardcoded table cross-checked
      against build_NumL_a(22).

Gates: G1 engine regression; G2 Pascal identity + closed form (hardcoded ==
constructor) + D^23 constant + t^23 lead + t^0 zero; G3 U22-up (v >= 4,
with the d_0(4)=0 equality-seed exception); G4 U22-down (v in [2,3], v=2
front advance to k_lo=4) + chain H22; G5 assembly + phase-boundary contrast;
G6 lead structure (A23 sign grid, closed values A_a(2), A_a(3), v^{a-1}=0,
v^{a-2} = a-7 = 15).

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

DEFS = (1, 22)

def V_raw(t, w):
    """Raw 3-base-level closed form of V(L22)."""
    N = t * (w - 1)
    return (33 + 4 * C(N - 4, t) + 2 * (t - 1) * C(N - 4, t - 1)
            - 2 * C(N - 1, t) - (t - 22) * C(N - 1, t - 1)
            - 2 * C(N - 22, t) - (t - 1) * C(N - 22, t - 1))

# ------------------------------------------------ L(22) machinery ----------
NUML22_TPOLY = [
    [0],  # t^0
    [-1124000727777607680000, 0],  # t^1
    [4148476779335454720000, 4063580823358586880000, 0],  # t^2
    [-6756146673770930688000, -12946696179972033024000, -6572739275212045824000, 0],  # t^3
    [6548684852703068697600, 18827001808056780134400, 18098565372541954713600, 6393485860708745318400, 0],  # t^4
    [-4280722865357147142912, -16454553522378629264640, -23551160472792689264640, -15221655244615877683200, -4223752873434811457280, 0],  # t^5
    [2021687376910682741568, 9738205813243335932928, 18598725898288993301184, 17720231986757758127616, 8699677702867830170304, 2024094822042995821440, 0],  # t^6
    [-720308216440924653696, -4171210644980397891072, -9979399085906047729824, -12643595231320599530016, -9045691706623068659904, -3609907115269404063168, -732755317090333891776, 0],  # t^7
    [199321978221066137360, 1348253227927342817184, 3878625781317077319184, 6147642298770380577760, 5822042746603147530480, 3343984692710518097120, 1132636242262610020304, 205842505901831435024, 0],  # t^8
    [-43714229649594412832, -338168479649875219936, -1136782654285830851424, -2165603414619066220960, -2560269192696704854304, -1936065744338921823840, -931686012592965010208, -275941504421540273232, -45701701038182593392, 0],  # t^9
    [7707401101297361068, 67095682603035349936, 258056377004320657092, 574418868324834580240, 815377406631284476648, 767563998204669747600, 483374669330854167896, 200754342275869150832, 53134429914513298140, 8121127961349107184, 0],  # t^10
    [-1103230881185949736, -10670686064583148608, -46202023351316660610, -117679295934227454514, -195087862512634610808, -220158207122320442568, -172009981186478715548, -92878331138677943580, -34022310354556179984, -8181172887024120984, -1164597418600929612, 0],  # t^11
    [129006659818331295, 1372139348607439698, 6603272530516715235, 18937653253288839030, 35916186020009597640, 47294026887593353140, 44206846905136041126, 29498197207193065260, 13950969060284862255, 4582621352248411290, 1014294439528626945, 135412449210956073, 0],  # t^12
    [-12363045847086207, -143375154430870557, -758971993664823939, -2419758432234623493, -5166969463054414548, -7779568934472340512, -8474040400232269590, -6747921816324437658, -3926336632689793335, -1652960336010913293, -493258545369020535, -101566731337068348, -12785576124809904, 0],  # t^13
    [971250460939913, 12193748343485424, 70397896072108306, 246933566107955012, 586174219399841787, 993358642066593946, 1236156741588612558, 1145165444301951072, 792767799725191719, 408539837312302124, 155030270595872958, 42467946141991084, 8209558567811471, 978654453935663, 0],  # t^14
    [-62382416421941, -842716510425889, -5268033222039498, -20156422494241592, -52644264733646443, -99157211160859137, -138801205913761248, -146722823018344716, -117910968977146059, -72031935969970691, -33266232817037506, -11490781496721384, -2914311091499093, -533276180376048, -60412930354248, 0],  # t^15
    [3256091103430, 47081409569452, 316735696706898, 1312405628286492, 3739124692217538, 7747710589573812, 12048859466083154, 14314012432630196, 13104685024107534, 9268094827353076, 5051554621676134, 2109134705615652, 668202093681798, 158026317173292, 27592950578538, 2979365877882, 0],  # t^16
    [-136717357942, -2106317356218, -15168897855210, -67647782470566, -208726627135746, -471735124809702, -806772018122642, -1064049117553422, -1093417559175942, -879074612029042, -552742694765118, -270846864052050, -102852835975734, -30053108432226, -6667765813446, -1120735082088, -115630428096, 0],  # t^17
    [4546047198, 74324920632, 570353693556, 2723078671032, 9043194032040, 22132037875164, 41272697196276, 59826775536528, 68180116446156, 61416764503380, 43771658242884, 24626249704056, 10893253877688, 3773354335716, 1020239819340, 213487263168, 34923493482, 3450529662, 0],  # t^18
    [-116896626, -2020942410, -16458148458, -83732857230, -297695962944, -784087343844, -1582948735704, -2500683205020, -3129266349924, -3121351315368, -2486231979660, -1578889983528, -796440970416, -317869959708, -100266331704, -25084558692, -4975026234, -805267800, -76340364, 0],  # t^19
    [2240315, 40825266, 351568483, 1898223198, 7191354246, 20275217280, 44039549988, 75279915984, 102577847034, 112193829748, 98729206290, 69807594428, 39494040144, 17780182224, 6345833508, 1802340000, 414185331, 78267018, 12934613, 1178621, 0],  # t^20
    [-30107, -576649, -5234187, -29883501, -120141162, -360886914, -838860444, -1542007236, -2271692898, -2701956166, -2601534650, -2024872278, -1267571136, -632938968, -249624396, -77266836, -18969195, -3875337, -703571, -129132, -11328, 0],  # t^21
    [253, 5080, 48462, 291620, 1239605, 3950802, 9781290, 19231488, 30442410, 39095240, 40846988, 34661640, 23735842, 12960460, 5535540, 1796832, 426105, 71568, 9670, 1780, 603, 51, 0],  # t^22
    [-1, -21, -210, -1328, -5949, -20043, -52632, -110160, -186354, -256802, -289068, -265200, -196690, -115974, -52632, -17136, -3213, 135, 302, 96, 15, 0],  # t^23
]
A23_CS = [-1, -21, -210, -1328, -5949, -20043, -52632, -110160, -186354, -256802, -289068, -265200, -196690, -115974, -52632, -17136, -3213, 135, 302, 96, 15, 0]   # v^0..v^21 (v^21 coeff 0)
def A23(v):
    return (15*v**20 + 96*v**19 + 302*v**18 + 135*v**17 - 3213*v**16 - 17136*v**15
            - 52632*v**14 - 115974*v**13 - 196690*v**12 - 265200*v**11 - 289068*v**10
            - 256802*v**9 - 186354*v**8 - 110160*v**7 - 52632*v**6 - 20043*v**5
            - 5949*v**4 - 1328*v**3 - 210*v**2 - 21*v - 1)

def pval(cs, x):
    r = 0
    for c in reversed(cs):
        r = r * x + c
    return r

def NumL22(t, v):
    r = 0
    for k in range(23, -1, -1):
        r = r * t + pval(NUML22_TPOLY[k], v)
    return r

def Dstar(t, v):
    p = t
    for i in range(21):
        p *= (t * v - i)
    return p

def dNum(t, v, k):
    """D^k NumL22 at t via binomial sum (k <= 23)."""
    s = 0
    for j in range(k + 1):
        if (k - j) % 2 == 0:
            s += comb(k, j) * NumL22(t + j, v)
        else:
            s -= comb(k, j) * NumL22(t + j, v)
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

# D_K_CS[k] = d_k(v) = D^k NumL22(4, v) as v-polynomial, k = 0..23.
def _build_dk():
    cs = list(NUML22_TPOLY)
    res = []
    for k in range(24):
        val = [0]
        for j, c in enumerate(cs):
            if any(x != 0 for x in c):
                val = vadd(val, vscale(c, 4**j))
        res.append(val)
        cs = tpoly_delta(cs)
    return res
D_K_CS = _build_dk()

E_TABLE = {2: 49, 3: 130}
M_TABLE = {2: 17, 3: 20}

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

# below(t, v) via the Pascal form: V >= 1 <=> C*Num + 32 D* >= 0
def below_fast(t, v):
    N = t * (v + 1)
    return C(N - 22, t - 1) * NumL22(t, v) + 32 * Dstar(t, v) >= 0

# H22(t, v) = (tv-21)t^21 - (t+1)(t+2)^21 as t-poly at fixed v (ascending)
def H22_cs(v):
    h = [0]*23
    b21 = [comb(21, j) * 2**(21 - j) for j in range(22)]   # (t+2)^21
    for j in range(22):
        h[j + 1] += b21[j]
        h[j] += b21[j]
    cs = [0]*23
    cs[22] += v
    cs[21] += -21
    for j in range(23):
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
    for t in range(4, 36):
        for w in range(4, 25):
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

@gate("G2_lemma_P_L22")
def g2():
    # hardcoded table == independent constructor (build_NumL_a(22), K8303 G6)
    built = build_NumL_a(22)
    assert len(built) == len(NUML22_TPOLY), (len(built), len(NUML22_TPOLY))
    for k in range(len(NUML22_TPOLY)):
        assert built[k] == NUML22_TPOLY[k], (k, built[k], NUML22_TPOLY[k])
        CHECKS[0] += 1
    # Pascal identity on grid
    for t in range(22, 41):
        for w in range(4, 16):
            v = w - 2
            N = t * (w - 1)
            V = V_raw(t, w)
            Ds = Dstar(t, v)
            assert Ds > 0, (t, w)
            n = N - 22
            assert n - t + 1 == t * v - 21, (t, w)
            lhs = V * Ds
            rhs = C(n, t - 1) * NumL22(t, v) + 33 * Ds
            assert lhs == rhs, (t, w)
            CHECKS[0] += 2
    # t^23 lead: A23(v) and its structural form
    for v in range(1, 15):
        assert pval(NUML22_TPOLY[23], v) == A23(v), v
        assert A23(v) == 2*v**3*(v+1)**18 - (v+1)**21 - v**21, v
        CHECKS[0] += 2
    # D^23 constant
    for v in range(1, 15):
        assert dNum(4, v, 23) == 25852016738884976640000 * A23(v), v
        assert dNum(9, v, 23) == dNum(4, v, 23), v
        CHECKS[0] += 2
    # t^0 coefficient zero
    for v in range(2, 5):
        assert NumL22(0, v) == 0, v
        CHECKS[0] += 1

@gate("G3_lemma_U22up_never_exit")
def g3():
    # d_k identities: symbolic v-polys match binomial-sum evaluation
    for k in range(0, 24):
        for v in range(2, 41):
            assert pval(D_K_CS[k], v) == dNum(4, v, k), (k, v)
            CHECKS[0] += 1
    # universal positivity for v >= 4 (sound dominance bound + grid); d_0
    # EXCEPTION at a=22: d_0(4) = 0 EXACTLY (Num(4,4) = 0, second
    # equality-seed instance in the never-exit class) — d_0 positivity
    # starts from v = 5
    assert pval(D_K_CS[0], 4) == 0, "d0(4) must be 0 (v=4 equality seed)"
    CHECKS[0] += 1
    nb = positive_forall_ge(D_K_CS[0], 5)
    BOUNDS["up_d0_nb"] = nb
    assert nb <= 4000, (0, nb)
    CHECKS[0] += 1
    for k in range(1, 24):
        nb = positive_forall_ge(D_K_CS[k], 4)
        BOUNDS[f"up_d{k}_nb"] = nb
        assert nb <= 4000, (k, nb)
        CHECKS[0] += 1
    # D^23 > 0 for v >= 4
    nbA = positive_forall_ge(A23_CS, 4)
    BOUNDS["up_A23_nb"] = nbA
    # direct grid corroboration far beyond nb
    for v in range(4, 2001):
        assert A23(v) > 0, v
        CHECKS[0] += 1
    assert pval(D_K_CS[0], 4) == 0
    for v in range(5, 2001):
        assert pval(D_K_CS[0], v) > 0, (0, v)
        CHECKS[0] += 1
    for k in range(1, 24):
        for v in range(4, 2001):
            assert pval(D_K_CS[k], v) > 0, (k, v)
            CHECKS[0] += 1
    # step identity D^k(t+1) = D^k(t) + D^{k+1}(t)
    for k in range(0, 23):
        for v in range(4, 25):
            for t in range(4, 30):
                assert dNum(t + 1, v, k) == dNum(t, v, k) + dNum(t, v, k + 1), (k, v, t)
                CHECKS[0] += 1
    # ascending corroboration: Num non-negative and increasing on [4, 300]
    # (v=4 seeds from EXACT EQUALITY Num(4,4) = 0 — second equality-seed
    # instance in the never-exit class; strictly increasing from t=5)
    for v in range(4, 41):
        prev = NumL22(4, v)
        if v == 4:
            assert prev == 0, v
        else:
            assert prev > 0, v
        for t in range(5, 301):
            cur = NumL22(t, v)
            assert cur > prev, (v, t)
            prev = cur
        CHECKS[0] += 1
    # V-level: V >= 33 on a grid
    for v in range(4, 26):
        w = v + 2
        for t in range(4, 81):
            assert V_raw(t, w) >= 33, (v, t)
            CHECKS[0] += 1
    # engine end-to-end
    for v in range(4, 21):
        w = v + 2
        for t in (4, 10, 50, 100):
            rows = profile_of(DEFS, t, w)
            assert B_of(rows, t) is not None and B_of(rows, t) < phi5(t, w), (v, t)
            CHECKS[0] += 1

@gate("G4_lemma_U22down_finite_classes")
def g4():
    for v in range(2, 4):
        e = E_TABLE[v]
        m = M_TABLE[v]
        BOUNDS[f"v{v}_m"] = m
        # (1) m(v) structure (zero fronts at a=22: v=2 ADVANCES to {0,1,2,3}
        # (d_0 = d_1 = d_2 = d_3 = 0, FIRST 4-LEVEL FRONT — the {0,1,2}
        # lifetime was exactly 3, "advance at lifetime 3" fourth
        # consecutive); v=3 KEEPS {0,1} (second instance); Num(4,v) = 0
        # for both seeds the single crossing Num >= 0 on [4, e] from
        # equality at t=4)
        assert dNum(4, v, 0) >= 0, (v, 0)
        k_lo = 1
        if dNum(4, v, 0) == 0:
            if dNum(4, v, 1) == 0:
                if dNum(4, v, 2) == 0:
                    if dNum(4, v, 3) == 0:
                        assert v == 2, (v, 3)
                        k_lo = 4
                    else:
                        assert v == 2, (v, 2)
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
        for k in range(m + 1, 24):
            assert dNum(4, v, k) < 0, (v, k)
            CHECKS[0] += 1
        assert A23(v) < 0, v
        CHECKS[0] += 1
        # (2) D^k < 0 on [4, 400] for k > m (descending induction corroboration)
        for k in range(m + 1, 24):
            for t in range(4, 401):
                assert dNum(t, v, k) < 0, (v, k, t)
                CHECKS[0] += 1
        # (3) tail dominations
        cs_t = [pval(NUML22_TPOLY[k], v) for k in range(24)]
        nb_num = nb_per_term(cs_t, False)
        BOUNDS[f"v{v}_nbNum"] = nb_num
        assert nb_num <= 500000, (v, nb_num)
        cs_m = list(NUML22_TPOLY)
        for _ in range(m):
            cs_m = tpoly_delta(cs_m)
        cs_m_v = [pval(c, v) for c in cs_m]
        nb_m = nb_per_term(cs_m_v, False)
        BOUNDS[f"v{v}_nbDm"] = nb_m
        assert nb_m <= 500000, (v, nb_m)
        # (4) single crossings: Num >= 0 exactly on [4, e]; D^m + then -
        states = [1 if NumL22(t, v) >= 0 else 0 for t in range(4, nb_num + 1)]
        trans = [i for i in range(1, len(states)) if states[i] != states[i - 1]]
        assert len(trans) == 1 and states[0] == 1, (v, trans)
        assert trans[0] + 4 - 1 == e, (v, trans, e)
        assert NumL22(e, v) >= 0 and NumL22(e + 1, v) < 0, (v, e)
        CHECKS[0] += 4
        stm = [1 if tpoly_at(cs_m, t, v) >= 0 else 0 for t in range(4, nb_m + 1)]
        transm = [i for i in range(1, len(stm)) if stm[i] != stm[i - 1]]
        assert len(transm) == 1 and stm[0] == 1, (v, "Dm", transm)
        CHECKS[0] += 1
        # intermediate D^k (k < m) single crossing
        cs_k = list(NUML22_TPOLY)
        for k in range(0, m):
            stk = [1 if tpoly_at(cs_k, t, v) >= 0 else 0
                   for t in range(4, min(nb_num, 4000) + 1)]
            trk = [i for i in range(1, len(stk)) if stk[i] != stk[i - 1]]
            assert len(trk) == 1 and stk[0] == 1, (v, k, trk)
            CHECKS[0] += 1
            cs_k = tpoly_delta(cs_k)
        # (5) chain: H22 >= 0 for t >= nb_H; t0 = max(e+1, nb_H); C > 32 D* at t0
        hcs = H22_cs(v)
        nb_h = nb_per_term(hcs, True)
        BOUNDS[f"v{v}_nbH"] = nb_h
        t0 = max(e + 1, nb_h)
        n0 = t0 * (v + 1) - 22
        assert C(n0, t0 - 1) > 32 * Dstar(t0, v), (v, t0)
        BOUNDS[f"v{v}_t0"] = t0
        CHECKS[0] += 1
        # ratio step identities on a grid
        for t in range(t0, t0 + 40):
            n = t * (v + 1) - 22
            assert C(n + v + 1, t) >= C(n, t), (v, t)
            assert C(n, t) * t == C(n, t - 1) * (t * v - 21), (v, t)
            assert Dstar(t + 1, v) * t**22 <= Dstar(t, v) * (t + 1) * (t + 2)**21, (v, t)
            assert (t * v - 21) * t**21 >= (t + 1) * (t + 2)**21, (v, t)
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
        assert E_TABLE[v] == {2: 49, 3: 130}[v]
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
    # phase-boundary contrast: v=3 exits at 130; v=4 never exits
    assert below_fast(130, 3) and not below_fast(131, 3)
    CHECKS[0] += 2
    for t in (131, 1310, 13100):
        assert NumL22(t, 4) > 0, t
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
    (Same constructor as K8303 G6 / K8305-K8318 G2; independence check for a=22.)"""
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
    # A23 = A_a with a=22: structural form already asserted in G2; here the
    # v*(22) = 4 observation grid and the universal small-v closed values.
    for v in range(2, 4):
        assert A23(v) < 0, v
        CHECKS[0] += 1
    for v in range(4, 2001):
        assert A23(v) > 0, v
        CHECKS[0] += 1
    # universal closed values (general ladder lead lemma, K8303):
    # A_a(2) = -11*3^{a-4} - 2^{a-1}, A_a(3) = -10*4^{a-4} - 3^{a-1}
    assert A23(2) == -11 * 3**18 - 2**21, A23(2)
    assert A23(3) == -10 * 4**18 - 3**21, A23(3)
    CHECKS[0] += 2
    # v^{a-1} coefficient 0 and v^{a-2} coefficient a-7 (a=22: v^21 -> 0, v^20 -> 15)
    assert A23_CS[21] == 0 and A23_CS[20] == 15, A23_CS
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
