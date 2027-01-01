#!/usr/bin/env python3
"""K8420 T-FACTOR-DOMAIN / T-FACTOR-UNIV verifier (stdlib only, deterministic, fail-closed).

Claims verified (all arithmetic exact via int / fractions.Fraction):

  DIVISIBILITY (universal, hand proof + machine):
    For all integers 1 <= t <= a-1, a >= 2:  W_{a,t}(v) = prod_{m=0}^{a-1-t}(tv-m)
    divides NumL_a(a,t,v) as a polynomial in v (exact division, zero remainder).
    Hand proof: multiset bookkeeping of the six terms' linear factors (tv-m);
    every term's factor multiset covers [0, a-1-t] (K8406 covering argument,
    valid for all a >= 2).

  T-FACTOR-DOMAIN (universal, hand proof + machine):
    For 1 <= t <= a-1:  NumL/W == Q_pub (the published K8406 formula)
    <=> a >= 4.  The failure set is exactly F = {(1,2),(1,3),(2,3)}.
    True quotients (pinned):
      (1,2): NumL_2(2,1,v)/v        = 4v^3 - 24v^2 + 40v - 21
      (1,3): NumL_3(3,1,v)/(v(v-1)) = 4v^2 - 24v + 30
      (2,3): NumL_3(3,2,v)/(2v)     = 8(v-2)(2v-1)^2 = 32v^3 - 96v^2 + 72v - 16
    Hand proof: per-term quotient analysis. t3,t4,t5,t6 quotients match the
    claimed contributions for ALL a >= 2. t1,t2 quotients match iff a >= 4
    (j-range [4,a-1] nonempty for a >= 5 with the i-part fully absorbed;
    a = 4 gives quotient [4-t,3]/[4-t,2] = A_t/B_t; a <= 3 leaves the extra
    factors [a-t,3]/[a-t,2] instead of [4-t,3]/[4-t,2]).

  T-FACTOR-UNIV (corrected universal, hand proof + machine):
    With A*_{t,a} = prod_{i=max(0,min(4-t,a-t))}^{3}(tv-i),
         B*_{t,a} = prod_{i=max(0,min(4-t,a-t))}^{2}(tv-i),
    NumL_a(a,t,v) = W * Q*_{a,t}(v) for ALL a >= 2, 1 <= t <= a-1, where
    Q* = (4A* + 2(t-1)t B*) L_t + t(a-t-2v) C_t - 2 D_{a,t} - (t-1)t E_{a,t}
    (all other factors as published). For a >= 4, min(4-t,a-t) = 4-t, so
    Q* = Q_pub: the published formula is exact on a >= 4 and this strictly
    repairs the K8406 domain claim "a >= 2" for the corrected formula.

  PER-TERM (heart of the hand proof, machine-checked per pair):
    t1/W = 4 A* L,  t2/W = 2(t-1)t B* L,  t3/W = -2tv C,  t4/W = (a-t)t C,
    t5/W = -2 D,    t6/W = -(t-1)t E      for ALL a >= 2, 1 <= t <= a-1.

  BOARD-ZEROS / DK-ZEROS at small a (direct engine, no T-FACTOR needed):
    NumL_a(a,t,v) = 0 for integers 0 <= v <= floor((a-1-t)/t), and
    d_k(0)|(a,v) = 0 for 0 <= v <= floor((a-1-k)/k), both for ALL a >= 2
    (a in {2,3} verified directly although the published Q formula fails there).

  WITNESSES (pinned): NumL != W*Q_pub at (t,a,v) = (1,2,1), (1,3,2), (2,3,2)
    with values (-1 vs -9), (-4 vs -12), (0 vs -128).
    Difference polynomials (exact factorizations, machine-pinned):
      (1,2): NumL - W*Q_pub = 4v(v-3)(v^2-3v+1)
      (1,3): NumL - W*Q_pub = 4v(v-1)(v-3)^2
      (2,3): NumL - W*Q_pub = 64v(v-1)^3
    Accidental coincidences (pinned observations): on F pairs the two sides
    also agree at isolated integer points (integer roots of the difference):
    (1,2): v in {0,3}; (1,3): v in {0,1,3}; (2,3): v in {0,1}.
    These do not affect the polynomial-level failure (G3).

  DEGREE NOTE: deg_v NumL_a(a,t,v) <= max(a,4) (t1 contributes
    max(0,a-4)+4, t3/t5 contribute a); e.g. deg_v NumL_2(2,1,v) = 4 > a.
    G7 interpolates with max(a,4)+2 points accordingly.

Any exception => FAIL (fail-closed). Tamper tests corrupt data and require failure.
"""
import json
import sys
from fractions import Fraction
from math import comb

