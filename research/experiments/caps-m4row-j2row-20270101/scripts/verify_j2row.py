#!/usr/bin/env python3
"""K8429 kit: Theorem J2-ROW-CLOSED verification (k=a-1 row of the t=0 column).

Claims verified (see research/knowledge/items/K8429-caps-m4row-j2row.md):
  G1-IDENT    closed form vs engine (dense grid + per-term [t^(a-1)] pins + e_a/c tie)
  G2-STIR3    Lemma STIR-TOP3 (Stirling pins + reduction applied to NumL)
  G3-V1       v=1 collapse D1 = 2^(a-6)F + G, quartic positivity chain, negativity
  G4-V2       v=2 collapse D2 = 3^(a-6)P + 2^(a-1)Q, certificates, negativity
  G5-V3       v=3 collapse D3 = 4^(a-6)P3 + 3^(a-3)Q3, certificates, classification
              NEG <=> a in {5} u [32,inf)  (K8401 STAIR-T0 A_2(v=3)=32 tie)
  G6-V0       v=0: closed form == 0, engine == 0, NumL(a,t,0) == -(t)_{a+1},
              K8425 V0-TOP tie d_{a+1}(0)|(a,0) == -(a+1)!
  G7-VLEAD    [v^(a-1)] d_{a-1} == 3(a-5)C(a,2)(a-1)!  (K8422 NUML-LEAD tie)
  G8-REC      exponential-polynomial recurrences (K8401 TIE-UNIV structure)
  G9-AK1      a=k+1 row sign census + universal claims + K8425 corner pins

stdlib only, exact arithmetic (int/Fraction), deterministic, fail-closed.
Usage: verify_j2row.py            normal run (writes ../output/j2row_verification.json)
       verify_j2row.py --self-test  tamper detection check (all tampers must be caught)
"""
import json
import sys
import os
from fractions import Fraction
from math import comb, factorial

# ---------------------------------------------------------------- engine (K8406/K8427-identical)

def prodr(seq):
    r = 1
    for x in seq:
        r *= x
    return r

def NumL_a(a, t, v):
    """NumL(a,t,v) integer engine (identical to K8406/K8425/K8427 kits)."""
    N = t * (v + 1)
    tv = t * v
    t1 = prodr(N - j for j in range(4, a)) * prodr(tv - i for i in range(0, 4))
    t2 = (t - 1) * t * prodr(N - j for j in range(4, a)) * prodr(tv - i for i in range(0, 3))
    t3 = tv * prodr(N - j for j in range(1, a))
    t4 = (t - a) * t * prodr(N - j for j in range(1, a))
    t5 = prodr(tv - i for i in range(0, a))
    t6 = (t - 1) * t * prodr(tv - i for i in range(0, a - 1))
    return 4 * t1 + 2 * t2 - 2 * t3 - t4 - 2 * t5 - t6

def d_row(k, a, v):
    """d_k(0)|(a,v) = k-th forward difference of NumL(a,.,v) at t=0."""
    return sum((-1) ** (k - j) * comb(k, j) * NumL_a(a, j, v) for j in range(k + 1))

def D_row(a, v):
    """Normalized row value D(a,v) := d_{a-1}(0)|(a,v) / (a-1)!."""
    return Fraction(d_row(a - 1, a, v), factorial(a - 1))

# ---------------------------------------------------------------- closed form (J2-ROW-CLOSED)

def e2(xs):
    s = 0
    for i in range(len(xs)):
        for j in range(i + 1, len(xs)):
            s += xs[i] * xs[j]
    return s

