#!/usr/bin/env python3
"""verify_exit26.py — CAPS cross-divisor m=4 row, d=2 side: the (2,6) exit
boundary in closed form. First HALF-INTEGER quadratic exit (3/2)v^2, and the
first shape whose normalized form sits on the C(N-6,*) basis (a=2 < E-5),
the "reversed Pascal expansion" mountain flagged in K8297.

THEOREM EXIT26 (universal, hand proof + machine corroboration).
For q >= 4 (t = q-1 >= 4), w >= 4 (v = w-2 >= 2):
    below(2,6)(t,w)  <=>  4 <= t <= (3v^2+3v)/2 + delta(v)
    delta(v) = 5 (v in {2,3}),  6 (v in [4,9]),  7 (v >= 10, verified v <= 1000).
3v(v+1) is always even, so e(v) is an integer. The main balance
6*C(n,t-1) ~ (4t-26)*C(n,t-3) gives 6v^2 ~ 4t => t ~ (3/2)v^2: the exit
coefficient is the ratio (C(n,t-1) coefficient)/(t-coefficient of the
shallowest negative) — the "main-balance rule" (observation grade), matching
(3,5) 6v^2 = 6/1, (3,4)/(2,5) 3v = 3/1.

Proof architecture (K8289/K8290/K8295/K8296/K8297 pattern, exact integers):
  Lemma P26 (Pascal form): u := t(w-2) = tv, D := (t-1)(t-2)(t-3)(t-4) > 0
  (t >= 5):
      V(2,6)*D = C(N-6,t-5)*Num26 + 18*D
      Num26(t,v) = 6(u-4)(u-3)(u-2)(u-1) + 12(u-3)(u-2)(u-1)(t-1)
                 + (26-4t)(u-2)(u-1)(t-1)(t-2)
                 + (22-4t)(u-1)(t-1)(t-2)(t-3)
                 + (6-t)(t-1)(t-2)(t-3)(t-4)
      (quintic in t, leading coefficient -(2v+1)^2 < 0)
      Normalized form (basis C(N-6,*) because a=2 < E-5):
      V(2,6) = 18 + 6C(N-6,t-1) + 12C(N-6,t-2) + (26-4t)C(N-6,t-3)
             + (22-4t)C(N-6,t-4) + (6-t)C(N-6,t-5)
      (engine-checked; the Pascal expansion runs "upward" from C(N-6,t-5)).
  Lemma R26 (correction irrelevance): for t >= 15, below <=> Num26 >= 0.
      Num >= 0 => V >= 18 >= 1. Num <= -1 (Num integer) => V*D = C*Num+18D
      <= -C+18D < 0 once C(N-6,t-5) > 18*D. Chain: with n = t(v+1)-6,
      C(t+1) := C(n+v+1,t-4) >= C(n,t-4) = C(n,t-5)*(tv-1)/(t-4) and
      D(t+1) = D(t)*t/(t-4), so (C/D)(t+1) >= (C/D)(t)*(tv-1)/t
      >= (C/D)(t)*(2t-1)/t > (C/D)(t) for t >= 15, v >= 2; base t=15, v=2:
      C(39,10) = 635745396 > 18*(14*13*12*11) = 432432 (ratio 26460 > 18).
      Small t: t=4,5 all normalized-form coefficients nonnegative
      (26-4t, 22-4t, 6-t > 0; C(n,-1) = 0 at t=4) => V >= 18.
      t in [6,14]: Num26(t,v) >= 0 for ALL v >= 2 (per-t quartic in v with
      leading 6t^4, positive_forall_ge scale bound) => V >= 18.
  Lemma U26 (unimodality — FOUR-LAYER difference cascade, new depth record):
      dNum/d2Num/d3Num are the forward differences in t. d3Num is a DOWNWARD
      PARABOLA in t (t^2 coefficient -60(2v+1)^2 < 0):
          d3Num(t,v) = -60(2v+1)^2 t^2 + 12(12v^4+24v^3+16v^2+56v+25) t
                       + 36(6v^4-5v^2-7v-9)
      with d3Num(15,v) > 0 for v >= 10 (quartic scale bound) => t=15 lies
      strictly between the parabola's roots => exactly ONE + -> - crossing
      of d3Num on [15,inf) => d2Num increases then decreases forever
      (unimodal). d2Num(15,v) > 0 and d2Num -> -inf (t^3 coefficient
      -20(2v+1)^2) => d2Num crosses exactly once (+ -> -) => dNum unimodal;
      dNum(15,v) > 0, dNum -> -inf (t^4 coefficient -5(2v+1)^2) => single
      crossing => Num26 unimodal; Num26(15,v) >= 0, Num26 -> -inf
      (t^5 coefficient -(2v+1)^2) => Num26 >= 0 exactly on [15, t*(v)].
      For v in [2,9] (finite classes) no cascade is needed: Num >= 0 on
      [6,e(v)] by direct scan and Num < 0 for t >= e(v)+1 by direct scan +
      per-v quintic-in-t tail scale bound (negative_forall_ge).
      Contrast: K8297 numerator cubic -> dNum parabola sufficed; K8296
      quartic -> d2Num parabola confinement; HERE quintic -> d3Num parabola.
  Lemma E26 (endpoint signs pin t*(v) = e(v); v >= 2):
      e(v) := (3v^2+3v)/2 + delta(v) with delta = 5/{2,3}, 6/[4,9], 7/[10,inf)
      32*Num26(e+1,v) = -3*Q10(v) < 0 for v >= 1 (Q10 all coefficients
        positive: 81v^10+1593v^9+9738v^8+43506v^7+133689v^6+306561v^5
        +537164v^4+616820v^3+541792v^2+73760v+4736)
      32*Num26(e,v) = 3*P10(v) for the delta=7 endpoint e = (3v^2+3v+14)/2:
        P10 = 135v^10-513v^9-3276v^8-22698v^7-65541v^6-163641v^5-252750v^4
              -290108v^3-195304v^2-5728v-512 > 0 for v >= 10
        (scale bound: 135 > 513/10+3276/100+22698/1000+65541/10^4+163641/10^5
         +252750/10^6+290108/10^7+195304/10^8+5728/10^9+512/10^10 ~ 115.23)
      => for v >= 10: Num(e) >= 0 and Num(e+1) < 0, so with U26 single
      crossing t*(v) = e(v); delta STABILIZES at 7 from v = 10 on.
      Finite classes v in {2,3} (delta=5) and [4,9] (delta=6): direct exact
      evaluation of Num at e and e+1.
  Assembly: below(2,6)(t,w) <=> Num26 >= 0 (t >= 6; t=4,5 separately)
  <=> 4 <= t <= (3v^2+3v)/2 + delta(v).

Gates (fail-closed):
  G1  engine regression for (2,6) (+ normalized V form).
  G2  Lemma P26 identity on a wide grid (exact big integers): factored,
      quintic-in-t, and quartic-in-v forms.
  G3  Lemma R26: chain ratio identities, base t=15, monotone assembled
      C/D, C > 18*D grid, sign transfer, small-t (t=4,5 coefficients;
      t in [6,14] per-t quartic scale bounds).
  G4  Lemma U26: d3Num closed form (downward parabola), top-difference
      constants (all four levels -120(2v+1)^2), base positivity quartics
      for v >= 10, single-crossing pattern grid v=10..60.
  G5  Lemma E26: P10/Q10 identities + universal signs + class endpoint
      checks + per-v (v=2..9) interval scans and quintic tails.
  G6  Assembly: exit bisection at Num level (v=2..1000) AND V level
      (v=2..50) vs (3v^2+3v)/2+delta; engine end-to-end; B-level.

Standard library only. Exact integer arithmetic throughout.
Conventions (K8069/K8086/K8287): t >= 4, w >= 4, N = t(w-1), row profiles,
deficit labels, Phi(d) = 2C(N-d+1,t)+(t-1)C(N-d+1,t-1)-2(w-d)+(t-1),
B = raw_S//d, below <=> B < Phi(5) <=> V >= 1 (proposition delta_5).
"""
import json
import sys
import time
from math import comb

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