TAMPER = {}

# ---------- inline exact engine (arithmetic identical to the published K8406 kit) ----------


def prodr(xs):
    r = 1
    for x in xs:
        r *= x
    return r


def NumL_a(a, t, v):
    """Integer engine: NumL_a(a,t,v) (identical to K8406 kit)."""
    N = t * (v + 1)
    tv = t * v
    t1 = prodr(N - j for j in range(4, a)) * prodr(tv - i for i in range(0, 4))
    t2 = (t - 1) * t * prodr(N - j for j in range(4, a)) * prodr(tv - i for i in range(0, 3))
    t3 = tv * prodr(N - j for j in range(1, a))
    t4 = (t - a) * t * prodr(N - j for j in range(1, a))
    t5 = prodr(tv - i for i in range(0, a))
    t6 = (t - 1) * t * prodr(tv - i for i in range(0, a - 1))
    return 4 * t1 + 2 * t2 - 2 * t3 - t4 - 2 * t5 - t6


def diff(k, t0, a, v):
    return sum((-1) ** (k - j) * comb(k, j) * NumL_a(a, t0 + j, v) for j in range(k + 1))


# ---------- exact univariate polynomials in v (list of Fractions, index = power) ----------

def ptrim(p):
    while p and p[-1] == 0:
        p = p[:-1]
    return p if p else [Fraction(0)]


def padd(p, q):
    r = [Fraction(0)] * max(len(p), len(q))
    for i, c in enumerate(p):
        r[i] += c
    for i, c in enumerate(q):
        r[i] += c
    return ptrim(r)


def pmul(p, q):
    r = [Fraction(0)] * (len(p) + len(q) - 1)
    for i, c in enumerate(p):
        if c == 0:
            continue
        for j, d in enumerate(q):
            r[i + j] += c * d
    return ptrim(r)


def pscale(p, s):
    return ptrim([c * s for c in p])


def peval(p, x):
    r = Fraction(0)
    for c in reversed(p):
        r = r * x + c
    return r


def plinear(c1, c0):
    return ptrim([Fraction(c0), Fraction(c1)])


def _reduce(fn, xs):
    it = iter(xs)
    r = next(it)
    for x in it:
        r = fn(r, x)
    return r


def numl_poly(a_, t_):
    """NumL_a(a,t,v) as exact polynomial in v (independent of the integer engine)."""
    N = plinear(t_, t_)   # t(v+1)
    tv = plinear(t_, 0)   # t v
    def pr(j_lo, j_hi, base):
        r = [Fraction(1)]
        for j in range(j_lo, j_hi):
            r = pmul(r, padd(base, plinear(0, -j)))
        return r
    P4 = pr(4, a_, N); P4t = pr(0, 4, tv); P3t = pr(0, 3, tv)
    P1 = pr(1, a_, N); Pa = pr(0, a_, tv); Pa1 = pr(0, a_ - 1, tv)
    t1 = pscale(pmul(P4, P4t), 4)
    t2 = pscale(pmul(P4, P3t), 2 * (t_ - 1) * t_)
    t3 = pscale(pmul(tv, P1), -2)
    t4 = pscale(P1, -(t_ - a_) * t_)
    t5 = pscale(Pa, -2)
    t6 = pscale(Pa1, -(t_ - 1) * t_)
    return ptrim(_reduce(padd, [t1, t2, t3, t4, t5, t6]))


def W_poly(a_, t_):
    r = [Fraction(1)]
    for m in range(0, a_ - t_):
        r = pmul(r, plinear(t_, -m))
    return r