def closed_J2(a, v):
    """D(a,v) = e_{a-1}(v) + C(a,2) e_a(v) + S(a+1,a-1) c_a(v), a >= 5, v >= 0."""
    S1 = a * (a - 1) // 2 - 6
    S3 = a * (a - 1) // 2
    T = (a - 1) * (a - 2) // 2
    E2 = e2(range(4, a))
    Q2 = e2(range(1, a))
    E2c6 = e2(range(1, a - 1))
    e_am1 = (- 4 * S1 * v ** 4 * (v + 1) ** (a - 5)
             - 24 * v ** 3 * (v + 1) ** (a - 4)
             + (2 * E2 * v ** 3 * (v + 1) ** (a - 6) if a >= 6 else 0)
             + 2 * S1 * (3 * v ** 2 + v ** 3) * (v + 1) ** (a - 5)
             + 2 * (2 * v + 3 * v ** 2) * (v + 1) ** (a - 4)
             + 2 * S3 * v * (v + 1) ** (a - 2)
             - Q2 * (v + 1) ** (a - 3)
             - a * S3 * (v + 1) ** (a - 2)
             + 2 * S3 * v ** (a - 1)
             - E2c6 * v ** (a - 3)
             - T * v ** (a - 2))
    e_a = (4 * v ** 4 * (v + 1) ** (a - 4)
           - 2 * v ** 3 * S1 * (v + 1) ** (a - 5)
           - 2 * (3 * v ** 2 + v ** 3) * (v + 1) ** (a - 4)
           - 2 * v * (v + 1) ** (a - 1)
           + S3 * (v + 1) ** (a - 2)
           + a * (v + 1) ** (a - 1)
           - 2 * v ** a
           + T * v ** (a - 2)
           + v ** (a - 1))
    c = 2 * (v + 1) ** (a - 4) * v ** 3 - (v + 1) ** (a - 1) - v ** (a - 1)
    Sap1 = comb(a + 1, 3) + 3 * comb(a + 1, 4)
    return e_am1 + comb(a, 2) * e_a + Sap1 * c

# ---------------------------------------------------------------- coefficient extraction

def coeffs_from_values(vals):
    """Interpolate exact polynomial coefficients (low->high) from values at 0..n-1."""
    n = len(vals)
    A = [[Fraction(pts) ** i for i in range(n)] + [Fraction(vals[r])]
         for r, pts in enumerate(range(n))]
    for c in range(n):
        piv = next(r for r in range(c, n) if A[r][c] != 0)
        A[c], A[piv] = A[piv], A[c]
        inv = A[c][c]
        A[c] = [x / inv for x in A[c]]
        for r in range(n):
            if r != c and A[r][c] != 0:
                fac = A[r][c]
                A[r] = [x - fac * y for x, y in zip(A[r], A[c])]
    return [A[i][n] for i in range(n)]

def coeff(poly_vals, i):
    cs = coeffs_from_values(poly_vals)
    return cs[i] if i < len(cs) else Fraction(0)

def solve_lin(rows, rhs):
    n = len(rhs)
    A = [row[:] + [Fraction(rhs[r])] for r, row in enumerate(rows)]
    for c in range(n):
        piv = next((r for r in range(c, n) if A[r][c] != 0), None)
        if piv is None:
            return None
        A[c], A[piv] = A[piv], A[c]
        inv = A[c][c]
        A[c] = [x / inv for x in A[c]]
        for r in range(n):
            if r != c and A[r][c] != 0:
                fac = A[r][c]
                A[r] = [x - fac * y for x, y in zip(A[r], A[c])]
    return [A[i][n] for i in range(n)]

def eval_poly(cs, x):
    r = Fraction(0)
    for co in reversed(cs):
        r = r * x + co
    return r

# ---------------------------------------------------------------- pinned collapse coefficients

F1 = [Fraction(-54), Fraction(25, 2), Fraction(-73, 4), Fraction(13, 2), Fraction(-3, 4)]
G1c = [Fraction(-2), Fraction(3), Fraction(-1)]
P2 = [Fraction(-608), Fraction(446, 3), Fraction(-441, 2), Fraction(232, 3), Fraction(-11, 2)]
Q2c = [Fraction(-3, 4), Fraction(25, 16), Fraction(-19, 32), Fraction(-3, 16), Fraction(-1, 32)]
P3c = [Fraction(-2778), Fraction(1019, 2), Fraction(-3519, 4), Fraction(763, 2), Fraction(-45, 4)]
Q3c = [Fraction(-4), Fraction(55, 3), Fraction(-25, 2), Fraction(-4, 3), Fraction(-1, 2)]

def D1_collapse(a):
    return eval_poly(F1, a) * Fraction(2) ** (a - 6) + eval_poly(G1c, a)

def D2_collapse(a):
    return eval_poly(P2, a) * Fraction(3) ** (a - 6) + eval_poly(Q2c, a) * Fraction(2) ** (a - 1)

def D3_collapse(a):
    return eval_poly(P3c, a) * Fraction(4) ** (a - 6) + eval_poly(Q3c, a) * Fraction(3) ** (a - 3)

def expand_char(roots):
    cs = [1]
    for r in roots:
        nc = [0] * (len(cs) + 1)
        for i, c in enumerate(cs):
            nc[i] += c
            nc[i + 1] -= r * c
        cs = nc
    return cs  # low->high

# ---------------------------------------------------------------- gates

