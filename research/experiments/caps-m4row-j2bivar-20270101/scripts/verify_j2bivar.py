#!/usr/bin/env python3
"""K8430 kit: Theorem J2-BIVAR + LEADFLIP + VDIR-DICHOTOMY + A5-NEG + NEGFUN.

Bivariate two-base closed form of the j=2 slice (k=a-1 row) of the t=0 column
d_k(0)|(a,v) of the CAPS cross-divisor problem (normalized D(a,v) = d/(a-1)!).

Claims verified (see research/knowledge/items/K8430-caps-m4row-j2bivar.md):
  G1-BIVAR   D(a,v) = (v+1)^(a-6) P(a,v) + v^(a-3) Q(a,v) with P (deg_a 4, deg_v 6),
             Q (deg_a 4, deg_v 3), vs K8429 closed form (dense + sparse grid, v=0 tie)
  G2-ENGINE  bivariate vs engine directly (dense small grid + sparse large spots)
  G3-PIN     per-v 10-unknown collapses re-solved for v in [2,25] match bivariate
  G4-LEADFLIP p4(v) = (v^2/8)(v^3-3v^2-3v-1); f<0 on {1,2,3}, f>0 for v>=4;
             unique real root v* = 1+cbrt(4)+cbrt(2) in (3,4)
  G5-A5NEG   D_v(5) = -8v(7v^3+11v^2+v-3)/(v+1) < 0 for all v >= 1 (engine tie)
  G6-NEGFUN  for all v in [4,60]: D_v(a) < 0 iff a = 5
             (a=5 by G5; a in [6,999] enumerated; a >= 1000 by inequality
             certificate: P_v(a) >= (p4/2) a^4 and exp term <= (p4/4) a^4)
  G7-VDIR    v-direction dichotomy ties: v=1,2 negative on [5,40];
             v=3 negative iff a in {5} u [32,40] (K8429 A_3=32 tie);
             v in [4,25] negative iff a=5 on [5,40]; exp-term decay demo

stdlib only, exact arithmetic (int/Fraction), deterministic, fail-closed.
Usage: verify_j2bivar.py            normal run (writes ../output/j2bivar_verification.json)
       verify_j2bivar.py --self-test  tamper detection check (all tampers must be caught)
"""
import json
import sys
import os
from fractions import Fraction
from math import comb, factorial

# ---------------------------------------------------------------- engine (K8406/K8427/K8429-identical)

def prodr(seq):
    r = 1
    for x in seq:
        r *= x
    return r

def NumL_a(a, t, v):
    """NumL(a,t,v) integer engine (identical to K8406/K8425/K8427/K8429 kits)."""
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

# ---------------------------------------------------------------- K8429 closed form (reference)

def e2(xs):
    s = 0
    for i in range(len(xs)):
        for j in range(i + 1, len(xs)):
            s += xs[i] * xs[j]
    return s

def closed_J2(a, v):
    """K8429 J2-ROW-CLOSED: D(a,v) = e_{a-1} + C(a,2) e_a + S(a+1,a-1) c_a, a>=5, v>=0."""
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
    return Fraction(e_am1 + comb(a, 2) * e_a + Sap1 * c)

# ---------------------------------------------------------------- bivariate form (J2-BIVAR)

