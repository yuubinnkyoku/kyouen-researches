#!/usr/bin/env python3
"""verify_exitL20_phase.py — CAPS cross-divisor m=4 row L(20)=(20,1), d=2 side:
the thirteenth finite-v PHASE-TRANSITION EXIT theorem EXITL20-P. L(20) exits
for v in [2,3] with e(v) = 44, 116 and NEVER EXITS for v >= 4 (below-Phi(5)
for every t >= 4). Thirteenth instance of the phase transition; the boundary
REPEATS at v=4 for the second time — the 2-element finite class is
MAINTAINED twice in a row (support 13 instances, a=8..20). SEVENTH
CONSECUTIVE VSTAR-A HIT (v_A(a) = 4 for all a >= 18, K8310). e(2) = 44 =
41+3: the increment is the predicted +3 and a=20 PASSES CLEAN — no glitch
(surviving glitches stay a = 12, 15, 17, 19; the e(2) increment law remains
un-predicted, grade: observation). ZERO FRONTS FREEZE AT THE NEW LEVEL:
v=2 KEEPS {0,1,2} (d_0 = d_1 = d_2 = 0, second instance of the 3-level
front); v=3 KEEPS {0} (fourth instance). Num(4,2) = Num(4,3) = 0 seeds both
single crossings from equality at t=4. m(2) = 16 = a-4 (NINTH support
point, a=12..20); m(3) = 18 (sequence 10, 11, 13, 14, 15, 16, 16, 17, 18,
= a-2). m(4) = a stays DEAD: v=4 keeps the all-positive U-up structure
(k = 0..21, third instance). e(3) = 116 (previous 108, +8). A21(3) =
-44111934427 < 0 < A21(4) = +182885764931 (sign flip stays at v=4).

THEOREM EXITL20-P (universal, hand proof + machine corroboration).
For q >= 4 (t = q-1 >= 4), w >= 4 (v = w-2 >= 2), N = t(w-1):
    V(L20) = 31 + 4C(N-4,t) + 2(t-1)C(N-4,t-1) - 2C(N-1,t) - (t-20)C(N-1,t-1)
             - 2C(N-20,t) - (t-1)C(N-20,t-1)            (raw, 3 base levels)
    V*D* = C(N-20,t-1)*NumL20 + 31*D*,  D* = t(tv)(tv-1)...(tv-18) > 0
    NumL20 = A21(v) t^21 + ... (degree 21 in t; closed form below)
    A21(v) = 2v^3(v+1)^16 - (v+1)^19 - v^19
           = 13v^18 + 69v^17 + 151v^16 - 236v^15 - 2892v^14 - 11116v^13
             - 27508v^12 - 49842v^11 - 69498v^10 - 76362v^9 - 66846v^8
             - 46748v^7 - 26012v^6 - 11388v^5 - 3844v^4 - 967v^3
             - 171v^2 - 19v - 1
    A21 < 0 for v in [2,3], A21 > 0 for v >= 4.  D^21 NumL20 = 21!*A21(v).

  (a) Lemma U20-up (v >= 4): d_k(v) := D^k NumL20(4,v) > 0 for k = 0..21
      and D^21 = 21!*A21(v) > 0. Ascending induction => NumL20 increasing and
      positive => V >= 31 => below for ALL t >= 4. NEVER EXIT.
  (b) Lemma U20-down (v in [2,3]): m(v) = 16 (v=2), 18 (v=3).
      Descending induction above m; single crossings below.
      NumL20 >= 0 <=> [4, e_num(v)]. Zero fronts: v=2 keeps {0,1,2}
      (second 3-level instance), v=3 keeps {0} (fourth instance); both seed
      single crossings from equality at t=4.
  (c) Assembly: chain R(t) = C(N-20,t-1)/D*(t,v) non-decreasing from
      t0(v) = max(e+1, nb_H) via H20(t,v) = (tv-19)t^19 - (t+1)(t+2)^19 >= 0;
      base C > 30 D* at t0 => NOT beyond; window scanned. below <=> [4,e(v)].
  (d) Lead structure: A21(v) = A_a(v), a=20 in the K8303 general ladder lead
      lemma (v^{a-2} coefficient a-7 = 13); hardcoded table cross-checked
      against build_NumL_a(20).

Gates: G1 engine regression; G2 Pascal identity + closed form (hardcoded ==
constructor) + D^21 constant + t^21 lead + t^0 zero; G3 U20-up (v >= 4);
G4 U20-down (v in [2,3]) + chain H20; G5 assembly + phase-boundary contrast;
G6 lead structure (A21 sign grid, closed values A_a(2), A_a(3), v^{a-1}=0,
v^{a-2} = a-7 = 13).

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

DEFS = (1, 20)

def V_raw(t, w):
    """Raw 3-base-level closed form of V(L20)."""
    N = t * (w - 1)
    return (31 + 4 * C(N - 4, t) + 2 * (t - 1) * C(N - 4, t - 1)
            - 2 * C(N - 1, t) - (t - 20) * C(N - 1, t - 1)
            - 2 * C(N - 20, t) - (t - 1) * C(N - 20, t - 1))

# ------------------------------------------------ L(20) machinery ----------
NUML20_TPOLY = [
    [0],  # t^0
    [-2432902008176640000, 0],  # t^1
    [8752948036761600000, 8527674800423116800, 0],  # t^2
    [-13803759753640704000, -26283506024399016960, -13305811577355141120, 0],  # t^3
    [12870931245150988800, 36793093677542802432, 35109548031084489216, 12419253011708960256, 0],  # t^4
    [-8037811822645051776, -30740771526725315520, -43677258246087335424, -28019682660060266112, -7825011063960491136, 0],  # t^5
    [3599979517947607200, 17260416958942519200, 32745939890403609504, 30928456193624874432, 15083560065606067296, 3551095252723330368, 0],  # t^6
    [-1206647803780373360, -6956769032113956944, -16542272238191928576, -20784001660839636544, -14725741477647333616, -5847081106661874288, -1207312902031999184, 0],  # t^7
    [311333643161390640, 2096827622186817776, 5997673464002803648, 9432044081582955760, 8843717583628713504, 5027122348983267024, 1697989985961321328, 315429495429563312, 0],  # t^8
    [-63030812099294896, -485485980892806276, -1623063649047732104, -3069147242831179256, -3593403928026157608, -2686140128570709568, -1278865087630603864, -378776654880406120, -64399044523244912, 0],  # t^9
    [10142299865511450, 87901560035473730, 336261437993852878, 743197125637661656, 1045120271138160308, 972379225593013420, 604404391353404460, 248316803465873688, 65942214708524154, 10384240497620756, 0],  # t^10
    [-1307535010540395, -12588879766224203, -54214823455629174, -137134775911118024, -225285386775258498, -251304673440740010, -193631140196181688, -103029380706117684, -37335628500904539, -9042196628863541, -1330246822729253, 0],  # t^11
    [135585182899530, 1435223948243150, 6869245754364422, 19565729158617356, 36778570589325422, 47878476872639556, 44121757603863940, 28960541182116544, 13472594096458926, 4378409079437822, 980344846324129, 135599105674253, 0],  # t^12
    [-11310276995381, -130508586360607, -686998299727051, -2175254091192039, -4604079575074122, -6853875671290934, -7359557774303878, -5759426780649542, -3286148967510409, -1357772260214227, -400887430909823, -83944724280924, -10970281808668, 0],  # t^13
    [756111184500, 9442563626740, 54198598707292, 188785446369312, 444196546304940, 744280101911060, 912946124865060, 830698162735584, 562857792935724, 283274317969500, 105186406957060, 28506938187520, 5641106211624, 699228467284, 0],  # t^14
    [-40171771630, -539641876022, -3353026357504, -12737434243092, -32970906577570, -61397874387850, -84703888764924, -87906005252208, -69054061544754, -41061309567850, -18414585623720, -6197450204452, -1554442998654, -293763798734, -34646427262, 0],  # t^15
    [1672280820, 24037080844, 160680075068, 660852232376, 1865656868712, 3821290899972, 5855558849140, 6826567203456, 6102723819192, 4190540380884, 2205381742564, 886538977688, 271826297288, 63514575516, 11604792654, 1305743134, 0],  # t^16
    [-53327946, -816425578, -5840219850, -25844288626, -78993957602, -176430399054, -297217325314, -384489275170, -385419690942, -300215583954, -181426818430, -84756682374, -30553429270, -8540599466, -1868379702, -335849044, -36134284, 0],  # t^17
    [1256850, 20411530, 155524726, 736530280, 2422163760, 5856060560, 10752545440, 15278500328, 16967519140, 14778784020, 10081605820, 5360974840, 2210991328, 707898240, 178903760, 36754360, 6710726, 691792, 0],  # t^18
    [-20615, -353871, -2860226, -14427980, -50774740, -132051740, -262348128, -405966288, -494482170, -475942610, -361421060, -215162168, -99426548, -35322700, -9674000, -2128560, -409911, -82677, -8181, 0],  # t^19
    [210, 3798, 32446, 173612, 650714, 1810552, 3867544, 6470128, 8570276, 9025172, 7540676, 4956744, 2522468, 968216, 269752, 52336, 7498, 1286, 473, 45, 0],  # t^20
    [-1, -19, -171, -967, -3844, -11388, -26012, -46748, -66846, -76362, -69498, -49842, -27508, -11116, -2892, -236, 151, 69, 13, 0],  # t^21
]
A21_CS = [-1, -19, -171, -967, -3844, -11388, -26012, -46748, -66846, -76362, -69498, -49842, -27508, -11116, -2892, -236, 151, 69, 13, 0]   # v^0..v^19 (v^19 coeff 0)
def A21(v):
    return (13*v**18 + 69*v**17 + 151*v**16 - 236*v**15 - 2892*v**14 - 11116*v**13
            - 27508*v**12 - 49842*v**11 - 69498*v**10 - 76362*v**9 - 66846*v**8
            - 46748*v**7 - 26012*v**6 - 11388*v**5 - 3844*v**4 - 967*v**3
            - 171*v**2 - 19*v - 1)

def pval(cs, x):
    r = 0
    for c in reversed(cs):
        r = r * x + c
    return r

def NumL20(t, v):
    r = 0
    for k in range(21, -1, -1):
        r = r * t + pval(NUML20_TPOLY[k], v)
    return r

def Dstar(t, v):
    p = t
    for i in range(19):
        p *= (t * v - i)
    return p

def dNum(t, v, k):
    """D^k NumL20 at t via binomial sum (k <= 21)."""
    s = 0
    for j in range(k + 1):
        if (k - j) % 2 == 0:
            s += comb(k, j) * NumL20(t + j, v)
        else:
            s -= comb(k, j) * NumL20(t + j, v)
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

# D_K_CS[k] = d_k(v) = D^k NumL20(4, v) as v-polynomial, k = 0..21.
def _build_dk():
    cs = list(NUML20_TPOLY)
    res = []
    for k in range(22):
        val = [0]
        for j, c in enumerate(cs):
            if any(x != 0 for x in c):
                val = vadd(val, vscale(c, 4**j))
        res.append(val)
        cs = tpoly_delta(cs)
    return res
D_K_CS = _build_dk()

E_TABLE = {2: 44, 3: 116}
M_TABLE = {2: 16, 3: 18}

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

# below(t, v) via the Pascal form: V >= 1 <=> C*Num + 30 D* >= 0
def below_fast(t, v):
    N = t * (v + 1)
    return C(N - 20, t - 1) * NumL20(t, v) + 30 * Dstar(t, v) >= 0

# H20(t, v) = (tv-19)t^19 - (t+1)(t+2)^19 as t-poly at fixed v (ascending)
def H20_cs(v):
    h = [0]*21
    b19 = [comb(19, j) * 2**(19 - j) for j in range(20)]   # (t+2)^19
    for j in range(20):
        h[j + 1] += b19[j]
        h[j] += b19[j]
    cs = [0]*21
    cs[20] += v
    cs[19] += -19
    for j in range(21):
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

@gate("G2_lemma_P_L20")
def g2():
    # hardcoded table == independent constructor (build_NumL_a(20), K8303 G6)
    built = build_NumL_a(20)
    assert len(built) == len(NUML20_TPOLY), (len(built), len(NUML20_TPOLY))
    for k in range(len(NUML20_TPOLY)):
        assert built[k] == NUML20_TPOLY[k], (k, built[k], NUML20_TPOLY[k])
        CHECKS[0] += 1
    # Pascal identity on grid
    for t in range(20, 41):
        for w in range(4, 16):
            v = w - 2
            N = t * (w - 1)
            V = V_raw(t, w)
            Ds = Dstar(t, v)
            assert Ds > 0, (t, w)
            n = N - 20
            assert n - t + 1 == t * v - 19, (t, w)
            lhs = V * Ds
            rhs = C(n, t - 1) * NumL20(t, v) + 31 * Ds
            assert lhs == rhs, (t, w)
            CHECKS[0] += 2
    # t^21 lead: A21(v) and its structural form
    for v in range(1, 15):
        assert pval(NUML20_TPOLY[21], v) == A21(v), v
        assert A21(v) == 2*v**3*(v+1)**16 - (v+1)**19 - v**19, v
        CHECKS[0] += 2
    # D^21 constant
    for v in range(1, 15):
        assert dNum(4, v, 21) == 51090942171709440000 * A21(v), v
        assert dNum(9, v, 21) == dNum(4, v, 21), v
        CHECKS[0] += 2
    # t^0 coefficient zero
    for v in range(2, 5):
        assert NumL20(0, v) == 0, v
        CHECKS[0] += 1

@gate("G3_lemma_U20up_never_exit")
def g3():
    # d_k identities: symbolic v-polys match binomial-sum evaluation
    for k in range(0, 22):
        for v in range(2, 41):
            assert pval(D_K_CS[k], v) == dNum(4, v, k), (k, v)
            CHECKS[0] += 1
    # universal positivity for v >= 4 (sound dominance bound + grid [4, nb))
    for k in range(0, 22):
        nb = positive_forall_ge(D_K_CS[k], 4)
        BOUNDS[f"up_d{k}_nb"] = nb
        assert nb <= 4000, (k, nb)
        CHECKS[0] += 1
    # D^21 > 0 for v >= 4
    nbA = positive_forall_ge(A21_CS, 4)
    BOUNDS["up_A21_nb"] = nbA
    # direct grid corroboration far beyond nb
    for v in range(4, 2001):
        assert A21(v) > 0, v
        CHECKS[0] += 1
    for k in range(0, 22):
        for v in range(4, 2001):
            assert pval(D_K_CS[k], v) > 0, (k, v)
            CHECKS[0] += 1
    # step identity D^k(t+1) = D^k(t) + D^{k+1}(t)
    for k in range(0, 21):
        for v in range(4, 25):
            for t in range(4, 30):
                assert dNum(t + 1, v, k) == dNum(t, v, k) + dNum(t, v, k + 1), (k, v, t)
                CHECKS[0] += 1
    # ascending corroboration: Num positive and increasing on [4, 300]
    for v in range(4, 41):
        prev = NumL20(4, v)
        assert prev > 0, v
        for t in range(5, 301):
            cur = NumL20(t, v)
            assert cur > prev, (v, t)
            prev = cur
        CHECKS[0] += 1
    # V-level: V >= 31 on a grid
    for v in range(4, 26):
        w = v + 2
        for t in range(4, 81):
            assert V_raw(t, w) >= 31, (v, t)
            CHECKS[0] += 1
    # engine end-to-end
    for v in range(4, 21):
        w = v + 2
        for t in (4, 10, 50, 100):
            rows = profile_of(DEFS, t, w)
            assert B_of(rows, t) is not None and B_of(rows, t) < phi5(t, w), (v, t)
            CHECKS[0] += 1

@gate("G4_lemma_U20down_finite_classes")
def g4():
    for v in range(2, 4):
        e = E_TABLE[v]
        m = M_TABLE[v]
        BOUNDS[f"v{v}_m"] = m
        # (1) m(v) structure (zero fronts at a=20: v=2 KEEPS {0,1,2}
        # (d_0 = d_1 = d_2 = 0, second instance of the 3-level front);
        # v=3 KEEPS {0} (fourth instance); Num(4,v) = 0 for both seeds
        # the single crossing Num >= 0 on [4, e] from equality at t=4)
        assert dNum(4, v, 0) >= 0, (v, 0)
        k_lo = 1
        if dNum(4, v, 0) == 0:
            if dNum(4, v, 1) == 0:
                if dNum(4, v, 2) == 0:
                    assert v == 2, (v, 2)
                    k_lo = 3
                else:
                    assert v == 2, (v, 1)
                    k_lo = 2
            else:
                assert v in (2, 3), (v, 0)
        CHECKS[0] += 1
        for k in range(k_lo, m + 1):
            assert dNum(4, v, k) > 0, (v, k)
            CHECKS[0] += 1
        for k in range(m + 1, 22):
            assert dNum(4, v, k) < 0, (v, k)
            CHECKS[0] += 1
        assert A21(v) < 0, v
        CHECKS[0] += 1
        # (2) D^k < 0 on [4, 400] for k > m (descending induction corroboration)
        for k in range(m + 1, 22):
            for t in range(4, 401):
                assert dNum(t, v, k) < 0, (v, k, t)
                CHECKS[0] += 1
        # (3) tail dominations
        cs_t = [pval(NUML20_TPOLY[k], v) for k in range(22)]
        nb_num = nb_per_term(cs_t, False)
        BOUNDS[f"v{v}_nbNum"] = nb_num
        assert nb_num <= 500000, (v, nb_num)
        cs_m = list(NUML20_TPOLY)
        for _ in range(m):
            cs_m = tpoly_delta(cs_m)
        cs_m_v = [pval(c, v) for c in cs_m]
        nb_m = nb_per_term(cs_m_v, False)
        BOUNDS[f"v{v}_nbDm"] = nb_m
        assert nb_m <= 500000, (v, nb_m)
        # (4) single crossings: Num >= 0 exactly on [4, e]; D^m + then -
        states = [1 if NumL20(t, v) >= 0 else 0 for t in range(4, nb_num + 1)]
        trans = [i for i in range(1, len(states)) if states[i] != states[i - 1]]
        assert len(trans) == 1 and states[0] == 1, (v, trans)
        assert trans[0] + 4 - 1 == e, (v, trans, e)
        assert NumL20(e, v) >= 0 and NumL20(e + 1, v) < 0, (v, e)
        CHECKS[0] += 4
        stm = [1 if tpoly_at(cs_m, t, v) >= 0 else 0 for t in range(4, nb_m + 1)]
        transm = [i for i in range(1, len(stm)) if stm[i] != stm[i - 1]]
        assert len(transm) == 1 and stm[0] == 1, (v, "Dm", transm)
        CHECKS[0] += 1
        # intermediate D^k (k < m) single crossing
        cs_k = list(NUML20_TPOLY)
        for k in range(0, m):
            stk = [1 if tpoly_at(cs_k, t, v) >= 0 else 0
                   for t in range(4, min(nb_num, 4000) + 1)]
            trk = [i for i in range(1, len(stk)) if stk[i] != stk[i - 1]]
            assert len(trk) == 1 and stk[0] == 1, (v, k, trk)
            CHECKS[0] += 1
            cs_k = tpoly_delta(cs_k)
        # (5) chain: H20 >= 0 for t >= nb_H; t0 = max(e+1, nb_H); C > 30 D* at t0
        hcs = H20_cs(v)
        nb_h = nb_per_term(hcs, True)
        BOUNDS[f"v{v}_nbH"] = nb_h
        t0 = max(e + 1, nb_h)
        n0 = t0 * (v + 1) - 20
        assert C(n0, t0 - 1) > 30 * Dstar(t0, v), (v, t0)
        BOUNDS[f"v{v}_t0"] = t0
        CHECKS[0] += 1
        # ratio step identities on a grid
        for t in range(t0, t0 + 40):
            n = t * (v + 1) - 20
            assert C(n + v + 1, t) >= C(n, t), (v, t)
            assert C(n, t) * t == C(n, t - 1) * (t * v - 19), (v, t)
            assert Dstar(t + 1, v) * t**20 <= Dstar(t, v) * (t + 1) * (t + 2)**19, (v, t)
            assert (t * v - 19) * t**19 >= (t + 1) * (t + 2)**19, (v, t)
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
        assert E_TABLE[v] == {2: 44, 3: 116}[v]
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
    # phase-boundary contrast: v=3 exits at 116; v=4 never exits
    assert below_fast(116, 3) and not below_fast(117, 3)
    CHECKS[0] += 2
    for t in (117, 1170, 11700):
        assert NumL20(t, 4) > 0, t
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
    (Same constructor as K8303 G6 / K8305-K8316 G2; independence check for a=20.)"""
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
    # A21 = A_a with a=20: structural form already asserted in G2; here the
    # v*(20) = 4 observation grid and the universal small-v closed values.
    for v in range(2, 4):
        assert A21(v) < 0, v
        CHECKS[0] += 1
    for v in range(4, 2001):
        assert A21(v) > 0, v
        CHECKS[0] += 1
    # universal closed values (general ladder lead lemma, K8303):
    # A_a(2) = -11*3^{a-4} - 2^{a-1}, A_a(3) = -10*4^{a-4} - 3^{a-1}
    assert A21(2) == -11 * 3**16 - 2**19, A21(2)
    assert A21(3) == -10 * 4**16 - 3**19, A21(3)
    CHECKS[0] += 2
    # v^{a-1} coefficient 0 and v^{a-2} coefficient a-7 (a=20: v^19 -> 0, v^18 -> 13)
    assert A21_CS[19] == 0 and A21_CS[18] == 13, A21_CS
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
