#!/usr/bin/env python3
"""verify_degen_growth.py — fail-closed verifier for the DEGEN-GROWTH theorem.

THEOREM (DEGEN-GROWTH, universal).  Let
    D*(t, v) = t * prod_{i=0}^{a-2} (t*v - i)
be the Pascal-form denominator factor of the caps m=4-row ladder at year a
(below-Phi(5) tier, domain t >= 4, v >= 2).  Then:

(D1) Vanishing criterion:  D*(t, v) = 0  <=>  t*v <= a-2.
     Proof: the product contains the factor (t*v - i) with i = t*v iff
     0 <= t*v <= a-2 (i ranges over [0, a-2]); all other factors are
     nonzero at that point... more precisely D* = 0 iff SOME factor is
     zero iff t*v in [0, a-2].  Conversely t*v > a-2 makes every factor
     t*v - i >= t*v - (a-2) >= 1 > 0 and t >= 4 > 0.

(D2) Region growth:  D_a := {(t, v) : t >= 4, v >= 2, t*v <= a-2}
     satisfies  D_a = D_{a-1} u N_a  (disjoint union) with the new-point
     set  N_a = {(t, v) : t*v = a-2, t >= 4, v >= 2}.

(D3) Count formula:  |N_a| = #{d : d | (a-2), 4 <= d <= (a-2)/2}
     (each new point has t = d a divisor of a-2 with v = (a-2)/d >= 2).
     Corollaries: a-2 prime (or <= 7) => no new points;
     a-2 = 2p, p prime >= 5 => exactly one new point (p, 2).

This closes the K8329 scope-list item "degenerate-region growth
a-2 factorization law" and predicts the growth for every future year
(a=31: 0, a=32: 4, a=33: 0, a=34: 3, ...).

All arithmetic is exact integer arithmetic (standard library only).
Fail-closed: any gate failure => exit code 1, no report written.
"""
import json
import os
import sys
from datetime import datetime, timezone
from math import prod

CHECKS = {}
FAILURES = []


def gate(name):
    def deco(fn):
        def wrapped():
            n, fails = fn()
            CHECKS[name] = {"checks": n, "failures": fails}
            if fails:
                FAILURES.append(name)
            return n, fails
        wrapped.__name__ = fn.__name__
        return wrapped
    return deco


def Dstar(a, t, v):
    return t * prod(t * v - i for i in range(0, a - 1))


def region(a):
    return {(t, v) for t in range(4, a) for v in range(2, a) if t * v <= a - 2}


def newpts(a):
    return {(t, v) for t in range(4, a) for v in range(2, a) if t * v == a - 2}