# P(a,v) = sum_i p_i(v) a^i,  Q(a,v) = sum_i q_i(v) a^i
# p_i, q_i pinned from per-v collapses (v in [2,8] fit, [9,12] verify), then
# confirmed by symbolic derivation from the K8429 closed form (see item).
PCOEF = [
    [Fraction(0), Fraction(4), Fraction(-22), Fraction(-6), Fraction(-30), Fraction(0), Fraction(0)],
    [Fraction(0), Fraction(-1, 6), Fraction(5, 12), Fraction(25, 4), Fraction(47, 12), Fraction(37, 12), Fraction(-1)],
    [Fraction(0), Fraction(0), Fraction(-11, 8), Fraction(-65, 8), Fraction(-49, 8), Fraction(-29, 8), Fraction(1)],
    [Fraction(0), Fraction(1, 6), Fraction(13, 12), Fraction(9, 4), Fraction(31, 12), Fraction(5, 12), Fraction(0)],
    [Fraction(0), Fraction(0), Fraction(-1, 8), Fraction(-3, 8), Fraction(-3, 8), Fraction(1, 8), Fraction(0)],
]
QCOEF = [
    [Fraction(-1), Fraction(-1), Fraction(0), Fraction(0), Fraction(0), Fraction(0), Fraction(0)],
    [Fraction(31, 12), Fraction(1), Fraction(-19, 12), Fraction(1), Fraction(0), Fraction(0), Fraction(0)],
    [Fraction(-19, 8), Fraction(3, 4), Fraction(13, 8), Fraction(-1), Fraction(0), Fraction(0), Fraction(0)],
    [Fraction(11, 12), Fraction(-1), Fraction(1, 12), Fraction(0), Fraction(0), Fraction(0), Fraction(0)],
    [Fraction(-1, 8), Fraction(1, 4), Fraction(-1, 8), Fraction(0), Fraction(0), Fraction(0), Fraction(0)],
]

def ev(cs, x):
    r = Fraction(0)
    for co in reversed(cs):
        r = r * x + co
    return r

def per_v_coefs(v):
    P = [ev(PCOEF[i], v) for i in range(5)]
    Q = [ev(QCOEF[i], v) for i in range(5)]
    return P, Q

def bivar_D(a, v):
    """J2-BIVAR: D(a,v) = (v+1)^(a-6) P(a,v) + v^(a-3) Q(a,v)."""
    P, Q = per_v_coefs(v)
    return Fraction(v + 1) ** (a - 6) * ev(P, a) + Fraction(v) ** (a - 3) * ev(Q, a)

def S_v(a, v):
    """Sign carrier: D = (v+1)^(a-6) * S_v, S_v = P_v(a) + (v/(v+1))^(a-3) (v+1)^3 Q_v(a)."""
    P, Q = per_v_coefs(v)
    return ev(P, a) + Fraction(v, v + 1) ** (a - 3) * Fraction((v + 1) ** 3) * ev(Q, a)

# ---------------------------------------------------------------- linear solve (for G3 pins)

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
    """BIVAR-IDENT: bivariate vs K8429 closed form, dense + sparse, v=0 tie."""
    n = 0
    for v in range(0, 21):
        for a in range(5, 26):
            assert bivar_D(a, v) == closed_J2(a, v), f"G1 dense mismatch a={a} v={v}"
            n += 1
    for v in (21, 22, 23, 24, 25, 30, 40):
        for a in range(26, 41):
            assert bivar_D(a, v) == closed_J2(a, v), f"G1 sparse mismatch a={a} v={v}"
            n += 1
    # v=0 structural: bivariate gives 0 identically (P(a,0)=0 since all p_i have v-degree>=1,
    # and v^(a-3)=0 for a>=4); closed form K8429 J2-V0-ZERO
    for a in range(5, 15):
        assert bivar_D(a, 0) == 0 and closed_J2(a, 0) == 0
        n += 2
    return n

def gate_G2():
    """ENGINE: bivariate vs engine directly."""
    n = 0
    for v in range(0, 9):
        for a in range(5, 13):
            assert bivar_D(a, v) == D_row(a, v), f"G2 dense mismatch a={a} v={v}"
            n += 1
    for v in (2, 3, 5, 9, 15, 24):
        for a in (5, 7, 12, 20, 30, 40):
            assert bivar_D(a, v) == D_row(a, v), f"G2 sparse mismatch a={a} v={v}"
            n += 1
    return n

