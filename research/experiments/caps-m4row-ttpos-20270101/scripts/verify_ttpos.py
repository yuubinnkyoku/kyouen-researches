#!/usr/bin/env python3
"""K8438 kit: Theorem TT-POS-4-12 - Conjecture TT-POSITIVITY (K8406) proved
for all t in [4,12], on the corrected domain a >= max(6, t+1).

Claim: for every integer t with 4 <= t <= 12, every integer a >= max(6, t+1)
(t=4: a >= 6; t in [5,12]: a >= t+1), and every integer
v >= floor((a-1-t)/t) + 1:  NumL_a(a,t,v) > 0.

Together with K8406 (t in {1,2,3}) this proves Conjecture TT-POSITIVITY for
all t in [1,12].  The literal "a >= 6" phrasing of the conjecture is FALSE
for t >= 6 (counterexamples at a <= t are recorded in G6); the correct
domain is a >= max(6, t+1), which coincides with the K8406 G3 census domain
(t in [1,10], a in [max(6,t+1),40], v in [thr,60]: exactly 18306 points).

Proof structure (all steps machine-verified here; hand parts noted):
  (P1) NumL = W * Q  (K8406 T-FACTOR, published hand proof; re-verified here
       per (t,a) by exact polynomial division, gate G1).
  (P2) W > 0 on the integer domain: every factor tv - m (0 <= m <= a-1-t)
       satisfies tv - m >= tv - (a-1-t) >= 1 (hand; gate G5 checks it).
  (P3) Substitution z := tv - (a-1-t).  For integer v >= thr+1, z is an
       integer >= 1 (hand; gate G5).  Under tv = a-1-t+z every factor of
       the published Q formula becomes an integer linear form in (a,z), so
       G_t(a,z) := Q_{a,t}(v)|_{tv=a-1-t+z} is an integer-coefficient
       bivariate polynomial (gate G2 cross-checks it against the univariate
       Q formula on a grid).
  (P4) Coefficient gate (G3): for t in [5,12] every z-coefficient D_{t,k}(a)
       satisfies D_{t,k}(a) >= 0 for all integers a >= t+3, and the lead
       [z^{t-1}]G = 3t(a-5) > 0 for a >= 6; for t=4 the coefficients are
       >= 0 for all a >= 6 (the z^2 coefficient vanishes at a=6).
       Hence G > 0 for all integers z >= 1, a >= t+3 (t=4: a >= 6).
       Each nonnegativity claim is proved by a recursive monotonicity
       certificate (see cert.py logic below): p(a) >= 0 for all integers
       a >= A0 follows from lead(p) > 0, p' > 0 on reals >= A1 (recursive),
       p increasing on [A1, inf), and direct evaluation on [A0, max(A1,A0)].
  (P5) Exceptional rows (G4): a = t+1 and a = t+2 for t in [5,12]
       (thr+1 = 1 there): Q_{a,t}(v) > 0 for all integers v >= 1, by the
       same recursive monotonicity certificate applied to the univariate
       Q_{a,t}.  (t=4 needs no exception: a=6 is covered by G3.)
  (P6) Conclusion: NumL = W*Q > 0 on the stated domain (G5 census +
       G1/G3/G4 certificates).  Boundary counterexamples in G6 show the
       domain is sharp: NumL(5,4,v) < 0 for all v >= 1 (t=4, a=5=t+1) and
       NumL(a,t,1) < 0 for 6 <= a=t <= 12.

Development note (recorded in the item/log): the first implementation of
the univariate Q formula dropped the factor t on the C_t term; the
bivariate-vs-univariate cross-check grid (G2) caught it because the two
sides then disagreed everywhere except where (a-t-2v)*C_t = 0.

stdlib only, exact integer/Fraction arithmetic, deterministic, fail-closed.
Usage: verify_ttpos.py             normal run
       verify_ttpos.py --self-test  tamper detection (all must be caught)
"""
import json
import sys
import os
from fractions import Fraction

# ---------------------------------------------------------------- engine

