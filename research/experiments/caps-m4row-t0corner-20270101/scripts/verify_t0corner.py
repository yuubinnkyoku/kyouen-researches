#!/usr/bin/env python3
"""T0-CORNER verification kit (K8424).

Theorem T0-CORNER: complete sign/zero determination of the t=0 column
d_k(0)|(a,v) for all a in {2,3,4,5}, all k >= 1 with d_k not identically
zero, and all integers v >= 0.

Scope of rows (Lemma T-DEG-SMALL):
  a in {2,3,4}: k in [1,5]   (d_k == 0 identically for k >= 6)
  a = 5      : k in [1,6]   (d_k == 0 identically for k >= 7)
For a in {2,3} the t-degree of NumL_a(a,t,v) is 5 (NOT a+1); the k=5 row
is exactly 240*v^3. This corrects the small-a reading of K8400 LEAD-T0
("t-degree a+1", "d_k == 0 for k >= a+2"), which holds only for a >= 4.

Corollary V0-TOP (hand proof, machine-pinned): d_{a+1}(0)|(a,0) = -(a+1)!
for all a >= 2.

Every gate is exact (Fraction), stdlib-only, deterministic, fail-closed.
"""
import json
import sys
from fractions import Fraction
from math import comb, factorial

TAMPER = {}

# ---------------------------------------------------------------- engine


def prodr(seq):
    r = 1
    for x in seq:
        r *= x
    return r


def NumL_a(a, t, v):
    """Integer engine: NumL_a(a,t,v) (identical to K8406/K8423 kits)."""
    N = t * (v + 1)
    tv = t * v
    t1 = prodr(N - j for j in range(4, a)) * prodr(tv - i for i in range(0, 4))
    t2 = (t - 1) * t * prodr(N - j for j in range(4, a)) * prodr(tv - i for i in range(0, 3))
    t3 = tv * prodr(N - j for j in range(1, a))
    t4 = (t - a) * t * prodr(N - j for j in range(1, a))
    t5 = prodr(tv - i for i in range(0, a))
    t6 = (t - 1) * t * prodr(tv - i for i in range(0, a - 1))
    if TAMPER.get("engine_t1") and a == 2:
        t1 = 2 * t1  # t-dependent corruption (a constant shift would be
        # annihilated by every k-th difference, k >= 1, and detectable by none)
    return 4 * t1 + 2 * t2 - 2 * t3 - t4 - 2 * t5 - t6


def diff0(k, a, v):
    """d_k(0)|(a,v) = k-th forward difference of NumL_a(a,t,v) in t at t=0."""
    if TAMPER.get("diff_sign") and k >= 1:
        # corrupt one binomial sign
        return sum(((-1) ** (k - j if j != k - 1 else k - j + 1)) * comb(k, j) * NumL_a(a, j, v)
                   for j in range(k + 1))
    return sum((-1) ** (k - j) * comb(k, j) * NumL_a(a, j, v) for j in range(k + 1))


# ------------------------------------------------- exact polynomials in v


def ptrim(p):
    while p and p[-1] == 0:
        p = p[:-1]
    return p if p else [Fraction(0)]


def peval(p, x):
    r = Fraction(0)
    for c in reversed(p):
        r = r * x + c
    return r


def interp_newton(ys):
    """Interpolate integer values ys at x=0..n-1 into exact poly (Fractions)."""
    n = len(ys)
    xs = list(range(n))
    coef = [Fraction(y) for y in ys]
    for j in range(1, n):
        for i in range(n - 1, j - 1, -1):
            coef[i] = (coef[i] - coef[i - 1]) / (xs[i] - xs[i - j])
    res = [Fraction(0)] * n
    cur = [Fraction(1)]
    for i in range(n):
        for j, c in enumerate(cur):
            res[j] += coef[i] * c
        new = [Fraction(0)] * (len(cur) + 1)
        for j, c in enumerate(cur):
            new[j] += c * (-xs[i])
            new[j + 1] += c
        cur = new
    return ptrim(res)