def Q_poly(a_, t_):
    """Published K8406 Q_{a,t} formula as exact polynomial in v."""
    A = [Fraction(1)]
    for i in range(max(0, 4 - t_), 4):
        A = pmul(A, plinear(t_, -i))
    B = [Fraction(1)]
    for i in range(max(0, 4 - t_), 3):
        B = pmul(B, plinear(t_, -i))
    L = [Fraction(1)]
    for s in range(1, max(0, t_ - 4) + 1):
        L = pmul(L, plinear(t_, s))
    C = [Fraction(1)]
    for s in range(1, t_):
        C = pmul(C, plinear(t_, s))
    D = [Fraction(1)]
    for s in range(0, t_):
        D = pmul(D, padd(plinear(t_, t_), plinear(0, -a_ - s)))
    E = [Fraction(1)]
    for s in range(0, t_ - 1):
        E = pmul(E, padd(plinear(t_, t_), plinear(0, -a_ - s)))
    q1 = pmul(padd(pscale(A, 4), pscale(B, 2 * (t_ - 1) * t_)), L)
    q2 = pmul(C, ptrim([Fraction(t_ * (a_ - t_)), Fraction(-2 * t_)]))  # t(a-t-2v)
    q3 = pscale(D, -2)
    q4 = pscale(E, -(t_ - 1) * t_)
    return ptrim(_reduce(padd, [q1, q2, q3, q4]))


def pdivmod(num, den):
    num = num[:]
    q = [Fraction(0)] * max(0, len(num) - len(den) + 1)
    dn = den[-1]
    while len(num) >= len(den) and ptrim(num) != [Fraction(0)]:
        shift = len(num) - len(den)
        c = num[-1] / dn
        q[shift] = c
        for i, dc in enumerate(den):
            num[shift + i] -= c * dc
        num = ptrim(num)
    return ptrim(q), ptrim(num)


# ---------- refined (universal) Q formula ----------

def Qstar_poly(a_, t_):
    """Corrected-universal Q* formula: lower product limit max(0, min(4-t, a-t))."""
    lo = max(0, min(4 - t_, a_ - t_))
    A = [Fraction(1)]
    for i in range(lo, 4):
        A = pmul(A, plinear(t_, -i))
    B = [Fraction(1)]
    for i in range(lo, 3):
        B = pmul(B, plinear(t_, -i))
    L = [Fraction(1)]
    for s in range(1, max(0, t_ - 4) + 1):
        L = pmul(L, plinear(t_, s))
    C = [Fraction(1)]
    for s in range(1, t_):
        C = pmul(C, plinear(t_, s))
    D = [Fraction(1)]
    for s in range(0, t_):
        D = pmul(D, padd(plinear(t_, t_), plinear(0, -a_ - s)))
    E = [Fraction(1)]
    for s in range(0, t_ - 1):
        E = pmul(E, padd(plinear(t_, t_), plinear(0, -a_ - s)))
    q1 = pmul(padd(pscale(A, 4), pscale(B, 2 * (t_ - 1) * t_)), L)
    q2 = pmul(C, ptrim([Fraction(t_ * (a_ - t_)), Fraction(-2 * t_)]))
    q3 = pscale(D, -2)
    q4 = pscale(E, -(t_ - 1) * t_)
    p = ptrim(padd(padd(q1, q2), padd(q3, q4)))
    if TAMPER.get("qstar_publow") and a_ <= 3:
        # corrupt: use the published lower limit max(0,4-t) even for a<=3
        return Q_poly(a_, t_)
    if TAMPER.get("qstar") and (t_, a_) == (2, 3):
        p = padd(p, plinear(0, 1))
    return p


def term_polys(a_, t_):
    """The six terms of NumL_a(a,t,v) as exact polynomials in v."""
    N = plinear(t_, t_)
    tv = plinear(t_, 0)
    def pr(j_lo, j_hi, base):
        r = [Fraction(1)]
        for j in range(j_lo, j_hi):
            r = pmul(r, padd(base, plinear(0, -j)))
        return r
    P4 = pr(4, a_, N); P4t = pr(0, 4, tv); P3t = pr(0, 3, tv)
    P1 = pr(1, a_, N); Pa = pr(0, a_, tv); Pa1 = pr(0, a_ - 1, tv)
    t1 = pscale(pmul(P4, P4t), 4)
    t2 = pscale(pmul(P4, P3t), 2 * (t_ - 1) * t_)
    t3 = pscale(pmul(tv, P1), -2)
    t4 = pscale(P1, -(t_ - a_) * t_)
    t5 = pscale(Pa, -2)
    t6 = pscale(Pa1, -(t_ - 1) * t_)
    return [t1, t2, t3, t4, t5, t6]