def count_formula(a):
    m = a - 2
    return sum(1 for d in range(4, m // 2 + 1) if m % d == 0)


@gate("G1_vanishing_criterion")
def g1():
    """D*(t,v) = 0  <=>  tv <= a-2, on the constructor product."""
    n = 0; fails = 0
    for a in range(6, 61):
        for t in range(4, 41):
            for v in range(2, 31):
                if (Dstar(a, t, v) == 0) != (t * v <= a - 2):
                    fails += 1
                    if fails <= 5:
                        print(f"  G1 FAIL a={a} t={t} v={v}")
                n += 1
    return n, fails


@gate("G2_region_growth")
def g2():
    """D_a = D_{a-1} (disjoint union) N_a for a = 6..300."""
    n = 0; fails = 0
    for a in range(6, 301):
        D, Dprev, N = region(a), region(a - 1), newpts(a)
        if D != Dprev | N or (Dprev & N):
            fails += 1
            if fails <= 5:
                print(f"  G2 FAIL a={a}")
        n += 1
    return n, fails


@gate("G3_count_formula")
def g3():
    """|N_a| = #{d | (a-2) : 4 <= d <= (a-2)/2} for a = 6..500."""
    n = 0; fails = 0
    for a in range(6, 501):
        if len(newpts(a)) != count_formula(a):
            fails += 1
            if fails <= 5:
                print(f"  G3 FAIL a={a}: {len(newpts(a))} vs {count_formula(a)}")
        n += 1
    return n, fails


@gate("G4_published_observations")
def g4():
    """Retrodiction of published degenerate-region observations:
    a=28 new {(13,2)} (K8326), a=29 new {(9,3)} (K8327),
    a=30 new {(14,2),(7,4),(4,7)} and |D_30| = 25 (K8328)."""
    n = 0; fails = 0
    obs = [(28, {(13, 2)}), (29, {(9, 3)}),
           (30, {(14, 2), (7, 4), (4, 7)})]
    for a, expect in obs:
        if newpts(a) != expect:
            fails += 1
            print(f"  G4 OBS FAIL a={a}: {sorted(newpts(a))} vs {sorted(expect)}")
        n += 1
    if len(region(30)) != 25:
        fails += 1
        print(f"  G4 |D_30| = {len(region(30))} != 25")
    n += 1
    return n, fails


@gate("G5_forward_predictions")
def g5():
    """Forward predictions recorded before the fact:
    a=31 (29 prime): 0;  a=32 (30=2*3*5): 4;  a=33 (31 prime): 0;
    a=34 (32=2^5): 3;  a=35 (33=3*11): 1;  a=36 (34=2*17): 1;
    a=37 (35=5*7): 2;  a=38 (36=2^2*3^2): 5;  a=39 (37 prime): 0;
    a=40 (38=2*19): 1."""
    n = 0; fails = 0
    preds = {31: 0, 32: 4, 33: 0, 34: 3, 35: 1, 36: 1, 37: 2,
             38: 5, 39: 0, 40: 1}
    for a, expect in sorted(preds.items()):
        got = len(newpts(a))
        if got != expect:
            fails += 1
            print(f"  G5 PRED FAIL a={a}: {got} != {expect}")
        n += 1
    return n, fails


def main():
    t0 = datetime.now(timezone.utc)
    print("verify_degen_growth.py — DEGEN-GROWTH theorem fail-closed verifier")
    print("claim: D*(t,v)=0 <=> tv<=a-2;  D_a = D_{a-1} + N_a,")
    print("       N_a = {(t,v): tv=a-2, t>=4, v>=2}, |N_a| = #{d|a-2: 4<=d<=(a-2)/2}")
    print()
    for fn in [g1, g2, g3, g4, g5]:
        n, fails = fn()
        status = "PASS" if fails == 0 else f"FAIL ({fails})"
        print(f"[{fn.__name__}] {n} checks -> {status}")
    print()
    total = sum(c["checks"] for c in CHECKS.values())
    tfails = sum(c["failures"] for c in CHECKS.values())
    if FAILURES:
        print(f"RESULT: FAIL — gates {FAILURES}, {tfails} failing checks of {total}")
        sys.exit(1)
    t1 = datetime.now(timezone.utc)
    report = {
        "verifier": "verify_degen_growth.py",
        "theorem": ("DEGEN-GROWTH (universal): D*(t,v)=0 <=> tv<=a-2; "
                    "D_a = D_{a-1} + N_a with N_a = {(t,v): tv=a-2, t>=4, v>=2}; "
                    "|N_a| = #{d | a-2 : 4 <= d <= (a-2)/2}"),
        "grade": "theorem (universal, machine-corroborated proof)",
        "generated_utc": t1.isoformat(),
        "duration_seconds": round((t1 - t0).total_seconds(), 3),
        "total_checks": total,
        "gates": CHECKS,
        "result": "ALL GATES PASS",
    }
    outdir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
    os.makedirs(outdir, exist_ok=True)
    outpath = os.path.join(outdir, "degen_growth_verification.json")
    with open(outpath, "w") as f:
        json.dump(report, f, indent=2)
    print(f"RESULT: ALL GATES PASS — {total} checks in {report['duration_seconds']}s")
    print(f"report: {outpath}")
    sys.exit(0)


if __name__ == "__main__":
    main()
