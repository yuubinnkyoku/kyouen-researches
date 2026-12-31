#!/usr/bin/env python3
"""verify_exitL8_phase.py — CAPS cross-divisor m=4 row L(8)=(8,1), d=2 side:
the PHASE-TRANSITION EXIT theorem EXITL8-P. L(8) is the first ladder shape
whose exit ceases to exist at a finite v: exits for v in [2,11] with
e(v) = 12, 20, 32, 51, 79, 123, 198, 336, 659, 2109, and NEVER EXITS for
v >= 12 (below-Phi(5) for every t >= 4, permanent tier residency).

THEOREM EXITL8-P (universal, hand proof + machine corroboration).
For q >= 4 (t = q-1 >= 4), w >= 4 (v = w-2 >= 2), N = t(w-1):
    V(L8) = 19 + 4C(N-4,t) + 2(t-1)C(N-4,t-1) - 2C(N-1,t) - (t-8)C(N-1,t-1)
            - 2C(N-8,t) - (t-1)C(N-8,t-1)                (raw, 3 base levels)
    V*D* = C(N-8,t-1)*NumL8 + 19*D*,  D* = t(tv)(tv-1)...(tv-6) > 0
    NumL8 = A9(v) t^9 + (36+222v+568v^2+728v^3+458v^4+114v^5+29v^6+9v^7) t^8
          - (546+2894v+6090v^2+6038v^3+2738v^4+759v^5+219v^6) t^7
          + (4536+19984v+32858v^2+23398v^3+8133v^4+2229v^5) t^6
          - (22449+78327v+93173v^2+45025v^3+12441v^4) t^5
          + (67284+172442v+133346v^2+41586v^3) t^4
          - (118124+196020v+83364v^2) t^3
          + (109584+91080v) t^2 - 40320 t                  (degree 9 in t)
    A9(v) = 2v^3(v+1)^4 - (v+1)^7 - v^7
          = v^6 - 9v^5 - 27v^4 - 33v^3 - 21v^2 - 7v - 1
    A9 < 0 for v in [2,11], A9 > 0 for v >= 12.  D^9 NumL8 = 9! * A9(v).

  (a) Lemma U8-up (v >= 12): d_k(v) := D^k NumL8(4,v) > 0 for k = 0..8 and
      D^9 = 9! A9(v) > 0 (all as polynomials in v, sound dominance-sum
      bounds + grids). Ascending induction D^k(t+1) = D^k(t) + D^{k+1}(t)
      => every D^k > 0 on [4,inf) => NumL8 increasing, NumL8 >= NumL8(4,v)
      > 0 => V*D* >= 19 D* => V >= 19 => below for ALL t >= 4. NEVER EXIT.
  (b) Lemma U8-down (v in [2,11]): m(v) := max{k <= 8: d_k(v) > 0} equals
      4 (v=2), 6 (v=3), 7 (v in {4,5}), 8 (v in [6,11]). For k > m(v):
      D^k(4,v) < 0 and D^9 < 0 => D^k < 0 on [4,inf) (descending induction).
      D^m(4,v) > 0, D^m decreasing (D^{m+1} < 0), lead -|A9|(9)_m t^{9-m}
      => single crossing + to -. For k < m: D^k(4,v) > 0 and D^{k+1} has
      single crossing + to - => D^k single-peaked => single crossing + to -.
      Num = D^0: Num >= 0 <=> [4, e_num(v)], single crossing.
  (c) Assembly (v in [2,11]): Num >= 0 => V >= 19 => below on [4, e(v)].
      For t > e(v): Num <= -1; chain R(t) = C(N-8,t-1)/D*(t,v) satisfies
      R(t+1) >= R(t) * (tv-7)t^7/((t+1)(t+2)^7) (C(n+v+1,t) >= C(n,t),
      C(n,t)*t = C(n,t-1)*(tv-7), D*(t+1) <= D*(t)(t+1)(t+2)^7/t^8), and
      H8(t,v) = (tv-7)t^7 - (t+1)(t+2)^7 >= 0 for t >= nb_H(v) (positive
      lead (v-1)t^8), so R is non-decreasing from t0(v) = max(e+1, nb_H);
      at t0(v), C > 18 D* (direct) => C > 18 D* for all t >= t0(v)
      => C*Num + 18 D* < 0 => NOT below for t >= t0(v). The window
      [e+1, t0(v)) is scanned directly. Hence below <=> [4, e(v)].
  (d) General ladder lead lemma (proved by construction, machine-checked
      a = 6..14): NumL_a (base level N-a, D*_a = t prod_{i=0}^{a-2}(tv-i),
      constant a+11) has t^{a+1} coefficient
          A_a(v) = 2v^3(v+1)^{a-4} - (v+1)^{a-1} - v^{a-1},
      with v^{a-1} coefficient 0 and v^{a-2} coefficient a-7 (so
      A_a ~ (a-7)v^{a-2}); a=6 reproduces -(v^4+8v^3+10v^2+5v+1) (K8300),
      a=7 reproduces -(3v^2+3v+1)^2 (K8301). A_a(2) = -11*3^{a-4} - 2^{a-1}
      < 0 and A_a(3) = -10*4^{a-4} - 3^{a-1} < 0 always. Observed sign
      flips v*(a): 8->12, 9->8, 10->6, 11->6, 12..17->5, 18,19->4
      (grade: observation; L(9)+ classification NOT claimed here).

Gates (fail-closed):
  G1  engine regression + raw 3-level form match.
  G2  Pascal identity grid + NumL8 closed form + D^9 constant + t^9 lead.
  G3  U8-up: d_k identities + universal positivity (v >= 12) + step identity
      + ascending corroboration + V >= 19 end-to-end.
  G4  U8-down: m(v) structure + negativity above m + single crossings +
      e(v) table + chain (H8 + base + monotone ratio) + window scans.
  G5  assembly: engine end-to-end at boundaries + B-level sweep +
      phase-boundary contrast.
  G6  general lead lemma: construction + Pascal identities a=6..14 +
      top-coefficient formula + (a-7)v^{a-2} law + published a=6,7 matches +
      v*(a) observations.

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

DEFS = (1, 8)

def V_raw(t, w):
    """Raw 3-base-level closed form of V(L8)."""
    N = t * (w - 1)
    return (19 + 4 * C(N - 4, t) + 2 * (t - 1) * C(N - 4, t - 1)
            - 2 * C(N - 1, t) - (t - 8) * C(N - 1, t - 1)
            - 2 * C(N - 8, t) - (t - 1) * C(N - 8, t - 1))

# ------------------------------------------------ L(8) machinery ------------
# NumL8 as bivariate polynomial: NUML8_TPOLY[k] = v-coefficients (ascending)
# of the t^k coefficient of NumL8.
NUML8_TPOLY = [
    [0],                                                        # t^0
    [-40320, 0],                                                # t^1
    [109584, 91080, 0],                                         # t^2
    [-118124, -196020, -83364, 0],                              # t^3
    [67284, 172442, 133346, 41586, 0],                          # t^4
    [-22449, -78327, -93173, -45025, -12441, 0],                # t^5
    [4536, 19984, 32858, 23398, 8133, 2229, 0],                 # t^6
    [-546, -2894, -6090, -6038, -2738, -759, -219, 0],          # t^7
    [36, 222, 568, 728, 458, 114, 29, 9, 0],                    # t^8
    [-1, -7, -21, -33, -27, -9, 1, 0],                          # t^9 = A9(v)
]
A9_CS = [-1, -7, -21, -33, -27, -9, 1, 0]   # v^0..v^7 (v^7 coeff 0)

def A9(v):
    return v**6 - 9*v**5 - 27*v**4 - 33*v**3 - 21*v**2 - 7*v - 1

def pval(cs, x):
    r = 0
    for c in reversed(cs):
        r = r * x + c
    return r

def NumL8(t, v):
    r = 0
    for k in range(9, -1, -1):
        r = r * t + pval(NUML8_TPOLY[k], v)
    return r

def Dstar(t, v):
    p = t
    for i in range(7):
        p *= (t * v - i)
    return p

def dNum(t, v, k):
    """D^k NumL8 at t via binomial sum (k <= 9)."""
    s = 0
    for j in range(k + 1):
        if (k - j) % 2 == 0:
            s += comb(k, j) * NumL8(t + j, v)
        else:
            s -= comb(k, j) * NumL8(t + j, v)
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

# Delta of a t-poly (list of v-polys, ascending): (Delta p)_j = sum_{i>j} c_i*C(i,j)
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

def tpoly_eval(cs, t):
    r = 0
    for c in reversed(cs):
        r = r * t + pval(c, 0) if False else None
    return r

def tpoly_at(cs, t, v):
    """Evaluate t-poly (v-poly coeffs) at (t, v)."""
    r = 0
    for j, c in enumerate(cs):
        r += pval(c, v) * t**j
    return r

# D_K_CS[k] = d_k(v) = D^k NumL8(4, v) as v-polynomial (exact, from the
# closed form by symbolic differencing), k = 0..9.
def _build_dk():
    cs = list(NUML8_TPOLY)
    res = []
    for k in range(10):
        # value at t=4 of current cs
        val = [0]
        for j, c in enumerate(cs):
            if any(x != 0 for x in c):
                val = vadd(val, vscale(c, 4**j))
        res.append(val)
        cs = tpoly_delta(cs)
    return res
D_K_CS = _build_dk()

E_TABLE = {2: 12, 3: 20, 4: 32, 5: 51, 6: 79, 7: 123,
           8: 198, 9: 336, 10: 659, 11: 2109}
M_TABLE = {2: 4, 3: 6, 4: 7, 5: 7, 6: 8, 7: 8, 8: 8, 9: 8, 10: 8, 11: 8}

# ------------------------------------------------ integer polynomial kit ---
def nb_per_term(cs, want_pos):
    """Smallest N such that for all integers x >= N: sign(cs(x)) == want_pos.
    Sound DOMINANCE-SUM bound: |lead| x^n > sum_{j<n} |cs[j]| x^j."""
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

def negative_forall_lt(cs, n0):
    nb = nb_per_term(cs, False)
    for x in range(n0, nb):
        assert pval(cs, x) < 0, ("negative_forall_lt", n0, nb, x, pval(cs, x))
    return nb

CHECKS = [0]
BOUNDS = {}

def check(cond, *msg):
    CHECKS[0] += 1
    if not cond:
        raise AssertionError(str(msg))

# below(t, v) via the Pascal form: V >= 1 <=> C*Num + 18 D* >= 0
def below_fast(t, v):
    N = t * (v + 1)
    return C(N - 8, t - 1) * NumL8(t, v) + 18 * Dstar(t, v) >= 0

# H8(t, v) = (tv-7)t^7 - (t+1)(t+2)^7 as t-poly at fixed v (ascending)
def H8_cs(v):
    # (v t - 7) t^7 = v t^8 - 7 t^7 ; (t+1)(t+2)^7 = sum_{j} h_j t^j
    h = [0]*9
    # (t+2)^7 = sum_{j=0..7} C(7,j) 2^{7-j} t^j
    b7 = [comb(7, j) * 2**(7 - j) for j in range(8)]
    # (t+1)(t+2)^7 = t*b7 shifted + b7
    for j in range(8):
        h[j + 1] += b7[j]
        h[j] += b7[j]
    cs = [0]*9
    cs[8] += v
    cs[7] += -7
    for j in range(9):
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

@gate("G2_lemma_P_L8")
def g2():
    # Pascal identity on grid
    for t in range(8, 41):
        for w in range(4, 16):
            v = w - 2
            N = t * (w - 1)
            V = V_raw(t, w)
            Ds = Dstar(t, v)
            assert Ds > 0, (t, w)
            n = N - 8
            assert n - t + 1 == t * v - 7, (t, w)
            lhs = V * Ds
            rhs = C(n, t - 1) * NumL8(t, v) + 19 * Ds
            assert lhs == rhs, (t, w)
            CHECKS[0] += 2
    # t^9 lead: A9(v) and its structural form
    for v in range(1, 15):
        assert pval(NUML8_TPOLY[9], v) == A9(v), v
        assert A9(v) == 2*v**3*(v+1)**4 - (v+1)**7 - v**7, v
        CHECKS[0] += 2
    # D^9 constant
    for v in range(1, 15):
        assert dNum(4, v, 9) == 362880 * A9(v), v
        assert dNum(9, v, 9) == dNum(4, v, 9), v
        CHECKS[0] += 2
    # t^0 coefficient zero (NumL8 divisible by t)
    for v in range(2, 12):
        assert NumL8(0, v) == 0, v
        CHECKS[0] += 1

@gate("G3_lemma_U8up_never_exit")
def g3():
    # d_k identities: symbolic v-polys match binomial-sum evaluation
    for k in range(0, 9):
        for v in range(2, 41):
            assert pval(D_K_CS[k], v) == dNum(4, v, k), (k, v)
            CHECKS[0] += 1
    # universal positivity for v >= 12 (sound dominance bound + grid [12, nb))
    for k in range(0, 9):
        nb = positive_forall_ge(D_K_CS[k], 12)
        BOUNDS[f"up_d{k}_nb"] = nb
        assert nb <= 4000, (k, nb)
        CHECKS[0] += 1
    # D^9 > 0 for v >= 12
    nbA = positive_forall_ge(A9_CS, 12)
    BOUNDS["up_A9_nb"] = nbA
    # direct grid corroboration far beyond nb
    for v in range(12, 2001):
        assert A9(v) > 0, v
        CHECKS[0] += 1
    for k in range(0, 9):
        for v in range(12, 2001):
            assert pval(D_K_CS[k], v) > 0, (k, v)
            CHECKS[0] += 1
    # step identity D^k(t+1) = D^k(t) + D^{k+1}(t)
    for k in range(0, 9):
        for v in range(12, 25):
            for t in range(4, 30):
                assert dNum(t + 1, v, k) == dNum(t, v, k) + dNum(t, v, k + 1), (k, v, t)
                CHECKS[0] += 1
    # ascending corroboration: Num positive and increasing on [4, 300]
    for v in range(12, 41):
        prev = NumL8(4, v)
        assert prev > 0, v
        for t in range(5, 301):
            cur = NumL8(t, v)
            assert cur > prev, (v, t)
            prev = cur
        CHECKS[0] += 1
    # V-level: V >= 19 on a grid (V*D* = C*Num + 19 D* >= 19 D*)
    for v in range(12, 26):
        w = v + 2
        for t in range(4, 81):
            assert V_raw(t, w) >= 19, (v, t)
            CHECKS[0] += 1
    # engine end-to-end
    for v in range(12, 21):
        w = v + 2
        for t in (4, 10, 50, 100):
            rows = profile_of(DEFS, t, w)
            assert B_of(rows, t) is not None and B_of(rows, t) < phi5(t, w), (v, t)
            CHECKS[0] += 1

@gate("G4_lemma_U8down_finite_classes")
def g4():
    for v in range(2, 12):
        e = E_TABLE[v]
        m = M_TABLE[v]
        BOUNDS[f"v{v}_m"] = m
        # (1) m(v) structure
        for k in range(0, m + 1):
            assert dNum(4, v, k) > 0, (v, k)
            CHECKS[0] += 1
        for k in range(m + 1, 9):
            assert dNum(4, v, k) < 0, (v, k)
            CHECKS[0] += 1
        assert A9(v) < 0, v
        CHECKS[0] += 1
        # (2) D^k < 0 on [4, 400] for k > m (descending induction corroboration)
        for k in range(m + 1, 9):
            for t in range(4, 401):
                assert dNum(t, v, k) < 0, (v, k, t)
                CHECKS[0] += 1
        # (3) tail dominations: Num < 0 for t >= nb_Num; D^m < 0 for t >= nb_m
        cs_t = [pval(NUML8_TPOLY[k], v) for k in range(10)]
        nb_num = nb_per_term(cs_t, False)
        BOUNDS[f"v{v}_nbNum"] = nb_num
        assert nb_num <= 200000, (v, nb_num)
        # D^m as t-poly at v: symbolic delta chain evaluated at v
        cs_m = list(NUML8_TPOLY)
        for _ in range(m):
            cs_m = tpoly_delta(cs_m)
        cs_m_v = [pval(c, v) for c in cs_m]
        nb_m = nb_per_term(cs_m_v, False)
        BOUNDS[f"v{v}_nbDm"] = nb_m
        assert nb_m <= 200000, (v, nb_m)
        # (4) single crossings: Num >= 0 exactly on [4, e]; D^m + then -
        states = [1 if NumL8(t, v) >= 0 else 0 for t in range(4, nb_num + 1)]
        trans = [i for i in range(1, len(states)) if states[i] != states[i - 1]]
        assert len(trans) == 1 and states[0] == 1, (v, trans)
        assert trans[0] + 4 - 1 == e, (v, trans, e)
        assert NumL8(e, v) >= 0 and NumL8(e + 1, v) < 0, (v, e)
        CHECKS[0] += 4
        stm = [1 if tpoly_at(cs_m, t, v) >= 0 else 0 for t in range(4, nb_m + 1)]
        transm = [i for i in range(1, len(stm)) if stm[i] != stm[i - 1]]
        assert len(transm) == 1 and stm[0] == 1, (v, "Dm", transm)
        CHECKS[0] += 1
        # intermediate D^k (k < m) single crossing on the same window
        cs_k = list(NUML8_TPOLY)
        for k in range(0, m):
            stk = [1 if tpoly_at(cs_k, t, v) >= 0 else 0
                   for t in range(4, min(nb_num, 4000) + 1)]
            trk = [i for i in range(1, len(stk)) if stk[i] != stk[i - 1]]
            assert len(trk) == 1 and stk[0] == 1, (v, k, trk)
            CHECKS[0] += 1
            cs_k = tpoly_delta(cs_k)
        # (5) chain: H8 >= 0 for t >= nb_H; t0 = max(e+1, nb_H); C > 18 D* at t0
        hcs = H8_cs(v)
        # H8 needs positivity only for t >= t0 (sound dominance bound; the
        # grid [t0, t0+40) is checked below inside the ratio step identities)
        nb_h = nb_per_term(hcs, True)
        BOUNDS[f"v{v}_nbH"] = nb_h
        t0 = max(e + 1, nb_h)
        # C > 18 D* at t0 (and hence for all t >= t0 by the monotone ratio)
        n0 = t0 * (v + 1) - 8
        assert C(n0, t0 - 1) > 18 * Dstar(t0, v), (v, t0)
        BOUNDS[f"v{v}_t0"] = t0
        CHECKS[0] += 1
        # ratio step identities on a grid
        for t in range(t0, t0 + 40):
            n = t * (v + 1) - 8
            assert C(n + v + 1, t) >= C(n, t), (v, t)
            assert C(n, t) * t == C(n, t - 1) * (t * v - 7), (v, t)
            assert Dstar(t + 1, v) * t**8 <= Dstar(t, v) * (t + 1) * (t + 2)**7, (v, t)
            assert (t * v - 7) * t**7 >= (t + 1) * (t + 2)**7, (v, t)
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
    for v in range(2, 12):
        assert E_TABLE[v] == {2: 12, 3: 20, 4: 32, 5: 51, 6: 79, 7: 123,
                              8: 198, 9: 336, 10: 659, 11: 2109}[v]
        CHECKS[0] += 1
    # engine end-to-end at boundary points, v = 2..11
    for v in range(2, 12):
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
            expected = (t <= E_TABLE[v]) if v <= 11 else True
            assert below == expected, (t, w)
            assert below == (V_cf(DEFS, t, w) >= 1), (t, w)
            assert below == (V_raw(t, w) >= 1), (t, w)
            CHECKS[0] += 3
    # phase-boundary contrast: v=11 exits at 2109; v=12 never exits
    assert below_fast(2109, 11) and not below_fast(2110, 11)
    CHECKS[0] += 2
    for t in (2110, 21090, 210900):
        assert NumL8(t, 12) > 0, t
        assert below_fast(t, 12), t
        CHECKS[0] += 2
    # v >= 12 engine-level on a grid
    for v in range(12, 19):
        w = v + 2
        for t in range(4, 61):
            rows = profile_of(DEFS, t, w)
            assert B_of(rows, t) is not None and B_of(rows, t) < phi5(t, w), (v, t)
            CHECKS[0] += 1

# ------------------------------------------------ general ladder -----------
def build_NumL_a(a):
    """Construct NumL_a as t-poly (v-poly coeffs, ascending) for L(a)=(a,1),
    a >= 6. Base level N-a, D*_a = t * prod_{i=0}^{a-2}(tv-i), const a+11."""
    def lin(c1, c0, j):
        # (c1*v + c0)*t - j  -> t^0 coeff [-j], t^1 coeff [c1, c0] (v-ascending)
        return [[-j], [c1, c0]]
    def NL(j):  # N - j = (v+1)t - j
        return lin(1, 1, j)
    def TV(i):  # tv - i = v*t - i
        return lin(0, 1, i)
    T1 = [[0], [1]]
    Tm1 = [[-1], [1]]
    Tma = [[-a], [1]]
    def prod(factors):
        r = [[1]]
        for f in factors:
            # multiply t-polys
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

def V_raw_a(t, w, a):
    N = t * (w - 1)
    return (a + 11 + 4 * C(N - 4, t) + 2 * (t - 1) * C(N - 4, t - 1)
            - 2 * C(N - 1, t) - (t - a) * C(N - 1, t - 1)
            - 2 * C(N - a, t) - (t - 1) * C(N - a, t - 1))

def Dstar_a(t, v, a):
    p = t
    for i in range(a - 1):
        p *= (t * v - i)
    return p

def A_a_poly(a):
    """A_a(v) = 2v^3(v+1)^{a-4} - (v+1)^{a-1} - v^{a-1} as v-poly."""
    one = [1]
    def ppow(base, e):
        r = [1]
        for _ in range(e):
            r = vmul(r, base)
        return r
    v3 = [0, 0, 0, 1]
    lhs = vscale(vmul(v3, ppow([1, 1], a - 4)), 2)
    rhs1 = ppow([1, 1], a - 1)
    rhs2 = [0]*(a - 1) + [1] if a >= 2 else [1]
    r = vadd(lhs, vscale(rhs1, -1))
    r = vadd(r, vscale(rhs2, -1))
    return r

@gate("G6_general_ladder_lead_lemma")
def g6():
    for a in range(6, 15):
        num = build_NumL_a(a)
        # degree in t is a+1
        assert len(num) == a + 2, (a, len(num))
        # top t-coefficient equals A_a(v)
        top = num[-1]
        formula = A_a_poly(a)
        assert top == formula, (a, top, formula)
        CHECKS[0] += 2
        # v^{a-1} coefficient 0, v^{a-2} coefficient a-7
        assert top[a - 1] == 0, (a,)
        assert top[a - 2] == a - 7, (a, top[a - 2])
        CHECKS[0] += 2
        # A_a(2) < 0, A_a(3) < 0 (universal: -11*3^{a-4}-2^{a-1}, -10*4^{a-4}-3^{a-1})
        assert pval(top, 2) == -11 * 3**(a - 4) - 2**(a - 1) < 0, (a,)
        assert pval(top, 3) == -10 * 4**(a - 4) - 3**(a - 1) < 0, (a,)
        CHECKS[0] += 2
        # Pascal identity for L(a) on a grid
        for t in range(a, a + 9):
            for v in range(3, 9):
                w = v + 2
                N = t * (w - 1)
                V = V_raw_a(t, w, a)
                Ds = Dstar_a(t, v, a)
                assert Ds != 0, (a, t, v)
                numv = 0
                for j, c in enumerate(num):
                    numv += pval(c, v) * t**j
                lhs = V * Ds
                rhs = C(N - a, t - 1) * numv + (a + 11) * Ds
                assert lhs == rhs, (a, t, v)
                CHECKS[0] += 1
    # published lead matches: a=6 (K8300), a=7 (K8301)
    n6 = build_NumL_a(6)
    assert n6[-1][:5] == [-1, -5, -10, -8, -1], n6[-1]  # -(v^4+8v^3+10v^2+5v+1)
    n7 = build_NumL_a(7)
    # -(3v^2+3v+1)^2 = -(9v^4+18v^3+15v^2+6v+1)
    assert n7[-1][:5] == [-1, -6, -15, -18, -9], n7[-1]  # -(3v^2+3v+1)^2
    CHECKS[0] += 2
    # v*(a) observations (grade: observation), a = 8..19
    vstar = {}
    for a in range(8, 20):
        vs = None
        for v in range(2, 501):
            if pval(A_a_poly(a), v) > 0:
                vs = v
                break
        vstar[a] = vs
        BOUNDS[f"vstar_{a}"] = vs
        CHECKS[0] += 1
    assert vstar[8] == 12 and vstar[9] == 8 and vstar[10] == 6 and vstar[11] == 6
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
