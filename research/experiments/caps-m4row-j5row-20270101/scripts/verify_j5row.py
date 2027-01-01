#!/usr/bin/env python3
"""K8435 kit: Lemma STIR-TOP6 + Theorem J5-ROW-CLOSED (J5-BIVAR) + LEADFLIP-J5
+ J5-SIGN + Corollary A5-ZERO (structural zero of the k=1 row at a=5).

Bivariate two-base closed form of the j=5 slice (k=a-4 row) of the t=0 column
d_k(0)|(a,v) of the CAPS cross-divisor problem, normalized
D_j5(a,v) = d_{a-4}(0)|(a,v)/(a-4)!, and its complete sign theory.

Claims verified (see research/knowledge/items/K8435-caps-m4row-j5row.md):
  G1-IDENT    bivariate form vs engine (dense grid; v=0 needs a>=6)
  G2-PIN      per-v 22-unknown collapses re-solved for v in [1,12] match bivariate
  G3-STIR6    Lemma STIR-TOP6: S(n,n-5) = C(n,6)+56C(n,7)+490C(n,8)
              +1260C(n,9)+945C(n,10) vs direct Stirling triangle, and the
              6-coefficient reduction applied to test polynomials
  G4-LEADFLIP p5_10(v) = (v^5/3840)(v^3-3v^2-3v-1), q5_10(v) = -(v-1)^5/3840;
              c_j pattern 8, 48, 384, 3840 = 2^j*j! for j=2..5 (5th data point
              of Conjecture LEADFLIP-GEN, now with full certificates)
  G5-SIGN     complete sign map with machine certificates (A0=2000):
              v=1: D=0 at a in {5,6,7}, D>0 on [8,22), D<0 iff a>=22;
              v=2: D=0 at a=5, D<0 iff a>=35 (K8401 A_5(v=2)=35 tie);
              v=3: D=0 at a=5, D<0 iff a>=85 (K8401 A_5(v=3)=85 tie);
              v in [4,25]: D=0 at a=5, D>0 for ALL a>=6
  G6-V0       v=0: identically zero (a >= 6)
  G7-A5ZERO   a=5 (k=1): d_1(0)|(5,v) = NumL(5,1,v) = 0 for ALL v
              (structural zero: hand proof 4(v-3)-2v+4-2(v-4)=0 in the
              v(v-1)(v-2)(v-3) factored form)

stdlib only, exact arithmetic (int/Fraction), deterministic, fail-closed.
Usage: verify_j5row.py            normal run (writes ../output/j5row_verification.json)
       verify_j5row.py --self-test  tamper detection check (all tampers must be caught)
"""
import json
import sys
import os
from fractions import Fraction
from math import comb, factorial

# ---------------------------------------------------------------- engine (K8406..K8434-identical)

def prodr(seq):
    r = 1
    for x in seq:
        r *= x
    return r

def NumL_a(a, t, v):
    """NumL(a,t,v) integer engine (identical to all previous kits)."""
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

def Dj5_engine(a, v):
    """Normalized j=5 row value: d_{a-4}(0)|(a,v) / (a-4)!."""
    return Fraction(d_row(a - 4, a, v), factorial(a - 4))

# ---------------------------------------------------------------- bivariate form (J5-BIVAR)
# D_j5(a,v) = (v+1)^(a-9) P5(a,v) + v^(a-6) Q5(a,v)
# P5 = sum_i p5_i(v) a^i (i=0..10), Q5 = sum_i q5_i(v) a^i
# p5_i(v) = sum_j P5C[i][j] v^j (j=0..9), q5_i(v) = sum_j Q5C[i][j] v^j (j=0..6)

