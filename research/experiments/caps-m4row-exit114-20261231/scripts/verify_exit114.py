#!/usr/bin/env python3
"""verify_exit114.py — CAPS cross-divisor m=4 row, remaining task (3):
the (1,1,4) exit boundary in closed form (K8177 Theorem A, m=4 analog).

THEOREM EXIT114 (universal). For q >= 4 (t = q-1 >= 4), w >= 4 (v = w-2 >= 2):
  below(1,1,4)(t,w)  <=>  4 <= t <= e(v),
  e(v) = v^2 + floor((6v+55)/9) - delta(v)
  delta(2)=delta(3)=2, delta(4)=delta(5)=delta(6)=1,
  delta(v)=1 for v in {8, 11} or (v % 3 == 0 and 9 <= v <= 42), delta(v)=0 otherwise.

Equivalently, per residue class (k >= 1):
  v=3k+1: e = 9k^2+8k+7   - [k=1]
  v=3k+2: e = 9k^2+14k+11 - (2[k=0] + [k in {1,2,3}])
  v=3k  : e = 9k^2+2k+6   - (2[k=1] + [2<=k<=14])

Proof architecture (hand proof + machine corroboration, exact integers throughout):
  Lemma P  (Pascal form):  V(1,1,4)*D = C(N-5,t-1)*Num + 15*D, where
      u = t*(w-2), D = (u-3)(u-2)(u-1) > 0, and
      Num(t,v) = -(3v+1)t^4 + (3v^3+3v^2+19v+13)t^3 - (21v^2+45v+54)t^2 + (62v+92)t - 68.
  Lemma R  (correction irrelevance):
      Num >= 0  => V >= 15 >= 1 (below).
      Num < 0   => t >= e+1 >= 10, and for t >= 10: C(N-5,t-1) > 14*D
      (chain: C(n,k) >= (n-k+1)^k/k!; (u-3)^3 >= (17/19)^3 (u-1)^3; u >= 2t;
       (2t-3)^(t-4) > 20(t-1)! for t >= 10 by base t=10 + elementary ratio step)
      => V = (C*Num+15D)/D < (15-14) = 1 (not below).  So below <=> Num >= 0.
  Lemma U  (unimodality): with Delta Num(t,v) = Num(t+1,v)-Num(t,v):
      d2Num(t,v) is a downward parabola in t; d2Num(4,v) > 0 (=> 4 between the roots),
      d2Num(v^2,v) < 0 for v >= 3 and vertex <= v^2 (=> larger root r2 <= v^2 for v >= 3;
      v=2 handled by vertex 59/28 < 5 and d2Num(5,2) < 0),
      dNum(4,v) > 0 (=> dNum > 0 on [4,r2], Num increasing there),
      dNum strictly decreasing on [r2, inf) => single sign change p (peak), p < e.
  Endpoint signs (Lemma E): per residue class, Num(e+1) < 0 and dNum(e) < 0 have
      ALL-NEGATIVE coefficient polynomials in k (universal, immediate), and
      Num(e) >= 0 by negative-lead neg_bound + exhaustive finite evaluation.
      Finite correction ranges verified by direct integer evaluation.
  Assembly: Num >= 0 exactly on [4, e(v)]; with Lemma R, below <=> t <= e(v).

Gates (fail-closed; any exception or failed check => FAIL):
  G1  engine regression: raw_S/S_cf/V_cf/B_of consistency for (1,1,4) shapes,
      K8287 normalized V(1,1,4) closed form.
  G2  Lemma P identity on a wide grid (exact big integers).
  G3  Lemma R: every link of the binomial chain (exact), assembled C > 14*D,
      and Num < 0 => not below on grid.
  G4  Lemma U: closed forms of dNum(4,v), d2Num(4,v), d2Num(v^2,v) (identity +
      half-line sign via neg_bound), v=2 parabola, unimodality grid.
  G5  Endpoint signs: residue-class degree-7 polynomials (all-negative checks,
      neg_bound + finite), finite correction cases.
  G6  Assembly: exit bisection vs closed form (v=2..400); engine end-to-end;
      e(v) >= v^2+5 and e(v) >= 9.
  G7  Per-residue quadratic forms; K8287 exit-region observation consistency.

Standard library only. Exact integer arithmetic throughout.
Conventions (K8069/K8086/K8287): t >= 4, w >= 4, N = t(w-1), row profiles,
deficit labels (a_1..a_d) := profile(t-a_1,..,t-a_d,t^(w-d)),
Phi(d) = 2C(N-d+1,t)+(t-1)C(N-d+1,t-1)-2(w-d)+(t-1), B = raw_S // d.
"""
import json
import sys
import time
from math import comb, factorial

