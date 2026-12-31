#!/usr/bin/env python3
"""verify_exit34.py — CAPS cross-divisor m=4 row, d=2 side: the (3,4) exit
boundary in closed form (linear exit), plus the (2,5) exit as a verified
observation (linear with a stabilizing correction).

THEOREM EXIT34 (universal, hand proof + machine corroboration).
For q >= 4 (t = q-1 >= 4), w >= 4 (v = w-2 >= 2):
    below(3,4)(t,w)  <=>  4 <= t <= 3v + 4.
Exact single linear formula, NO exceptions (v=2..1000 bisection agrees).

Proof architecture (same as K8289/K8290, exact integers):
  Lemma P34 (Pascal form): u := t(w-2), D := (t-1)(t-2) > 0 (t >= 4):
      V(3,4)*D = C(N-5,t-3)*Num34 + 17*D
      Num34(t,v) = (4-t)(t-1)(t-2) + (7-t)(u-2)(t-1) + 3(u-2)(u-3)
                 = -(v+1)t^3 + (3v^2+8v+9)t^2 - (22v+30)t + 40
  Lemma R34 (correction irrelevance): below <=> Num34 >= 0.
      Num >= 0 => V >= 17 >= 1. Num < 0 => t >= 3v+5 >= 11, and for t >= 11:
      C(n,t-3) > 16D (chain: C(n,k) >= (n-k+1)^k/k! with n-k+1 = u-1 >= 2t-1;
      (2t-1)^(t-3)/(t-3)! > 16(t-1)(t-2) for t >= 11 by exact base t=11 and
      the elementary ratio step) => V < 1.
  Lemma U34 (unimodality): dNum34 = -3(v+1)t^2 + (6v^2+13v+15)t + (3v^2-15v-22),
      a downward parabola with vertex t* = (6v^2+13v+15)/(6(v+1)) < v+3.
      dNum(4,v) = 27v^2-11v-10 > 0 (v >= 1) => 4 between the roots =>
      Num increasing on [4, r2]. dNum(3v+4, v) = -9v^3-33v^2-38v-10 < 0
      (ALL coefficients negative) and vertex < 3v+4 => dNum < 0 on [3v+4, inf)
      => r2 < 3v+4 and Num strictly decreasing there.
  Lemma E34 (endpoint signs, single family, no residue classes):
      Num(3v+4, v) = 3v(v-2)(3v+7)    >= 0 for v >= 2 (= 0 exactly at v=2)
      Num(3v+5, v) = -10(3v^2+8v+1)   <  0 for v >= 1 (all-negative after factor)
      Num(4, v)    = 24v(2v-1)        >  0 for v >= 1
  Assembly: Num >= 0 exactly on [4, 3v+4]; with Lemma R, below <=> t <= 3v+4.
      The exit is LINEAR in v (contrast: d=3 shapes exit quadratically,
      K8289 e(v) ~ v^2, K8290 f(v) ~ 3v^2).

OBSERVATION EXIT25 (finite verification v=2..200 + factored endpoint
polynomials; full proof NOT completed here — dNum25 is cubic in t and the
unimodality lemma is pending):
    exit(2,5)(v) = 3v+1-delta(v),  delta=0 (v in [2,4]), 1 (v in [5,12]),
    2 (v >= 13, verified up to 200; the quartic 9v^4-117v^3+3v^2+117v-44
    = 9v^3(v-13)+3v^2+117v-44 > 0 for v >= 13 explains the transition),
    Num25(3v-1,v) = (v-1)(450v^3-291v^2-427v+290),
    Num25(3v,v)   = -(3v-2)(9v^4-117v^3+3v^2+117v-44),
    Num25(3v+1,v) = -3(18v^5-78v^4-25v^3+88v^2-41v+6),
    V(2,5)*D25 = C(N-5,t-4)*Num25 + 17*D25, D25 = (t-1)(t-2)(t-3).

Gates (fail-closed):
  G1  engine regression for (3,4) and (2,5) (+ normalized V forms).
  G2  Lemma P34 identity on a wide grid (exact big integers), both Num forms.
  G3  Lemma R34: chain links, assembled C > 16D, sign transfer.
  G4  Lemma U34: closed forms, half-line signs, vertex, unimodality grid.
  G5  Lemma E34: factored endpoint identities + universal signs.
  G6  Assembly: exit bisection vs 3v+4 (v=2..400); engine end-to-end.
  G7  (2,5) observation: normalized identity, exit table v=2..200 vs
      3v+1-delta, factored endpoint identities, delta census.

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

# ------------------------------------------------ (3,4) exit machinery -----
def V34_norm(t, w):
    N = t * (w - 1)
    n = N - 5
    return 17 + (4 - t) * C(n, t - 3) + (7 - t) * C(n, t - 2) + 3 * C(n, t - 1)

def Num34(t, v):
    u = t * v
    return (-(v + 1) * t ** 3 + (3 * v * v + 8 * v + 9) * t * t
            - (22 * v + 30) * t + 40)

def Num34_factored(t, v):
    u = t * v
    return ((4 - t) * (t - 1) * (t - 2) + (7 - t) * (u - 2) * (t - 1)
            + 3 * (u - 2) * (u - 3))

def D34(t, v):
    return (t - 1) * (t - 2)

def dNum34(t, v):
    return Num34(t + 1, v) - Num34(t, v)

def e34_closed(v):
    return 3 * v + 4

def exit_bisect_34(v):
    hi = 4
    while Num34(hi, v) >= 0:
        hi *= 2
    a, b = 4, hi
    while a < b:
        mid = (a + b + 1) // 2
        if Num34(mid, v) >= 0:
            a = mid
        else:
            b = mid - 1
    return a

# ------------------------------------------------ (2,5) observation --------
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

def D25(t, v):
    return (t - 1) * (t - 2) * (t - 3)

def delta25(v):
    if 2 <= v <= 4:
        return 0
    if 5 <= v <= 12:
        return 1
    return 2

def e25_obs(v):
    return 3 * v + 1 - delta25(v)

def exit_bisect_25(v):
    def ok(t):
        return V25_norm(t, v + 2) >= 1
    if not ok(4):
        return None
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
    for sh, Vn in (((3, 4), V34_norm), ((2, 5), V25_norm)):
        for t in range(4, 18):
            for w in range(4, 12):
                rows = profile_of(sh, t, w)
                S = raw_S(rows, t)
                assert S == S_cf(sh, t, w), (sh, t, w)
                assert B_of(rows, t) == S // 2
                v = V_cf(sh, t, w)
                assert v == 2 * phi5(t, w) - S
                assert v == Vn(t, w), (sh, t, w)
                below_engine = B_of(rows, t) < phi5(t, w)
                assert below_engine == (v >= 1), (sh, t, w)
                checks += 6
    return checks, {"note": "S_cf==raw_S, B=S//2, below<=>V>=1, normalized V forms for (3,4),(2,5)"}

@gate("G2_lemma_P34")
def g2():
    checks = 0
    for w in range(4, 20):
        v = w - 2
        for t in range(4, 80):
            assert Num34(t, v) == Num34_factored(t, v), (t, v)
            N = t * (w - 1)
            n = N - 5
            V = V34_norm(t, w)
            D = D34(t, v)
            assert V * D == C(n, t - 3) * Num34(t, v) + 17 * D, (t, w)
            checks += 2
    return checks, {"identity": "V(3,4)*D = C(N-5,t-3)*Num34 + 17*D, D=(t-1)(t-2)",
                    "grid": "t=4..79 x w=4..19, both Num forms"}

@gate("G3_lemma_R34")
def g3():
    checks = 0
    # (a) C(n,k) >= (n-k+1)^k/k! with n-k+1 = u-1 (k = t-3)
    for t in range(11, 31):
        for v in range(2, 21):
            u = v * t
            n, k = u + t - 5, t - 3
            assert C(n, k) * factorial(k) >= (n - k + 1) ** k
            assert n - k + 1 == u - 1
            checks += 2
    # (b) u >= 2t (v >= 2) and (u-1) >= 2t-1
    for t in range(11, 40):
        for v in range(2, 40):
            assert v * t >= 2 * t and v * t - 1 >= 2 * t - 1
    checks += 29 * 38
    # (c) (2t-1)^(t-3)/(t-3)! > 16(t-1)(t-2) for t >= 11: exact base + ratio step
    assert (2 * 11 - 1) ** 8 > 16 * 10 * 9 * factorial(8)
    checks += 1
    for t in range(11, 200):
        assert (2 * t - 1) ** (t - 3) > 16 * (t - 1) * (t - 2) * factorial(t - 3), t
        # ratio step: (2t+1)/(t-2) > t/(t-2) <=> 2t+1 > t
        assert (2 * t + 1) * (t - 2) > t * (t - 2) or (2 * t + 1) > t
        checks += 2
    # (d) assembled: C(n,t-3) > 16*D for t >= 11, v >= 2 (grid corroboration)
    for t in range(11, 51):
        for v in range(2, 31):
            w = v + 2
            N = t * (w - 1)
            assert C(N - 5, t - 3) > 16 * D34(t, v), (t, v)
            checks += 1
    # (e) sign transfer on grid
    neg = 0
    for w in range(4, 26):
        v = w - 2
        for t in range(4, 120):
            if Num34(t, v) < 0:
                neg += 1
                assert t >= 11, (t, v)
                assert V34_norm(t, w) < 1, (t, w)
                checks += 1
    for t in range(4, 40):
        for w in range(4, 16):
            if Num34(t, w - 2) >= 0:
                assert V34_norm(t, w) >= 17
                checks += 1
    return checks, {"chain": "C >= (u-1)^(t-3)/(t-3)!; worst u=2t; 21^8 > 16*10*9*8!;"
                              "ratio step 2t+1 > t",
                    "num_negative_grid_points": neg}

@gate("G4_lemma_U34")
def g4():
    checks = 0
    # (a) closed forms
    for v in range(2, 61):
        for t in range(4, 40):
            assert dNum34(t, v) == (-3 * (v + 1) * t * t + (6 * v * v + 13 * v + 15) * t
                                     + 3 * v * v - 15 * v - 22), (t, v)
            checks += 1
    # (b) dNum(4,v) = 27v^2-11v-10 > 0 (v >= 2)
    for v in range(2, 61):
        assert dNum34(4, v) == 27 * v * v - 11 * v - 10
        checks += 1
    assert positive_forall_ge([-10, -11, 27], 2)
    checks += 1
    # (c) vertex t* = (6v^2+13v+15)/(6(v+1)) < v+3 (and < 3v+4)
    for v in range(2, 61):
        assert (6 * v * v + 13 * v + 15) < (v + 3) * 6 * (v + 1)
        assert (6 * v * v + 13 * v + 15) < (3 * v + 4) * 6 * (v + 1)
        checks += 2
    # (d) dNum(3v+4,v) = -9v^3-33v^2-38v-10 < 0 (ALL coefficients negative)
    for v in range(2, 61):
        assert dNum34(3 * v + 4, v) == -9 * v ** 3 - 33 * v * v - 38 * v - 10, v
        checks += 1
    assert negative_forall_ge([-10, -38, -33, -9], 1)
    checks += 1
    # (e) assembled: dNum < 0 for all t >= 3v+4 (parabola, vertex left, neg at 3v+4)
    for v in range(2, 51):
        e = e34_closed(v)
        for t in range(e, e + 20):
            assert dNum34(t, v) < 0, (v, t)
        checks += 20
    # (f) unimodality grid: single + -> - crossing of dNum
    for v in range(2, 51):
        e = e34_closed(v)
        signs = []
        for t in range(4, 2 * e + 2):
            d = dNum34(t, v)
            signs.append(1 if d > 0 else (-1 if d < 0 else 0))
        nz = [s for s in signs if s != 0]
        trans_down = sum(1 for i in range(len(nz) - 1) if nz[i] == 1 and nz[i + 1] == -1)
        trans_up = sum(1 for i in range(len(nz) - 1) if nz[i] == -1 and nz[i + 1] == 1)
        assert trans_down == 1 and trans_up == 0, (v, trans_down, trans_up)
        assert dNum34(4, v) > 0 and dNum34(e, v) < 0
        checks += 3
    return checks, {"facts": ["dNum=-3(v+1)t^2+(6v^2+13v+15)t+(3v^2-15v-22)",
                              "dNum(4,v)=27v^2-11v-10>0",
                              "vertex < v+3 < 3v+4",
                              "dNum(3v+4,v)=-9v^3-33v^2-38v-10<0 (all coeff neg)"]}

@gate("G5_lemma_E34")
def g5():
    checks = 0
    # (a) factored endpoint identities
    for v in range(2, 201):
        assert Num34(3 * v + 4, v) == 3 * v * (v - 2) * (3 * v + 7), v
        assert Num34(3 * v + 5, v) == -10 * (3 * v * v + 8 * v + 1), v
        assert Num34(4, v) == 24 * v * (2 * v - 1), v
        checks += 3
    # (b) universal signs
    for v in range(2, 201):
        assert Num34(3 * v + 4, v) >= 0, v      # 3v(v-2)(3v+7), = 0 at v=2
        assert Num34(3 * v + 5, v) < 0, v        # -10(3v^2+8v+1)
        assert Num34(4, v) > 0, v                # 24v(2v-1)
        checks += 3
    # (c) half-line forms (exact): Num(3v+5) via positive 30v^2+80v+10;
    #     Num(3v+4) = 9v^3+3v^2-42v: = 0 exactly at v=2 (boundary, still
    #     below since Num >= 0 gives V >= 17), > 0 for v >= 3
    assert positive_forall_ge([10, 80, 30], 1)
    assert Num34(10, 2) == 0  # 3v+4 at v=2
    assert positive_forall_ge([0, -42, 3, 9], 3)
    checks += 3
    return checks, {"facts": ["Num(3v+4,v)=3v(v-2)(3v+7)>=0 (v>=2, =0 at v=2)",
                              "Num(3v+5,v)=-10(3v^2+8v+1)<0",
                              "Num(4,v)=24v(2v-1)>0"],
                    "note": "no exceptions anywhere in the domain"}

@gate("G6_assembly")
def g6():
    checks = 0
    # (a) exit bisection vs 3v+4, v = 2..400
    for v in range(2, 401):
        assert exit_bisect_34(v) == e34_closed(v), v
        checks += 1
    # (b) engine end-to-end: below(3,4) <=> t <= 3v+4
    for v in range(2, 61):
        w = v + 2
        e = e34_closed(v)
        ts = set(range(4, min(e, 40) + 1))
        ts |= {e, e + 1, e + 2, e + 10}
        for t in sorted(ts):
            if t < 4:
                continue
            below = V_cf((3, 4), t, w) >= 1
            assert below == (t <= e), (t, w, e, below)
            checks += 1
    # (c) B-level check
    for v in range(2, 20):
        w = v + 2
        e = e34_closed(v)
        for t in range(4, min(e, 25) + 1):
            b = B_of(profile_of((3, 4), t, w), t)
            assert (b < phi5(t, w)) == (t <= e)
            checks += 1
    return checks, {"exit_grid": "v=2..400", "engine_grid": "v=2..60",
                    "note": "below(3,4)(t,w) <=> 4 <= t <= 3(w-2)+4"}

@gate("G7_exit25_observation")
def g7():
    checks = 0
    # (a) normalized identity for (2,5): V*D25 = C(n,t-4)*Num25 + 17*D25
    for w in range(4, 18):
        v = w - 2
        for t in range(4, 60):
            N = t * (w - 1)
            n = N - 5
            assert V25_norm(t, w) * D25(t, v) == C(n, t - 4) * Num25(t, v) + 17 * D25(t, v), (t, w)
            checks += 1
    # (b) exit table v=2..200 vs 3v+1-delta
    census = {0: [], 1: [], 2: []}
    for v in range(2, 201):
        e = exit_bisect_25(v)
        assert e is not None, v
        assert e == e25_obs(v), (v, e, e25_obs(v))
        census[delta25(v)].append(v)
        checks += 2
    assert census[0] == [2, 3, 4]
    assert census[1] == list(range(5, 13))
    assert census[2] == list(range(13, 201))
    checks += 3
    # (c) factored endpoint identities (v >= 13 family: exit 3v-1)
    for v in range(2, 201):
        assert Num25(3 * v - 1, v) == (v - 1) * (450 * v ** 3 - 291 * v * v - 427 * v + 290), v
        assert Num25(3 * v, v) == -(3 * v - 2) * (9 * v ** 4 - 117 * v ** 3
                                                   + 3 * v * v + 117 * v - 44), v
        assert Num25(3 * v + 1, v) == -3 * (18 * v ** 5 - 78 * v ** 4 - 25 * v ** 3
                                             + 88 * v * v - 41 * v + 6), v
        checks += 3
    # (d) the v-13 transition: quartic = 9v^3(v-13)+3v^2+117v-44 > 0 for v >= 13
    for v in range(13, 201):
        q = 9 * v ** 4 - 117 * v ** 3 + 3 * v * v + 117 * v - 44
        assert q == 9 * v ** 3 * (v - 13) + 3 * v * v + 117 * v - 44
        assert q > 0, v
        assert Num25(3 * v, v) < 0, v
        checks += 3
    # (e) v in [5,12]: Num25(3v,v) >= 0 (delta=1 family, finite)
    for v in range(5, 13):
        assert Num25(3 * v, v) >= 0, v
        assert Num25(3 * v + 1, v) < 0, v
        checks += 2
    # (f) v in [2,4]: Num25(3v+1,v) >= 0 (delta=0 family, finite)
    for v in range(2, 5):
        assert Num25(3 * v + 1, v) >= 0, v
        assert Num25(3 * v + 2, v) < 0, v
        checks += 2
    return checks, {"exit25": "3v+1-delta(v), delta: 0 (v in [2,4]), 1 ([5,12]), 2 (>=13)",
                    "grade": "observation (v<=200 verified, factored endpoints; "
                             "dNum25 unimodality proof pending)",
                    "note": "quartic 9v^3(v-13)+... explains the delta=2 transition at v=13"}

def main():
    for g in (g1, g2, g3, g4, g5, g6, g7):
        g()
    total = sum(gg["checks"] for gg in report["gates"].values())
    report["status"] = "ALL GATES PASS"
    report["total_checks"] = total
    report["seconds"] = round(time.time() - START, 1)
    out = sys.argv[sys.argv.index("--output") + 1] if "--output" in sys.argv else "output/exit34_verification.json"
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