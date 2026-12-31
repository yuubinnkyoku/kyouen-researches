#!/usr/bin/env python3
"""verify_exitL13_phase.py — CAPS cross-divisor m=4 row L(13)=(13,1), d=2 side:
the sixth finite-v PHASE-TRANSITION EXIT theorem EXITL13-P. L(13) exits for
v in [2,4] with e(v) = 26, 61, 272 and NEVER EXITS for v >= 5 (below-Phi(5)
for every t >= 4). Sixth instance of the phase transition; the boundary v=5
REPEATS L(12)'s v=5 — the v*(a) law 12, 8, 6, 6, 5, 5 (K8303/K8307/K8308)
has its SECOND PLATEAU (5, 5) confirmed as a real structural fact. The
final e(v) growth ratio 272/61 = 4.46 (L(8) 3.20, L(9) 8.76, L(10) 3.19,
L(11) 21.5, L(12) 3.42, L(13) 4.46) — critical growth stays non-monotone
with no plateau pattern (grade: observation, K8308 revision maintained).
Finite-class count preserved inside the plateau (10, 6, 4, 4, 3, 3).

THEOREM EXITL13-P (universal, hand proof + machine corroboration).
For q >= 4 (t = q-1 >= 4), w >= 4 (v = w-2 >= 2), N = t(w-1):
    V(L13) = 24 + 4C(N-4,t) + 2(t-1)C(N-4,t-1) - 2C(N-1,t) - (t-13)C(N-1,t-1)
             - 2C(N-13,t) - (t-1)C(N-13,t-1)            (raw, 3 base levels)
    V*D* = C(N-13,t-1)*NumL13 + 24*D*,  D* = t(tv)(tv-1)...(tv-11) > 0
    NumL13 = A14(v) t^14 + ... (degree 14 in t; closed form below)
    A14(v) = 2v^3(v+1)^9 - (v+1)^12 - v^12
           = 6v^11 + 6v^10 - 52v^9 - 243v^8 - 540v^7 - 756v^6 - 720v^5
             - 477v^4 - 218v^3 - 66v^2 - 12v - 1
    A14 < 0 for v in [2,4], A14 > 0 for v >= 5.  D^14 NumL13 = 14!*A14(v).

  (a) Lemma U13-up (v >= 5): d_k(v) := D^k NumL13(4,v) > 0 for k = 0..14
      and D^14 = 14!*A14(v) > 0. Ascending induction => NumL13 increasing and
      positive => V >= 24 => below for ALL t >= 4. NEVER EXIT.
  (b) Lemma U13-down (v in [2,4]): m(v) = 9 (v=2), 11 (v=3), 13 (v=4).
      Descending induction above m; single crossings below.
      NumL13 >= 0 <=> [4, e_num(v)].
  (c) Assembly: chain R(t) = C(N-13,t-1)/D*(t,v) non-decreasing from
      t0(v) = max(e+1, nb_H) via H13(t,v) = (tv-12)t^12 - (t+1)(t+2)^12 >= 0;
      base C > 23 D* at t0 => NOT beyond; window scanned. below <=> [4,e(v)].
  (d) Lead structure: A14(v) = A_a(v), a=13 in the K8303 general ladder lead
      lemma (v^{a-2} coefficient a-7 = 6); hardcoded table cross-checked
      against build_NumL_a(13).

Gates: G1 engine regression; G2 Pascal identity + closed form (hardcoded ==
constructor) + D^14 constant + t^14 lead + t^0 zero; G3 U13-up (v >= 5);
G4 U13-down (v in [2,4]) + chain H13; G5 assembly + phase-boundary contrast;
G6 lead structure (A14 sign grid, closed values A_a(2), A_a(3), v^{a-1}=0,
v^{a-2} = a-7 = 6).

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

DEFS = (1, 13)

def V_raw(t, w):
    """Raw 3-base-level closed form of V(L13)."""
    N = t * (w - 1)
    return (24 + 4 * C(N - 4, t) + 2 * (t - 1) * C(N - 4, t - 1)
            - 2 * C(N - 1, t) - (t - 13) * C(N - 1, t - 1)
            - 2 * C(N - 13, t) - (t - 1) * C(N - 13, t - 1))

# ------------------------------------------------ L(12) machinery ----------
NUML13_TPOLY = [
    [0],                                                        # t^0
    [6227020800, 0],                                            # t^1
    [-19802759040, -18504547200, 0],                            # t^2
    [26596717056, 48508500096, 23779855584, 0],                 # t^3
    [-20313753096, -55980664296, -50534456040, -17725948752, 0],  # t^4
    [9957703756, 36892336944, 49769388656, 29998245952, 8591911456, 0],  # t^5
    [-3336118786, -15536690834, -28170175560, -24860952076, -11397703014, -2859232404, 0],  # t^6
    [790943153, 4434287630, 10124685069, 11952244074, 7789794699, 2931794412, 670227462, 0],  # t^7
    [-135036473, -884396880, -2436070461, -3618742536, -3125566239, -1608614112, -523466118, -111537054, 0],  # t^8
    [16669653, 124758984, 402226512, 721215726, 781072782, 525099162, 222307680, 65070264, 13086300, 0],  # t^9
    [-1474473, -12399894, -45757260, -96118962, -125485416, -105049308, -56868084, -20276130, -5528970, -1056696, 0],  # t^10
    [91091, 849414, 3526453, 8486418, 12973998, 13044780, 8689338, 3831828, 1156623, 306188, 55814, 0],  # t^11
    [-3731, -38164, -175845, -476448, -834318, -980100, -778302, -413196, -144963, -35768, -9954, -1734, 0],  # t^12
    [91, 1012, 5118, 15398, 30353, 40770, 37620, 23436, 9405, 2248, 334, 144, 24, 0],  # t^13
    [-1, -12, -66, -218, -477, -720, -756, -540, -243, -52, 6, 6, 0],  # t^14 = A14(v)
]
A14_CS = [-1, -12, -66, -218, -477, -720, -756, -540, -243, -52, 6, 6, 0]   # v^0..v^12 (v^12 coeff 0)

def A14(v):
    return (6*v**11 + 6*v**10 - 52*v**9 - 243*v**8 - 540*v**7 - 756*v**6
            - 720*v**5 - 477*v**4 - 218*v**3 - 66*v**2 - 12*v - 1)

def pval(cs, x):
    r = 0
    for c in reversed(cs):
        r = r * x + c
    return r

def NumL13(t, v):
    r = 0
    for k in range(14, -1, -1):
        r = r * t + pval(NUML13_TPOLY[k], v)
    return r

def Dstar(t, v):
    p = t
    for i in range(12):
        p *= (t * v - i)
    return p

def dNum(t, v, k):
    """D^k NumL13 at t via binomial sum (k <= 14)."""
    s = 0
    for j in range(k + 1):
        if (k - j) % 2 == 0:
            s += comb(k, j) * NumL13(t + j, v)
        else:
            s -= comb(k, j) * NumL13(t + j, v)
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

# D_K_CS[k] = d_k(v) = D^k NumL13(4, v) as v-polynomial, k = 0..13.
def _build_dk():
    cs = list(NUML13_TPOLY)
    res = []
    for k in range(15):
        val = [0]
        for j, c in enumerate(cs):
            if any(x != 0 for x in c):
                val = vadd(val, vscale(c, 4**j))
        res.append(val)
        cs = tpoly_delta(cs)
    return res
D_K_CS = _build_dk()

E_TABLE = {2: 26, 3: 61, 4: 272}
M_TABLE = {2: 9, 3: 11, 4: 13}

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

# below(t, v) via the Pascal form: V >= 1 <=> C*Num + 23 D* >= 0
def below_fast(t, v):
    N = t * (v + 1)
    return C(N - 13, t - 1) * NumL13(t, v) + 23 * Dstar(t, v) >= 0

# H13(t, v) = (tv-12)t^12 - (t+1)(t+2)^12 as t-poly at fixed v (ascending)
def H13_cs(v):
    h = [0]*14
    b12 = [comb(12, j) * 2**(12 - j) for j in range(13)]   # (t+2)^12
    for j in range(13):
        h[j + 1] += b12[j]
        h[j] += b12[j]
    cs = [0]*14
    cs[13] += v
    cs[12] += -12
    for j in range(14):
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

@gate("G2_lemma_P_L13")
def g2():
    # hardcoded table == independent constructor (build_NumL_a(12), K8303 G6)
    built = build_NumL_a(13)
    assert len(built) == len(NUML13_TPOLY), (len(built), len(NUML13_TPOLY))
    for k in range(len(NUML13_TPOLY)):
        assert built[k] == NUML13_TPOLY[k], (k, built[k], NUML13_TPOLY[k])
        CHECKS[0] += 1
    # Pascal identity on grid
    for t in range(13, 41):
        for w in range(4, 16):
            v = w - 2
            N = t * (w - 1)
            V = V_raw(t, w)
            Ds = Dstar(t, v)
            assert Ds > 0, (t, w)
            n = N - 13
            assert n - t + 1 == t * v - 12, (t, w)
            lhs = V * Ds
            rhs = C(n, t - 1) * NumL13(t, v) + 24 * Ds
            assert lhs == rhs, (t, w)
            CHECKS[0] += 2
    # t^13 lead: A14(v) and its structural form
    for v in range(1, 15):
        assert pval(NUML13_TPOLY[14], v) == A14(v), v
        assert A14(v) == 2*v**3*(v+1)**9 - (v+1)**12 - v**12, v
        CHECKS[0] += 2
    # D^13 constant
    for v in range(1, 15):
        assert dNum(4, v, 14) == 87178291200 * A14(v), v
        assert dNum(9, v, 14) == dNum(4, v, 14), v
        CHECKS[0] += 2
    # t^0 coefficient zero
    for v in range(2, 5):
        assert NumL13(0, v) == 0, v
        CHECKS[0] += 1

@gate("G3_lemma_U13up_never_exit")
def g3():
    # d_k identities: symbolic v-polys match binomial-sum evaluation
    for k in range(0, 15):
        for v in range(2, 41):
            assert pval(D_K_CS[k], v) == dNum(4, v, k), (k, v)
            CHECKS[0] += 1
    # universal positivity for v >= 5 (sound dominance bound + grid [5, nb))
    for k in range(0, 15):
        nb = positive_forall_ge(D_K_CS[k], 5)
        BOUNDS[f"up_d{k}_nb"] = nb
        assert nb <= 4000, (k, nb)
        CHECKS[0] += 1
    # D^14 > 0 for v >= 5
    nbA = positive_forall_ge(A14_CS, 5)
    BOUNDS["up_A14_nb"] = nbA
    # direct grid corroboration far beyond nb
    for v in range(5, 2001):
        assert A14(v) > 0, v
        CHECKS[0] += 1
    for k in range(0, 15):
        for v in range(5, 2001):
            assert pval(D_K_CS[k], v) > 0, (k, v)
            CHECKS[0] += 1
    # step identity D^k(t+1) = D^k(t) + D^{k+1}(t)
    for k in range(0, 14):
        for v in range(5, 25):
            for t in range(4, 30):
                assert dNum(t + 1, v, k) == dNum(t, v, k) + dNum(t, v, k + 1), (k, v, t)
                CHECKS[0] += 1
    # ascending corroboration: Num positive and increasing on [4, 300]
    for v in range(5, 41):
        prev = NumL13(4, v)
        assert prev > 0, v
        for t in range(5, 301):
            cur = NumL13(t, v)
            assert cur > prev, (v, t)
            prev = cur
        CHECKS[0] += 1
    # V-level: V >= 24 on a grid
    for v in range(5, 26):
        w = v + 2
        for t in range(4, 81):
            assert V_raw(t, w) >= 24, (v, t)
            CHECKS[0] += 1
    # engine end-to-end
    for v in range(5, 21):
        w = v + 2
        for t in (4, 10, 50, 100):
            rows = profile_of(DEFS, t, w)
            assert B_of(rows, t) is not None and B_of(rows, t) < phi5(t, w), (v, t)
            CHECKS[0] += 1

@gate("G4_lemma_U13down_finite_classes")
def g4():
    for v in range(2, 5):
        e = E_TABLE[v]
        m = M_TABLE[v]
        BOUNDS[f"v{v}_m"] = m
        # (1) m(v) structure (v=2 boundary case: d_0(4,2) = 0 exactly;
        # Num(4,2) = 0 still seeds the single crossing Num >= 0 on [4, e])
        assert dNum(4, v, 0) >= 0, (v, 0)
        if v == 2:
            assert dNum(4, 2, 0) == 0, (v, 0)
        CHECKS[0] += 1
        for k in range(1, m + 1):
            assert dNum(4, v, k) > 0, (v, k)
            CHECKS[0] += 1
        for k in range(m + 1, 15):
            assert dNum(4, v, k) < 0, (v, k)
            CHECKS[0] += 1
        assert A14(v) < 0, v
        CHECKS[0] += 1
        # (2) D^k < 0 on [4, 400] for k > m (descending induction corroboration)
        for k in range(m + 1, 15):
            for t in range(4, 401):
                assert dNum(t, v, k) < 0, (v, k, t)
                CHECKS[0] += 1
        # (3) tail dominations
        cs_t = [pval(NUML13_TPOLY[k], v) for k in range(15)]
        nb_num = nb_per_term(cs_t, False)
        BOUNDS[f"v{v}_nbNum"] = nb_num
        assert nb_num <= 500000, (v, nb_num)
        cs_m = list(NUML13_TPOLY)
        for _ in range(m):
            cs_m = tpoly_delta(cs_m)
        cs_m_v = [pval(c, v) for c in cs_m]
        nb_m = nb_per_term(cs_m_v, False)
        BOUNDS[f"v{v}_nbDm"] = nb_m
        assert nb_m <= 500000, (v, nb_m)
        # (4) single crossings: Num >= 0 exactly on [4, e]; D^m + then -
        states = [1 if NumL13(t, v) >= 0 else 0 for t in range(4, nb_num + 1)]
        trans = [i for i in range(1, len(states)) if states[i] != states[i - 1]]
        assert len(trans) == 1 and states[0] == 1, (v, trans)
        assert trans[0] + 4 - 1 == e, (v, trans, e)
        assert NumL13(e, v) >= 0 and NumL13(e + 1, v) < 0, (v, e)
        CHECKS[0] += 4
        stm = [1 if tpoly_at(cs_m, t, v) >= 0 else 0 for t in range(4, nb_m + 1)]
        transm = [i for i in range(1, len(stm)) if stm[i] != stm[i - 1]]
        assert len(transm) == 1 and stm[0] == 1, (v, "Dm", transm)
        CHECKS[0] += 1
        # intermediate D^k (k < m) single crossing
        cs_k = list(NUML13_TPOLY)
        for k in range(0, m):
            stk = [1 if tpoly_at(cs_k, t, v) >= 0 else 0
                   for t in range(4, min(nb_num, 4000) + 1)]
            trk = [i for i in range(1, len(stk)) if stk[i] != stk[i - 1]]
            assert len(trk) == 1 and stk[0] == 1, (v, k, trk)
            CHECKS[0] += 1
            cs_k = tpoly_delta(cs_k)
        # (5) chain: H12 >= 0 for t >= nb_H; t0 = max(e+1, nb_H); C > 22 D* at t0
        hcs = H13_cs(v)
        nb_h = nb_per_term(hcs, True)
        BOUNDS[f"v{v}_nbH"] = nb_h
        t0 = max(e + 1, nb_h)
        n0 = t0 * (v + 1) - 13
        assert C(n0, t0 - 1) > 23 * Dstar(t0, v), (v, t0)
        BOUNDS[f"v{v}_t0"] = t0
        CHECKS[0] += 1
        # ratio step identities on a grid
        for t in range(t0, t0 + 40):
            n = t * (v + 1) - 13
            assert C(n + v + 1, t) >= C(n, t), (v, t)
            assert C(n, t) * t == C(n, t - 1) * (t * v - 12), (v, t)
            assert Dstar(t + 1, v) * t**13 <= Dstar(t, v) * (t + 1) * (t + 2)**12, (v, t)
            assert (t * v - 12) * t**12 >= (t + 1) * (t + 2)**12, (v, t)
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
        assert E_TABLE[v] == {2: 26, 3: 61, 4: 272}[v]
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
    # phase-boundary contrast: v=4 exits at 272; v=5 never exits
    assert below_fast(272, 4) and not below_fast(273, 4)
    CHECKS[0] += 2
    for t in (273, 2730, 27300):
        assert NumL13(t, 5) > 0, t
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
    (Same constructor as K8303 G6 / K8305-K8308 G2; independence check for a=13.)"""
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
    # A14 = A_a with a=13: structural form already asserted in G2; here the
    # v*(13) = 5 observation grid and the universal small-v closed values.
    for v in range(2, 5):
        assert A14(v) < 0, v
        CHECKS[0] += 1
    for v in range(5, 2001):
        assert A14(v) > 0, v
        CHECKS[0] += 1
    # universal closed values (general ladder lead lemma, K8303):
    # A_a(2) = -11*3^{a-4} - 2^{a-1}, A_a(3) = -10*4^{a-4} - 3^{a-1}
    assert A14(2) == -11 * 3**9 - 2**12, A14(2)
    assert A14(3) == -10 * 4**9 - 3**12, A14(3)
    CHECKS[0] += 2
    # v^{a-1} coefficient 0 and v^{a-2} coefficient a-7 (a=13: v^12 -> 0, v^11 -> 6)
    assert A14_CS[12] == 0 and A14_CS[11] == 6, A14_CS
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