START = time.time()
MAX_SECONDS = int(sys.argv[sys.argv.index("--max-seconds") + 1]) if "--max-seconds" in sys.argv else 10 ** 9

def checkpoint(name):
    if time.time() - START > MAX_SECONDS:
        print(f"TIME BUDGET EXCEEDED before {name}", file=sys.stderr)
        sys.exit(3)

# ---------------------------------------------------------------- engine ----
def C(n, k):
    if k < 0 or n < 0 or k > n:
        return 0
    return comb(n, k)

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

# ------------------------------------------------ (1,1,4) exit machinery ----
def Num(t, v):
    """Numerator of the H-ratio of V(1,1,4); denominator D(t,v) > 0."""
    return (-(3 * v + 1) * t ** 4 + (3 * v ** 3 + 3 * v ** 2 + 19 * v + 13) * t ** 3
            - (21 * v ** 2 + 45 * v + 54) * t ** 2 + (62 * v + 92) * t - 68)

def Dden(t, v):
    u = v * t
    return (u - 3) * (u - 2) * (u - 1)

def dNum(t, v):
    return Num(t + 1, v) - Num(t, v)

def d2Num(t, v):
    return Num(t + 2, v) - 2 * Num(t + 1, v) + Num(t, v)

def V_114_norm(t, w):
    """K8287 normalized closed form of V(1,1,4) (base N-5)."""
    N = t * (w - 1)
    return ((4 - t) * C(N - 5, t - 4) + (10 - 3 * t) * C(N - 5, t - 3)
            + 3 * C(N - 5, t - 2) + 3 * C(N - 5, t - 1) + 15)

def delta(v):
    if v in (2, 3):
        return 2
    if v in (4, 5, 6):
        return 1
    if v in (8, 11):
        return 1
    if v % 3 == 0 and 9 <= v <= 42:
        return 1
    return 0

def e_closed(v):
    return v * v + (6 * v + 55) // 9 - delta(v)

def exit_bisect(v):
    """Largest t >= 4 with Num(t,v) >= 0 (assumes single crossing, checked in G4/G6)."""
    hi = 4
    while Num(hi, v) >= 0:
        hi *= 2
    a, b = 4, hi
    while a < b:
        mid = (a + b + 1) // 2
        if Num(mid, v) >= 0:
            a = mid
        else:
            b = mid - 1
    return a

# ------------------------------------------------ integer polynomial kit ---
def padd(a, b):
    n = max(len(a), len(b))
    return [(a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0) for i in range(n)]

def pscale(a, f):
    return [f * x for x in a]

def pmul(a, b):
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            r[i + j] += x * y
    return r

def ppow(a, n):
    r = [1]
    for _ in range(n):
        r = pmul(r, a)
    return r

def pval(cs, x):
    r = 0
    for c in reversed(cs):
        r = r * x + c
    return r

def trim(cs):
    cs = list(cs)
    while cs and cs[-1] == 0:
        cs.pop()
    return cs

def neg_bound(cs):
    """For poly with negative effective lead: n* with cs(n) < 0 for all n >= n*.
    Rigorous sufficient bound: |lead|*n > sum|other coeffs| (n >= 1)."""
    cs = trim(cs)
    assert cs and cs[-1] < 0, f"neg_bound needs negative lead, got {cs}"
    lead = -cs[-1]
    s = sum(abs(c) for c in cs[:-1])
    return s // lead + 2

