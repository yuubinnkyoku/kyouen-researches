#!/usr/bin/env python3
"""K8434 kit: Lemma STIR-TOP5 + Theorem J4-ROW-CLOSED (J4-BIVAR) + LEADFLIP-J4
+ J4-SIGN + LEADFLIP-J5 (4th data point of the general c_j = 2^j*j! pattern).

Bivariate two-base closed form of the j=4 slice (k=a-3 row) of the t=0 column
d_k(0)|(a,v) of the CAPS cross-divisor problem, normalized
D_j4(a,v) = d_{a-3}(0)|(a,v)/(a-3)!, its complete sign theory, and the
j=5 lead-coefficient confirmation of the LEADFLIP general conjecture.

Claims verified (see research/knowledge/items/K8434-caps-m4row-j4row.md):
  G1-IDENT    bivariate form vs engine (dense + sparse grid)
  G2-PIN      per-v 18-unknown collapses re-solved for v in [1,12] match bivariate
  G3-STIR5    Lemma STIR-TOP5: S(n,n-4) = C(n,5)+25C(n,6)+105C(n,7)+105C(n,8)
              vs direct Stirling triangle, and the 5-coefficient reduction
              applied to test polynomials
  G4-LEADFLIP p4_8(v) = (v^4/384)(v^3-3v^2-3v-1), q4_8(v) = -(v-1)^4/384;
              c_j pattern 8, 48, 384 = 2^j*j! for j=2,3,4
  G5-SIGN     complete sign map with machine certificates:
              v=1: D=0 at a=5, D>0 on [6,17), D<0 iff a>=17;
              v=2: D<0 iff a>=27 (K8401 A_4(v=2)=27 tie);
              v=3: D<0 iff a>=67 (K8401 A_4(v=3)=67 tie);
              v in [4,25]: D>0 for ALL a>=5 (empty negative set)
  G6-J5LEAD   j=5 slice (k=a-4): S(n,n-5) = C(n,6)+56C(n,7)+490C(n,8)
              +1260C(n,9)+945C(n,10) vs triangle; per-v 22-unknown pin for
              v in [1,8] gives p5_10(v) = (v^5/3840)f(v), q5_10(v) = -(v-1)^5/3840
              (c_5 = 3840 = 2^5*5!, 4th point of LEADFLIP-GEN)
  G7-V0       v=0: identically zero

stdlib only, exact arithmetic (int/Fraction), deterministic, fail-closed.
Usage: verify_j4row.py            normal run (writes ../output/j4row_verification.json)
       verify_j4row.py --self-test  tamper detection check (all tampers must be caught)
"""
import json
import sys
import os
from fractions import Fraction
from math import comb, factorial

# ---------------------------------------------------------------- engine (K8406..K8432-identical)

def prodr(seq):
    r = 1
    for x in seq:
        r *= x
    return r

def NumL_a(a, t, v):
    """NumL(a,t,v) integer engine (identical to K8406/K8425/K8427/K8429/K8430/K8432 kits)."""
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

def Dj4_engine(a, v):
    """Normalized j=4 row value: d_{a-3}(0)|(a,v) / (a-3)!."""
    return Fraction(d_row(a - 3, a, v), factorial(a - 3))

def Dj5_engine(a, v):
    """Normalized j=5 row value: d_{a-4}(0)|(a,v) / (a-4)!."""
    return Fraction(d_row(a - 4, a, v), factorial(a - 4))

# ---------------------------------------------------------------- bivariate form (J4-BIVAR)
# D_j4(a,v) = (v+1)^(a-8) P4(a,v) + v^(a-5) Q4(a,v)
# P4 = sum_i p4_i(v) a^i (i=0..8), Q4 = sum_i q4_i(v) a^i
# p4_i(v) = sum_j P4C[i][j] v^j (j=0..8), q4_i(v) = sum_j Q4C[i][j] v^j (j=0..5)

