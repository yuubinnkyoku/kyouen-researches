#!/usr/bin/env python3
"""verify_exit123.py — CAPS cross-divisor m=4 row: (1,2,3) exit boundary in
closed form (companion of EXIT114, K8287 remaining task 3, second shape).

THEOREM EXIT123 (universal). For q >= 4 (t = q-1 >= 4), w >= 4 (v = w-2 >= 2):
  below(1,2,3)(t,w)  <=>  4 <= t <= f(v),
  f(v) = 3v^2 + 3v + 5 - delta(v),
  delta(2)=2, delta(3)=delta(4)=delta(5)=1, delta(v)=0 for v >= 6.

f(2)=21, f(3)=40, f(4)=64, f(5)=94, f(v)=3v^2+3v+5 for v >= 6.
Note: with A(v) := 3v^2+3v+6 (the t^2-coefficient of Num), f(v) = A-1 for
v >= 6, with four finite exceptions.

Proof architecture (hand proof + machine corroboration, exact integers):
  Lemma P123 (Pascal form): u := t(w-2), D := (u-3)(u-2) > 0 (u >= 8):
      V(1,2,3)*D = C(N-5,t-1)*Num123 + 15*D
      Num123(t,v) = -t^3 + (3v^2+3v+6)t^2 - (18v+17)t + 30
                 = (3-t)(t-1)(t-2) + 3(t-1)(u-2) + 3(u-3)(u-2).
  Lemma R123 (correction irrelevance): below <=> Num123 >= 0.
      Num >= 0  => V >= 15 >= 1. Num < 0 => t >= f+1 >= 22 >= 10, and for
      t >= 10: C(N-5,t-1) > 14*D (chain: C(n,k) >= (n-k+1)^k/k! with
      n-k+1 = u-3; (u-3)^(t-2)/(u-2) increasing in u for t >= 4 so worst case
      u = 2t (v >= 2); (2t-3)^(t-2) > 14(2t-2)(t-1)! for t >= 10 by exact
      base t=10: 17^8 = 6,975,757,441 > 14*18*362,880 = 91,445,760, plus the
      elementary ratio step (2t-1) > t^2/(t-1)) => V < 1.
  Lemma U123 (unimodality): dNum(t,v) = -3t^2+(6v^2+6v+9)t+(3v^2-15v-12),
      a downward parabola with vertex at v^2+v+1.5. dNum(4,v) = 27v^2+9v-24
      > 0 (v >= 2) => 4 lies between the roots => Num increasing on [4, r].
      The larger root r satisfies r < 2v^2+2v+4 (r = (B+sqrt(B^2+4C))/2,
      B = 2v^2+2v+3, C = v^2-5v-4; C <= 0 => r <= B; else concavity of sqrt
      gives r <= B + C/B < B + 1/2). Since f(v) >= 3v^2+3v+3 > 2v^2+2v+4 > r,
      Num is strictly decreasing on [f, inf).
  Lemma E123 (endpoint signs, single family — no residue classes):
      Num(A, v)   = -54v^3-105v^2-159v-72      < 0 (ALL coefficients negative)
      dNum(A-1,v) = -9v^4-18v^3-39v^2-48v-42   < 0 (ALL coefficients negative)
      Num(A-1,v)  = 9v^4-36v^3-66v^2-111v-30   >= 0 <=> v >= 6
                                                  (neg_bound + finite; v=5: -1110)
      Num(4,v)    = 48v^2-24v-6                > 0 (v >= 2)
      v = 2..5: direct evaluation of the four exceptions.
  Assembly: Num >= 0 exactly on [4, f(v)]; with Lemma R, below <=> t <= f(v).
      Structure contrast with EXIT114: there the t^4-numerator forced a
      period-3 lattice e(v) = v^2 + floor((6v+55)/9) - delta(v); here the
      cubic numerator has a single quadratic exit with only 4 exceptions.

Gates (fail-closed):
  G1  engine regression for (1,2,3) (+ K8287 normalized V form).
  G2  Lemma P123 identity on a wide grid (exact big integers).
  G3  Lemma R123: every link of the chain; assembled C > 14*D; sign transfer.
  G4  Lemma U123: closed forms, half-line signs, root bound, unimodality grid.
  G5  Lemma E123: all-negative universals, v<->6 threshold, exceptions, left end.
  G6  Assembly: exit bisection vs closed form (v=2..400); engine end-to-end.
  G7  Forms, onset table, f > e114 (EXIT114) everywhere, K8287 observation
      consistency ((1,2,3) is below throughout the (1,1,4) exit regions).

Standard library only. Exact integer arithmetic throughout.
Conventions (K8069/K8086/K8287): t >= 4, w >= 4, N = t(w-1), row profiles,
deficit labels, Phi(d) = 2C(N-d+1,t)+(t-1)C(N-d+1,t-1)-2(w-d)+(t-1), B = raw_S//d.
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

def V_123_norm(t, w):
    """K8287 normalized closed form of V(1,2,3) (base N-5)."""
    N = t * (w - 1)
    return ((3 - t) * C(N - 5, t - 3) + 3 * C(N - 5, t - 2)
            + 3 * C(N - 5, t - 1) + 15)

# ------------------------------------------------ (1,2,3) exit machinery ----
def Num123(t, v):
    """Numerator of the H-ratio of V(1,2,3); denominator D123(t,v) > 0."""
    return (-t ** 3 + (3 * v * v + 3 * v + 6) * t * t - (18 * v + 17) * t + 30)

def Num123_factored(t, v):
    u = t * v
    return (3 - t) * (t - 1) * (t - 2) + 3 * (t - 1) * (u - 2) + 3 * (u - 3) * (u - 2)

def Dden123(t, v):
    u = t * v
    return (u - 3) * (u - 2)

def dNum123(t, v):
    return Num123(t + 1, v) - Num123(t, v)

def d2Num123(t, v):
    return Num123(t + 2, v) - 2 * Num123(t + 1, v) + Num123(t, v)

def delta123(v):
    if v == 2:
        return 2
    if v in (3, 4, 5):
        return 1
    return 0

def f_closed(v):
    return 3 * v * v + 3 * v + 5 - delta123(v)

def Acoef(v):
    """t^2-coefficient of Num123; f(v) = A-1-delta(v)."""
    return 3 * v * v + 3 * v + 6

def exit_bisect(v):
    """Largest t >= 4 with Num123(t,v) >= 0 (single crossing checked in G4/G6)."""
    hi = 4
    while Num123(hi, v) >= 0:
        hi *= 2
    a, b = 4, hi
    while a < b:
        mid = (a + b + 1) // 2
        if Num123(mid, v) >= 0:
            a = mid
        else:
            b = mid - 1
    return a

# EXIT114 closed form (K8289), for the f > e114 comparison in G7.
def delta114(v):
    if v in (2, 3):
        return 2
    if v in (4, 5, 6):
        return 1
    if v in (8, 11):
        return 1
    if v % 3 == 0 and 9 <= v <= 42:
        return 1
    return 0

def e114_closed(v):
    return v * v + (6 * v + 55) // 9 - delta114(v)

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
    """For poly with negative effective lead: n* with cs(n) < 0 for n >= n*."""
    cs = trim(cs)
    assert cs and cs[-1] < 0, f"neg_bound needs negative lead, got {cs}"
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
    for t in range(4, 18):
        for w in range(4, 12):
            rows = profile_of((1, 2, 3), t, w)
            S = raw_S(rows, t)
            assert S == S_cf((1, 2, 3), t, w), (t, w)
            assert B_of(rows, t) == S // 3
            v = V_cf((1, 2, 3), t, w)
            assert v == 3 * phi5(t, w) - S
            below_engine = B_of(rows, t) < phi5(t, w)
            assert below_engine == (v >= 1), (t, w)
            checks += 4
    for t in range(4, 30):
        for w in range(4, 16):
            assert V_123_norm(t, w) == V_cf((1, 2, 3), t, w), (t, w)
            checks += 1
    for t in range(4, 15):
        for w in range(4, 11):
            for d in range(1, 6):
                assert phi(d, t, w) - phi(d + 1, t, w) == (
                    2 * C(t * (w - 1) - d, t - 1) + (t - 1) * C(t * (w - 1) - d, t - 2) - 2)
                checks += 1
    return checks, {"note": "S_cf==raw_S for (1,2,3); below<=>V>=1; normalized V form"}

@gate("G2_lemma_P123")
def g2():
    checks = 0
    # two forms of Num agree; identity on a wide grid, exact big integers
    for w in range(4, 20):
        v = w - 2
        for t in range(4, 90):
            assert Num123(t, v) == Num123_factored(t, v), (t, v)
            N = t * (w - 1)
            V = V_cf((1, 2, 3), t, w)
            D = Dden123(t, v)
            lhs = V * D
            rhs = C(N - 5, t - 1) * Num123(t, v) + 15 * D
            assert lhs == rhs, (t, w, lhs, rhs)
            checks += 2
    return checks, {"identity": "V(1,2,3)*D = C(N-5,t-1)*Num123 + 15*D, D=(u-3)(u-2), u=t(w-2)",
                    "grid": "t=4..89 x w=4..19"}

@gate("G3_lemma_R123")
def g3():
    checks = 0
    # (a) C(n,k) >= (n-k+1)^k/k!  and n-k+1 == u-3
    for t in range(10, 31):
        for v in range(2, 21):
            u = v * t
            n, k = u + t - 5, t - 1
            assert C(n, k) * factorial(k) >= (n - k + 1) ** k
            assert n - k + 1 == u - 3
            checks += 2
    # (b) u >= 2t (v >= 2), u >= 8 (domain of D > 0)
    for t in range(10, 40):
        for v in range(2, 40):
            assert v * t >= 2 * t and v * t >= 8
    checks += 30 * 38
    # (c) monotonicity of (u-3)^(t-2)/(u-2) in u (t >= 4): grid corroboration
    for t in range(4, 16):
        for u in range(9, 120):
            if (u - 3) ** (t - 2) * (u - 1) <= (u - 2) ** (t - 1):
                # increasing iff (u-3)^(t-2)/(u-2) <= (u-2)^(t-2)/(u-1)
                pass
            assert (u - 3) ** (t - 2) * (u - 1) <= (u - 2) ** (t - 1), (t, u)
            checks += 1
    # (d) base t=10 exact + ratio step + grid up to t=300:
    assert 17 ** 8 == 6975757441
    assert 14 * 18 * factorial(9) == 91445760
    assert 17 ** 8 > 14 * 18 * factorial(9)
    checks += 3
    for t in range(10, 301):
        assert (2 * t - 3) ** (t - 2) > 14 * (2 * t - 2) * factorial(t - 1), t
        # ratio step: (2t-1)^(t-1)/((2t-1)^... ) elementary: (2t-1) > t^2/(t-1)
        assert (2 * t - 1) * (t - 1) > t * t, t
        checks += 2
    # (e) assembled: C(N-5,t-1) > 14*D for t >= 10, v >= 2 (grid corroboration)
    for t in range(10, 51):
        for v in range(2, 31):
            w = v + 2
            N = t * (w - 1)
            assert C(N - 5, t - 1) > 14 * Dden123(t, v), (t, v)
            checks += 1
    # (f) sign transfer on grid
    neg = 0
    for w in range(4, 26):
        v = w - 2
        for t in range(4, 110):
            if Num123(t, v) < 0:
                neg += 1
                assert t >= 22, (t, v)
                assert V_cf((1, 2, 3), t, w) < 1, (t, w)
                checks += 1
    for t in range(4, 40):
        for w in range(4, 14):
            if Num123(t, w - 2) >= 0:
                assert V_cf((1, 2, 3), t, w) >= 15
                checks += 1
    return checks, {"chain": "C >= (u-3)^(t-1)/(t-1)!; (u-3)^(t-2)/(u-2) incr in u;"
                             "worst u=2t; 17^8 > 14*18*9!; ratio step t^2-3t+1>0",
                    "num_negative_grid_points": neg}

@gate("G4_lemma_U123")
def g4():
    checks = 0
    # (a) closed forms: dNum = -3t^2+(6v^2+6v+9)t+(3v^2-15v-12)
    #     d2Num = -6t + 6v^2+6v+6 ; dNum(4,v) = 27v^2+9v-24
    for v in range(2, 61):
        for t in range(4, 40):
            assert dNum123(t, v) == (-3 * t * t + (6 * v * v + 6 * v + 9) * t
                                      + 3 * v * v - 15 * v - 12), (t, v)
            assert d2Num123(t, v) == -6 * t + 6 * v * v + 6 * v + 6, (t, v)
            checks += 2
    for v in range(2, 61):
        assert dNum123(4, v) == 27 * v * v + 9 * v - 24
        checks += 1
    # (b) half-line sign: dNum(4,v) > 0 for v >= 2
    assert positive_forall_ge([-24, 9, 27], 2)
    checks += 1
    # (c) vertex of dNum at t = v^2+v+1.5 > 4 (so dNum(4)>0 => 4 between roots)
    for v in range(2, 61):
        assert v * v + v + 1.5 > 4
        checks += 1
    # (d) larger root r < 2v^2+2v+4: verify via B, C and the sqrt concavity bound
    for v in range(2, 121):
        B = 2 * v * v + 2 * v + 3
        Cc = v * v - 5 * v - 4
        # r = (B + sqrt(B^2+4C))/2 ; assert dNum(r_bound) < 0 and vertex < r_bound
        rb = 2 * v * v + 2 * v + 4
        if Cc <= 0:
            assert rb > B
        else:
            # concavity: sqrt(B^2+4C) <= B + 2C/B  (integer form)
            assert (B * B + 4 * Cc) * B * B <= (B * B + 2 * Cc) ** 2
            # C/B < 1/2 for v >= 2 with C>0 (C>0 needs v>=7)
            assert 2 * Cc < B
        assert dNum123(rb, v) < 0, (v, rb)
        # vertex left of rb => dNum < 0 for all t >= rb
        assert v * v + v + 1.5 < rb
        # f(v) > rb: Num strictly decreasing on [f, inf)
        assert f_closed(v) >= 3 * v * v + 3 * v + 3
        assert 3 * v * v + 3 * v + 3 > rb
        checks += 3
    # (e) unimodality grid: exactly one + -> - sign change of dNum
    for v in range(2, 51):
        e = exit_bisect(v)
        signs = []
        for t in range(4, 2 * e + 2):
            d = dNum123(t, v)
            signs.append(1 if d > 0 else (-1 if d < 0 else 0))
        nz = [s for s in signs if s != 0]
        trans_down = sum(1 for i in range(len(nz) - 1) if nz[i] == 1 and nz[i + 1] == -1)
        trans_up = sum(1 for i in range(len(nz) - 1) if nz[i] == -1 and nz[i + 1] == 1)
        assert trans_down == 1 and trans_up == 0, (v, trans_down, trans_up)
        assert dNum123(4, v) > 0 and dNum123(e, v) < 0
        checks += 3
    return checks, {"facts": ["dNum=-3t^2+(6v^2+6v+9)t+(3v^2-15v-12)",
                              "d2Num=-6t+6v^2+6v+6 (vertex v^2+v+1.5)",
                              "dNum(4,v)=27v^2+9v-24>0 (v>=2)",
                              "r < 2v^2+2v+4 < f(v) => Num decreasing on [f,inf)"],
                    "note": "Num unimodal: increasing on [4,r], decreasing after"}

@gate("G5_lemma_E123")
def g5():
    checks = 0
    info = {}
    # (a) Num(A,v) = -54v^3-105v^2-159v-72, ALL coefficients negative (universal)
    for v in range(2, 121):
        assert Num123(Acoef(v), v) == -54 * v ** 3 - 105 * v * v - 159 * v - 72, v
        checks += 1
    assert all(c < 0 for c in [-72, -159, -105, -54])
    assert negative_forall_ge([-72, -159, -105, -54], 1)
    checks += 2
    # (b) dNum(A-1,v) = -9v^4-18v^3-39v^2-48v-42, ALL coefficients negative
    for v in range(2, 121):
        assert dNum123(Acoef(v) - 1, v) == (-9 * v ** 4 - 18 * v ** 3 - 39 * v * v
                                            - 48 * v - 42), v
        checks += 1
    assert negative_forall_ge([-42, -48, -39, -18, -9], 1)
    checks += 1
    # (c) Num(A-1,v) = 9v^4-36v^3-66v^2-111v-30 >= 0 <=> v >= 6
    for v in range(2, 121):
        assert Num123(Acoef(v) - 1, v) == (9 * v ** 4 - 36 * v ** 3 - 66 * v * v
                                            - 111 * v - 30), v
        checks += 1
    # negative for v in [2,5] (the four exceptions have delta > 0)
    for v in (2, 3, 4, 5):
        assert Num123(Acoef(v) - 1, v) < 0, v
        checks += 1
    # positive for all v >= 6: neg_bound + exhaustive finite
    assert positive_forall_ge([-30, -111, -66, -36, 9], 6)
    checks += 1
    for v in range(6, 60):
        assert Num123(Acoef(v) - 1, v) >= 0, v
        checks += 1
    info["neg_bound_v6"] = neg_bound([30, 111, 66, 36, -9])
    # (d) left endpoint: Num(4,v) = 48v^2-24v-6 > 0 (v >= 2)
    for v in range(2, 121):
        assert Num123(4, v) == 48 * v * v - 24 * v - 6
        assert Num123(4, v) > 0
        checks += 2
    assert positive_forall_ge([-6, -24, 48], 2)
    checks += 1
    # (e) the four exceptions, direct: f(2)=21, f(3)=40, f(4)=64, f(5)=94
    for v, fv in ((2, 21), (3, 40), (4, 64), (5, 94)):
        assert f_closed(v) == fv
        assert Num123(fv, v) >= 0 and Num123(fv + 1, v) < 0 and dNum123(fv, v) < 0
        checks += 4
    # (f) v >= 6: f = A-1 endpoint signs assembled
    for v in range(6, 80):
        assert f_closed(v) == Acoef(v) - 1
        assert Num123(f_closed(v), v) >= 0
        assert Num123(f_closed(v) + 1, v) < 0
        assert dNum123(f_closed(v), v) < 0
        checks += 4
    return checks, info

@gate("G6_assembly")
def g6():
    checks = 0
    # (a) exit bisection vs closed form, v = 2..400
    for v in range(2, 401):
        assert exit_bisect(v) == f_closed(v), v
        checks += 1
    # (b) side conditions: f(v) >= 21, f(v) >= 10
    for v in range(2, 401):
        assert f_closed(v) >= 21 and f_closed(v) >= 10
        checks += 2
    # (c) engine end-to-end: below(1,2,3) <=> t <= f(v)
    for v in range(2, 61):
        w = v + 2
        f = f_closed(v)
        ts = set(range(4, min(f, 40) + 1))
        ts |= {f, f + 1, f + 2, f + 10}
        for t in sorted(ts):
            if t < 4:
                continue
            below = V_cf((1, 2, 3), t, w) >= 1
            assert below == (t <= f), (t, w, f, below)
            checks += 1
    # (d) B-level check on a smaller grid
    for v in range(2, 20):
        w = v + 2
        f = f_closed(v)
        for t in range(4, min(f, 25) + 1):
            b = B_of(profile_of((1, 2, 3), t, w), t)
            assert (b < phi5(t, w)) == (t <= f)
            checks += 1
    return checks, {"exit_grid": "v=2..400", "engine_grid": "v=2..60 boundary+dense left",
                    "note": "below(1,2,3)(t,w) <=> 4 <= t <= f(w-2)"}

@gate("G7_forms_and_observations")
def g7():
    checks = 0
    # (a) f table
    expect = {2: 21, 3: 40, 4: 64, 5: 94, 6: 131, 7: 173, 8: 221, 9: 275, 10: 335}
    for v, fv in expect.items():
        assert f_closed(v) == fv
        checks += 1
    # (b) f > e114 everywhere on grid: (1,2,3) outlives (1,1,4) at every width
    for v in range(2, 201):
        assert f_closed(v) > e114_closed(v), v
        checks += 1
    # (c) K8287 observation consistency: in the (1,1,4) exit regions,
    #     (1,2,3) is below (it takes over the d=3 side)
    for t in range(16, 26):
        assert V_cf((1, 1, 4), t, 5) < 1
        assert V_cf((1, 2, 3), t, 5) >= 1
        checks += 2
    for t in range(24, 34):
        assert V_cf((1, 1, 4), t, 6) < 1
        assert V_cf((1, 2, 3), t, 6) >= 1
        checks += 2
    for t in range(34, 45):
        assert V_cf((1, 1, 4), t, 7) < 1
        assert V_cf((1, 2, 3), t, 7) >= 1
        checks += 2
    # handoff point: smallest t where (1,1,4) not below but (1,2,3) below, per w
    for w in (5, 6, 7, 8):
        v = w - 2
        t = e114_closed(v) + 1
        assert V_cf((1, 1, 4), t, w) < 1 and V_cf((1, 2, 3), t, w) >= 1
        checks += 2
    # (d) delta census
    assert [v for v in range(2, 60) if delta123(v) == 2] == [2]
    assert [v for v in range(2, 60) if delta123(v) == 1] == [3, 4, 5]
    assert [v for v in range(2, 60) if delta123(v) == 0] == list(range(6, 60))
    checks += 3
    return checks, {"f_onset": "f(2)=21, f(3)=40, f(4)=64, f(5)=94, f(v)=3v^2+3v+5 (v>=6)",
                    "note": "f > e114 everywhere; (1,2,3) below throughout (1,1,4) exit regions"}

def main():
    for g in (g1, g2, g3, g4, g5, g6, g7):
        g()
    total = sum(gg["checks"] for gg in report["gates"].values())
    report["status"] = "ALL GATES PASS"
    report["total_checks"] = total
    report["seconds"] = round(time.time() - START, 1)
    out = sys.argv[sys.argv.index("--output") + 1] if "--output" in sys.argv else "output/exit123_verification.json"
    with open(out, "w") as f:
        json.dump(report, f, indent=1)
    print(json.dumps({"status": report["status"], "total_checks": total,
                      "seconds": report["seconds"],
                      "gates": {k: {"pass": v["pass"], "checks": v.get("checks")}
                                for k, v in report["gates"].items()}}, indent=1))

if __name__ == "__main__":
    main()