def NumL(a, t, v):
    """Published 6-term engine for NumL_a(a,t,v), exact integers."""
    N = t * (v + 1)
    tv = t * v
    def pr(seq):
        r = 1
        for x in seq:
            r *= x
        return r
    t1 = pr(N - j for j in range(4, a)) * pr(tv - i for i in range(0, 4))
    t2 = (t - 1) * t * pr(N - j for j in range(4, a)) * pr(tv - i for i in range(0, 3))
    t3 = tv * pr(N - j for j in range(1, a))
    t4 = (t - a) * t * pr(N - j for j in range(1, a))
    t5 = pr(tv - i for i in range(0, a))
    t6 = (t - 1) * t * pr(tv - i for i in range(0, a - 1))
    return 4 * t1 + 2 * t2 - 2 * t3 - t4 - 2 * t5 - t6

# ------------------------------------------------- univariate poly utils
# coefficient lists, low-to-high, exact ints

def upmul(p, q):
    r = [0] * (len(p) + len(q) - 1)
    for i, cp in enumerate(p):
        if cp:
            for j, cq in enumerate(q):
                r[i + j] += cp * cq
    return r

def upadd(p, q):
    n = max(len(p), len(q))
    r = [0] * n
    for i, c in enumerate(p):
        r[i] += c
    for i, c in enumerate(q):
        r[i] += c
    return r

def upscale(p, lam):
    return [lam * c for c in p]

def upeval(p, x):
    s = 0
    for c in reversed(p):
        s = s * x + c
    return s

def upder(p):
    return [i * p[i] for i in range(1, len(p))] or [0]

def uptrim(p):
    q = list(p)
    while q and q[-1] == 0:
        q.pop()
    return q or [0]

def updiv(p, q):
    """exact division of polys with integer coeffs; returns (quotient, rem)
    with Fraction coefficients; rem must be [0]."""
    p = [Fraction(c) for c in p]
    q = [Fraction(c) for c in q]
    assert q[-1] != 0
    quo = [Fraction(0)] * max(len(p) - len(q) + 1, 1)
    r = list(p)
    for i in range(len(p) - 1, len(q) - 2, -1):
        c = r[i] / q[-1]
        quo[i - (len(q) - 1)] = c
        for j in range(len(q)):
            r[i - (len(q) - 1) + j] -= c * q[j]
    return quo, r[:len(q) - 1]

# ------------------------------------------- published Q formula (K8406)

def Q_univariate(a, t):
    """Q_{a,t}(v) as a univariate integer-coefficient polynomial in v.
    Q = (4A + 2(t-1)t B) L + t(a-t-2v) C - 2D - (t-1)t E
    A = prod_{i=max(0,4-t)}^{3} (tv-i),  B = prod_{i=max(0,4-t)}^{2} (tv-i),
    L = prod_{s=1}^{t-4} (tv+s),  C = prod_{s=1}^{t-1} (tv+s),
    D = prod_{s=0}^{t-1} (t(v+1)-a-s),  E = prod_{s=0}^{t-2} (t(v+1)-a-s).
    """
    def pr(fs):
        r = [1]
        for f in fs:
            r = upmul(r, f)
        return r
    lin = lambda alpha, beta: [beta, alpha]  # alpha*v + beta
    A = pr([lin(t, -i) for i in range(max(0, 4 - t), 4)])
    B = pr([lin(t, -i) for i in range(max(0, 4 - t), 3)])
    L = pr([lin(t, s) for s in range(1, t - 3)])
    C = pr([lin(t, s) for s in range(1, t)])
    D = pr([lin(t, t - a - s) for s in range(0, t)])
    E = pr([lin(t, t - a - s) for s in range(0, t - 1)])
    return upadd(
        upadd(upscale(upmul(A, L), 4), upscale(upmul(B, L), 2 * (t - 1) * t)),
        upadd(upadd(upscale(upmul(lin(-2 * t, t * (a - t)), C), 1), upscale(D, -2)),
              upscale(E, -(t - 1) * t)))

def W_univariate(a, t):
    """W_{a,t}(v) = prod_{m=0}^{a-1-t} (tv-m)."""
    r = [1]
    for m in range(0, a - 1 - t + 1):
        r = upmul(r, [ -m, t ])
    return r

