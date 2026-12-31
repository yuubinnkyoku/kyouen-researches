#!/usr/bin/env python3
"""verify_exit25.py — CAPS cross-divisor m=4 row, d=2 side: the (2,5) exit
boundary in closed form, upgraded from observation (K8295 G7) to a full
universal theorem by completing the missing unimodality lemma.

THEOREM EXIT25 (universal, hand proof + machine corroboration).
For q >= 4 (t = q-1 >= 4), w >= 4 (v = w-2 >= 2):
    below(2,5)(t,w)  <=>  4 <= t <= 3v+1-delta(v)
    delta(v) = 0 (v in [2,4]),  1 (v in [5,12]),  2 (v >= 13).
Linear exit with a piecewise-constant correction that STABILIZES at v = 13
(the transition is explained by the endpoint quartic 9v^3(v-13)+3v^2+117v-44).

Proof architecture (same as K8289/K8290/K8293-EXIT34, exact integers):
  Lemma P25 (Pascal form): u := t(w-2) = tv, D25 := (t-1)(t-2)(t-3) > 0:
      V(2,5)*D25 = C(N-5,t-4)*Num25 + 17*D25
      Num25(t,v) = (5-t)(t-1)(t-2)(t-3) + (13-3t)(u-1)(t-2)(t-1)
                 + (7-t)(u-1)(u-2)(t-1) + 3(u-1)(u-2)(u-3)
      (quartic in t with leading coefficient -(v^2+3v+1) < 0)
  Lemma R25 (correction irrelevance): below <=> Num25 >= 0.
      Num >= 0 => V >= 17 >= 1. Num < 0 => t >= e(v)+1 >= 8, and:
      - (t,v) = (8,2): direct C(19,4) = 3876 > 16*D25(8) = 3360.
      - t >= 9: C(n,t-4) >= (tv)^(t-4)/(t-4)! >= (2t)^(t-4)/(t-4)!
        > 16*(t-1)(t-2)(t-3) = 16*D25 by exact base t=9 (18^5 = 1889568 >
        16*8*7*6*120 = 645120) and the elementary ratio step
        f(t+1)/f(t) >= (2t+2)/t > 1.
      => V < 1.
  Lemma U25 (unimodality — THE new piece; dNum25 is CUBIC in t, so the
  K8293 quadratic-vertex argument does not apply directly; we use d2Num25,
  a DOWNWARD PARABOLA in t whose sign confines dNum's monotonicity):
      dNum25 = -4(v^2+3v+1)t^3 + (9v^3+18v^2+57v+36)t^2
               + (9v^3-30v^2-75v-92)t + (3v^3-18v^2+33v+70)
      d2Num25 = -12(v^2+3v+1)t^2 + (18v^3+24v^2+78v+60)t
               + (18v^3-16v^2-30v-60)        (downward parabola in t)
      (a) dNum(4,v) = 183v^3-106v^2-123v+22 > 0 for v >= 2
          (= 816 at v = 2; neg_bound for v >= 3).
      (b) v = 2: d2Num(4,2) = -328 < 0 and vertex 19/11 < 4, parabola opens
          down => d2Num < 0 on [4, inf) => dNum strictly decreasing there;
          dNum(4,2) > 0 and dNum -> -inf (leading coeff -132 < 0):
          exactly one + -> - crossing. Num unimodal.
      (c) v >= 3: d2Num(4,v) = 90v^3-112v^2-294v-12 > 0
          (direct v in {3,4,5}: 528, 2780, 6968; neg_bound for v >= 6).
          A downward parabola is positive exactly strictly between its two
          real roots r1 < r2, so r1 < 4 < r2. Hence dNum is strictly
          increasing on [4, r2] (dNum > dNum(4) > 0 there) and strictly
          decreasing on [r2, inf) (d2Num < 0 on (r2, inf)); dNum -> -inf:
          exactly one + -> - crossing, in (r2, inf). Num unimodal.
      (d) Num(4,v) = 48v(4v^2-3v+1) > 0 for v >= 1 (discriminant < 0;
          neg_bound + direct).
      => For every v >= 2: Num25 >= 0 exactly on an interval [4, e(v)]
      (Num increases then decreases, positive at 4, -> -inf).
  Lemma E25 (endpoint signs pin e(v) per class):
      Factored endpoints (identities, v >= 2):
        Num(3v-1,v) = (v-1)(450v^3-291v^2-427v+290)
        Num(3v,v)   = -(3v-2)(9v^4-117v^3+3v^2+117v-44)
        Num(3v+1,v) = -3(18v^5-78v^4-25v^3+88v^2-41v+6)
      - v in [2,4] (finite): Num(3v+1,v) >= 0, Num(3v+2,v) < 0
        => e(v) = 3v+1 (delta = 0).
      - v in [5,12] (finite): Num(3v,v) >= 0, Num(3v+1,v) < 0
        => e(v) = 3v (delta = 1).
      - v >= 13 (infinite class, UNIVERSAL):
          Num(3v-1,v) > 0: cubic 450v^3-291v^2-427v+290 > 0 for v >= 3
            (= 8540 at v=3; neg_bound for v >= 4), v-1 > 0.
          Num(3v,v) < 0: 3v-2 > 0 and
            9v^4-117v^3+3v^2+117v-44 = 9v^3(v-13)+3v^2+117v-44 > 0
            for v >= 13 (9v^3(v-13) >= 0; 3v^2+117v-44 > 0 for v >= 1).
        => e(v) = 3v-1 (delta = 2). The delta transition at v = 13 is
        exactly the quartic's sign flip.
  Assembly: below(2,5)(t,w) <=> Num25 >= 0 <=> 4 <= t <= 3v+1-delta(v).
  The exit is LINEAR-with-stabilizing-correction in v (contrast: (3,4)
  3v+4 exactly K8295; d=3 shapes exit quadratically K8289/K8290).

Gates (fail-closed):
  G1  engine regression for (2,5) (+ normalized V form).
  G2  Lemma P25 identity on a wide grid (exact big integers), both forms.
  G3  Lemma R25: chain links, base t=9, ratio step, (8,2) direct,
      assembled C > 16*D25, sign transfer.
  G4  Lemma U25: dNum/d2Num closed forms, signs, vertex, single-crossing
      pattern grid.
  G5  Lemma E25: factored endpoint identities + universal signs + class
      endpoint checks.
  G6  Assembly: exit bisection at Num level AND V level vs 3v+1-delta
      (v=2..400); engine end-to-end; B-level.

Standard library only. Exact integer arithmetic throughout.
Conventions (K8069/K8086/K8287): t >= 4, w >= 4, N = t(w-1), row profiles,
deficit labels, Phi(d) = 2C(N-d+1,t)+(t-1)C(N-d+1,t-1)-2(w-d)+(t-1), B = raw_S//d.
"""
import json
import sys
import time
from math import comb, factorial