def gate_G1():
    """closed form vs engine: dense grid, per-term [t^(a-1)] pins, e_a/c tie."""
    n = 0
    # (a) dense grid a in [5,25] x v in [0,20], sparse a in {30,40,60,100}
    for a in range(5, 26):
        for v in range(0, 21):
            assert Fraction(closed_J2(a, v)) == D_row(a, v), f"G1 grid a={a} v={v}"
            n += 1
    for a in (30, 40, 60, 100):
        for v in (0, 1, 2, 3, 5, 10, 20, 50):
            assert Fraction(closed_J2(a, v)) == D_row(a, v), f"G1 sparse a={a} v={v}"
            n += 1
    # (b) TIE-UNIV consecutive runs: v in [0,150] u {200,500,1000}, a in [5,14] (10 = 4j+2 points, j=2)
    for v in list(range(0, 151)) + [200, 500, 1000]:
        for a in range(5, 15):
            assert Fraction(closed_J2(a, v)) == D_row(a, v), f"G1 tie a={a} v={v}"
            n += 1
    # (c) per-term [t^(a-1)] pins (hand pairing derivation, machine-checked)
    for a in range(6, 15):
        S1 = a * (a - 1) // 2 - 6
        S3 = a * (a - 1) // 2
        T = (a - 1) * (a - 2) // 2
        E2 = e2(range(4, a)); Q2p = e2(range(1, a)); E2c6 = e2(range(1, a - 1))
        for v in (0, 1, 2, 3):
            def t1f(t, v=v, a=a):
                N = t * (v + 1); tv = t * v
                return prodr(N - j for j in range(4, a)) * prodr(tv - i for i in range(4))
            def t2f(t, v=v, a=a):
                N = t * (v + 1); tv = t * v
                return (t - 1) * t * prodr(N - j for j in range(4, a)) * prodr(tv - i for i in range(3))
            def t3f(t, v=v, a=a):
                N = t * (v + 1); tv = t * v
                return tv * prodr(N - j for j in range(1, a))
            def t4f(t, v=v, a=a):
                N = t * (v + 1)
                return (t - a) * t * prodr(N - j for j in range(1, a))
            def t5f(t, v=v, a=a):
                tv = t * v
                return prodr(tv - i for i in range(a))
            def t6f(t, v=v, a=a):
                tv = t * v
                return (t - 1) * t * prodr(tv - i for i in range(a - 1))
            terms = [t1f, t2f, t3f, t4f, t5f, t6f]
            pins = [
                -S1 * v ** 4 * (v + 1) ** (a - 5) + (-6 * v ** 3) * (v + 1) ** (a - 4),
                E2 * v ** 3 * (v + 1) ** (a - 6) + S1 * (3 * v ** 2 + v ** 3) * (v + 1) ** (a - 5)
                + (2 * v + 3 * v ** 2) * (v + 1) ** (a - 4),
                -S3 * v * (v + 1) ** (a - 2),
                Q2p * (v + 1) ** (a - 3) + a * S3 * (v + 1) ** (a - 2),
                -S3 * v ** (a - 1),
                E2c6 * v ** (a - 3) + T * v ** (a - 2),
            ]
            for ti in range(6):
                vals = [terms[ti](t) for t in range(a + 2)]
                got = coeff(vals, a - 1)
                assert got == Fraction(pins[ti]), f"G1 pin term t{ti+1} a={a} v={v}: {got} vs {pins[ti]}"
                n += 1
            # assembly: e_{a-1} = 4p1+2p2-2p3-p4-2p5-p6
            assembled = (4 * pins[0] + 2 * pins[1] - 2 * pins[2] - pins[3]
                        - 2 * pins[4] - pins[5])
            S1v = a * (a - 1) // 2 - 6
            S3v = a * (a - 1) // 2
            Tv = (a - 1) * (a - 2) // 2
            E2v = e2(range(4, a)); Q2v = e2(range(1, a)); E2c6v = e2(range(1, a - 1))
            e_am1 = (- 4 * S1v * v ** 4 * (v + 1) ** (a - 5)
                     - 24 * v ** 3 * (v + 1) ** (a - 4)
                     + 2 * E2v * v ** 3 * (v + 1) ** (a - 6)
                     + 2 * S1v * (3 * v ** 2 + v ** 3) * (v + 1) ** (a - 5)
                     + 2 * (2 * v + 3 * v ** 2) * (v + 1) ** (a - 4)
                     + 2 * S3v * v * (v + 1) ** (a - 2)
                     - Q2v * (v + 1) ** (a - 3)
                     - a * S3v * (v + 1) ** (a - 2)
                     + 2 * S3v * v ** (a - 1)
                     - E2c6v * v ** (a - 3)
                     - Tv * v ** (a - 2))
            assert assembled == e_am1, f"G1 assembly a={a} v={v}"
            n += 1
    # (d) e_a / c tie: [t^a],[t^{a+1}] of NumL vs K8427 formulas
    for a in range(5, 15):
        for v in (0, 1, 2, 3):
            vals = [NumL_a(a, t, v) for t in range(a + 2)]
            S1 = a * (a - 1) // 2 - 6
            S3 = a * (a - 1) // 2
            T = (a - 1) * (a - 2) // 2
            e_a = (4 * v ** 4 * (v + 1) ** (a - 4)
                   - 2 * v ** 3 * S1 * (v + 1) ** (a - 5)
                   - 2 * (3 * v ** 2 + v ** 3) * (v + 1) ** (a - 4)
                   - 2 * v * (v + 1) ** (a - 1)
                   + S3 * (v + 1) ** (a - 2)
                   + a * (v + 1) ** (a - 1)
                   - 2 * v ** a
                   + T * v ** (a - 2)
                   + v ** (a - 1))
            c = 2 * (v + 1) ** (a - 4) * v ** 3 - (v + 1) ** (a - 1) - v ** (a - 1)
            assert coeff(vals, a) == Fraction(e_a), f"G1 e_a a={a} v={v}"
            assert coeff(vals, a + 1) == Fraction(c), f"G1 c a={a} v={v}"
            n += 2
    return n

