#!/usr/bin/env python3
"""verify_exitL9_phase.py — CAPS cross-divisor m=4 row L(9)=(9,1), d=2 side:
the second finite-v PHASE-TRANSITION EXIT theorem EXITL9-P. L(9) exits for
v in [2,7] with e(v) = 15, 27, 51, 102, 249, 2180 and NEVER EXITS for
v >= 8 (below-Phi(5) for every t >= 4). Second instance of the phase
transition discovered for L(8) (K8303), with the boundary already at v=8
(observed v*(a) law: 12, 8, 6, 6, 5, ... decreasing in a).

THEOREM EXITL9-P (universal, hand proof + machine corroboration).
For q >= 4 (t = q-1 >= 4), w >= 4 (v = w-2 >= 2), N = t(w-1):
    V(L9) = 20 + 4C(N-4,t) + 2(t-1)C(N-4,t-1) - 2C(N-1,t) - (t-9)C(N-1,t-1)
            - 2C(N-9,t) - (t-1)C(N-9,t-1)                (raw, 3 base levels)
    V*D* = C(N-9,t-1)*NumL9 + 20*D*,  D* = t(tv)(tv-1)...(tv-7) > 0
    NumL9 = A10(v) t^10 + (45+322v+986v^2+1616v^3+1472v^4+700v^5+142v^6
             +44v^7+12v^8) t^9 - (870+5468v+14284v^2+19212v^3+13700v^4
             +4990v^5+1420v^6+382v^7) t^8 + (9450+50948v+109752v^2
             +115480v^3+60890v^4+19360v^5+5150v^6) t^7 - (63273+283328v
             +479724v^2+369118v^3+143740v^4+38554v^5) t^6 + (269325
             +956138v+1184102v^2+621680v^3+176366v^4) t^5 - (723680
             +1894812v+1544476v^2+507976v^3) t^4 + (1172700+2003632v
             +900488v^2) t^3 - (1026576+887904v) t^2 + 362880 t   (deg 10)
    A10(v) = 2v^3(v+1)^5 - (v+1)^8 - v^8
           = 2v^7 - 8v^6 - 36v^5 - 60v^4 - 54v^3 - 28v^2 - 8v - 1
    A10 < 0 for v in [2,7], A10 > 0 for v >= 8.  D^10 NumL9 = 10!*A10(v).

  (a) Lemma U9-up (v >= 8): d_k(v) := D^k NumL9(4,v) > 0 for k = 0..10
      and D^10 = 10!*A10(v) > 0 (v-polynomials, sound dominance-sum bounds
      + grids). Ascending induction => every D^k > 0 on [4,inf) => NumL9
      increasing, NumL9 >= NumL9(4,v) > 0 => V*D* >= 20 D* => V >= 20
      => below for ALL t >= 4. NEVER EXIT.
  (b) Lemma U9-down (v in [2,7]): m(v) := max{k <= 10: d_k(v) > 0} equals
      5 (v=2), 7 (v=3), 8 (v=4), 9 (v in [5,7]). For k > m(v): descending
      induction D^k < 0 on [4,inf). D^m positive at 4, decreasing, negative
      lead => single crossing. For k < m: single-peaked => single crossing.
      NumL9 >= 0 <=> [4, e_num(v)].
  (c) Assembly (v in [2,7]): Num >= 0 => V >= 20 => below on [4, e(v)].
      For t > e(v): Num <= -1; chain R(t) = C(N-9,t-1)/D*(t,v):
      R(t+1) >= R(t) * (tv-8)t^8/((t+1)(t+2)^8), and
      H9(t,v) = (tv-8)t^8 - (t+1)(t+2)^8 >= 0 for t >= nb_H(v) (positive
      lead (v-1)t^9), so R non-decreasing from t0(v) = max(e+1, nb_H);
      at t0(v), C > 19 D* (direct) => C > 19 D* for all t >= t0(v)
      => C*Num + 19 D* < 0 => NOT below for t >= t0(v). Window
      [e+1, t0(v)) scanned directly. Hence below <=> [4, e(v)].
  (d) Lead structure: A10(v) = A_a(v) with a=9 in the general ladder lead
      lemma of K8303 (A_a(v) = 2v^3(v+1)^{a-4} - (v+1)^{a-1} - v^{a-1},
      A_a ~ (a-7)v^{a-2}); hardcoded NumL9 table is cross-checked against
      the independent constructor build_NumL_a(9) (coefficient-exact).

Gates (fail-closed):
  G1  engine regression + raw 3-level form match.
  G2  Pascal identity grid + NumL9 closed form (hardcoded == constructor)
      + D^10 constant + t^10 lead + t^0 zero.
  G3  U9-up: d_k identities + universal positivity (v >= 8) + step identity
      + ascending corroboration + V >= 20 end-to-end.
  G4  U9-down: m(v) structure + negativity above m + single crossings +
      e(v) table + chain (H9 + base + monotone ratio) + window scans.
  G5  assembly: engine end-to-end at boundaries + B-level sweep +
      phase-boundary contrast.
  G6  lead structure: A10 structural form + v*(9) = 8 observation grid +
      A_a(2)/A_a(3) closed values.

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

DEFS = (1, 9)

def V_raw(t, w):
    """Raw 3-base-level closed form of V(L9)."""
    N = t * (w - 1)
    return (20 + 4 * C(N - 4, t) + 2 * (t - 1) * C(N - 4, t - 1)
            - 2 * C(N - 1, t) - (t - 9) * C(N - 1, t - 1)
            - 2 * C(N - 9, t) - (t - 1) * C(N - 9, t - 1))

# ------------------------------------------------ L(9) machinery ------------
NUML9_TPOLY = [
    [0],                                                        # t^0
    [362880, 0],                                                # t^1
    [-1026576, -887904, 0],                                     # t^2
    [1172700, 2003632, 900488, 0],                              # t^3
    [-723680, -1894812, -1544476, -507976, 0],                  # t^4
    [269325, 956138, 1184102, 621680, 176366, 0],               # t^5
    [-63273, -283328, -479724, -369118, -143740, -38554, 0],    # t^6
    [9450, 50948, 109752, 115480, 60890, 19360, 5150, 0],       # t^7
    [-870, -5468, -14284, -19212, -13700, -4990, -1420, -382, 0],  # t^8
    [45, 322, 986, 1616, 1472, 700, 142, 44, 12, 0],            # t^9
    [-1, -8, -28, -54, -60, -36, -8, 2, 0],                    # t^10 = A10(v)
]
A10_CS = [-1, -8, -28, -54, -60, -36, -8, 2, 0]   # v^0..v^8 (v^8 coeff 0)

def A10(v):
    return 2*v**7 - 8*v**6 - 36*v**5 - 60*v**4 - 54*v**3 - 28*v**2 - 8*v - 1

def pval(cs, x):
    r = 0
    for c in reversed(cs):
        r = r * x + c
    return r

def NumL9(t, v):
    r = 0
    for k in range(10, -1, -1):
        r = r * t + pval(NUML9_TPOLY[k], v)
    return r

def Dstar(t, v):
    p = t
    for i in range(8):
        p *= (t * v - i)
    return p

def dNum(t, v, k):
    """D^k NumL9 at t via binomial sum (k <= 10)."""
    s = 0
    for j in range(k + 1):
        if (k - j) % 2 == 0:
            s += comb(k, j) * NumL9(t + j, v)
        else:
            s -= comb(k, j) * NumL9(t + j, v)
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

# D_K_CS[k] = d_k(v) = D^k NumL9(4, v) as v-polynomial, k = 0..10.
def _build_dk():
    cs = list(NUML9_TPOLY)
    res = []
    for k in range(11):
        val = [0]
        for j, c in enumerate(cs):
            if any(x != 0 for x in c):
                val = vadd(val, vscale(c, 4**j))
        res.append(val)
        cs = tpoly_delta(cs)
    return res
D_K_CS = _build_dk()

E_TABLE = {2: 15, 3: 27, 4: 51, 5: 102, 6: 249, 7: 2180}
M_TABLE = {2: 5, 3: 7, 4: 8, 5: 9, 6: 9, 7: 9}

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

# below(t, v) via the Pascal form: V >= 1 <=> C*Num + 19 D* >= 0
def below_fast(t, v):
    N = t * (v + 1)
    return C(N - 9, t - 1) * NumL9(t, v) + 19 * Dstar(t, v) >= 0

# H9(t, v) = (tv-8)t^8 - (t+1)(t+2)^8 as t-poly at fixed v (ascending)
def H9_cs(v):
    h = [0]*10
    b8 = [comb(8, j) * 2**(8 - j) for j in range(9)]   # (t+2)^8
    for j in range(9):
        h[j + 1] += b8[j]
        h[j] += b8[j]
    cs = [0]*10
    cs[9] += v
    cs[8] += -8
    for j in range(10):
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

@gate("G2_lemma_P_L9")
def g2():
    # hardcoded table == independent constructor (build_NumL_a(9), K8303 G6)
    built = build_NumL_a(9)
    assert len(built) == len(NUML9_TPOLY), (len(built), len(NUML9_TPOLY))
    for k in range(len(NUML9_TPOLY)):
        assert built[k] == NUML9_TPOLY[k], (k, built[k], NUML9_TPOLY[k])
        CHECKS[0] += 1
    # Pascal identity on grid
    for t in range(9, 41):
        for w in range(4, 16):
            v = w - 2
            N = t * (w - 1)
            V = V_raw(t, w)
            Ds = Dstar(t, v)
            assert Ds > 0, (t, w)
            n = N - 9
            assert n - t + 1 == t * v - 8, (t, w)
            lhs = V * Ds
            rhs = C(n, t - 1) * NumL9(t, v) + 20 * Ds
            assert lhs == rhs, (t, w)
            CHECKS[0] += 2
    # t^10 lead: A10(v) and its structural form
    for v in range(1, 15):
        assert pval(NUML9_TPOLY[10], v) == A10(v), v
        assert A10(v) == 2*v**3*(v+1)**5 - (v+1)**8 - v**8, v
        CHECKS[0] += 2
    # D^10 constant
    for v in range(1, 15):
        assert dNum(4, v, 10) == 3628800 * A10(v), v
        assert dNum(9, v, 10) == dNum(4, v, 10), v
        CHECKS[0] += 2
    # t^0 coefficient zero
    for v in range(2, 8):
        assert NumL9(0, v) == 0, v
        CHECKS[0] += 1

@gate("G3_lemma_U9up_never_exit")
def g3():
    # d_k identities: symbolic v-polys match binomial-sum evaluation
    for k in range(0, 11):
        for v in range(2, 41):
            assert pval(D_K_CS[k], v) == dNum(4, v, k), (k, v)
            CHECKS[0] += 1
    # universal positivity for v >= 8 (sound dominance bound + grid [8, nb))
    for k in range(0, 11):
        nb = positive_forall_ge(D_K_CS[k], 8)
        BOUNDS[f"up_d{k}_nb"] = nb
        assert nb <= 4000, (k, nb)
        CHECKS[0] += 1
    # D^10 > 0 for v >= 8
    nbA = positive_forall_ge(A10_CS, 8)
    BOUNDS["up_A10_nb"] = nbA
    # direct grid corroboration far beyond nb
    for v in range(8, 2001):
        assert A10(v) > 0, v
        CHECKS[0] += 1
    for k in range(0, 11):
        for v in range(8, 2001):
            assert pval(D_K_CS[k], v) > 0, (k, v)
            CHECKS[0] += 1
    # step identity D^k(t+1) = D^k(t) + D^{k+1}(t)
    for k in range(0, 10):
        for v in range(8, 25):
            for t in range(4, 30):
                assert dNum(t + 1, v, k) == dNum(t, v, k) + dNum(t, v, k + 1), (k, v, t)
                CHECKS[0] += 1
    # ascending corroboration: Num positive and increasing on [4, 300]
    for v in range(8, 41):
        prev = NumL9(4, v)
        assert prev > 0, v
        for t in range(5, 301):
            cur = NumL9(t, v)
            assert cur > prev, (v, t)
            prev = cur
        CHECKS[0] += 1
    # V-level: V >= 20 on a grid
    for v in range(8, 26):
        w = v + 2
        for t in range(4, 81):
            assert V_raw(t, w) >= 20, (v, t)
            CHECKS[0] += 1
    # engine end-to-end
    for v in range(8, 21):
        w = v + 2
        for t in (4, 10, 50, 100):
            rows = profile_of(DEFS, t, w)
            assert B_of(rows, t) is not None and B_of(rows, t) < phi5(t, w), (v, t)
            CHECKS[0] += 1

@gate("G4_lemma_U9down_finite_classes")
def g4():
    for v in range(2, 8):
        e = E_TABLE[v]
        m = M_TABLE[v]
        BOUNDS[f"v{v}_m"] = m
        # (1) m(v) structure
        for k in range(0, m + 1):
            assert dNum(4, v, k) > 0, (v, k)
            CHECKS[0] += 1
        for k in range(m + 1, 11):
            assert dNum(4, v, k) < 0, (v, k)
            CHECKS[0] += 1
        assert A10(v) < 0, v
        CHECKS[0] += 1
        # (2) D^k < 0 on [4, 400] for k > m (descending induction corroboration)
        for k in range(m + 1, 11):
            for t in range(4, 401):
                assert dNum(t, v, k) < 0, (v, k, t)
                CHECKS[0] += 1
        # (3) tail dominations
        cs_t = [pval(NUML9_TPOLY[k], v) for k in range(11)]
        nb_num = nb_per_term(cs_t, False)
        BOUNDS[f"v{v}_nbNum"] = nb_num
        assert nb_num <= 500000, (v, nb_num)
        cs_m = list(NUML9_TPOLY)
        for _ in range(m):
            cs_m = tpoly_delta(cs_m)
        cs_m_v = [pval(c, v) for c in cs_m]
        nb_m = nb_per_term(cs_m_v, False)
        BOUNDS[f"v{v}_nbDm"] = nb_m
        assert nb_m <= 500000, (v, nb_m)
        # (4) single crossings: Num >= 0 exactly on [4, e]; D^m + then -
        states = [1 if NumL9(t, v) >= 0 else 0 for t in range(4, nb_num + 1)]
        trans = [i for i in range(1, len(states)) if states[i] != states[i - 1]]
        assert len(trans) == 1 and states[0] == 1, (v, trans)
        assert trans[0] + 4 - 1 == e, (v, trans, e)
        assert NumL9(e, v) >= 0 and NumL9(e + 1, v) < 0, (v, e)
        CHECKS[0] += 4
        stm = [1 if tpoly_at(cs_m, t, v) >= 0 else 0 for t in range(4, nb_m + 1)]
        transm = [i for i in range(1, len(stm)) if stm[i] != stm[i - 1]]
        assert len(transm) == 1 and stm[0] == 1, (v, "Dm", transm)
        CHECKS[0] += 1
        # intermediate D^k (k < m) single crossing
        cs_k = list(NUML9_TPOLY)
        for k in range(0, m):
            stk = [1 if tpoly_at(cs_k, t, v) >= 0 else 0
                   for t in range(4, min(nb_num, 4000) + 1)]
            trk = [i for i in range(1, len(stk)) if stk[i] != stk[i - 1]]
            assert len(trk) == 1 and stk[0] == 1, (v, k, trk)
            CHECKS[0] += 1
            cs_k = tpoly_delta(cs_k)
        # (5) chain: H9 >= 0 for t >= nb_H; t0 = max(e+1, nb_H); C > 19 D* at t0
        hcs = H9_cs(v)
        nb_h = nb_per_term(hcs, True)
        BOUNDS[f"v{v}_nbH"] = nb_h
        t0 = max(e + 1, nb_h)
        n0 = t0 * (v + 1) - 9
        assert C(n0, t0 - 1) > 19 * Dstar(t0, v), (v, t0)
        BOUNDS[f"v{v}_t0"] = t0
        CHECKS[0] += 1
        # ratio step identities on a grid
        for t in range(t0, t0 + 40):
            n = t * (v + 1) - 9
            assert C(n + v + 1, t) >= C(n, t), (v, t)
            assert C(n, t) * t == C(n, t - 1) * (t * v - 8), (v, t)
            assert Dstar(t + 1, v) * t**9 <= Dstar(t, v) * (t + 1) * (t + 2)**8, (v, t)
            assert (t * v - 8) * t**8 >= (t + 1) * (t + 2)**8, (v, t)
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
    for v in range(2, 8):
        assert E_TABLE[v] == {2: 15, 3: 27, 4: 51, 5: 102, 6: 249, 7: 2180}[v]
        CHECKS[0] += 1
    # engine end-to-end at boundary points, v = 2..7
    for v in range(2, 8):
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
            expected = (t <= E_TABLE[v]) if v <= 7 else True
            assert below == expected, (t, w)
            assert below == (V_cf(DEFS, t, w) >= 1), (t, w)
            assert below == (V_raw(t, w) >= 1), (t, w)
            CHECKS[0] += 3
    # phase-boundary contrast: v=7 exits at 2180; v=8 never exits
    assert below_fast(2180, 7) and not below_fast(2181, 7)
    CHECKS[0] += 2
    for t in (2181, 21810, 218100):
        assert NumL9(t, 8) > 0, t
        assert below_fast(t, 8), t
        CHECKS[0] += 2
    # v >= 8 engine-level on a grid
    for v in range(8, 19):
        w = v + 2
        for t in range(4, 61):
            rows = profile_of(DEFS, t, w)
            assert B_of(rows, t) is not None and B_of(rows, t) < phi5(t, w), (v, t)
            CHECKS[0] += 1

# ------------------------------------------------ general ladder builder --
def build_NumL_a(a):
    """Construct NumL_a as t-poly (v-poly coeffs, ascending) for L(a)=(a,1),
    a >= 6. Base level N-a, D*_a = t * prod_{i=0}^{a-2}(tv-i), const a+11.
    (Same constructor as K8303 G6; used here for the independence check.)"""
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
    # A10 = A_a with a=9: structural form already asserted in G2; here the
    # v*(9) = 8 observation grid and the universal small-v closed values.
    for v in range(2, 8):
        assert A10(v) < 0, v
        CHECKS[0] += 1
    for v in range(8, 2001):
        assert A10(v) > 0, v
        CHECKS[0] += 1
    # universal closed values (general ladder lead lemma, K8303):
    # A_a(2) = -11*3^{a-4} - 2^{a-1}, A_a(3) = -10*4^{a-4} - 3^{a-1}
    assert A10(2) == -11 * 3**5 - 2**8, A10(2)
    assert A10(3) == -10 * 4**5 - 3**8, A10(3)
    CHECKS[0] += 2
    # v^{a-1} coefficient 0 and v^{a-2} coefficient a-7 (a=9: v^8 -> 0, v^7 -> 2)
    assert A10_CS[8] == 0 and A10_CS[7] == 2, A10_CS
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