P5C = [
    [Fraction(0,1), Fraction(672,1), Fraction(-568,1), Fraction(1608,1), Fraction(-898,1), Fraction(-3024,1), Fraction(-1390,1), Fraction(-180,1), Fraction(0,1), Fraction(0,1)],
    [Fraction(0,1), Fraction(-2204,5), Fraction(181,3), Fraction(829,3), Fraction(4709,4), Fraction(74821,20), Fraction(51347,20), Fraction(5209,10), Fraction(34,15), Fraction(-251,60)],
    [Fraction(0,1), Fraction(1273,15), Fraction(1171,12), Fraction(-53329,90), Fraction(-782659,720), Fraction(-86091,40), Fraction(-183221,90), Fraction(-50417,80), Fraction(-9007,720), Fraction(1837,144)],
    [Fraction(0,1), Fraction(-7,2), Fraction(-8269,360), Fraction(132739,720), Fraction(70837,120), Fraction(2643809,2880), Fraction(317547,320), Fraction(1271263,2880), Fraction(69043,2880), Fraction(-757,48)],
    [Fraction(0,1), Fraction(-5,6), Fraction(-143,24), Fraction(-14635,288), Fraction(-41489,192), Fraction(-211861,576), Fraction(-220201,576), Fraction(-60163,288), Fraction(-401,18), Fraction(5971,576)],
    [Fraction(0,1), Fraction(3,10), Fraction(259,72), Fraction(2645,144), Fraction(18427,288), Fraction(1438039,11520), Fraction(494791,3840), Fraction(277739,3840), Fraction(130253,11520), Fraction(-473,120)],
    [Fraction(0,1), Fraction(-1,30), Fraction(-5,8), Fraction(-371,90), Fraction(-6839,480), Fraction(-345539,11520), Fraction(-389273,11520), Fraction(-213073,11520), Fraction(-36821,11520), Fraction(251,288)],
    [Fraction(0,1), Fraction(0,1), Fraction(7,180), Fraction(79,180), Fraction(88,45), Fraction(26567,5760), Fraction(11383,1920), Fraction(6403,1920), Fraction(2629,5760), Fraction(-5,48)],
    [Fraction(0,1), Fraction(0,1), Fraction(0,1), Fraction(-5,288), Fraction(-79,576), Fraction(-479,1152), Fraction(-721,1152), Fraction(-451,1152), Fraction(-19,1152), Fraction(1,192)],
    [Fraction(0,1), Fraction(0,1), Fraction(0,1), Fraction(0,1), Fraction(1,288), Fraction(43,2304), Fraction(9,256), Fraction(61,2304), Fraction(-7,2304), Fraction(0,1)],
    [Fraction(0,1), Fraction(0,1), Fraction(0,1), Fraction(0,1), Fraction(0,1), Fraction(-1,3840), Fraction(-1,1280), Fraction(-1,1280), Fraction(1,3840), Fraction(0,1)],
]
Q5C = [
    [Fraction(1,1), Fraction(-5,1), Fraction(5,1), Fraction(5,1), Fraction(-6,1), Fraction(0,1), Fraction(0,1)],
    [Fraction(-223,40), Fraction(211,8), Fraction(-587,20), Fraction(-71,6), Fraction(2969,120), Fraction(-205,24), Fraction(251,60)],
    [Fraction(19043,1440), Fraction(-86203,1440), Fraction(2635,36), Fraction(203,144), Fraction(-64457,1440), Fraction(42557,1440), Fraction(-1837,144)],
    [Fraction(-50573,2880), Fraction(221933,2880), Fraction(-29425,288), Fraction(6799,288), Fraction(42761,960), Fraction(-39601,960), Fraction(757,48)],
    [Fraction(1851,128), Fraction(-71875,1152), Fraction(25531,288), Fraction(-20645,576), Fraction(-28169,1152), Fraction(34493,1152), Fraction(-5971,576)],
    [Fraction(-29687,3840), Fraction(76609,2304), Fraction(-96403,1920), Fraction(31169,1152), Fraction(21997,3840), Fraction(-27731,2304), Fraction(473,120)],
    [Fraction(3487,1280), Fraction(-136291,11520), Fraction(21787,1152), Fraction(-14311,1152), Fraction(11011,11520), Fraction(29177,11520), Fraction(-251,288)],
    [Fraction(-401,640), Fraction(16009,5760), Fraction(-301,64), Fraction(2077,576), Fraction(-629,640), Fraction(-1019,5760), Fraction(5,48)],
    [Fraction(13,144), Fraction(-119,288), Fraction(427,576), Fraction(-185,288), Fraction(37,144), Fraction(-1,36), Fraction(-1,192)],
    [Fraction(-17,2304), Fraction(9,256), Fraction(-77,1152), Fraction(73,1152), Fraction(-23,768), Fraction(13,2304), Fraction(0,1)],
    [Fraction(1,3840), Fraction(-1,768), Fraction(1,384), Fraction(-1,384), Fraction(1,768), Fraction(-1,3840), Fraction(0,1)],
]

