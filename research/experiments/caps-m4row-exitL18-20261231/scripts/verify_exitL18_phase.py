#!/usr/bin/env python3
"""verify_exitL18_phase.py — CAPS cross-divisor m=4 row L(18)=(18,1), d=2 side:
the eleventh finite-v PHASE-TRANSITION EXIT theorem EXITL18-P. L(18) exits
for v in [2,3] with e(v) = 39, 101 and NEVER EXITS for v >= 4 (below-Phi(5)
for every t >= 4). Eleventh instance of the phase transition and the FIRST
SHRINKAGE of the finite class: three values -> TWO (the boundary drops
v=5 -> v=4), exactly as the universal v_A(a) theorem (K8310) predicts for
a=18 — the second plateau (v* = 5 for 12 <= a <= 17) ends in a DROP; v_A
non-increasing with stagnation and drop the only iteration modes. FIFTH
CONSECUTIVE VSTAR-A HIT; v*(a) = v_A(a) support is now 11 instances
(a=8..18). THE m(4) = a LAW DIES: v=4 now has ALL d_k(4) > 0 (k = 0..19,
the U-up structure at v=4 for the first time) — m(4) = a (six support
points a=12..17) is replaced by never-exit; the finite class v=4 is
EXTINCT. e(2) = 39 = 36+3: NO glitch at a=18 even though 18 = 0 mod 3
(the mod-3 glitch law is DOUBLY dead — surviving glitches a = 12, 15, 17
only; grade: observation, refuted). Zero fronts: v=2 KEEPS {0,1} (third
instance) and v=3 KEEPS {0} (second instance); Num(4,2) = Num(4,3) = 0
seeds both single crossings from equality at t=4. m(2) = 14 = a-4
(SEVENTH support point, a=12..18); m(3) = 16 (sequence 10, 11, 13, 14,
15, 16, 16 — stagnates). e(3) = 101 (previous 93, +8); the e(3)/e(2) ratio
101/39 = 2.59 breaks the six-increase run (its meaning changes: e(4) is
now infinite).

THEOREM EXITL18-P (universal, hand proof + machine corroboration).
For q >= 4 (t = q-1 >= 4), w >= 4 (v = w-2 >= 2), N = t(w-1):
    V(L18) = 29 + 4C(N-4,t) + 2(t-1)C(N-4,t-1) - 2C(N-1,t) - (t-18)C(N-1,t-1)
             - 2C(N-18,t) - (t-1)C(N-18,t-1)            (raw, 3 base levels)
    V*D* = C(N-18,t-1)*NumL18 + 29*D*,  D* = t(tv)(tv-1)...(tv-16) > 0
    NumL18 = A19(v) t^19 + ... (degree 19 in t; closed form below)
    A19(v) = 2v^3(v+1)^14 - (v+1)^17 - v^17
           = 11v^16 + 46v^15 + 48v^14 - 378v^13 - 2184v^12 - 6370v^11
             - 12584v^10 - 18304v^9 - 20306v^8 - 17446v^7 - 11648v^6
             - 6006v^5 - 2352v^4 - 678v^3 - 136v^2 - 17v - 1
    A19 < 0 for v in [2,3], A19 > 0 for v >= 4.  D^19 NumL18 = 19!*A19(v).

  (a) Lemma U18-up (v >= 4): d_k(v) := D^k NumL18(4,v) > 0 for k = 0..19
      and D^19 = 19!*A19(v) > 0. Ascending induction => NumL18 increasing and
      positive => V >= 29 => below for ALL t >= 4. NEVER EXIT.
  (b) Lemma U18-down (v in [2,3]): m(v) = 14 (v=2), 16 (v=3).
      Descending induction above m; single crossings below.
      NumL18 >= 0 <=> [4, e_num(v)]. Zero fronts: v=2 keeps {0,1}, v=3
      keeps {0} (both seed single crossings from equality at t=4).
  (c) Assembly: chain R(t) = C(N-18,t-1)/D*(t,v) non-decreasing from
      t0(v) = max(e+1, nb_H) via H18(t,v) = (tv-17)t^17 - (t+1)(t+2)^17 >= 0;
      base C > 28 D* at t0 => NOT beyond; window scanned. below <=> [4,e(v)].
  (d) Lead structure: A19(v) = A_a(v), a=18 in the K8303 general ladder lead
      lemma (v^{a-2} coefficient a-7 = 11); hardcoded table cross-checked
      against build_NumL_a(18).

Gates: G1 engine regression; G2 Pascal identity + closed form (hardcoded ==
constructor) + D^19 constant + t^19 lead + t^0 zero; G3 U18-up (v >= 4);
G4 U18-down (v in [2,3]) + chain H18; G5 assembly + phase-boundary contrast;
G6 lead structure (A19 sign grid, closed values A_a(2), A_a(3), v^{a-1}=0,
v^{a-2} = a-7 = 11).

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

DEFS = (1, 18)

def V_raw(t, w):
    """Raw 3-base-level closed form of V(L18)."""
    N = t * (w - 1)
    return (29 + 4 * C(N - 4, t) + 2 * (t - 1) * C(N - 4, t - 1)
            - 2 * C(N - 1, t) - (t - 18) * C(N - 1, t - 1)
            - 2 * C(N - 18, t) - (t - 1) * C(N - 18, t - 1))

# ------------------------------------------------ L(18) machinery ----------
NUML18_TPOLY = [
    [0],                                                        # t^0
    [-6402373705728000, 0],                                         # t^1
    [22376988058521600, 21643535176704000, 0],                        # t^2
    [-34012249593822720, -64234850832529920, -32374305432046080, 0],          # t^3
    [30321254007719424, 86057462169727488, 81320026956238080, 28782704708128512, 0],  # t^4
    [-17950712280921504, -68220591526806048, -96010371906151104, -60964847936063424, -17145603067555872, 0],  # t^5
    [7551527592063024, 35997313984123520, 67710859771230400, 63211559303914688, 30537697641796208, 7290525275877712, 0],  # t^6
    [-2353125040549984, -13491839290515360, -31832866786923296, -39556528741311184, -27653862976262496, -10897983608609552, -2297449326894176, 0],  # t^7
    [557921681547048, 3737171505584608, 10612133246281840, 16518278552373416, 15279514334825832, 8558730572370160, 2877548638680352, 549193918021840, 0],  # t^8
    [-102417740732658, -784525448859178, -2604542726649084, -4877706795505544, -5636682977159416, -4146137468125380, -1943195492870996, -575087390299136, -101006753786510, 0],  # t^9
    [14710753408923, 126775000446952, 481646577675120, 1054711320008918, 1464664581512132, 1340744074083414, 817779251230942, 330470415353650, 88104316083641, 14399571701515, 0],  # t^10
    [-1661573386473, -15903312830977, -68017413457136, -170499592218384, -276707506047830, -303748235376586, -229402782741132, -119399258074096, -42523565522009, -10398786270158, -1593852985868, 0],  # t^11
    [147560703732, 1552314801960, 7377475457352, 20825425856378, 38681650568418, 49564211576022, 44752539265434, 28658020526850, 12989027183418, 4144410888618, 943713103190, 136416948824, 0],  # t^12
    [-10246937272, -117463955440, -613839520632, -1926075746738, -4028548703608, -5903473547972, -6209791203616, -4734371434364, -2618869447480, -1048493345328, -303457891880, -65235936766, -8931484744, 0],  # t^13
    [549789282, 6818152376, 38838031232, 134033718910, 311621546236, 513972891432, 617469496644, 546838263972, 358089653922, 173130157200, 61781720000, 16368597518, 3370875872, 438566534, 0],  # t^14
    [-22323822, -297660326, -1834724472, -6903307138, -17652895806, -32352544224, -43700989332, -44105419644, -33405935706, -18964647702, -8051755712, -2568417306, -626602522, -125983690, -15618676, 0],  # t^15
    [662796, 9451544, 62646648, 255095638, 711190298, 1433124966, 2149189042, 2434499496, 2094113736, 1365972036, 672315644, 249143622, 70477498, 15848798, 3214618, 380624, 0],  # t^16
    [-13566, -205934, -1459900, -6392958, -19287548, -42360136, -69792996, -87633546, -84351696, -62129496, -34735844, -14573650, -4565652, -1100288, -225148, -50074, -5674, 0],  # t^17
    [171, 2752, 20768, 97268, 315548, 749686, 1345162, 1852864, 1971398, 1616186, 1009294, 469508, 156884, 35882, 5638, 904, 359, 39, 0],  # t^18
    [-1, -17, -136, -678, -2352, -6006, -11648, -17446, -20306, -18304, -12584, -6370, -2184, -378, 48, 46, 11, 0],  # t^19 = A19(v)
]
A19_CS = [-1, -17, -136, -678, -2352, -6006, -11648, -17446, -20306, -18304, -12584, -6370, -2184, -378, 48, 46, 11, 0]   # v^0..v^17 (v^17 coeff 0)

def A19(v):
    return (11*v**16 + 46*v**15 + 48*v**14 - 378*v**13 - 2184*v**12 - 6370*v**11
            - 12584*v**10 - 18304*v**9 - 20306*v**8 - 17446*v**7 - 11648*v**6
            - 6006*v**5 - 2352*v**4 - 678*v**3 - 136*v**2 - 17*v - 1)

def pval(cs, x):
    r = 0
    for c in reversed(cs):
        r = r * x + c
    return r

def NumL18(t, v):
    r = 0
    for k in range(19, -1, -1):
        r = r * t + pval(NUML18_TPOLY[k], v)
    return r

def Dstar(t, v):
    p = t
    for i in range(17):
        p *= (t * v - i)
    return p

def dNum(t, v, k):
    """D^k NumL18 at t via binomial sum (k <= 19)."""
    s = 0
    for j in range(k + 1):
        if (k - j) % 2 == 0:
            s += comb(k, j) * NumL18(t + j, v)
        else:
            s -= comb(k, j) * NumL18(t + j, v)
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

# D_K_CS[k] = d_k(v) = D^k NumL18(4, v) as v-polynomial, k = 0..19.
def _build_dk():
    cs = list(NUML18_TPOLY)
    res = []
    for k in range(20):
        val = [0]
        for j, c in enumerate(cs):
            if any(x != 0 for x in c):
                val = vadd(val, vscale(c, 4**j))
        res.append(val)
        cs = tpoly_delta(cs)
    return res
D_K_CS = _build_dk()

E_TABLE = {2: 39, 3: 101}
M_TABLE = {2: 14, 3: 16}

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

# below(t, v) via the Pascal form: V >= 1 <=> C*Num + 28 D* >= 0
def below_fast(t, v):
    N = t * (v + 1)
    return C(N - 18, t - 1) * NumL18(t, v) + 28 * Dstar(t, v) >= 0

# H18(t, v) = (tv-17)t^17 - (t+1)(t+2)^17 as t-poly at fixed v (ascending)
def H18_cs(v):
    h = [0]*19
    b17 = [comb(17, j) * 2**(17 - j) for j in range(18)]   # (t+2)^17
    for j in range(18):
        h[j + 1] += b17[j]
        h[j] += b17[j]
    cs = [0]*19
    cs[18] += v
    cs[17] += -17
    for j in range(19):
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

@gate("G2_lemma_P_L18")
def g2():
    # hardcoded table == independent constructor (build_NumL_a(18), K8303 G6)
    built = build_NumL_a(18)
    assert len(built) == len(NUML18_TPOLY), (len(built), len(NUML18_TPOLY))
    for k in range(len(NUML18_TPOLY)):
        assert built[k] == NUML18_TPOLY[k], (k, built[k], NUML18_TPOLY[k])
        CHECKS[0] += 1
    # Pascal identity on grid
    for t in range(18, 41):
        for w in range(4, 16):
            v = w - 2
            N = t * (w - 1)
            V = V_raw(t, w)
            Ds = Dstar(t, v)
            assert Ds > 0, (t, w)
            n = N - 18
            assert n - t + 1 == t * v - 17, (t, w)
            lhs = V * Ds
            rhs = C(n, t - 1) * NumL18(t, v) + 29 * Ds
            assert lhs == rhs, (t, w)
            CHECKS[0] += 2
    # t^19 lead: A19(v) and its structural form
    for v in range(1, 15):
        assert pval(NUML18_TPOLY[19], v) == A19(v), v
        assert A19(v) == 2*v**3*(v+1)**14 - (v+1)**17 - v**17, v
        CHECKS[0] += 2
    # D^19 constant
    for v in range(1, 15):
        assert dNum(4, v, 19) == 121645100408832000 * A19(v), v
        assert dNum(9, v, 19) == dNum(4, v, 19), v
        CHECKS[0] += 2
    # t^0 coefficient zero
    for v in range(2, 5):
        assert NumL18(0, v) == 0, v
        CHECKS[0] += 1

@gate("G3_lemma_U18up_never_exit")
def g3():
    # d_k identities: symbolic v-polys match binomial-sum evaluation
    for k in range(0, 20):
        for v in range(2, 41):
            assert pval(D_K_CS[k], v) == dNum(4, v, k), (k, v)
            CHECKS[0] += 1
    # universal positivity for v >= 4 (sound dominance bound + grid [4, nb))
    for k in range(0, 20):
        nb = positive_forall_ge(D_K_CS[k], 4)
        BOUNDS[f"up_d{k}_nb"] = nb
        assert nb <= 4000, (k, nb)
        CHECKS[0] += 1
    # D^19 > 0 for v >= 4
    nbA = positive_forall_ge(A19_CS, 4)
    BOUNDS["up_A19_nb"] = nbA
    # direct grid corroboration far beyond nb
    for v in range(4, 2001):
        assert A19(v) > 0, v
        CHECKS[0] += 1
    for k in range(0, 20):
        for v in range(4, 2001):
            assert pval(D_K_CS[k], v) > 0, (k, v)
            CHECKS[0] += 1
    # step identity D^k(t+1) = D^k(t) + D^{k+1}(t)
    for k in range(0, 19):
        for v in range(4, 25):
            for t in range(4, 30):
                assert dNum(t + 1, v, k) == dNum(t, v, k) + dNum(t, v, k + 1), (k, v, t)
                CHECKS[0] += 1
    # ascending corroboration: Num positive and increasing on [4, 300]
    for v in range(4, 41):
        prev = NumL18(4, v)
        assert prev > 0, v
        for t in range(5, 301):
            cur = NumL18(t, v)
            assert cur > prev, (v, t)
            prev = cur
        CHECKS[0] += 1
    # V-level: V >= 29 on a grid
    for v in range(4, 26):
        w = v + 2
        for t in range(4, 81):
            assert V_raw(t, w) >= 29, (v, t)
            CHECKS[0] += 1
    # engine end-to-end
    for v in range(4, 21):
        w = v + 2
        for t in (4, 10, 50, 100):
            rows = profile_of(DEFS, t, w)
            assert B_of(rows, t) is not None and B_of(rows, t) < phi5(t, w), (v, t)
            CHECKS[0] += 1

@gate("G4_lemma_U18down_finite_classes")
def g4():
    for v in range(2, 4):
        e = E_TABLE[v]
        m = M_TABLE[v]
        BOUNDS[f"v{v}_m"] = m
        # (1) m(v) structure (zero fronts at a=18: v=2 KEEPS {0,1} (third
        # instance) and v=3 KEEPS {0} (second instance) — no advance on
        # either front; Num(4,v) = 0 for both seeds the single crossing
        # Num >= 0 on [4, e] from equality at t=4)
        assert dNum(4, v, 0) >= 0, (v, 0)
        k_lo = 1
        if dNum(4, v, 0) == 0:
            if dNum(4, v, 1) == 0:
                assert v == 2, (v, 1)
                k_lo = 2
            else:
                assert v in (2, 3), (v, 0)
        CHECKS[0] += 1
        for k in range(k_lo, m + 1):
            assert dNum(4, v, k) > 0, (v, k)
            CHECKS[0] += 1
        for k in range(m + 1, 20):
            assert dNum(4, v, k) < 0, (v, k)
            CHECKS[0] += 1
        assert A19(v) < 0, v
        CHECKS[0] += 1
        # (2) D^k < 0 on [4, 400] for k > m (descending induction corroboration)
        for k in range(m + 1, 20):
            for t in range(4, 401):
                assert dNum(t, v, k) < 0, (v, k, t)
                CHECKS[0] += 1
        # (3) tail dominations
        cs_t = [pval(NUML18_TPOLY[k], v) for k in range(20)]
        nb_num = nb_per_term(cs_t, False)
        BOUNDS[f"v{v}_nbNum"] = nb_num
        assert nb_num <= 500000, (v, nb_num)
        cs_m = list(NUML18_TPOLY)
        for _ in range(m):
            cs_m = tpoly_delta(cs_m)
        cs_m_v = [pval(c, v) for c in cs_m]
        nb_m = nb_per_term(cs_m_v, False)
        BOUNDS[f"v{v}_nbDm"] = nb_m
        assert nb_m <= 500000, (v, nb_m)
        # (4) single crossings: Num >= 0 exactly on [4, e]; D^m + then -
        states = [1 if NumL18(t, v) >= 0 else 0 for t in range(4, nb_num + 1)]
        trans = [i for i in range(1, len(states)) if states[i] != states[i - 1]]
        assert len(trans) == 1 and states[0] == 1, (v, trans)
        assert trans[0] + 4 - 1 == e, (v, trans, e)
        assert NumL18(e, v) >= 0 and NumL18(e + 1, v) < 0, (v, e)
        CHECKS[0] += 4
        stm = [1 if tpoly_at(cs_m, t, v) >= 0 else 0 for t in range(4, nb_m + 1)]
        transm = [i for i in range(1, len(stm)) if stm[i] != stm[i - 1]]
        assert len(transm) == 1 and stm[0] == 1, (v, "Dm", transm)
        CHECKS[0] += 1
        # intermediate D^k (k < m) single crossing
        cs_k = list(NUML18_TPOLY)
        for k in range(0, m):
            stk = [1 if tpoly_at(cs_k, t, v) >= 0 else 0
                   for t in range(4, min(nb_num, 4000) + 1)]
            trk = [i for i in range(1, len(stk)) if stk[i] != stk[i - 1]]
            assert len(trk) == 1 and stk[0] == 1, (v, k, trk)
            CHECKS[0] += 1
            cs_k = tpoly_delta(cs_k)
        # (5) chain: H18 >= 0 for t >= nb_H; t0 = max(e+1, nb_H); C > 28 D* at t0
        hcs = H18_cs(v)
        nb_h = nb_per_term(hcs, True)
        BOUNDS[f"v{v}_nbH"] = nb_h
        t0 = max(e + 1, nb_h)
        n0 = t0 * (v + 1) - 18
        assert C(n0, t0 - 1) > 28 * Dstar(t0, v), (v, t0)
        BOUNDS[f"v{v}_t0"] = t0
        CHECKS[0] += 1
        # ratio step identities on a grid
        for t in range(t0, t0 + 40):
            n = t * (v + 1) - 18
            assert C(n + v + 1, t) >= C(n, t), (v, t)
            assert C(n, t) * t == C(n, t - 1) * (t * v - 17), (v, t)
            assert Dstar(t + 1, v) * t**18 <= Dstar(t, v) * (t + 1) * (t + 2)**17, (v, t)
            assert (t * v - 17) * t**17 >= (t + 1) * (t + 2)**17, (v, t)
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
        assert E_TABLE[v] == {2: 39, 3: 101}[v]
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
    # phase-boundary contrast: v=3 exits at 101; v=4 never exits
    assert below_fast(101, 3) and not below_fast(102, 3)
    CHECKS[0] += 2
    for t in (102, 1020, 10200):
        assert NumL18(t, 4) > 0, t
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
    (Same constructor as K8303 G6 / K8305-K8314 G2; independence check for a=18.)"""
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
    # A19 = A_a with a=18: structural form already asserted in G2; here the
    # v*(18) = 4 observation grid and the universal small-v closed values.
    for v in range(2, 4):
        assert A19(v) < 0, v
        CHECKS[0] += 1
    for v in range(4, 2001):
        assert A19(v) > 0, v
        CHECKS[0] += 1
    # universal closed values (general ladder lead lemma, K8303):
    # A_a(2) = -11*3^{a-4} - 2^{a-1}, A_a(3) = -10*4^{a-4} - 3^{a-1}
    assert A19(2) == -11 * 3**14 - 2**17, A19(2)
    assert A19(3) == -10 * 4**14 - 3**17, A19(3)
    CHECKS[0] += 2
    # v^{a-1} coefficient 0 and v^{a-2} coefficient a-7 (a=18: v^17 -> 0, v^16 -> 11)
    assert A19_CS[17] == 0 and A19_CS[16] == 11, A19_CS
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