START = time.time()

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

# ------------------------------------------------ (2,5) machinery ----------
def V25_norm(t, w):
    N = t * (w - 1)
    n = N - 5
    return (17 + (5 - t) * C(n, t - 4) + (13 - 3 * t) * C(n, t - 3)
            + (7 - t) * C(n, t - 2) + 3 * C(n, t - 1))

def Num25(t, v):
    u = t * v
    return ((5 - t) * (t - 1) * (t - 2) * (t - 3)
            + (13 - 3 * t) * (u - 1) * (t - 2) * (t - 1)
            + (7 - t) * (u - 1) * (u - 2) * (t - 1)
            + 3 * (u - 1) * (u - 2) * (u - 3))

def Num25_poly(t, v):
    # quartic closed form in t (leading coefficient -(v^2+3v+1))
    return (-(v * v + 3 * v + 1) * t ** 4
            + (3 * v ** 3 + 8 * v * v + 25 * v + 14) * t ** 3
            - (25 * v * v + 69 * v + 65) * t * t
            + (80 * v + 122) * t - 88)

def D25(t, v):
    return (t - 1) * (t - 2) * (t - 3)

def dNum25(t, v):
    return Num25(t + 1, v) - Num25(t, v)

def dNum25_poly(t, v):
    return (-4 * (v * v + 3 * v + 1) * t ** 3
            + (9 * v ** 3 + 18 * v * v + 57 * v + 36) * t * t
            + (9 * v ** 3 - 30 * v * v - 75 * v - 92) * t
            + 3 * v ** 3 - 18 * v * v + 33 * v + 70)