# ------------------------------------------------ (2,6) machinery ----------
def V26_norm(t, w):
    N = t * (w - 1)
    n = N - 6
    return (18 + 6 * C(n, t - 1) + 12 * C(n, t - 2) + (26 - 4 * t) * C(n, t - 3)
            + (22 - 4 * t) * C(n, t - 4) + (6 - t) * C(n, t - 5))

def Num26(t, v):
    u = t * v
    return (6 * (u - 4) * (u - 3) * (u - 2) * (u - 1)
            + 12 * (u - 3) * (u - 2) * (u - 1) * (t - 1)
            + (26 - 4 * t) * (u - 2) * (u - 1) * (t - 1) * (t - 2)
            + (22 - 4 * t) * (u - 1) * (t - 1) * (t - 2) * (t - 3)
            + (6 - t) * (t - 1) * (t - 2) * (t - 3) * (t - 4))

def Num26_poly(t, v):
    # quintic closed form in t (leading coefficient -(2v+1)^2)
    return (-(4 * v * v + 4 * v + 1) * t ** 5
            + (6 * v ** 4 + 12 * v ** 3 + 38 * v * v + 58 * v + 20) * t ** 4
            - (72 * v ** 3 + 158 * v * v + 290 * v + 149) * t ** 3
            + (334 * v * v + 656 * v + 512) * t * t
            - (720 * v + 834) * t + 596)

