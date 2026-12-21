# test_sig19_solver.py -- correctness gates for sig19_slope_solver.py
import math
from math import isqrt, gcd
import random
from sig19_slope_solver import (slope_case, family_coeffs, locally_solvable,
                                scan_slope, reconstruct, PHI3)

def cf_state_and_convergents(Dt, n):
    """Return (states, convergents) where states[i] = (m_i, d_i, a_i) for i>=1
    and convergents[j] = (p_j, q_j) for j >= 0, up to needed range."""
    a0 = isqrt(Dt)
    m1, d1 = a0, Dt - a0 * a0
    a1 = (a0 + m1) // d1
    states = {1: (m1, d1, a1)}
    m, d, a = m1, d1, a1
    p_im2, p_im1 = 1, a0
    q_im2, q_im1 = 0, 1
    convs = {0: (a0, 1)}
    for i in range(2, n + 1):
        ai = a
        m_n = d * a - m
        d_n = (Dt - m_n * m_n) // d
        a_n = (a0 + m_n) // d_n
        m, d, a = m_n, d_n, a_n
        states[i] = (m, d, a)
        p_i = ai * p_im1 + p_im2
        q_i = ai * q_im1 + q_im2
        p_im2, p_im1 = p_im1, p_i
        q_im2, q_im1 = q_im1, q_i
        convs[i - 1] = (p_im1, q_im1)
    return states, convs, (p_im1, q_im1)

def test_identities():
    # verify: p_j^2 - Dt q_j^2 = (-1)^(j-1) d_{j+1}
    # and semiconvergent values sign*(t^2 d_i - 2 t m_i - d_{i-1})
    random.seed(12345)
    for trial in range(6):
        # mimic case-2 shapes: P/Q in (9,16)
        Q = random.randrange(20, 400)
        P = random.randrange(9 * Q + 1, 16 * Q)
        Dt = 81 * P * Q
        a0 = isqrt(Dt)
        if a0 * a0 == Dt:
            continue
        states, convs, _ = cf_state_and_convergents(Dt, 40)
        # convergent identity
        for j in range(0, 38):
            pj, qj = convs[j]
            lhs = pj * pj - Dt * qj * qj
            mi, di, ai = states[j + 1]
            rhs = (-1) ** (j - 1) * di if j >= 1 else -(Dt - a0 * a0)
            # j=0: p0^2-Dt q0^2 = a0^2 - Dt = -d_1 ; (-1)^(-1) = -1
            if j == 0:
                rhs = -(Dt - a0 * a0)
            assert lhs == rhs, ("conv identity fail", P, Q, j, lhs, rhs)
        # semiconvergent identity at steps i=2..38
        for i in range(2, 38):
            m_i, d_i, a_i = states[i]
            m_prev, d_prev, a_prev = states[i - 1]
            p_im2, q_im2 = convs[i - 2]
            p_im1, q_im1 = convs[i - 1]
            sign = (-1) ** (i - 2)
            for t in range(1, min(a_i, 6)):
                Pc = p_im2 + t * p_im1
                Qc = q_im2 + t * q_im1
                lhs = Pc * Pc - Dt * Qc * Qc
                rhs = sign * (t * t * d_i - 2 * t * m_i - d_prev)
                assert lhs == rhs, ("semiconv identity fail", P, Q, i, t, lhs, rhs)
    print("T1 identity checks PASS (convergent + semiconvergent values)")

def brute_solutions(P, Q, N, K, Dt, Xbound=3_000_000, Ybound=200_000):
    """Direct scan for X^2 - Dt Y^2 = N with K | X, Y >= 1."""
    sols = []
    for Y in range(1, Ybound + 1):
        v = Dt * Y * Y + N
        if v < 0:
            continue
        X = isqrt(v)
        if X * X == v and X % K == 0:
            sols.append((X, Y))
            if len(sols) > 40:
                return sols
    return sols