def pmul(p, q):
    if not p or not q:
        return [Fraction(0)]
    r = [Fraction(0)] * (len(p) + len(q) - 1)
    for i, c in enumerate(p):
        if c == 0:
            continue
        for j, d in enumerate(q):
            r[i + j] += c * d
    return ptrim(r)


def padd(p, q):
    r = [Fraction(0)] * max(len(p), len(q))
    for i, c in enumerate(p):
        r[i] += c
    for i, c in enumerate(q):
        r[i] += c
    return ptrim(r)


def pscale(p, s):
    return ptrim([c * s for c in p])


def cauchy_bound(p):
    """All real roots z of p satisfy |z| <= 1 + max|a_i|/|lead| (Cauchy)."""
    lead = p[-1]
    assert lead != 0
    m = max(abs(c) for c in p)
    return Fraction(1) + m / abs(lead)


def sturm_chain(p):
    """Exact Sturm chain (Fractions). p must be nonzero."""
    p = [Fraction(c) for c in p]
    while p[-1] == 0:
        p = ptrim(p)
    chain = [p]
    dp = [i * c for i, c in enumerate(p)][1:]
    chain.append(ptrim(dp) if dp else [Fraction(0)])

    def prem(a, b):
        a = [Fraction(c) for c in a]
        while True:
            a = ptrim(a)
            if len(a) < len(b):
                return a
            f = a[-1] / b[-1]
            sh = len(a) - len(b)
            for i, c in enumerate(b):
                a[sh + i] -= f * c

    while True:
        r = prem(chain[-2], chain[-1])
        r = ptrim([-c for c in r])  # standard Sturm: negate remainder
        if not r or r == [Fraction(0)]:
            break
        chain.append(r)
        if len(r) == 1:
            break
    return chain


def sturm_changes(chain, x):
    vals = [peval(q, x) for q in chain]
    seq = [v for v in vals if v != 0]
    return sum(1 for i in range(len(seq) - 1) if seq[i] * seq[i + 1] < 0)


def sturm_count_open(chain, lo, hi):
    """Number of real roots in the OPEN interval (lo, hi), endpoints non-roots."""
    return sturm_changes(chain, lo) - sturm_changes(chain, hi)


# --------------------------------------------------------- pinned charts
# (a, k) -> (poly coefficients v^0..v^top as ints, zeros list, segments)
# segments: list of (lo, hi_or_None, '+'/'-'); None hi = infinity.
# Zeros + segments partition all integers v >= 0.

C = {}  # charts

C[(2, 1)] = ([0, -21, 40, -24, 4], [0], [(1, 3, "-"), (4, None, "+")])
C[(2, 2)] = ([0, 6, 32, -112, 56], [0], [(1, 1, "-"), (2, None, "+")])
C[(2, 3)] = ([-6, 12, -180, 84, 144], [], [(0, 0, "-"), (1, None, "+")])
C[(2, 4)] = ([0, 0, -144, 432, 96], [0], [(1, None, "+")])
C[(2, 5)] = ([0, 0, 0, 240], [0], [(1, None, "+")])
C[(3, 1)] = ([0, -30, 54, -28, 4], [0, 1], [(2, 4, "-"), (5, None, "+")])
C[(3, 2)] = ([0, 28, 36, -136, 56], [0], [(1, 1, "-"), (2, None, "+")])
C[(3, 3)] = ([0, 0, -252, 60, 144], [0], [(1, 1, "-"), (2, None, "+")])
C[(3, 4)] = ([-24, -48, -192, 432, 96], [], [(0, 0, "-"), (1, None, "+")])
C[(3, 5)] = ([0, 0, 0, 240], [0], [(1, None, "+")])
C[(4, 1)] = ([0, -6, 9, -3], [0, 1, 2], [(3, None, "-")])
C[(4, 2)] = ([0, -12, 54, -42], [0, 1], [(2, None, "-")])
C[(4, 3)] = ([0, 72, -108, -108], [0], [(1, None, "-")])
C[(4, 4)] = ([0, -192, -504, -72], [0], [(1, None, "-")])
C[(4, 5)] = ([-120, -360, -360], [], [(0, None, "-")])
C[(5, 1)] = ([], None, [])  # identically zero (degenerate slice, K8404)
C[(5, 2)] = ([0, 16, -48, 32], [0, 1], [(2, None, "+")])
C[(5, 3)] = ([0, -120, 360, -96], [0], [(1, 3, "+"), (4, None, "-")])
C[(5, 4)] = ([0, 576, -768, -1344], [0], [(1, None, "-")])
C[(5, 5)] = ([0, -1440, -5280, -2640], [0], [(1, None, "-")])
C[(5, 6)] = ([-720, -2880, -4320, -1440], [], [(0, None, "-")])