def NumL_poly(a, t):
    """NumL_a(a,t,v) as a univariate polynomial in v (from the 6-term def)."""
    def pr(fs):
        r = [1]
        for f in fs:
            r = upmul(r, f)
        return r
    lin = lambda alpha, beta: [beta, alpha]
    Nj = pr([lin(t, t - j) for j in range(4, a)])       # prod (N-j)
    Nj1 = pr([lin(t, t - j) for j in range(1, a)])       # prod_{j=1}^{a-1} (N-j)
    tvi4 = pr([lin(t, -i) for i in range(0, 4)])
    tvi3 = pr([lin(t, -i) for i in range(0, 3)])
    tva = pr([lin(t, -i) for i in range(0, a)])
    tva1 = pr([lin(t, -i) for i in range(0, a - 1)])
    t1 = upmul(Nj, tvi4)
    t2 = upscale(upmul(Nj, tvi3), (t - 1) * t)
    t3 = upmul([0, t], Nj1)                              # tv * prod
    t4 = upscale(Nj1, (t - a) * t)                       # (t-a)t * prod
    t5 = tva
    t6 = upscale(tva1, (t - 1) * t)
    return upadd(upadd(upscale(t1, 4), upscale(t2, 2)),
                 upadd(upadd(upscale(t3, -2), upscale(t4, -1)),
                       upadd(upscale(t5, -2), upscale(t6, -1))))

# -------------------------------------------- bivariate (a, z) machinery
# dict {(i,j): int} for a^i z^j

def bmul(p, q):
    r = {}
    for (i1, j1), c1 in p.items():
        for (i2, j2), c2 in q.items():
            k = (i1 + i2, j1 + j2)
            r[k] = r.get(k, 0) + c1 * c2
    return {k: c for k, c in r.items() if c}

def badd(p, q):
    r = dict(p)
    for k, c in q.items():
        r[k] = r.get(k, 0) + c
    return {k: c for k, c in r.items() if c}

def bscale(p, lam):
    return {k: lam * c for k, c in p.items() if lam * c}

def blin(ca, cz, cc):
    r = {}
    if ca:
        r[(1, 0)] = ca
    if cz:
        r[(0, 1)] = cz
    if cc:
        r[(0, 0)] = cc
    return r

def bprod(factors):
    r = {(0, 0): 1}
    for f in factors:
        r = bmul(r, f)
    return r

def beval(G, a, z):
    return sum(c * a**i * z**j for (i, j), c in G.items())

def G_bivariate(t):
    """G_t(a,z) = Q_{a,t}(v) under tv = a-1-t+z.
    Every factor of the published Q formula becomes an integer linear
    form in (a,z): tv-i -> a+z-1-t-i, tv+s -> a+z-1-t+s,
    t(v+1)-a-s -> z-1-s, t(a-t-2v) -> (t-2)a-2z-t^2+2t+2."""
    A = bprod([blin(1, 1, -1 - t - i) for i in range(max(0, 4 - t), 4)])
    B = bprod([blin(1, 1, -1 - t - i) for i in range(max(0, 4 - t), 3)])
    L = bprod([blin(1, 1, -1 - t + s) for s in range(1, t - 3)])
    C = bprod([blin(1, 1, -1 - t + s) for s in range(1, t)])
    D = bprod([blin(0, 1, -1 - s) for s in range(0, t)])
    E = bprod([blin(0, 1, -1 - s) for s in range(0, t - 1)])
    psi = blin(t - 2, -2, -t * t + 2 * t + 2)
    return badd(
        badd(bscale(bmul(A, L), 4), bscale(bmul(B, L), 2 * (t - 1) * t)),
        badd(badd(bmul(psi, C), bscale(D, -2)), bscale(E, -(t - 1) * t)))

def z_coeff_polys(G):
    """z-coefficients D_k(a) as univariate integer polys in a, k=0..zdeg."""
    maxj = max(j for (i, j) in G)
    out = []
    for k in range(maxj + 1):
        d = {}
        for (i, j), c in G.items():
            if j == k:
                d[i] = d.get(i, 0) + c
        if d:
            deg = max(d)
            out.append([d.get(i, 0) for i in range(deg + 1)])
        else:
            out.append([0])
    return out

def G_sub_a(G, a0):
    """Substitute a = a0: univariate integer poly in z."""
    maxj = max(j for (i, j) in G)
    cl = [0] * (maxj + 1)
    for (i, j), c in G.items():
        cl[j] += c * a0**i
    return cl