def test_crosscheck_small():
    """For small case-2-shaped (P,Q): every brute solution must be caught by
    the solver as a value match (or found), and solver 'excluded' must imply
    zero brute solutions.  Uses scan_slope internals via a fake slope:
    we call scan_slope(A,B,case) with a constructed slope."""
    random.seed(999)
    checked = 0
    for trial in range(30):
        Q = random.randrange(5, 60)
        P = random.randrange(9 * Q + 1, 16 * Q)
        # need a slope (A,B) with family_coeffs giving (P,Q): case 2:
        # P = A^2-B^2, Q = (A^2-9B^2)/9.  Hard to invert; instead test the
        # scan machinery directly with a monkeypatched coefficient set.
        # -> build a fake scan by calling the internal logic through
        #    scan_slope on a real slope is cleaner; here we test the core by
        #    replicating scan on (P,Q) via a tiny wrapper:
        res = scan_pq(P, Q, case=2, max_steps=200_000, block_cap=10)
        if res is None:
            continue
        verdict = res["verdict"]
        N = 8 * Q
        sols = brute_solutions(P, Q, N, Q, 81 * P * Q,
                               Xbound=60_000_000, Ybound=4_000)
        if verdict == "excluded":
            assert not sols, ("excluded but brute found", P, Q, sols[:3])
        else:
            # brute solutions may exist or not (bound-limited); if brute found
            # some, the solver must have matches or found
            if sols:
                assert verdict in ("found", "excluded-div", "unresolved-div"), \
                    ("brute sol but verdict", P, Q, verdict, sols[:2])
        if verdict == "found":
            M, L = reconstruct_pq(P, Q, 2, res["found"])
            assert M is not None
            assert Q * M * M - 81 * P * (L // 9) ** 2 == 8
            assert L % 9 == 0
        checked += 1
    print("T2 small-shape cross-checks PASS (%d shapes checked)" % checked)

def scan_pq(P, Q, case=2, max_steps=200_000, block_cap=10):
    """Run the scan machinery for given (P, Q) (bypassing slope construction)."""
    # temporarily fake: scan_slope needs A,B; we replicate by direct call with
    # a synthetic slope whose coeffs are (P,Q) is not possible in general, so
    # we re-implement the entry: easiest is to call scan_slope with A,B that
    # produce these coeffs.  Instead, we directly exec the core by importing
    # the module and overriding family_coeffs.
    import sig19_slope_solver as S
    orig = S.family_coeffs
    S.family_coeffs = lambda A, B, case: (P, Q)
    try:
        r = S.scan_slope(1, 1, case, max_steps=max_steps, block_cap=block_cap)
    finally:
        S.family_coeffs = orig
    return r

def reconstruct_pq(P, Q, case, found):
    import sig19_slope_solver as S
    orig = S.family_coeffs
    S.family_coeffs = lambda A, B, case: (P, Q)
    try:
        r = S.reconstruct(1, 1, case, found)
    finally:
        S.family_coeffs = orig
    return r

def test_eligible_brute():
    """For all eligible slopes A <= 120: brute-force the substituted equation
    to a moderate bound; solver 'excluded' must have zero brute solutions;
    solver 'found' must reconstruct and verify."""
    slopes = []
    for A in range(2, 121):
        for B in range(1, A):
            c = slope_case(A, B)
            if c is not None:
                slopes.append((A, B, c))
    n_ex = 0
    for (A, B, case) in slopes:
        P, Q = family_coeffs(A, B, case)
        if case == 2:
            N, K = 8 * Q, Q
            Dt = 81 * P * Q
            # brute in (M, L'): M up to 20000, L' up to 2000
            sols = []
            for Lp in range(1, 2001):
                v = 81 * P * Lp * Lp + 8
                if v % Q:
                    continue
                v2 = v // Q
                M = isqrt(v2)
                if M * M == v2:
                    sols.append((M, Lp))
        else:
            N, K = -8 * P, P
            Dt = 81 * P * Q
            sols = []
            for Mp in range(1, 2001):
                v = 8 + P * 0  # 81 Q Mp^2 - P L^2 = 8 -> L^2 = (81Q Mp^2 - 8)/P
                num = 81 * Q * Mp * Mp - 8
                if num % P:
                    continue
                num //= P
                L = isqrt(num)
                if L * L == num:
                    sols.append((9 * Mp, L))
        r = scan_slope(A, B, case, max_steps=1_500_000, block_cap=12)
        v = r["verdict"]
        if v == "excluded":
            assert not sols, ("excluded but brute sol", A, B, case, sols[:2])
            n_ex += 1
        elif v == "found":
            M, L = reconstruct(A, B, case, r["found"])
            assert M is not None, ("reconstruct failed", A, B)
            if case == 2:
                assert Q * M * M - P * L * L == 8 and L % 9 == 0
            else:
                assert Q * M * M - P * L * L == 8 and M % 9 == 0
        else:
            if sols:
                print("  note: slope", (A, B), "case", case, "verdict", v,
                      "brute sols", sols[:2])
    print("T3 eligible-slope brute cross-check PASS (slopes:", len(slopes),
          ", excluded:", n_ex, ")")

if __name__ == "__main__":
    test_identities()
    test_crosscheck_small()
    test_eligible_brute()
    print("ALL TESTS PASS")
