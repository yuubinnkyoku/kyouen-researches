#!/usr/bin/env python3
"""verify_exitL17_phase.py — CAPS cross-divisor m=4 row L(17)=(17,1), d=2 side:
the tenth finite-v PHASE-TRANSITION EXIT theorem EXITL17-P. L(17) exits for
v in [2,4] with e(v) = 36, 93, 3980 and NEVER EXITS for v >= 5 (below-Phi(5)
for every t >= 4). Tenth instance of the phase transition; the boundary v=5
REPEATS — the v*(a) law 12, 8, 6, 6, 5, 5, 5, 5, 5, 5 (K8303/K8307-K8313)
extends its SECOND PLATEAU to a sixth point, exactly as the universal
v_A(a) theorem (K8310) predicts for a=17 (v_A non-increasing, stagnation the
only iteration mode). FOURTH CONSECUTIVE VSTAR-A HIT inside the a >= 14
conjecture region; v*(a) = v_A(a) support is now 10 instances (a=8..17).
TWO OBSERVATION-GRADE LAWS REFUTED IN ONE INSTANCE: (i) the mod-3 glitch
law is DEAD — e(2) = 36, but 17 = 2 mod 3 predicted NO glitch (37
predicted); the e(2) sequence 12, 15, 18, 21, 23, 26, 29, 31, 34, 36 has +2
glitches at a = 12, 15, 17 (a = 17 = 2 mod 3 breaks the a = 0 mod 3 pattern;
grade: observation, refuted). (ii) the zero-front advance does NOT continue:
the v=2 front KEEPS {0,1} (d_0(4,2) = d_1(4,2) = 0, second instance — no
advance to {0,1,2}); INSTEAD the v=3 zero front STARTS: d_0(4,3) = 0 for the
FIRST time (Num(4,3) = 0 now also seeds its single crossing from equality).
m(v) = 13, 16, 17: m(2) = a-4 and m(4) = a now have SIX support points each
(a=12..17); m(3) = 16 (sequence 10, 11, 13, 14, 15, 16 — one behind a).
e(4) = 3980, final ratio 3980/93 = 42.8 — SIX consecutive increases
L(12)..L(17) and a divergence precursor: the finite class v=4 is one step
from extinction (VSTAR-A: v*(18) = 4) and e(4) explodes ahead of the
bifurcation (grade: observation).

THEOREM EXITL17-P (universal, hand proof + machine corroboration).
For q >= 4 (t = q-1 >= 4), w >= 4 (v = w-2 >= 2), N = t(w-1):
    V(L17) = 28 + 4C(N-4,t) + 2(t-1)C(N-4,t-1) - 2C(N-1,t) - (t-17)C(N-1,t-1)
             - 2C(N-17,t) - (t-1)C(N-17,t-1)            (raw, 3 base levels)
    V*D* = C(N-17,t-1)*NumL17 + 28*D*,  D* = t(tv)(tv-1)...(tv-15) > 0
    NumL17 = A18(v) t^18 + ... (degree 18 in t; closed form below)
    A18(v) = 2v^3(v+1)^13 - (v+1)^16 - v^16
           = 10v^15 + 36v^14 + 12v^13 - 390v^12 - 1794v^11 - 4576v^10
             - 8008v^9 - 10296v^8 - 10010v^7 - 7436v^6 - 4212v^5 - 1794v^4
             - 558v^3 - 120v^2 - 16v - 1
    A18 < 0 for v in [2,4], A18 > 0 for v >= 5.  D^18 NumL17 = 18!*A18(v).

  (a) Lemma U17-up (v >= 5): d_k(v) := D^k NumL17(4,v) > 0 for k = 0..18
      and D^18 = 18!*A18(v) > 0. Ascending induction => NumL17 increasing and
      positive => V >= 28 => below for ALL t >= 4. NEVER EXIT.
  (b) Lemma U17-down (v in [2,4]): m(v) = 13 (v=2), 16 (v=3), 17 (v=4).
      Descending induction above m; single crossings below.
      NumL17 >= 0 <=> [4, e_num(v)]. Zero fronts: v=2 keeps {0,1}, v=3
      starts {0} (both seed single crossings from equality at t=4).
  (c) Assembly: chain R(t) = C(N-17,t-1)/D*(t,v) non-decreasing from
      t0(v) = max(e+1, nb_H) via H17(t,v) = (tv-16)t^16 - (t+1)(t+2)^16 >= 0;
      base C > 27 D* at t0 => NOT beyond; window scanned. below <=> [4,e(v)].
  (d) Lead structure: A18(v) = A_a(v), a=17 in the K8303 general ladder lead
      lemma (v^{a-2} coefficient a-7 = 10); hardcoded table cross-checked
      against build_NumL_a(17).

Gates: G1 engine regression; G2 Pascal identity + closed form (hardcoded ==
constructor) + D^18 constant + t^18 lead + t^0 zero; G3 U17-up (v >= 5);
G4 U17-down (v in [2,4]) + chain H17; G5 assembly + phase-boundary contrast;
G6 lead structure (A18 sign grid, closed values A_a(2), A_a(3), v^{a-1}=0,
v^{a-2} = a-7 = 10).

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

DEFS = (1, 17)

def V_raw(t, w):
    """Raw 3-base-level closed form of V(L17)."""
    N = t * (w - 1)
    return (28 + 4 * C(N - 4, t) + 2 * (t - 1) * C(N - 4, t - 1)
            - 2 * C(N - 1, t) - (t - 17) * C(N - 1, t - 1)
            - 2 * C(N - 17, t) - (t - 1) * C(N - 17, t - 1))

# ------------------------------------------------ L(17) machinery ----------
NUML17_TPOLY = [
    [0],                                                        # t^0
    [355687428096000, 0],                                         # t^1
    [-1223405590579200, -1177876720742400, 0],                        # t^2
    [1821602444624640, 3423116410629120, 1719864521464320, 0],          # t^3
    [-1583313975727488, -4474359356568192, -4202104848409728, -1487041619933952, 0],  # t^4
    [909299905844112, 3442689327713760, 4816614554653536, 3038284322327808, 857656649395872, 0],  # t^5
    [-369012649234384, -1752956559081984, -3280084082148192, -3039570573659072, -1459223965606368, -351166516007424, 0],  # t^6
    [110228466184200, 629911722652576, 1479199950172360, 1825429691871760, 1265099908231640, 495978585681280, 105843581334816, 0],  # t^7
    [-24871845297936, -166054611744840, -469453695423544, -726066724994208, -665792361723216, -369297067090952, -123743699928992, -24000132214344, 0],  # t^8
    [4308105301929, 32890244082410, 108729851236864, 202407792834104, 231956265841586, 168811420141364, 78266908794360, 23142607185984, 4144667343102, 0],  # t^9
    [-577924894833, -4963254529948, -18777716831874, -40883999104234, -56322469769852, -51009285373618, -30715013595838, -12266376845294, -3277939985892, -547840043322, 0],  # t^10
    [60202693980, 574123909788, 2445136521542, 6094914882628, 9815204202232, 10661494197068, 7943289296228, 4070208491492, 1430868152428, 352199679832, 55330824978, 0],  # t^11
    [-4853222764, -50858985164, -240663986706, -675564276244, -1245292233614, -1579136721162, -1406209815010, -884879954530, -393362869614, -123683731314, -28509019968, -4231846866, 0],  # t^12
    [299650806, 3420937520, 17796446798, 55524959204, 115256767340, 167160067932, 173386313100, 129762248616, 70135263198, 27383739240, 7789193126, 1709198660, 240645990, 0],  # t^13
    [-13896582, -171582852, -972747854, -3337522968, -7700221386, -12568891478, -14886857700, -12931951032, -8253367122, -3863241096, -1331433246, -344990048, -73539700, -9850254, 0],  # t^14
    [468180, 6213316, 38105258, 142506988, 361559016, 655655000, 872899742, 863518656, 636157236, 347690772, 140496070, 42445676, 10021648, 2145648, 274086, 0],  # t^15
    [-10812, -153404, -1011342, -4091996, -11315642, -22555442, -33324720, -36970934, -30874272, -19294704, -8921198, -3026088, -770042, -162626, -37992, -4638, 0],  # t^16
    [153, 2310, 16282, 70820, 211850, 460044, 746330, 916916, 855140, 600600, 311454, 115180, 28886, 4820, 750, 308, 36, 0],  # t^17
    [-1, -16, -120, -558, -1794, -4212, -7436, -10010, -10296, -8008, -4576, -1794, -390, 12, 36, 10, 0],  # t^18 = A18(v)
]
A18_CS = [-1, -16, -120, -558, -1794, -4212, -7436, -10010, -10296, -8008, -4576, -1794, -390, 12, 36, 10, 0]   # v^0..v^16 (v^16 coeff 0)

def A18(v):
    return (10*v**15 + 36*v**14 + 12*v**13 - 390*v**12 - 1794*v**11 - 4576*v**10
            - 8008*v**9 - 10296*v**8 - 10010*v**7 - 7436*v**6 - 4212*v**5
            - 1794*v**4 - 558*v**3 - 120*v**2 - 16*v - 1)

def pval(cs, x):
    r = 0
    for c in reversed(cs):
        r = r * x + c
    return r

def NumL17(t, v):
    r = 0
    for k in range(18, -1, -1):
        r = r * t + pval(NUML17_TPOLY[k], v)
    return r

def Dstar(t, v):
    p = t
    for i in range(16):
        p *= (t * v - i)
    return p

def dNum(t, v, k):
    """D^k NumL17 at t via binomial sum (k <= 18)."""
    s = 0
    for j in range(k + 1):
        if (k - j) % 2 == 0:
            s += comb(k, j) * NumL17(t + j, v)
        else:
            s -= comb(k, j) * NumL17(t + j, v)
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

# D_K_CS[k] = d_k(v) = D^k NumL17(4, v) as v-polynomial, k = 0..18.
def _build_dk():
    cs = list(NUML17_TPOLY)
    res = []
    for k in range(19):
        val = [0]
        for j, c in enumerate(cs):
            if any(x != 0 for x in c):
                val = vadd(val, vscale(c, 4**j))
        res.append(val)
        cs = tpoly_delta(cs)
    return res
D_K_CS = _build_dk()

E_TABLE = {2: 36, 3: 93, 4: 3980}
M_TABLE = {2: 13, 3: 16, 4: 17}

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

# below(t, v) via the Pascal form: V >= 1 <=> C*Num + 27 D* >= 0
def below_fast(t, v):
    N = t * (v + 1)
    return C(N - 17, t - 1) * NumL17(t, v) + 27 * Dstar(t, v) >= 0

# H17(t, v) = (tv-16)t^16 - (t+1)(t+2)^16 as t-poly at fixed v (ascending)
def H17_cs(v):
    h = [0]*18
    b16 = [comb(16, j) * 2**(16 - j) for j in range(17)]   # (t+2)^16
    for j in range(17):
        h[j + 1] += b16[j]
        h[j] += b16[j]
    cs = [0]*18
    cs[17] += v
    cs[16] += -16
    for j in range(18):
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

@gate("G2_lemma_P_L17")
def g2():
    # hardcoded table == independent constructor (build_NumL_a(17), K8303 G6)
    built = build_NumL_a(17)
    assert len(built) == len(NUML17_TPOLY), (len(built), len(NUML17_TPOLY))
    for k in range(len(NUML17_TPOLY)):
        assert built[k] == NUML17_TPOLY[k], (k, built[k], NUML17_TPOLY[k])
        CHECKS[0] += 1
    # Pascal identity on grid
    for t in range(17, 41):
        for w in range(4, 16):
            v = w - 2
            N = t * (w - 1)
            V = V_raw(t, w)
            Ds = Dstar(t, v)
            assert Ds > 0, (t, w)
            n = N - 17
            assert n - t + 1 == t * v - 16, (t, w)
            lhs = V * Ds
            rhs = C(n, t - 1) * NumL17(t, v) + 28 * Ds
            assert lhs == rhs, (t, w)
            CHECKS[0] += 2
    # t^18 lead: A18(v) and its structural form
    for v in range(1, 15):
        assert pval(NUML17_TPOLY[18], v) == A18(v), v
        assert A18(v) == 2*v**3*(v+1)**13 - (v+1)**16 - v**16, v
        CHECKS[0] += 2
    # D^18 constant
    for v in range(1, 15):
        assert dNum(4, v, 18) == 6402373705728000 * A18(v), v
        assert dNum(9, v, 18) == dNum(4, v, 18), v
        CHECKS[0] += 2
    # t^0 coefficient zero
    for v in range(2, 5):
        assert NumL17(0, v) == 0, v
        CHECKS[0] += 1

@gate("G3_lemma_U17up_never_exit")
def g3():
    # d_k identities: symbolic v-polys match binomial-sum evaluation
    for k in range(0, 19):
        for v in range(2, 41):
            assert pval(D_K_CS[k], v) == dNum(4, v, k), (k, v)
            CHECKS[0] += 1
    # universal positivity for v >= 5 (sound dominance bound + grid [5, nb))
    for k in range(0, 19):
        nb = positive_forall_ge(D_K_CS[k], 5)
        BOUNDS[f"up_d{k}_nb"] = nb
        assert nb <= 4000, (k, nb)
        CHECKS[0] += 1
    # D^18 > 0 for v >= 5
    nbA = positive_forall_ge(A18_CS, 5)
    BOUNDS["up_A18_nb"] = nbA
    # direct grid corroboration far beyond nb
    for v in range(5, 2001):
        assert A18(v) > 0, v
        CHECKS[0] += 1
    for k in range(0, 19):
        for v in range(5, 2001):
            assert pval(D_K_CS[k], v) > 0, (k, v)
            CHECKS[0] += 1
    # step identity D^k(t+1) = D^k(t) + D^{k+1}(t)
    for k in range(0, 18):
        for v in range(5, 25):
            for t in range(4, 30):
                assert dNum(t + 1, v, k) == dNum(t, v, k) + dNum(t, v, k + 1), (k, v, t)
                CHECKS[0] += 1
    # ascending corroboration: Num positive and increasing on [4, 300]
    for v in range(5, 41):
        prev = NumL17(4, v)
        assert prev > 0, v
        for t in range(5, 301):
            cur = NumL17(t, v)
            assert cur > prev, (v, t)
            prev = cur
        CHECKS[0] += 1
    # V-level: V >= 28 on a grid
    for v in range(5, 26):
        w = v + 2
        for t in range(4, 81):
            assert V_raw(t, w) >= 28, (v, t)
            CHECKS[0] += 1
    # engine end-to-end
    for v in range(5, 21):
        w = v + 2
        for t in (4, 10, 50, 100):
            rows = profile_of(DEFS, t, w)
            assert B_of(rows, t) is not None and B_of(rows, t) < phi5(t, w), (v, t)
            CHECKS[0] += 1

@gate("G4_lemma_U17down_finite_classes")
def g4():
    for v in range(2, 5):
        e = E_TABLE[v]
        m = M_TABLE[v]
        BOUNDS[f"v{v}_m"] = m
        # (1) m(v) structure (zero fronts at a=17: v=2 KEEPS {0,1} — the
        # a=16 advance does NOT continue to {0,1,2}; v=3 STARTS its own
        # front {0} (d_0(4,3) = 0, first v=3 zero); Num(4,v) = 0 still
        # seeds the single crossing Num >= 0 on [4, e] for both)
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
        for k in range(m + 1, 19):
            assert dNum(4, v, k) < 0, (v, k)
            CHECKS[0] += 1
        assert A18(v) < 0, v
        CHECKS[0] += 1
        # (2) D^k < 0 on [4, 400] for k > m (descending induction corroboration)
        for k in range(m + 1, 19):
            for t in range(4, 401):
                assert dNum(t, v, k) < 0, (v, k, t)
                CHECKS[0] += 1
        # (3) tail dominations
        cs_t = [pval(NUML17_TPOLY[k], v) for k in range(19)]
        nb_num = nb_per_term(cs_t, False)
        BOUNDS[f"v{v}_nbNum"] = nb_num
        assert nb_num <= 500000, (v, nb_num)
        cs_m = list(NUML17_TPOLY)
        for _ in range(m):
            cs_m = tpoly_delta(cs_m)
        cs_m_v = [pval(c, v) for c in cs_m]
        nb_m = nb_per_term(cs_m_v, False)
        BOUNDS[f"v{v}_nbDm"] = nb_m
        assert nb_m <= 500000, (v, nb_m)
        # (4) single crossings: Num >= 0 exactly on [4, e]; D^m + then -
        states = [1 if NumL17(t, v) >= 0 else 0 for t in range(4, nb_num + 1)]
        trans = [i for i in range(1, len(states)) if states[i] != states[i - 1]]
        assert len(trans) == 1 and states[0] == 1, (v, trans)
        assert trans[0] + 4 - 1 == e, (v, trans, e)
        assert NumL17(e, v) >= 0 and NumL17(e + 1, v) < 0, (v, e)
        CHECKS[0] += 4
        stm = [1 if tpoly_at(cs_m, t, v) >= 0 else 0 for t in range(4, nb_m + 1)]
        transm = [i for i in range(1, len(stm)) if stm[i] != stm[i - 1]]
        assert len(transm) == 1 and stm[0] == 1, (v, "Dm", transm)
        CHECKS[0] += 1
        # intermediate D^k (k < m) single crossing
        cs_k = list(NUML17_TPOLY)
        for k in range(0, m):
            stk = [1 if tpoly_at(cs_k, t, v) >= 0 else 0
                   for t in range(4, min(nb_num, 4000) + 1)]
            trk = [i for i in range(1, len(stk)) if stk[i] != stk[i - 1]]
            assert len(trk) == 1 and stk[0] == 1, (v, k, trk)
            CHECKS[0] += 1
            cs_k = tpoly_delta(cs_k)
        # (5) chain: H17 >= 0 for t >= nb_H; t0 = max(e+1, nb_H); C > 27 D* at t0
        hcs = H17_cs(v)
        nb_h = nb_per_term(hcs, True)
        BOUNDS[f"v{v}_nbH"] = nb_h
        t0 = max(e + 1, nb_h)
        n0 = t0 * (v + 1) - 17
        assert C(n0, t0 - 1) > 27 * Dstar(t0, v), (v, t0)
        BOUNDS[f"v{v}_t0"] = t0
        CHECKS[0] += 1
        # ratio step identities on a grid
        for t in range(t0, t0 + 40):
            n = t * (v + 1) - 17
            assert C(n + v + 1, t) >= C(n, t), (v, t)
            assert C(n, t) * t == C(n, t - 1) * (t * v - 16), (v, t)
            assert Dstar(t + 1, v) * t**17 <= Dstar(t, v) * (t + 1) * (t + 2)**16, (v, t)
            assert (t * v - 16) * t**16 >= (t + 1) * (t + 2)**16, (v, t)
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
    for v in range(2, 5):
        assert E_TABLE[v] == {2: 36, 3: 93, 4: 3980}[v]
        CHECKS[0] += 1
    # engine end-to-end at boundary points, v = 2..4
    for v in range(2, 5):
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
            expected = (t <= E_TABLE[v]) if v <= 4 else True
            assert below == expected, (t, w)
            assert below == (V_cf(DEFS, t, w) >= 1), (t, w)
            assert below == (V_raw(t, w) >= 1), (t, w)
            CHECKS[0] += 3
    # phase-boundary contrast: v=4 exits at 3980; v=5 never exits
    assert below_fast(3980, 4) and not below_fast(3981, 4)
    CHECKS[0] += 2
    for t in (3981, 39810, 398100):
        assert NumL17(t, 5) > 0, t
        assert below_fast(t, 5), t
        CHECKS[0] += 2
    # v >= 5 engine-level on a grid
    for v in range(5, 19):
        w = v + 2
        for t in range(4, 61):
            rows = profile_of(DEFS, t, w)
            assert B_of(rows, t) is not None and B_of(rows, t) < phi5(t, w), (v, t)
            CHECKS[0] += 1

# ------------------------------------------------ general ladder builder --
def build_NumL_a(a):
    """Construct NumL_a as t-poly (v-poly coeffs, ascending) for L(a)=(a,1),
    a >= 6. Base level N-a, D*_a = t * prod_{i=0}^{a-2}(tv-i), const a+11.
    (Same constructor as K8303 G6 / K8305-K8313 G2; independence check for a=17.)"""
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
    # A18 = A_a with a=17: structural form already asserted in G2; here the
    # v*(17) = 5 observation grid and the universal small-v closed values.
    for v in range(2, 5):
        assert A18(v) < 0, v
        CHECKS[0] += 1
    for v in range(5, 2001):
        assert A18(v) > 0, v
        CHECKS[0] += 1
    # universal closed values (general ladder lead lemma, K8303):
    # A_a(2) = -11*3^{a-4} - 2^{a-1}, A_a(3) = -10*4^{a-4} - 3^{a-1}
    assert A18(2) == -11 * 3**13 - 2**16, A18(2)
    assert A18(3) == -10 * 4**13 - 3**16, A18(3)
    CHECKS[0] += 2
    # v^{a-1} coefficient 0 and v^{a-2} coefficient a-7 (a=17: v^16 -> 0, v^15 -> 10)
    assert A18_CS[16] == 0 and A18_CS[15] == 10, A18_CS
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
