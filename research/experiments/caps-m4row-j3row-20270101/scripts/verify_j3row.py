#!/usr/bin/env python3
"""K8432 kit: Lemma STIR-TOP4 + Theorem J3-ROW-CLOSED (J3-BIVAR) + LEADFLIP-J3
+ VDIR-J3 + Theorem J3-SIGN.

Bivariate two-base closed form of the j=3 slice (k=a-2 row) of the t=0 column
d_k(0)|(a,v) of the CAPS cross-divisor problem, normalized
D_j3(a,v) = d_{a-2}(0)|(a,v)/(a-2)!, and its complete sign theory.

Claims verified (see research/knowledge/items/K8432-caps-m4row-j3row.md):
  G1-IDENT    bivariate form vs engine (dense + sparse grid, v=0 tie)
  G2-PIN      per-v 14-unknown collapses re-solved for v in [1,12] match bivariate
  G3-STIR4    Lemma STIR-TOP4: Stirling pins S(i,a-2) for i in {a-2..a+1} and
              the 4-coefficient reduction applied to test polynomials
  G4-LEADFLIP p3_6(v) = (v^3/48)(v^3-3v^2-3v-1) = (v/6) p4(v) (K8430 tie),
              q3_6(v) = -(v-1)^3/48; same cubic f(v) as j=2
  G5-SIGN     complete sign map with machine certificates:
              v=1: D<0 iff a>=11; v=2: iff a>=19 (K8401 A_3(v=2)=19 tie);
              v=3: iff a>=50 (K8401 A_3(v=3)=50 tie);
              v in [4,25]: D>0 for ALL a>=5 (empty negative set)
  G6-V0       v=0: identically zero

stdlib only, exact arithmetic (int/Fraction), deterministic, fail-closed.
Usage: verify_j3row.py            normal run (writes ../output/j3row_verification.json)
       verify_j3row.py --self-test  tamper detection check (all tampers must be caught)
"""
import json
import sys
import os
from fractions import Fraction
from math import comb, factorial

# ---------------------------------------------------------------- engine (K8406/K8427/K8429/K8430-identical)

def prodr(seq):
    r = 1
    for x in seq:
        r *= x
    return r

def NumL_a(a, t, v):
    """NumL(a,t,v) integer engine (identical to K8406/K8425/K8427/K8429/K8430 kits)."""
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

def Dj3_engine(a, v):
    """Normalized j=3 row value: d_{a-2}(0)|(a,v) / (a-2)!."""
    return Fraction(d_row(a - 2, a, v), factorial(a - 2))

# ---------------------------------------------------------------- bivariate form (J3-BIVAR)

# D_j3(a,v) = (v+1)^(a-7) P3(a,v) + v^(a-4) Q3(a,v)
# P3 = sum_i p3_i(v) a^i (i=0..6, deg_v <= 7), Q3 = sum_i q3_i(v) a^i (deg_v <= 4)
# Derived symbolically via STIR-TOP4 + top-4 coefficient pipeline
# (see item); cross-checked by per-v 14-unknown pins (G2) and engine grids (G1).
P3C = [
    [Fraction(0), Fraction(24), Fraction(-52), Fraction(24), Fraction(-110), Fraction(-30), Fraction(0), Fraction(0)],
    [Fraction(0), Fraction(-25, 6), Fraction(191, 12), Fraction(259, 6), Fraction(140, 3), Fraction(151, 3), Fraction(23, 12), Fraction(-5, 6)],
    [Fraction(0), Fraction(1, 12), Fraction(29, 24), Fraction(-159, 8), Fraction(-167, 8), Fraction(-653, 24), Fraction(-29, 6), Fraction(7, 4)],
    [Fraction(0), Fraction(1, 6), Fraction(3, 2), Fraction(329, 48), Fraction(715, 48), Fraction(165, 16), Fraction(65, 16), Fraction(-7, 6)],
    [Fraction(0), Fraction(-1, 12), Fraction(-17, 24), Fraction(-125, 48), Fraction(-89, 16), Fraction(-203, 48), Fraction(-19, 16), Fraction(1, 4)],
    [Fraction(0), Fraction(0), Fraction(1, 12), Fraction(23, 48), Fraction(15, 16), Fraction(41, 48), Fraction(1, 48), Fraction(0)],
    [Fraction(0), Fraction(0), Fraction(0), Fraction(-1, 48), Fraction(-1, 16), Fraction(-1, 16), Fraction(1, 48), Fraction(0)],
]
Q3C = [
    [Fraction(1), Fraction(0), Fraction(-1), Fraction(0), Fraction(0), Fraction(0), Fraction(0), Fraction(0)],
    [Fraction(-43, 12), Fraction(3, 2), Fraction(11, 4), Fraction(-3, 2), Fraction(5, 6), Fraction(0), Fraction(0), Fraction(0)],
    [Fraction(61, 12), Fraction(-35, 8), Fraction(-5, 2), Fraction(85, 24), Fraction(-7, 4), Fraction(0), Fraction(0), Fraction(0)],
    [Fraction(-175, 48), Fraction(233, 48), Fraction(11, 48), Fraction(-125, 48), Fraction(7, 6), Fraction(0), Fraction(0), Fraction(0)],
    [Fraction(67, 48), Fraction(-41, 16), Fraction(15, 16), Fraction(23, 48), Fraction(-1, 4), Fraction(0), Fraction(0), Fraction(0)],
    [Fraction(-13, 48), Fraction(31, 48), Fraction(-23, 48), Fraction(5, 48), Fraction(0), Fraction(0), Fraction(0), Fraction(0)],
    [Fraction(1, 48), Fraction(-1, 16), Fraction(1, 16), Fraction(-1, 48), Fraction(0), Fraction(0), Fraction(0), Fraction(0)],
]