def d2Num25(t, v):
    return dNum25(t + 1, v) - dNum25(t, v)

def d2Num25_poly(t, v):
    return (-12 * (v * v + 3 * v + 1) * t * t
            + (18 * v ** 3 + 24 * v * v + 78 * v + 60) * t
            + 18 * v ** 3 - 16 * v * v - 30 * v - 60)

def delta25(v):
    if 2 <= v <= 4:
        return 0
    if 5 <= v <= 12:
        return 1
    return 2

def e25_closed(v):
    return 3 * v + 1 - delta25(v)

def exit_bisect_num(v):
    hi = 4
    while Num25(hi, v) >= 0:
        hi *= 2
    a, b = 4, hi
    while a < b:
        mid = (a + b + 1) // 2
        if Num25(mid, v) >= 0:
            a = mid
        else:
            b = mid - 1
    return a

def exit_bisect_V(v):
    def ok(t):
        return V25_norm(t, v + 2) >= 1
    assert ok(4)
    hi = 4
    while ok(hi):
        hi *= 2
    a, b = 4, hi
    while a < b:
        mid = (a + b + 1) // 2
        if ok(mid):
            a = mid
        else:
            b = mid - 1
    return a

# ------------------------------------------------ integer polynomial kit ---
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
    cs = trim(cs)
    assert cs and cs[-1] < 0
    lead = -cs[-1]
    s = sum(abs(c) for c in cs[:-1])
    return s // lead + 2

def negative_forall_ge(cs, n0):
    nb = neg_bound(cs)
    for n in range(n0, max(n0 + 1, nb + 1)):
        if pval(cs, n) >= 0:
            return False
    return True

def positive_forall_ge(cs, n0):
    return negative_forall_ge([-c for c in cs], n0)

report = {"gates": {}, "status": "RUNNING"}
def gate(name):
    def deco(fn):
        def run():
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
    for t in range(4, 18):
        for w in range(4, 12):
            rows = profile_of((2, 5), t, w)
            S = raw_S(rows, t)
            assert S == S_cf((2, 5), t, w), (t, w)
            assert B_of(rows, t) == S // 2
            v = V_cf((2, 5), t, w)
            assert v == 2 * phi5(t, w) - S
            assert v == V25_norm(t, w), (t, w)
            below_engine = B_of(rows, t) < phi5(t, w)
            assert below_engine == (v >= 1), (t, w)
            checks += 6
    return checks, {"note": "S_cf==raw_S, B=S//2, below<=>V>=1, normalized V for (2,5)"}

@gate("G2_lemma_P25")
def g2():
    checks = 0
    for w in range(4, 20):
        v = w - 2
        for t in range(4, 80):
            N = t * (w - 1)
            n = N - 5
            assert Num25(t, v) == Num25_poly(t, v), (t, v)
            V = V25_norm(t, w)
            D = D25(t, v)
            assert V * D == C(n, t - 4) * Num25(t, v) + 17 * D, (t, w)
            checks += 2
    # leading coefficient of the quartic in t is -(v^2+3v+1) < 0 (Num -> -inf)
    for v in range(2, 40):
        assert -(v * v + 3 * v + 1) < 0
        checks += 1
    return checks, {"identity": "V(2,5)*D25 = C(N-5,t-4)*Num25 + 17*D25, D25=(t-1)(t-2)(t-3)",
                    "grid": "t=4..79 x w=4..19, factored + quartic forms",
                    "note": "quartic in t, leading coeff -(v^2+3v+1) < 0 => Num -> -inf"}