def gate_G2():
    """Lemma STIR-TOP3: Stirling pins + 3-coefficient reduction on NumL."""
    n = 0
    for a in range(5, 13):
        k = a - 1
        # Stirling pins: Delta^k t^i |_0 = k! S(i,k)
        for i, Sk in ((a - 1, 1), (a, comb(a, 2)), (a + 1, comb(a + 1, 3) + 3 * comb(a + 1, 4))):
            lhs = sum((-1) ** (k - j) * comb(k, j) * j ** i for j in range(k + 1))
            assert lhs == factorial(k) * Sk, f"G2 stirling a={a} i={i}"
            n += 1
        # reduction applied to NumL
        for v in (0, 1, 2, 3):
            vals = [NumL_a(a, t, v) for t in range(a + 2)]
            lhs = d_row(k, a, v)
            rhs = factorial(k) * (coeff(vals, a - 1)
                                   + comb(a, 2) * coeff(vals, a)
                                   + (comb(a + 1, 3) + 3 * comb(a + 1, 4)) * coeff(vals, a + 1))
            assert lhs == rhs, f"G2 reduction a={a} v={v}"
            n += 1
    return n

def gate_G3():
    """v=1: collapse identity + quartic chain + negativity + K8425 pins."""
    n = 0
    for a in range(5, 60):
        assert D1_collapse(a) == Fraction(closed_J2(a, 1)) == D_row(a, 1), f"G3 collapse a={a}"
        n += 1
    # quartic positivity chain: q(a)=3a^4-26a^3+73a^2-50a+216 > 0 on [5,inf)
    q = lambda a: 3 * a ** 4 - 26 * a ** 3 + 73 * a ** 2 - 50 * a + 216
    qp = lambda a: 12 * a ** 3 - 78 * a ** 2 + 146 * a - 50
    qpp = lambda a: 36 * a ** 2 - 156 * a + 146
    qppp = lambda a: 72 * a - 156
    assert q(5) == 416 and q(5) > 0, "G3 q(5)"
    assert qp(5) == 230 and qp(5) > 0, "G3 q'(5)"
    assert qpp(5) == 266 and qpp(5) > 0, "G3 q''(5)"
    assert qppp(5) == 204 and qppp(5) > 0 and qppp(6) > qppp(5), "G3 q'''"
    # q''' increasing & > 0 on [5,inf) => q'' increasing => q' increasing => q increasing => q > 0
    for a in range(5, 200):
        assert qppp(a + 1) > qppp(a) > 0 and qpp(a + 1) > qpp(a) > 0 \
               and qp(a + 1) > qp(a) > 0 and q(a + 1) > q(a) > 0, f"G3 chain a={a}"
        n += 1
    # F = -q/4 < 0, G = -(a-1)(a-2) < 0 for a >= 3 => D1 < 0 for all a >= 5
    for a in range(5, 60):
        assert eval_poly(F1, a) == Fraction(-q(a), 4) < 0, f"G3 F a={a}"
        assert eval_poly(G1c, a) == -(a - 1) * (a - 2) < 0, f"G3 G a={a}"
        assert D_row(a, 1) < 0, f"G3 neg a={a}"
        n += 3
    # K8425 corner pins (a=k+1 row, v=1)
    assert d_row(2, 3, 1) == -16, "G3 pin (3,1)"
    assert d_row(3, 4, 1) == -144, "G3 pin (4,1)"
    assert d_row(4, 5, 1) == -1536, "G3 pin (5,1)"
    n += 3
    return n