# K8430 j=2 p4(v) for the LEADFLIP tie (p3_6 = (v/6) p4)
P4_J2 = [Fraction(0), Fraction(0), Fraction(-1, 8), Fraction(-3, 8), Fraction(-3, 8), Fraction(1, 8), Fraction(0)]

def ev(cs, x):
    r = Fraction(0)
    for co in reversed(cs):
        r = r * x + co
    return r

def per_v(v):
    P = [ev(P3C[i], v) for i in range(7)]
    Q = [ev(Q3C[i], v) for i in range(7)]
    return P, Q

def Dj3(a, v):
    """J3-BIVAR: D_j3(a,v) = (v+1)^(a-7) P3(a,v) + v^(a-4) Q3(a,v)."""
    P, Q = per_v(v)
    return Fraction(v + 1) ** (a - 7) * ev(P, a) + Fraction(v) ** (a - 4) * ev(Q, a)

def Sj3(a, v):
    """Sign carrier: D = (v+1)^(a-7) * S, S = P3(a) + (v/(v+1))^(a-3) (v+1)^3 Q3(a)."""
    P, Q = per_v(v)
    return ev(P, a) + Fraction(v, v + 1) ** (a - 3) * Fraction((v + 1) ** 3) * ev(Q, a)

# ---------------------------------------------------------------- linear solve (G2 pins)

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

# ---------------------------------------------------------------- gates

def gate_G1():
    """IDENT: bivariate vs engine, dense + sparse, v=0 structural."""
    n = 0
    for v in range(0, 13):
        for a in range(5, 24):
            assert Dj3(a, v) == Dj3_engine(a, v), f"G1 dense mismatch a={a} v={v}"
            n += 1
    for v in (13, 20, 30):
        for a in (24, 30, 40):
            assert Dj3(a, v) == Dj3_engine(a, v), f"G1 sparse mismatch a={a} v={v}"
            n += 1
    for a in range(5, 15):
        assert Dj3(a, 0) == 0 and Dj3_engine(a, 0) == 0
        n += 2
    return n

def gate_G2():
    """PIN: per-v 14-unknown collapses re-solved for v in [1,12] match bivariate."""
    n = 0
    pts = list(range(5, 19))
    for v in range(1, 13):
        rows = [[Fraction(v + 1) ** (a - 7) * a ** i for i in range(7)]
                + [Fraction(v) ** (a - 4) * a ** i for i in range(7)] for a in pts]
        rhs = [Dj3_engine(a, v) for a in pts]
        sol = solve_lin(rows, rhs)
        assert sol is not None, f"G2 singular at v={v}"
        Pv, Qv = per_v(v)
        for i in range(7):
            assert sol[i] == Pv[i], f"G2 P pin mismatch v={v} i={i}"
            assert sol[7 + i] == Qv[i], f"G2 Q pin mismatch v={v} i={i}"
            n += 2
    return n

