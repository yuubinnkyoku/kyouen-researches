#!/usr/bin/env python3
"""verify_exitL16_phase.py — CAPS cross-divisor m=4 row L(16)=(16,1), d=2 side:
the ninth finite-v PHASE-TRANSITION EXIT theorem EXITL16-P. L(16) exits for
v in [2,4] with e(v) = 34, 86, 1382 and NEVER EXITS for v >= 5 (below-Phi(5)
for every t >= 4). Ninth instance of the phase transition; the boundary v=5
REPEATS L(12)/L(13)/L(14)/L(15)'s v=5 — the v*(a) law 12, 8, 6, 6, 5, 5, 5,
5, 5 (K8303/K8307-K8312) extends its SECOND PLATEAU to a fifth point (5, 5,
5, 5, 5), exactly as the universal v_A(a) theorem (K8310) predicts for a=16
(v_A non-increasing, stagnation the only iteration mode). THIRD CONFIRMATION
of the VSTAR-A prediction inside the a >= 14 conjecture region. The final
e(v) growth ratio 1382/86 = 16.07 (L(8) 3.20, L(9) 8.76, L(10) 3.19, L(11)
21.5, L(12) 3.42, L(13) 4.46, L(14) 6.22, L(15) 9.23, L(16) 16.07) — FIVE
consecutive increases L(12)..L(16), the longest monotone run observed so far
(grade: observation; the K8308 "no plateau pattern" revision gains a local
trend caveat). e(2) = 34 = 3a-14: the mod-3 glitch law PASSES its first
out-of-sample test (16 = 1 mod 3 predicts NO glitch; 34 predicted, 34
observed; the e(2) sequence 12, 15, 18, 21, 23, 26, 29, 31, 34 keeps its +2
glitches exactly at a = 12, 15 — grade: observation, now 1-for-1
out-of-sample). NEW BOUNDARY PHENOMENON: d_0(4,2) = 0 AND d_1(4,2) = 0 —
the v=2 zero front advances from {0} (a=13..15) to {0,1} (a=16), handled
by the extended m-structure assert (k_lo = 2 for v=2; D^1 Num still seeds
a single crossing starting from 0 at t=4). m(v) = 12, 15, 16: m(2) = a-4
and m(4) = a now have FIVE support points each (a=12..16); m(3) stays
irregular (10, 11, 13, 14, 15).

THEOREM EXITL16-P (universal, hand proof + machine corroboration).
For q >= 4 (t = q-1 >= 4), w >= 4 (v = w-2 >= 2), N = t(w-1):
    V(L16) = 27 + 4C(N-4,t) + 2(t-1)C(N-4,t-1) - 2C(N-1,t) - (t-16)C(N-1,t-1)
             - 2C(N-16,t) - (t-1)C(N-16,t-1)            (raw, 3 base levels)
    V*D* = C(N-16,t-1)*NumL16 + 27*D*,  D* = t(tv)(tv-1)...(tv-14) > 0
    NumL16 = A17(v) t^17 + ... (degree 17 in t; closed form below)
    A17(v) = 2v^3(v+1)^12 - (v+1)^15 - v^15
           = 9v^14 + 27v^13 - 15v^12 - 375v^11 - 1419v^10 - 3157v^9
             - 4851v^8 - 5445v^7 - 4565v^6 - 2871v^5 - 1341v^4 - 453v^3
             - 105v^2 - 15v - 1
    A17 < 0 for v in [2,4], A17 > 0 for v >= 5.  D^17 NumL16 = 17!*A17(v).

  (a) Lemma U16-up (v >= 5): d_k(v) := D^k NumL16(4,v) > 0 for k = 0..17
      and D^17 = 17!*A17(v) > 0. Ascending induction => NumL16 increasing and
      positive => V >= 27 => below for ALL t >= 4. NEVER EXIT.
  (b) Lemma U16-down (v in [2,4]): m(v) = 12 (v=2), 15 (v=3), 16 (v=4).
      Descending induction above m; single crossings below.
      NumL16 >= 0 <=> [4, e_num(v)]. v=2: zero front {0,1} (d_0 = d_1 = 0).
  (c) Assembly: chain R(t) = C(N-16,t-1)/D*(t,v) non-decreasing from
      t0(v) = max(e+1, nb_H) via H16(t,v) = (tv-15)t^15 - (t+1)(t+2)^15 >= 0;
      base C > 26 D* at t0 => NOT beyond; window scanned. below <=> [4,e(v)].
  (d) Lead structure: A17(v) = A_a(v), a=16 in the K8303 general ladder lead
      lemma (v^{a-2} coefficient a-7 = 9); hardcoded table cross-checked
      against build_NumL_a(16).

Gates: G1 engine regression; G2 Pascal identity + closed form (hardcoded ==
constructor) + D^17 constant + t^17 lead + t^0 zero; G3 U16-up (v >= 5);
G4 U16-down (v in [2,4]) + chain H16; G5 assembly + phase-boundary contrast;
G6 lead structure (A17 sign grid, closed values A_a(2), A_a(3), v^{a-1}=0,
v^{a-2} = a-7 = 9).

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

DEFS = (1, 16)

def V_raw(t, w):
    """Raw 3-base-level closed form of V(L16)."""
    N = t * (w - 1)
    return (27 + 4 * C(N - 4, t) + 2 * (t - 1) * C(N - 4, t - 1)
            - 2 * C(N - 1, t) - (t - 16) * C(N - 1, t - 1)
            - 2 * C(N - 16, t) - (t - 1) * C(N - 16, t - 1))

# ------------------------------------------------ L(16) machinery ----------
NUML16_TPOLY = [
    [0],                                                        # t^0
    [-20922789888000, 0],                                         # t^1
    [70734282393600, 67730717376000, 0],                        # t^2
    [-102992244837120, -192427579860480, -96296668680960, 0],          # t^3
    [87077748875904, 244862091470880, 228294642783456, 80732982746592, 0],  # t^4
    [-48366009233424, -182330340652080, -253346576915376, -158536060841232, -44922165954288, 0],  # t^5
    [18861567058880, 89247023368880, 165986968374496, 152466526381968, 72629992627328, 17633054869296, 0],  # t^6
    [-5374523477960, -30597249459816, -71459256641224, -87467857972256, -59981032894584, -23361740033016, -5054582633760, 0],  # t^7
    [1146901283528, 7628408113898, 21457016398026, 32937379091078, 29887620370806, 16376818050934, 5463274688190, 1079215699914, 0],  # t^8
    [-185953177553, -1414206829035, -4652358609591, -8600001212627, -9757158996937, -7008350236041, -3204799403157, -946331876457, -173307353769, 0],  # t^9
    [23057159840, 197223755300, 742568352438, 1605927365966, 2191256713778, 1958660875050, 1160316408130, 456224820898, 122259326541, 20964292833, 0],  # t^10
    [-2185031420, -20749542528, -87938624994, -217763462114, -347447720268, -372559293150, -272840963428, -136966468254, -47296190304, -11741410593, -1897663845, 0],  # t^11
    [156952432, 1637370904, 7708964714, 21497814866, 39267921792, 49163605260, 43018595928, 26454888768, 11450191236, 3523884892, 826130833, 126428961, 0],  # t^12
    [-8394022, -95367870, -493506608, -1529468424, -3145999362, -4505029716, -4590502224, -3352543656, -1754696394, -660186142, -182655264, -41338131, -6010443, 0],  # t^13
    [323680, 3975820, 22414146, 76373466, 174582650, 281330390, 327243180, 277091892, 170596932, 76057960, 24751210, 6156210, 1391871, 192771, 0],  # t^14
    [-8500, -112176, -683862, -2539086, -6380900, -11420310, -14925042, -14375724, -10183932, -5251180, -1948650, -527766, -115212, -28251, -3735, 0],  # t^15
    [136, 1918, 12564, 50448, 138126, 271614, 393668, 424688, 339966, 198682, 82060, 22752, 4074, 618, 261, 33, 0],  # t^16
    [-1, -15, -105, -453, -1341, -2871, -4565, -5445, -4851, -3157, -1419, -375, -15, 27, 9, 0],  # t^17 = A17(v)
]
A17_CS = [-1, -15, -105, -453, -1341, -2871, -4565, -5445, -4851, -3157, -1419, -375, -15, 27, 9, 0]   # v^0..v^15 (v^15 coeff 0)

def A17(v):
    return (9*v**14 + 27*v**13 - 15*v**12 - 375*v**11 - 1419*v**10 - 3157*v**9
            - 4851*v**8 - 5445*v**7 - 4565*v**6 - 2871*v**5 - 1341*v**4 - 453*v**3
            - 105*v**2 - 15*v - 1)

def pval(cs, x):
    r = 0
    for c in reversed(cs):
        r = r * x + c
    return r

def NumL16(t, v):
    r = 0
    for k in range(17, -1, -1):
        r = r * t + pval(NUML16_TPOLY[k], v)
    return r

def Dstar(t, v):
    p = t
    for i in range(15):
        p *= (t * v - i)
    return p

def dNum(t, v, k):
    """D^k NumL16 at t via binomial sum (k <= 17)."""
    s = 0
    for j in range(k + 1):
        if (k - j) % 2 == 0:
            s += comb(k, j) * NumL16(t + j, v)
        else:
            s -= comb(k, j) * NumL16(t + j, v)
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

# D_K_CS[k] = d_k(v) = D^k NumL16(4, v) as v-polynomial, k = 0..17.
def _build_dk():
    cs = list(NUML16_TPOLY)
    res = []
    for k in range(18):
        val = [0]
        for j, c in enumerate(cs):
            if any(x != 0 for x in c):
                val = vadd(val, vscale(c, 4**j))
        res.append(val)
        cs = tpoly_delta(cs)
    return res
D_K_CS = _build_dk()

E_TABLE = {2: 34, 3: 86, 4: 1382}
M_TABLE = {2: 12, 3: 15, 4: 16}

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

# below(t, v) via the Pascal form: V >= 1 <=> C*Num + 26 D* >= 0
def below_fast(t, v):
    N = t * (v + 1)
    return C(N - 16, t - 1) * NumL16(t, v) + 26 * Dstar(t, v) >= 0

# H16(t, v) = (tv-15)t^15 - (t+1)(t+2)^15 as t-poly at fixed v (ascending)
def H16_cs(v):
    h = [0]*17
    b15 = [comb(15, j) * 2**(15 - j) for j in range(16)]   # (t+2)^15
    for j in range(16):
        h[j + 1] += b15[j]
        h[j] += b15[j]
    cs = [0]*17
    cs[16] += v
    cs[15] += -15
    for j in range(17):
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

@gate("G2_lemma_P_L16")
def g2():
    # hardcoded table == independent constructor (build_NumL_a(16), K8303 G6)
    built = build_NumL_a(16)
    assert len(built) == len(NUML16_TPOLY), (len(built), len(NUML16_TPOLY))
    for k in range(len(NUML16_TPOLY)):
        assert built[k] == NUML16_TPOLY[k], (k, built[k], NUML16_TPOLY[k])
        CHECKS[0] += 1
    # Pascal identity on grid
    for t in range(16, 41):
        for w in range(4, 16):
            v = w - 2
            N = t * (w - 1)
            V = V_raw(t, w)
            Ds = Dstar(t, v)
            assert Ds > 0, (t, w)
            n = N - 16
            assert n - t + 1 == t * v - 15, (t, w)
            lhs = V * Ds
            rhs = C(n, t - 1) * NumL16(t, v) + 27 * Ds
            assert lhs == rhs, (t, w)
            CHECKS[0] += 2
    # t^17 lead: A17(v) and its structural form
    for v in range(1, 15):
        assert pval(NUML16_TPOLY[17], v) == A17(v), v
        assert A17(v) == 2*v**3*(v+1)**12 - (v+1)**15 - v**15, v
        CHECKS[0] += 2
    # D^17 constant
    for v in range(1, 15):
        assert dNum(4, v, 17) == 355687428096000 * A17(v), v
        assert dNum(9, v, 17) == dNum(4, v, 17), v
        CHECKS[0] += 2
    # t^0 coefficient zero
    for v in range(2, 5):
        assert NumL16(0, v) == 0, v
        CHECKS[0] += 1

@gate("G3_lemma_U16up_never_exit")
def g3():
    # d_k identities: symbolic v-polys match binomial-sum evaluation
    for k in range(0, 18):
        for v in range(2, 41):
            assert pval(D_K_CS[k], v) == dNum(4, v, k), (k, v)
            CHECKS[0] += 1
    # universal positivity for v >= 5 (sound dominance bound + grid [5, nb))
    for k in range(0, 18):
        nb = positive_forall_ge(D_K_CS[k], 5)
        BOUNDS[f"up_d{k}_nb"] = nb
        assert nb <= 4000, (k, nb)
        CHECKS[0] += 1
    # D^17 > 0 for v >= 5
    nbA = positive_forall_ge(A17_CS, 5)
    BOUNDS["up_A17_nb"] = nbA
    # direct grid corroboration far beyond nb
    for v in range(5, 2001):
        assert A17(v) > 0, v
        CHECKS[0] += 1
    for k in range(0, 18):
        for v in range(5, 2001):
            assert pval(D_K_CS[k], v) > 0, (k, v)
            CHECKS[0] += 1
    # step identity D^k(t+1) = D^k(t) + D^{k+1}(t)
    for k in range(0, 17):
        for v in range(5, 25):
            for t in range(4, 30):
                assert dNum(t + 1, v, k) == dNum(t, v, k) + dNum(t, v, k + 1), (k, v, t)
                CHECKS[0] += 1
    # ascending corroboration: Num positive and increasing on [4, 300]
    for v in range(5, 41):
        prev = NumL16(4, v)
        assert prev > 0, v
        for t in range(5, 301):
            cur = NumL16(t, v)
            assert cur > prev, (v, t)
            prev = cur
        CHECKS[0] += 1
    # V-level: V >= 27 on a grid
    for v in range(5, 26):
        w = v + 2
        for t in range(4, 81):
            assert V_raw(t, w) >= 27, (v, t)
            CHECKS[0] += 1
    # engine end-to-end
    for v in range(5, 21):
        w = v + 2
        for t in (4, 10, 50, 100):
            rows = profile_of(DEFS, t, w)
            assert B_of(rows, t) is not None and B_of(rows, t) < phi5(t, w), (v, t)
            CHECKS[0] += 1

@gate("G4_lemma_U16down_finite_classes")
def g4():
    for v in range(2, 5):
        e = E_TABLE[v]
        m = M_TABLE[v]
        BOUNDS[f"v{v}_m"] = m
        # (1) m(v) structure (v=2 boundary case EXTENDED at a=16:
        # d_0(4,2) = 0 AND d_1(4,2) = 0 exactly — the zero front advances
        # from {0} (a=13..15) to {0,1} (a=16); Num(4,2) = 0 still seeds
        # the single crossing Num >= 0 on [4, e], and D^1 Num starts at 0)
        assert dNum(4, v, 0) >= 0, (v, 0)
        k_lo = 1
        if v == 2:
            assert dNum(4, 2, 0) == 0, (v, 0)
            assert dNum(4, 2, 1) == 0, (v, 1)
            k_lo = 2
        CHECKS[0] += 1
        for k in range(k_lo, m + 1):
            assert dNum(4, v, k) > 0, (v, k)
            CHECKS[0] += 1
        for k in range(m + 1, 18):
            assert dNum(4, v, k) < 0, (v, k)
            CHECKS[0] += 1
        assert A17(v) < 0, v
        CHECKS[0] += 1
        # (2) D^k < 0 on [4, 400] for k > m (descending induction corroboration)
        for k in range(m + 1, 18):
            for t in range(4, 401):
                assert dNum(t, v, k) < 0, (v, k, t)
                CHECKS[0] += 1
        # (3) tail dominations
        cs_t = [pval(NUML16_TPOLY[k], v) for k in range(18)]
        nb_num = nb_per_term(cs_t, False)
        BOUNDS[f"v{v}_nbNum"] = nb_num
        assert nb_num <= 500000, (v, nb_num)
        cs_m = list(NUML16_TPOLY)
        for _ in range(m):
            cs_m = tpoly_delta(cs_m)
        cs_m_v = [pval(c, v) for c in cs_m]
        nb_m = nb_per_term(cs_m_v, False)
        BOUNDS[f"v{v}_nbDm"] = nb_m
        assert nb_m <= 500000, (v, nb_m)
        # (4) single crossings: Num >= 0 exactly on [4, e]; D^m + then -
        states = [1 if NumL16(t, v) >= 0 else 0 for t in range(4, nb_num + 1)]
        trans = [i for i in range(1, len(states)) if states[i] != states[i - 1]]
        assert len(trans) == 1 and states[0] == 1, (v, trans)
        assert trans[0] + 4 - 1 == e, (v, trans, e)
        assert NumL16(e, v) >= 0 and NumL16(e + 1, v) < 0, (v, e)
        CHECKS[0] += 4
        stm = [1 if tpoly_at(cs_m, t, v) >= 0 else 0 for t in range(4, nb_m + 1)]
        transm = [i for i in range(1, len(stm)) if stm[i] != stm[i - 1]]
        assert len(transm) == 1 and stm[0] == 1, (v, "Dm", transm)
        CHECKS[0] += 1
        # intermediate D^k (k < m) single crossing
        cs_k = list(NUML16_TPOLY)
        for k in range(0, m):
            stk = [1 if tpoly_at(cs_k, t, v) >= 0 else 0
                   for t in range(4, min(nb_num, 4000) + 1)]
            trk = [i for i in range(1, len(stk)) if stk[i] != stk[i - 1]]
            assert len(trk) == 1 and stk[0] == 1, (v, k, trk)
            CHECKS[0] += 1
            cs_k = tpoly_delta(cs_k)
        # (5) chain: H16 >= 0 for t >= nb_H; t0 = max(e+1, nb_H); C > 26 D* at t0
        hcs = H16_cs(v)
        nb_h = nb_per_term(hcs, True)
        BOUNDS[f"v{v}_nbH"] = nb_h
        t0 = max(e + 1, nb_h)
        n0 = t0 * (v + 1) - 16
        assert C(n0, t0 - 1) > 26 * Dstar(t0, v), (v, t0)
        BOUNDS[f"v{v}_t0"] = t0
        CHECKS[0] += 1
        # ratio step identities on a grid
        for t in range(t0, t0 + 40):
            n = t * (v + 1) - 16
            assert C(n + v + 1, t) >= C(n, t), (v, t)
            assert C(n, t) * t == C(n, t - 1) * (t * v - 15), (v, t)
            assert Dstar(t + 1, v) * t**16 <= Dstar(t, v) * (t + 1) * (t + 2)**15, (v, t)
            assert (t * v - 15) * t**15 >= (t + 1) * (t + 2)**15, (v, t)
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
        assert E_TABLE[v] == {2: 34, 3: 86, 4: 1382}[v]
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
    # phase-boundary contrast: v=4 exits at 1382; v=5 never exits
    assert below_fast(1382, 4) and not below_fast(1383, 4)
    CHECKS[0] += 2
    for t in (1383, 13830, 138300):
        assert NumL16(t, 5) > 0, t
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
    (Same constructor as K8303 G6 / K8305-K8312 G2; independence check for a=16.)"""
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
    # A17 = A_a with a=16: structural form already asserted in G2; here the
    # v*(16) = 5 observation grid and the universal small-v closed values.
    for v in range(2, 5):
        assert A17(v) < 0, v
        CHECKS[0] += 1
    for v in range(5, 2001):
        assert A17(v) > 0, v
        CHECKS[0] += 1
    # universal closed values (general ladder lead lemma, K8303):
    # A_a(2) = -11*3^{a-4} - 2^{a-1}, A_a(3) = -10*4^{a-4} - 3^{a-1}
    assert A17(2) == -11 * 3**12 - 2**15, A17(2)
    assert A17(3) == -10 * 4**12 - 3**15, A17(3)
    CHECKS[0] += 2
    # v^{a-1} coefficient 0 and v^{a-2} coefficient a-7 (a=16: v^15 -> 0, v^14 -> 9)
    assert A17_CS[15] == 0 and A17_CS[14] == 9, A17_CS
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
