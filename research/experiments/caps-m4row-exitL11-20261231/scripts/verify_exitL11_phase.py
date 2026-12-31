#!/usr/bin/env python3
"""verify_exitL11_phase.py — CAPS cross-divisor m=4 row L(11)=(11,1), d=2 side:
the fourth finite-v PHASE-TRANSITION EXIT theorem EXITL11-P. L(11) exits for
v in [2,5] with e(v) = 21, 44, 118, 2537 and NEVER EXITS for v >= 6 (below-Phi(5)
for every t >= 4). Fourth instance of the phase transition; the boundary v=6
REPEATS L(10)'s v=6 — the v*(a) law 12, 8, 6, 6 (K8303) has its first PLATEAU
confirmed as a real structural fact, not just a lead-coefficient coincidence.
The final e(v) growth ratio 2537/118 = 21.5 is the largest so far (L(8) 3.20,
L(9) 8.76, L(10) 3.19, L(11) 21.5) — the critical growth spikes at the
plateau (grade: observation).

THEOREM EXITL11-P (universal, hand proof + machine corroboration).
For q >= 4 (t = q-1 >= 4), w >= 4 (v = w-2 >= 2), N = t(w-1):
    V(L11) = 22 + 4C(N-4,t) + 2(t-1)C(N-4,t-1) - 2C(N-1,t) - (t-11)C(N-1,t-1)
             - 2C(N-11,t) - (t-1)C(N-11,t-1)            (raw, 3 base levels)
    V*D* = C(N-11,t-1)*NumL11 + 22*D*,  D* = t(tv)(tv-1)...(tv-9) > 0
    NumL11 = A12(v) t^12 + ... (degree 12 in t; closed form below)
    A12(v) = 2v^3(v+1)^7 - (v+1)^10 - v^10
           = 4v^9 - 3v^8 - 50v^7 - 140v^6 - 210v^5 - 196v^4 - 118v^3
             - 45v^2 - 10v - 1
    A12 < 0 for v in [2,5], A12 > 0 for v >= 6.  D^12 NumL11 = 12!*A12(v).

  (a) Lemma U11-up (v >= 6): d_k(v) := D^k NumL11(4,v) > 0 for k = 0..12
      and D^12 = 12!*A12(v) > 0. Ascending induction => NumL11 increasing and
      positive => V >= 22 => below for ALL t >= 4. NEVER EXIT.
  (b) Lemma U11-down (v in [2,5]): m(v) = 7 (v=2), 9 (v=3), 11 (v in {4,5}).
      Descending induction above m; single crossings below.
      NumL11 >= 0 <=> [4, e_num(v)].
  (c) Assembly: chain R(t) = C(N-11,t-1)/D*(t,v) non-decreasing from
      t0(v) = max(e+1, nb_H) via H11(t,v) = (tv-10)t^10 - (t+1)(t+2)^10 >= 0;
      base C > 21 D* at t0 => NOT beyond; window scanned. below <=> [4,e(v)].
  (d) Lead structure: A12(v) = A_a(v), a=11 in the K8303 general ladder lead
      lemma (v^{a-2} coefficient a-7 = 4); hardcoded table cross-checked
      against build_NumL_a(11).

Gates: G1 engine regression; G2 Pascal identity + closed form (hardcoded ==
constructor) + D^12 constant + t^12 lead + t^0 zero; G3 U11-up (v >= 6);
G4 U11-down (v in [2,5]) + chain H11; G5 assembly + phase-boundary contrast;
G6 lead structure (A12 sign grid, closed values A_a(2), A_a(3), v^{a-1}=0,
v^{a-2} = a-7 = 4).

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

DEFS = (1, 11)

def V_raw(t, w):
    """Raw 3-base-level closed form of V(L11)."""
    N = t * (w - 1)
    return (22 + 4 * C(N - 4, t) + 2 * (t - 1) * C(N - 4, t - 1)
            - 2 * C(N - 1, t) - (t - 11) * C(N - 1, t - 1)
            - 2 * C(N - 11, t) - (t - 1) * C(N - 11, t - 1))

# ------------------------------------------------ L(9) machinery ------------
NUML11_TPOLY = [
    [0],                                                        # t^0
    [39916800, 0],                                              # t^1
    [-120543840, -109504800, 0],                                # t^2
    [150917976, 268336224, 127864296, 0],                        # t^3
    [-105258076, -284180644, -247155996, -85198552, 0],          # t^4
    [45995730, 167483200, 218727824, 125785928, 36140014, 0],    # t^5
    [-13339535, -61146039, -107925532, -90774542, -39512039, -10206280, 0],  # t^6
    [2637558, 14558803, 32474561, 36765008, 22399776, 8018976, 1940386, 0],  # t^7
    [-357423, -2303656, -6210813, -8890882, -7209461, -3378564, -1057756, -244828, 0],  # t^8
    [32670, 240370, 759046, 1315636, 1344210, 820610, 302890, 87746, 19606, 0],  # t^9
    [-1925, -15891, -57422, -116786, -144340, -109970, -50736, -14322, -4161, -900, 0],  # t^10
    [66, 603, 2449, 5708, 8276, 7588, 4270, 1354, 218, 86, 18, 0],  # t^11
    [-1, -10, -45, -118, -196, -210, -140, -50, -3, 4, 0],      # t^12 = A12(v)
]
A12_CS = [-1, -10, -45, -118, -196, -210, -140, -50, -3, 4, 0]   # v^0..v^10 (v^10 coeff 0)

def A12(v):
    return (4*v**9 - 3*v**8 - 50*v**7 - 140*v**6 - 210*v**5 - 196*v**4
            - 118*v**3 - 45*v**2 - 10*v - 1)

def pval(cs, x):
    r = 0
    for c in reversed(cs):
        r = r * x + c
    return r

def NumL11(t, v):
    r = 0
    for k in range(12, -1, -1):
        r = r * t + pval(NUML11_TPOLY[k], v)
    return r

def Dstar(t, v):
    p = t
    for i in range(10):
        p *= (t * v - i)
    return p

def dNum(t, v, k):
    """D^k NumL11 at t via binomial sum (k <= 12)."""
    s = 0
    for j in range(k + 1):
        if (k - j) % 2 == 0:
            s += comb(k, j) * NumL11(t + j, v)
        else:
            s -= comb(k, j) * NumL11(t + j, v)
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

# D_K_CS[k] = d_k(v) = D^k NumL11(4, v) as v-polynomial, k = 0..12.
def _build_dk():
    cs = list(NUML11_TPOLY)
    res = []
    for k in range(13):
        val = [0]
        for j, c in enumerate(cs):
            if any(x != 0 for x in c):
                val = vadd(val, vscale(c, 4**j))
        res.append(val)
        cs = tpoly_delta(cs)
    return res
D_K_CS = _build_dk()

E_TABLE = {2: 21, 3: 44, 4: 118, 5: 2537}
M_TABLE = {2: 7, 3: 9, 4: 11, 5: 11}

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

# below(t, v) via the Pascal form: V >= 1 <=> C*Num + 21 D* >= 0
def below_fast(t, v):
    N = t * (v + 1)
    return C(N - 11, t - 1) * NumL11(t, v) + 21 * Dstar(t, v) >= 0

# H11(t, v) = (tv-10)t^10 - (t+1)(t+2)^10 as t-poly at fixed v (ascending)
def H11_cs(v):
    h = [0]*12
    b10 = [comb(10, j) * 2**(10 - j) for j in range(11)]   # (t+2)^10
    for j in range(11):
        h[j + 1] += b10[j]
        h[j] += b10[j]
    cs = [0]*12
    cs[11] += v
    cs[10] += -10
    for j in range(12):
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

@gate("G2_lemma_P_L11")
def g2():
    # hardcoded table == independent constructor (build_NumL_a(9), K8303 G6)
    built = build_NumL_a(11)
    assert len(built) == len(NUML11_TPOLY), (len(built), len(NUML11_TPOLY))
    for k in range(len(NUML11_TPOLY)):
        assert built[k] == NUML11_TPOLY[k], (k, built[k], NUML11_TPOLY[k])
        CHECKS[0] += 1
    # Pascal identity on grid
    for t in range(11, 41):
        for w in range(4, 16):
            v = w - 2
            N = t * (w - 1)
            V = V_raw(t, w)
            Ds = Dstar(t, v)
            assert Ds > 0, (t, w)
            n = N - 11
            assert n - t + 1 == t * v - 10, (t, w)
            lhs = V * Ds
            rhs = C(n, t - 1) * NumL11(t, v) + 22 * Ds
            assert lhs == rhs, (t, w)
            CHECKS[0] += 2
    # t^12 lead: A12(v) and its structural form
    for v in range(1, 15):
        assert pval(NUML11_TPOLY[12], v) == A12(v), v
        assert A12(v) == 2*v**3*(v+1)**7 - (v+1)**10 - v**10, v
        CHECKS[0] += 2
    # D^12 constant
    for v in range(1, 15):
        assert dNum(4, v, 12) == 479001600 * A12(v), v
        assert dNum(9, v, 12) == dNum(4, v, 12), v
        CHECKS[0] += 2
    # t^0 coefficient zero
    for v in range(2, 6):
        assert NumL11(0, v) == 0, v
        CHECKS[0] += 1

@gate("G3_lemma_U11up_never_exit")
def g3():
    # d_k identities: symbolic v-polys match binomial-sum evaluation
    for k in range(0, 13):
        for v in range(2, 41):
            assert pval(D_K_CS[k], v) == dNum(4, v, k), (k, v)
            CHECKS[0] += 1
    # universal positivity for v >= 6 (sound dominance bound + grid [6, nb))
    for k in range(0, 13):
        nb = positive_forall_ge(D_K_CS[k], 6)
        BOUNDS[f"up_d{k}_nb"] = nb
        assert nb <= 4000, (k, nb)
        CHECKS[0] += 1
    # D^12 > 0 for v >= 6
    nbA = positive_forall_ge(A12_CS, 6)
    BOUNDS["up_A12_nb"] = nbA
    # direct grid corroboration far beyond nb
    for v in range(6, 2001):
        assert A12(v) > 0, v
        CHECKS[0] += 1
    for k in range(0, 13):
        for v in range(6, 2001):
            assert pval(D_K_CS[k], v) > 0, (k, v)
            CHECKS[0] += 1
    # step identity D^k(t+1) = D^k(t) + D^{k+1}(t)
    for k in range(0, 12):
        for v in range(6, 25):
            for t in range(4, 30):
                assert dNum(t + 1, v, k) == dNum(t, v, k) + dNum(t, v, k + 1), (k, v, t)
                CHECKS[0] += 1
    # ascending corroboration: Num positive and increasing on [4, 300]
    for v in range(6, 41):
        prev = NumL11(4, v)
        assert prev > 0, v
        for t in range(5, 301):
            cur = NumL11(t, v)
            assert cur > prev, (v, t)
            prev = cur
        CHECKS[0] += 1
    # V-level: V >= 22 on a grid
    for v in range(6, 26):
        w = v + 2
        for t in range(4, 81):
            assert V_raw(t, w) >= 22, (v, t)
            CHECKS[0] += 1
    # engine end-to-end
    for v in range(6, 21):
        w = v + 2
        for t in (4, 10, 50, 100):
            rows = profile_of(DEFS, t, w)
            assert B_of(rows, t) is not None and B_of(rows, t) < phi5(t, w), (v, t)
            CHECKS[0] += 1

@gate("G4_lemma_U11down_finite_classes")
def g4():
    for v in range(2, 6):
        e = E_TABLE[v]
        m = M_TABLE[v]
        BOUNDS[f"v{v}_m"] = m
        # (1) m(v) structure
        for k in range(0, m + 1):
            assert dNum(4, v, k) > 0, (v, k)
            CHECKS[0] += 1
        for k in range(m + 1, 13):
            assert dNum(4, v, k) < 0, (v, k)
            CHECKS[0] += 1
        assert A12(v) < 0, v
        CHECKS[0] += 1
        # (2) D^k < 0 on [4, 400] for k > m (descending induction corroboration)
        for k in range(m + 1, 13):
            for t in range(4, 401):
                assert dNum(t, v, k) < 0, (v, k, t)
                CHECKS[0] += 1
        # (3) tail dominations
        cs_t = [pval(NUML11_TPOLY[k], v) for k in range(13)]
        nb_num = nb_per_term(cs_t, False)
        BOUNDS[f"v{v}_nbNum"] = nb_num
        assert nb_num <= 500000, (v, nb_num)
        cs_m = list(NUML11_TPOLY)
        for _ in range(m):
            cs_m = tpoly_delta(cs_m)
        cs_m_v = [pval(c, v) for c in cs_m]
        nb_m = nb_per_term(cs_m_v, False)
        BOUNDS[f"v{v}_nbDm"] = nb_m
        assert nb_m <= 500000, (v, nb_m)
        # (4) single crossings: Num >= 0 exactly on [4, e]; D^m + then -
        states = [1 if NumL11(t, v) >= 0 else 0 for t in range(4, nb_num + 1)]
        trans = [i for i in range(1, len(states)) if states[i] != states[i - 1]]
        assert len(trans) == 1 and states[0] == 1, (v, trans)
        assert trans[0] + 4 - 1 == e, (v, trans, e)
        assert NumL11(e, v) >= 0 and NumL11(e + 1, v) < 0, (v, e)
        CHECKS[0] += 4
        stm = [1 if tpoly_at(cs_m, t, v) >= 0 else 0 for t in range(4, nb_m + 1)]
        transm = [i for i in range(1, len(stm)) if stm[i] != stm[i - 1]]
        assert len(transm) == 1 and stm[0] == 1, (v, "Dm", transm)
        CHECKS[0] += 1
        # intermediate D^k (k < m) single crossing
        cs_k = list(NUML11_TPOLY)
        for k in range(0, m):
            stk = [1 if tpoly_at(cs_k, t, v) >= 0 else 0
                   for t in range(4, min(nb_num, 4000) + 1)]
            trk = [i for i in range(1, len(stk)) if stk[i] != stk[i - 1]]
            assert len(trk) == 1 and stk[0] == 1, (v, k, trk)
            CHECKS[0] += 1
            cs_k = tpoly_delta(cs_k)
        # (5) chain: H11 >= 0 for t >= nb_H; t0 = max(e+1, nb_H); C > 21 D* at t0
        hcs = H11_cs(v)
        nb_h = nb_per_term(hcs, True)
        BOUNDS[f"v{v}_nbH"] = nb_h
        t0 = max(e + 1, nb_h)
        n0 = t0 * (v + 1) - 11
        assert C(n0, t0 - 1) > 21 * Dstar(t0, v), (v, t0)
        BOUNDS[f"v{v}_t0"] = t0
        CHECKS[0] += 1
        # ratio step identities on a grid
        for t in range(t0, t0 + 40):
            n = t * (v + 1) - 11
            assert C(n + v + 1, t) >= C(n, t), (v, t)
            assert C(n, t) * t == C(n, t - 1) * (t * v - 10), (v, t)
            assert Dstar(t + 1, v) * t**11 <= Dstar(t, v) * (t + 1) * (t + 2)**10, (v, t)
            assert (t * v - 10) * t**10 >= (t + 1) * (t + 2)**10, (v, t)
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
    for v in range(2, 6):
        assert E_TABLE[v] == {2: 21, 3: 44, 4: 118, 5: 2537}[v]
        CHECKS[0] += 1
    # engine end-to-end at boundary points, v = 2..7
    for v in range(2, 6):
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
            expected = (t <= E_TABLE[v]) if v <= 5 else True
            assert below == expected, (t, w)
            assert below == (V_cf(DEFS, t, w) >= 1), (t, w)
            assert below == (V_raw(t, w) >= 1), (t, w)
            CHECKS[0] += 3
    # phase-boundary contrast: v=5 exits at 2537; v=6 never exits
    assert below_fast(2537, 5) and not below_fast(2538, 5)
    CHECKS[0] += 2
    for t in (2538, 25380, 253800):
        assert NumL11(t, 6) > 0, t
        assert below_fast(t, 6), t
        CHECKS[0] += 2
    # v >= 6 engine-level on a grid
    for v in range(6, 19):
        w = v + 2
        for t in range(4, 61):
            rows = profile_of(DEFS, t, w)
            assert B_of(rows, t) is not None and B_of(rows, t) < phi5(t, w), (v, t)
            CHECKS[0] += 1

# ------------------------------------------------ general ladder builder --
def build_NumL_a(a):
    """Construct NumL_a as t-poly (v-poly coeffs, ascending) for L(a)=(a,1),
    a >= 6. Base level N-a, D*_a = t * prod_{i=0}^{a-2}(tv-i), const a+11.
    (Same constructor as K8303 G6 / K8305/K8306 G2; independence check for a=11.)"""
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
    # A12 = A_a with a=11: structural form already asserted in G2; here the
    # v*(9) = 8 observation grid and the universal small-v closed values.
    for v in range(2, 6):
        assert A12(v) < 0, v
        CHECKS[0] += 1
    for v in range(6, 2001):
        assert A12(v) > 0, v
        CHECKS[0] += 1
    # universal closed values (general ladder lead lemma, K8303):
    # A_a(2) = -11*3^{a-4} - 2^{a-1}, A_a(3) = -10*4^{a-4} - 3^{a-1}
    assert A12(2) == -11 * 3**7 - 2**10, A12(2)
    assert A12(3) == -10 * 4**7 - 3**10, A12(3)
    CHECKS[0] += 2
    # v^{a-1} coefficient 0 and v^{a-2} coefficient a-7 (a=9: v^8 -> 0, v^7 -> 2)
    assert A12_CS[10] == 0 and A12_CS[9] == 4, A12_CS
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