P4C = [
    [(0, 1), (120, 1), (-164, 1), (220, 1), (-392, 1), (-354, 1), (-60, 1), (0, 1), (0, 1)],
    [(0, 1), (-523, 10), (3239, 60), (8897, 60), (32167, 120), (54409, 120), (17419, 120), (259, 120), (-3, 2)],
    [(0, 1), (17, 4), (245, 72), (-8197, 72), (-44137, 288), (-68723, 288), (-39503, 288), (-2171, 288), (4, 1)],
    [(0, 1), (1, 4), (3, 8), (29, 1), (7835, 96), (3035, 32), (7009, 96), (319, 32), (-97, 24)],
    [(0, 1), (-1, 4), (-169, 72), (-1469, 144), (-36643, 1152), (-46649, 1152), (-31913, 1152), (-7205, 1152), (47, 24)],
    [(0, 1), (1, 20), (77, 120), (767, 240), (697, 80), (3127, 240), (1957, 240), (113, 60), (-11, 24)],
    [(0, 1), (0, 1), (-1, 18), (-65, 144), (-827, 576), (-1369, 576), (-937, 576), (-121, 576), (1, 24)],
    [(0, 1), (0, 1), (0, 1), (1, 48), (11, 96), (7, 32), (17, 96), (-1, 96), (0, 1)],
    [(0, 1), (0, 1), (0, 1), (0, 1), (-1, 384), (-1, 128), (-1, 128), (1, 384), (0, 1)],
]
P4C = [[Fraction(n, d) for n, d in row] for row in P4C]

Q4C = [
    [(-1, 1), (2, 1), (1, 1), (-2, 1), (0, 1), (0, 1)],
    [(183, 40), (-29, 3), (-2, 3), (43, 6), (-349, 120), (3, 2)],
    [(-2497, 288), (157, 8), (-749, 144), (-253, 24), (2531, 288), (-4, 1)],
    [(853, 96), (-523, 24), (183, 16), (89, 12), (-959, 96), (97, 24)],
    [(-6211, 1152), (1387, 96), (-6149, 576), (-157, 96), (6005, 1152), (-47, 24)],
    [(159, 80), (-281, 48), (263, 48), (-15, 16), (-17, 15), (11, 24)],
    [(-251, 576), (17, 12), (-463, 288), (2, 3), (1, 576), (-1, 24)],
    [(5, 96), (-3, 16), (1, 4), (-7, 48), (1, 32), (0, 1)],
    [(-1, 384), (1, 96), (-1, 64), (1, 96), (-1, 384), (0, 1)],
]
Q4C = [[Fraction(n, d) for n, d in row] for row in Q4C]

def ev(cs, x):
    r = Fraction(0)
    for co in reversed(cs):
        r = r * x + co
    return r

def per_v(v):
    P = [ev(P4C[i], v) for i in range(9)]
    Q = [ev(Q4C[i], v) for i in range(9)]
    return P, Q

def Dj4(a, v):
    P, Q = per_v(v)
    return Fraction(v + 1) ** (a - 8) * ev(P, a) + Fraction(v) ** (a - 5) * ev(Q, a)

def Sj4(a, v):
    """sign carrier: D = (v+1)^(a-8) * S, S = P4 + (v/(v+1))^(a-5) (v+1)^3 Q4."""
    P, Q = per_v(v)
    return ev(P, a) + Fraction(v, v + 1) ** (a - 5) * Fraction((v + 1) ** 3) * ev(Q, a)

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
                f = A[r][c]
                A[r] = [x - f * y for x, y in zip(A[r], A[c])]
    return [A[i][n] for i in range(n)]

A0 = 1000

# ---------------------------------------------------------------- gates

def gate_G1():
    n = 0
    bad = 0
    for v in range(0, 13):
        for a in range(5, 24):
            n += 1
            if Dj4(a, v) != Dj4_engine(a, v):
                bad += 1
    assert bad == 0, f"G1 dense grid mismatches: {bad}"
    for a, v in ((5, 13), (6, 13), (23, 13), (24, 7), (30, 4), (40, 25), (17, 30), (12, 60)):
        n += 1
        assert Dj4(a, v) == Dj4_engine(a, v), f"G1 sparse mismatch a={a} v={v}"
    return n

def gate_G2():
    pts = list(range(5, 23))
    n = 0
    for v in range(1, 13):
        rows = [[Fraction(v + 1) ** (a - 8) * a ** i for i in range(9)]
                + [Fraction(v) ** (a - 5) * a ** i for i in range(9)] for a in pts]
        rhs = [Dj4_engine(a, v) for a in pts]
        sol = solve_lin(rows, rhs)
        assert sol is not None, f"G2 singular v={v}"
        Pv, Qv = per_v(v)
        for i in range(9):
            assert sol[i] == Pv[i], f"G2 pin P mismatch v={v} i={i}: {sol[i]} vs {Pv[i]}"
            assert sol[9 + i] == Qv[i], f"G2 pin Q mismatch v={v} i={i}: {sol[9+i]} vs {Qv[i]}"
            n += 2
    return n

