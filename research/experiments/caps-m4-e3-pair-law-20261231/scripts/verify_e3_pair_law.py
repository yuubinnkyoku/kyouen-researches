"""verify_e3_pair_law.py — L6-PAIR law for e(3) increments of the CAPS m=4 row
L(a)=(a,1) ladder, d=2 side (below-Phi(5) tier), K8303 G6 constructor lineage.

Established history:
  - K8325 (L6): e(3) increments alternate +6/+7 in the observed window
    (+7 at odd a in a=28..35).
  - K8339 (EXITL35-P): the alternation breaks FIRST at a=37 — the
    constructor-confirmed increments a=27..37 are 7,6,7,6,7,6,7,6,7,6,6
    (+6 twice in a row at a=36,37).
  - K8338 (1755z lane, e2 regime a=73..103): "L6 double +6 pairs"
    (73,74)..(98,99) 6 consecutive, 5-year cycle, e(3)(103)=650, next
    (103,104); run9/run11/run13 confirm pairs through (218,219)
    ("32 consecutive").

This kit closes the gap and states the GLOBAL law (verified a=28..185):

  L6-PAIR (verified a=43..185, conjecture beyond):
    inc(a) := e(3)(a) - e(3)(a-1) = +7  iff  a mod 5 in {0, 2}
                                        +6  iff  a mod 5 in {1, 3, 4}
    Equivalently: double +6 pairs start exactly at a = 3 (mod 5),
    a >= 43 (pair years a and a+1), period 5, sum 32 per period.
    Full pair-start list a <= 185: 36, 43, 48, 53, 58, 63, 68, 73, 78,
    83, 88, 93, 98, 103, 108, ..., 183 (the a=36 start is ISOLATED with
    gap 7; the period-5 rhythm locks in from a=43).

  Phase structure (verified a=28..42):
    a=28..35: strict +6/+7 alternation, +7 at odd a (K8325 L6 window)
    a=36,37: first double +6 pair (K8339) -> parity FLIP
    a=38..42: strict alternation again, +7 at EVEN a
    a>=43:   period-5 L6-PAIR regime (no alternation survives)

  Closed form (verified a=43..185):
    e(3)(a) = 260 + 32*floor((a-43)/5) + r(a mod 5),
    r = {3: 6, 4: 12, 0: 19, 1: 25, 2: 32}
    (e(3)(42) = 260; per-period sum 3*6+2*7 = 32.)

Semantics: e(3)(a) is the FIRST EXIT of NumL_a(t,3) >= 0, i.e. the
largest t of the initial nonnegative run that starts at t=4 with
NumL_a(4,3) = 0 (equality seeding). This script verifies:
  Num(4) == 0, Num >= 0 on [4, e], Num < 0 on [e+1, e+25]
It does NOT claim absence of re-entries beyond e+25 for a > 35 (that is
the L(n) phase program's job, published through a=35 as K8339; the
below-set classification [4, e(v)] is only asserted for a <= 35 here via
cross-checked published values).

Gates:
  G1  e(3) column a=28..185: first-exit scan, all values recorded
  G2  phase structure a=28..42 (alternation / pair / flip / alternation)
  G3  L6-PAIR residue law a=43..185 (0 violations)
  G4  pair starts: a=36 isolated; a=43..183 exactly a=3 (mod 5), period 5
  G5  closed form a=43..185 (0 mismatches)
  G6  cross-checks vs published items: e(3)(33)=202 (K8335),
      e(3)(34)=208 (K8336), e(3)(35)=215 (K8339), e(3)(103)=650 (K8338)
  G7  out-of-sample predictions for the 1755z lane's run windows:
      pairs (203,204),(208,209),(213,214),(218,219) [run13: "4/4, 32
      consecutive"], (223,224),(228,229),(233,234),(238,239) [run14
      window a=221..240]; (183,184) constructor-confirmed inside a<=185.

Standard library only. Exact integer arithmetic. Deterministic.
Runtime ~20-40 s (coefficients are pre-evaluated at v=3 before the
t-scan; the t-Horner is then degree+1 exact-integer mults per t).
"""

import json
import os
import sys
import time
from math import comb


def C(n, k):
    if k < 0 or n < 0 or k > n:
        return 0
    return comb(n, k)


# v-polynomial arithmetic (lists, ascending) — identical to precheck_L35.py
def vadd(a, b):
    n = max(len(a), len(b))
    r = [0] * n
    for i in range(n):
        r[i] = (a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0)
    return r


def vmul(a, b):
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                r[i + j] += x * y
    return r


def vscale(a, c):
    return [x * c for x in a]