def negative_forall_ge(cs, n0):
    """Exact: cs(n) < 0 for all integers n >= n0."""
    nb = neg_bound(cs)
    for n in range(n0, max(n0 + 1, nb + 1)):
        if pval(cs, n) >= 0:
            return False
    return True

def positive_forall_ge(cs, n0):
    return negative_forall_ge([-c for c in cs], n0)

def compose_num(tk, vk):
    """Num(T(k), V(k)) as integer polynomial in k (tk, vk = coefficient lists)."""
    T1, T2, T3, T4 = tk, ppow(tk, 2), ppow(tk, 3), ppow(tk, 4)
    V1, V2, V3 = vk, ppow(vk, 2), ppow(vk, 3)
    one = [1]
    r = [0]
    r = padd(r, pscale(pmul(padd(pscale(V1, 3), one), T4), -1))
    r = padd(r, pmul(padd(padd(pscale(V3, 3), pscale(V2, 3)), padd(pscale(V1, 19), [13])), T3))
    r = padd(r, pscale(pmul(padd(padd(pscale(V2, 21), pscale(V1, 45)), [54]), T2), -1))
    r = padd(r, pmul(padd(pscale(V1, 62), [92]), T1))
    r = padd(r, [-68])
    return trim(r)

def compose_dnum(tk, vk):
    """dNum(T(k), V(k)) = Num(T(k)+1, V(k)) - Num(T(k), V(k)) as poly in k."""
    tk1 = padd(tk, [1])
    return padd(compose_num(tk1, vk), pscale(compose_num(tk, vk), -1))

# ------------------------------------------------------------------ gates ---
report = {"gates": {}, "status": "RUNNING"}
def gate(name):
    def deco(fn):
        def run():
            checkpoint(name)
            t0 = time.time()
            try:
                checks, info = fn()
                report["gates"][name] = {"pass": True, "checks": checks,
                                         "seconds": round(time.time() - t0, 2), "info": info}
            except Exception as e:
                report["gates"][name] = {"pass": False, "error": f"{type(e).__name__}: {e}"}
                report["status"] = "FAIL"
                print(json.dumps(report, indent=1))
                sys.exit(1)
        return run
    return deco

@gate("G1_engine_regression")
def g1():
    checks = 0
    # (a) S_cf vs raw engine for (1,1,4) profiles; B and V consistency
    for t in range(4, 18):
        for w in range(4, 12):
            rows = profile_of((1, 1, 4), t, w)
            S = raw_S(rows, t)
            assert S == S_cf((1, 1, 4), t, w), (t, w)
            assert B_of(rows, t) == S // 3
            v = V_cf((1, 1, 4), t, w)
            assert v == 3 * phi5(t, w) - S
            below_engine = B_of(rows, t) < phi5(t, w)
            assert below_engine == (v >= 1), (t, w)
            checks += 4
    # (b) K8287 normalized closed form of V(1,1,4)
    for t in range(4, 30):
        for w in range(4, 16):
            assert V_114_norm(t, w) == V_cf((1, 1, 4), t, w), (t, w)
            checks += 1
    # (c) phi chain sanity
    for t in range(4, 15):
        for w in range(4, 11):
            for d in range(1, 6):
                assert phi(d, t, w) - phi(d + 1, t, w) == (
                    2 * C(t * (w - 1) - d, t - 1) + (t - 1) * C(t * (w - 1) - d, t - 2) - 2)
                checks += 1
    return checks, {"note": "S_cf==raw_S for (1,1,4); B=S//3; below<=>V>=1; V normalized form"}

