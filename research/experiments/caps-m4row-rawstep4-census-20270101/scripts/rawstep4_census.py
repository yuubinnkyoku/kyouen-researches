#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""rawstep4_census.py - landscape census for the RAW-STEP-4 family
(s4 > (M+5)*s3), the next rung of the tail-sequence step ladder after
RAW-STEP-2 / RAW-STEP-3.

This is a CENSUS / OBSERVATION script, not a proof kit: it records
rigorous single-board refutations (finite checks), exhaustive finite
censuses, and worst-point margins, and pins the exact fractions that
the K item quotes. Deterministic, stdlib only, exact integer and
Fraction arithmetic.

Sections:
  S1  engine sanity: 6-term engine vs K8365 TAIL-5TERM general-u
      identity, u in {0..4}, a light grid, all M in {0..8}
  S2  RAW-STEP-4 violation census: M in {0..8}, v in [2,60], all c
      (a >= 6 boards); records the exact violating boards per M
  S3  clean-slice worst margins M in {5..8} (v in [2,60] all c)
      + spot checks v in {80,120}; exact anchor fractions at (2,2)
  S4  M=0 refutation: exact counterexample board (v,c,a)=(5,0,6)
      (rigorous single-board refutation of RAW-STEP-4-M0), plus the
      violating-c structure per v in [5,60] and the a=6 margin trend
  S5  row-0 order-4 ladder census: d_{M+5}(0) = s4-(M+5)s3+C(M+5,2)s2
      -C(M+5,3)s1+C(M+5,4)s0, M in {0..8}, v in [2,30] all c

