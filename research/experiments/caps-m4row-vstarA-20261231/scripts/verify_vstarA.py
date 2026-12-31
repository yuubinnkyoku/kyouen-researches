#!/usr/bin/env python3
"""verify_vstarA.py — CAPS m=4 ladder family: UNIVERSAL DETERMINATION of the
lead-coefficient sign boundary v_A(a) (theorem VSTAR-A). For L(a)=(a,1),
the t^{a+1} leading coefficient of NumL_a is A_a(v) = 2v^3(v+1)^{a-4} -
(v+1)^{a-1} - v^{a-1} (K8303 general ladder lead lemma). The six complete
exit classifications (K8303/K8305/K8306/K8307/K8308/K8309, a=8..13) proved
that the finite-v phase boundary v*(a) equals the sign flip of A_a. This
verifier establishes the sign structure of A_a for ALL a:

THEOREM VSTAR-A (universal, hand proof + machine corroboration).
With u = v/(v+1) in (0,1) and f_a(u) = 2u^3 - u^{a-1}:
  (i)  A_a(v) = (v+1)^{a-1} * (f_a(u) - 1)   (exact identity).
  (ii) a <= 7:  f_a(u) <= f_7(u) = 1 - (1-u^3)^2 < 1  for u in [0,1),
       hence A_a(v) < 0 for every v >= 2; at a=7 exactly,
       A_7(v) = -(3v^2+3v+1)^2 = -((v+1)^3 - v^3)^2  (perfect square).
  (iii) a >= 8: f_a is unimodal on (0,1) with sole critical point
       u_0 = (6/(a-1))^{1/(a-4)} < 1, f_a(1) = 1, and f strictly decreasing
       on [u_0, 1] => f_a(u_0) > 1 => exactly one crossing u_1 in (0, u_0)
       => A_a(v) > 0  <=>  v >= v_A(a)  (single crossing, up-set in v).
  (iv) sign monotonicity in a: f_{a+1}(u) - f_a(u) = u^{a-1}(1-u) > 0,
       so A_a(v) > 0 => A_{a'}(v) > 0 for all a' >= a; v_A is non-increasing.
  (v)  thresholds (each a single flip, by (iv) + boundary pair):
       A_a(4) > 0  <=> a >= 18    (A_17(4) = -632857921 < 0 < A_18(4) = 1130677691)
       A_a(5) > 0  <=> a >= 12    (A_11(5) = -247801   < 0 < A_12(5) = 8278819)
       A_a(6) > 0  <=> a >= 10    (A_9(6)  = -183793   < 0 < A_10(6) = 393065)
       A_a(8) > 0  <=> a >= 9     (A_8(8)  = -161657   < 0 < A_9(8)  = 642239)
       A_a(2) = -11*3^{a-4} - 2^{a-1} < 0 and A_a(3) = -10*4^{a-4} - 3^{a-1} < 0
       for ALL a (K8303); A_8(11) = -119747 < 0 < A_8(12) = 126491.
  (vi) CLOSED FORM: v_A(a) = 12 (a=8), 8 (a=9), 6 (a in {10,11}),
       5 (12 <= a <= 17), 4 (a >= 18); A_a(v) < 0 for all v >= 2 when a <= 7.
       The value 7 is SKIPPED (A_a(7) and A_a(6) flip together at a=10).
  (vii) connection: v*(a) = v_A(a) is PROVEN (complete classifications) for
       a = 8..13 (12, 8, 6, 6, 5, 5) and CONJECTURED for a >= 14.
  (viii) CORRECTION of the K8303 item prose: the published observation list
       "12, 8, 6, 6, 5, 5, 5, 5, 5, 5, 5, 5, 4, 4" (eight 5s) mis-transcribes
       the K8303 verifier's own correct output (BOUNDS vstar_8..vstar_19 and
       the verifier docstring "12..17->5, 18,19->4"): the true sequence has
       SIX 5s (a=12..17); v_A(18) = v_A(19) = 4 (A_18(4) = +1130677691 > 0).

Gates: G1 u-form identity + f-lift; G2 a<=7 negativity + perfect square;
G3 single crossing (up-set) in v; G4 sign monotonicity in a; G5 thresholds;
G6 v_A closed-form table + crossing pairs; G7 phase-boundary connection +
K8303 prose correction record.

Standard library only. Exact integer and rational arithmetic throughout.
Conventions (K8069/K8086/K8287): the ladder L(a)=(a,1), a >= 6.
"""
import json
import sys
import time
from fractions import Fraction

CHECKS = [0]
BOUNDS = {}
GATES = []


def gate(name):
    def deco(fn):
        GATES.append((name, fn))
        return fn
    return deco


def A(a, v):
    """Lead coefficient A_a(v) (exact integer)."""
    return 2 * v**3 * (v + 1)**(a - 4) - (v + 1)**(a - 1) - v**(a - 1)


def u_of(v):
    return Fraction(v, v + 1)


def f_a(a, u):
    return 2 * u**3 - u**(a - 1)