def gate_G3():
    """PIN: per-v 10-unknown collapses re-solved for v in [2,25] match bivariate."""
    n = 0
    pts = list(range(5, 15))
    for v in range(2, 26):
        rows = [[Fraction(v + 1) ** (a - 6) * a ** i for i in range(5)]
                + [Fraction(v) ** (a - 3) * a ** i for i in range(5)] for a in pts]
        rhs = [closed_J2(a, v) for a in pts]
        sol = solve_lin(rows, rhs)
        assert sol is not None, f"G3 singular at v={v}"
        Pv, Qv = per_v_coefs(v)
        for i in range(5):
            assert sol[i] == Pv[i], f"G3 P pin mismatch v={v} i={i}"
            assert sol[5 + i] == Qv[i], f"G3 Q pin mismatch v={v} i={i}"
            n += 2
    return n

def gate_G4():
    """LEADFLIP: p4(v) = (v^2/8) f(v), f = v^3-3v^2-3v-1; sign classification + root."""
    f = lambda v: v ** 3 - 3 * v ** 2 - 3 * v - 1
    n = 0
    # coefficient identity: p4(v) == (v^2/8) f(v)  (deg-5 poly, 6 pts determine, 8 checked)
    for v in range(1, 9):
        assert ev(PCOEF[4], v) == Fraction(v * v * f(v), 8), f"G4 p4 identity v={v}"
        n += 1
    # pins
    assert f(1) == -6 and f(2) == -11 and f(3) == -10, "G4 f(1..3) pins"
    assert f(4) == 3, "G4 f(4) pin"
    n += 4
    # f strictly increasing for v >= 3: f'(v) = 3(v-1)^2 - 6 > 0 since (v-1)^2 >= 4 > 2
    for v in range(3, 12):
        assert 3 * (v - 1) ** 2 - 6 > 0
        n += 1
    # hence f < 0 on {1,2,3} (values), f > 0 for all v >= 4 (f(4)=3, increasing)
    for v in range(4, 20):
        assert f(v) > 0
        n += 1
    # shifted form: f(v) = (v-1)^3 - 6(v-1) - 6 (expansion identity)
    for v in range(0, 10):
        assert f(v) == (v - 1) ** 3 - 6 * (v - 1) - 6
        n += 1
    # g(w) = w^3-6w-6 has unique real root in (2,3): g(2)=-10<0, g(3)=3>0,
    # g'(w)=3w^2-6>0 for w>=2  =>  v* = 1 + w* in (3,4).
    # Cardano: w* = cbrt(4)+cbrt(2) since (cbrt(4)+cbrt(2))^3 = 4+2+3*cbrt(8)*w = 6+6w.
    g = lambda w: w ** 3 - 6 * w - 6
    assert g(2) == -10 and g(3) == 3
    n += 2
    for w in range(2, 6):
        assert 3 * w * w - 6 > 0
        n += 1
    return n

def gate_G5():
    """A5NEG: D_v(5) = -8v(7v^3+11v^2+v-3)/(v+1) < 0 for all v >= 1, engine tie."""
    g5 = lambda v: 7 * v ** 3 + 11 * v ** 2 + v - 3
    n = 0
    # N5(v) := P(5,v) + (v+1) v^2 Q(5,v)  (deg-4 v-poly; 5 pts determine, 12 checked)
    for v in range(1, 13):
        P, Q = per_v_coefs(v)
        N5 = ev(P, 5) + Fraction(v + 1) * v * v * ev(Q, 5)
        assert N5 == -8 * v * g5(v), f"G5 N5 identity v={v}"
        n += 1
    # g5(1) = 16 > 0; g5'(v) = 21v^2+22v+1 > 0 for v >= 0 (all coefficients positive)
    assert g5(1) == 16
    n += 1
    for v in range(0, 12):
        assert 21 * v * v + 22 * v + 1 > 0
        n += 1
    # hence D_v(5) < 0 for all v >= 1; engine tie at a=5
    for v in range(1, 11):
        D = D_row(5, v)
        assert D < 0, f"G5 engine sign v={v}"
        assert D * Fraction(v + 1) == Fraction(-8 * v * g5(v)), f"G5 engine identity v={v}"
        n += 2
    return n