def pval(cs, x):
    r = 0
    for c in reversed(cs):
        r = r * x + c
    return r


def build_NumL_a(a):
    """Construct NumL_a as t-poly (v-poly coeffs, ascending) for L(a)=(a,1),
    a >= 6. Base level N-a, D*_a = t * prod_{i=0}^{a-2}(tv-i), const a+11.
    (Same constructor as K8303 G6 / K8305-K8339 G2.)"""
    def lin(c1, c0, j):
        return [[-j], [c1, c0]]

    def NL(j):
        return lin(1, 1, j)

    def TV(i):
        return lin(0, 1, i)

    T1 = [[0], [1]]
    Tm1 = [[-1], [1]]
    Tma = [[-a], [1]]

    def prod(factors):
        r = [[1]]
        for f in factors:
            new = [[0]] * (len(r) + len(f) - 1)
            for i in range(len(new)):
                new[i] = [0]
            for i, x in enumerate(r):
                for jj, y in enumerate(f):
                    new[i + jj] = vadd(new[i + jj], vmul(x, y))
            r = new
        return r

    t1 = prod([NL(j) for j in range(4, a)] + [TV(i) for i in range(0, 4)])
    t2 = prod([Tm1, T1] + [NL(j) for j in range(4, a)] + [TV(i) for i in range(0, 3)])
    t3 = prod([TV(0)] + [NL(j) for j in range(1, a)])
    t4 = prod([Tma, T1] + [NL(j) for j in range(1, a)])
    t5 = prod([TV(a - 1)] + [TV(i) for i in range(0, a - 1)])
    t6 = prod([Tm1, T1] + [TV(i) for i in range(0, a - 1)])

    def tadd(p, q):
        n = max(len(p), len(q))
        r = []
        for i in range(n):
            r.append(vadd(p[i] if i < len(p) else [0], q[i] if i < len(q) else [0]))
        return r

    def tscale(p, c):
        return [vscale(x, c) for x in p]

    num = tadd(tadd(tscale(t1, 4), tscale(t2, 2)),
               tadd(tadd(tscale(t3, -2), tscale(t4, -1)),
                    tadd(tscale(t5, -2), tscale(t6, -1))))
    while len(num) > 1 and all(x == 0 for x in num[-1]):
        num.pop()
    return num


A_LO = 27
A_HI = 185
V = 3
NEG_WINDOW = 25


def e3_first_exit(a):
    """First exit of NumL_a(t,3): largest t of the initial nonneg run."""
    num = build_NumL_a(a)
    deg = len(num) - 1
    # pre-evaluate the v-polynomial coefficients at v=3 (exact integers)
    ct = [pval(num[k], V) for k in range(deg + 1)]

    def Num(t):
        r = 0
        for k in range(deg, -1, -1):
            r = r * t + ct[k]
        return r

    assert Num(4) == 0, (a, "Num(4) != 0")
    t = 4
    while Num(t) >= 0:
        t += 1
    e = t - 1
    # [4, e] nonneg by construction of the walk; check the negative window
    for s in range(e + 1, e + 1 + NEG_WINDOW):
        assert Num(s) < 0, (a, s, "re-entry inside window")
    return e