def gate_G3():
    """STIR4: Lemma STIR-TOP4 Stirling pins and 4-coefficient reduction.

    S(a-2,a-2)=1, S(a-1,a-2)=C(a-1,2), S(a,a-2)=C(a,3)+3C(a,4),
    S(a+1,a-2)=C(a+1,4)+10C(a+1,5)+15C(a+1,6).
    Pin: Delta^{a-2} t^i |_0 == (a-2)! S(i,a-2) for i in {a-2..a+1}, and the
    reduction reproduces the exact forward difference of a test polynomial
    built from the top 4 coefficients only.
    """
    n = 0
    for a in range(5, 13):
        # Stirling pins via direct forward differences of t^i at 0
        for i in (a - 2, a - 1, a, a + 1):
            lhs = sum((-1) ** (a - 2 - j) * comb(a - 2, j) * j ** i for j in range(a - 1))
            if i in (a - 2, a - 1, a, a + 1):
                exp = {
                    a - 2: factorial(a - 2) * 1,
                    a - 1: factorial(a - 2) * comb(a - 1, 2),
                    a: factorial(a - 2) * (comb(a, 3) + 3 * comb(a, 4)),
                    a + 1: factorial(a - 2) * (comb(a + 1, 4) + 10 * comb(a + 1, 5) + 15 * comb(a + 1, 6)),
                }[i]
                assert lhs == exp, f"G3 Stirling pin a={a} i={i}"
                n += 1
        # reduction test: top-4-coefficient polynomial P(t) = sum c_i t^i
        cs = {a - 2: 3, a - 1: -5, a: 7, a + 1: -2}
        P = lambda t: sum(c * t ** i for i, c in cs.items())
        lhs = sum((-1) ** (a - 2 - j) * comb(a - 2, j) * P(j) for j in range(a - 1))
        exp = factorial(a - 2) * (cs[a - 2] * 1 + cs[a - 1] * comb(a - 1, 2)
                                  + cs[a] * (comb(a, 3) + 3 * comb(a, 4))
                                  + cs[a + 1] * (comb(a + 1, 4) + 10 * comb(a + 1, 5) + 15 * comb(a + 1, 6)))
        assert lhs == exp, f"G3 reduction a={a}"
        n += 1
    return n

def gate_G4():
    """LEADFLIP-J3: p3_6 = (v^3/48) f(v) = (v/6) p4(v); q3_6 = -(v-1)^3/48."""
    f = lambda v: v ** 3 - 3 * v ** 2 - 3 * v - 1
    n = 0
    for v in range(1, 11):
        p6 = ev(P3C[6], v)
        assert p6 == Fraction(v ** 3 * f(v), 48), f"G4 p3_6 identity v={v}"
        # K8430 tie: p3_6 = (v/6) p4(v) with the j=2 lead coefficient
        assert p6 == Fraction(v, 6) * ev(P4_J2, v), f"G4 j2-tie v={v}"
        q6 = ev(Q3C[6], v)
        assert q6 == Fraction(-(v - 1) ** 3, 48), f"G4 q3_6 identity v={v}"
        n += 3
    # f sign classification (K8430 LEADFLIP): f<0 on {1,2,3}, f>0 for v>=4
    assert f(1) == -6 and f(2) == -11 and f(3) == -10 and f(4) == 3
    n += 4
    for v in range(3, 12):
        assert 3 * (v - 1) ** 2 - 6 > 0
        n += 1
    for v in range(4, 15):
        assert f(v) > 0
        n += 1
    return n

A0 = 1000  # certificate threshold

def gate_G5():
    """SIGN: complete sign map with per-v machine certificates."""
    n = 0
    # v in {1,2,3}: D < 0 iff a >= A_v; positive on [5, A_v)
    for v, Athr in ((1, 11), (2, 19), (3, 50)):
        P, Q = per_v(v)
        p6 = P[6]
        assert p6 < 0, f"G5 p3_6 sign v={v}"
        n += 1
        # (i') tail bound: sum |p_i|/a^(6-i) at a=A0 <= |p6|/2
        s_i = sum(abs(P[i]) / Fraction(A0) ** (6 - i) for i in range(6))
        assert s_i <= abs(p6) / 2, f"G5 (i') v={v}"
        n += 1
        # (iii') exponential part <= |p6|/4 at a=A0 (decreasing in a)
        Cv = sum(abs(q) for q in Q)
        lhs = Fraction(v, v + 1) ** (A0 - 3) * Fraction((v + 1) ** 3) * Cv
        assert lhs <= abs(p6) / 4, f"G5 (iii') v={v}"
        n += 1
        # => S(a) <= (p6/4) a^6 < 0 for a >= A0. Enumerate [5, A0):
        for a in range(5, A0):
            s = Sj3(a, v)
            if a >= Athr:
                assert s < 0, f"G5 v={v} expected negative a={a}"
            else:
                assert s > 0, f"G5 v={v} expected positive a={a}"
            n += 1
    # v in [4,25]: D > 0 for ALL a >= 5 (empty negative set)
    for v in range(4, 26):
        P, Q = per_v(v)
        p6 = P[6]
        assert p6 > 0, f"G5 p3_6 sign v={v}"
        s_i = sum(abs(P[i]) / Fraction(A0) ** (6 - i) for i in range(6))
        assert s_i <= p6 / 2, f"G5 (i) v={v}"
        Cv = sum(abs(q) for q in Q)
        lhs = Fraction(v, v + 1) ** (A0 - 3) * Fraction((v + 1) ** 3) * Cv
        assert lhs <= p6 / 4, f"G5 (iii) v={v}"
        n += 4
        for a in range(5, A0):
            assert Sj3(a, v) > 0, f"G5 v={v} expected positive a={a}"
            n += 1
    return n