@gate("G3_lemma_R25")
def g3():
    checks = 0
    # (a) C(n,k) >= (n-k+1)^k/k! with n-k+1 = tv (k = t-4)
    for t in range(9, 31):
        for v in range(2, 21):
            u = v * t
            n, k = t * (v + 1) - 5, t - 4
            assert n - k + 1 == u, (t, v)
            assert C(n, k) * factorial(k) >= (n - k + 1) ** k
            checks += 2
    # (b) u >= 2t (v >= 2)
    for t in range(9, 40):
        for v in range(2, 40):
            assert v * t >= 2 * t
    checks += 31 * 38
    # (c) base t=9: (2t)^(t-4)/(t-4)! > 16(t-1)(t-2)(t-3)
    assert (2 * 9) ** 5 > 16 * 8 * 7 * 6 * factorial(5)
    checks += 1
    # (d) ratio step: f(t+1)/f(t) >= (2t+2)/t > 1
    for t in range(9, 200):
        assert (2 * t + 2) * t > t * t  # (2t+2)/t > 1
        # f(t+1)/f(t) = (2t+2)^(t-3)/(2t)^(t-4) * 1/t >= (2t+2)/t
        lhs = (2 * t + 2) ** (t - 3) * t
        rhs = (2 * t) ** (t - 4) * (2 * t + 2)
        assert lhs >= rhs, t
        checks += 2
    # (e) assembled chain: C(n,t-4) > 16*D25 for t >= 9, v >= 2 (grid corroboration)
    for t in range(9, 51):
        for v in range(2, 31):
            w = v + 2
            N = t * (w - 1)
            assert C(N - 5, t - 4) > 16 * D25(t, v), (t, v)
            checks += 1
    # (f) the single exceptional point (t,v) = (8,2): direct
    assert C(19, 4) == 3876 and 16 * D25(8, 2) == 3360 and C(19, 4) > 16 * D25(8, 2)
    checks += 1
    # (g) sign transfer on grid
    neg = 0
    for w in range(4, 26):
        v = w - 2
        for t in range(4, 120):
            if Num25(t, v) < 0:
                neg += 1
                assert t >= 8, (t, v)
                assert V25_norm(t, w) < 1, (t, w)
                checks += 2
    for t in range(4, 40):
        for w in range(4, 16):
            if Num25(t, w - 2) >= 0:
                assert V25_norm(t, w) >= 17
                checks += 1
    return checks, {"chain": "C >= (tv)^(t-4)/(t-4)! >= (2t)^(t-4)/(t-4)!; "
                              "base t=9: 18^5 > 16*8*7*6*5!; ratio step (2t+2)/t > 1; "
                              "(8,2) direct: C(19,4)=3876 > 3360",
                    "num_negative_grid_points": neg}

