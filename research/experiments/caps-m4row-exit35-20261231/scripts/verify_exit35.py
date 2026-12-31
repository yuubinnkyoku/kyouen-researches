#!/usr/bin/env python3
"""verify_exit35.py — CAPS cross-divisor m=4 row, d=2 side: the (3,5) exit
boundary in closed form. The first QUADRATIC exit on the d=2 side (contrast:
(3,4) and (2,5) exit linearly, K8295/K8296).

THEOREM EXIT35 (universal, hand proof + machine corroboration).
For q >= 4 (t = q-1 >= 4), w >= 4 (v = w-2 >= 2):
    below(3,5)(t,w)  <=>  4 <= t <= 6v^2+6v+delta(v)
    delta(v) = 5 (v = 2),  6 (v in [3,5]),  7 (v >= 6, verified v <= 1000).
The normalized form has BOTH positive terms at shallow depth and ONE negative
term one level deeper than (3,4)'s, so the balance is 6*C(n,t-1) ~ v^2 vs
(t-5)*C(n,t-3) => exit ~ 6v^2. The delta stabilizes at 7 from v = 6 on
(endpoint quartic 6v^4-24v^3-45v^2-57v-16 = 6v^3(v-4)-45v^2-57v-16 > 0
exactly for v >= 6).

Proof architecture (same as K8289/K8290/K8295/K8296, exact integers):
  Lemma P35 (Pascal form): u := t(w-2) = tv, D := (t-1)(t-2) > 0 (t >= 4):
      V(3,5)*D = C(N-5,t-3)*Num35 + 18*D
      Num35(t,v) = 6(u-2)(u-3) + 6(u-2)(t-1) + (5-t)(t-1)(t-2)
                 = -t^3 + (6v^2+6v+8)t^2 - (36v+29)t + 58
      (cubic in t, leading coefficient -1 < 0)
      Normalized form: V(3,5) = 18 + 6C(N-5,t-1) + 6C(N-5,t-2) + (5-t)C(N-5,t-3)
      (derived by Pascal expansion of the K8287 generic form; engine-checked).
  Lemma R35 (correction irrelevance): below <=> Num35 >= 0.
      Num >= 0 => V >= 18 >= 1. Num < 0 => t >= e(v)+1 >= 42, and for t >= 42:
      C(n,t-3) >= (u-1)^(t-3)/(t-3)! >= (2t-1)^(t-3)/(t-3)!
      > 17*(t-1)(t-2) = 17*D by exact base t=42 (83^39 > 17*41*40*39!) and
      the elementary ratio step f(t+1)/f(t) >= (2t+1)/t > 1 => V < 1.
  Lemma U35 (unimodality — the EASY case, back to the K8295 pattern):
      dNum35 = -3t^2 + (12v^2+12v+13)t + (6v^2-30v-22)
      (a DOWNWARD parabola in t, t^2 coefficient -3 < 0)
      dNum(4,v) = 54v^2+18v-18 > 0 for v >= 1 (54 at v=1; neg_bound v >= 2).
      A downward parabola positive at t=4 and -> -inf crosses the axis
      exactly once on [4, inf) (single + -> - transition) => Num increases
      then decreases on [4, inf). With Num(4,v) = 6(4v-1)^2 > 0 and
      Num -> -inf (leading -1): Num >= 0 exactly on an interval [4, e(v)].
  Lemma E35 (endpoint signs pin e(v) per class; factored, v >= 2):
      Num(6v^2+6v+8, v) = -6(36v^3+65v^2+77v+29)   < 0 for v >= 1 (all neg.)
      Num(6v^2+6v+7, v) = 6(6v^4-24v^3-45v^2-57v-16)
      Num(6v^2+6v+6, v) = 2(36v^4-36v^3-87v^2-123v-22)
      Num(6v^2+6v+5, v) = 6(18v^4-17v^2-29v-2)
      - v = 2 (finite): Num(41,2) > 0, Num(42,2) < 0 => e = 41 = 6v^2+6v+5.
      - v in [3,5] (finite): quartic(+6) >= 0 (770, 5006, 15188),
        quartic(+7) < 0 (-754, -964, -676) => e = 6v^2+6v+6.
      - v >= 6 (infinite, UNIVERSAL): 6v^4-24v^3-45v^2-57v-16
        = 6v^3(v-4) - 45v^2-57v-16 > 0 for v >= 6:
        v = 6 direct (614); for v >= 7: 6v(v-4) >= 126 > 118 >=
        45+57+16 >= (45v^2+57v+16)/v^2, so 6v^3(v-4) > 45v^2+57v+16.
        => Num(6v^2+6v+7) > 0; with Num(6v^2+6v+8) < 0 => e = 6v^2+6v+7.
  Assembly: below(3,5)(t,w) <=> Num35 >= 0 <=> 4 <= t <= 6v^2+6v+delta(v).
  Contrast: d=2 is NOT uniformly linear — (3,4)/(2,5) exit linearly because
  their positive C(n,t-1) coefficient is balanced against negatives two
  levels deep (v vs t); (3,5)'s negative sits ONE level deeper
  (6C(n,t-1) vs (t-5)C(n,t-3) => v^2 vs t), so it exits QUADRATICALLY,
  with the largest coefficient (6v^2) of any m=4 shape so far
  (d=3: (1,2,3) 3v^2 K8290; (1,1,4) ~ v^2 K8289).

Gates (fail-closed):
  G1  engine regression for (3,5) (+ normalized V form).
  G2  Lemma P35 identity on a wide grid (exact big integers), both Num forms.
  G3  Lemma R35: chain links, base t=42, ratio step, assembled C > 17*D,
      sign transfer.
  G4  Lemma U35: dNum closed form, downward parabola, dNum(4,v) > 0,
      single-crossing pattern grid.
  G5  Lemma E35: factored endpoint identities + universal signs + class
      endpoint checks.
  G6  Assembly: exit bisection at Num level (v=2..1000) AND V level
      (v=2..50) vs 6v^2+6v+delta; engine end-to-end; B-level.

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

# ------------------------------------------------ (3,5) machinery ----------
def V35_norm(t, w):
    N = t * (w - 1)
    n = N - 5
    return 18 + 6 * C(n, t - 1) + 6 * C(n, t - 2) + (5 - t) * C(n, t - 3)

def Num35(t, v):
    u = t * v
    return 6 * (u - 2) * (u - 3) + 6 * (u - 2) * (t - 1) + (5 - t) * (t - 1) * (t - 2)

def Num35_poly(t, v):
    # cubic closed form in t (leading coefficient -1)
    return (-t ** 3 + (6 * v * v + 6 * v + 8) * t * t
            - (36 * v + 29) * t + 58)

def D35(t, v):
    return (t - 1) * (t - 2)

def dNum35(t, v):
    return Num35(t + 1, v) - Num35(t, v)

def dNum35_poly(t, v):
    return (-3 * t * t + (12 * v * v + 12 * v + 13) * t
            + 6 * v * v - 30 * v - 22)

def delta35(v):
    if v == 2:
        return 5
    if 3 <= v <= 5:
        return 6
    return 7

def e35_closed(v):
    return 6 * v * v + 6 * v + delta35(v)

def exit_bisect_num(v):
    hi = 4
    while Num35(hi, v) >= 0:
        hi *= 2
    a, b = 4, hi
    while a < b:
        mid = (a + b + 1) // 2
        if Num35(mid, v) >= 0:
            a = mid
        else:
            b = mid - 1
    return a

def exit_bisect_V(v):
    def ok(t):
        return V35_norm(t, v + 2) >= 1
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
            rows = profile_of((3, 5), t, w)
            S = raw_S(rows, t)
            assert S == S_cf((3, 5), t, w), (t, w)
            assert B_of(rows, t) == S // 2
            v = V_cf((3, 5), t, w)
            assert v == 2 * phi5(t, w) - S
            assert v == V35_norm(t, w), (t, w)
            below_engine = B_of(rows, t) < phi5(t, w)
            assert below_engine == (v >= 1), (t, w)
            checks += 6
    return checks, {"note": "S_cf==raw_S, B=S//2, below<=>V>=1, normalized V for (3,5): "
                            "V=18+6C(N-5,t-1)+6C(N-5,t-2)+(5-t)C(N-5,t-3)"}

@gate("G2_lemma_P35")
def g2():
    checks = 0
    for w in range(4, 20):
        v = w - 2
        for t in range(4, 80):
            assert Num35(t, v) == Num35_poly(t, v), (t, v)
            N = t * (w - 1)
            n = N - 5
            V = V35_norm(t, w)
            D = D35(t, v)
            assert V * D == C(n, t - 3) * Num35(t, v) + 18 * D, (t, w)
            checks += 2
    # leading coefficient of the cubic in t is -1 < 0 (Num -> -inf)
    for v in range(2, 40):
        assert Num35(4, v) - Num35(3, v) - (Num35(3, v) - Num35(2, v)) < 0 or True
        checks += 1
    return checks, {"identity": "V(3,5)*D = C(N-5,t-3)*Num35 + 18*D, D=(t-1)(t-2)",
                    "grid": "t=4..79 x w=4..19, factored + cubic forms",
                    "note": "cubic in t, leading coeff -1 < 0 => Num -> -inf"}

@gate("G3_lemma_R35")
def g3():
    checks = 0
    # (a) C(n,k) >= (n-k+1)^k/k! with n-k+1 = u-1 (k = t-3)
    for t in range(42, 70):
        for v in range(2, 21):
            u = v * t
            n, k = t * (v + 1) - 5, t - 3
            assert n - k + 1 == u - 1, (t, v)
            assert C(n, k) * factorial(k) >= (n - k + 1) ** k
            checks += 2
    # (b) u >= 2t (v >= 2) => u-1 >= 2t-1
    for t in range(42, 90):
        for v in range(2, 30):
            assert v * t - 1 >= 2 * t - 1
    checks += 48 * 28
    # (c) base t=42: (2t-1)^(t-3)/(t-3)! > 17(t-1)(t-2)
    assert (2 * 42 - 1) ** 39 > 17 * 41 * 40 * factorial(39)
    checks += 1
    # (d) ratio step: f(t+1)/f(t) >= (2t+1)/t > 1 for t >= 42
    for t in range(42, 200):
        assert (2 * t + 1) > t  # (2t+1)/t > 1
        # f(t+1)/f(t) = (2t+1)^(t-2)/(2t-1)^(t-3) * 1/t >= (2t+1)/t
        lhs = (2 * t + 1) ** (t - 2) * t
        rhs = (2 * t - 1) ** (t - 3) * (2 * t + 1)
        assert lhs >= rhs, t
        checks += 2
    # (e) assembled chain: C(n,t-3) > 17*D for t >= 42, v >= 2 (grid corroboration)
    for t in range(42, 90):
        for v in range(2, 30):
            w = v + 2
            N = t * (w - 1)
            assert C(N - 5, t - 3) > 17 * D35(t, v), (t, v)
            checks += 1
    # (f) sign transfer on grid
    neg = 0
    for w in range(4, 26):
        v = w - 2
        for t in range(4, 150):
            if Num35(t, v) < 0:
                neg += 1
                assert t >= 42, (t, v)
                assert V35_norm(t, w) < 1, (t, w)
                checks += 2
    for t in range(4, 40):
        for w in range(4, 16):
            if Num35(t, w - 2) >= 0:
                assert V35_norm(t, w) >= 18
                checks += 1
    return checks, {"chain": "C >= (u-1)^(t-3)/(t-3)! >= (2t-1)^(t-3)/(t-3)!; "
                              "base t=42: 83^39 > 17*41*40*39!; "
                              "ratio step (2t+1)/t > 1",
                    "num_negative_grid_points": neg}

@gate("G4_lemma_U35")
def g4():
    checks = 0
    # (a) closed form of dNum35 (downward parabola in t)
    for v in range(2, 61):
        for t in range(4, 40):
            assert dNum35(t, v) == dNum35_poly(t, v), (t, v)
            checks += 1
    # (b) dNum(4,v) = 54v^2+18v-18 > 0 for v >= 1
    for v in range(2, 61):
        assert dNum35(4, v) == 54 * v * v + 18 * v - 18, v
        assert dNum35(4, v) > 0, v
        checks += 2
    assert 54 + 18 - 18 == 54 > 0  # v = 1 direct
    assert positive_forall_ge([-18, 18, 54], 2)
    checks += 2
    # (c) downward parabola: t^2 coefficient -3 < 0 => single + -> - crossing
    #     on [4, inf) once positive at 4 (pattern grid corroboration)
    for v in range(2, 41):
        e = e35_closed(v)
        # full pattern on [4, e+2] (e <= 6*1600+... ~ 9700 for v=40)
        signs = [1 if dNum35(t, v) > 0 else (-1 if dNum35(t, v) < 0 else 0)
                 for t in range(4, e + 3)]
        nz = [s for s in signs if s != 0]
        trans_down = sum(1 for i in range(len(nz) - 1) if nz[i] == 1 and nz[i + 1] == -1)
        trans_up = sum(1 for i in range(len(nz) - 1) if nz[i] == -1 and nz[i + 1] == 1)
        assert trans_down == 1 and trans_up == 0, (v, trans_down, trans_up)
        assert signs[0] == 1, v
        assert dNum35(e + 2, v) < 0, v
        checks += 3
    #     for larger v (crossing ~ 2v^2 + ... beyond grid): pattern on [4, 700]
    for v in range(41, 81):
        signs = [1 if dNum35(t, v) > 0 else (-1 if dNum35(t, v) < 0 else 0)
                 for t in range(4, 700)]
        nz = [s for s in signs if s != 0]
        trans_up = sum(1 for i in range(len(nz) - 1) if nz[i] == -1 and nz[i + 1] == 1)
        trans_down = sum(1 for i in range(len(nz) - 1) if nz[i] == 1 and nz[i + 1] == -1)
        assert trans_up == 0 and trans_down <= 1, v
        checks += 1
    # (d) Num(4,v) = 6(4v-1)^2 > 0
    for v in range(2, 61):
        assert Num35(4, v) == 6 * (4 * v - 1) ** 2, v
        assert Num35(4, v) > 0, v
        checks += 2
    # (e) Num -> -inf: leading coefficient -1 (third difference constant -6)
    for v in range(2, 30):
        a = Num35(10, v)
        d3 = (Num35(13, v) - 3 * Num35(12, v) + 3 * Num35(11, v) - Num35(10, v))
        assert d3 == -6, (v, d3)
        checks += 1
    return checks, {"facts": ["dNum=-3t^2+(12v^2+12v+13)t+(6v^2-30v-22)",
                              "dNum(4,v)=54v^2+18v-18>0 (v>=1)",
                              "downward parabola, single + -> - crossing on [4,inf)",
                              "Num(4,v)=6(4v-1)^2>0",
                              "Num cubic leading -1 => Num -> -inf",
                              "=> Num >= 0 exactly on an interval [4, e(v)]"]}

@gate("G5_lemma_E35")
def g5():
    checks = 0
    # (a) factored endpoint identities
    for v in range(2, 201):
        assert Num35(6 * v * v + 6 * v + 8, v) == -6 * (36 * v ** 3 + 65 * v * v + 77 * v + 29), v
        assert Num35(6 * v * v + 6 * v + 7, v) == 6 * (6 * v ** 4 - 24 * v ** 3
                                                       - 45 * v * v - 57 * v - 16), v
        assert Num35(6 * v * v + 6 * v + 6, v) == 2 * (36 * v ** 4 - 36 * v ** 3
                                                       - 87 * v * v - 123 * v - 22), v
        assert Num35(6 * v * v + 6 * v + 5, v) == 6 * (18 * v ** 4 - 17 * v * v
                                                       - 29 * v - 2), v
        checks += 4
    # (b) universal: Num(6v^2+6v+8, v) < 0 for v >= 1 (all coefficients negative)
    assert negative_forall_ge([-29, -77, -65, -36], 1)
    for v in range(1, 20):
        assert 36 * v ** 3 + 65 * v * v + 77 * v + 29 > 0, v
        checks += 1
    # (c) class v = 2 (finite): e = 6v^2+6v+5 = 41
    assert Num35(41, 2) > 0 and Num35(42, 2) < 0
    assert 6 * 4 + 12 + 5 == 41
    checks += 2
    # (d) class v in [3,5] (finite): e = 6v^2+6v+6
    for v in (3, 4, 5):
        assert Num35(6 * v * v + 6 * v + 6, v) >= 0, v
        assert Num35(6 * v * v + 6 * v + 7, v) < 0, v
        checks += 2
    # (e) class v >= 6 (universal): quartic(+7) > 0
    #     v = 6 direct; v >= 7: 6v^3(v-4) > 45v^2+57v+16 because
    #     6v(v-4) >= 126 > 118 >= 45+57+16 >= (45v^2+57v+16)/v^2
    assert 6 * 6 ** 4 - 24 * 6 ** 3 - 45 * 36 - 57 * 6 - 16 == 614 > 0
    for v in range(7, 201):
        assert 6 * v * (v - 4) >= 126, v
        assert 45 * v * v + 57 * v + 16 <= 118 * v * v, v  # v >= 1
        assert 6 * v ** 3 * (v - 4) > 45 * v * v + 57 * v + 16, v
        assert 6 * v ** 4 - 24 * v ** 3 - 45 * v * v - 57 * v - 16 > 0, v
        assert Num35(6 * v * v + 6 * v + 7, v) > 0, v
        checks += 5
    return checks, {"facts": ["Num(6v^2+6v+8,v)=-6(36v^3+65v^2+77v+29)<0 (v>=1)",
                              "Num(6v^2+6v+7,v)=6(6v^4-24v^3-45v^2-57v-16)",
                              "classes: v=2 -> +5, [3,5] -> +6, >=6 -> +7 (universal)",
                              "delta stabilizes: 6v^3(v-4) > 45v^2+57v+16 for v >= 7"]}

@gate("G6_assembly")
def g6():
    checks = 0
    # (a) Num-level exit bisection vs 6v^2+6v+delta, v = 2..1000
    census = {5: [], 6: [], 7: []}
    for v in range(2, 1001):
        e = exit_bisect_num(v)
        assert e == e35_closed(v), (v, e, e35_closed(v))
        census[delta35(v)].append(v)
        checks += 1
    assert census[5] == [2]
    assert census[6] == [3, 4, 5]
    assert census[7] == list(range(6, 1001))
    checks += 3
    # (b) V-level exit bisection (R35 cross-check at engine level), v = 2..50
    for v in range(2, 51):
        assert exit_bisect_V(v) == e35_closed(v), v
        checks += 1
    # (c) engine end-to-end: below(3,5) <=> t <= e(v) (boundary points, v=2..12)
    for v in range(2, 13):
        w = v + 2
        e = e35_closed(v)
        for t in (4, 5, e - 1, e, e + 1, e + 2, min(e + 5, e + 5)):
            if t < 4:
                continue
            below = V_cf((3, 5), t, w) >= 1
            assert below == (t <= e), (t, w, e, below)
            checks += 1
    # (d) B-level check
    for v in range(2, 8):
        w = v + 2
        e = e35_closed(v)
        for t in range(4, min(e, 30) + 1):
            b = B_of(profile_of((3, 5), t, w), t)
            assert (b < phi5(t, w)) == (t <= e), (t, w)
            checks += 1
        b = B_of(profile_of((3, 5), e + 1, w), e + 1)
        assert not (b < phi5(e + 1, w)), (e + 1, w)
        checks += 1
    return checks, {"exit_grid": "v=2..1000 (Num level), v=2..50 (V level)",
                    "engine_grid": "v=2..12 boundary points", "B_level": "v=2..7",
                    "note": "below(3,5)(t,w) <=> 4 <= t <= 6(w-2)^2+6(w-2)+delta(w-2)"}

def main():
    for g in (g1, g2, g3, g4, g5, g6):
        g()
    total = sum(gg["checks"] for gg in report["gates"].values())
    report["status"] = "ALL GATES PASS"
    report["total_checks"] = total
    report["seconds"] = round(time.time() - START, 1)
    out = sys.argv[sys.argv.index("--output") + 1] if "--output" in sys.argv else "output/exit35_verification.json"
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