ROWS = {(2, 5), (3, 5), (4, 5), (5, 6)}  # k = a+1 top rows (nonempty poly)
KMAX = {2: 5, 3: 5, 4: 5, 5: 6}          # top nonzero k per a (T-DEG-SMALL)

# pinned factored forms: (a,k) -> (scalar, [factor polys])
FACTORED = {
    (2, 1): (Fraction(1), [[Fraction(0), 1], [Fraction(-21), 40, -24, 4]]),
    (2, 2): (Fraction(2), [[Fraction(0), 1], [Fraction(3), 16, -56, 28]]),
    (2, 3): (Fraction(6), [[Fraction(-1), 2, -30, 14, 24]]),
    (2, 4): (Fraction(48), [[Fraction(0), 0, 1], [Fraction(-3), 9, 2]]),
    (2, 5): (Fraction(240), [[Fraction(0), 0, 0, 1]]),
    (3, 1): (Fraction(2), [[Fraction(0), 1], [Fraction(-1), 1], [Fraction(15), -12, 2]]),
    (3, 2): (Fraction(4), [[Fraction(0), 1], [Fraction(7), 9, -34, 14]]),
    (3, 3): (Fraction(12), [[Fraction(0), 0, 1], [Fraction(-21), 5, 12]]),
    (3, 4): (Fraction(24), [[Fraction(-1), -2, -8, 18, 4]]),
    (3, 5): (Fraction(240), [[Fraction(0), 0, 0, 1]]),
    (4, 1): (Fraction(-3), [[Fraction(0), 1], [Fraction(-1), 1], [Fraction(-2), 1]]),
    (4, 2): (Fraction(-6), [[Fraction(0), 1], [Fraction(-2), 7], [Fraction(-1), 1]]),
    (4, 3): (Fraction(-36), [[Fraction(0), 1], [Fraction(-2), 3, 3]]),
    (4, 4): (Fraction(-24), [[Fraction(0), 1], [Fraction(8), 21, 3]]),
    (4, 5): (Fraction(-120), [[Fraction(1), 3, 3]]),
    (5, 2): (Fraction(16), [[Fraction(0), 1], [Fraction(-1), 2], [Fraction(-1), 1]]),
    (5, 3): (Fraction(-24), [[Fraction(0), 1], [Fraction(5), -15, 4]]),
    (5, 4): (Fraction(-192), [[Fraction(0), 1], [Fraction(-3), 7], [Fraction(1), 1]]),
    (5, 5): (Fraction(-240), [[Fraction(0), 1], [Fraction(6), 22, 11]]),
    (5, 6): (Fraction(-720), [[Fraction(1), 4, 6, 2]]),
}

# a=k+1 exception rows (k, values v=0..12 pinned sign pattern) and a=k+2 rows
AK1 = {  # k -> (zeros, negatives, eventual_sign) for v in [0,12], tail v in {30,60,120}
    2: ([0], [1], "+"),
    3: ([0], [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12], "-"),
    4: ([0], [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12], "-"),
    5: ([0], [1, 2], "+"),
    6: ([0], [1, 2], "+"),
    7: ([0], [1, 2], "+"),
    8: ([0], [1, 2], "+"),
    9: ([0], [1, 2], "+"),
    10: ([0], [1, 2], "+"),
    11: ([0], [1, 2], "+"),
    12: ([0], [1, 2], "+"),
    13: ([0], [1, 2], "+"),
}
AK2 = {  # k -> (zeros, negatives) for a=k+2, v in [0,12]
    2: ([0, 1], [2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]),
    3: ([0], [4, 5, 6, 7, 8, 9, 10, 11, 12]),
    4: ([0], []),
    5: ([0], []),
    6: ([0], []),
    7: ([0], []),
    8: ([0], []),
    9: ([0], [1]),
    10: ([0], [1]),
    11: ([0], [1]),
}