@gate("G4_lemma_U25")
def g4():
    checks = 0
    # (a) closed forms of dNum25 and d2Num25
    for v in range(2, 61):
        for t in range(4, 40):
            assert dNum25(t, v) == dNum25_poly(t, v), (t, v)
            assert d2Num25(t, v) == d2Num25_poly(t, v), (t, v)
            checks += 2
    # (b) dNum(4,v) = 183v^3-106v^2-123v+22 > 0 for v >= 2
    for v in range(2, 61):
        assert dNum25(4, v) == 183 * v ** 3 - 106 * v * v - 123 * v + 22, v
        assert dNum25(4, v) > 0, v
        checks += 2
    assert positive_forall_ge([22, -123, -106, 183], 3)
    assert dNum25(4, 2) == 816 > 0
    checks += 2
    # (c) d2Num25 is a downward parabola in t: t^2 coeff -12(v^2+3v+1) < 0
    for v in range(2, 61):
        assert -12 * (v * v + 3 * v + 1) < 0
        checks += 1
    # (d) d2Num(4,v) = 90v^3-112v^2-294v-12: v=2 negative, v>=3 positive
    for v in range(2, 61):
        assert d2Num25(4, v) == 90 * v ** 3 - 112 * v * v - 294 * v - 12, v
        checks += 1
    assert d2Num25(4, 2) == -328 < 0
    for v in (3, 4, 5):
        assert d2Num25(4, v) > 0, v
    assert positive_forall_ge([-12, -294, -112, 90], 6)
    checks += 2
    # (e) v = 2 branch: vertex of the parabola at t=19/11 < 4 (456 < 24*44... exact:
    #     vertex = (18v^3+24v^2+78v+60)/(24(v^2+3v+1)); v=2: 456/264 = 19/11)
    assert 18 * 8 + 24 * 4 + 78 * 2 + 60 == 456
    assert 24 * (4 + 6 + 1) == 264
    assert 456 * 11 == 5016 and 19 * 264 == 5016  # 456/264 == 19/11
    assert 19 < 44  # 19/11 < 4
    #     => parabola opens down, vertex left of 4, negative at 4:
    #     d2Num < 0 on [4, inf) for v=2 (grid corroboration):
    for t in range(4, 61):
        assert d2Num25(t, 2) < 0, t
    #     dNum strictly decreasing on [4, inf), dNum(4,2) > 0, -> -inf:
    #     single + -> - crossing (grid corroboration):
    signs = [1 if dNum25(t, 2) > 0 else (-1 if dNum25(t, 2) < 0 else 0)
             for t in range(4, 31)]
    nz = [s for s in signs if s != 0]
    assert nz[0] == 1 and all(s == -1 for s in nz[nz.index(-1):]) if -1 in nz else True
    trans_down = sum(1 for i in range(len(nz) - 1) if nz[i] == 1 and nz[i + 1] == -1)
    trans_up = sum(1 for i in range(len(nz) - 1) if nz[i] == -1 and nz[i + 1] == 1)
    assert trans_down == 1 and trans_up == 0
    assert signs[0] == 1
    checks += 5 + 57 + 4
    # (f) v >= 3 branch: d2Num(4,v) > 0 (grid) => r1 < 4 < r2 (downward
    #     parabola positive exactly between its real roots) => dNum increasing
    #     on [4, r2] (positive there by (b)), decreasing on (r2, inf), -> -inf:
    #     single + -> - crossing (pattern grid for v=3..80):
    for v in range(3, 81):
        assert d2Num25(4, v) > 0, v
        e = e25_closed(v)
        signs = [1 if dNum25(t, v) > 0 else (-1 if dNum25(t, v) < 0 else 0)
                 for t in range(4, 3 * v + 5)]
        nz = [s for s in signs if s != 0]
        trans_down = sum(1 for i in range(len(nz) - 1) if nz[i] == 1 and nz[i + 1] == -1)
        trans_up = sum(1 for i in range(len(nz) - 1) if nz[i] == -1 and nz[i + 1] == 1)
        assert trans_down == 1 and trans_up == 0, (v, trans_down, trans_up)
        assert signs[0] == 1, v
        checks += 2
    # (g) Num(4,v) = 48v(4v^2-3v+1) > 0 for v >= 1
    for v in range(2, 61):
        assert Num25(4, v) == 48 * v * (4 * v * v - 3 * v + 1), v
        assert Num25(4, v) > 0, v
        checks += 2
    assert positive_forall_ge([1, -3, 4], 1)
    checks += 1
    return checks, {"facts": ["dNum(4,v)=183v^3-106v^2-123v+22>0 (v>=2)",
                              "d2Num(4,v)=90v^3-112v^2-294v-12: -328 at v=2, >0 v>=3",
                              "d2Num25 downward parabola in t",
                              "v=2: vertex 19/11<4 => dNum decreasing on [4,inf)",
                              "v>=3: r1<4<r2 => dNum incr [4,r2], decr (r2,inf)",
                              "Num(4,v)=48v(4v^2-3v+1)>0",
                              "=> Num >= 0 exactly on an interval [4, e(v)]"]}