# Num26 as a quartic in v (coefficients are polynomials in t) — for the
# small-t lemma (t in [6,14], all v >= 2):
def Num26_vpoly_cs(t):
    c0 = -t ** 5 + 20 * t ** 4 - 149 * t ** 3 + 512 * t * t - 834 * t + 596
    c1 = -4 * t ** 5 + 58 * t ** 4 - 290 * t ** 3 + 656 * t * t - 720 * t
    c2 = -4 * t ** 5 + 38 * t ** 4 - 158 * t ** 3 + 334 * t * t
    c3 = 12 * t ** 4 - 72 * t ** 3
    return [c0, c1, c2, c3, 6 * t ** 4]

def D26(t):
    return (t - 1) * (t - 2) * (t - 3) * (t - 4)

def dNum(t, v):
    return Num26(t + 1, v) - Num26(t, v)

def d2Num(t, v):
    return dNum(t + 1, v) - dNum(t, v)

def d3Num(t, v):
    return d2Num(t + 1, v) - d2Num(t, v)

def d3Num_poly(t, v):
    # downward parabola in t (t^2 coefficient -60(2v+1)^2 < 0)
    return (-60 * (2 * v + 1) ** 2 * t * t
            + 12 * (12 * v ** 4 + 24 * v ** 3 + 16 * v * v + 56 * v + 25) * t
            + 36 * (6 * v ** 4 - 5 * v * v - 7 * v - 9))

# base quartics in v at t = 15 (ascending coefficients):
NUM15_CS = [-146464, -943200, -1571850, 364500, 303750]
D1_15_CS = [-83372, -481440, -693750, 127020, 89466]
D2_15_CS = [-33880, -176556, -226008, 29976, 18444]
D3_15_CS = [-9324, -44172, -51300, 4320, 2376]

# E26 endpoint polynomials (ascending coefficients):
#   32*Num26((3v^2+3v+14)/2, v) = 3*P10(v)   (delta=7 endpoint e)
#   32*Num26((3v^2+3v+16)/2, v) = -3*Q10(v)  (e+1)
P10 = [-512, -5728, -195304, -290108, -252750, -163641,
       -65541, -22698, -3276, -513, 135]
Q10 = [4736, 73760, 541792, 616820, 537164, 306561,
       133689, 43506, 9738, 1593, 81]

def delta26(v):
    if v <= 3:
        return 5
    if v <= 9:
        return 6
    return 7