Usage: python3 rawstep4_census.py [--json OUT.json]
"""
import json, sys
from fractions import Fraction
from math import comb

def prodr(xs):
    r = 1
    for x in xs: r *= x
    return r

def NumL_a(a, t, v):
    N = t*(v+1); tv = t*v
    t1 = prodr(N-j for j in range(4,a)) * prodr(tv-i for i in range(0,4))
    t2 = (t-1)*t*prodr(N-j for j in range(4,a)) * prodr(tv-i for i in range(0,3))
    t3 = tv*prodr(N-j for j in range(1,a))
    t4 = (t-a)*t*prodr(N-j for j in range(1,a))
    t5 = prodr(tv-i for i in range(0,a))
    t6 = (t-1)*t*prodr(tv-i for i in range(0,a-1))
    return 4*t1+2*t2-2*t3-t4-2*t5-t6

def tail5(a, v, u, M):
    r = (a-1) % (v+1)
    t = M+1+u
    N = t*(v+1); tv = t*v
    P = prodr(N-j for j in range(4, a))
    R3 = prodr(N-j for j in range(1, 4))
    Q3 = prodr(tv-i for i in range(0, 4))
    Q2 = prodr(tv-i for i in range(0, 3))
    w = (M-2)*v + r - u
    t5 = prodr(tv-i for i in range(0, a))
    t6 = (t-1)*t*prodr(tv-i for i in range(0, a-1))
    return P*(4*Q3 + 2*(t-1)*t*Q2 + t*R3*w) - 2*t5 - t6

def a_of(M, v, c):
    return (M+1)*v - c + (M+1)

CHECKS = [0]
def check(cond, msg):
    CHECKS[0] += 1
    if not cond:
        raise AssertionError("CHECK FAILED: " + msg)

def main():
    out = {"kit": "rawstep4_census", "sections": {}}

    # S1: engine sanity vs TAIL-5TERM, u in {0..4}
    s1 = 0
    for M in range(0, 9):
        for v in range(2, 10):
            for c in range(0, v+1):
                a = a_of(M, v, c)
                if a < 6: continue
                for u in range(0, 5):
                    check(NumL_a(a, M+1+u, v) == tail5(a, v, u, M),
                          "S1 M=%d v=%d c=%d u=%d" % (M, v, c, u))
                    s1 += 1
    out["sections"]["S1_tail5term_checks"] = s1

    # S2: RAW-STEP-4 violation census M in {0..8}, v in [2,60]
    viol_by_M = {}
    for M in range(0, 9):
        viols = []
        for v in range(2, 61):
            for c in range(0, v+1):
                a = a_of(M, v, c)
                if a < 6: continue
                s3 = NumL_a(a, M+4, v); s4 = NumL_a(a, M+5, v)
                if s4 <= (M+5)*s3:
                    viols.append([v, c, a])
        viol_by_M[M] = viols
        out["sections"]["S2_rawstep4_violations_M%d" % M] = {
            "count": len(viols), "boards": viols,
            "max_a": max([b[2] for b in viols], default=None),
        }
        print("S2 M=%d: %d violations, max_a=%s" % (M, len(viols), out["sections"]["S2_rawstep4_violations_M%d" % M]["max_a"]))

    # expected exact sets (pinned from the dev census; any drift fails)
    expected = {
        0: "structure-S4",  # M=0 handled in S4 (infinite family, per-v scan)
        1: [(2,0,6),(3,0,8),(3,1,7),(3,2,6),(4,2,8),(4,3,7),(4,4,6),(5,4,8),(5,5,7),(6,6,8)],
        2: [(2,0,9),(2,1,8),(2,2,7),(3,2,10),(3,3,9)],
        3: [(2,1,11),(2,2,10)],
        4: [(2,2,13)],
        5: [], 6: [], 7: [], 8: [],
    }
    for M in range(1, 9):
        check(sorted(map(tuple, viol_by_M[M])) == expected[M],
              "S2 pin M=%d" % M)

    # S3: clean-slice worst margins M in {5..8}
    for M in range(5, 9):
        worst = None
        for v in range(2, 61):
            for c in range(0, v+1):
                a = a_of(M, v, c)
                s3 = NumL_a(a, M+4, v); s4 = NumL_a(a, M+5, v)
                check(s4 > (M+5)*s3, "S3 census M=%d v=%d c=%d" % (M, v, c))
                m = Fraction(s4, (M+5)*s3)
                if worst is None or m < worst[0]: worst = (m, v, c, a)
        spotviol = 0
        for v in (80, 120):
            for c in (0, v//2, v-5, v):
                a = a_of(M, v, c)
                if NumL_a(a, M+5, v) <= (M+5)*NumL_a(a, M+4, v): spotviol += 1
        check(spotviol == 0, "S3 spots M=%d" % M)
        check((worst[1], worst[2]) == (2, 2), "S3 worst point M=%d" % M)
        out["sections"]["S3_clean_M%d" % M] = {
            "worst_margin": [worst[0].numerator, worst[0].denominator],
            "worst_float": float(worst[0]), "at": [worst[1], worst[2], worst[3]],
            "spot_violations": spotviol,
        }
        print("S3 M=%d: worst %d/%d = %.6f at (2,2) a=%d" % (M, worst[0].numerator, worst[0].denominator, float(worst[0]), worst[3]))

    # S4: M=0 refutation
    a, v = 6, 5
    s3 = NumL_a(a, 4, v); s4 = NumL_a(a, 5, v)
    check(s4 <= 5*s3, "S4 counterexample board must violate")
    ref = {
        "board": [5, 0, 6],
        "s3": s3, "s4": s4, "5s3_minus_s4": 5*s3 - s4,
        "margin": [ (Fraction(s4, 5*s3)).numerator, (Fraction(s4, 5*s3)).denominator ],
        "margin_float": float(Fraction(s4, 5*s3)),
    }
    # violating-c structure per v in [5,60]
    struct = {}
    for v in range(5, 61):
        cs = []
        for c in range(0, v+1):
            aa = v - c + 1
            if aa < 6: continue
            if NumL_a(aa, 5, v) <= 5*NumL_a(aa, 4, v): cs.append(c)
        struct[v] = cs
        # verify the pinned pattern: v in [5,18] -> {v-5}; v >= 19 -> {v-5, v-4}
        exp = [v-5] if v <= 18 else [v-6, v-5]
        check(cs == exp, "S4 structure v=%d got %s want %s" % (v, cs, exp))
    # a=6 margin trend (observation)
    trend = {}
    for v in (10, 50, 100, 200):
        m = Fraction(NumL_a(6, 5, v), 5*NumL_a(6, 4, v))
        trend[v] = float(m)
    ref["violating_structure_pinned"] = "v in [5,18]: c=v-5 (a=6); v in [19,60]: c in {v-6,v-5} (a in {7,6})"
    ref["a6_margin_trend"] = trend
    out["sections"]["S4_M0_refutation"] = ref
    print("S4: M=0 refuted at (v,c,a)=(5,0,6): s4=%d <= 5*s3=%d" % (s4, 5*s3))

    # S5: row-0 order-4 ladder census
    ladder = {}
    for M in range(0, 9):
        dv = []
        for v in range(2, 31):
            for c in range(0, v+1):
                a = a_of(M, v, c)
                if a < 6: continue
                s = [NumL_a(a, M+1+u, v) for u in range(5)]
                d5 = (s[4]-(M+5)*s[3]+comb(M+5,2)*s[2]
                      -comb(M+5,3)*s[1]+comb(M+5,4)*s[0])
                if d5 <= 0: dv.append([v, c, a])
        ladder[M] = dv
        out["sections"]["S5_row0_order4_M%d" % M] = {"count": len(dv), "boards": dv}
        print("S5 M=%d: d_(M+5)(0) violations on v in [2,30]: %d %s" % (M, len(dv), dv))
    check(sorted(map(tuple, ladder[1])) == [(2,0,6),(3,2,6),(4,4,6)], "S5 pin M=1")
    check(sorted(map(tuple, ladder[2])) == [(2,1,8),(2,2,7)], "S5 pin M=2")
    for M in (0, 3, 4, 5, 6, 7, 8):
        check(ladder[M] == [], "S5 pin M=%d" % M)

    out["total_checks"] = CHECKS[0]
    out["failures"] = 0
    out["all_sections_pass"] = True
    print("\nTOTAL %d checks, 0 failures, ALL SECTIONS PASS" % CHECKS[0])
    if "--json" in sys.argv:
        path = sys.argv[sys.argv.index("--json") + 1]
        with open(path, "w") as f:
            json.dump(out, f, indent=1)
        print("JSON written to %s" % path)
    return 0

if __name__ == "__main__":
    sys.exit(main())
