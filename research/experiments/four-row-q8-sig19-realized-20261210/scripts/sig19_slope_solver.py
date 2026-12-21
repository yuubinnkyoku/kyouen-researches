# sig19_slope_solver.py  (v2)
# 4xm q=8: per-slope UNBOUNDED (all-size) exclusion/realization test for the
# mod-27 signature class (19,0,0,19), via the K2064 biconditional:
#   case 2 (27|A, 9∤B): member has sig (19,0,0,19)  <=>  9 | L
#   case 3 (9|B, 3∤A):  member has sig (19,0,0,19)  <=>  9 | M
# members = integer solutions (M, L) of the family equation
#   Q_f M^2 - P_f L^2 = 8  in the validity window (automatic for all large
# solutions on the growing side of each orbit: M/L -> sqrt(P_f/Q_f) which
# lies inside the window for eligible slopes).
#
# Substitution L = 9L' (case 2) / M = 9M' (case 3) reduces "this slope has a
# sig19 member" to the solvability of ONE generalized Pell equation:
#   case 2:  Q_f M^2 - 81 P_f L'^2 = 8  ->  X^2 - D~ Y^2 = 8 Q_f,
#           X = Q_f M, Y = L', D~ = 81 P_f Q_f, extra condition Q_f | X.
#   case 3:  81 Q_f M'^2 - P_f L^2 = 8  ->  X^2 - D~ Y^2 = -8 P_f,
#           X = P_f L, Y = M', D~ = 81 P_f Q_f, extra condition P_f | X.
#
# Rigorous solvability test via the continued fraction of sqrt(D~):
#   case 2: |N| = 8Q_f < sqrt(D~) (P_f/Q_f > 9 => sqrt(D~) >= 27 Q_f) and
#           X/Y > sqrt(D~), so |X/Y - sqrt(D~)| <= 4/(27 Y^2) < 1/(2Y^2):
#           Legendre => X/Y is a convergent.
#   case 3: |X/Y - sqrt(D~)| < 1/Y^2 (uses Q_f/P_f > 8/27, i.e. P_f/Q_f < 27/8,
#           true for all eligible slopes since P_f/Q_f <= 1.9):
#           X/Y is a convergent or a semiconvergent.
#   Convergent values:  p_j^2 - D~ q_j^2 = (-1)^(j-1) d_{j+1}.
#   Semiconvergent values at step i, t in [1, a_i-1]:
#       (p_{i-2}+t p_{i-1})^2 - D~(...) = sign*(t^2 d_i - 2 t m_i - d_{i-1}),
#       sign = (-1)^(i-2).
#   All from the small CF state; divisibility via p_j mod K residues.
#   The value pattern has period 2p (p = CF period; sign alternates), so
#   scanning steps i = 1..2p covers every achievable value: if none of the
#   values N/lambda^2 (lambda^2 | N) occurs, the equation has NO solution
#   and the slope can NEVER produce sig19 (unconditional, all sizes).
#   Value matches give genuine Pell solutions X = lambda * p_j at positions
#   j + 2pk; further blocks are scanned for the divisibility pass, with
#   residue-state repetition detection (rigorous) up to a cap.

import math
from math import isqrt, gcd

PHI3 = math.sqrt(9.0 + 4.0 * math.sqrt(5.0))  # ~ 4.236067977


def slope_case(A, B):
    if gcd(A, B) != 1:
        return None
    if not (3 * B < A):
        return None
    if not (B * PHI3 < A):
        return None
    if A % 27 == 0:
        return 2
    if B % 9 == 0:
        return 3
    return None


def family_coeffs(A, B, case):
    g = 3 if case == 2 else 1
    P = A * A - B * B
    Q = (A * A - 9 * B * B) // (g * g)
    return P, Q


def locally_solvable(A, B, case, moduli=(8, 9, 16, 5, 7, 11, 13, 17, 19, 23, 25, 29, 31, 37, 41, 43, 47, 49)):
    """Necessary local condition on the SUBSTITUTED equation:
       c1 x^2 - c2 y^2 = 8 (mod mu) must be solvable.
       case 2: (c1, c2) = (Q, 81P), x = M, y = L'.
       case 3: (c1, c2) = (81Q, P), x = M', y = L."""
    P, Q = family_coeffs(A, B, case)
    if case == 2:
        c1, c2 = Q, 81 * P
    else:
        c1, c2 = 81 * Q, P
    for mu in moduli:
        sq = [0] * mu
        for x in range(mu):
            sq[x] = (x * x) % mu
        c2v = set()
        for y in range(mu):
            c2v.add((c2 * sq[y]) % mu)
        ok = False
        for x in range(mu):
            if ((c1 * sq[x]) - 8) % mu in c2v:
                ok = True
                break
        if not ok:
            return mu
    return None