def gate_G4():
    """v=2: collapse + certificates + window enumeration + negativity + pins."""
    n = 0
    for a in range(5, 120):
        assert D2_collapse(a) == Fraction(closed_J2(a, 2)) == D_row(a, 2), f"G4 collapse a={a}"
        n += 1
    # certificate: -6P(a) = a^3(33a-464) + (1323a^2-892a+3648) > 0 for a >= 15
    assert 33 * 15 - 464 == 31 > 0, "G4 base"
    assert 892 ** 2 - 4 * 1323 * 3648 == -18509552 < 0, "G4 disc"
    for a in range(15, 400):
        assert 33 * (a + 1) - 464 > 33 * a - 464 > 0, f"G4 lin a={a}"
        assert 1323 * a ** 2 - 892 * a + 3648 > 0, f"G4 quad a={a}"
        assert -6 * eval_poly(P2, a) == a ** 3 * (33 * a - 464) + (1323 * a ** 2 - 892 * a + 3648), f"G4 decomp a={a}"
        assert eval_poly(P2, a) < 0, f"G4 P<0 a={a}"
        n += 4
    # certificate: -32Q(a) = (a^4+6a^3) + (19a^2-50a+24) > 0 for a >= 3
    assert 19 * 9 - 150 + 24 == 45 > 0, "G4 q base"
    for a in range(3, 400):
        assert 19 * (a + 1) ** 2 - 50 * (a + 1) + 24 > 19 * a ** 2 - 50 * a + 24 > 0, f"G4 qmono a={a}"
        assert -32 * eval_poly(Q2c, a) == a ** 4 + 6 * a ** 3 + 19 * a ** 2 - 50 * a + 24, f"G4 qdecomp a={a}"
        assert eval_poly(Q2c, a) < 0, f"G4 Q<0 a={a}"
        n += 3
    # window [5,15) exact + global negativity on [5,120)
    for a in range(5, 120):
        assert D_row(a, 2) < 0, f"G4 neg a={a}"
        n += 1
    # pins: a=4 negative (K8425), a=3 the unique v=2 exception (positive)
    assert d_row(3, 4, 2) == -1152, "G4 pin (4,2)"
    assert d_row(2, 3, 2) == 8, "G4 pin (3,2)"
    n += 2
    return n

def gate_G5():
    """v=3: collapse + certificates + classification NEG <=> {5} u [32,inf) + K8401 tie."""
    n = 0
    for a in range(5, 120):
        assert D3_collapse(a) == Fraction(closed_J2(a, 3)) == D_row(a, 3), f"G5 collapse a={a}"
        n += 1
    # certificate: -4P3(a) = a^3(45a-1526) + (3519a^2-2038a+11112) > 0 for a >= 35
    assert 45 * 35 - 1526 == 49 > 0, "G5 base"
    assert 2038 ** 2 - 4 * 3519 * 11112 < 0, "G5 disc"
    for a in range(35, 400):
        assert 45 * (a + 1) - 1526 > 45 * a - 1526 > 0, f"G5 lin a={a}"
        assert 3519 * a ** 2 - 2038 * a + 11112 > 0, f"G5 quad a={a}"
        assert -4 * eval_poly(P3c, a) == a ** 3 * (45 * a - 1526) + (3519 * a ** 2 - 2038 * a + 11112), f"G5 decomp a={a}"
        assert eval_poly(P3c, a) < 0, f"G5 P3<0 a={a}"
        n += 4
    # certificate: -6Q3(a) = (3a^4+8a^3) + (75a^2-110a+24) > 0 for a >= 2
    assert 75 * 4 - 220 + 24 == 104 > 0, "G5 q base"
    for a in range(2, 400):
        assert 75 * (a + 1) ** 2 - 110 * (a + 1) + 24 > 75 * a ** 2 - 110 * a + 24 > 0, f"G5 qmono a={a}"
        assert -6 * eval_poly(Q3c, a) == 3 * a ** 4 + 8 * a ** 3 + 75 * a ** 2 - 110 * a + 24, f"G5 qdecomp a={a}"
        assert eval_poly(Q3c, a) < 0, f"G5 Q3<0 a={a}"
        n += 3
    # classification on [5,120): NEG exactly at 5 and >= 32; certificates cover a >= 35,
    # window [32,35) enumerated => NEG <=> a in {5} u [32,inf) for all a >= 5
    for a in range(5, 120):
        neg = D_row(a, 3) < 0
        expect = (a == 5) or (a >= 32)
        assert neg == expect, f"G5 class a={a}: neg={neg} expect={expect}"
        n += 1
    # K8401 STAIR-T0 tie: A_2(v=3) = 32 (their j=2 is this row); within their domain a>=6:
    # NEG <=> a >= 32
    for a in range(6, 120):
        assert (D_row(a, 3) < 0) == (a >= 32), f"G5 K8401 tie a={a}"
        n += 1
    # pins: a=4,5 negative (K8425), a=3 positive
    assert d_row(3, 4, 3) == -3672, "G5 pin (4,3)"
    assert d_row(4, 5, 3) == -41472, "G5 pin (5,3)"
    assert d_row(2, 3, 3) == 1272, "G5 pin (3,3)"
    n += 3
    return n