# --------------------------- recursive monotonicity positivity certificate

CAP = 100000

def cert_pos_real_thresh(q, strict):
    """Integer A with q(x) > 0 (strict) resp. q(x) >= 0 (not strict) for all
    REAL x >= A, or None.  Recursion: lead>0, q' > 0 on reals >= A2 (call),
    q increasing there, scan integers for the first witness."""
    q = uptrim(q)
    if len(q) - 1 == 0:
        if strict:
            return 0 if q[0] > 0 else None
        return 0 if q[0] >= 0 else None
    if q[-1] <= 0:
        return None
    A2 = cert_pos_real_thresh(upder(q), True)
    if A2 is None:
        return None
    A = max(A2, 0)
    steps = 0
    while (upeval(q, A) <= 0) if strict else (upeval(q, A) < 0):
        A += 1
        steps += 1
        if steps > CAP:
            return None
    return A

def cert_pos_int(p, A0, strict):
    """Prove p(a) > 0 (strict) resp. >= 0 (not) for all INTEGERS a >= A0.
    Complete method: lead>0; p' > 0 on reals >= A1 (recursive certificate);
    p increasing on [A1,inf); direct evaluation on the finite range
    [A0, max(A1,A0)].  Returns True/False."""
    p = uptrim(p)
    if len(p) - 1 == 0:
        return (p[0] > 0) if strict else (p[0] >= 0)
    if p[-1] <= 0:
        return False
    A1 = cert_pos_real_thresh(upder(p), True)
    if A1 is None:
        return False
    for a in range(A0, max(A1, A0) + 1):
        val = upeval(p, a)
        if (val <= 0) if strict else (val < 0):
            return False
    return True

# ------------------------------------------------------------------ gates

def thr(a, t):
    return (a - 1 - t) // t

def domain_a_min(t):
    return 6 if t == 4 else t + 1

def gate_G1():
    """T-FACTOR re-verification: per (t,a), exact division NumL/W has zero
    remainder and quotient equals the published Q formula."""
    n = 0
    for t in range(4, 13):
        for a in range(domain_a_min(t), t + 23):
            P = NumL_poly(a, t)
            W = W_univariate(a, t)
            quo, rem = updiv(P, W)
            assert all(c == 0 for c in rem), f"G1 rem t={t} a={a}"
            Qf = Q_univariate(a, t)
            qtrim = [Fraction(c) for c in uptrim([int(c) for c in quo])]
            # quo may have trailing zeros; normalize both
            qn = list(quo)
            while len(qn) > 1 and qn[-1] == 0:
                qn.pop()
            qf = [Fraction(c) for c in Qf]
            while len(qf) > 1 and qf[-1] == 0:
                qf.pop()
            assert qn == qf, f"G1 quo t={t} a={a}"
            n += 1
    return n

def gate_G2():
    """Bivariate G cross-check against the univariate Q formula:
    G_t(a,z) == Q_{a,t}((a-1-t+z)/t) exactly (Fraction) on a grid."""
    n = 0
    for t in range(4, 13):
        G = G_bivariate(t)
        for a in range(domain_a_min(t), t + 20):
            Q = Q_univariate(a, t)
            for z in range(1, 25):
                vv = Fraction(a - 1 - t + z, t)
                val = sum(Fraction(c) * vv**i for i, c in enumerate(Q))
                assert beval(G, a, z) == val, f"G2 t={t} a={a} z={z}"
                n += 1
    return n

def gate_G3():
    """Coefficient gate: for t in [5,12] every z-coefficient D_{t,k}(a) >= 0
    for all integers a >= t+3; for t=4 for all a >= 6 (z^2 coeff vanishes
    at a=6, so non-strict).  Lead [z^{t-1}]G = 3t(a-5) > 0 for a >= 6."""
    n = 0
    for t in range(4, 13):
        G = G_bivariate(t)
        zs = z_coeff_polys(G)
        assert len(zs) == t, f"G3 zdeg t={t}"
        A0 = 6 if t == 4 else t + 3
        for k, p in enumerate(zs):
            if k == t - 1:
                # lead: verify it equals 3t(a-5)
                assert p == [-15 * t, 3 * t], f"G3 lead t={t}: {p}"
                assert upeval(p, 6) > 0
                n += 1
                continue
            assert cert_pos_int(p, A0, False), f"G3 coeff t={t} k={k} A0={A0}"
            n += 1
    return n