def scan_slope(A, B, case, max_steps=4_000_000, block_cap=40):
    """Scan 2 CF periods for value matches, then up to block_cap extra
    2-period blocks for the divisibility pass, with state-repetition
    detection.  Verdicts:
      excluded        - no value match: slope can never produce sig19 (all sizes)
      excluded-div    - matches exist but divisibility fails and the residue
                        state repeated: never (all sizes)
      found           - solution constructed: sig19 REALIZED for this slope
      unresolved-div  - matches, divisibility undecided within block_cap
      unresolved-period - CF exceeded max_steps
    """
    P, Q = family_coeffs(A, B, case)
    if case == 2:
        N = 8 * Q
        K = Q
    else:
        N = -8 * P
        K = P
    Dt = 81 * P * Q
    a0 = isqrt(Dt)
    if a0 * a0 == Dt:
        return {"verdict": "square-discriminant", "A": A, "B": B, "case": case,
                "P": P, "Q": Q, "Dt": Dt}
    if K == 1:
        # divisibility automatic; any value match with lambda^2 = N realizes
        pass

    m1 = a0
    d1 = Dt - a0 * a0
    if d1 == 0:
        return {"verdict": "square-discriminant", "A": A, "B": B, "case": case}
    a1 = (a0 + m1) // d1

    def lam_from(v):
        if v == 0:
            return None
        if N % v != 0:
            return None
        q = N // v
        if q <= 0:
            return None
        r = isqrt(q)
        if r * r != q:
            return None
        return r

    m, d, a = m1, d1, a1
    dprev = d1
    p_im2 = 1 % K   # p_{-1} mod K   (at step i=1: p_{i-2} = p_{-1})
    p_im1 = a0 % K  # p_0   mod K    (at step i=1: p_{i-1} = p_0)
    sign = -1       # (-1)^(i-2) at i=1
    i = 1
    steps = 0
    period = None
    matches = []
    found = None

    # --- scan function for one step; returns found or None, appends matches
    def do_step():
        nonlocal found
        v_conv = sign * d
        lam = lam_from(v_conv)
        if lam is not None:
            if (lam * p_im1) % K == 0:
                found = ("conv", i, 0, lam, v_conv)
                return True
            matches.append(("conv", i, 0, lam, v_conv, p_im1))
        if a > 1:
            if i == 1:
                for t in range(1, a):
                    val = (1 + t * a0) ** 2 - Dt * t * t
                    lam = lam_from(val)
                    if lam is not None:
                        pc = (1 + t * a0) % K
                        if (lam * pc) % K == 0:
                            found = ("semiconv", i, t, lam, val)
                            return True
                        matches.append(("semiconv", i, t, lam, val, pc))
            else:
                base = -dprev
                dd = d
                mm = m
                for t in range(1, a):
                    val = sign * (t * t * dd - 2 * t * mm + base)
                    lam = lam_from(val)
                    if lam is not None:
                        pc = (p_im2 + t * p_im1) % K
                        if (lam * pc) % K == 0:
                            found = ("semiconv", i, t, lam, val)
                            return True
                        matches.append(("semiconv", i, t, lam, val, pc))
        return False

    # phase A: first period
    while True:
        steps += 1
        if steps > max_steps:
            return {"verdict": "unresolved-period", "A": A, "B": B, "case": case,
                    "steps": steps, "P": P, "Q": Q, "Dt": Dt, "i": i}
        if do_step():
            break
        # advance to step i+1  (uses a_i BEFORE state update for residues)
        ai = a
        m_n = d * a - m
        d_n = (Dt - m_n * m_n) // d
        a_n = (a0 + m_n) // d_n
        dprev = d
        m, d, a = m_n, d_n, a_n
        p_i = (ai * p_im1 + p_im2) % K
        p_im2, p_im1 = p_im1, p_i
        sign = -sign
        i += 1
        if i > 2 and m == m1 and d == d1 and a == a1:
            period = i - 1
            break

    if found:
        return {"verdict": "found", "A": A, "B": B, "case": case, "found": found,
                "period": period, "steps": steps, "P": P, "Q": Q, "Dt": Dt}

    # phase B: second period (value coverage: sign pattern needs 2p steps)
    for _ in range(period):
        steps += 1
        if steps > max_steps:
            return {"verdict": "unresolved-period", "A": A, "B": B, "case": case,
                    "steps": steps, "P": P, "Q": Q, "Dt": Dt, "i": i}
        if do_step():
            break
        ai = a
        m_n = d * a - m
        d_n = (Dt - m_n * m_n) // d
        a_n = (a0 + m_n) // d_n
        dprev = d
        m, d, a = m_n, d_n, a_n
        p_i = (ai * p_im1 + p_im2) % K
        p_im2, p_im1 = p_im1, p_i
        sign = -sign
        i += 1

    if found:
        return {"verdict": "found", "A": A, "B": B, "case": case, "found": found,
                "period": period, "steps": steps, "P": P, "Q": Q, "Dt": Dt}

    if not matches:
        return {"verdict": "excluded", "A": A, "B": B, "case": case,
                "period": period, "steps": steps, "P": P, "Q": Q, "Dt": Dt}

    # phase 2: extra 2p-blocks for divisibility, with state repetition
    seen_states = {}
    for blk in range(1, block_cap + 1):
        st = (p_im2, p_im1)
        if st in seen_states:
            return {"verdict": "excluded-div", "A": A, "B": B, "case": case,
                    "period": period, "steps": steps, "nmatch": len(matches),
                    "blocks": blk, "P": P, "Q": Q, "Dt": Dt}
        seen_states[st] = blk
        for _ in range(2 * period):
            steps += 1
            if steps > max_steps:
                break
            if do_step():
                break
            ai = a
            m_n = d * a - m
            d_n = (Dt - m_n * m_n) // d
            a_n = (a0 + m_n) // d_n
            dprev = d
            m, d, a = m_n, d_n, a_n
            p_i = (ai * p_im1 + p_im2) % K
            p_im2, p_im1 = p_im1, p_i
            sign = -sign
            i += 1
        if found:
            return {"verdict": "found", "A": A, "B": B, "case": case,
                    "found": found, "period": period, "steps": steps,
                    "blocks": blk, "P": P, "Q": Q, "Dt": Dt}
        if steps > max_steps:
            return {"verdict": "unresolved-period", "A": A, "B": B, "case": case,
                    "steps": steps, "P": P, "Q": Q, "Dt": Dt, "i": i,
                    "nmatch": len(matches)}
    return {"verdict": "unresolved-div", "A": A, "B": B, "case": case,
            "period": period, "steps": steps, "nmatch": len(matches),
            "blocks": block_cap, "P": P, "Q": Q, "Dt": Dt}


