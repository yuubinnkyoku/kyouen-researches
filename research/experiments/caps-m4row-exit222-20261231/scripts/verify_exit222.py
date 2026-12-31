#!/usr/bin/env python3
"""verify_exit222.py — CAPS cross-divisor m=4 row, d=3 third shape (2,2,2):
it never exits (below-Phi(5) for the entire domain), completing the d=3-side
exit map: (1,1,4) exits at e(v) (K8289), (1,2,3) at f(v) (K8290),
(2,2,2) never (this kit).

PROPOSITION EXIT222-never (universal, hand proof + machine corroboration).
For t >= 4, w >= 4 (v = w-2 >= 2, N = t(w-1), u = t*v):
    V(2,2,2) = 3C(N-5,t-2) + 3C(N-5,t-1) + 15     (K8287 normalized table)
    >= 3 + 3 + 15 = 21 >= 1   =>   below-Phi(5) always.
Proof: u >= 8 gives t-1 <= N-5 and t-2 <= N-5, so both binomials are
well-defined and >= 1; hence V >= 3+3+15 = 21 >= 1. No comparison between
the two binomials is needed. (Note: in this domain C(N-5,t-1) can exceed
C(N-5,t-2); the ratio is (u-3)/(t-1) >= 2 at small v.)
No exit exists; contrast with (1,1,4) (exit ~ v^2) and (1,2,3) (exit ~ 3v^2).

Gates (fail-closed):
  G1  engine regression for (2,2,2) (+ normalized V form identity).
  G2  the universal inequality chain, each link exact + grid corroboration.
  G3  engine end-to-end: below on the full grid; V >= 21 pointwise.
  G4  d=3 exit-map assembly: below-status of (1,1,4)/(1,2,3)/(2,2,2) vs the
      three closed forms (e114 from K8289, f from K8290, always).

Standard library only. Exact integer arithmetic throughout.
Conventions (K8069/K8086/K8287): t >= 4, w >= 4, N = t(w-1), row profiles,
deficit labels, Phi(d) = 2C(N-d+1,t)+(t-1)C(N-d+1,t-1)-2(w-d)+(t-1), B = raw_S//d.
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

def V_222_norm(t, w):
    N = t * (w - 1)
    return 3 * C(N - 5, t - 2) + 3 * C(N - 5, t - 1) + 15

# K8289 / K8290 closed forms, for the exit-map assembly gate.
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

def delta123(v):
    if v == 2:
        return 2
    if v in (3, 4, 5):
        return 1
    return 0

def f123_closed(v):
    return 3 * v * v + 3 * v + 5 - delta123(v)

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
    for t in range(4, 20):
        for w in range(4, 14):
            rows = profile_of((2, 2, 2), t, w)
            S = raw_S(rows, t)
            assert S == S_cf((2, 2, 2), t, w), (t, w)
            assert B_of(rows, t) == S // 3
            v = V_cf((2, 2, 2), t, w)
            assert v == 3 * phi5(t, w) - S
            assert v == V_222_norm(t, w), (t, w)
            below_engine = B_of(rows, t) < phi5(t, w)
            assert below_engine == (v >= 1), (t, w)
            checks += 5
    # deficit label sanity: profile rows are t-2 each
    for t in range(4, 10):
        for w in range(4, 8):
            assert profile_of((2, 2, 2), t, w) == (t - 2,) * 3 + (t,) * (w - 3)
            checks += 1
    return checks, {"note": "S_cf==raw_S for (2,2,2); below<=>V>=1; normalized V form"}

@gate("G2_inequality_chain")
def g2():
    checks = 0
    # (a) u >= 8  =>  t-1 <= N-5 and t-2 <= N-5 (binomials well-defined)
    for t in range(4, 60):
        for v in range(2, 40):
            u = t * v
            w = v + 2
            N = t * (w - 1)
            assert u >= 8
            assert t - 1 <= N - 5 and t - 2 <= N - 5
            # (b) both binomials >= 1 (well-definedness above); the proposition
            #     needs no comparison between them
            # (c) both binomials >= 1
            assert C(N - 5, t - 1) >= 1 and C(N - 5, t - 2) >= 1
            # (d) assembled: V >= 21
            assert V_222_norm(t, w) >= 21
            checks += 5
    # (e) universal chain restated: min over the grid
    m = min(V_222_norm(t, v + 2) for t in range(4, 60) for v in range(2, 40))
    assert m >= 21
    checks += 1
    return checks, {"chain": ["u=t(w-2)>=8", "t-1<=N-5 and t-2<=N-5",
                              "=> C(N-5,t-2)>=1 and C(N-5,t-1)>=1",
                              "=> V=3C(N-5,t-2)+3C(N-5,t-1)+15>=21>=1"],
                    "min_V_grid": m}

@gate("G3_engine_end_to_end")
def g3():
    checks = 0
    for v in range(2, 40):
        w = v + 2
        for t in range(4, 120):
            rows = profile_of((2, 2, 2), t, w)
            assert B_of(rows, t) < phi5(t, w), (t, w)
            assert V_cf((2, 2, 2), t, w) >= 1
            checks += 2
    return checks, {"grid": "v=2..39 x t=4..119, all below", "note": "no exit exists"}

@gate("G4_d3_exit_map_assembly")
def g4():
    checks = 0
    # below-status of the three d=3 main shapes vs the three closed forms
    for v in range(2, 40):
        w = v + 2
        e114 = e114_closed(v)
        f123 = f123_closed(v)
        assert f123 > e114, v
        for t in range(4, min(f123 + 2, 400) + 1):
            b114 = V_cf((1, 1, 4), t, w) >= 1
            b123 = V_cf((1, 2, 3), t, w) >= 1
            b222 = V_cf((2, 2, 2), t, w) >= 1
            assert b114 == (t <= e114), (t, w)
            assert b123 == (t <= f123), (t, w)
            assert b222 is True, (t, w)
            checks += 3
    return checks, {"exit_map": "(1,1,4): t<=e114(v) [K8289]; (1,2,3): t<=f(v) [K8290];"
                               " (2,2,2): always [this kit]",
                    "note": "d=3 side below-status map complete for the 3 main shapes"}

def main():
    for g in (g1, g2, g3, g4):
        g()
    total = sum(gg["checks"] for gg in report["gates"].values())
    report["status"] = "ALL GATES PASS"
    report["total_checks"] = total
    report["seconds"] = round(time.time() - START, 1)
    out = sys.argv[sys.argv.index("--output") + 1] if "--output" in sys.argv else "output/exit222_verification.json"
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