def gate_G6():
    """V0: v=0 identically zero (structural tie, K8425 V0-TOP)."""
    n = 0
    for a in range(5, 16):
        assert Dj3(a, 0) == 0
        assert Dj3_engine(a, 0) == 0
        n += 2
    return n

GATES = [
    ("G1-IDENT", "gate_G1"),
    ("G2-PIN", "gate_G2"),
    ("G3-STIR4", "gate_G3"),
    ("G4-LEADFLIP", "gate_G4"),
    ("G5-SIGN", "gate_G5"),
    ("G6-V0", "gate_G6"),
]

# ---------------------------------------------------------------- tampers (self-test)

def tamper_p6_lead():
    P3C[6][6] = Fraction(1, 47)  # v^6... actually v^5 lead of p3_6

def tamper_p1_v7():
    P3C[1][7] = Fraction(-5, 7)  # v^7 lead of p3_1

def tamper_q6():
    Q3C[6][3] = Fraction(1, 48)  # sign flip of -(v-1)^3/48 v^3 coeff

def tamper_stir():
    global gate_G3
    orig = gate_G3
    def broken():
        # corrupt the S(a+1,a-2) formula: 15 -> 16
        n = 0
        for a in range(5, 13):
            for i in (a - 2, a - 1, a, a + 1):
                lhs = sum((-1) ** (a - 2 - j) * comb(a - 2, j) * j ** i for j in range(a - 1))
                exp = {
                    a - 2: factorial(a - 2) * 1,
                    a - 1: factorial(a - 2) * comb(a - 1, 2),
                    a: factorial(a - 2) * (comb(a, 3) + 3 * comb(a, 4)),
                    a + 1: factorial(a - 2) * (comb(a + 1, 4) + 10 * comb(a + 1, 5) + 16 * comb(a + 1, 6)),
                }[i]
                assert lhs == exp, f"G3 Stirling pin a={a} i={i}"
                n += 1
        return orig()
    gate_G3 = broken

def tamper_threshold_v1():
    global gate_G5
    orig = gate_G5
    def broken():
        # claim threshold 10 instead of 11: a=10 is positive -> assertion fires
        for v, Athr in ((1, 10),):
            P, Q = per_v(v)
            p6 = P[6]
            s_i = sum(abs(P[i]) / Fraction(A0) ** (6 - i) for i in range(6))
            assert s_i <= abs(p6) / 2
            Cv = sum(abs(q) for q in Q)
            lhs = Fraction(v, v + 1) ** (A0 - 3) * Fraction((v + 1) ** 3) * Cv
            assert lhs <= abs(p6) / 4
            for a in range(5, 200):
                s = Sj3(a, v)
                if a >= Athr:
                    assert s < 0, f"v={v} expected negative a={a}"
                else:
                    assert s > 0
        return orig()
    gate_G5 = broken

def tamper_engine():
    orig = NumL_a
    def broken(a, t, v):
        return orig(a, t, v) + prodr(t * v - i for i in range(0, a))  # t5 term altered
    globals()['NumL_a'] = broken

def tamper_A0():
    global A0
    A0 = 100  # certificate threshold dropped: (i')/(iii) fail at small v

TAMPERS = [
    ("p6-lead", tamper_p6_lead),
    ("p1-v7", tamper_p1_v7),
    ("q6-sign", tamper_q6),
    ("stir-15to16", tamper_stir),
    ("threshold-v1-11to10", tamper_threshold_v1),
    ("engine-t5", tamper_engine),
    ("A0-1000to100", tamper_A0),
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
        saved_p = [row[:] for row in P3C]
        saved_q = [row[:] for row in Q3C]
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
            P3C[:] = [row[:] for row in saved_p]
            Q3C[:] = [row[:] for row in saved_q]
    print(f"tamper detection: {caught}/{len(TAMPERS)}")
    return caught == len(TAMPERS)

def main():
    if "--self-test" in sys.argv:
        ok = self_test()
        sys.exit(0 if ok else 1)
    results, total = run_all()
    out = {
        "kit": "K8432-caps-m4row-j3row",
        "gates": results,
        "total_checks": total,
        "all_pass": all(r["pass"] for r in results.values()),
    }
    here = os.path.dirname(os.path.abspath(__file__))
    outpath = os.path.join(here, "..", "output", "j3row_verification.json")
    with open(outpath, "w") as fh:
        json.dump(out, fh, indent=2, sort_keys=True)
    print(f"ALL PASS: {total} checks across {len(results)} gates")
    print(f"output: {os.path.relpath(outpath, here)}")
    sys.exit(0 if out["all_pass"] else 1)

if __name__ == "__main__":
    main()