@gate("G2_lemma_P")
def g2():
    checks = 0
    # V*D = C(N-5,t-1)*Num + 15*D  on a wide grid, exact big integers
    for w in range(4, 30):
        v = w - 2
        for t in range(4, 120):
            N = t * (w - 1)
            V = V_cf((1, 1, 4), t, w)
            D = Dden(t, v)
            lhs = V * D
            rhs = C(N - 5, t - 1) * Num(t, v) + 15 * D
            assert lhs == rhs, (t, w, lhs, rhs)
            checks += 1
    return checks, {"identity": "V(1,1,4)*D = C(N-5,t-1)*Num + 15*D, D=(u-3)(u-2)(u-1), u=t(w-2)",
                    "grid": "t=4..119 x w=4..29"}

@gate("G3_lemma_R")
def g3():
    checks = 0
    # (a) C(n,k) >= (n-k+1)^k / k!  (standard; each factor n-i >= n-k+1)
    for t in range(10, 31):
        for v in range(2, 21):
            u = v * t
            n, k = u + t - 5, t - 1
            assert C(n, k) * factorial(k) >= (n - k + 1) ** k
            assert n - k + 1 == u - 3
            checks += 2
    # (b) domain facts: u >= 2t (v>=2), u >= 20 (t>=10, v>=2)
    for t in range(10, 40):
        for v in range(2, 40):
            assert v * t >= 2 * t and v * t >= 20
    checks += 30 * 38
    # (c) (u-3)/(u-1) >= 17/19 for u >= 20  <=>  2u >= 40 ; and 20*(17/19)^3 > 14
    for u in range(20, 200):
        assert 19 * (u - 3) >= 17 * (u - 1)
        checks += 1
    assert 20 * 17 ** 3 > 14 * 19 ** 3  # 20*(17/19)^3 = 14.33... > 14
    checks += 1
    # (d) (2t-3)^(t-4) > 20(t-1)! for all t >= 10:
    #     base t=10 exact; ratio step (2t-1)^(t-3) > t*(2t-3)^(t-4) is elementary
    #     ((2t-1)/(2t-3))^(t-4) >= 1 and 2t-1 > t); corroborate t up to 300.
    assert (2 * 10 - 3) ** 6 > 20 * factorial(9)
    checks += 1
    for t in range(10, 301):
        assert (2 * t - 3) ** (t - 4) > 20 * factorial(t - 1), t
        assert (2 * t - 1) ** (t - 3) > t * (2 * t - 3) ** (t - 4), t
        checks += 2
    # (e) assembled: C(N-5,t-1) > 14*D for t >= 10, v >= 2 (grid corroboration)
    for t in range(10, 51):
        for v in range(2, 31):
            w = v + 2
            N = t * (w - 1)
            assert C(N - 5, t - 1) > 14 * Dden(t, v), (t, v)
            checks += 1
    # (f) Num < 0  =>  V < 1 (below False) on grid
    neg = 0
    for w in range(4, 26):
        v = w - 2
        for t in range(4, 90):
            if Num(t, v) < 0:
                neg += 1
                assert t >= 10, (t, v)  # in grid, Num<0 only for t>=10 (also proved in G5/G6)
                assert V_cf((1, 1, 4), t, w) < 1, (t, w)
                checks += 1
    # (g) Num >= 0 => V >= 15 (below True) spot
    for t in range(4, 30):
        for w in range(4, 14):
            if Num(t, w - 2) >= 0:
                assert V_cf((1, 1, 4), t, w) >= 15
                checks += 1
    return checks, {"chain": "C >= (u-3)^(t-1)/(t-1)!; (17/19)^3*20 > 14; u >= 2t;"
                             "(2t-3)^(t-4) > 20(t-1)! (t>=10)",
                    "num_negative_grid_points": neg}