# published exception pins (K8414/K8418/K8420 part (2), cross-lane tie)
TIE = [
    (5, 6, 1, -26880), (5, 6, 2, -129360),
    (6, 7, 1, -643680), (6, 7, 2, -924480),
    (7, 8, 1, -17670240), (7, 8, 2, -1048320),
]


def chart_sign(segs, v):
    for lo, hi, s in segs:
        if v >= lo and (hi is None or v <= hi):
            return s
    return None


def check_chart_structure(zeros, segs, upto):
    """Zeros + segments must partition all integers in [0, upto]; last segment
    must be open-ended (covers everything beyond upto as well)."""
    assert segs, "empty segments require identically-zero slice"
    assert segs[-1][1] is None, "last segment must be open-ended"
    segs_sorted = sorted(segs, key=lambda s: s[0])
    for idx in range(len(segs_sorted) - 1):
        lo, hi, _ = segs_sorted[idx]
        h2 = segs_sorted[idx + 1][0] - 1
        assert hi is not None and hi < h2 + 1, "overlap"
        # gap between hi and next lo must be exactly zeros
        gap = [z for z in zeros if hi < z < segs_sorted[idx + 1][0]]
        expect = list(range(hi + 1, segs_sorted[idx + 1][0]))
        assert gap == expect, ("gap not zeros", gap, expect)
    if segs_sorted[0][0] > 0:
        expect = list(range(0, segs_sorted[0][0]))
        assert [z for z in zeros if z < segs_sorted[0][0]] == expect, "head gap"
    for z in zeros:
        assert not any(lo <= z and (hi is None or z <= hi) for lo, hi, _ in segs), z
    for v in range(0, upto + 1):
        incharts = any(lo <= v and (hi is None or v <= hi) for lo, hi, _ in segs)
        assert incharts or v in zeros, ("uncovered", v)


# ------------------------------------------------------------------ gates


def g1_ident():
    """Per-(a,k) complete polynomial identity: interpolate from deg+2 points,
    verify at 20 extra integer points (points > degree = complete identity),
    and match the pinned coefficient list + pinned factored form."""
    total = fails = 0
    for (a, k), (pinned, zeros, segs) in sorted(C.items()):
        if (a, k) == (5, 1):
            # identically zero: verify d_1(0)|(5,v) == 0 on a grid beyond degree
            for v in range(0, 26):
                total += 1
                if diff0(1, 5, v) != 0:
                    fails += 1
            continue
        deg = len(pinned) - 1
        ys = [diff0(k, a, v) for v in range(deg + 2)]
        p = interp_newton(ys)
        for v in range(deg + 2, deg + 22):
            total += 1
            if peval(p, v) != diff0(k, a, v):
                fails += 1
        pin = [Fraction(c) for c in pinned]
        total += 1
        if p != pin:
            fails += 1
        # factored form expansion cross-check
        scalar, factors = FACTORED[(a, k)]
        prod = [Fraction(1)]
        for f in factors:
            prod = pmul(prod, [Fraction(c) for c in f])
        prod = pscale(prod, scalar)
        total += 1
        if prod != pin:
            fails += 1
    assert fails == 0, (fails, total)
    return {"total": total, "fails": fails}


