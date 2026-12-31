#!/usr/bin/env python3
"""verify_neverbelow_d2.py — CAPS cross-divisor m=4 row, d=2 side:
the 8 non-entering candidate shapes are NEVER below-Phi(5) (for t >= 4).

THEOREM NEVERENTER-D2 (universal, hand proof + machine corroboration).
For t >= 4, w >= 4, each of the 8 shapes
    (2,2), (2,3), (2,4), (3,3), L(2)=(2,1), L(3)=(3,1), L(4)=(4,1), L(5)=(5,1)
satisfies V < 1 (indeed V <= -5), i.e. never enters the below-Phi(5) tier.

Proof architecture (exact integers):
  Normalized forms (base N-5, machine-derived, engine cross-checked):
      V = c0  +  sum_k (c1_k * t + c0_k) * C(N-5, t-k)
  with per-shape constant c0 in {13..16} and coefficient table below.
  Every coefficient (c1*t + c0) is <= 0 for t >= 4, except terms where
  the binomial is constant in u (k = t gives C(n,0) = 1) or vanishes (k > t).
  Since each binomial C(u+t-5, t-k) is non-decreasing in u = t(w-2):
      V(t, w) is non-increasing in w for fixed t >= 4
  so the worst case is w = 4 (u = 8). Then:
      t in [4, 8]: exact evaluation at w=4 gives V < 0 (5 t-values x 8 shapes).
      t >= 9:      all coefficients < 0 and every binomial C(N-5,t-k) >= 1
                   (t-k <= N-5 holds since u >= 8), so
                       V <= c0 + sum_k (c1_k*t + c0_k) =: bound(t)
                   bound(t) is linear in t with negative slope and
                   bound(9) < 0 for all 8 shapes  =>  V < 0 for all t >= 9.

Coefficient tables (k: (c0_k, c1_k), coefficient = c1_k*t + c0_k):
  (2,2): c=14  {1:(-6,0), 2:(-2,-4), 3:(8,-6), 4:(4,-2)}
  (2,3): c=15  {1:(-3,0), 2:(3,-3), 3:(9,-4), 4:(3,-1)}
  (2,4): c=16  {2:(6,-2), 3:(10,-3), 4:(4,-1)}
  (3,3): c=16  {2:(6,-2), 3:(6,-2)}
  (2,1): c=13  {1:(-9,0), 2:(-9,-5), 3:(5,-9), 4:(7,-5), 5:(2,-1)}
  (3,1): c=14  {1:(-6,0), 2:(-2,-4), 3:(11,-7), 4:(10,-4), 5:(3,-1)}
  (4,1): c=15  {1:(-3,0), 2:(3,-3), 3:(16,-6), 4:(14,-4), 5:(4,-1)}
  (5,1): c=16  {2:(6,-2), 3:(22,-6), 4:(18,-4), 5:(5,-1)}

Gates (fail-closed):
  G1  engine regression for all 8 shapes (S_cf == raw_S, B = S//2,
      below <=> V >= 1).
  G2  normalized-form identity vs engine on a wide grid (all 8 shapes).
  G3  coefficient sign facts: every coefficient <= 0 for t >= 4
      (with the k=t constant-binomial exception flagged explicitly).
  G4  monotonicity in u on grid: V(t, w+1) <= V(t, w) for w >= 4.
  G5  small-t: exact evaluation at w=4, t in [4,8], all shapes V < 0.
  G6  large-t: bound(9) < 0, slope < 0 (universal), plus grid corroboration.
  G7  engine end-to-end: below is False everywhere on the scan grid.

Standard library only. Exact integer arithmetic throughout.
Conventions (K8069/K8086/K8287): t >= 4, w >= 4, N = t(w-1), row profiles,
deficit labels, Phi(d) = 2C(N-d+1,t)+(t-1)C(N-d+1,t-1)-2(w-d)+(t-1), B = raw_S//d.
Note: t=3 is outside this lane's domain; (3,3) IS below at t=3 (K8287).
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

# ------------------------------------------------------ the 8 shapes -------
SHAPES = [(2, 2), (2, 3), (2, 4), (3, 3), (2, 1), (3, 1), (4, 1), (5, 1)]
SHAPE_NAMES = {(2, 2): "(2,2)", (2, 3): "(2,3)", (2, 4): "(2,4)", (3, 3): "(3,3)",
               (2, 1): "L(2)", (3, 1): "L(3)", (4, 1): "L(4)", (5, 1): "L(5)"}

# normalized coefficient tables: {k: (c0_k, c1_k)} plus constant
TABLES = {
    (2, 2): (14, {1: (-6, 0), 2: (-2, -4), 3: (8, -6), 4: (4, -2)}),
    (2, 3): (15, {1: (-3, 0), 2: (3, -3), 3: (9, -4), 4: (3, -1)}),
    (2, 4): (16, {2: (6, -2), 3: (10, -3), 4: (4, -1)}),
    (3, 3): (16, {2: (6, -2), 3: (6, -2)}),
    (2, 1): (13, {1: (-9, 0), 2: (-9, -5), 3: (5, -9), 4: (7, -5), 5: (2, -1)}),
    (3, 1): (14, {1: (-6, 0), 2: (-2, -4), 3: (11, -7), 4: (10, -4), 5: (3, -1)}),
    (4, 1): (15, {1: (-3, 0), 2: (3, -3), 3: (16, -6), 4: (14, -4), 5: (4, -1)}),
    (5, 1): (16, {2: (6, -2), 3: (22, -6), 4: (18, -4), 5: (5, -1)}),
}

def V_norm(sh, t, w):
    const, tab = TABLES[sh]
    N = t * (w - 1)
    total = const
    for k, (c0, c1) in tab.items():
        total += (c1 * t + c0) * C(N - 5, t - k)
    return total

def coeff(sh, k, t):
    c0, c1 = TABLES[sh][1][k]
    return c1 * t + c0

def bound(sh, t):
    """Linear upper bound valid when all t-k >= 0 binomials are >= 1 and all
    coefficients are < 0 (t >= 9 for every shape)."""
    const, tab = TABLES[sh]
    return const + sum(c1 * t + c0 for (c0, c1) in tab.values())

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
    for sh in SHAPES:
        for t in range(4, 16):
            for w in range(4, 12):
                rows = profile_of(sh, t, w)
                S = raw_S(rows, t)
                assert S == S_cf(sh, t, w), (sh, t, w)
                assert B_of(rows, t) == S // 2
                v = V_cf(sh, t, w)
                assert v == 2 * phi5(t, w) - S
                below_engine = B_of(rows, t) < phi5(t, w)
                assert below_engine == (v >= 1), (sh, t, w)
                checks += 5
    return checks, {"note": "S_cf==raw_S, B=S//2, below<=>V>=1 for all 8 shapes"}

@gate("G2_normalized_identity")
def g2():
    checks = 0
    for sh in SHAPES:
        for t in range(4, 40):
            for w in range(4, 16):
                assert V_norm(sh, t, w) == V_cf(sh, t, w), (sh, t, w)
                checks += 1
    return checks, {"grid": "t=4..39 x w=4..15 per shape",
                    "note": "hardcoded normalized tables == engine for all 8 shapes"}

@gate("G3_coefficient_signs")
def g3():
    checks = 0
    exceptions = []
    for sh in SHAPES:
        const, tab = TABLES[sh]
        for k, (c0, c1) in tab.items():
            assert c1 <= 0, (sh, k)  # no positive t-coefficient anywhere
            if c1 == 0:
                assert c0 < 0, (sh, k)
            checks += 2
        for t in range(4, 200):
            for k in tab:
                cf = coeff(sh, k, t)
                if t - k < 0:
                    assert C(100, t - k) == 0  # binomial vanishes: term is 0
                    checks += 1
                elif t - k == 0:
                    if cf > 0:
                        # constant-binomial exception: term = cf * 1, flat in u
                        exceptions.append((SHAPE_NAMES[sh], t, k, cf))
                    checks += 1
                else:
                    assert cf <= 0, (sh, t, k, cf)
                    checks += 1
    return checks, {"exceptions_constant_binomial": exceptions,
                    "note": "all coefficients <= 0 for t>=4 (non-vanishing terms); "
                            "positive ones only where C(n,0)=1 (flat in u)"}

@gate("G4_monotonicity_in_u")
def g4():
    checks = 0
    # binomials non-decreasing in u; negative coefficients => V non-increasing in w
    for sh in SHAPES:
        for t in range(4, 40):
            for w in range(4, 18):
                assert V_cf(sh, t, w + 1) <= V_cf(sh, t, w), (sh, t, w)
                checks += 1
    # binomial monotonicity itself
    for t in range(4, 20):
        for u in range(8, 40):
            for k in range(0, 6):
                assert C(u + 1 + t - 5, t - k) >= C(u + t - 5, t - k) or t - k < 0
                checks += 1
    return checks, {"claim": "V(t,w+1) <= V(t,w) for all 8 shapes (grid corroborated)",
                    "worst_case": "w=4 (u=8)"}

@gate("G5_small_t_w4")
def g5():
    checks = 0
    vals = {}
    for sh in SHAPES:
        for t in range(4, 9):
            v = V_cf(sh, t, 4)
            assert v < 0, (sh, t, v)
            vals[(SHAPE_NAMES[sh], t)] = v
            checks += 1
    return checks, {"values_w4_t4to8": {f"{n}@t{t}": v for (n, t), v in vals.items()},
                    "note": "exact evaluation at the worst case w=4; all negative"}

@gate("G6_large_t_bound")
def g6():
    checks = 0
    info = {}
    for sh in SHAPES:
        const, tab = TABLES[sh]
        # bound is linear: slope and value at t=9
        slope = sum(c1 for (c0, c1) in tab.values())
        assert slope < 0, (sh, slope)
        b9 = bound(sh, 9)
        assert b9 < 0, (sh, b9)
        # decreasing linear => bound(t) < 0 for all t >= 9
        for t in range(9, 300):
            assert bound(sh, t) < 0, (sh, t)
            checks += 1
        # every non-vanishing binomial >= 1 in this range (t-k >= 4 >= 0, t-k <= N-5)
        for t in range(9, 40):
            w = 4
            N = t * (w - 1)
            for k in tab:
                assert t - k >= 0 and t - k <= N - 5
                assert C(N - 5, t - k) >= 1
                # V <= bound: negative coefficients times binomial >= 1
                cf = coeff(sh, k, t)
                assert cf < 0, (sh, t, k)
                assert cf * C(N - 5, t - k) <= cf
                checks += 4
        # assembled: V(t,4) <= bound(t) < 0 on grid
        for t in range(9, 120):
            assert V_cf(sh, t, 4) <= bound(sh, t) < 0, (sh, t)
            checks += 1
        info[SHAPE_NAMES[sh]] = {"slope": slope, "bound9": b9}
    return checks, info

@gate("G7_engine_end_to_end")
def g7():
    checks = 0
    for sh in SHAPES:
        for v in range(2, 26):
            w = v + 2
            for t in list(range(4, 60)) + [100, 200]:
                rows = profile_of(sh, t, w)
                assert B_of(rows, t) >= phi5(t, w), (sh, t, w)
                assert V_cf(sh, t, w) < 1, (sh, t, w)
                checks += 2
    return checks, {"grid": "v=2..25 x t=4..59 + {100,200} per shape",
                    "note": "never below anywhere on the scan grid"}

def main():
    for g in (g1, g2, g3, g4, g5, g6, g7):
        g()
    total = sum(gg["checks"] for gg in report["gates"].values())
    report["status"] = "ALL GATES PASS"
    report["total_checks"] = total
    report["seconds"] = round(time.time() - START, 1)
    out = sys.argv[sys.argv.index("--output") + 1] if "--output" in sys.argv else "output/neverbelow_d2_verification.json"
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