def ev(cs, x):
    r = Fraction(0)
    for co in reversed(cs):
        r = r * x + co
    return r

def per_v(v):
    P = [ev(P5C[i], v) for i in range(11)]
    Q = [ev(Q5C[i], v) for i in range(11)]
    return P, Q

def Dj5(a, v):
    P, Q = per_v(v)
    return Fraction(v + 1) ** (a - 9) * ev(P, a) + Fraction(v) ** (a - 6) * ev(Q, a)

def Sj5(a, v):
    """sign carrier: D = (v+1)^(a-9) * S, S = P5 + (v/(v+1))^(a-6) (v+1)^3 Q5."""
    P, Q = per_v(v)
    return ev(P, a) + Fraction(v, v + 1) ** (a - 6) * Fraction((v + 1) ** 3) * ev(Q, a)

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

A0 = 2000

# ---------------------------------------------------------------- gates

def gate_G1():
    n = 0
    bad = 0
    for v in range(1, 13):
        for a in range(5, 24):
            n += 1
            if Dj5(a, v) != Dj5_engine(a, v):
                bad += 1
    for a in range(6, 24):
        n += 1
        if Dj5(a, 0) != Dj5_engine(a, 0):
            bad += 1
    assert bad == 0, f"G1 grid mismatches: {bad}"
    for a, v in ((24, 13), (30, 7), (40, 25), (17, 30), (12, 60), (50, 4)):
        n += 1
        assert Dj5(a, v) == Dj5_engine(a, v), f"G1 sparse mismatch a={a} v={v}"
    return n

def gate_G2():
    pts = list(range(5, 27))
    n = 0
    for v in range(1, 13):
        rows = [[Fraction(v + 1) ** (a - 9) * a ** i for i in range(11)]
                + [Fraction(v) ** (a - 6) * a ** i for i in range(11)] for a in pts]
        rhs = [Dj5_engine(a, v) for a in pts]
        sol = solve_lin(rows, rhs)
        assert sol is not None, f"G2 singular v={v}"
        Pv, Qv = per_v(v)
        for i in range(11):
            assert sol[i] == Pv[i], f"G2 pin P mismatch v={v} i={i}"
            assert sol[11 + i] == Qv[i], f"G2 pin Q mismatch v={v} i={i}"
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
    tri = stir2_triangle(16)
    for n_ in range(6, 16):
        n += 1
        lhs = tri[n_][n_ - 5]
        rhs = (comb(n_, 6) + 56 * comb(n_, 7) + 490 * comb(n_, 8)
                + 1260 * comb(n_, 9) + 945 * comb(n_, 10))
        assert lhs == rhs, f"G3 S(n,n-5) FAIL n={n_}: {lhs} vs {rhs}"
    # STIR-TOP6 reduction on test polynomials (degree <= a+1)
    for a_ in (6, 7, 9, 12):
        for coefs in ([1], [0, 1], [0, 0, 0, 0, 0, 0, 1], [3, -5, 7, 11, -13, 17, -19, 23]):
            coefs = coefs[:a_ + 2]
            def Pfun(t):
                return sum(c * t ** i for i, c in enumerate(coefs))
            k = a_ - 4
            lhs = sum((-1) ** (k - j) * comb(k, j) * Pfun(j) for j in range(k + 1))
            def coef(i):
                return coefs[i] if i < len(coefs) else 0
            S1 = comb(a_ - 3, 2)
            S2 = comb(a_ - 2, 3) + 3 * comb(a_ - 2, 4)
            S3 = comb(a_ - 1, 4) + 10 * comb(a_ - 1, 5) + 15 * comb(a_ - 1, 6)
            S4 = comb(a_, 5) + 25 * comb(a_, 6) + 105 * comb(a_, 7) + 105 * comb(a_, 8)
            S5 = (comb(a_ + 1, 6) + 56 * comb(a_ + 1, 7) + 490 * comb(a_ + 1, 8)
                    + 1260 * comb(a_ + 1, 9) + 945 * comb(a_ + 1, 10))
            rhs = factorial(a_ - 4) * (coef(a_ - 4) + S1 * coef(a_ - 3) + S2 * coef(a_ - 2)
                                        + S3 * coef(a_ - 1) + S4 * coef(a_) + S5 * coef(a_ + 1))
            n += 1
            assert lhs == rhs, f"G3 STIR-TOP6 reduction FAIL a={a_} coefs={coefs}"
    return n