def g2_chart():
    """Sign/zero chart for ALL integers v >= 0 via exact arithmetic:
    Cauchy bound B (all real roots |z| <= B) -> constant sign for v > B;
    exact evaluation at every integer in [0, R], R = floor(B)+1 > B."""
    total = fails = 0
    for (a, k), (pinned, zeros, segs) in sorted(C.items()):
        if (a, k) == (5, 1):
            for v in range(0, 30):
                total += 1
                if diff0(1, 5, v) != 0:
                    fails += 1
            continue
        check_chart_structure(zeros, segs, 30)
        p = [Fraction(c) for c in pinned]
        B = cauchy_bound(p)
        R = int(B) + 1  # R > B: no real roots beyond R, sign constant on [R, inf)
        computed_zeros = []
        for v in range(0, R + 1):
            total += 1
            val = peval(p, v)
            if val == 0:
                computed_zeros.append(v)
                if v not in zeros:
                    fails += 1
            else:
                s = "+" if val > 0 else "-"
                if chart_sign(segs, v) != s:
                    fails += 1
        total += 1
        if computed_zeros != sorted(set(zeros)):
            fails += 1
        # tail: sign at R equals sign on the whole last (open) segment
        total += 1
        valR = peval(p, R)
        if valR == 0 or chart_sign(segs, R) != ("+" if valR > 0 else "-"):
            fails += 1
        # all pinned zeros are within the exactly-checked range
        total += 1
        if any(z > R for z in zeros):
            fails += 1
    assert fails == 0, (fails, total)
    return {"total": total, "fails": fails}


def g3_sturm():
    """Independent path: exact Sturm root counts per unit interval must be
    consistent with the chart (odd count iff endpoint signs differ)."""
    total = fails = 0
    for (a, k), (pinned, zeros, segs) in sorted(C.items()):
        if (a, k) == (5, 1):
            continue
        p = [Fraction(c) for c in pinned]
        B = cauchy_bound(p)
        R = int(B) + 1
        chain = sturm_chain(p)
        for i in range(0, R):
            si, sj = peval(p, i), peval(p, i + 1)
            if si == 0 or sj == 0:
                continue
            total += 1
            cnt = sturm_count_open(chain, Fraction(i), Fraction(i + 1))
            flip = (si > 0) != (sj > 0)
            if (cnt % 2 == 1) != flip:
                fails += 1
            if cnt > len(p) - 1:
                fails += 1
        # no roots beyond R (Cauchy) cross-checked by Sturm on (R, R+1000)
        total += 1
        if sturm_count_open(chain, Fraction(R), Fraction(R + 1000)) != 0:
            fails += 1
    assert fails == 0, (fails, total)
    return {"total": total, "fails": fails}


def g4_tdeg():
    """Lemma T-DEG-SMALL + LEAD-T0 extension + V0-TOP.
    (i) a in {2,3}: d_5(0)|(a,v) == 240*v^3 as complete identity;
        d_k == 0 identically for k in {6,7,8} (interpolation to zero poly).
    (ii) a in {4,5}: d_k == 0 identically for k in [a+2, a+4].
    (iii) LEAD-T0 c_a formula holds verbatim at a in {4,5}:
        d_{a+1}(0)|(a,v) == (a+1)!*(2(v+1)^{a-4}v^3 - (v+1)^{a-1} - v^{a-1}).
    (iv) V0-TOP: d_{a+1}(0)|(a,0) == -(a+1)! for a in [2,8]."""
    total = fails = 0
    for a in (2, 3):
        ys = [diff0(5, a, v) for v in range(5)]
        p = interp_newton(ys)
        for v in range(5, 26):
            total += 1
            if peval(p, v) != diff0(5, a, v):
                fails += 1
        total += 1
        if p != [Fraction(0), Fraction(0), Fraction(0), Fraction(240)]:
            fails += 1
        for k in (6, 7, 8):
            ys = [diff0(k, a, v) for v in range(7)]
            p = interp_newton(ys)
            for v in range(7, 20):
                total += 1
                if peval(p, v) != diff0(k, a, v):
                    fails += 1
            total += 1
            if p != [Fraction(0)]:
                fails += 1
    for a in (4, 5):
        for k in range(a + 2, a + 5):
            npts = 8
            ys = [diff0(k, a, v) for v in range(npts)]
            p = interp_newton(ys)
            for v in range(npts, npts + 14):
                total += 1
                if peval(p, v) != diff0(k, a, v):
                    fails += 1
            total += 1
            if p != [Fraction(0)]:
                fails += 1
    # (iii) LEAD-T0 c_a extension
    for a in (4, 5):
        shift = 1 if TAMPER.get("c_exp") else 0
        e1 = a - 4 + shift
        one = [Fraction(1), 1]          # (v+1)
        vp1 = [Fraction(1), 1]
        for _ in range(e1 - 1):
            vp1 = pmul(vp1, [Fraction(1), 1])
        v3 = [Fraction(0), 0, 0, 1]
        term1 = pscale(pmul(vp1, v3), 2) if e1 >= 0 else None
        if e1 == 0:
            term1 = pscale(v3, 2)
        vp1b = [Fraction(1), 1]
        for _ in range(a - 2):
            vp1b = pmul(vp1b, [Fraction(1), 1])
        va = [Fraction(0), 1]
        for _ in range(a - 2):
            va = pmul(va, [Fraction(0), 1])
        c = padd(padd(term1, pscale(vp1b, -1)), pscale(va, -1))
        full = pscale(c, factorial(a + 1))
        pinned = [Fraction(x) for x in C[(a, a + 1)][0]]
        total += 1
        if full != pinned:
            fails += 1
    # (iv) V0-TOP
    for a in range(2, 9):
        total += 1
        expect = -(a + 1) * factorial(a) - (1 if TAMPER.get("v0top") else 0)
        if diff0(a + 1, a, 0) != expect:
            fails += 1
    assert fails == 0, (fails, total)
    return {"total": total, "fails": fails}