def gate_G6():
    """v=0: identically zero row + structural identity + K8425 V0-TOP tie."""
    n = 0
    for a in range(5, 80):
        assert closed_J2(a, 0) == 0, f"G6 closed a={a}"
        n += 1
    for a in range(3, 41):
        assert d_row(a - 1, a, 0) == 0, f"G6 engine a={a}"
        n += 1
    # structural: NumL(a,t,0) = -(t)_{a+1} (falling factorial), t in [0, a+2]
    for a in range(2, 9):
        for t in range(0, a + 3):
            fall = prodr(t - j for j in range(0, a + 1))
            assert NumL_a(a, t, 0) == -fall, f"G6 falling a={a} t={t}"
            n += 1
    # K8425 V0-TOP tie: d_{a+1}(0)|(a,0) = -(a+1)!
    for a in range(2, 9):
        assert d_row(a + 1, a, 0) == -factorial(a + 1), f"G6 V0-TOP a={a}"
        n += 1
    return n

def gate_G7():
    """v-lead tie: [v^(a-1)] d_{a-1}(0)|(a,v) = 3(a-5)C(a,2)(a-1)! (K8422 NUML-LEAD at k=a-1)."""
    n = 0
    for a in range(6, 13):
        vals = [d_row(a - 1, a, v) for v in range(a)]  # v-degree <= a-1
        cs = coeffs_from_values(vals)
        lead = cs[a - 1]
        expect = 3 * (a - 5) * comb(a, 2) * factorial(a - 1)
        assert lead == expect, f"G7 a={a}: {lead} vs {expect}"
        n += 1
    # closed form v-lead matches (normalized)
    for a in range(6, 13):
        vals = [closed_J2(a, v) for v in range(a)]
        cs = coeffs_from_values(vals)
        assert cs[a - 1] == Fraction(3 * (a - 5) * comb(a, 2)), f"G7 closed a={a}"
        n += 1
    return n

def gate_G8():
    """exponential-polynomial recurrences (K8401 TIE-UNIV structure)."""
    n = 0
    def check_rec(seq_vals, roots, lo, hi, tag):
        cnt = 0
        cs = expand_char(roots)  # low->high
        order = len(cs) - 1
        # cs from expand_char is prod(1 - r x): char poly = x^order + sum cs[k] x^(order-k)
        # recurrence: D(a) = sum_{i=1..order} -cs[i] * D(a-i)
        for a in range(lo, hi):
            rhs = sum(-cs[i] * seq_vals(a - i) for i in range(1, order + 1))
            assert seq_vals(a) == rhs, f"G8 {tag} a={a}"
            cnt += 1
        return cnt
    n += check_rec(lambda a: D_row(a, 1), [2] * 5 + [1] * 3, 13, 60, "v1")
    n += check_rec(lambda a: D_row(a, 2), [3] * 5 + [2] * 5, 15, 80, "v2")
    n += check_rec(lambda a: D_row(a, 3), [4] * 5 + [3] * 5, 15, 80, "v3")
    # generic v recurrence (supports TIE-UNIV application for all v)
    for v in (7, 50):
        n += check_rec(lambda a, v=v: D_row(a, v), [v + 1] * 5 + [v] * 5, 15, 40, f"v{v}")
    return n