def gate_G4():
    n = 0
    f = lambda x: x ** 3 - 3 * x ** 2 - 3 * x - 1
    for v in range(0, 30):
        P, Q = per_v(v)
        n += 2
        assert P[10] == Fraction(v ** 5 * f(v), 3840), f"G4 p5_10 FAIL v={v}: {P[10]}"
        assert Q[10] == Fraction(-(v - 1) ** 5, 3840), f"G4 q5_10 FAIL v={v}: {Q[10]}"
    for j, cj in ((2, 8), (3, 48), (4, 384), (5, 3840)):
        n += 1
        assert 2 ** j * factorial(j) == cj, f"G4 c_j pattern FAIL j={j}"
    return n

def gate_G5():
    n = 0
    for v, Athr in ((1, 22), (2, 35), (3, 85)):
        P, Q = per_v(v)
        p10 = P[10]
        assert p10 < 0, f"G5 v={v}: p5_10 must be negative"
        s_i = sum(abs(P[i]) / Fraction(A0) ** (10 - i) for i in range(10))
        assert s_i <= abs(p10) / 2, f"G5 (i') FAIL v={v}"
        Cv = sum(abs(q) for q in Q)
        lhs = Fraction(v, v + 1) ** (A0 - 6) * Fraction((v + 1) ** 3) * Cv
        assert lhs <= abs(p10) / 4, f"G5 (iii') FAIL v={v}"
        n += 2
        for a in range(Athr, A0):
            n += 1
            assert Sj5(a, v) < 0, f"G5 expected negative v={v} a={a}"
        zeros = {5, 6, 7} if v == 1 else {5}
        for a in range(5, Athr):
            n += 1
            if a in zeros:
                assert Dj5(a, v) == 0, f"G5 v={v} a={a} must be exactly 0"
                continue
            assert Sj5(a, v) > 0, f"G5 expected positive v={v} a={a}"
    for v in range(4, 26):
        P, Q = per_v(v)
        p10 = P[10]
        assert p10 > 0, f"G5 v={v}: p5_10 must be positive"
        s_i = sum(abs(P[i]) / Fraction(A0) ** (10 - i) for i in range(10))
        assert s_i <= p10 / 2, f"G5 (i) FAIL v={v}"
        Cv = sum(abs(q) for q in Q)
        lhs = Fraction(v, v + 1) ** (A0 - 6) * Fraction((v + 1) ** 3) * Cv
        assert lhs <= p10 / 4, f"G5 (iii) FAIL v={v}"
        n += 2
        assert Dj5(5, v) == 0, f"G5 v={v} a=5 must be structural zero"
        n += 1
        for a in range(6, A0):
            n += 1
            assert Sj5(a, v) > 0, f"G5 expected positive v={v} a={a}"
    return n

def gate_G6():
    n = 0
    for a in range(6, 27):
        n += 2
        assert Dj5(a, 0) == 0, f"G6 v=0 nonzero at a={a}"
        assert Dj5_engine(a, 0) == 0, f"G6 engine v=0 nonzero at a={a}"
    return n