def g5_t1x():
    """K8404 T1-CLOSED cross-check: d_1(0)|(a,v) == 3(a-5)*prod_{i=0}^{a-2}(v-i)
    holds at a in {4,5} (identity); pinned witnesses that it FAILS at a in {2,3}."""
    total = fails = 0
    for a in (4, 5):
        prod = [Fraction(1)]
        for i in range(a - 1):
            prod = pmul(prod, [Fraction(-i), 1])
        form = pscale(prod, 3 * (a - 5))
        pinned = [Fraction(x) for x in C[(a, 1)][0]]
        if not pinned:
            pinned = [Fraction(0)]
        if form == [] :
            form = [Fraction(0)]
        total += 1
        if form != pinned:
            fails += 1
    # witnesses: closed form value != engine value
    wit = {(2, 4): (44, -36), (3, 2): (-4, -12)}
    for (a, v), (actual, formula) in wit.items():
        total += 1
        aw = actual + (1 if TAMPER.get("t1_witness") else 0)
        if diff0(1, a, v) != aw:
            fails += 1
        total += 1
        formv = 3 * (a - 5)
        for i in range(a - 1):
            formv *= (v - i)
        if formv != formula:
            fails += 1
    assert fails == 0, (fails, total)
    return {"total": total, "fails": fails}


def g6_band():
    """DK-ZEROS band consistency + complete extra-zero census.
    Band: d_k(0)|(a,v) == 0 for 0 <= v <= floor((a-1-k)/k) (all a in [2,5]).
    v = 0 is structural zero for k <= a (hand proof, V0 lemma); for k = a+1
    it is -(a+1)! (V0-TOP); for k > a+1 rows it matches the pinned chart.
    Extra zeros (v >= 1, v > band): exactly {(4,2): v=1} plus the degenerate
    identically-zero slice (5,1) (all v)."""
    total = fails = 0
    for a in (2, 3, 4, 5):
        for k in range(1, KMAX[a] + 1):
            band = (a - 1 - k) // k
            for v in range(0, 61):
                total += 1
                val = diff0(k, a, v)
                if v == 0:
                    if k <= a:
                        if val != 0:
                            fails += 1
                    elif k == a + 1:
                        if val != -(a + 1) * factorial(a):
                            fails += 1
                    else:
                        if val != 0:  # pinned: (2,4),(2,5),(3,5) all vanish at v=0
                            fails += 1
                elif 0 <= v <= band:
                    if val != 0:
                        fails += 1
                else:
                    is_extra = ((a, k) == (4, 2) and v == 1) or (a, k) == (5, 1)
                    if (val == 0) != is_extra:
                        fails += 1
    assert fails == 0, (fails, total)
    return {"total": total, "fails": fails}