@gate("G5_lemma_E25")
def g5():
    checks = 0
    # (a) factored endpoint identities
    for v in range(2, 201):
        assert Num25(3 * v - 1, v) == (v - 1) * (450 * v ** 3 - 291 * v * v - 427 * v + 290), v
        assert Num25(3 * v, v) == -(3 * v - 2) * (9 * v ** 4 - 117 * v ** 3
                                                  + 3 * v * v + 117 * v - 44), v
        assert Num25(3 * v + 1, v) == -3 * (18 * v ** 5 - 78 * v ** 4 - 25 * v ** 3
                                            + 88 * v * v - 41 * v + 6), v
        checks += 3
    # (b) class v in [2,4] (finite): e = 3v+1
    for v in range(2, 5):
        assert Num25(3 * v + 1, v) >= 0, v
        assert Num25(3 * v + 2, v) < 0, v
        checks += 2
    # (c) class v in [5,12] (finite): e = 3v
    for v in range(5, 13):
        assert Num25(3 * v, v) >= 0, v
        assert Num25(3 * v + 1, v) < 0, v
        checks += 2
    # (d) class v >= 13 (universal): e = 3v-1
    #     Num(3v-1,v) > 0: cubic > 0 for v >= 3 (direct v=3, neg_bound v>=4)
    assert 450 * 27 - 291 * 9 - 427 * 3 + 290 == 8540 > 0
    assert positive_forall_ge([290, -427, -291, 450], 4)
    checks += 2
    for v in range(13, 201):
        assert Num25(3 * v - 1, v) > 0, v
        checks += 1
    #     Num(3v,v) < 0: quartic = 9v^3(v-13)+3v^2+117v-44 > 0 for v >= 13
    for v in range(2, 201):
        q = 9 * v ** 4 - 117 * v ** 3 + 3 * v * v + 117 * v - 44
        assert q == 9 * v ** 3 * (v - 13) + 3 * v * v + 117 * v - 44, v
        checks += 1
    #     3v^2+117v-44 > 0 for v >= 1 (neg_bound + direct)
    assert positive_forall_ge([-44, 117, 3], 1)
    for v in range(1, 56):
        assert 3 * v * v + 117 * v - 44 > 0, v
    checks += 1
    for v in range(13, 201):
        assert 9 * v ** 3 * (v - 13) >= 0, v
        assert Num25(3 * v, v) < 0, v
        checks += 2
    return checks, {"facts": ["Num(3v-1,v)=(v-1)(450v^3-291v^2-427v+290)",
                              "Num(3v,v)=-(3v-2)(9v^4-117v^3+3v^2+117v-44)",
                              "Num(3v+1,v)=-3(18v^5-78v^4-25v^3+88v^2-41v+6)",
                              "classes: [2,4]->3v+1, [5,12]->3v, >=13->3v-1",
                              "v=13 transition = quartic sign flip 9v^3(v-13)+..."]}

@gate("G6_assembly")
def g6():
    checks = 0
    # (a) Num-level exit bisection vs 3v+1-delta, v = 2..400
    for v in range(2, 401):
        assert exit_bisect_num(v) == e25_closed(v), v
        checks += 1
    # (b) V-level exit bisection (R25 cross-check at engine level)
    for v in range(2, 401):
        assert exit_bisect_V(v) == e25_closed(v), v
        checks += 1
    # (c) engine end-to-end: below(2,5) <=> t <= 3v+1-delta
    for v in range(2, 61):
        w = v + 2
        e = e25_closed(v)
        ts = set(range(4, min(e, 40) + 1))
        ts |= {e, e + 1, e + 2, e + 10}
        for t in sorted(ts):
            if t < 4:
                continue
            below = V_cf((2, 5), t, w) >= 1
            assert below == (t <= e), (t, w, e, below)
            checks += 1
    # (d) B-level check
    for v in range(2, 20):
        w = v + 2
        e = e25_closed(v)
        for t in range(4, min(e, 25) + 1):
            b = B_of(profile_of((2, 5), t, w), t)
            assert (b < phi5(t, w)) == (t <= e), (t, w)
            checks += 1
        b = B_of(profile_of((2, 5), e + 1, w), e + 1)
        assert not (b < phi5(e + 1, w)), (e + 1, w)
        checks += 1
    return checks, {"exit_grid": "v=2..400 (Num level AND V level)",
                    "engine_grid": "v=2..60", "B_level": "v=2..19",
                    "note": "below(2,5)(t,w) <=> 4 <= t <= 3(w-2)+1-delta(w-2)"}

def main():
    for g in (g1, g2, g3, g4, g5, g6):
        g()
    total = sum(gg["checks"] for gg in report["gates"].values())
    report["status"] = "ALL GATES PASS"
    report["total_checks"] = total
    report["seconds"] = round(time.time() - START, 1)
    out = sys.argv[sys.argv.index("--output") + 1] if "--output" in sys.argv else "output/exit25_verification.json"
    import os
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w") as f:
        json.dump(report, f, indent=1)
    print(json.dumps({"status": report["status"], "total_checks": total,
                      "seconds": report["seconds"],
                      "gates": {k: {"pass": v["pass"], "checks": v.get("checks")}
                                for k, v in report["gates"].items()}}, indent=1))

if __name__ == "__main__":
    main()