def reconstruct(A, B, case, found, cap_steps=20_000_000):
    """Rebuild the actual (M, L) (L already de-substituted) with big integers."""
    P, Q = family_coeffs(A, B, case)
    N = 8 * Q if case == 2 else -8 * P
    Dt = 81 * P * Q
    a0 = isqrt(Dt)
    kind, ipos, t, lam, val = found
    m1, d1 = a0, Dt - a0 * a0
    a1 = (a0 + m1) // d1
    m, d, a = m1, d1, a1
    p_im2, p_im1 = 1, a0
    q_im2, q_im1 = 0, 1
    i = 1
    while True:
        if kind == "conv" and i == ipos:
            Pc, Qc = p_im1, q_im1
            break
        if kind == "semiconv" and i == ipos:
            Pc, Qc = p_im2 + t * p_im1, q_im2 + t * q_im1
            break
        ai = a
        m_n = d * a - m
        d_n = (Dt - m_n * m_n) // d
        a_n = (a0 + m_n) // d_n
        m, d, a = m_n, d_n, a_n
        p_i = ai * p_im1 + p_im2
        q_i = ai * q_im1 + q_im2
        p_im2, p_im1 = p_im1, p_i
        q_im2, q_im1 = q_im1, q_i
        i += 1
        if i > cap_steps:
            return None
    X = lam * Pc
    Y = lam * Qc
    if X * X - Dt * Y * Y != N:
        return None
    if case == 2:
        if X % Q != 0:
            return None
        return (X // Q, 9 * Y)
    else:
        if X % P != 0:
            return None
        return (9 * Y, X // P)


if __name__ == "__main__":
    import sys
    ABND = int(sys.argv[1]) if len(sys.argv) > 1 else 200
    tally = {}
    interesting = []
    for A in range(2, ABND + 1):
        for B in range(1, A):
            case = slope_case(A, B)
            if case is None:
                continue
            mu = locally_solvable(A, B, case)
            if mu is not None:
                tally["local-%d" % case] = tally.get("local-%d" % case, 0) + 1
                continue
            r = scan_slope(A, B, case)
            v = r["verdict"]
            tally[v] = tally.get(v, 0) + 1
            if v != "excluded":
                interesting.append(r)
                print("NOTICE", r, flush=True)
    print("ABND", ABND, "tally", tally)