def g7_census():
    """Grid census: every engine value on a in [2,5], k in [1,8], v in [0,80]
    matches the pinned chart (or the identically-zero rows)."""
    total = fails = 0
    for a in (2, 3, 4, 5):
        for k in range(1, 9):
            pinned = C.get((a, k))
            for v in range(0, 81):
                total += 1
                val = diff0(k, a, v)
                if pinned is None:
                    if val != 0:
                        fails += 1
                elif (a, k) == (5, 1):
                    if val != 0:
                        fails += 1
                else:
                    _, zeros, segs = pinned
                    if val == 0:
                        if v not in zeros:
                            fails += 1
                    else:
                        s = "+" if val > 0 else "-"
                        if chart_sign(segs, v) != s:
                            fails += 1
    assert fails == 0, (fails, total)
    return {"total": total, "fails": fails}


def g8_ak1():
    """a=k+1 and a=k+2 exception-row pins (v in [0,12] + eventual sign).
    Rows with a in {3,4,5} are part of T0-CORNER (proved); k in {5,6,7}
    a=k+1 rows are proved by T5/T6/T7-EXACT part (2); the rest is finite
    observation (explicitly labelled as such in the K item)."""
    total = fails = 0
    for k, (zeros, negs, ev) in sorted(AK1.items()):
        a = k + 1
        for v in range(0, 13):
            total += 1
            val = diff0(k, a, v)
            if TAMPER.get("ak1_flip") and k == 5 and v == 2:
                val = -val  # make the negative exception value positive
            if v in zeros:
                if val != 0:
                    fails += 1
            elif v in negs:
                if val >= 0:
                    fails += 1
            else:
                if val <= 0:
                    fails += 1
        for v in (30, 60, 120):
            total += 1
            val = diff0(k, a, v)
            if ev == "+" and val <= 0:
                fails += 1
            if ev == "-" and val >= 0:
                fails += 1
    for k, (zeros, negs) in sorted(AK2.items()):
        a = k + 2
        for v in range(0, 13):
            total += 1
            val = diff0(k, a, v)
            if v in zeros:
                if val != 0:
                    fails += 1
            elif v in negs:
                if val >= 0:
                    fails += 1
            else:
                if val <= 0:
                    fails += 1
    assert fails == 0, (fails, total)
    return {"total": total, "fails": fails}


def g9_tie():
    """Cross-lane tie: published a=k+1 exception pins (K8414/K8418/K8420)."""
    total = fails = 0
    for k, a, v, val in TIE:
        total += 1
        if diff0(k, a, v) != val:
            fails += 1
    # K8418-correcting pins: a=k+1 rows for k in {2,3,4} ARE negative at v=1
    for k, val in [(2, -16), (3, -144), (4, -1536)]:
        total += 1
        got = diff0(k, k + 1, 1)
        if TAMPER.get("k41_pin"):
            got = abs(got)
        if got != val:
            fails += 1
    assert fails == 0, (fails, total)
    return {"total": total, "fails": fails}


GATES = {
    "G1-IDENT": g1_ident,
    "G2-CHART": g2_chart,
    "G3-STURM": g3_sturm,
    "G4-TDEG": g4_tdeg,
    "G5-T1X": g5_t1x,
    "G6-BAND": g6_band,
    "G7-CENSUS": g7_census,
    "G8-AK1": g8_ak1,
    "G9-TIE": g9_tie,
}