A0 = 1000  # certificate threshold: enumerate a in [6, A0-1], prove a >= A0

def gate_G6():
    """NEGFUN: for all v in [4,60]: D_v(a) < 0 iff a = 5 (a=5 by G5)."""
    n = 0
    for v in range(4, 61):
        P, Q = per_v_coefs(v)
        p4 = P[4]
        assert p4 > 0, f"G6 p4<=0 at v={v}"
        n += 1
        # (i) P_v(a) >= (p4/2) a^4 for a >= A0:
        #     P_v(a)/a^4 = p4 + p3/a + p2/a^2 + p1/a^3 + p0/a^4,
        #     each |p_i|/a^(4-i) decreasing in a, so bound at a = A0.
        bound_i = p4 - sum(abs(P[i]) / Fraction(A0) ** (4 - i) for i in range(4))
        assert bound_i >= p4 / 2, f"G6 (i) fails at v={v}"
        n += 1
        # (ii) |Q_v(a)| <= C_v a^4 for a >= 1, C_v = sum |q_i(v)|
        Cv = sum(abs(q) for q in Q)
        # (iii) (v/(v+1))^(a-3) (v+1)^3 Cv <= p4/4 for a >= A0 (LHS decreasing in a)
        lhs = Fraction(v, v + 1) ** (A0 - 3) * Fraction((v + 1) ** 3) * Cv
        assert lhs <= p4 / 4, f"G6 (iii) fails at v={v}"
        n += 1
        # => S_v(a) >= (p4/4) a^4 > 0 for a >= A0. Enumerate a in [6, A0-1]:
        for a in range(6, A0):
            assert S_v(a, v) > 0, f"G6 enumeration negative a={a} v={v}"
            n += 1
    return n

def gate_G7():
    """VDIR: v-direction dichotomy ties on [5,40]."""
    n = 0
    for v in (1, 2):
        for a in range(5, 41):
            assert S_v(a, v) < 0, f"G7 v={v} expected negative a={a}"
            n += 1
    # v=3: negative iff a in {5} u [32,40]  (K8429 J2-V3-CLASS, A_3 = 32)
    for a in range(5, 41):
        s = S_v(a, 3)
        if a == 5 or a >= 32:
            assert s < 0, f"G7 v=3 expected negative a={a}"
        else:
            assert s > 0, f"G7 v=3 expected positive a={a}"
        n += 1
    # v in [4,25]: negative iff a = 5 on [5,40] (full proof in G6 up to v=60)
    for v in range(4, 26):
        for a in range(5, 41):
            s = S_v(a, v)
            if a == 5:
                assert s < 0, f"G7 v={v} a=5 expected negative"
            else:
                assert s > 0, f"G7 v={v} expected positive a={a}"
            n += 1
    # exp-term decay demo at v=4: ratio |exp part| / P_v(a) strictly decreasing
    prev = None
    for a in (10, 20, 40, 80):
        P, Q = per_v_coefs(4)
        ratio = Fraction(4, 5) ** (a - 3) * Fraction(125) * abs(ev(Q, a)) / ev(P, a)
        if prev is not None:
            assert ratio < prev, "G7 decay demo not decreasing"
            n += 1
        prev = ratio
    return n

GATES = [
    ("G1-BIVAR", "gate_G1"),
    ("G2-ENGINE", "gate_G2"),
    ("G3-PIN", "gate_G3"),
    ("G4-LEADFLIP", "gate_G4"),
    ("G5-A5NEG", "gate_G5"),
    ("G6-NEGFUN", "gate_G6"),
    ("G7-VDIR", "gate_G7"),
]