def gate_G7():
    """a=5 (k=1): d_1(0)|(5,v) = NumL(5,1,v) = 0 for all v.
    Hand proof: at a=5, t=1, t2=t6=0 (t-1 factor), and
    NumL(5,1,v) = v(v-1)(v-2)(v-3) * [4(v-3) - 2v + 4 - 2(v-4)] = ... = 0.
    The bracket simplifies to 0 identically."""
    n = 0
    for v in range(0, 40):
        n += 1
        assert d_row(1, 5, v) == 0, f"G7 a=5 k=1 nonzero at v={v}"
    # hand-proof bracket check: 4(v-3) - 2v + 4 - 2(v-4) == 0 for all v
    for v in range(0, 40):
        n += 1
        assert 4 * (v - 3) - 2 * v + 4 - 2 * (v - 4) == 0, f"G7 bracket FAIL v={v}"
    return n

GATES = [
    ("G1-IDENT", "gate_G1"),
    ("G2-PIN", "gate_G2"),
    ("G3-STIR6", "gate_G3"),
    ("G4-LEADFLIP", "gate_G4"),
    ("G5-SIGN", "gate_G5"),
    ("G6-V0", "gate_G6"),
    ("G7-A5ZERO", "gate_G7"),
]

# ---------------------------------------------------------------- tampers (self-test)

def tamper_p10_lead():
    P5C[10][8] = Fraction(1, 3841)

def tamper_p1_v9():
    P5C[1][9] = P5C[1][9] + Fraction(1, 9)

def tamper_q10():
    Q5C[10][5] = Fraction(1, 3840)  # sign flip of the v^5 lead of q5_10

def tamper_stir():
    orig = gate_G3
    def broken():
        tri = stir2_triangle(16)
        for n_ in range(6, 16):
            lhs = tri[n_][n_ - 5]
            rhs = (comb(n_, 6) + 56 * comb(n_, 7) + 490 * comb(n_, 8)
                    + 1261 * comb(n_, 9) + 945 * comb(n_, 10))
            assert lhs == rhs, f"corrupt S(n,n-5) must fail n={n_}"
        return orig()
    globals()['gate_G3'] = broken

def tamper_threshold_v2():
    orig = gate_G5
    def broken():
        for v, Athr in ((2, 34),):
            P, Q = per_v(v)
            for a in range(Athr, 200):
                s = Sj5(a, v)
                assert s < 0, f"threshold 34 must fail at a={a}"
        return orig()
    globals()['gate_G5'] = broken

def tamper_engine():
    orig = NumL_a
    def broken(a, t, v):
        return orig(a, t, v) + prodr(t * v - i for i in range(0, a))
    globals()['NumL_a'] = broken

def tamper_A0():
    global A0
    A0 = 100  # certificate threshold dropped

def tamper_a5zero():
    orig = gate_G7
    def broken():
        for v in range(0, 40):
            assert d_row(1, 5, v) == 0
        # claim the bracket is NOT identically zero (corrupt: 4 -> 5)
        for v in range(0, 40):
            assert 5 * (v - 3) - 2 * v + 4 - 2 * (v - 4) == 0, "corrupt bracket must fail"
        return orig()
    globals()['gate_G7'] = broken

TAMPERS = [
    ("p10-lead", tamper_p10_lead),
    ("p1-v9", tamper_p1_v9),
    ("q10-sign", tamper_q10),
    ("stir-1260to1261", tamper_stir),
    ("threshold-v2-35to34", tamper_threshold_v2),
    ("engine-t5", tamper_engine),
    ("A0-2000to100", tamper_A0),
    ("a5zero-bracket", tamper_a5zero),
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
    run_all()
    caught = 0
    for tname, tfn in TAMPERS:
        saved_p = [row[:] for row in P5C]
        saved_q = [row[:] for row in Q5C]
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
            P5C[:] = saved_p
            Q5C[:] = saved_q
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
        "kit": "K8435-caps-m4row-j5row",
        "total_checks": total,
    }
    outdir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "output")
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "j5row_verification.json"), "w") as f:
        json.dump(out, f, indent=2)
    print(json.dumps(out, indent=2))

if __name__ == "__main__":
    main()