def stir2_triangle(N):
    tri = {0: [1]}
    for n in range(1, N + 1):
        prev = tri[n - 1]
        tri[n] = [0] + [k * prev[k] + prev[k - 1] for k in range(1, n)] + [1]
    return tri

def gate_G3():
    n = 0
    tri = stir2_triangle(20)
    for n_ in range(5, 20):
        n += 1
        lhs = tri[n_][n_ - 4]
        rhs = comb(n_, 5) + 25 * comb(n_, 6) + 105 * comb(n_, 7) + 105 * comb(n_, 8)
        assert lhs == rhs, f"G3 S(n,n-4) FAIL n={n_}: {lhs} vs {rhs}"
    # STIR-TOP5 reduction applied to test polynomials:
    # Delta^(a-3) P(0) = (a-3)! * ([t^{a-3}]P + C(a-2,2)[t^{a-2}]P + (C(a-1,3)+3C(a-1,4))[t^{a-1}]P
    #   + (C(a,4)+10C(a,5)+15C(a,6))[t^a]P + (C(a+1,5)+25C(a+1,6)+105C(a+1,7)+105C(a+1,8))[t^{a+1}]P)
    for a_ in (5, 6, 7, 9, 12):
        for coefs in ([1], [0, 1], [0, 0, 0, 0, 0, 0, 1], [3, -5, 7, 11, -13, 17, -19, 23]):
            # test poly P(t) = sum coefs[i] t^i, degree must be <= a+1 (STIR-TOP5 domain)
            coefs = coefs[:a_ + 2]
            def Pfun(t):
                return sum(c * t ** i for i, c in enumerate(coefs))
            lhs = sum((-1) ** (a_ - 3 - j) * comb(a_ - 3, j) * Pfun(j) for j in range(a_ - 2))
            k = a_ - 3
            lhs = sum((-1) ** (k - j) * comb(k, j) * Pfun(j) for j in range(k + 1))
            def coef(i):
                return coefs[i] if i < len(coefs) else 0
            S1 = comb(a_ - 2, 2)
            S2 = comb(a_ - 1, 3) + 3 * comb(a_ - 1, 4)
            S3 = comb(a_, 4) + 10 * comb(a_, 5) + 15 * comb(a_, 6)
            S4 = comb(a_ + 1, 5) + 25 * comb(a_ + 1, 6) + 105 * comb(a_ + 1, 7) + 105 * comb(a_ + 1, 8)
            rhs = factorial(a_ - 3) * (coef(a_ - 3) + S1 * coef(a_ - 2) + S2 * coef(a_ - 1)
                                        + S3 * coef(a_) + S4 * coef(a_ + 1))
            n += 1
            assert lhs == rhs, f"G3 STIR-TOP5 reduction FAIL a={a_} coefs={coefs}"
    return n

def gate_G4():
    n = 0
    f = lambda x: x ** 3 - 3 * x ** 2 - 3 * x - 1
    for v in range(0, 30):
        P, Q = per_v(v)
        n += 2
        assert P[8] == Fraction(v ** 4 * f(v), 384), f"G4 p4_8 FAIL v={v}: {P[8]}"
        assert Q[8] == Fraction(-(v - 1) ** 4, 384), f"G4 q4_8 FAIL v={v}: {Q[8]}"
    # c_j pattern: j=2 -> 8, j=3 -> 48, j=4 -> 384 = 2^j * j!
    for j, cj in ((2, 8), (3, 48), (4, 384)):
        n += 1
        assert 2 ** j * factorial(j) == cj, f"G4 c_j pattern FAIL j={j}"
    return n