def e26_closed(v):
    return (3 * v * v + 3 * v) // 2 + delta26(v)

def exit_bisect_num(v):
    hi = 6
    while Num26(hi, v) >= 0:
        hi *= 2
    a, b = 6, hi
    while b - a > 1:
        mid = (a + b) // 2
        if Num26(mid, v) >= 0:
            a = mid
        else:
            b = mid
    return a

def exit_bisect_V(v):
    def ok(t):
        return V26_norm(t, v + 2) >= 1
    assert ok(4)
    hi = 4
    while ok(hi):
        hi *= 2
    a, b = 4, hi
    while b - a > 1:
        mid = (a + b) // 2
        if ok(mid):
            a = mid
        else:
            b = mid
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
            rows = profile_of((2, 6), t, w)
            S = raw_S(rows, t)
            assert S == S_cf((2, 6), t, w), (t, w)
            assert B_of(rows, t) == S // 2
            v = V_cf((2, 6), t, w)
            assert v == 2 * phi5(t, w) - S
            assert v == V26_norm(t, w), (t, w)
            below_engine = B_of(rows, t) < phi5(t, w)
            assert below_engine == (v >= 1), (t, w)
            checks += 6
    return checks, {"note": "S_cf==raw_S, B=S//2, below<=>V>=1, normalized V for (2,6): "
                            "V=18+6C(N-6,t-1)+12C(N-6,t-2)+(26-4t)C(N-6,t-3)"
                            "+(22-4t)C(N-6,t-4)+(6-t)C(N-6,t-5) (basis C(N-6,*))"}

@gate("G2_lemma_P26")
def g2():
    checks = 0
    for w in range(4, 20):
        v = w - 2
        for t in range(5, 80):
            assert Num26(t, v) == Num26_poly(t, v), (t, v)
            cs = Num26_vpoly_cs(t)
            assert pval(cs, v) == Num26(t, v), (t, v)
            N = t * (w - 1)
            n = N - 6
            assert n - t + 6 == t * v, (t, w)  # basis relation of the upward ratios
            V = V26_norm(t, w)
            D = D26(t)
            assert V * D == C(n, t - 5) * Num26(t, v) + 18 * D, (t, w)
            checks += 4
    # leading coefficient of the quintic in t is -(2v+1)^2 < 0 (Num -> -inf)
    for v in range(2, 40):
        d5 = (Num26(15, v) - 5 * Num26(14, v) + 10 * Num26(13, v)
              - 10 * Num26(12, v) + 5 * Num26(11, v) - Num26(10, v))
        assert d5 == -120 * (2 * v + 1) ** 2, (v, d5)
        checks += 1
    return checks, {"identity": "V(2,6)*D = C(N-6,t-5)*Num26 + 18*D, D=(t-1)(t-2)(t-3)(t-4)",
                    "grid": "t=5..79 x w=4..19, factored + quintic-in-t + quartic-in-v forms",
                    "note": "quintic in t, leading coeff -(2v+1)^2 < 0 => Num -> -inf "
                            "(5th difference = -120(2v+1)^2)"}

