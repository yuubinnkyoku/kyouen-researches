#!/usr/bin/env python3
"""verify_exit27.py — CAPS cross-divisor m=4 row, d=2 side: the (2,7) exit
STRUCTURE theorem. First figure whose exit DIVERGES at a finite v: exits
e(2)=23, e(3)=52, e(4)=130, e(5)=498, and for every v >= 6 there is NO exit
(below holds for all t >= 4). Also the first normalization with a positive
coefficient that INCREASES with t: (t+21)*C(n,t-2).

THEOREM EXIT27 (universal, hand proof + machine corroboration).
For q >= 4 (t = q-1 >= 4), w >= 4 (v = w-2 >= 2), N = t(w-1), n = N-7:
    V(2,7) = 19 + 9C(n,t-1) + (t+21)C(n,t-2) + (48-4t)C(n,t-3)
           + (58-8t)C(n,t-4) + (33-5t)C(n,t-5) + (7-t)C(n,t-6)
    below(2,7)(t,w)  <=>  V >= 1  <=>  4 <= t <= e(v), where
        e(2)=23, e(3)=52, e(4)=130, e(5)=498,
        e(v) = infinity for v >= 6 (never-exit).

Structural explanation: the Pascal numerator Num27 is a SEXTIC in t whose
leading coefficient is  v^4 - 4v^3 - 8v^2 - 5v - 1:
    v=2: -59, v=3: -115, v=4: -149, v=5: -101, v=6: +113 —
it flips sign in the interval (5,6). While the lead is negative, the exit
e(v) is finite and DIVERGES as v -> 6^- (23, 52, 130, 498: the v=5 lead is
nearly cancelled, stretching the below-interval to t=498); at v = 6 the
increasing positive term (t+21)C(n,t-2) starts dominating every negative
term FOREVER, and the exit escapes to infinity. This is the first
finite-v phase transition of an exit in the m=4 family.

Proof architecture (exact integers):
  Lemma P27 (Pascal form): u := tv, D := (t-1)(t-2)(t-3)(t-4)(t-5) > 0
  (t >= 6):
      V(2,7)*D = C(n,t-6)*Num27 + 19*D,  n = N-7 = t(v+1)-7,
      Num27(t,v) = 9(u-5)(u-4)(u-3)(u-2)(u-1)
                 + (t+21)(u-4)(u-3)(u-2)(u-1)(t-1)
                 + (48-4t)(u-3)(u-2)(u-1)(t-1)(t-2)
                 + (58-8t)(u-2)(u-1)(t-1)(t-2)(t-3)
                 + (33-5t)(u-1)(t-1)(t-2)(t-3)(t-4)
                 + (7-t)(t-1)(t-2)(t-3)(t-4)(t-5)
      (sextic in t; closed form with coefficients as v-polynomials:
       t^6: v^4-4v^3-8v^2-5v-1, t^5: 9v^5+20v^4+50v^3+130v^2+107v+27,
       t^4: -(156v^4+352v^3+761v^2+867v+289),
       t^3: 1071v^3+2298v^2+3323v+1561,
       t^2: -(3684v^2+6500v+4462), t: 6408v+6572, const: -4488.)
  Lemma S27 (small t, all v): t in {4,5,6}: every coefficient
      48-4t, 58-8t, 33-5t, 7-t is positive (>= 24, 10, 3, 1 at t=6),
      so V >= 19 for ALL v — below holds universally on [4,6].
  Lemma DOM27 (domination — the never-exit core, v >= 6, t >= 7):
      each negative share is bounded against C(n,t-2):
        C(n,t-3)/C(n,t-2)   = (t-2)/(tv-4)               <= 1/6
        C(n,t-4)/C(n,t-2)   = (t-2)(t-3)/((tv-4)(tv-3))   <= 1/36
        C(n,t-5)/C(n,t-2)   <= 1/216,  C(n,t-6)/C(n,t-2) <= 1/1296
      because 6(t-j) <= tv-(6-j)-... i.e. t(v-6)+{8,15,22,29} >= 0 for
      v >= 6. With caps max(0,4t-48) <= 4t, max(0,8t-58) <= 8t,
      max(0,5t-33) <= 5t, max(0,t-7) <= t:
        |negatives| <= (4/6 + 8/36 + 5/216 + 1/1296)*t*C(n,t-2)
                     = 1183/1296 * t * C(n,t-2) < t*C(n,t-2) <= (t+21)C(n,t-2),
      hence V >= 19 + 9C(n,t-1) + (113t+27216)/1296*C(n,t-2)
             >= 19 + 9 + 21 > 1   (C(n,t-1), C(n,t-2) >= 1 as tv >= 42).
      No unimodality cascade is needed on the v >= 6 side.
  Lemma R27 (chain + sign transfer, v >= 2, t >= 15):
      C(t+1) := C(n+v+1,t-5) >= C(n,t-5) = C(n,t-6)*(tv-1)/(t-5),
      D(t+1) = D(t)*t/(t-5), so (C/D)(t+1) >= (C/D)(t)*(tv-1)/t
      >= (C/D)(t)*(2t-1)/t > (C/D)(t) for t >= 15, v >= 2; base t=15, v=2:
      C(38,9) = 163011640 > 19*240240 = 4564560. So C(n,t-6) > 19*D
      for ALL t >= 15, v >= 2, and Num27 <= -1 (integer) gives
      V*D = C*Num + 19*D <= -C + 19*D < 0  =>  V < 1.
  Lemma F27 (finite classes v in {2,3,4,5}): e(v) as above; V >= 1 on
      [4,e(v)] by direct exact scan; Num27(t,v) < 0 for all t >= e(v)+1
      by the per-v sextic-in-t scale bound (lead v^4-4v^3-8v^2-5v-1 < 0
      for v <= 5) — e(v)+1 >= 24 > 15, so R27 transfers Num < 0 to
      V < 1 on the whole tail.
  Assembly: below(2,7)(t,w) <=> V >= 1 <=>
      v=2: t <= 23, v=3: t <= 52, v=4: t <= 130, v=5: t <= 498,
      v >= 6: all t >= 4.

Gates (fail-closed):
  G1  engine regression for (2,7) + normalized V form match.
  G2  Lemma P27 identity grid + sextic closed form + v-polynomial
      coefficients + 6th difference 720*(v^4-4v^3-8v^2-5v-1) + lead sign
      flip (-59,-115,-149,-101 | +113).
  G3  Lemma S27 (t in [4,6] universal) + Lemma R27 (ratio identities,
      base t=15, assembled monotone chain grid, C > 19*D grid,
      sign transfer grid).
  G4  Lemma DOM27: share identities, per-factor 1/6 bounds, caps,
      1183/1296 < 1, assembled fraction grid, V >= 1 grids.
  G5  Lemma F27: per-v scans, per-v sextic tails (scale bound + direct
      corroboration), boundary signs.
  G6  Assembly: exit bisection == {23,52,130,498}; never-exit grids;
      engine end-to-end; B-level.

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

EXITS27 = {2: 23, 3: 52, 4: 130, 5: 498}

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

# ------------------------------------------------ (2,7) machinery ----------
def V27_norm(t, w):
    N = t * (w - 1)
    n = N - 7
    return (19 + 9 * C(n, t - 1) + (t + 21) * C(n, t - 2) + (48 - 4 * t) * C(n, t - 3)
            + (58 - 8 * t) * C(n, t - 4) + (33 - 5 * t) * C(n, t - 5)
            + (7 - t) * C(n, t - 6))

def Num27(t, v):
    u = t * v
    return (9 * (u - 5) * (u - 4) * (u - 3) * (u - 2) * (u - 1)
            + (t + 21) * (u - 4) * (u - 3) * (u - 2) * (u - 1) * (t - 1)
            + (48 - 4 * t) * (u - 3) * (u - 2) * (u - 1) * (t - 1) * (t - 2)
            + (58 - 8 * t) * (u - 2) * (u - 1) * (t - 1) * (t - 2) * (t - 3)
            + (33 - 5 * t) * (u - 1) * (t - 1) * (t - 2) * (t - 3) * (t - 4)
            + (7 - t) * (t - 1) * (t - 2) * (t - 3) * (t - 4) * (t - 5))

# sextic-in-t coefficients as ASCENDING v-polynomial coefficient lists
LEAD27 = [-1, -5, -8, -4, 1]                      # v^4-4v^3-8v^2-5v-1
C5_27 = [27, 107, 130, 50, 20, 9]                 # 9v^5+20v^4+50v^3+130v^2+107v+27
C4_27 = [-289, -867, -761, -352, -156]            # -(156v^4+352v^3+761v^2+867v+289)
C3_27 = [1561, 3323, 2298, 1071]                  # 1071v^3+2298v^2+3323v+1561
C2_27 = [-4462, -6500, -3684]                     # -(3684v^2+6500v+4462)
C1_27 = [6572, 6408]                              # 6408v+6572
C0_27 = [-4488]

def Num27_tpoly_cs(v):
    """Ascending coefficients of Num27 as a sextic in t (per-v)."""
    return [C0_27[0], pval(C1_27, v), pval(C2_27, v), pval(C3_27, v),
            pval(C4_27, v), pval(C5_27, v), pval(LEAD27, v)]

def D27(t):
    return (t - 1) * (t - 2) * (t - 3) * (t - 4) * (t - 5)

def exit_bisect_V27(v):
    """V-level exit for v <= 5 (finite by F27); fail-closed if none found."""
    def ok(t):
        return V27_norm(t, v + 2) >= 1
    assert ok(4), v
    hi = 4
    while ok(hi):
        hi *= 2
        assert hi <= 1 << 22, "no exit found (never-exit v?)"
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
            rows = profile_of((2, 7), t, w)
            S = raw_S(rows, t)
            assert S == S_cf((2, 7), t, w), (t, w)
            assert B_of(rows, t) == S // 2
            v = V_cf((2, 7), t, w)
            assert v == 2 * phi5(t, w) - S
            assert v == V27_norm(t, w), (t, w)
            below_engine = B_of(rows, t) < phi5(t, w)
            assert below_engine == (v >= 1), (t, w)
            checks += 6
    # wider normalization match (engine-level closed form)
    for t in range(4, 36):
        for w in range(4, 25):
            assert V_cf((2, 7), t, w) == V27_norm(t, w), (t, w)
            checks += 1
    return checks, {"note": "S_cf==raw_S, B=S//2, below<=>V>=1, normalized V for (2,7): "
                            "V=19+9C(N-7,t-1)+(t+21)C(N-7,t-2)+(48-4t)C(N-7,t-3)"
                            "+(58-8t)C(N-7,t-4)+(33-5t)C(N-7,t-5)+(7-t)C(N-7,t-6) "
                            "(basis C(N-7,*)); engine==norm t=4..35 x w=4..24"}

@gate("G2_lemma_P27")
def g2():
    checks = 0
    for w in range(4, 20):
        v = w - 2
        for t in range(6, 80):
            N = t * (w - 1)
            n = N - 7
            assert n - t + 6 == t * v - 1, (t, w)  # basis relation of the upward ratios
            V = V27_norm(t, w)
            D = D27(t)
            assert V * D == C(n, t - 6) * Num27(t, v) + 19 * D, (t, w)
            # per-v sextic closed form
            cs = Num27_tpoly_cs(v)
            assert pval(cs, t) == Num27(t, v), (t, v)
            checks += 3
    # v-polynomial coefficients spot-check
    for v in range(2, 41):
        cs = Num27_tpoly_cs(v)
        for t in (6, 9, 14, 23, 40, 77):
            assert pval(cs, t) == Num27(t, v), (v, t)
        checks += 6
    # 6th forward difference = 720 * lead(v) (sextic confirmation)
    for v in range(2, 40):
        d6 = 0
        for k in range(7):
            d6 += comb(6, k) * (-1) ** k * Num27(20 - k, v)
        assert d6 == 720 * pval(LEAD27, v), (v, d6)
        checks += 1
    # lead sign flip: negative for v=2..5, positive for v >= 6
    leads = {v: pval(LEAD27, v) for v in range(2, 10)}
    assert leads == {2: -59, 3: -115, 4: -149, 5: -101, 6: 113, 7: 601,
                     8: 1495, 9: 2951}, leads
    # single sign flip in (5,6): monotone increase from v=6 on
    assert positive_forall_ge(LEAD27, 6)
    assert all(pval(LEAD27, v) < 0 for v in range(2, 6))
    checks += 6
    return checks, {"identity": "V(2,7)*D = C(N-7,t-6)*Num27 + 19*D, "
                               "D=(t-1)(t-2)(t-3)(t-4)(t-5)",
                    "grid": "t=6..79 x w=4..19 exact big integers",
                    "lead": "t^6 coefficient v^4-4v^3-8v^2-5v-1: "
                            "-59(v=2) -115(3) -149(4) -101(5) +113(6): "
                            "sign flip in (5,6), positive forever after (v>=6)"}

@gate("G3_lemma_S27_R27")
def g3():
    checks = 0
    # (a) S27: t in {4,5,6}: every negative candidate coefficient is positive
    for t in (4, 5, 6):
        assert 48 - 4 * t > 0 and 58 - 8 * t > 0 and 33 - 5 * t > 0 and 7 - t > 0, t
        checks += 4
    for t in (4, 5, 6):
        for w in range(4, 61):
            assert V27_norm(t, w) >= 19, (t, w)
            checks += 1
    # (b) upward Pascal ratio: C(n,t-5) = C(n,t-6)*(tv-1)/(t-5), n-t+6 = tv-1
    for t in range(15, 90):
        for v in range(2, 31):
            n = t * (v + 1) - 7
            assert n - t + 6 == t * v - 1, (t, v)
            assert C(n, t - 5) * (t - 5) == C(n, t - 6) * (t * v - 1), (t, v)
            assert C(n + v + 1, t - 5) >= C(n, t - 5), (t, v)
            checks += 3
    # (c) D ratio: D(t+1) = D(t)*t/(t-5)
    for t in range(15, 90):
        assert D27(t + 1) * (t - 5) == D27(t) * t, t
        checks += 1
    # (d) assembled per-step: (C/D)(t+1) >= (C/D)(t)*(tv-1)/t > (C/D)(t)
    for t in range(15, 60):
        for v in range(2, 15):
            n = t * (v + 1) - 7
            lhs = C(n + v + 1, t - 5) * D27(t) * t
            rhs = C(n, t - 6) * (t * v - 1) * D27(t + 1)
            assert lhs >= rhs, (t, v)
            assert t * v - 1 >= 2 * t - 1, (t, v)
            assert 2 * t - 1 > t, t
            checks += 3
    # (e) base t=15, v=2: C(38,9) > 19*D(15)
    assert C(38, 9) == 163011640
    assert 19 * D27(15) == 19 * 240240 == 4564560
    assert C(38, 9) > 19 * D27(15)
    checks += 3
    # (f) assembled chain grid: C(n,t-6) > 19*D for t >= 15, v >= 2
    for t in range(15, 90):
        for v in range(2, 31):
            w = v + 2
            N = t * (w - 1)
            assert C(N - 7, t - 6) > 19 * D27(t), (t, v)
            checks += 1
    # (g) sign transfer grid (t >= 15: Num <= -1 => V <= 0; Num >= 0 => V >= 19)
    for w in range(4, 15):
        v = w - 2
        for t in range(15, 100):
            if Num27(t, v) < 0:
                assert V27_norm(t, w) <= 0, (t, w)
            else:
                assert V27_norm(t, w) >= 19, (t, w)
            checks += 1
    return checks, {"small_t": "t=4,5,6: coefficients positive => V >= 19 for ALL v",
                    "chain": "C(t+1) >= C(t)*(tv-1)/(t-5), D(t+1)=D(t)*t/(t-5) => "
                             "(C/D) grows by (tv-1)/t >= (2t-1)/t > 1; "
                             "base C(38,9)=163011640 > 19*240240 (ratio ~35.7)",
                    "transfer": "Num <= -1 (integer) and C(n,t-6) > 19*D => "
                                "V*D <= -C+19D < 0 => V < 1 (t >= 15, v >= 2)"}

@gate("G4_lemma_DOM27")
def g4():
    checks = 0
    # (a) share identities (basis C(n,t-2), n = t(v+1)-7, n-t+j = tv-(8-j))
    for t in range(7, 80):
        for v in range(6, 31):
            n = t * (v + 1) - 7
            assert C(n, t - 3) * (t * v - 4) == C(n, t - 2) * (t - 2), (t, v)
            assert (C(n, t - 4) * (t * v - 4) * (t * v - 3)
                    == C(n, t - 2) * (t - 2) * (t - 3)), (t, v)
            assert (C(n, t - 5) * (t * v - 4) * (t * v - 3) * (t * v - 2)
                    == C(n, t - 2) * (t - 2) * (t - 3) * (t - 4)), (t, v)
            assert (C(n, t - 6) * (t * v - 4) * (t * v - 3) * (t * v - 2) * (t * v - 1)
                    == C(n, t - 2) * (t - 2) * (t - 3) * (t - 4) * (t - 5)), (t, v)
            checks += 4
    # (b) per-factor 1/6 bounds for v >= 6, t >= 7 (cross-multiplied integers)
    for t in range(7, 200):
        for v in range(6, 30):
            assert 6 * (t - 2) <= t * v - 4 and t * v - 4 > 0, (t, v)   # t(v-6)+8 >= 0
            assert 6 * (t - 3) <= t * v - 3, (t, v)                     # t(v-6)+15
            assert 6 * (t - 4) <= t * v - 2, (t, v)                     # t(v-6)+22
            assert 6 * (t - 5) <= t * v - 1, (t, v)                     # t(v-6)+29
            checks += 4
    # (c) coefficient caps and the fraction 1183/1296 < 1
    for t in range(7, 200):
        assert max(0, 4 * t - 48) <= 4 * t
        assert max(0, 8 * t - 58) <= 8 * t
        assert max(0, 5 * t - 33) <= 5 * t
        assert max(0, t - 7) <= t
        checks += 4
    assert 4 * 216 + 8 * 36 + 5 * 6 + 1 == 864 + 288 + 30 + 1 == 1183
    assert 1183 < 1296
    # (d) assembled: neg*1296 <= 1183*t*C(n,t-2) grid (v >= 6, t >= 7)
    for v in range(6, 30):
        for t in range(7, 200):
            n = t * (v + 1) - 7
            neg = (max(0, 4 * t - 48) * C(n, t - 3) + max(0, 8 * t - 58) * C(n, t - 4)
                   + max(0, 5 * t - 33) * C(n, t - 5) + max(0, t - 7) * C(n, t - 6))
            assert neg * 1296 <= 1183 * t * C(n, t - 2), (t, v)
            checks += 1
    # (e) final inequality constants: (t+21) - 1183t/1296 = (113t+27216)/1296 >= 21
    for t in range(7, 200):
        assert 113 * t + 27216 >= 27216, t
        assert (1296 * (t + 21) - 1183 * t) * 1296 >= 21 * 1296 * 1296, t
        checks += 2
    # (f) assembled V >= 1 grid (the never-exit statement, corroborated)
    for v in range(6, 31):
        for t in range(7, 201):
            assert V27_norm(t, v + 2) >= 1, (t, v)
            checks += 1
    # (g) wide spots
    for v in range(31, 61):
        for t in (4, 5, 6, 7, 10, 15, 30, 60, 100, 199):
            assert V27_norm(t, v + 2) >= 1, (t, v)
            checks += 1
    return checks, {"domination": "negatives <= (4/6+8/36+5/216+1/1296)*t*C(n,t-2) "
                                  "= 1183/1296*t*C(n,t-2) < t*C(n,t-2) <= (t+21)C(n,t-2)",
                    "residual": "V >= 19 + 9C(n,t-1) + (113t+27216)/1296*C(n,t-2) "
                                ">= 19+9+21 = 49 > 1 for v >= 6, t >= 7",
                    "grid": "V>=1: v=6..30 x t=7..200 full; v=31..60 spots; "
                            "share identities t=7..79 x v=6..30"}

@gate("G5_lemma_F27")
def g5():
    checks = 0
    for v, e in EXITS27.items():
        w = v + 2
        # (a) V >= 1 on [4,e] (direct exact scan)
        assert all(V27_norm(t, w) >= 1 for t in range(4, e + 1)), v
        checks += e - 3
        # (b) boundary signs
        assert V27_norm(e, w) >= 1, v
        assert V27_norm(e + 1, w) <= 0, v
        checks += 2
        # (c) chain applies on the whole tail (e+1 >= 24 > 15)
        assert e + 1 > 15, v
        checks += 1
        # (d) per-v sextic tail: Num < 0 for all t >= e+1 (scale bound)
        cs = Num27_tpoly_cs(v)
        assert cs[-1] < 0, v
        for t in (e + 1, e + 10, e + 50, 2 * e):
            assert pval(cs, t) == Num27(t, v), (v, t)
        assert negative_forall_ge(cs, e + 1), v
        checks += 5
        # (e) direct corroboration of the tail (finite window)
        assert all(Num27(t, v) < 0 for t in range(e + 1, e + 300)), v
        checks += 300
        # (f) V < 1 on a finite tail window (R27 transfer, corroborated)
        assert all(V27_norm(t, w) <= 0 for t in range(e + 1, min(e + 40, 600))), v
        checks += min(e + 40, 600) - e - 1
    return checks, {"exits": "e(2)=23, e(3)=52, e(4)=130, e(5)=498 (V-level, "
                             "direct scans [4,e]; tails: per-v sextic "
                             "negative_forall_ge + R27 transfer, e+1 >= 24 > 15)",
                    "lead_flip": "sextic lead -59/-115/-149/-101 for v=2..5: "
                                 "exit diverges as lead -> 0^- near v=6"}

@gate("G6_assembly")
def g6():
    checks = 0
    # (a) V-level exit bisection v=2..5
    for v, e in EXITS27.items():
        assert exit_bisect_V27(v) == e, (v, exit_bisect_V27(v))
        checks += 1
    # (b) never-exit: v=6..15 full grid t=4..200 (S27 + DOM27 assembled)
    for v in range(6, 16):
        for t in range(4, 201):
            assert V27_norm(t, v + 2) >= 1, (t, v)
            checks += 1
    # (c) engine end-to-end (V_cf level), boundary points v=2..5
    for v, e in EXITS27.items():
        w = v + 2
        for t in (4, 5, 6, e - 1, e, e + 1, e + 2):
            below = V_cf((2, 7), t, w) >= 1
            assert below == (t <= e), (t, w, e, below)
            checks += 1
    # (d) engine: never-exit rows v=6..8 on t=4..40
    for v in range(6, 9):
        w = v + 2
        for t in range(4, 41):
            assert V_cf((2, 7), t, w) >= 1, (t, w)
            checks += 1
    # (e) B-level (raw engine): below <=> B < Phi(5)
    for v in list(range(2, 8)):
        w = v + 2
        e = EXITS27.get(v, 40)
        for t in list(range(4, min(e, 30) + 1)) + [e + 1] if v <= 5 else list(range(4, 30)) + [40]:
            b = B_of(profile_of((2, 7), t, w), t)
            below = b < phi5(t, w)
            expect = (t <= e) if v <= 5 else True
            assert below == expect, (t, w, below, expect)
            checks += 1
    return checks, {"exit_grid": "v=2..5 V-bisection == {23,52,130,498}; "
                                 "v=6..15 t=4..200 all below (never-exit)",
                    "engine_grid": "boundary points v=2..5; never-exit v=6..8 t=4..40",
                    "B_level": "raw_S//d < Phi(5) end-to-end v=2..7",
                    "theorem": "below(2,7)(t,w) <=> 4<=t<=e(w-2); "
                               "e={23,52,130,498} for v=2..5, e=+inf for v>=6"}

def main():
    for g in (g1, g2, g3, g4, g5, g6):
        g()
    total = sum(gg["checks"] for gg in report["gates"].values())
    report["status"] = "ALL GATES PASS"
    report["total_checks"] = total
    report["seconds"] = round(time.time() - START, 1)
    out = sys.argv[sys.argv.index("--output") + 1] if "--output" in sys.argv else "output/exit27_verification.json"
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