@gate("G4_lemma_U")
def g4():
    checks = 0
    # (a) closed forms: dNum(4,v) = 3(61v^3-2v^2-97v+10)
    #     d2Num(4,v) = 2(45v^3+24v^2-213v-10); d2Num(v^2,v) = -18v^5+6v^4+60v^3+30v^2-18v-44
    for v in range(2, 61):
        assert dNum(4, v) == 3 * (61 * v ** 3 - 2 * v ** 2 - 97 * v + 10)
        assert d2Num(4, v) == 2 * (45 * v ** 3 + 24 * v ** 2 - 213 * v - 10)
        checks += 2
    for v in range(3, 61):
        assert d2Num(v * v, v) == (-18 * v ** 5 + 6 * v ** 4 + 60 * v ** 3
                                   + 30 * v ** 2 - 18 * v - 44)
        checks += 1
    # (b) half-line signs (exact: neg_bound + exhaustive finite evaluation)
    assert positive_forall_ge([30, -291, -6, 183], 2)     # dNum(4,v) > 0, v >= 2
    assert positive_forall_ge([-20, -426, 48, 90], 2)    # d2Num(4,v) > 0, v >= 2
    assert positive_forall_ge([-9, -7, 1, 9], 2)         # 9v^3+v^2-7v-9 >= 0 (vertex bound)
    assert negative_forall_ge([-44, -18, 30, 60, 6, -18], 3)  # d2Num(v^2,v) < 0, v >= 3
    checks += 4
    # (c) v=2 parabola: a=-84, b=354, vertex 59/28 < 5, d2Num(5,2) = -362 < 0
    a2, b2 = -84, 354
    assert 2 * a2 * 5 + b2 < 0 * 5  # derivative at 5 negative => vertex < 5 (a2 < 0)
    assert a2 * 25 + b2 * 5 - 32 == -362 < 0
    for t in range(5, 80):
        assert d2Num(t, 2) < 0
        checks += 1
    checks += 2
    # (d) assembled unimodality on grid: exactly one + -> - sign change of dNum
    for v in range(2, 51):
        e = exit_bisect(v)
        signs = []
        for t in range(4, 2 * e + 2):
            d = dNum(t, v)
            signs.append(1 if d > 0 else (-1 if d < 0 else 0))
        nz = [s for s in signs if s != 0]
        trans_down = sum(1 for i in range(len(nz) - 1) if nz[i] == 1 and nz[i + 1] == -1)
        trans_up = sum(1 for i in range(len(nz) - 1) if nz[i] == -1 and nz[i + 1] == 1)
        assert trans_down == 1 and trans_up == 0, (v, trans_down, trans_up)
        assert dNum(4, v) > 0 and dNum(e, v) < 0
        checks += 3
    return checks, {"facts": ["dNum(4,v)=3(61v^3-2v^2-97v+10)>0 (v>=2)",
                              "d2Num(4,v)=2(45v^3+24v^2-213v-10)>0 (v>=2)",
                              "vertex(3v^3+3v^2+7v+9)/(4(3v+1)) <= v^2",
                              "d2Num(v^2,v)<0 (v>=3) => r2(v) <= v^2",
                              "v=2: r2 <= 5 by vertex 59/28 < 5"],
                    "note": "dNum: + on [4,r2], strictly decreasing after => Num unimodal"}