def term_claimed_quotients(a_, t_):
    """Claimed per-term quotients (contribution to Q* after division by W)."""
    lo = max(0, min(4 - t_, a_ - t_))
    A = [Fraction(1)]
    for i in range(lo, 4):
        A = pmul(A, plinear(t_, -i))
    B = [Fraction(1)]
    for i in range(lo, 3):
        B = pmul(B, plinear(t_, -i))
    L = [Fraction(1)]
    for s in range(1, max(0, t_ - 4) + 1):
        L = pmul(L, plinear(t_, s))
    C = [Fraction(1)]
    for s in range(1, t_):
        C = pmul(C, plinear(t_, s))
    D = [Fraction(1)]
    for s in range(0, t_):
        D = pmul(D, padd(plinear(t_, t_), plinear(0, -a_ - s)))
    E = [Fraction(1)]
    for s in range(0, t_ - 1):
        E = pmul(E, padd(plinear(t_, t_), plinear(0, -a_ - s)))
    tv = plinear(t_, 0)
    q1 = pscale(pmul(A, L), 4)
    q2 = pscale(pmul(B, L), 2 * (t_ - 1) * t_)
    q3 = pscale(pmul(tv, C), -2)
    q4 = pscale(C, (a_ - t_) * t_)
    q5 = pscale(D, -2)
    q6 = pscale(E, -(t_ - 1) * t_)
    if TAMPER.get("term_t5") and a_ <= 6:
        q5 = pscale(E, -2)  # corrupt: D -> E
    return [q1, q2, q3, q4, q5, q6]


TRUE_QUOT = {
    (1, 2): [Fraction(-21), Fraction(40), Fraction(-24), Fraction(4)],
    (1, 3): [Fraction(30), Fraction(-24), Fraction(4)],
    (2, 3): [Fraction(-16), Fraction(72), Fraction(-96), Fraction(32)],
}

A_MAX_DIV = 50      # G1/G2/G3 range
A_MAX_TERM = 40      # G4 range
A_MAX_ENG = 40       # G5 range
A_MAX_ZER = 30       # G6 range
A_MAX_INTERP = 18    # G7 range

GATES = {}


def gate(name):
    def deco(fn):
        GATES[name] = fn
        return fn
    return deco


@gate("G1-DIV")
def g1():
    """Universal divisibility: exact division NumL/W has zero remainder.
    Complete per-pair proof for a in [2,50], all 1<=t<=a-1."""
    total = fails = 0
    for a in range(2, A_MAX_DIV + 1):
        for t in range(1, a):
            num = numl_poly(a, t)
            if TAMPER.get("numl_poly"):
                num = padd(num, plinear(0, 1))
            _, r = pdivmod(num, W_poly(a, t))
            if r != [Fraction(0)]:
                fails += 1
            total += 1
    assert fails == 0 and total == 1225, (fails, total)
    return {"total": total, "fails": fails}


@gate("G2-UNIV")
def g2():
    """T-FACTOR-UNIV: quotient == Q* (corrected formula) for ALL a in [2,50].
    Complete per-pair polynomial proof."""
    total = fails = 0
    for a in range(2, A_MAX_DIV + 1):
        for t in range(1, a):
            q, r = pdivmod(numl_poly(a, t), W_poly(a, t))
            if r != [Fraction(0)] or q != Qstar_poly(a, t):
                fails += 1
            total += 1
    assert fails == 0 and total == 1225, (fails, total)
    return {"total": total, "fails": fails}


@gate("G3-DOMAIN")
def g3():
    """Published-formula domain: NumL/W == Q_pub <=> a >= 4.
    Failure set exactly {(1,2),(1,3),(2,3)}; true quotients pinned."""
    fails = []
    for a in range(2, A_MAX_DIV + 1):
        for t in range(1, a):
            q, _ = pdivmod(numl_poly(a, t), W_poly(a, t))
            ok = (q == Q_poly(a, t))
            if TAMPER.get("domain45"):
                expected = (a >= 5)
            else:
                expected = (a >= 4)
            if ok != expected:
                fails.append((t, a, "pub-domain"))
            if (t, a) in TRUE_QUOT:
                tq = TRUE_QUOT[(t, a)]
                if TAMPER.get("truequot"):
                    tq = padd(tq, plinear(0, 1))
                if q != tq:
                    fails.append((t, a, "true-quot-pin"))
            elif a <= 3:
                fails.append((t, a, "missing-pin"))
    # factored forms of the true quotients and difference polynomials
    f = pscale(pmul(plinear(1, -2), pmul(plinear(2, -1), plinear(2, -1))), 8)
    q23, _ = pdivmod(numl_poly(3, 2), W_poly(3, 2))
    if f != q23:
        fails.append((2, 3, "factored-form"))
    # difference polynomials D = NumL - W*Q_pub (exact factorizations)
    diffs = {
        (1, 2): pscale(pmul(plinear(1, 0), pmul(plinear(1, -3),
                     [Fraction(1), Fraction(-3), Fraction(1)])), 4),
        (1, 3): pscale(pmul(plinear(1, 0), pmul(plinear(1, -1),
                     pmul(plinear(1, -3), plinear(1, -3)))), 4),
        (2, 3): pscale(pmul(plinear(1, 0), pmul(plinear(1, -1),
                     pmul(plinear(1, -1), plinear(1, -1)))), 64),
    }
    for (t_, a_), fac in diffs.items():
        D = padd(numl_poly(a_, t_), pscale(pmul(W_poly(a_, t_), Q_poly(a_, t_)), -1))
        if D != fac:
            fails.append((t_, a_, "diff-factorization"))
    assert len(fails) == 0, fails[:10]
    return {"fails": 0, "pairs": 1225, "failure_set": sorted(TRUE_QUOT)}