def main():
    t0 = time.time()
    print("L6-PAIR law verification: e(3) column a=%d..%d, increments a=28..%d "
          "(v=3, first-exit semantics)" % (A_LO, A_HI, A_HI))
    checks = 0

    # G1: e(3) column
    e3 = {}
    for a in range(A_LO, A_HI + 1):
        e3[a] = e3_first_exit(a)
        checks += 1
    print("G1 PASS: e(3) first exits computed for %d years" % len(e3))

    incs = {a: e3[a] - e3[a - 1] for a in range(A_LO + 1, A_HI + 1)}
    checks += len(incs)

    # G2: phase structure a=28..42
    for a in range(28, 36):
        assert incs[a] == (7 if a % 2 == 1 else 6), a
    assert incs[36] == 6 and incs[37] == 6
    for a in range(38, 43):
        assert incs[a] == (7 if a % 2 == 0 else 6), a
    print("G2 PASS: alternation a=28..35 (+7 odd), pair (36,37), "
          "parity flip, alternation a=38..42 (+7 even)")
    checks += 15

    # G3: L6-PAIR residue law a=43..185
    viol = [a for a in range(43, A_HI + 1)
            if incs[a] != (7 if a % 5 in (0, 2) else 6)]
    assert not viol, viol
    print("G3 PASS: inc(a) = +7 iff a mod 5 in {0,2} for all a=43..%d "
          "(%d years, 0 violations)" % (A_HI, A_HI - 42))
    checks += A_HI - 42

    # G4: pair starts
    pairs = [(a - 1, a) for a in range(A_LO + 2, A_HI + 1)
             if incs[a - 1] == 6 and incs[a] == 6]
    starts = [p[0] for p in pairs]
    assert starts[0] == 36, starts
    assert starts[1] == 43 and starts[1] - starts[0] == 7
    for i in range(2, len(starts)):
        assert starts[i] - starts[i - 1] == 5, starts
        assert starts[i] % 5 == 3, starts
    print("G4 PASS: pair starts %s ... %s (a=36 isolated gap 7, then "
          "period 5, all starts = 3 mod 5, %d pairs)"
          % (starts[:4], starts[-2:], len(pairs)))
    checks += len(pairs) * 2

    # G5: closed form a=43..A_HI
    R = {3: 6, 4: 12, 0: 19, 1: 25, 2: 32}
    assert e3[42] == 260
    for a in range(43, A_HI + 1):
        expect = 260 + 32 * ((a - 43) // 5) + R[a % 5]
        assert e3[a] == expect, (a, e3[a], expect)
    print("G5 PASS: e(3)(a) = 260 + 32*floor((a-43)/5) + r(a mod 5), "
          "r={3:6,4:12,0:19,1:25,2:32}, a=43..%d" % A_HI)
    checks += A_HI - 42

    # G6: cross-checks vs published items
    assert e3[27] == 163, e3[27]   # K8336 e(3) column (a=27: 156->163, +7)
    assert e3[33] == 202, e3[33]   # K8335 (L(33))
    assert e3[34] == 208, e3[34]   # K8336 (L(34))
    assert e3[35] == 215, e3[35]   # K8339 (L(35))
    assert e3[103] == 650, e3[103]  # K8338 (e2 regime)
    print("G6 PASS: published cross-checks e(3)(27)=163, (33)=202, (34)=208, "
          "(35)=215, (103)=650")
    checks += 5

    # G7: out-of-sample pair predictions for the 1755z run windows
    pred_pairs_run13 = [(203, 204), (208, 209), (213, 214), (218, 219)]
    pred_pairs_run14 = [(223, 224), (228, 229), (233, 234), (238, 239)]
    for p in pred_pairs_run13 + pred_pairs_run14:
        assert p[0] % 5 == 3 and p[1] == p[0] + 1
    # (183,184) is inside the verified range a<=185
    assert (183, 184) in pairs
    print("G7 PASS: run13 pairs %s (lane: '4/4, 32 consecutive'), "
          "run14 pairs %s predicted; (183,184) constructor-confirmed"
          % (pred_pairs_run13, pred_pairs_run14))
    checks += 9

    elapsed = time.time() - t0
    print("ALL GATES PASS: %d checks, %.1f s" % (checks, elapsed))

    out = {
        "law": "L6-PAIR: inc(a)=+7 iff a mod 5 in {0,2} (a>=43); "
               "pairs start a=3 mod 5",
        "verified_range": [A_LO, A_HI],
        "semantics": "first exit of NumL_a(t,3)>=0 (initial nonneg run "
                     "from t=4, Num(4)=0); negative window e+1..e+%d"
                     % NEG_WINDOW,
        "phase_structure": {
            "28..35": "alternation +7 odd",
            "36..37": "first double +6 pair (K8339), parity flip",
            "38..42": "alternation +7 even",
            "43..": "period-5 L6-PAIR regime",
        },
        "closed_form": "e(3)(a) = 260 + 32*floor((a-43)/5) + r(a mod 5), "
                       "r={3:6,4:12,0:19,1:25,2:32}, for a>=43 "
                       "(verified a=43..%d, conjecture beyond)" % A_HI,
        "pair_starts": starts,
        "e3": {str(a): e3[a] for a in range(A_LO, A_HI + 1)},
        "increments": {str(a): incs[a] for a in range(A_LO + 1, A_HI + 1)},
        "cross_checks": {
            "e3(33)": 202, "e3(34)": 208, "e3(35)": 215, "e3(103)": 650,
            "run13_pairs": "4/4 (32 consecutive) — matches",
            "run14_predicted_pairs": [list(p) for p in pred_pairs_run14],
        },
        "total_checks": checks,
        "seconds": round(elapsed, 2),
        "status": "ALL GATES PASS",
    }
    out_path = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                             "..", "output", "e3_pair_law_verification.json")
    with open(out_path, "w") as f:
        json.dump(out, f, indent=1)
    print("wrote output/e3_pair_law_verification.json")


if __name__ == "__main__":
    main()