def vA_closed(a):
    """Closed form of v_A(a) (theorem VSTAR-A (vi))."""
    if a <= 7:
        return None
    if a == 8:
        return 12
    if a == 9:
        return 8
    if a in (10, 11):
        return 6
    if 12 <= a <= 17:
        return 5
    return 4


def vA_scan(a, vmax=500):
    for v in range(2, vmax + 1):
        if A(a, v) > 0:
            return v
    return None


@gate("G1_uform_identity")
def g1():
    # (i) A_a(v) = (v+1)^{a-1} (f_a(u) - 1), exact rationals
    for a in range(6, 26):
        for v in range(2, 41):
            u = u_of(v)
            lhs = A(a, v)
            rhs = (v + 1)**(a - 1) * (f_a(a, u) - 1)
            assert lhs == rhs, (a, v)
            CHECKS[0] += 1
    # (iv) f-lift: f_{a+1}(u) - f_a(u) = u^{a-1}(1-u) > 0, exact
    for a in range(6, 30):
        for v in range(2, 60):
            u = u_of(v)
            d = f_a(a + 1, u) - f_a(a, u)
            assert d == u**(a - 1) * (1 - u), (a, v)
            assert d > 0, (a, v)
            CHECKS[0] += 2

@gate("G2_small_a_negativity")
def g2():
    # (ii) a = 7 perfect square: A_7(v) = -((v+1)^3 - v^3)^2 = -(3v^2+3v+1)^2
    for v in range(2, 501):
        assert A(7, v) == -(3 * v**2 + 3 * v + 1)**2, v
        assert A(7, v) == -((v + 1)**3 - v**3)**2, v
        CHECKS[0] += 2
    # f_7(u) = 1 - (1-u^3)^2 identity, exact rationals
    for v in range(2, 200):
        u = u_of(v)
        assert f_a(7, u) == 1 - (1 - u**3)**2, v
        CHECKS[0] += 1
    # a <= 7: u^{a-1} >= u^6 (exponent smaller => larger on (0,1)) => f_a <= f_7 < 1
    for a in range(6, 8):
        for v in range(2, 200):
            u = u_of(v)
            assert u**(a - 1) >= u**6, (a, v)
            assert f_a(a, u) <= f_a(7, u) < 1, (a, v)
            CHECKS[0] += 2
    # direct negativity grid
    for a in range(6, 8):
        for v in range(2, 501):
            assert A(a, v) < 0, (a, v)
            CHECKS[0] += 1
    # K8303 closed values, all a
    for a in range(6, 46):
        assert A(a, 2) == -11 * 3**(a - 4) - 2**(a - 1), a
        assert A(a, 3) == -10 * 4**(a - 4) - 3**(a - 1), a
        assert A(a, 2) < 0 and A(a, 3) < 0, a
        CHECKS[0] += 3

@gate("G3_single_crossing_in_v")
def g3():
    # (iii) up-set property: once A_a(v) > 0, stays positive for all larger v
    for a in range(6, 46):
        seen_pos = False
        for v in range(2, 501):
            val = A(a, v)
            if val > 0:
                seen_pos = True
            else:
                assert not seen_pos, ("crossing violation", a, v)
            CHECKS[0] += 1
    # unimodality of f_a on (0,1) for a >= 8: f' = u^2(6 - (a-1)u^{a-4}),
    # single sign flip at u_0; exact rational grid
    for a in range(8, 30):
        flipped = False
        for v in range(2, 120):
            u = u_of(v)
            # f'_sign at u: positive iff (a-1) u^{a-4} < 6; flips at most once
            deriv_pos = (a - 1) * u**(a - 4) < 6
            if flipped:
                assert not deriv_pos, (a, v)
            if not deriv_pos:
                flipped = True
            CHECKS[0] += 1
    # f_a(1) = 1 limit value and f_a(u) > 1 near 1 for a >= 8
    for a in range(8, 30):
        for v in (500, 1000, 5000):
            u = u_of(v)
            assert f_a(a, u) > 1, (a, v)
            CHECKS[0] += 1

@gate("G4_sign_monotonicity_in_a")
def g4():
    # (iv) A_a(v) > 0 => A_{a+1}(v) > 0, and generally A_{a'}(v) > 0 for a' >= a
    for a in range(6, 45):
        for v in range(2, 501):
            if A(a, v) > 0:
                assert A(a + 1, v) > 0, (a, v)
                assert A(45, v) > 0, (a, v)
            CHECKS[0] += 1
    # v_A non-increasing on the scanned range
    prev = None
    for a in range(8, 46):
        va = vA_scan(a)
        assert va is not None, a
        if prev is not None:
            assert va <= prev, (a, va, prev)
        prev = va
        CHECKS[0] += 1