def gate_G4():
    """Exceptional rows a=t+1, a=t+2 for t in [5,12]: Q_{a,t}(v) > 0 for all
    integers v >= 1 (threshold+1 = 1 there), by monotonicity certificate."""
    n = 0
    for t in range(5, 13):
        for a in (t + 1, t + 2):
            Q = Q_univariate(a, t)
            assert cert_pos_int(Q, 1, True), f"G4 t={t} a={a}"
            n += 1
    return n

def gate_G5():
    """Census: NumL > 0 on the theorem domain grid + sparse large points;
    W factor positivity; z >= 1 correspondence; NumL == W*Q numerically."""
    n = 0
    for t in range(4, 13):
        for a in range(domain_a_min(t), 61):
            t0 = thr(a, t)
            # boundary: v = t0 gives W = 0 hence NumL = 0 (domain is sharp)
            assert NumL(a, t, t0) == 0, f"G5 zero-boundary t={t} a={a} v={t0}"
            n += 1
            for v in range(t0 + 1, t0 + 41):
                val = NumL(a, t, v)
                assert val > 0, f"G5 sign t={t} a={a} v={v}"
                # W factor positivity
                for m in range(0, a - t):
                    assert t * v - m >= 1, f"G5 Wfactor t={t} a={a} v={v}"
                # z correspondence
                z = t * v - (a - 1 - t)
                assert z >= 1, f"G5 z t={t} a={a} v={v}"
                # NumL == W*Q numerically
                W = W_univariate(a, t)
                Q = Q_univariate(a, t)
                assert val == upeval(W, v) * upeval(Q, v), f"G5 WQ t={t} a={a} v={v}"
                n += 1
    # sparse large points
    for (t, a, vlo, span) in ((4, 200, None, 6), (8, 200, None, 6), (12, 200, None, 6),
                             (12, 1000, None, 4), (5, 500, None, 5)):
        t0 = thr(a, t)
        for v in range(t0 + 1, t0 + 1 + span):
            assert NumL(a, t, v) > 0, f"G5 sparse t={t} a={a} v={v}"
            n += 1
    return n

def gate_G6():
    """Boundary counterexamples (finite recorded facts): the literal
    'a >= 6' domain of TT-POSITIVITY is false for t >= 6 at a <= t, and
    t=4 fails at a=5.  The corrected domain a >= max(6,t+1) is sharp."""
    n = 0
    # t=4, a=5 (=t+1): negative for all v >= 1 (first few recorded)
    for v in (1, 2, 3, 10, 50):
        assert NumL(5, 4, v) < 0, f"G6 t4a5 v={v}"
        n += 1
    # a = t rows: v=0 is a structural zero (t4 prefactor t-a = 0 and every
    # other term carries a tv factor); v=1 is negative for t in {6,7} and
    # positive for t in [8,12] (recorded facts)
    for t in range(6, 13):
        assert NumL(t, t, 0) == 0, f"G6 a=t v=0 t={t}"
        n += 1
    for t in (6, 7):
        assert NumL(t, t, 1) < 0, f"G6 a=t v=1 t={t}"
        n += 1
    for t in range(8, 13):
        assert NumL(t, t, 1) > 0, f"G6 a=t v=1 positive t={t}"
        n += 1
    # a < t examples
    assert NumL(6, 10, 1) < 0
    assert NumL(6, 12, 1) < 0
    n += 2
    # K8406 G3 census-domain consistency: exactly 18306 points
    cnt = 0
    for t in range(1, 11):
        for a in range(max(6, t + 1), 41):
            cnt += 60 - thr(a, t)   # v in [thr+1, 60]
    assert cnt == 18306, f"G6 census count {cnt}"
    n += 1
    return n

GATES = [
    ("G1-TFACTOR", "gate_G1"),
    ("G2-BSUB", "gate_G2"),
    ("G3-COEF", "gate_G3"),
    ("G4-EXC", "gate_G4"),
    ("G5-CENSUS", "gate_G5"),
    ("G6-BOUNDARY", "gate_G6"),
]