@gate("G4-TERM")
def g4():
    """Per-term quotient identity (the multiset bookkeeping), per pair complete:
    t_i / W == claimed contribution for all six terms, a in [2,40]."""
    total = fails = 0
    for a in range(2, A_MAX_TERM + 1):
        for t in range(1, a):
            W = W_poly(a, t)
            terms = term_polys(a, t)
            claims = term_claimed_quotients(a, t)
            for ti, ci in zip(terms, claims):
                q, r = pdivmod(ti, W)
                if r != [Fraction(0)] or q != ci:
                    fails += 1
                total += 1
    assert fails == 0 and total == 6 * 780, (fails, total)
    return {"total": total, "fails": fails}


@gate("G5-ENGINE")
def g5():
    """Independent integer path: engine NumL == W*Q* at integer points
    (a in [2,40], v in [0,50]); engine == W*Q_pub exactly on non-F pairs;
    witness values pinned; accidental coincidences pinned as observations."""
    total = fails = 0
    wits = {(1, 2, 1): (-1, -9), (1, 3, 2): (-4, -12), (2, 3, 2): (0, -128)}
    coinc = {(1, 2, 0): 0, (1, 2, 3): -27, (1, 3, 0): 0, (1, 3, 1): 0,
             (1, 3, 3): -36, (2, 3, 0): 0, (2, 3, 1): -16}
    for a in range(2, A_MAX_ENG + 1):
        for t in range(1, a):
            Qs = Qstar_poly(a, t)
            Qp = Q_poly(a, t)
            onF = (t, a) in TRUE_QUOT
            for v in range(0, 51):
                Wv = prodr(t * v - m for m in range(0, a - t))
                eng = NumL_a(a, t, v) + (1 if TAMPER.get("engine") else 0)
                qs = peval(Qs, Fraction(v))
                qp = peval(Qp, Fraction(v))
                assert qs.denominator == 1 and qp.denominator == 1
                if eng != Wv * int(qs):
                    fails += 1
                # published formula: must match the engine at EVERY integer
                # point iff (t,a) not in F (polynomial identity vs failure)
                pub_ok = (eng == Wv * int(qp))
                if onF:
                    # on F pairs agreement is allowed only at the pinned
                    # accidental coincidences
                    if pub_ok and (t, a, v) not in coinc:
                        fails += 1
                    if (not pub_ok) and (t, a, v) in coinc:
                        fails += 1
                else:
                    if not pub_ok:
                        fails += 1
                if (t, a, v) in wits:
                    we, wp = wits[(t, a, v)]
                    if TAMPER.get("witness"):
                        we += 1
                    if eng != we or Wv * int(qp) != wp:
                        fails += 1
                if (t, a, v) in coinc:
                    if eng != coinc[(t, a, v)]:
                        fails += 1
                total += 1
    assert fails == 0 and total == 39780, (fails, total)
    return {"total": total, "fails": fails}