@gate("G3_lemma_R26")
def g3():
    checks = 0
    # (a) upward Pascal ratio: C(n,t-4) = C(n,t-5)*(n-t+5)/(t-4), n-t+5 = tv-1
    for t in range(15, 90):
        for v in range(2, 31):
            n = t * (v + 1) - 6
            assert n - t + 5 == t * v - 1, (t, v)
            assert C(n, t - 4) * (t - 4) == C(n, t - 5) * (t * v - 1), (t, v)
            # monotone in n: C(n+v+1, t-4) >= C(n, t-4)
            assert C(n + v + 1, t - 4) >= C(n, t - 4), (t, v)
            checks += 3
    # (b) D ratio: D(t+1) = D(t)*t/(t-4)
    for t in range(15, 90):
        assert D26(t + 1) * (t - 4) == D26(t) * t, t
        checks += 1
    # (c) assembled per-step: (C/D)(t+1) >= (C/D)(t)*(tv-1)/t > (C/D)(t)
    for t in range(15, 60):
        for v in range(2, 15):
            n = t * (v + 1) - 6
            lhs = C(n + v + 1, t - 4) * D26(t) * t
            rhs = C(n, t - 5) * (t * v - 1) * D26(t + 1)
            assert lhs >= rhs, (t, v)
            # (tv-1)/t >= (2t-1)/t > 1 for v >= 2, t >= 15
            assert t * v - 1 >= 2 * t - 1, (t, v)
            assert 2 * t - 1 > t, t
            checks += 3
    # (d) base t=15, v=2: C(39,10) > 18*D(15)
    assert C(39, 10) == 635745396
    assert 18 * D26(15) == 18 * 24024
    assert C(39, 10) > 18 * D26(15)
    checks += 3
    # (e) assembled chain: C(N-6,t-5) > 18*D for t >= 15, v >= 2 (grid)
    for t in range(15, 90):
        for v in range(2, 31):
            w = v + 2
            N = t * (w - 1)
            assert C(N - 6, t - 5) > 18 * D26(t), (t, v)
            checks += 1
    # (f) sign transfer on grid (t >= 15: below <=> Num >= 0)
    neg = 0
    for w in range(4, 15):
        v = w - 2
        for t in range(15, 100):
            if Num26(t, v) < 0:
                neg += 1
                assert V26_norm(t, w) <= 0, (t, w)
                checks += 1
            else:
                assert V26_norm(t, w) >= 18, (t, w)
                checks += 1
    # (g) small t: t=4,5 all coefficients nonnegative => V >= 18 (universal)
    for t in (4, 5):
        assert 26 - 4 * t > 0 and 22 - 4 * t > 0 and 6 - t > 0, t
        checks += 3
    for t in (4, 5):
        for w in range(4, 61):
            assert V26_norm(t, w) >= 18, (t, w)
            checks += 1
    # (h) t in [6,14]: Num26(t,v) >= 0 for ALL v >= 2 (per-t quartic scale bound)
    for t in range(6, 15):
        cs = Num26_vpoly_cs(t)
        for vv in (2, 9, 17, 50):
            assert pval(cs, vv) == Num26(t, vv), (t, vv)
        assert positive_forall_ge(cs, 2), t
        checks += 5
    return checks, {"chain": "C(t+1) >= C(t)*(tv-1)/(t-4), D(t+1)=D(t)*t/(t-4) => "
                              "(C/D) grows by (tv-1)/t >= (2t-1)/t > 1; base C(39,10)=635745396 "
                              "> 18*24024 (ratio 26460)",
                    "small_t": "t=4,5: coefficients positive => V>=18; "
                               "t in [6,14]: Num >= 0 for all v >= 2 (quartic scale bounds)",
                    "num_negative_grid_points": neg}