# ---------------------------------------------------------------- tampers

def tamper_qformula():
    orig = Q_univariate
    def broken(a, t):
        p = orig(a, t)
        # drop the factor t on the C term: rebuild without it
        def pr(fs):
            r = [1]
            for f in fs:
                r = upmul(r, f)
            return r
        lin = lambda alpha, beta: [beta, alpha]
        A = pr([lin(t, -i) for i in range(max(0, 4 - t), 4)])
        B = pr([lin(t, -i) for i in range(max(0, 4 - t), 3)])
        L = pr([lin(t, s) for s in range(1, t - 3)])
        C = pr([lin(t, s) for s in range(1, t)])
        D = pr([lin(t, t - a - s) for s in range(0, t)])
        E = pr([lin(t, t - a - s) for s in range(0, t - 1)])
        return upadd(
            upadd(upscale(upmul(A, L), 4), upscale(upmul(B, L), 2 * (t - 1) * t)),
            upadd(upadd(upscale(upmul(lin(-2, a - t), C), 1), upscale(D, -2)),
                  upscale(E, -(t - 1) * t)))
    globals()['Q_univariate'] = broken

def tamper_engine():
    orig = NumL
    def broken(a, t, v):
        return orig(a, t, v) + 1
    globals()['NumL'] = broken

def tamper_coefbound():
    """Claim coefficient nonnegativity already from a = t+2 for t=5:
    must fail (the z^2-type coefficient is negative at a=7)."""
    orig = gate_G3
    def broken():
        n = 0
        for t in range(4, 13):
            G = G_bivariate(t)
            zs = z_coeff_polys(G)
            A0 = 6 if t == 4 else t + 2   # corrupted bound
            for k, p in enumerate(zs):
                if k == t - 1:
                    continue
                if not cert_pos_int(p, A0, False):
                    raise AssertionError(f"corrupt bound must fail t={t} k={k}")
                n += 1
        return orig()
    globals()['gate_G3'] = broken

def tamper_exc():
    """Drop the a=t+1 exceptional row from G4 but keep the census: the
    census still passes (finite), so instead corrupt the certificate start:
    certify v >= 0 instead of v >= 1 must fail (Q(0) can be <= 0)."""
    orig = gate_G4
    def broken():
        for t in range(5, 13):
            for a in (t + 1, t + 2):
                Q = Q_univariate(a, t)
                if not cert_pos_int(Q, 0, True):
                    raise AssertionError(f"corrupt exc must fail t={t} a={a}")
        return orig()
    globals()['gate_G4'] = broken

def tamper_threshold():
    """Shift the domain start to v >= thr (instead of thr+1): NumL = 0 at
    the boundary must be caught by the strict positivity census."""
    orig = gate_G5
    def broken():
        for t in range(4, 13):
            for a in range(domain_a_min(t), domain_a_min(t) + 10):
                t0 = thr(a, t)
                for v in range(t0, t0 + 5):
                    if not NumL(a, t, v) > 0:
                        raise AssertionError(f"corrupt threshold must fail t={t} a={a} v={v}")
        return orig()
    globals()['gate_G5'] = broken

def tamper_boundary():
    """Corrupt the recorded counterexample: claim NumL(5,4,1) >= 0."""
    orig = gate_G6
    def broken():
        if not NumL(5, 4, 1) >= 0:
            raise AssertionError("corrupt boundary must fail")
        return orig()
    globals()['gate_G6'] = broken

TAMPERS = [
    ("qformula-drop-t", tamper_qformula),
    ("engine-plus1", tamper_engine),
    ("coef-bound-t+2", tamper_coefbound),
    ("exc-start-0", tamper_exc),
    ("threshold-offby1", tamper_threshold),
    ("boundary-flip", tamper_boundary),
]

# ------------------------------------------------------------------ main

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
        "kit": "K8438-caps-m4row-ttpos",
        "total_checks": total,
    }
    outdir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "output")
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "ttpos_verification.json"), "w") as f:
        json.dump(out, f, indent=2)
    print(json.dumps(out, indent=2))

if __name__ == "__main__":
    main()