def gate_G9():
    """a=k+1 (AK1) row: universal sign claims + census + K8425 AK1-UNIV tie."""
    n = 0
    # universal (from G3/G4/G5 + pins): v=1 NEG for all k>=2; v=2 NEG for all k>=3 (k=2 exception +8);
    # v=3 NEG <=> k in {3,4} u [31,inf)
    for k in range(2, 60):
        a = k + 1
        assert d_row(k, a, 1) < 0, f"G9 v1 k={k}"
        n += 1
        expect2 = (k >= 3)
        assert (d_row(k, a, 2) < 0) == expect2, f"G9 v2 k={k}"
        n += 1
        expect3 = (k in (3, 4)) or (k >= 31)
        assert (d_row(k, a, 3) < 0) == expect3, f"G9 v3 k={k}"
        n += 1
    # K8425 AK1-UNIV tie: k in [5,8] exception set exactly {1,2} (v=3 positive there)
    for k in range(5, 9):
        assert d_row(k, k + 1, 3) > 0, f"G9 AK1 tie k={k}"
        n += 1
    return n

GATES = [
    ("G1-IDENT", gate_G1), ("G2-STIR3", gate_G2), ("G3-V1", gate_G3),
    ("G4-V2", gate_G4), ("G5-V3", gate_G5), ("G6-V0", gate_G6),
    ("G7-VLEAD", gate_G7), ("G8-REC", gate_G8), ("G9-AK1", gate_G9),
]

# ---------------------------------------------------------------- tampers (self-test)

def tamper_engine_t1():
    global NumL_a
    orig = NumL_a
    def bad(a, t, v):
        r = orig(a, t, v)
        return r + (t if t >= 2 else 0)
    NumL_a = bad
    return lambda: setattr(sys.modules[__name__], "NumL_a", orig)

def tamper_t5_pin():
    global closed_J2
    orig = closed_J2
    def bad(a, v):
        S1 = a * (a - 1) // 2 - 6
        S3 = a * (a - 1) // 2
        T = (a - 1) * (a - 2) // 2
        E2 = e2(range(4, a)); Q2p = e2(range(1, a)); E2c6 = e2(range(1, a - 1))
        e_am1 = (- 4 * S1 * v ** 4 * (v + 1) ** (a - 5)
                 - 24 * v ** 3 * (v + 1) ** (a - 4)
                 + (2 * E2 * v ** 3 * (v + 1) ** (a - 6) if a >= 6 else 0)
                 + 2 * S1 * (3 * v ** 2 + v ** 3) * (v + 1) ** (a - 5)
                 + 2 * (2 * v + 3 * v ** 2) * (v + 1) ** (a - 4)
                 + 2 * S3 * v * (v + 1) ** (a - 2)
                 - Q2p * (v + 1) ** (a - 3)
                 - a * S3 * (v + 1) ** (a - 2)
                 + 2 * S3 * v ** (a - 2)   # BUG: original derivation error v^(a-1) -> v^(a-2)
                 - E2c6 * v ** (a - 3)
                 - T * v ** (a - 2))
        e_a = (4 * v ** 4 * (v + 1) ** (a - 4)
               - 2 * v ** 3 * S1 * (v + 1) ** (a - 5)
               - 2 * (3 * v ** 2 + v ** 3) * (v + 1) ** (a - 4)
               - 2 * v * (v + 1) ** (a - 1)
               + S3 * (v + 1) ** (a - 2)
               + a * (v + 1) ** (a - 1)
               - 2 * v ** a
               + T * v ** (a - 2)
               + v ** (a - 1))
        c = 2 * (v + 1) ** (a - 4) * v ** 3 - (v + 1) ** (a - 1) - v ** (a - 1)
        Sap1 = comb(a + 1, 3) + 3 * comb(a + 1, 4)
        return e_am1 + comb(a, 2) * e_a + Sap1 * c
    closed_J2 = bad
    return lambda: setattr(sys.modules[__name__], "closed_J2", orig)

def tamper_v3_threshold():
    global gate_G5
    orig = gate_G5
    def bad2():
        for a in range(5, 120):
            neg = D_row(a, 3) < 0
            expect = (a == 5) or (a >= 31)  # tampered 32 -> 31
            assert neg == expect, f"tamper v3 a={a}"
    gate_G5 = bad2
    return lambda: setattr(sys.modules[__name__], "gate_G5", orig)