@gate("G4_lemma_U26")
def g4():
    checks = 0
    # (a) d3Num closed form: downward parabola in t
    for v in range(2, 61):
        for t in range(15, 45):
            assert d3Num(t, v) == d3Num_poly(t, v), (t, v)
            checks += 1
    # (b) top-difference constants: Num/dNum/d2Num/d3Num have t-leading
    #     -(2v+1)^2 / -5(2v+1)^2 / -20(2v+1)^2 / -60(2v+1)^2
    for v in range(2, 31):
        c5 = (Num26(15, v) - 5 * Num26(14, v) + 10 * Num26(13, v)
              - 10 * Num26(12, v) + 5 * Num26(11, v) - Num26(10, v))
        assert c5 == -120 * (2 * v + 1) ** 2, (v, c5)
        c4 = (dNum(15, v) - 4 * dNum(14, v) + 6 * dNum(13, v)
              - 4 * dNum(12, v) + dNum(11, v))
        assert c4 == -120 * (2 * v + 1) ** 2, (v, c4)
        c3 = (d2Num(15, v) - 3 * d2Num(14, v) + 3 * d2Num(13, v) - d2Num(12, v))
        assert c3 == -120 * (2 * v + 1) ** 2, (v, c3)
        c2 = d3Num(15, v) - 2 * d3Num(14, v) + d3Num(13, v)
        assert c2 == -120 * (2 * v + 1) ** 2, (v, c2)
        checks += 4
    # (c) base positivity at t=15 for v >= 10 (quartic scale bounds)
    for nm, cs, fn in (("Num", NUM15_CS, lambda vv: Num26(15, vv)),
                       ("dNum", D1_15_CS, lambda vv: dNum(15, vv)),
                       ("d2Num", D2_15_CS, lambda vv: d2Num(15, vv)),
                       ("d3Num", D3_15_CS, lambda vv: d3Num(15, vv))):
        for vv in (10, 17, 33, 90):
            assert pval(cs, vv) == fn(vv), (nm, vv)
        assert positive_forall_ge(cs, 10), nm
        checks += 5
    # (d) single-crossing cascade pattern grid (v = 10..60, t in [15, e+2])
    for v in range(10, 61):
        e = e26_closed(v)
        for nm, fn in (("Num", lambda tt: Num26(tt, v)),
                       ("dNum", lambda tt: dNum(tt, v)),
                       ("d2Num", lambda tt: d2Num(tt, v)),
                       ("d3Num", lambda tt: d3Num(tt, v))):
            signs = [1 if fn(tt) > 0 else (-1 if fn(tt) < 0 else 0)
                     for tt in range(15, e + 3)]
            nz = [s for s in signs if s != 0]
            trans_down = sum(1 for i in range(len(nz) - 1) if nz[i] == 1 and nz[i + 1] == -1)
            trans_up = sum(1 for i in range(len(nz) - 1) if nz[i] == -1 and nz[i + 1] == 1)
            assert trans_down == 1 and trans_up == 0, (v, nm, trans_down, trans_up)
            assert signs[0] == 1, (v, nm)
            checks += 2
    return checks, {"facts": ["d3Num = -60(2v+1)^2 t^2 + 12(12v^4+24v^3+16v^2+56v+25)t "
                              "+ 36(6v^4-5v^2-7v-9): downward parabola in t",
                              "top differences all -120(2v+1)^2 (Num quintic lead -(2v+1)^2)",
                              "Num(15,v)>=0, dNum(15,v)>0, d2Num(15,v)>0, d3Num(15,v)>0 "
                              "for v >= 10 (quartic scale bounds)",
                              "cascade: d3Num one +->- crossing => d2Num unimodal => "
                              "dNum unimodal => Num unimodal on [15,inf)",
                              "=> Num >= 0 exactly on [15, t*(v)] for v >= 10"]}