@gate("G5_endpoint_signs")
def g5():
    checks = 0
    info = {}
    # ---------- family 1: v = 3k+1, t0 = 9k^2+8k+7, e = t0 - [k=1] ----------
    tk = [7, 8, 9]
    vk = [1, 3]
    P_e = compose_num(tk, vk)        # Num(t0, 3k+1)
    P_e1 = compose_num(padd(tk, [1]), vk)   # Num(t0+1, 3k+1)
    P_d = compose_dnum(tk, vk)        # dNum(t0, 3k+1)
    assert all(c < 0 for c in P_e1), P_e1   # universal: Num(e+1) < 0 for k >= 1
    assert all(c < 0 for c in P_d), P_d     # universal: dNum(e) < 0 for k >= 1 (k >= 2 used)
    assert positive_forall_ge(P_e, 2)       # Num(e) >= 0 for k >= 2
    for k in range(2, 30):                  # finite corroboration + k=1 correction
        v = 3 * k + 1
        assert Num(9 * k * k + 8 * k + 7, v) >= 0
        assert Num(9 * k * k + 8 * k + 8, v) < 0
        assert dNum(9 * k * k + 8 * k + 7, v) < 0
        checks += 3
    # k=1 (v=4): e = t0-1 = 23
    assert Num(23, 4) >= 0 and Num(24, 4) < 0 and dNum(23, 4) < 0
    checks += 3
    info["F1_deg"] = len(P_e) - 1
    info["F1_neg_bound"] = neg_bound([-c for c in P_e]) if P_e[-1] > 0 else None
    # ---------- family 2: v = 3k+2, t0 = 9k^2+14k+11 ----------
    tk = [11, 14, 9]
    vk = [2, 3]
    P_e = compose_num(tk, vk)
    P_e1 = compose_num(padd(tk, [1]), vk)
    P_d = compose_dnum(tk, vk)
    assert all(c < 0 for c in P_e1)
    assert all(c < 0 for c in P_d)
    assert positive_forall_ge(P_e, 4)       # Num(t0) >= 0 for k >= 4
    for k in range(4, 40):
        v = 3 * k + 2
        assert Num(9 * k * k + 14 * k + 11, v) >= 0
        assert Num(9 * k * k + 14 * k + 12, v) < 0
        assert dNum(9 * k * k + 14 * k + 11, v) < 0
        checks += 3
    for k in (1, 2, 3):                       # corrections delta=1 (v=5,8,11)
        v = 3 * k + 2
        e = 9 * k * k + 14 * k + 10
        assert Num(e, v) >= 0 and Num(e + 1, v) < 0 and dNum(e, v) < 0
        checks += 3
    # k=0 (v=2): delta=2, e = 11-2 = 9
    assert Num(9, 2) >= 0 and Num(10, 2) < 0 and dNum(9, 2) < 0
    checks += 3
    info["F2_deg"] = len(P_e) - 1
    # ---------- family 3: v = 3k, t0 = 9k^2+2k+6 ----------
    tk = [6, 2, 9]
    vk = [0, 3]
    P_e = compose_num(tk, vk)
    P_e1 = compose_num(padd(tk, [1]), vk)
    P_d = compose_dnum(tk, vk)
    assert all(c < 0 for c in P_e1)
    assert all(c < 0 for c in P_d)
    assert positive_forall_ge(P_e, 15)      # Num(t0) >= 0 for k >= 15
    for k in range(15, 60):
        v = 3 * k
        assert Num(9 * k * k + 2 * k + 6, v) >= 0
        assert Num(9 * k * k + 2 * k + 7, v) < 0
        assert dNum(9 * k * k + 2 * k + 6, v) < 0
        checks += 3
    for k in range(2, 15):                    # corrections delta=1 (v=6..42)
        v = 3 * k
        e = 9 * k * k + 2 * k + 5
        assert Num(e, v) >= 0 and Num(e + 1, v) < 0 and dNum(e, v) < 0
        checks += 3
    # k=1 (v=3): delta=2, e = 17-2 = 15
    assert Num(15, 3) >= 0 and Num(16, 3) < 0 and dNum(15, 3) < 0
    checks += 3
    info["F3_deg"] = len(P_e) - 1
    info["F3_neg_bound"] = neg_bound([-c for c in P_e]) if P_e[-1] > 0 else None
    # ---------- left endpoint: Num(4,v) = 12(4v-1)(4v^2-2v-1) > 0, v >= 2 ----------
    for v in range(2, 81):
        assert Num(4, v) == 12 * (4 * v - 1) * (4 * v * v - 2 * v - 1)
        assert Num(4, v) > 0
        checks += 2
    assert positive_forall_ge([12, -24, -144, 192], 2)  # universal half-line form
    checks += 1
    return checks, info