def gate_G5():
    n = 0
    # v <= 3: eventual negative with thresholds 17 (v=1, D(5,1)=0), 27, 67
    for v, Athr in ((1, 17), (2, 27), (3, 67)):
        P, Q = per_v(v)
        p8 = P[8]
        assert p8 < 0, f"G5 v={v}: p4_8 must be negative"
        s_i = sum(abs(P[i]) / Fraction(A0) ** (8 - i) for i in range(8))
        assert s_i <= abs(p8) / 2, f"G5 (i') FAIL v={v}"
        Cv = sum(abs(q) for q in Q)
        lhs = Fraction(v, v + 1) ** (A0 - 5) * Fraction((v + 1) ** 3) * Cv
        assert lhs <= abs(p8) / 4, f"G5 (iii') FAIL v={v}"
        n += 2
        for a in range(Athr, A0):
            n += 1
            assert Sj4(a, v) < 0, f"G5 expected negative v={v} a={a}"
        for a in range(5, Athr):
            n += 1
            if v == 1 and a == 5:
                assert Dj4(5, 1) == 0, "G5 v=1 a=5 must be exactly 0"
                continue
            assert Sj4(a, v) > 0, f"G5 expected positive v={v} a={a}"
    # v in [4,25]: all positive
    for v in range(4, 26):
        P, Q = per_v(v)
        p8 = P[8]
        assert p8 > 0, f"G5 v={v}: p4_8 must be positive"
        s_i = sum(abs(P[i]) / Fraction(A0) ** (8 - i) for i in range(8))
        assert s_i <= p8 / 2, f"G5 (i) FAIL v={v}"
        Cv = sum(abs(q) for q in Q)
        lhs = Fraction(v, v + 1) ** (A0 - 5) * Fraction((v + 1) ** 3) * Cv
        assert lhs <= p8 / 4, f"G5 (iii) FAIL v={v}"
        n += 2
        for a in range(5, A0):
            n += 1
            assert Sj4(a, v) > 0, f"G5 expected positive v={v} a={a}"
    return n

def gate_G6():
    """j=5 slice (k=a-4): S(n,n-5) formula + lead coefficients via 22-unknown pin."""
    n = 0
    tri = stir2_triangle(16)
    for n_ in range(6, 16):
        n += 1
        lhs = tri[n_][n_ - 5]
        rhs = (comb(n_, 6) + 56 * comb(n_, 7) + 490 * comb(n_, 8)
                + 1260 * comb(n_, 9) + 945 * comb(n_, 10))
        assert lhs == rhs, f"G6 S(n,n-5) FAIL n={n_}: {lhs} vs {rhs}"
    # per-v 22-unknown pin: D_j5(a,v) = (v+1)^(a-9) P5(a,v) + v^(a-6) Q5(a,v),
    # P5, Q5 degree 10 in a. Solve for v in [1,8], extract leads.
    f = lambda x: x ** 3 - 3 * x ** 2 - 3 * x - 1
    pts = list(range(5, 27))
    for v in range(1, 9):
        rows = [[Fraction(v + 1) ** (a - 9) * a ** i for i in range(11)]
                + [Fraction(v) ** (a - 6) * a ** i for i in range(11)] for a in pts]
        rhs = [Dj5_engine(a, v) for a in pts]
        sol = solve_lin(rows, rhs)
        assert sol is not None, f"G6 singular pin v={v}"
        n += 2
        assert sol[10] == Fraction(v ** 5 * f(v), 3840), \
            f"G6 p5_10 FAIL v={v}: {sol[10]}"
        assert sol[21] == Fraction(-(v - 1) ** 5, 3840), \
            f"G6 q5_10 FAIL v={v}: {sol[21]}"
        # pin consistency: solved collapse must reproduce engine on held-out points
        for a in (27, 28, 29):
            n += 1
            val = (Fraction(v + 1) ** (a - 9) * ev(sol[0:11], a)
                   + Fraction(v) ** (a - 6) * ev(sol[11:22], a))
            assert val == Dj5_engine(a, v), f"G6 held-out FAIL v={v} a={a}"
    # c_5 pattern point
    n += 1
    assert 2 ** 5 * factorial(5) == 3840, "G6 c_5 pattern FAIL"
    return n

def gate_G7():
    n = 0
    for a in range(5, 27):
        n += 1
        assert Dj4(a, 0) == 0, f"G7 v=0 nonzero at a={a}"
        assert Dj4_engine(a, 0) == 0, f"G7 engine v=0 nonzero at a={a}"
    return n

GATES = [
    ("G1-IDENT", "gate_G1"),
    ("G2-PIN", "gate_G2"),
    ("G3-STIR5", "gate_G3"),
    ("G4-LEADFLIP", "gate_G4"),
    ("G5-SIGN", "gate_G5"),
    ("G6-J5LEAD", "gate_G6"),
    ("G7-V0", "gate_G7"),
]

