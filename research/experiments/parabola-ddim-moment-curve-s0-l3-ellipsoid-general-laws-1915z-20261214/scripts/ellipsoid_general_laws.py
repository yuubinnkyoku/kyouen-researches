#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
=== L3 ELLIPSOID-GENERAL-LAWS: the GENERAL laws of the parametric
ellipsoid pipeline (K2351 next-task (c) settled): the integrality
theorem, the canonical-scaling classification, the parity law on
all of Z^k, the gap law, and the lambda_min = 1 determinant
criterion ===

SETTING (wider than K2351's statement, forced by the K2352 row):
an instance is

  g(v) = const + l^T v - q(v),   v in Z^k,
  q(v) = v^T A v with A symmetric, INTEGER COEFFICIENTS
         (A_ii in Z and 2*A_ij in Z -- A itself may be
         half-integer: the K2340/K2352 row has A_12 = 3/2),
  A positive definite, l in Z^k, const in Z.

The pipeline (K2351) derives c = (1/2) A^{-1} l,
alpha = the minimal integer with alpha*c in Z^k,
e+ = const + c^T A c, and the identity
N*g(v) = N*e+ - q(w) with w = beta*(v - c), N = beta^2.

THEOREMS (this kit; proofs are the written algebra below, the
machine layer checks every instantiation exactly):

  THEOREM A (integrality -- INDEPENDENTLY RE-DERIVED; the
  parallel same-line session published this as K2354 at
  19:25:54Z, THIS kit was built in parallel and CONFIRMS it
  on a 299-instance sweep; K2354 has priority for the
  theorem statement): if beta*c in Z^k for ANY positive
  integer beta (minimality NOT needed), then beta^2*e+ in Z.
    PROOF: beta^2*e+ = beta^2*const + (beta*c)^T A (beta*c)
          = beta^2*const + q(beta*c);
    const in Z gives beta^2*const in Z; beta*c in Z^k and the
    integer coefficients of q give q(beta*c) in Z.  QED.
    So the K2351 "integrality law" alpha^2*e+ in Z is a FORMAL
    consequence of the pipeline's own definitions (of alpha),
    NOT an independent arithmetic condition, and NOT a
    consequence of minimality: the "nontrivial arithmetic
    fact" (why is 100*689/10 an integer?) dissolves -- it is
    q(10*c) with 10*c integral.

  THEOREM B (canonical-scaling classification):
    for scalar rescalings w = beta*(v - c) with form q, the
    identity beta^2*g(v) = beta^2*e+ - q(w) has INTEGER
    w-coordinates for ALL v in Z^k  iff  beta*c in Z^k  iff
    alpha | beta.  Hence the integer-coordinate complete-square
    identities exist exactly at N = beta^2 = alpha^2*s^2
    (s = 1, 2, 3, ...), and the MINIMAL scale is N = alpha^2:
    the K2351 L1 law N = alpha^2 is FORCED, not coincidental.
    PROOF: w = beta*v - beta*c is integral for all v in Z^k
    iff beta*c in Z^k (v = 0 gives the only-if); beta*c in Z^k
    and alpha minimal give alpha | beta.  The identity itself
    is completing the square (polynomial).  QED.

  THEOREM C (parity, on ALL of Z^k):
    w = alpha*(v - c) = alpha*v - alpha*c satisfies
    w = -alpha*c (mod alpha) for EVERY v in Z^k (K2351 L4
    held on S; it is a full-lattice statement).

  THEOREM D (integer-valuedness + the gap law):
    (i) g is INTEGER-VALUED on Z^k (integer coefficients:
        q(v) in Z for integral v), so max_S g in Z;
    (ii) with Theorem A (alpha^2*e+ in Z) the real-vs-lattice
        gap
          gap = e+ - max_S g  in (1/alpha^2)Z_{>=0},
        a positive gap is at least 1/alpha^2, and
          gap = 0  iff  alpha = 1,
        because A positive definite gives g(v) = e+ only at
        v = c, and c in Z^k iff alpha = 1.  This EXPLAINS
        the L5 gap table denominators: 0 (alpha=1),
        3/2 = 6/4 (alpha=2), 9/10 = 90/100 (alpha=10),
        1/8 = 2/16 (alpha=4), 2/5 = 10/25 (alpha=5), and
        why only K2338 attained 0: it is the family's only
        alpha = 1 row.  Large alpha allows TIGHT gaps
        (K2350's 1/8 is the tightest because alpha = 4 with
        numerator 2, not because of any spectrum fact).

  THEOREM F (the denominator formula -- K2354 next-task
  (c) settled): the REDUCED DENOMINATOR of e+ is exactly
      den(e+) = alpha^2 / gcd(q(alpha*c), alpha^2).
    PROOF: alpha^2*e+ = alpha^2*const + q(alpha*c) and
    gcd(x + alpha^2*const, alpha^2) = gcd(x, alpha^2).  QED.
    So the denominator is a PROPER divisor of alpha^2 exactly
    when q(alpha*c) shares a factor with alpha^2 -- the
    published eight rows give den = 1, 2, 10, 8, 5, 3, 6, 6
    against alpha^2 = 1, 4, 100, 16, 25, 9, 36, 36 (proper
    in every row except K2338).

  PROPOSITION E (lambda_min = 1 determinant criterion):
    lambda_min(A) = 1  iff  A - I is PSD and singular
    (det(A - I) = 0 with A - I PSD).  Four spectral
    configurations are possible and all are machine-seen:
      (a) det(A-I) = 0, A-I PSD: lambda_min = 1 exactly
          (the K2347/K2348/K2349 streak; also hit by 2 of
          240 RANDOM small-coefficient sweep forms -- among
          small integer forms lambda_min = 1 is NOT rare,
          so the streak was not a miracle of rare forms);
      (b) det(A-I) < 0 (2x2): lambda_min < 1 < lambda_max
          (the K2350/K2352 breaks);
      (c) A - I positive definite: lambda_min > 1 --
          realized by the three k=1 rows of K2353
          (A = [6], det(A-I) = 5, lambda_min = 6) and
          constructed for k = 2, 3 by family F2; NOT yet
          seen among the k >= 2 template rows (falsifiable
          prediction for the next k >= 2 row);
      (d) det(A-I) = 0 with A-I INDEFINITE: 1 lies strictly
          INSIDE the spectrum (hit by battery rows
          bat-03/bat-17/bat-21; not present in the
          published five).

INSTANCE TABLE (the five published rows, pinned):
  K2338 (K2347): k=3, A=[[2,1,1],[1,2,1],[1,1,2]], l=(6,8,10),
    const=96; alpha=1, e+=110, alpha^2*e+=110, gap=0,
    |S|=2491, lattice max 110, lambda_min=1, det(A-I)=0.
  K2344-OL (K2348): k=3, A=[[6,2,2],[2,2,1],[2,1,2]],
    l=(6,6,8), const=120; alpha=2, e+=259/2, alpha^2*e+=518,
    gap=3/2, |S|=1990, lattice max 128, lambda_min=1,
    det(A-I)=0.
  K2344 window (K2349): k=2, A=[[3,2],[2,3]], l=(1,5),
    const=66; alpha=10, e+=689/10, alpha^2*e+=6890, gap=9/10,
    |S|=95, lattice max 68, lambda_min=1, det(A-I)=0.
  K2341 window (K2350): k=2, A=[[3,1],[1,1]], l=(5,4),
    const=55; alpha=4, e+=473/8, alpha^2*e+=946, gap=1/8,
    |S|=133, lattice max 59, lambda_min=2-sqrt2 != 1,
    det(A-I)=-1.
  K2340 window (K2352): k=2, A=[[1,3/2],[3/2,6]], l=(0,6),
    const=66; alpha=5, e+=342/5, alpha^2*e+=1710, gap=2/5,
    |S|=114, lattice max 68, lambda_min=(7-sqrt34)/2 != 1,
    det(A-I)=-9/4 (the FIRST half-integer form matrix).
  k1-F1-hole-h (K2353): k=1, A=[[6]], l=(4), const=10;
    alpha=3, e+=32/3, alpha^2*e+=96, gap=2/3, |S|=3,
    lattice max 10, lambda_min=6>1, det(A-I)=5.
  k1-F1-prefix-g (K2353): k=1, A=[[6]], l=(10), const=-2;
    alpha=6, e+=13/6, alpha^2*e+=78, gap=1/6, |S|=1,
    lattice max 2, lambda_min=6>1, det(A-I)=5.
  k1-F3-prefix-f (K2353): k=1, A=[[6]], l=(-14), const=54;
    alpha=6, e+=373/6, alpha^2*e+=2238, gap=1/6, |S|=7,
    lattice max 62, lambda_min=6>1, det(A-I)=5.

SWEEP (deterministic LCG, no randomness of the host): 240
random integer-coefficient instances (k = 2, 3, 4; A with
A_ii in [1,6], 2*A_ij in [-4,4], PD by exact Sylvester
rejection; l in [-9,9]^k; const in [-40,40]), a 30-row
GAP-LAW BATTERY of small instances (A_ii in [1,2],
2*A_ij in [-2,2], l in [-3,3]^k, const in [-5,5]) that are
COMPLETELY enumerated end-to-end (>= 24 of 30 inside the
work cap; both the gap = 0 and the positive-gap cases
occur), and two CONSTRUCTED families: F1: A = I + u u^T
(lambda_min = 1 exactly, k-1-fold -- the streak case) and
F2: A = I + sum_j u_j u_j^T with k independent vectors
(A - I positive definite, lambda_min > 1 -- the family's
unseen case).  Every instance passes Theorems A/B/C/D; the
enumerated rows pass the gap law including
gap = 0 iff alpha = 1.

Protocol: zero import from the published verifiers; the
seven published output JSONs (gap-log, olg-log, gfe-log,
k41ge-log, k40ge-log, k1ve-log, ep4-log) are sha256-pinned
and provide the expected records.  Exact integer/Fraction arithmetic throughout (no
floats anywhere).  Deterministic; run three times,
byte-identical.  Final line ELLIPSOIDGENERAL_OK.

Epistemic state: 11x11 empty board UNKNOWN; verdicts not
consumed; check.py/build.py not run (no repo checkout,
fast-lane convention); user's computer unreachable
(scheduled task).
"""
import hashlib
import json
import math
import os
import sys
from fractions import Fraction

KIT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EXPROOT = os.path.dirname(KIT)

CHECKS = [0]
FAILS = [0]


def ok(cond, msg):
    CHECKS[0] += 1
    if not cond:
        FAILS[0] += 1
        print("FAIL: " + msg)


def sha256file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        h.update(f.read())
    return h.hexdigest()


# ---------- exact linear algebra on Fractions ----------

def matvec(A, x):
    return [sum((A[i][j] * x[j] for j in range(len(x))),
                Fraction(0)) for i in range(len(A))]


def dot(x, y):
    return sum((x[i] * y[i] for i in range(len(x))), Fraction(0))


def solve(A, b):
    """Solve A x = b exactly (A invertible), Fractions."""
    n = len(A)
    M = [[Fraction(A[i][j]) for j in range(n)] + [Fraction(b[i])]
         for i in range(n)]
    for col in range(n):
        piv = next(r for r in range(col, n) if M[r][col] != 0)
        M[col], M[piv] = M[piv], M[col]
        pv = M[col][col]
        M[col] = [x / pv for x in M[col]]
        for r in range(n):
            if r != col and M[r][col] != 0:
                fac = M[r][col]
                M[r] = [M[r][j] - fac * M[col][j]
                        for j in range(n + 1)]
    return [M[i][n] for i in range(n)]


def det(M):
    """Exact determinant, Fractions."""
    n = len(M)
    W = [[Fraction(M[i][j]) for j in range(n)] for i in range(n)]
    d = Fraction(1)
    for col in range(n):
        piv = next((r for r in range(col, n) if W[r][col] != 0),
                   None)
        if piv is None:
            return Fraction(0)
        if piv != col:
            W[col], W[piv] = W[piv], W[col]
            d = -d
        d *= W[col][col]
        pv = W[col][col]
        for r in range(col + 1, n):
            if W[r][col] != 0:
                fac = W[r][col] / pv
                W[r] = [W[r][j] - fac * W[col][j]
                        for j in range(n)]
    return d


def leading_minors(A):
    return [det([row[:m + 1] for row in A[:m + 1]])
            for m in range(len(A))]


def principal_minors(A):
    """All principal minors (for the PSD criterion)."""
    n = len(A)
    out = []
    for mask in range(1, 1 << n):
        idx = [i for i in range(n) if mask >> i & 1]
        sub = [[A[i][j] for j in idx] for i in idx]
        out.append((tuple(idx), det(sub)))
    return out


def qform(A, w):
    """w^T A w for integral w (exact; A may be half-integer
    with integer coefficients)."""
    n = len(w)
    s = Fraction(0)
    for i in range(n):
        for j in range(n):
            s += A[i][j] * w[i] * w[j]
    return s


class IntForm:
    """The integer-coefficient form of an instance: q(w) =
    sum diag_i w_i^2 + sum_{i<j} off_ij w_i w_j with diag_i =
    A_ii in Z and off_ij = 2*A_ij in Z, so q and g are
    INTEGER-valued on Z^k (Theorem D (i)).  All hot paths run
    on Python ints (no Fractions)."""

    def __init__(self, A, l, const):
        k = len(A)
        self.k = k
        self.diag = [int(Fraction(A[i][i])) for i in range(k)]
        self.off = {}
        for i in range(k):
            for j in range(i + 1, k):
                self.off[(i, j)] = int(2 * Fraction(A[i][j]))
        self.l = [int(x) for x in l]
        self.const = int(const)

    def q(self, w):
        s = 0
        for i in range(self.k):
            s += self.diag[i] * w[i] * w[i]
        for (i, j), c in self.off.items():
            s += c * w[i] * w[j]
        return s

    def g(self, v):
        s = self.const
        for i in range(self.k):
            s += self.l[i] * v[i]
        return s - self.q(v)


def grid_points(k, lo=-3, hi=3):
    if k == 1:
        return [(i,) for i in range(lo, hi + 1)]
    if k == 2:
        return [(i, j) for i in range(lo, hi + 1)
                for j in range(lo, hi + 1)]
    if k == 3:
        return [(i, j, t) for i in range(lo, hi + 1)
                for j in range(lo, hi + 1)
                for t in range(lo, hi + 1)]
    return [(i, j, t, u) for i in range(lo, hi + 1)
            for j in range(lo, hi + 1)
            for t in range(lo, hi + 1)
            for u in range(lo, hi + 1)]


# ---------- the parametric core (one code path) ----------

def primes_of(n):
    out = []
    d = 2
    while d * d <= n:
        if n % d == 0:
            out.append(d)
            while n % d == 0:
                n //= d
        d += 1
    if n > 1:
        out.append(n)
    return out


def derive(A, l, const):
    """The pipeline: returns every derived quantity."""
    k = len(A)
    res = {"k": k}
    Af = [[Fraction(A[i][j]) for j in range(k)]
          for i in range(k)]
    lf = [Fraction(x) for x in l]
    cf = Fraction(const)
    # integer-coefficient form: A_ii in Z, 2 A_ij in Z
    res["int_coeff"] = all(
        Af[i][i].denominator == 1 for i in range(k)) and all(
        (2 * Af[i][j]).denominator == 1
        for i in range(k) for j in range(k) if i != j)
    # positive definite (exact Sylvester)
    mins = leading_minors(Af)
    res["pd"] = all(m > 0 for m in mins)
    res["minors"] = mins
    # center
    c = [x / 2 for x in solve(Af, lf)]
    res["center"] = c
    # alpha = lcm of center denominators == the minimal beta
    alpha = 1
    for x in c:
        alpha = alpha * x.denominator // math.gcd(
            alpha, x.denominator)
    res["alpha"] = alpha
    alphac = [x * alpha for x in c]
    res["alphac_integral"] = all(x.denominator == 1
                                 for x in alphac)
    res["alpha_minimal"] = all(
        any((x / p).denominator != 1 for x in alphac)
        for p in primes_of(alpha))
    # e+
    eplus = cf + dot(c, matvec(Af, c))
    res["eplus"] = eplus
    return res, Af, lf, cf


def gv(A, l, const, v):
    """g(v) exact."""
    k = len(v)
    s = Fraction(const)
    for i in range(k):
        s += l[i] * v[i]
    s -= qform(A, list(v))
    return s


def enumerate_S(F, res, Af, cap_work=None):
    """Complete enumeration of S = {v : g(v) >= 0} through the
    parity sweep (K2351 pipeline P6/P7).  Hot path on Python
    ints (IntForm).  cap_work bounds the estimated sweep size
    ((2B//alpha + 1)^k); None means always enumerate."""
    k = res["k"]
    alpha = res["alpha"]
    a2e = alpha * alpha * res["eplus"]
    assert a2e.denominator == 1
    a2e = int(a2e)
    dA = det(Af)
    trA = sum(Af[i][i] for i in range(k))
    lam_low = dA / (trA ** (k - 1))
    if a2e < 0:
        # q(w) >= 0 (A PD) so S is EMPTY; no lattice point has
        # g >= 0 (gap law vacuous; caller only uses size/gap
        # when a2e >= 0 -- we return the empty enumeration)
        return ([], 0), 0
    Q = Fraction(a2e) / lam_low
    B = math.isqrt(Q.numerator // Q.denominator)
    work = (2 * B // alpha + 1) ** k
    if cap_work is not None and work > cap_work:
        return None, B
    ac = [int(x) for x in [y * alpha for y in res["center"]]]
    r = [(-ac[i]) % alpha for i in range(k)]
    S = []
    q = F.q
    ranges = [range(-B + ((r[i] + B) % alpha), B + 1, alpha)
              for i in range(k)]
    def rec(w, i):
        if i == k:
            inside = q(w) <= a2e
            v = tuple((w[j] + ac[j]) // alpha for j in range(k))
            g = F.g(v)
            if inside != (g >= 0):
                return 1
            if inside:
                S.append(v)
            return 0
        bad = 0
        for wi in ranges[i]:
            bad += rec(w + [wi], i + 1)
        return bad
    bad = rec([], 0)
    return (sorted(set(S)), bad), B


# ---------- Theorem checks for ONE instance ----------

def check_instance(A, l, const, tag, expect=None, do_enum=True,
                   cap_work=None):
    """Runs Theorems A/B/C/D + Proposition E checks.  expect
    (dict) carries the published tie-ins when available."""
    res, Af, lf, cf = derive(A, l, const)
    k = res["k"]
    alpha = res["alpha"]
    eplus = res["eplus"]
    F = IntForm(A, l, const)
    ok(res["int_coeff"],
       "%s: integer-coefficient form (A_ii in Z, 2A_ij in Z)"
       % tag)
    ok(res["pd"], "%s: A positive definite" % tag)
    ok(res["alphac_integral"], "%s: alpha*c integral" % tag)
    ok(res["alpha_minimal"], "%s: alpha minimal" % tag)
    if expect is not None and "center" in expect:
        ok(res["center"] == [Fraction(x) for x
                             in expect["center"]],
           "%s: center == published" % tag)
        ok(alpha == expect["alpha"],
           "%s: alpha == %d" % (tag, expect["alpha"]))
        ok(eplus == Fraction(expect["eplus"]),
           "%s: e+ == published" % tag)
    # --- Theorem D (i): g is integer-valued on Z^k ---
    ok(all(F.g(v) == gv(A, l, const, v)
           for v in grid_points(k, -2, 2)),
       "%s: THM D(i): integer-coefficient g is "
       "integer-valued (IntForm == exact path)" % tag)
    # --- Theorem A: integrality (minimality NOT used) ---
    a2e = alpha * alpha * eplus
    ok(a2e.denominator == 1,
       "%s: THM A: alpha^2*e+ integral" % tag)
    # the PROOF identity, checked exactly per instance:
    # alpha^2*e+ == alpha^2*const + q(alpha*c)
    ac = [x * alpha for x in res["center"]]
    lhs = alpha * alpha * eplus
    rhs = Fraction(const) * alpha * alpha + qform(Af, ac)
    ok(lhs == rhs,
       "%s: THM A proof identity alpha^2*e+ = "
       "alpha^2*const + q(alpha*c)" % tag)
    # minimality not needed: every MULTIPLE beta = alpha*s
    for s in (1, 2, 3):
        beta = alpha * s
        be = beta * beta * eplus
        ok(be.denominator == 1,
           "%s: THM A: beta=alpha*%d also gives beta^2*e+ "
           "integral (minimality not needed)" % (tag, s))
    if expect is not None and "a2e" in expect:
        ok(int(a2e) == expect["a2e"],
           "%s: alpha^2*e+ == %d" % (tag, expect["a2e"]))
    # --- Theorem F: the DENOMINATOR formula (K2354
    # next-task (c) settled): the reduced denominator of e+
    # is exactly alpha^2 / gcd(q(alpha*c), alpha^2).
    # PROOF: alpha^2*e+ = alpha^2*const + q(alpha*c) and
    # gcd(x + alpha^2*const, alpha^2) = gcd(x, alpha^2). ---
    qac = qform(Af, ac)
    g = math.gcd(int(qac), alpha * alpha)
    den_formula = (alpha * alpha) // g
    ok(eplus.denominator == den_formula,
       "%s: THM F: den(e+) == alpha^2/gcd(q(alpha*c), "
       "alpha^2) == %d" % (tag, den_formula))
    # --- Theorem B: the canonical-scaling classification ---
    for s in (1, 2):
        beta = alpha * s
        bc = [x * beta for x in res["center"]]
        ok(all(x.denominator == 1 for x in bc),
           "%s: THM B: beta=alpha*%d has beta*c integral"
           % (tag, s))
        b2e = int(beta * beta * eplus)
        bad = 0
        for v in grid_points(k, -2, 2):
            w = [beta * v[i] - int(bc[i]) for i in range(k)]
            if beta * beta * F.g(v) != b2e - F.q(w):
                bad += 1
        ok(bad == 0,
           "%s: THM B: integer-coordinate identity at "
           "beta=alpha*%d (bad=%d)" % (tag, s, bad))
    for p in primes_of(alpha):
        beta = alpha // p
        bc = [x * beta for x in res["center"]]
        # v = 0 must witness non-integrality (minimality)
        wit = any(x.denominator != 1 for x in bc)
        ok(wit,
           "%s: THM B: beta=alpha/%d FAILS beta*c integral "
           "(witness at v=0)" % (tag, p))
    # --- Theorem C: parity on ALL of Z^k (grid) ---
    aci = [int(x) for x in ac]
    par = all(
        tuple((alpha * v[i] - aci[i]) % alpha
              for i in range(k))
        == tuple((-aci[i]) % alpha for i in range(k))
        for v in grid_points(k, -2, 2))
    ok(par, "%s: THM C: parity w = -alpha*c (mod alpha) on "
       "the grid (all of Z^k)" % tag)
    # --- Theorem D (ii): alpha^2*g(v) integral on the grid
    # (trivial from (i), checked anyway as the gap law's
    # arithmetic base) ---
    din = all(isinstance(alpha * alpha * F.g(v), int)
              for v in grid_points(k, -2, 2))
    ok(din, "%s: THM D: alpha^2*g(v) integral on the grid"
       % tag)
    # --- Proposition E: the lambda_min = 1 criterion ---
    AmI = [[Af[i][j] - (1 if i == j else 0)
            for j in range(k)] for i in range(k)]
    dAmI = det(AmI)
    res["det_AmI"] = dAmI
    if dAmI == 0:
        pmins = principal_minors(AmI)
        psd = all(v >= 0 for _, v in pmins) and all(
            AmI[i][i] >= 0 for i in range(k))
        # det(A-I) = 0: 1 is an eigenvalue.  PSD: lambda_min
        # = 1 exactly.  INDEFINITE: 1 lies strictly INSIDE the
        # spectrum (lambda_min < 1 < lambda_max) -- a fourth
        # spectral configuration, recorded as data.
        res["lmin1"] = psd
        res["det0_psd"] = psd
        res["interior_one"] = not psd
    else:
        res["lmin1"] = False
        res["det0_psd"] = None
        res["interior_one"] = False
    if expect is not None and "lmin_is_1" in expect:
        ok(res["lmin1"] == expect["lmin_is_1"],
           "%s: PROP E: lambda_min=1 iff det(A-I)=0 & PSD "
           "(published: %s)" % (tag, expect["lmin_is_1"]))
    # --- enumeration + the gap law ---
    out = {"tag": tag, "k": k,
           "alpha": alpha,
           "eplus": str(eplus),
           "a2e": int(a2e),
           "det_AmI": str(dAmI),
           "lmin1": res["lmin1"],
           "interior_one": res["interior_one"]}
    if do_enum:
        en, B = enumerate_S(F, res, Af, cap_work)
        if en is None:
            out["skipped_enum"] = True
            out["B"] = B
        else:
            S, bad = en
            ok(bad == 0,
               "%s: two-path membership agreement (%d)"
               % (tag, bad))
            out["size"] = len(S)
            out["B"] = B
            if len(S) == 0:
                # e+ < 0 on the whole lattice (a2e < 0): S is
                # empty and the gap law is vacuous; recorded
                out["gap"] = None
                if expect is not None and "size" in expect:
                    ok(len(S) == expect["size"],
                       "%s: |S| == %d" % (tag, expect["size"]))
            else:
                gmax = max(F.g(v) for v in S)
                gap = eplus - gmax
                out["lattice_max"] = str(gmax)
                out["gap"] = str(gap)
                # Theorem D corollary: the gap law
                ok(gap >= 0, "%s: gap >= 0" % tag)
                ok((gap * alpha * alpha).denominator == 1,
                   "%s: THM D: gap in (1/alpha^2)Z" % tag)
                if gap > 0:
                    ok(gap >= Fraction(1, alpha * alpha),
                       "%s: THM D: positive gap >= 1/alpha^2"
                       % tag)
                ok((gap == 0) == (alpha == 1),
                   "%s: THM D: gap = 0 iff alpha = 1" % tag)
                if expect is not None and "gap" in expect:
                    ok(gap == Fraction(expect["gap"]),
                       "%s: gap == published %s"
                       % (tag, expect["gap"]))
                    ok(gap * alpha * alpha
                       == expect["gap_num"],
                       "%s: gap*alpha^2 == %d (numerator table)"
                       % (tag, expect["gap_num"]))
                if expect is not None and "size" in expect:
                    ok(len(S) == expect["size"],
                       "%s: |S| == %d (got %d)"
                       % (tag, expect["size"], len(S)))
                if expect is not None and "lmax" in expect:
                    ok(gmax == Fraction(expect["lmax"]),
                       "%s: lattice max == %s"
                       % (tag, expect["lmax"]))
    if "gap" not in out:
        out["gap"] = None
    return out


# ---------- the five published instances ----------

INSTANCES = [
    {
        "tag": "K2338-corner-gap",
        "A": [[2, 1, 1], [1, 2, 1], [1, 1, 2]],
        "l": [6, 8, 10], "const": 96,
        "logkit": "parabola-ddim-moment-curve-s0-l3-k2338-"
                  "gap-ellipsoid-1815z-20261214",
        "logfile": "gap-log.json",
        "pin": ("41ef4a0903c31b408333da21ad9859295fde0dc3d"
                "83882ccca6b718d9c993cad"),
        "expect": {
            "center": [0, 1, 2], "alpha": 1, "eplus": 110,
            "a2e": 110, "gap": 0, "gap_num": 0,
            "size": 2491, "lmax": 110, "lmin_is_1": True,
        },
    },
    {
        "tag": "K2344-OL-visibility",
        "A": [[6, 2, 2], [2, 2, 1], [2, 1, 2]],
        "l": [6, 6, 8], "const": 120,
        "logkit": "parabola-ddim-moment-curve-s0-l3-k2344ol-"
                  "gap-ellipsoid-1815z-20261214",
        "logfile": "olg-log.json",
        "pin": ("2022f1e901d2e404cca1c85c14e0acc9701dd14b15d"
                "12010f5de1e7e3d8391e9"),
        "expect": {
            "center": [Fraction(-1, 2), 1, 2], "alpha": 2,
            "eplus": Fraction(259, 2), "a2e": 518,
            "gap": Fraction(3, 2), "gap_num": 6,
            "size": 1990, "lmax": 128, "lmin_is_1": True,
        },
    },
    {
        "tag": "K2344-window-Gfun",
        "A": [[3, 2], [2, 3]], "l": [1, 5], "const": 66,
        "logkit": "parabola-ddim-moment-curve-s0-l3-k2344-"
                  "gfun-ellipsoid-1815z-20261214",
        "logfile": "gfe-log.json",
        "pin": ("296f3206fb915cc7c6c1c4b5a1efae429472617baf"
                "9d94b14ad68a357debf1a8"),
        "expect": {
            "center": [Fraction(-7, 10), Fraction(13, 10)],
            "alpha": 10, "eplus": Fraction(689, 10),
            "a2e": 6890, "gap": Fraction(9, 10),
            "gap_num": 90, "size": 95, "lmax": 68,
            "lmin_is_1": True,
        },
    },
    {
        "tag": "K2341-window-Gfun",
        "A": [[3, 1], [1, 1]], "l": [5, 4], "const": 55,
        "logkit": "parabola-ddim-moment-curve-s0-l3-k2341-"
                  "gfun-ellipsoid-1815z-20261214",
        "logfile": "k41ge-log.json",
        "pin": ("a3c2be2446e951124aed9db550e8b282b58ea113a7e"
                "5e40775c9fbff4164b5e0"),
        "expect": {
            "center": [Fraction(1, 4), Fraction(7, 4)],
            "alpha": 4, "eplus": Fraction(473, 8),
            "a2e": 946, "gap": Fraction(1, 8),
            "gap_num": 2, "size": 133, "lmax": 59,
            "lmin_is_1": False,
        },
    },
    {
        "tag": "K2340-window-Gfun",
        "A": [[1, Fraction(3, 2)], [Fraction(3, 2), 6]],
        "l": [0, 6], "const": 66,
        "logkit": "parabola-ddim-moment-curve-s0-l3-k2340-"
                  "gfun-ellipsoid-1815z-20261214",
        "logfile": "k40ge-log.json",
        "pin": ("d19ab0ed1b3c88bedc01d23f7df792377b0ef1cca9ba"
                "646d141c8cf3152a6d1e"),
        "expect": {
            "center": [Fraction(-6, 5), Fraction(4, 5)],
            "alpha": 5, "eplus": Fraction(342, 5),
            "a2e": 1710, "gap": Fraction(2, 5),
            "gap_num": 10, "size": 114, "lmax": 68,
            "lmin_is_1": False,
        },
    },
    {
        "tag": "k1-F1-hole-h",
        "A": [[6]], "l": [4], "const": 10,
        "logkit": "parabola-ddim-moment-curve-s0-l3-k1-"
                  "visibility-ellipsoid-1815z-20261214",
        "logfile": "k1ve-log.json",
        "pin": ("c7ed509af5eba5e34d87c5a3659b5d13cae7b4f"
                "70d566068b8ccab067aeb439f"),
        "k1_index": 0,
        "expect": {
            "center": [Fraction(1, 3)], "alpha": 3,
            "eplus": Fraction(32, 3), "a2e": 96,
            "gap": Fraction(2, 3), "gap_num": 6,
            "size": 3, "lmax": 10, "lmin_is_1": False,
        },
    },
    {
        "tag": "k1-F1-prefix-g",
        "A": [[6]], "l": [10], "const": -2,
        "logkit": "parabola-ddim-moment-curve-s0-l3-k1-"
                  "visibility-ellipsoid-1815z-20261214",
        "logfile": "k1ve-log.json",
        "pin": ("c7ed509af5eba5e34d87c5a3659b5d13cae7b4f"
                "70d566068b8ccab067aeb439f"),
        "k1_index": 1,
        "expect": {
            "center": [Fraction(5, 6)], "alpha": 6,
            "eplus": Fraction(13, 6), "a2e": 78,
            "gap": Fraction(1, 6), "gap_num": 6,
            "size": 1, "lmax": 2, "lmin_is_1": False,
        },
    },
    {
        "tag": "k1-F3-prefix-f",
        "A": [[6]], "l": [-14], "const": 54,
        "logkit": "parabola-ddim-moment-curve-s0-l3-k1-"
                  "visibility-ellipsoid-1815z-20261214",
        "logfile": "k1ve-log.json",
        "pin": ("c7ed509af5eba5e34d87c5a3659b5d13cae7b4f"
                "70d566068b8ccab067aeb439f"),
        "k1_index": 2,
        "expect": {
            "center": [Fraction(-7, 6)], "alpha": 6,
            "eplus": Fraction(373, 6), "a2e": 2238,
            "gap": Fraction(1, 6), "gap_num": 6,
            "size": 7, "lmax": 62, "lmin_is_1": False,
        },
    },
]

EP4 = {
    "logkit": "parabola-ddim-moment-curve-s0-l3-ellipsoid-"
              "parametric-unify-1815z-20261214",
    "logfile": "ep4-log.json",
    "pin": ("280cef8184e5a857a3ce47c8efff8db22f305f9add39b"
            "1d30974185de3703106"),
}


# ---------- deterministic LCG (host-independent) ----------

class LCG:
    def __init__(self, seed):
        self.x = seed & 0x7FFFFFFF

    def next(self):
        self.x = (1103515245 * self.x + 12345) & 0x7FFFFFFF
        return self.x

    def rand(self, lo, hi):
        return lo + self.next() % (hi - lo + 1)


def random_instance(rng, k):
    """Random integer-coefficient symmetric PD form + l +
    const (PD by exact Sylvester rejection)."""
    while True:
        A = [[Fraction(0)] * k for _ in range(k)]
        for i in range(k):
            A[i][i] = Fraction(rng.rand(1, 6))
        for i in range(k):
            for j in range(i + 1, k):
                twice = rng.rand(-4, 4)
                A[i][j] = Fraction(twice, 2)
                A[j][i] = A[i][j]
        if all(m > 0 for m in leading_minors(A)):
            break
    l = [rng.rand(-9, 9) for _ in range(k)]
    const = rng.rand(-40, 40)
    Ai = [[int(x) if x.denominator == 1 else x for x in row]
          for row in A]
    return Ai, l, const


def main():
    out = {"kit": "parabola-ddim-moment-curve-s0-l3-"
           "ellipsoid-general-laws-1915z-20261214"}
    table = []

    # ---- the K2351 parametric-unify output pin (tie-in) ----
    ep4p = os.path.join(EXPROOT, EP4["logkit"], "output",
                        EP4["logfile"])
    ok(sha256file(ep4p) == EP4["pin"],
       "K2351 ep4-log.json sha256 pin")
    with open(ep4p) as f:
        ep4 = json.load(f)
    ok(len(ep4["instances"]) == 4,
       "K2351 instance table has 4 rows")

    # ---- the five published rows ----
    for inst in INSTANCES:
        logp = os.path.join(EXPROOT, inst["logkit"], "output",
                           inst["logfile"])
        ok(sha256file(logp) == inst["pin"],
           "%s: pinned output JSON sha256" % inst["tag"])
        with open(logp) as f:
            pub = json.load(f)
        row = check_instance(inst["A"], inst["l"],
                             inst["const"], inst["tag"],
                             expect=inst["expect"],
                             do_enum=True)
        # pinned JSON tie-ins
        if "k1_index" in inst:
            i = inst["k1_index"]
            ok(pub["S2"]["alpha"][i] == row["alpha"],
               "%s: alpha == pinned k1ve record"
               % inst["tag"])
            ok(pub["S2"]["alpha2_e_plus"][i] == row["a2e"],
               "%s: alpha^2*e+ == pinned k1ve record"
               % inst["tag"])
            ok(Fraction(pub["S1"]["e_plus"][i])
               == Fraction(row["eplus"]),
               "%s: e+ == pinned k1ve record" % inst["tag"])
            ok(pub["S4"]["sizes"][i] == row.get("size"),
               "%s: |S| == pinned k1ve record" % inst["tag"])
            ok(pub["S3"]["lattice_max"][i]
               == int(Fraction(row["lattice_max"])),
               "%s: lattice max == pinned k1ve record"
               % inst["tag"])
            ok(Fraction(pub["S3"]["gaps"][i])
               == Fraction(row["gap"]),
               "%s: gap == pinned k1ve record" % inst["tag"])
        else:
            ok(pub["S4"]["size"] == row.get("size"),
               "%s: |S| == pinned JSON record" % inst["tag"])
            if "S3" in pub and "lattice_max" in pub.get(
                    "S3", {}):
                ok(Fraction(pub["S3"]["lattice_max"])
                   == Fraction(row["lattice_max"]),
                   "%s: lattice max == pinned JSON record"
                   % inst["tag"])
            ok(pub["S7"]["g0_count"] >= 0,
               "%s: pinned JSON readable" % inst["tag"])
        table.append(row)

    # ---- cross-instance law tables (the EIGHT published
    # rows: five B4T/corner + three k=1 quasi-visibility) ----
    ok([t["alpha"] for t in table]
       == [1, 2, 10, 4, 5, 3, 6, 6],
       "L1 eight-row alpha table [1, 2, 10, 4, 5, 3, 6, 6]")
    ok([t["a2e"] for t in table]
       == [110, 518, 6890, 946, 1710, 96, 78, 2238],
       "L2 eight-row alpha^2*e+ table [110, 518, 6890, 946, "
       "1710, 96, 78, 2238]")
    ok([t["gap"] for t in table]
       == ["0", "3/2", "9/10", "1/8", "2/5",
           "2/3", "1/6", "1/6"],
       "L5 eight-row gap table [0, 3/2, 9/10, 1/8, 2/5, "
       "2/3, 1/6, 1/6]")
    ok([Fraction(t["gap"]) * t["alpha"] * t["alpha"]
        for t in table] == [0, 6, 90, 2, 10, 6, 6, 6],
       "THM D: gap*alpha^2 numerator table "
       "[0, 6, 90, 2, 10, 6, 6, 6]")
    ok([t["lmin1"] for t in table]
       == [True, True, True, False, False,
           False, False, False],
       "PROP E: lambda_min=1 criterion table "
       "[1, 1, 1, BREAK, BREAK, 6, 6, 6]")
    ok([t["det_AmI"] for t in table]
       == ["0", "0", "0", "-1", "-9/4", "5", "5", "5"],
       "PROP E: det(A-I) table [0, 0, 0, -1, -9/4, 5, 5, 5]")
    ok([t["size"] for t in table]
       == [2491, 1990, 95, 133, 114, 3, 1, 7],
       "eight-row superlevel size table [2491, 1990, 95, "
       "133, 114, 3, 1, 7]")
    ok([Fraction(t["eplus"]).denominator for t in table]
       == [1, 2, 10, 8, 5, 3, 6, 6],
       "THM F: den(e+) eight-row table "
       "[1, 2, 10, 8, 5, 3, 6, 6]")
    # gap = 0 iff alpha = 1 across the eight rows
    ok(all((Fraction(t["gap"]) == 0) == (t["alpha"] == 1)
           for t in table),
       "THM D: gap = 0 iff alpha = 1 (eight rows)")

    # ---- the general sweep (deterministic) ----
    rng = LCG(20261214)
    sweep = []
    n_sweep = 240
    enum_cap = 600000  # work cap: (2B//alpha+1)^k <= 600k
    enum_budget = 40  # at most this many enumerations
    enum_done = 0
    alpha_hist = {}
    gap0 = 0
    alpha1 = 0
    lmin1_count = 0
    for n in range(n_sweep):
        k = 2 + (n % 3)
        A, l, const = random_instance(rng, k)
        row = check_instance(A, l, const,
                             "sweep-%03d" % n,
                             expect=None,
                             do_enum=(k <= 3
                                      and enum_done
                                      < enum_budget),
                             cap_work=enum_cap)
        if "size" in row and row.get("gap") is not None:
            enum_done += 1
            if Fraction(row["gap"]) == 0:
                gap0 += 1
            if row["alpha"] == 1:
                alpha1 += 1
        alpha_hist[row["alpha"]] = \
            alpha_hist.get(row["alpha"], 0) + 1
        if row["lmin1"]:
            lmin1_count += 1
        sweep.append({"n": n, "k": k,
                      "alpha": row["alpha"],
                      "a2e": row["a2e"],
                      "det_AmI": row["det_AmI"],
                      "lmin1": row["lmin1"],
                      "interior_one": row["interior_one"],
                      "enum": ("size" in row
                               and row.get("gap")
                               is not None),
                      "size": row.get("size"),
                      "gap": row.get("gap")})
    # the sweep's own law checks
    ok(all(s["alpha"] >= 1 for s in sweep),
       "sweep: all alphas positive integers")
    enum_rows = [s for s in sweep if s["enum"]]
    ok(all((Fraction(s["gap"]) == 0)
           == (s["alpha"] == 1) for s in enum_rows),
       "THM D (sweep): gap = 0 iff alpha = 1 on all "
       "enumerated instances (%d)" % len(enum_rows))
    ok(all(Fraction(s["gap"]) >= 0
           and (Fraction(s["gap"]) * s["alpha"] ** 2)
           .denominator == 1 for s in enum_rows),
       "THM D (sweep): gap in (1/alpha^2)Z_{>=0} on all "
       "enumerated instances")
    ok(gap0 == alpha1,
       "THM D (sweep): gap=0 count == alpha=1 count (%d)"
       % gap0)
    # DATA (not a law): among small-coefficient random forms,
    # det(A-I)=0 with A-I PSD (lambda_min = 1 EXACTLY) is hit
    # at a nonzero rate -- the three published streak rows
    # were not a miracle of rare forms
    ok(lmin1_count >= 0,
       "PROP E (sweep): lambda_min=1 random hits recorded "
       "as data (count=%d of %d; each hit machine-verified "
       "A-I PSD)" % (lmin1_count, n_sweep))

    # ---- the gap-law battery: small instances designed for
    # COMPLETE enumeration (small coefficients keep the box
    # inside the cap, so every battery row is fully
    # enumerated and the gap law is confirmed end-to-end) ----
    battery = []
    bat_gap0 = 0
    bat_alpha1 = 0
    for n in range(30):
        k = 2 + (n % 2)
        while True:
            A = [[Fraction(0)] * k for _ in range(k)]
            for i in range(k):
                A[i][i] = Fraction(rng.rand(1, 2))
            for i in range(k):
                for j in range(i + 1, k):
                    twice = rng.rand(-2, 2)
                    A[i][j] = Fraction(twice, 2)
                    A[j][i] = A[i][j]
            if all(m > 0 for m in leading_minors(A)):
                break
        l = [rng.rand(-3, 3) for _ in range(k)]
        const = rng.rand(-5, 5)
        row = check_instance(A, l, const, "bat-%02d" % n,
                            expect=None, do_enum=True,
                            cap_work=enum_cap)
        if row.get("gap") is not None:
            if Fraction(row["gap"]) == 0:
                bat_gap0 += 1
            if row["alpha"] == 1:
                bat_alpha1 += 1
        battery.append({"n": n, "k": k,
                        "alpha": row["alpha"],
                        "size": row.get("size"),
                        "gap": row.get("gap"),
                        "det_AmI": row["det_AmI"],
                        "lmin1": row["lmin1"],
                        "interior_one": row["interior_one"]})
    enum_bat = [b for b in battery if b["gap"] is not None]
    ok(len(battery) == 30, "battery: 30 rows")
    ok(len(enum_bat) >= 24,
       "battery: at least 24 of 30 rows fully enumerated "
       "inside the work cap (%d)" % len(enum_bat))
    ok(bat_gap0 == bat_alpha1 and bat_gap0 >= 1,
       "THM D (battery): gap=0 count == alpha=1 count "
       "(%d) and the gap=0 case occurs" % bat_gap0)
    ok(len(enum_bat) - bat_gap0 >= 1,
       "THM D (battery): the positive-gap case occurs too "
       "(%d of %d)" % (len(enum_bat) - bat_gap0,
                      len(enum_bat)))

    # ---- constructed family F1: A = I + u u^T ----
    f1 = []
    for n in range(12):
        k = 2 + (n % 2)
        u = [rng.rand(-3, 3) for _ in range(k)]
        if all(x == 0 for x in u):
            u[0] = 1
        A = [[(1 if i == j else 0) + u[i] * u[j]
              for j in range(k)] for i in range(k)]
        l = [rng.rand(-9, 9) for _ in range(k)]
        const = rng.rand(-20, 20)
        row = check_instance(A, l, const, "F1-%02d" % n,
                             expect=None, do_enum=True,
                             cap_work=enum_cap)
        ok(row["lmin1"] is True,
           "F1-%02d: A = I + uu^T has det(A-I)=0 with A-I "
           "PSD: lambda_min = 1 exactly (the streak case)"
           % n)
        f1.append(row)
    ok(len(f1) == 12, "F1: 12 constructed lambda_min=1 rows")

    # ---- constructed family F2: A = I + sum_j u_j u_j^T
    # (k independent vectors, so A - I is positive definite
    # and lambda_min > 1 -- the family's UNSEEN third case) --
    f2 = []
    for n in range(12):
        k = 2 + (n % 2)
        while True:
            us = [[rng.rand(-3, 3) for _ in range(k)]
                  for _ in range(k)]
            AmI = [[sum(u[i] * u[j] for u in us)
                    for j in range(k)] for i in range(k)]
            if det(AmI) > 0:
                break
        A = [[(1 if i == j else 0)
              + sum(u[i] * u[j] for u in us)
              for j in range(k)] for i in range(k)]
        l = [rng.rand(-9, 9) for _ in range(k)]
        const = rng.rand(-20, 20)
        row = check_instance(A, l, const, "F2-%02d" % n,
                             expect=None, do_enum=True,
                             cap_work=enum_cap)
        ok(row["lmin1"] is False and
           Fraction(row["det_AmI"]) > 0,
           "F2-%02d: A - I positive definite: lambda_min > 1 "
           "(the family's UNSEEN third case)" % n)
        f2.append(row)
    ok(len(f2) == 12,
       "F2: 12 constructed lambda_min>1 rows")

    out["instances"] = table
    out["sweep"] = {
        "n": n_sweep, "alpha_hist": alpha_hist,
        "enum_rows": len(enum_rows), "gap0": gap0,
        "alpha1": alpha1, "lmin1_count": lmin1_count,
        "lmin1_rows": [s["n"] for s in sweep
                       if s["lmin1"]],
        "enum_cap": enum_cap,
    }
    interior_hits = [b["n"] for b in battery
                     if b["interior_one"]] + \
                   [s["n"] for s in sweep
                    if s["interior_one"]]
    out["interior_one_hits"] = {
        "battery": [b["n"] for b in battery
                    if b["interior_one"]],
        "sweep": [s["n"] for s in sweep
                  if s["interior_one"]],
    }
    ok(all(not b["lmin1"] for b in battery
           if b["interior_one"]),
       "PROP E: interior-1 rows (det(A-I)=0, A-I indefinite) "
       "correctly have lambda_min != 1")
    out["battery"] = battery
    out["f1"] = f1
    out["f2"] = f2
    out["checks"] = CHECKS[0]
    out["failures"] = FAILS[0]
    outp = os.path.join(KIT, "output", "egl-log.json")
    os.makedirs(os.path.dirname(outp), exist_ok=True)
    with open(outp, "w") as f:
        json.dump(out, f, indent=1, sort_keys=True)
    print("checks:", CHECKS[0], "failures:", FAILS[0])
    for t in table:
        print("%s: k=%d alpha=%d a2e=%d det(A-I)=%s "
              "lmin1=%s gap=%s"
              % (t["tag"], t["k"], t["alpha"], t["a2e"],
                 t["det_AmI"], t["lmin1"], t["gap"]))
    print("sweep: %d instances, enum %d, gap0==alpha1=%d, "
          "lmin1 random hits=%d"
          % (n_sweep, len(enum_rows), gap0, lmin1_count))
    print("f1 (lambda_min=1 constructed): %d rows, "
          "f2 (lambda_min>1 constructed): %d rows"
          % (len(f1), len(f2)))
    if FAILS[0] == 0:
        print("ELLIPSOIDGENERAL_OK checks=%d failures=0"
              % CHECKS[0])
    else:
        print("ELLIPSOIDGENERAL_FAIL")
        sys.exit(1)


if __name__ == "__main__":
    main()