@gate("G6_assembly")
def g6():
    checks = 0
    # (a) exit bisection vs closed form, v = 2..400
    for v in range(2, 401):
        assert exit_bisect(v) == e_closed(v), v
        checks += 1
    # (b) e(v) >= v^2 + 5  and  e(v) >= 9  (assembly side conditions)
    for v in range(2, 401):
        e = e_closed(v)
        assert e - v * v >= 5 and e >= 9
        checks += 2
    # (c) engine end-to-end: below(1,1,4) <=> t <= e(v)
    for v in range(2, 61):
        w = v + 2
        e = e_closed(v)
        ts = set(range(4, min(e, 40) + 1))
        ts |= {e, e + 1, e + 2, e + 3, e + 10}
        for t in sorted(ts):
            if t < 4:
                continue
            below = V_cf((1, 1, 4), t, w) >= 1
            assert below == (t <= e), (t, w, e, below)
            checks += 1
    # (d) B-level check on a smaller grid
    for v in range(2, 25):
        w = v + 2
        e = e_closed(v)
        for t in range(4, min(e, 25) + 1):
            b = B_of(profile_of((1, 1, 4), t, w), t)
            assert (b < phi5(t, w)) == (t <= e)
            checks += 1
    return checks, {"exit_grid": "v=2..400", "engine_grid": "v=2..60 boundary+dense left",
                    "note": "below(1,1,4)(t,w) <=> 4 <= t <= e(w-2)"}

@gate("G7_forms_and_observations")
def g7():
    checks = 0
    # (a) per-residue quadratic forms of e(v)
    for k in range(1, 201):
        v = 3 * k + 1
        expect = 9 * k * k + 8 * k + 7 - (1 if k == 1 else 0)
        assert e_closed(v) == expect
        v = 3 * k + 2
        expect = 9 * k * k + 14 * k + 11 - (1 if k in (1, 2, 3) else 0)
        assert e_closed(v) == expect
        v = 3 * k
        expect = 9 * k * k + 2 * k + 6 - (2 if k == 1 else (1 if 2 <= k <= 14 else 0))
        assert e_closed(v) == expect
        checks += 3
    # v=2 (k=0 of family 2)
    assert e_closed(2) == 9
    checks += 1
    # (b) K8287 exit-region observation consistency
    for t in range(16, 26):
        assert V_cf((1, 1, 4), t, 5) < 1
        checks += 1
    for t in range(24, 34):
        assert V_cf((1, 1, 4), t, 6) < 1
        checks += 1
    for t in range(34, 45):
        assert V_cf((1, 1, 4), t, 7) < 1
        checks += 1
    assert V_cf((1, 1, 4), 15, 5) >= 1 and V_cf((1, 1, 4), 23, 6) >= 1 and V_cf((1, 1, 4), 33, 7) >= 1
    checks += 3
    # (c) onset table (smallest w for which (1,1,4) is below at t=4 is w=4; trivially)
    #     and delta correction census
    delta_ones = [v for v in range(2, 60) if delta(v) == 1]
    assert delta_ones == [4, 5, 6, 8, 9, 11, 12, 15, 18, 21, 24, 27, 30, 33, 36, 39, 42], delta_ones
    assert [v for v in range(2, 60) if delta(v) == 2] == [2, 3]
    checks += 2
    return checks, {"delta_1": delta_ones, "delta_2": [2, 3],
                    "note": "residue-class quadratic forms + K8287 observation regions"}

def main():
    for g in (g1, g2, g3, g4, g5, g6, g7):
        g()
    total = sum(gg["checks"] for gg in report["gates"].values())
    report["status"] = "ALL GATES PASS"
    report["total_checks"] = total
    report["seconds"] = round(time.time() - START, 1)
    out = sys.argv[sys.argv.index("--output") + 1] if "--output" in sys.argv else "output/exit114_verification.json"
    with open(out, "w") as f:
        json.dump(report, f, indent=1)
    print(json.dumps({"status": report["status"], "total_checks": total,
                      "seconds": report["seconds"],
                      "gates": {k: {"pass": v["pass"], "checks": v.get("checks")}
                                for k, v in report["gates"].items()}}, indent=1))

if __name__ == "__main__":
    main()