@gate("G5_thresholds")
def g5():
    # (v) single-flip thresholds, grid a in [6, 45]
    for a in range(6, 46):
        assert (A(a, 4) > 0) == (a >= 18), a
        assert (A(a, 5) > 0) == (a >= 12), a
        assert (A(a, 6) > 0) == (a >= 10), a
        assert (A(a, 7) > 0) == (a >= 10), a   # 7 is skipped: flips with 6
        assert (A(a, 8) > 0) == (a >= 9), a
        CHECKS[0] += 5
    # boundary pairs (exact values, quoted in the theorem)
    assert A(17, 4) == -632857921 and A(18, 4) == 1130677691
    assert A(11, 5) == -247801 and A(12, 5) == 8278819
    assert A(9, 6) == -183793 and A(10, 6) == 393065
    assert A(8, 8) == -161657 and A(9, 8) == 642239
    assert A(8, 11) == -119747 and A(8, 12) == 126491
    assert A(9, 7) == -63169 and A(10, 7) > 0
    CHECKS[0] += 6
    # exponential threshold inequalities in closed form:
    # A_a(4) > 0 <=> 4^{a-1} < 3*5^{a-4}; A_a(5) > 0 <=> 5^{a-1} < 34*6^{a-4};
    # A_a(6) > 0 <=> 6^{a-1} < 89*7^{a-4}
    for a in range(6, 46):
        assert (A(a, 4) > 0) == (4**(a - 1) < 3 * 5**(a - 4)), a
        assert (A(a, 5) > 0) == (5**(a - 1) < 34 * 6**(a - 4)), a
        assert (A(a, 6) > 0) == (6**(a - 1) < 89 * 7**(a - 4)), a
        CHECKS[0] += 3
    BOUNDS["A17_4"] = A(17, 4)
    BOUNDS["A18_4"] = A(18, 4)

@gate("G6_vA_closed_form")
def g6():
    # (vi) scanned v_A equals the closed form for a in [8, 45]
    for a in range(8, 46):
        va = vA_scan(a)
        assert va == vA_closed(a), (a, va, vA_closed(a))
        BOUNDS[f"vA_{a}"] = va
        # crossing pair
        assert A(a, va) > 0, (a, va)
        if va > 2:
            assert A(a, va - 1) < 0, (a, va - 1)
        CHECKS[0] += 2
    # a <= 7: no positive value on the scan range
    for a in range(6, 8):
        assert vA_scan(a) is None, a
        CHECKS[0] += 1
    # 7 skipped: v_A never equals 7 on a in [8, 45]
    for a in range(8, 46):
        assert vA_scan(a) != 7, a
        CHECKS[0] += 1
    # sequence spot values
    seq = [vA_closed(a) for a in range(8, 23)]
    assert seq == [12, 8, 6, 6, 5, 5, 5, 5, 5, 5, 4, 4, 4, 4, 4], seq
    CHECKS[0] += 1

@gate("G7_phase_boundary_connection")
def g7():
    # (vii) v*(a) = v_A(a) PROVEN for a = 8..13 by the complete classifications:
    #   K8303 L(8) v*=12, K8305 L(9) v*=8, K8306 L(10) v*=6, K8307 L(11) v*=6,
    #   K8308 L(12) v*=5, K8309 L(13) v*=5.
    proven = {8: 12, 9: 8, 10: 6, 11: 6, 12: 5, 13: 5}
    for a, vs in proven.items():
        assert vA_closed(a) == vs, (a, vs)
        CHECKS[0] += 1
    # (viii) K8303 item prose correction: the true a=8..19 sequence has SIX 5s
    # (a=12..17) and v_A(18) = v_A(19) = 4; the published prose list with
    # eight 5s mis-transcribed the verifier's own BOUNDS output.
    true_seq_8_19 = [vA_closed(a) for a in range(8, 20)]
    assert true_seq_8_19 == [12, 8, 6, 6, 5, 5, 5, 5, 5, 5, 4, 4], true_seq_8_19
    assert A(18, 4) > 0 and A(19, 4) > 0
    # the K8303 verifier's own docstring/BOUNDS were correct: re-derive its
    # observation for a=8..19 with the same scan it used (v up to 500)
    for a in range(8, 20):
        assert vA_scan(a, 500) == vA_closed(a), a
        CHECKS[0] += 1
    CHECKS[0] += 3


def main():
    t0 = time.time()
    report = {"gates": {}, "status": None}
    for name, fn in GATES:
        g0 = CHECKS[0]
        t1 = time.time()
        try:
            fn()
        except AssertionError as e:
            report["gates"][name] = {"pass": False, "checks": CHECKS[0] - g0,
                                     "error": str(e)[:300]}
            report["status"] = "FAIL"
            print(json.dumps(report, indent=1))
            sys.exit(1)
        report["gates"][name] = {"pass": True, "checks": CHECKS[0] - g0,
                                 "seconds": round(time.time() - t1, 2)}
    report["status"] = "ALL GATES PASS"
    report["bounds"] = dict(sorted(BOUNDS.items()))
    report["total_checks"] = CHECKS[0]
    report["seconds"] = round(time.time() - t0, 2)
    out = sys.argv[sys.argv.index("--output") + 1] if "--output" in sys.argv else None
    if out:
        with open(out, "w") as f:
            json.dump(report, f, indent=1)
    print(json.dumps(report, indent=1))

if __name__ == "__main__":
    main()