# ---------------------------------------------------------------- tampers (self-test)

def tamper_p4_lead():
    PCOEF[4][5] = Fraction(1, 7)  # v^5 lead of p4

def tamper_p1_vdeg():
    PCOEF[1][6] = Fraction(0)  # simulate failed degree-5 fit (dev-time error)

def tamper_q1():
    QCOEF[1][3] = Fraction(2)  # v^3 coeff of q1

def tamper_f_def():
    global gate_G4
    orig = gate_G4
    def broken():
        f = lambda v: v ** 3 - 3 * v ** 2 - 3 * v - 2  # f(4) would be 2 != 3
        assert f(4) == 3
        return orig()
    gate_G4 = broken

def tamper_closed():
    global closed_J2
    orig = closed_J2
    def broken(a, v):
        S1 = a * (a - 1) // 2 - 6
        S3 = a * (a - 1) // 2
        T = (a - 1) * (a - 2) // 2
        E2 = e2(range(4, a)); Q2 = e2(range(1, a)); E2c6 = e2(range(1, a - 1))
        e_am1 = (- 4 * S1 * v ** 4 * (v + 1) ** (a - 5)
                 - 25 * v ** 3 * (v + 1) ** (a - 4)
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
        return Fraction(e_am1 + comb(a, 2) * e_a + Sap1 * c)
    closed_J2 = broken

def tamper_engine():
    orig = NumL_a
    def broken(a, t, v):
        r = orig(a, t, v)
        return r - 2 * prodr(t * v - i for i in range(0, a))  # t5 term doubled
    globals()['NumL_a'] = broken

def tamper_g5():
    orig = gate_G5
    def broken():
        g5 = lambda v: 8 * v ** 3 + 11 * v ** 2 + v - 3  # 7 -> 8
        for v in range(1, 13):
            P, Q = per_v_coefs(v)
            N5 = ev(P, 5) + Fraction(v + 1) * v * v * ev(Q, 5)
            assert N5 == -8 * v * g5(v), f"G5 N5 identity v={v}"
        return orig()
    globals()['gate_G5'] = broken

def tamper_A0():
    global A0
    A0 = 100  # certificate threshold dropped: (i) fails at small v

TAMPERS = [
    ("p4-lead", tamper_p4_lead),
    ("p1-vdeg", tamper_p1_vdeg),
    ("q1-v3", tamper_q1),
    ("f-def", tamper_f_def),
    ("closed-e-am1", tamper_closed),
    ("engine-t5", tamper_engine),
    ("g5-7to8", tamper_g5),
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
    base_results, _ = run_all()  # sanity: untampered must pass
    caught = 0
    import copy
    import importlib
    for tname, tfn in TAMPERS:
        # snapshot and restore module state around each tamper
        saved_p = [row[:] for row in PCOEF]
        saved_q = [row[:] for row in QCOEF]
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
            PCOEF[:] = [row[:] for row in saved_p]
            QCOEF[:] = [row[:] for row in saved_q]
    print(f"tamper detection: {caught}/{len(TAMPERS)}")
    return caught == len(TAMPERS)

def main():
    if "--self-test" in sys.argv:
        ok = self_test()
        sys.exit(0 if ok else 1)
    results, total = run_all()
    out = {
        "kit": "K8430-caps-m4row-j2bivar",
        "gates": results,
        "total_checks": total,
        "all_pass": all(r["pass"] for r in results.values()),
    }
    here = os.path.dirname(os.path.abspath(__file__))
    outpath = os.path.join(here, "..", "output", "j2bivar_verification.json")
    with open(outpath, "w") as fh:
        json.dump(out, fh, indent=2, sort_keys=True)
    print(f"ALL PASS: {total} checks across {len(results)} gates")
    print(f"output: {os.path.relpath(outpath, here)}")
    sys.exit(0 if out["all_pass"] else 1)

if __name__ == "__main__":
    main()