TAMPERS = {
    "T1-CHART":   {"diff_sign": True},   # corrupt binomial sign -> G1/G7 fail
    "T2-ENGINE":  {"engine_t1": True},   # engine t1 +1 -> G1 fail
    "T3-CEXP":    {"c_exp": True},       # LEAD-T0 exponent a-4 -> a-3 -> G4 fail
    "T4-V0TOP":   {"v0top": True},       # -(a+1)! pin off by 1 -> G4 fail
    "T5-T1WIT":   {"t1_witness": True},  # K8404 witness value -> G5 fail
    "T6-AK1":     {"ak1_flip": True},    # k=5 exception set {1,2}->{1} -> G8 fail
    "T7-K41PIN":  {"k41_pin": True},     # flip sign of the K8418-correcting pin -> G9 fail
}
GATE_OF_TAMPER = {
    "T1-CHART": g7_census,
    "T2-ENGINE": g1_ident,
    "T3-CEXP": g4_tdeg,
    "T4-V0TOP": g4_tdeg,
    "T5-T1WIT": g5_t1x,
    "T6-AK1": g8_ak1,
    "T7-K41PIN": g9_tie,
}


def main():
    out = {"gates": {}, "tamper": {}, "ok": True}
    for name in ["G1-IDENT", "G2-CHART", "G3-STURM", "G4-TDEG", "G5-T1X",
                 "G6-BAND", "G7-CENSUS", "G8-AK1", "G9-TIE"]:
        try:
            res = GATES[name]()
            res["status"] = "PASS"
            out["gates"][name] = res
        except Exception as e:
            out["gates"][name] = {"status": "FAIL", "error": repr(e)}
            out["ok"] = False
    for tname, mods in TAMPERS.items():
        TAMPER.clear()
        TAMPER.update(mods)
        try:
            GATE_OF_TAMPER[tname]()
            out["tamper"][tname] = "NOT-DETECTED"
            out["ok"] = False
        except Exception:
            out["tamper"][tname] = "detected"
        finally:
            TAMPER.clear()
    out["claims"] = {
        "T0-CORNER": "complete sign/zero charts of d_k(0)|(a,v) for a in {2,3,4,5}, "
                     "k in [1,KMAX(a)], ALL integers v >= 0. Per-(a,k) complete "
                     "polynomial identity (G1, points > degree) + Cauchy-bound tail "
                     "constancy (G2) + independent Sturm root counts (G3). "
                     "21 rows: 17 new, (4,1)/(5,1) re-derive K8404, (4,5)/(5,6) "
                     "extend K8400 LEAD-T0 c_a to a in {4,5}.",
        "T-DEG-SMALL": "a in {2,3}: t-degree of NumL is 5 (not a+1), d_5(0)|(a,v) "
                       "= 240*v^3 exactly, d_k == 0 for k >= 6 (G4 complete "
                       "identities). Corrects the a >= 2 reading of K8400 "
                       "'d_k == 0 for k >= a+2' (valid only for a >= 4).",
        "V0-TOP": "d_{a+1}(0)|(a,0) = -(a+1)! for all a >= 2 (hand proof: v=0 "
                  "structural vanishing + t4 = (a+1)!; machine pins a in [2,8], G4).",
        "EXTRA-ZEROS": "beyond-band zeros in the corner: exactly (4,2) at v=1 "
                       "(band-tightness failure) + degenerate slice (5,1) == 0 (G6).",
        "AK1-UNIV": "every k >= 2 has an a=k+1 negative exception: k=2 at v=1 only; "
                    "k in {3,4} negative for ALL v >= 1; k in [5,13] exactly "
                    "{1,2} (k in {5,6,7} proved by T5/T6/T7-EXACT(2), k in [8,13] "
                    "finite observation, G8). Corrects K8418's parenthetical "
                    "'k in {2,3,4} has no exception' (G9 pins -16/-144/-1536).",
        "AK2-ROWS": "a=k+2 rows: k in {2,3} (=(4,2),(5,3)) violate (proved, corner); "
                    "k in [4,7] proved clean by T4..T7-EXACT; k=8 census clean; "
                    "k in [9,11] violate at v=1 (census, confirms K8411 G7-KMAP, G8).",
    }
    print(json.dumps(out, indent=1, default=str))
    with open(__file__.replace("scripts/verify_t0corner.py",
                              "output/t0corner_verification.json"), "w") as f:
        json.dump(out, f, indent=1, default=str)
    sys.exit(0 if out["ok"] else 1)


if __name__ == "__main__":
    main()