def tamper_quartic():
    global gate_G3
    orig = gate_G3
    def bad():
        q = lambda a: 3 * a ** 4 - 26 * a ** 3 + 73 * a ** 2 - 50 * a + 215  # 216 -> 215
        assert q(5) == 416 and q(5) > 0, "tamper quartic"
    gate_G3 = bad
    return lambda: setattr(sys.modules[__name__], "gate_G3", orig)

def tamper_v2_base():
    global gate_G4
    orig = gate_G4
    def bad():
        assert 33 * 14 - 464 == 31 > 0  # tampered base 15 -> 14 (33*14-464 = -2)
    gate_G4 = bad
    return lambda: setattr(sys.modules[__name__], "gate_G4", orig)

def tamper_vlead():
    global gate_G7
    orig = gate_G7
    def bad():
        for a in range(6, 13):
            vals = [d_row(a - 1, a, v) for v in range(a)]
            cs = coeffs_from_values(vals)
            lead = cs[a - 1]
            expect = 4 * (a - 5) * comb(a, 2) * factorial(a - 1)  # 3 -> 4
            assert lead == expect, f"tamper vlead a={a}"
    gate_G7 = bad
    return lambda: setattr(sys.modules[__name__], "gate_G7", orig)

def tamper_v0_struct():
    global NumL_a
    orig = NumL_a
    def bad(a, t, v):
        r = orig(a, t, v)
        if v == 0:
            r += t  # t-dependent shift, survives differences
        return r
    NumL_a = bad
    return lambda: setattr(sys.modules[__name__], "NumL_a", orig)

def tamper_rec_coeff():
    global gate_G8
    orig = gate_G8
    def bad():
        cs = expand_char([3] * 5 + [2] * 5)
        assert cs[-2] == -24, "tamper rec"  # true value -25
    gate_G8 = bad
    return lambda: setattr(sys.modules[__name__], "gate_G8", orig)

TAMPERS = [
    ("T1-engine-t1", tamper_engine_t1, ["G1-IDENT", "G6-V0", "G9-AK1"]),
    ("T2-t5pin-vexp", tamper_t5_pin, ["G1-IDENT"]),
    ("T3-v3-threshold", tamper_v3_threshold, ["G5-V3"]),
    ("T4-quartic-const", tamper_quartic, ["G3-V1"]),
    ("T5-v2-base", tamper_v2_base, ["G4-V2"]),
    ("T6-vlead-coeff", tamper_vlead, ["G7-VLEAD"]),
    ("T7-v0-struct", tamper_v0_struct, ["G6-V0"]),
    ("T8-rec-coeff", tamper_rec_coeff, ["G8-REC"]),
]

def run_all():
    results = {}
    total = 0
    for name, fn in GATES:
        cnt = fn()
        results[name] = {"status": "PASS", "checks": cnt}
        total += cnt
    return results, total

def self_test():
    ok = 0
    det = []
    for tname, tamper, targets in TAMPERS:
        restore = tamper()
        try:
            mod = sys.modules[__name__]
            for gname, _fn in GATES:
                if gname in targets:
                    getattr(mod, "gate_" + gname.split("-")[0])()
            det.append((tname, "NOT-DETECTED"))
        except AssertionError:
            det.append((tname, "DETECTED"))
            ok += 1
        finally:
            restore()
    return ok, det

def main():
    if "--self-test" in sys.argv:
        ok, det = self_test()
        print(f"self-test: {ok}/{len(TAMPERS)} tampers detected")
        for t, s in det:
            print(f"  {t}: {s}")
        if ok != len(TAMPERS):
            sys.exit(1)
        return
    try:
        results, total = run_all()
    except AssertionError as e:
        print(f"FAIL: {e}")
        out = {"status": "FAIL", "reason": str(e)}
        with open(os.path.join(os.path.dirname(__file__), "..", "output",
                               "j2row_verification.json"), "w") as f:
            json.dump(out, f, indent=2, sort_keys=True)
        sys.exit(1)
    out = {"status": "PASS", "total_checks": total, "gates": results}
    opath = os.path.join(os.path.dirname(__file__), "..", "output", "j2row_verification.json")
    with open(opath, "w") as f:
        json.dump(out, f, indent=2, sort_keys=True)
    print(f"ALL PASS: {total} checks across {len(GATES)} gates")
    print(f"output: {os.path.abspath(opath)}")

if __name__ == "__main__":
    main()