@gate("G5_lemma_E26")
def g5():
    checks = 0
    # (a) P10/Q10 endpoint identities (delta=7 endpoints e and e+1)
    for v in range(1, 201):
        e7 = (3 * v * v + 3 * v + 14) // 2
        assert 3 * v * v + 3 * v + 14 == 2 * e7, v  # evenness
        assert 32 * Num26(e7, v) == 3 * pval(P10, v), v
        assert 32 * Num26(e7 + 1, v) == -3 * pval(Q10, v), v
        checks += 3
    # (b) universal signs: Num(e,v) >= 0 (v >= 10), Num(e+1,v) < 0 (v >= 1)
    assert positive_forall_ge(P10, 10)
    assert negative_forall_ge([-c for c in Q10], 1)
    checks += 2
    # (c) finite classes: v in {2,3} (delta=5), v in [4,9] (delta=6)
    for v in (2, 3):
        e = e26_closed(v)
        assert e == (3 * v * v + 3 * v + 10) // 2, v
        assert Num26(e, v) >= 0, v
        assert Num26(e + 1, v) < 0, v
        checks += 3
    for v in range(4, 10):
        e = e26_closed(v)
        assert e == (3 * v * v + 3 * v + 12) // 2, v
        assert Num26(e, v) >= 0, v
        assert Num26(e + 1, v) < 0, v
        checks += 3
    # (d) per-v closure for v in [2,9]: Num >= 0 on [6,e], Num < 0 for
    #     t >= e+1 (direct scan + per-v quintic-in-t tail scale bound)
    for v in range(2, 10):
        e = e26_closed(v)
        assert all(Num26(t, v) >= 0 for t in range(6, e + 1)), v
        cs = [596, -(720 * v + 834), 334 * v * v + 656 * v + 512,
              -(72 * v ** 3 + 158 * v * v + 290 * v + 149),
              6 * v ** 4 + 12 * v ** 3 + 38 * v * v + 58 * v + 20,
              -(4 * v * v + 4 * v + 1)]
        for tt in (6, 15, 40, 77):
            assert pval(cs, tt) == Num26(tt, v), (v, tt)
        assert negative_forall_ge(cs, e + 1), v
        checks += 6
    # (e) V-level boundary cross-check for all classes v = 2..9 and v=10..15
    for v in list(range(2, 10)) + [10, 11, 12, 13, 14, 15]:
        w = v + 2
        e = e26_closed(v)
        assert V26_norm(e, w) >= 1, (v, e)
        assert V26_norm(e + 1, w) <= 0, (v, e)
        checks += 2
    return checks, {"facts": ["32*Num(e+1,v) = -3*Q10(v) < 0 for v >= 1 (Q10 all coeff > 0)",
                              "32*Num(e,v) = 3*P10(v) > 0 for v >= 10 "
                              "(scale bound 135 > ~115.23)",
                              "classes: {2,3} -> +5, [4,9] -> +6, >=10 -> +7 (universal)",
                              "delta stabilizes at 7 from v = 10 on",
                              "per-v (2..9): interval scan + quintic tail bounds"]}

@gate("G6_assembly")
def g6():
    checks = 0
    # (a) Num-level exit bisection vs (3v^2+3v)/2+delta, v = 2..1000
    census = {5: [], 6: [], 7: []}
    for v in range(2, 1001):
        e = exit_bisect_num(v)
        assert e == e26_closed(v), (v, e, e26_closed(v))
        census[delta26(v)].append(v)
        checks += 1
    assert census[5] == [2, 3]
    assert census[6] == list(range(4, 10))
    assert census[7] == list(range(10, 1001))
    checks += 3
    # (b) V-level exit bisection (R26 cross-check at engine level), v = 2..50
    for v in range(2, 51):
        assert exit_bisect_V(v) == e26_closed(v), v
        checks += 1
    # (c) engine end-to-end: below(2,6) <=> t <= e(v) (boundary points, v=2..12)
    for v in range(2, 13):
        w = v + 2
        e = e26_closed(v)
        for t in (4, 5, e - 1, e, e + 1, e + 2):
            below = V_cf((2, 6), t, w) >= 1
            assert below == (t <= e), (t, w, e, below)
            checks += 1
    # (d) B-level check
    for v in range(2, 8):
        w = v + 2
        e = e26_closed(v)
        for t in range(4, min(e, 30) + 1):
            b = B_of(profile_of((2, 6), t, w), t)
            assert (b < phi5(t, w)) == (t <= e), (t, w)
            checks += 1
        b = B_of(profile_of((2, 6), e + 1, w), e + 1)
        assert not (b < phi5(e + 1, w)), (e + 1, w)
        checks += 1
    return checks, {"exit_grid": "v=2..1000 (Num level), v=2..50 (V level)",
                    "engine_grid": "v=2..12 boundary points", "B_level": "v=2..7",
                    "note": "below(2,6)(t,w) <=> 4 <= t <= (3(w-2)^2+3(w-2))/2+delta(w-2)"}

def main():
    for g in (g1, g2, g3, g4, g5, g6):
        g()
    total = sum(gg["checks"] for gg in report["gates"].values())
    report["status"] = "ALL GATES PASS"
    report["total_checks"] = total
    report["seconds"] = round(time.time() - START, 1)
    out = sys.argv[sys.argv.index("--output") + 1] if "--output" in sys.argv else "output/exit26_verification.json"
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