# ---------------------------------------------------------------- tampers (self-test)

def tamper_p8_lead():
    P4C[8][7] = Fraction(1, 385)  # v^7 lead of p4_8

def tamper_p1_v8():
    P4C[1][8] = Fraction(-3, 2) + Fraction(1, 7)  # v^8 lead of p4_1

def tamper_q8():
    Q4C[8][0] = Fraction(1, 384)  # sign flip of -(v-1)^4/384 constant term

def tamper_stir():
    orig = gate_G3
    def broken():
        tri = stir2_triangle(20)
        for n_ in range(5, 20):
            lhs = tri[n_][n_ - 4]
            rhs = comb(n_, 5) + 25 * comb(n_, 6) + 105 * comb(n_, 7) + 106 * comb(n_, 8)
            assert lhs == rhs, f"corrupt S(n,n-4) must fail n={n_}"
        return orig()
    globals()['gate_G3'] = broken

def tamper_threshold_v2():
    orig = gate_G5
    def broken():
        for v, Athr in ((2, 26),):
            P, Q = per_v(v)
            p8 = P[8]
            for a in range(Athr, 200):
                s = Sj4(a, v)
                assert s < 0, f"threshold 26 must fail at a={a}"
        return orig()
    globals()['gate_G5'] = broken

def tamper_engine():
    orig = NumL_a
    def broken(a, t, v):
        return orig(a, t, v) + prodr(t * v - i for i in range(0, a))  # t5 term doubled
    globals()['NumL_a'] = broken

def tamper_A0():
    global A0
    A0 = 100  # certificate threshold dropped: (i')/(iii') fail

def tamper_j5lead():
    orig = gate_G6
    def broken():
        f = lambda x: x ** 3 - 3 * x ** 2 - 3 * x - 1
        pts = list(range(5, 27))
        v = 2
        rows = [[Fraction(v + 1) ** (a - 9) * a ** i for i in range(11)]
                + [Fraction(v) ** (a - 6) * a ** i for i in range(11)] for a in pts]
        rhs = [Dj5_engine(a, v) for a in pts]
        sol = solve_lin(rows, rhs)
        # claim c_5 = 3841 instead of 3840
        assert sol[10] == Fraction(v ** 5 * f(v), 3841), "c_5=3841 must fail"
        return orig()
    globals()['gate_G6'] = broken

TAMPERS = [
    ("p8-lead", tamper_p8_lead),
    ("p1-v8", tamper_p1_v8),
    ("q8-sign", tamper_q8),
    ("stir-105to106", tamper_stir),
    ("threshold-v2-27to26", tamper_threshold_v2),
    ("engine-t5", tamper_engine),
    ("A0-1000to100", tamper_A0),
    ("j5lead-3840to3841", tamper_j5lead),
]

# ---------------------------------------------------------------- runner

def run_all():
    total = 0
    results = {}
    for name, fname in GATES:
        n = globals()[fname]()
        results[name] = {"pass": True, "checks": n}
        total += n
    return results, total

def self_test():
    run_all()  # sanity: untampered must pass
    caught = 0
    for tname, tfn in TAMPERS:
        saved_p = [row[:] for row in P4C]
        saved_q = [row[:] for row in Q4C]
        saved = dict(globals())
        tfn()
        try:
            run_all()
            print(f"TAMPER NOT CAUGHT: {tname}")
        except AssertionError:
            caught += 1
        finally:
            globals().clear()
            globals().update(saved)
            P4C[:] = saved_p
            Q4C[:] = saved_q
    print(f"self-test: {caught}/{len(TAMPERS)} tampers caught")
    return caught == len(TAMPERS)

def main():
    if "--self-test" in sys.argv:
        ok = self_test()
        sys.exit(0 if ok else 1)
    results, total = run_all()
    out = {
        "all_pass": True,
        "gates": {k: {"checks": v["checks"], "pass": True} for k, v in results.items()},
        "kit": "K8434-caps-m4row-j4row",
        "total_checks": total,
    }
    outdir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "output")
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "j4row_verification.json"), "w") as f:
        json.dump(out, f, indent=2)
    print(json.dumps(out, indent=2))

if __name__ == "__main__":
    main()