@gate("G6-ZEROS")
def g6():
    """BOARD-ZEROS and DK-ZEROS hold for ALL a >= 2 (direct engine), including
    a in {2,3} where the published Q formula fails. a in [2,30], all t, k."""
    bad = total = 0
    for a in range(2, A_MAX_ZER + 1):
        for t in range(1, a):
            zhi = (a - 1 - t) // t + (1 if TAMPER.get("zhi") else 0)
            for v in range(0, zhi + 1):
                total += 1
                if NumL_a(a, t, v) != 0:
                    bad += 1
        for k in range(1, a):
            zhi = (a - 1 - k) // k
            for v in range(0, zhi + 1):
                total += 1
                d = sum((-1) ** (k - j) * comb(k, j) * NumL_a(a, j, v)
                        for j in range(k + 1))
                if d != 0:
                    bad += 1
    assert bad == 0 and total > 0, (bad, total)
    return {"total": total, "bad": bad}


@gate("G7-INTERP")
def g7():
    """Independent polynomial path: interpolate NumL in v from integer engine
    values (Newton divided differences, degree a+1 => a+2 points) and compare
    with the direct polynomial construction. a in [2,18], all t."""
    fails = total = 0
    for a in range(2, A_MAX_INTERP + 1):
        for t in range(1, a):
            n = max(a, 4) + 2  # deg_v NumL <= max(a,4) -> max(a,4)+1 points, +1 margin
            xs = list(range(n))
            ys = [Fraction(NumL_a(a, t, x)) for x in xs]
            # Newton divided differences
            coef = ys[:]
            for j in range(1, n):
                for i in range(n - 1, j - 1, -1):
                    coef[i] = (coef[i] - coef[i - 1]) / Fraction(xs[i] - xs[i - j])
            # expand in v
            p = [Fraction(0)]
            basis = [Fraction(1)]
            poly_basis = [[Fraction(1)]]
            for j in range(1, n):
                nb = pmul(poly_basis[-1], plinear(1, -xs[j - 1]))
                poly_basis.append(nb)
            for j in range(n):
                p = padd(p, pscale(poly_basis[j], coef[j]))
            if p != numl_poly(a, t):
                fails += 1
            total += 1
    assert fails == 0 and total == 153, (fails, total)
    return {"total": total, "fails": fails}


TAMPERS = {
    "T1-PUBLOW": {"qstar_publow": True},   # published lower limit for a<=3 -> G2 must fail
    "T2-TRUEQ":  {"truequot": True},        # corrupt pinned true quotient -> G3 fail
    "T3-WITNESS": {"witness": True},        # corrupt witness value -> G5 fail
    "T4-ENGINE": {"engine": True},          # engine +1 -> G5 fail
    "T5-NUMLPOLY": {"numl_poly": True},     # polynomial +1 -> G1 fail (divisibility)
    "T6-DOM45":  {"domain45": True},        # claim a>=5 instead of a>=4 -> G3 fail
    "T7-TERMT5": {"term_t5": True},         # corrupt t5 contribution -> G4 fail
}
GATE_OF_TAMPER = {
    "T1-PUBLOW": g2, "T2-TRUEQ": g3, "T3-WITNESS": g5, "T4-ENGINE": g5,
    "T5-NUMLPOLY": g1, "T6-DOM45": g3, "T7-TERMT5": g4,
}


def main():
    out = {"gates": {}, "tamper": {}, "ok": True}
    for name in ["G1-DIV", "G2-UNIV", "G3-DOMAIN", "G4-TERM", "G5-ENGINE",
                 "G6-ZEROS", "G7-INTERP"]:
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
        "DIVISIBILITY": "universal hand proof (multiset covering); machine-complete a in [2,50] (G1)",
        "T-FACTOR-DOMAIN": "NumL/W == Q_pub <=> a >= 4; failure set exactly {(1,2),(1,3),(2,3)}; "
                           "hand proof per-term (t1/t2 quotient needs a>=4; t3..t6 always); "
                           "machine-complete a in [2,50] (G3), witnesses pinned (G5)",
        "T-FACTOR-UNIV": "corrected Q* (A*/B* lower limit max(0,min(4-t,a-t))) valid for ALL a>=2; "
                         "machine-complete a in [2,50] (G2); per-term identities G4; "
                         "independent engine path G5; independent interpolation path G7",
        "BOARD-ZEROS/DK-ZEROS": "hold for ALL a>=2 (a in {2,3} direct engine, G6)",
    }
    print(json.dumps(out, indent=1, default=str))
    with open(__file__.replace("scripts/verify_tfactordomain.py",
                               "output/tfactordomain_verification.json"), "w") as f:
        json.dump(out, f, indent=1, default=str)
    sys.exit(0 if out["ok"] else 1)


if __name__ == "__main__":
    main()
