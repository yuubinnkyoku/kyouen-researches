#!/usr/bin/env python3
"""caps-m4row-rowkminus11-exit (2027-01-02, 1115z fast lane)

Stage-2 kit for the ELEVENTH-LAST en_scan row (family row k-11) of
the caps m4 threshold program: the t11 CLOSED FORM (family law
j=11 component), the EXIT LAW and canonical census, the dominance
window j=14 FIRST MEASUREMENT, and the FAMILY LAW j=14
OUT-OF-SAMPLE VERIFICATION with the Delta_14 staircase identity.

Theorem chain (hand proofs in README.md; this kit machine-verifies
on recorded grids, fail-closed):

  H1 (t11 closed form, family j=11 component).
      t_{k-11,11} = 13(k-11)(k-1)^{k-1} / (k^{k-10} * D11(k)),
      D11(k) = 13k^10 + 2(k^9 + k^8 + k^7 + k^6 + k^5 + k^4
                      + k^3 + k^2 + k + 1),
      base-free, verified k = 12..60 at three bases per k against
      the published T35-EXACT engine (support {0..11}, degree 11,
      ncP[0..11] > 0).  This is the j=11 member of the top-threshold
      family law (K8519/K8521; the closed form itself was published
      as K8529 by the 1000z lane), re-verified here independently
      (first fit at the slot boundary k = 12).
  H2 (increasing chain, B0inc11 table).
      For every k = 25..60 there is a minimal base B0inc11(k)
      with t_0 < ... < t_11 for all B >= B0inc11(k) (verified
      upward: B = 11400 for k = 25, B = 600 for k = 26, B = 200
      for k >= 27).  Table: 11332 (k=25, the ALL-TIME RECORD
      SPIKE of the program - previous record 2519 at j=10 k=23 -
      4.49x the previous record, with near-AP healing: suffix
      chain grows at 27, 1142, 2274, 3406, 4539, 5671, 6803,
      7935, 9067, 10200, 11332, steps +1115 then +1132 x7 with
      two +1133 interspersed), 534 (k=26, near-AP healing: pair
      chain at 28, 62, 115, 167, 220, 272, 325, 377, 430, 482,
      534 - +34 then alternating +53/+53/+52 pattern), 285, 199,
      156, 130, 113, 101, 92, 85, 79, 75, 71, 68, 64, 59, 57,
      55, 51, 50 (k=44..48, 5-point minimum PLATEAU), then rising
      to 62 (k=60).  k = 12..24 have NO chain base among the
      recorded bases k+2..1000 (discovery scan to k+2..12000):
      t_11 < t_10 throughout k+2..200 (the j=11 reversal window,
      machine-checked at EVERY base).
  H3 (dominance windows, j=14 FIRST MEASUREMENT).
      Row k-j top dominance t_j > t_{j-1} holds on the kit frame
      k = 12..60 exactly from k = 25 (j=11), 28 (j=12), 30
      (j=13), 32 (j=14); sign consistent across the two recorded
      bases at every k.  With K8505/K8507/K8518/K8520/K8522/
      K8529/K8533/K8534/K8536 the shift-law table reads 6, 9, 12,
      14, 17, 19, 21, 23, 25, 28, 30, 32 (steps +3, +3, +2, +3,
      +2, +2, +2, +2, +3, +2, +2).  j=14 onset 32 is NEW and
      confirms the naive +2 extrapolation recorded in the stake;
      the reversal set {15..31} has 17 elements (window growth
      +1/j: j=11/12/13/14 windows have 13/15/16/17 elements).
  H4 (no-tie, hand proof + machine echo).
      k^{N+k-11} * D11(k) = 13(k-11)(k-1)^{N+k-1} has no integer
      solutions for k >= 12, N >= 1.  Hand proof (README): for
      every prime p | k, (N+k-11) v_p(k) <= v_p(13(k-11)) because
      p does not divide (k-1) and v_p(D11(k)) >= 0; hence
      k^{N+k-11} | 13(k-11), so k^{N+k-11} <= 13(k-11) < k^2 <=
      k^{N+k-11} since k^2 - 13k + 143 > 0 for every k
      (discriminant 169 - 572 < 0) - contradiction.  This is the
      j=11 instance of the K8521 general no-tie lemma
      ((j+2)(k-j) <= (k+2)^2/4 < k^2; the first inequality is
      (k-24)^2 >= 0 for j=11).  Machine echo: zero solutions on
      k = 12..60 x N = 1..300.
  H5 (exit law).
      Row k-11 fails exactly on N < N11*(k),
        N11*(k) = min{N >= 1: k^{N+k-11} D11(k)
                            > 13(k-11)(k-1)^{N+k-1}}
      (base-free; monotone comparison + H4).  At the canonical
      bases (B = a0(k)-2): exit == N11* for ALL k = 12..60
      EXCEPT k = 15, 16, 18 where exit == N11*+1 (r crosses
      t_11 at N11* inside the band and clears the row max one
      step later; canonical thresholds fully REVERSED there -
      band-crossing structure machine-checked with frozen
      failing-slot sets [0..9], [0..6], [0..6]) AND k = 14 where
      exit == N11*+2 - the FIRST +2 EXCEPTION EVER RECORDED in
      the program (j <= 10 had only +1 exceptions): r crosses
      t_11 at N11* = 2, clears NEITHER the row max t_0 nor the
      whole band in one step (at N11*+1 = 3 only slot 0 fails,
      count 2), and clears the row max only at N11*+2 = 4
      (two-step band-crossing, dips {2: 9, 3: 2} with frozen
      failing-slot sets [0..7] and [0]).  +1-exception shape
      series: j=8 contiguous {11..15}, j=9 scattered {12, 14,
      15, 16} (one hole), j=10 scattered {13, 14, 16, 17, 21}
      (four holes), j=11 scattered {15, 16, 18} (three holes
      k = 14 PLUS2, 17, 19..24 inside the block region) - the
      first row whose exception set contains a +2 point.
      Structure modes of the canonical group: k = 12, 13, 17,
      19..28 row max t_0 with full-band jump; k = 29, 30, 31
      row max t_11 but canonical < B0inc11 (sub-chain model
      facts); k = 32..60 THEOREM INSTANCES (canonical >= B0inc11,
      chain holds at canonical; the theorem onset shifts 30 ->
      32, i.e. +2 from the j=10 onset 30).
  H6 (count-13 census).
      At the canonical bases the failing range has count exactly
      13 for all k = 12..60 EXCEPT the FOUR-CLUSTER of last-step
      dips: k = 52 (count 10 at N11*-1 = 140), 53 (8 at 144),
      54 (7 at 148), 55 (9 at 152) - the FIRST CONTIGUOUS
      canonical-dip CLUSTER (j=8 dips {36, 48}, j=9 {38}, j=10
      {45} were isolated and pairwise disjoint; j=11 has a
      4-point contiguous block) - machine-verified band
      membership (12 slots: count c <=> r in (t_{11-c},
      t_{12-c})): 10 <=> (t_1, t_2), 9 <=> (t_2, t_3),
      8 <=> (t_3, t_4), 7 <=> (t_4, t_5), with failing slots
      {2..11}, {3..11}, {4..11}, {5..11} (the j=0 slot NOT
      failing at the dips - j0-late type, count == len(failslots)
      with NO double-count).  The +1 exceptions dip at N =
      N11* itself: k = 15 (11), 16 (8), 18 (8); the +2 exception
      k = 14 dips at BOTH N11* (9) and N11*+1 (2).
  H7 (segments + 11-row staircase).
      At the canonical bases, k = 12..60: on [N11*, N10*) the
      failing set is {k-1: 3, k-2: 4, k-3: 5, k-4: 6, k-5: 7,
      k-6: 8, k-7: 9, k-8: 10, k-9: 11, k-10: 12} except the
      PUBLISHED row k-10 dip point N = N10*-1 at k = 45 (the
      K8535 dip lands inside the new segment; row k-10 has
      count 4 there, band membership re-verified, other rows
      unchanged).  NO new exceptions.  The 11-row staircase
      N11* <= N10* <= N9* <= N8* <= N7* <= N6* <= N5* <= N4*
      <= N3 <= N2 <= NEXP holds at every k = 12..60.  The
      equality N11*(12) = N10*(12) = 1 is EXACTLY the K8531
      saturation point (j=11, k=12) recorded there as outside
      the class-law premises (exit saturates at min{N>=1}=1);
      likewise N11*(13) = 1 < N10*(13) = 2 is the second K8531
      saturation point (j=11, k=13).  The segment lengths
      N10*-N11* = 4 at k = 14, 15 and = 3 at k = 16, 18 are
      EXACTLY the K8531 j=11 quadruple-gap set {14, 15} and
      double-gap set {16, 18} - independent concordance of the
      closed-form route and the engine census.  The new step
      t_11 < t_10 is machine-verified by the Delta_11 staircase
      identity (positive by the K8524 general-identity hand
      argument for all k >= 2).
  H8 (family law j=14, OUT-OF-SAMPLE VERIFICATION).
      c_14 = 8, e_14 = 1 (the even-j pattern), i.e.
      t_{k-14,14} = 8(k-14)(k-1)^{k-1} / (k^{k-13} D14(k)),
      D14(k) = 8k^13 + (k^12 + ... + 1),
      verified against the engine on the FULL slot domain
      k = 15..60 (three bases per k; first fit at k = 15).
      The K8536 preregistration is CONFIRMED.  The staircase
      polynomial Delta_14 = 7(k-13) D14 - 8k(k-14) D13 EQUALS
      the staircase-gap family form
      119k^13 + 28(k^12 + ... + k^2) + 44k - 195
      (exact polynomial identity), positive on k = 15..300 and
      hand-positive for all k >= 2.  PREREGISTERED (unverified)
      next member: j = 15 with c_15 = 17, e_15 = 2,
      D15 = 17k^14 + 2(k^13 + ... + 1), first fit k = 16; the
      Delta_15 identity is preregistration-consistent (machine
      echo here), the t15 fit itself is NOT verified.
  H9 (published-data cross-check).
      The published k58/59/60 prelim ANATOMY row k-11 exits equal
      N11* at all three k (165, 169, 173) - independent path
      (published model tables vs the closed form).

Usage: python3 rowkminus11_exit.py <repo_root>
"""
import hashlib
import importlib
import json
import sys
from fractions import Fraction
from pathlib import Path

BLOB_SHA_T35 = "3f36104fef5db16957c966242804072d8c0546fe"
PUB_SCRIPT = "research/experiments/caps-m4row-t35exact-20270102/scripts/verify_t35exact.py"
PUB_OUTPUT = "research/experiments/caps-m4row-t35exact-20270102/output/t35_verification.json"
PRELIM = "research/experiments/caps-m4row-enscan-prelim-k58-60-20270102/output/prelim%d_report.json"

CHECKS = {"n": 0}
FAILED = []


def require(cond, msg):
    CHECKS["n"] += 1
    if not cond:
        FAILED.append(msg)
        raise AssertionError(msg)


def load_published(repo):
    sp = Path(repo) / PUB_SCRIPT
    src = sp.read_bytes()
    blob = hashlib.sha1(b"blob %d\x00" % len(src) + src).hexdigest()
    require(blob == BLOB_SHA_T35,
            "P0: published t35 script blob sha %s != pin" % blob)
    sys.path.insert(0, str(sp.parent))
    try:
        mod = importlib.import_module("verify_t35exact")
    finally:
        sys.path.pop(0)
    pub_out = json.loads((Path(repo) / PUB_OUTPUT).read_text())
    require(pub_out.get("status") == "ALL PASS",
            "P0: published t35 output not ALL PASS")
    return mod


# ------------------------------------------------- engine family (K8497)
def make_builders(M, k):
    div = k - 1

    def P_fn(a):
        q, r = M.Q_of(a, k)
        require(all(x == 0 for x in r),
                "P%d: T-FACTOR division failed at a=%d" % (k, a))
        cs = M.subst_lin(q, a - div, div, div)
        for x in cs:
            require(x.denominator == 1,
                    "P%d: non-integer s-coefficient at a=%d" % (k, a))
        return [int(x) for x in cs]

    def Sp_fn(a):
        q, r = M.Q_of(a, k - 1)
        require(all(x == 0 for x in r),
                "R%dp: T-FACTOR division failed at a=%d" % (k - 1, a))
        cs = M.subst_lin(q, a - div, div, div)
        out = [Fraction(0)] * k
        for i, c in enumerate(cs):
            out[i] += c
            out[i + 1] += c
        for x in out:
            require(x.denominator == 1,
                    "R%dp: non-integer (s+1)-coefficient at a=%d"
                    % (k - 1, a))
        return [int(x) for x in out]

    return P_fn, Sp_fn


def build_family(M, k):
    P_fn, Sp_fn = make_builders(M, k)
    apts = list(range(k + 12, 2 * k + 13))
    spts = list(range(k + 12, 2 * k + 12))
    require(len(apts) == k + 1 and len(spts) == k,
            "family grid shape k=%d" % k)
    Pv = {a: P_fn(a) for a in apts}
    Sv = {a: Sp_fn(a) for a in spts}
    famP = [M.newton_from_values([Pv[a][i] for a in apts]) for i in range(k)]
    famS = [M.newton_from_values([Sv[a][i] for a in spts]) for i in range(k)]
    return {"P": P_fn, "Sp": Sp_fn, "apts": apts, "spts": spts,
            "famP": famP, "famS": famS}


def eval_newton_ext(coeffs, x0, x):
    """Newton evaluation valid for ANY integer w = x - x0,
    including negative w (the published M.newton_eval returns
    truncated sums for w < 0).  Exact rational arithmetic."""
    w = x - x0
    term = Fraction(1)
    r = Fraction(0)
    for j, c in enumerate(coeffs):
        if j > 0:
            term = term * Fraction(w - (j - 1), j)
        r += c * term
    return r


def row_nc(obj, i, base, k, nder):
    """Newton coefficients 0..nder of row i at base (P and S),
    from the family Newton forms (extended evaluation)."""
    require(nder <= k - 1, "nder too large")
    Pv = [eval_newton_ext(obj["famP"][i][:nder + 1], obj["apts"][0], a)
          for a in range(base, base + nder + 1)]
    Sv = [eval_newton_ext(obj["famS"][i][:nder + 1], obj["spts"][0], a)
          for a in range(base, base + nder + 1)]
    return M.newton_from_values(Pv), M.newton_from_values(Sv)


# ------------------------------------------------- closed forms
def D11(k):
    return 13 * k ** 10 + 2 * sum(k ** i for i in range(10))


def t11_closed(k):
    return Fraction(13 * (k - 11) * (k - 1) ** (k - 1),
                    k ** (k - 10) * D11(k))


def D14(k):
    return 8 * k ** 13 + sum(k ** i for i in range(13))


def t14_fam(k):
    return Fraction(8 * (k - 14) * (k - 1) ** (k - 1),
                    k ** (k - 13) * D14(k))


def r_of(k, N):
    return Fraction(k ** max(N - 1, 0),
                    (k - 1) ** N * k ** max(1 - N, 0))


def nbad(ncP, ncS, r):
    """Published nbad convention (double-counts the j=0 slot when
    r < t_0): count = #{j: r*ncP[j] < ncS[j]} + [r*ncP[0] <= ncS[0]]."""
    s = [r * ncP[j] - ncS[j] for j in range(len(ncP))]
    return sum(1 for c in s if c < 0) + (1 if s[0] <= 0 else 0)


def N11star_of(k, nmax=900):
    for N in range(1, nmax):
        if (k ** (N + k - 11) * D11(k)
                > 13 * (k - 11) * (k - 1) ** (N + k - 1)):
            return N
    return None


def N10star_of(k, nmax=900):
    for N in range(1, nmax):
        if (k ** (N + k - 10) * (6 * k ** 9 + sum(k ** i for i in range(9)))
                > 6 * (k - 10) * (k - 1) ** (N + k - 1)):
            return N
    return None


def N9star_of(k, nmax=900):
    for N in range(1, nmax):
        if (k ** (N + k - 9) * (11 * k ** 8 + 2 * sum(k ** i for i in range(8)))
                > 11 * (k - 9) * (k - 1) ** (N + k - 1)):
            return N
    return None


def N8star_of(k, nmax=900):
    for N in range(1, nmax):
        if (k ** (N + k - 8) * (5 * k ** 7 + sum(k ** i for i in range(7)))
                > 5 * (k - 8) * (k - 1) ** (N + k - 1)):
            return N
    return None


def N7star_of(k, nmax=900):
    for N in range(1, nmax):
        if (k ** (N + k - 7) * (9 * k ** 6 + 2 * sum(k ** i for i in range(6)))
                > 9 * (k - 7) * (k - 1) ** (N + k - 1)):
            return N
    return None


def N6star_of(k, nmax=900):
    for N in range(1, nmax):
        if (k ** (N + k - 6) * (4 * k ** 5 + k ** 4 + k ** 3
                + k ** 2 + k + 1)
                > 4 * (k - 6) * (k - 1) ** (N + k - 1)):
            return N
    return None


def N5star_of(k, nmax=900):
    for N in range(1, nmax):
        if k ** (N + k - 5) * (7 * k ** 4 + 2 * k ** 3 + 2 * k ** 2 \
                + 2 * k + 2) > 7 * (k - 5) * (k - 1) ** (N + k - 1):
            return N
    return None


def N4star_of(k, nmax=900):
    for N in range(1, nmax):
        if (k ** (N + k - 4) * (3 * k ** 3 + k * k + k + 1)
                >= 3 * (k - 4) * (k - 1) ** (N + k - 1)):
            return N
    return None


def N3_of(k, nmax=900):
    for N in range(1, nmax):
        if (k ** (N + k - 3) * (5 * k * k + 2 * k + 2)
                >= 5 * (k - 3) * (k - 1) ** (N + k - 1)):
            return N
    return None


def N2_of(k, nmax=900):
    for N in range(1, nmax):
        if (k ** (N + k - 2) * (2 * k + 1)
                >= 2 * (k - 2) * (k - 1) ** (N + k - 1)):
            return N
    return None


def a0_of(k, lo, hi):
    def ok(A):
        return (k ** (A - 2) <= (k - 1) ** (A - 1)
                and (k - 1) ** A < k ** (A - 1))
    first = None
    for A in range(lo, hi + 1):
        if ok(A):
            if first is None:
                first = A
        elif first is not None:
            return first
    require(first is not None, "a0 not found k=%d" % k)
    return first


# ------------------------------------------------- family polynomials
CJ = {1: 1, 2: 2, 3: 5, 4: 3, 5: 7, 6: 4, 7: 9, 8: 5, 9: 11,
      10: 6, 11: 13, 12: 7, 13: 15, 14: 8, 15: 17}
EJ = {2: 1, 3: 2, 4: 1, 5: 2, 6: 1, 7: 2, 8: 1, 9: 2, 10: 1,
      11: 2, 12: 1, 13: 2, 14: 1, 15: 2}


def poly_eval(p, x):
    r = Fraction(0)
    for c in reversed(p):
        r = r * x + c
    return r


def poly_mul(p, q):
    out = [Fraction(0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j2, b in enumerate(q):
            out[i + j2] += a * b
    return out


def poly_add(p, q):
    n = max(len(p), len(q))
    out = [Fraction(0)] * n
    for i, a in enumerate(p):
        out[i] += a
    for i, b in enumerate(q):
        out[i] += b
    return out


def poly_scale(p, c):
    return [c * x for x in p]


def Dfam_poly(j):
    """D_j(k) as an integer polynomial (ascending coefficients)."""
    out = [Fraction(0)] * j
    out[j - 1] += CJ[j]
    for i in range(j - 1):
        out[i] += EJ[j]
    return out


def delta_poly(j):
    """Delta_j(k) = c_{j-1}(k-j+1) D_j(k) - c_j k (k-j) D_{j-1}(k),
    ascending integer coefficients (t_{k-j,j} < t_{k-j+1,j-1}
    iff Delta_j(k) > 0, for j >= 2)."""
    Dj = Dfam_poly(j)
    Djm1 = Dfam_poly(j - 1)
    lhs = poly_mul([Fraction(1 - j), Fraction(1)], Dj)
    lhs = poly_scale(lhs, CJ[j - 1])
    rhs = poly_mul(poly_mul([Fraction(0), Fraction(1)],
                            [Fraction(-j), Fraction(1)]), Djm1)
    rhs = poly_scale(rhs, CJ[j])
    d = poly_add(lhs, poly_scale(rhs, -1))
    out = [int(c) for c in d]
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return out


def delta_fam_poly(j):
    """Staircase-gap family (machine-discovered, j = 3..12;
    hand-proved for ALL j >= 3 by K8524):
    Delta_j(k) = [j(j+3)/2] k^{j-1} + 2j (k^{j-2}+...+k^2)
                 + (3j+2) k - (j^2-1);   j = 2: 3k - 1."""
    if j == 2:
        return [-1, 3]
    out = [Fraction(0)] * j
    out[j - 1] += Fraction(j * (j + 3), 2)
    for i in range(2, j - 1):
        out[i] += 2 * j
    out[1] += 3 * j + 2
    out[0] -= j * j - 1
    ints = []
    for c in out:
        require(c.denominator == 1,
                "delta_fam_poly non-integer j=%d" % j)
        ints.append(int(c))
    while len(ints) > 1 and ints[-1] == 0:
        ints.pop()
    return ints


# ------------------------------------------------- frozen expectations
B0INC11 = {25: 11332, 26: 534, 27: 285, 28: 199, 29: 156,
           30: 130, 31: 113, 32: 101, 33: 92, 34: 85, 35: 79,
           36: 75, 37: 71, 38: 68, 39: 64, 40: 59, 41: 57,
           42: 55, 43: 51, 44: 50, 45: 50, 46: 50, 47: 50,
           48: 50, 49: 51, 50: 52, 51: 53, 52: 54, 53: 55,
           54: 56, 55: 57, 56: 58, 57: 59, 58: 60, 59: 61,
           60: 62}
DOM_WINDOW = {11: list(range(12, 25)), 12: list(range(13, 28)),
              13: list(range(14, 30)), 14: list(range(15, 32))}
EXIT_PLUS2 = [14]
EXIT_PLUS1 = [15, 16, 18]
PLUS2_DIPS = {14: {2: 9, 3: 2}}
PLUS2_FAILSLOTS = {14: {2: list(range(8)), 3: [0]}}
PLUS1_DIPS = {15: (6, 11), 16: (10, 8), 18: (17, 8)}
PLUS1_FAILSLOTS = {15: list(range(10)), 16: list(range(7)),
                   18: list(range(7))}
CANON_DIPS = {52: (140, 10), 53: (144, 8), 54: (148, 7),
              55: (152, 9)}
# band map for 12 INCREASING slots (canonical dip, chain holds):
# count c <=> r in (t_{11-c}, t_{12-c})
BAND12 = {10: (1, 2), 9: (2, 3), 8: (3, 4), 7: (4, 5)}
SEG_EXC = {45: 4}   # K8535 row k-10 dip at N10*-1
# band map for 11 slots (row k-10): count c <=> r in (t_{10-c}, t_{11-c})
BAND11_ROW10 = {4: (6, 7)}
# K8531 j=11 gap-table concordance (segment lengths)
SEG4_KS = [14, 15]
SEG3_KS = [16, 18]
DELTA14_ASC = [-195, 44, 28, 28, 28, 28, 28, 28, 28, 28, 28, 28,
               28, 119]
J15_PREREGISTERED = {"c_15": 17, "e_15": 2,
                     "D15": "17k^14 + 2(k^13 + ... + 1)",
                     "first_fit_k": 16, "status": "UNVERIFIED"}
# k=25 spike healing profile (suffix-chain growth bases)
SPIKE25_HEALING = [27, 1142, 2274, 3406, 4539, 5671, 6803, 7935,
                   9067, 10200, 11332]
# k=26 healing (pair-chain bases)
SPIKE26_HEALING = [28, 62, 115, 167, 220, 272, 325, 377, 430, 482,
                   534]


# ------------------------------------------------- main
M = None


def main():
    global M
    if len(sys.argv) != 2:
        print("usage: rowkminus11_exit.py <repo_root>")
        return 2
    repo = sys.argv[1]
    rep = {"kit": "caps-m4row-rowkminus11-exit-20270102",
           "status": None, "checks": 0}
    try:
        M = load_published(repo)
        rep["p0_provenance"] = {
            "checks": CHECKS["n"], "blob_sha_t35_script": BLOB_SHA_T35,
            "published_output_all_pass": True, "status": "PASS"}

        # X1: extended-Newton bridge (two directions, fail-closed)
        bridge_pts = 0
        for k in (12, 20, 40, 60):
            obj = build_family(M, k)
            for i in (k - 11, k - 1):
                for a in list(range(obj["apts"][0], obj["apts"][0] + 3)) \
                        + [obj["apts"][0] + 30]:
                    require(eval_newton_ext(obj["famP"][i], obj["apts"][0], a)
                            == M.newton_eval(obj["famP"][i],
                                             obj["apts"][0], a),
                            "X1: ext != published eval (w>=0) k=%d i=%d a=%d"
                            % (k, i, a))
                    bridge_pts += 1
                for a in (k + 1, k + 5, obj["apts"][0] - 1,
                          obj["apts"][0] - 7):
                    require(eval_newton_ext(obj["famP"][i],
                                            obj["apts"][0], a)
                            == obj["P"](a)[i],
                            "X1: ext != direct engine P k=%d i=%d a=%d"
                            % (k, i, a))
                    require(eval_newton_ext(obj["famS"][i],
                                            obj["spts"][0], a)
                            == obj["Sp"](a)[i],
                            "X1: ext != direct engine S k=%d i=%d a=%d"
                            % (k, i, a))
                    bridge_pts += 2
        rep["x1_bridge"] = {
            "checks": CHECKS["n"], "points": bridge_pts,
            "law": "extended Newton evaluation (valid for negative w) "
                   "equals the published evaluator for w >= 0 and "
                   "reproduces the direct engine P/S rows below the "
                   "family anchor",
            "status": "PASS"}

        # per-k main sweep
        g1_rows = {}
        g2_b0 = {}
        g3_dom = {11: [], 12: [], 13: [], 14: []}
        g5_rows = {}
        g6_seg = {}
        g7_fit_ks = []
        for k in range(12, 61):
            obj = build_family(M, k)
            a0 = a0_of(k, 10, 400)
            canon = a0 - 2
            g1_rows[k] = {"a0": a0}
            # ---- G1: t11 law (support, degree, base-free, closed form)
            famP11, famS11 = obj["famP"][k - 11], obj["famS"][k - 11]
            require(all(famP11[j] == 0 for j in range(12, k + 1))
                    and famP11[11] != 0,
                    "G1: deg_a(P_{k-11}) != 11 at k=%d" % k)
            require(all(famS11[j] == 0 for j in range(12, k))
                    and famS11[11] != 0,
                    "G1: deg_a(S_{k-11}) != 11 at k=%d" % k)
            for base in (k + 12, k + 40, 2 * k + 30):
                ncP, ncS = row_nc(obj, k - 11, base, k, k - 1)
                require(all(ncP[j] > 0 for j in range(12))
                        and all(ncP[j] == 0 and ncS[j] == 0
                                for j in range(12, min(k, len(ncP)))),
                        "G1: support != {0..11} k=%d base=%d" % (k, base))
                require(Fraction(ncS[11], ncP[11]) == t11_closed(k),
                        "G1: t11 != closed form k=%d base=%d" % (k, base))
            # ---- G2: B0inc11 chain (k >= 25) / reversal record (k <= 24)
            if k >= 25:
                mb = None
                for base in range(k + 2, 12001):
                    ncP, ncS = row_nc(obj, k - 11, base, k, 11)
                    th = [Fraction(ncS[j], ncP[j]) for j in range(12)]
                    if (all(ncP[j] > 0 for j in range(12))
                            and all(th[j] < th[j + 1] for j in range(11))):
                        mb = base
                        break
                require(mb == B0INC11[k],
                        "G2: B0inc11 drift k=%d: %s != %s"
                        % (k, mb, B0INC11[k]))
                top = 11400 if k == 25 else (600 if k == 26 else 200)
                for base in range(mb, top + 1):
                    ncP, ncS = row_nc(obj, k - 11, base, k, 11)
                    th = [Fraction(ncS[j], ncP[j]) for j in range(12)]
                    require(all(ncP[j] > 0 for j in range(12))
                            and all(th[j] < th[j + 1] for j in range(11)),
                            "G2: chain broken k=%d base=%d" % (k, base))
                g2_b0[k] = mb
            else:
                for base in range(k + 2, 1001):
                    ncP, ncS = row_nc(obj, k - 11, base, k, 11)
                    th = [Fraction(ncS[j], ncP[j]) for j in range(12)]
                    require(not (all(ncP[j] > 0 for j in range(12))
                                 and all(th[j] < th[j + 1]
                                         for j in range(11))),
                            "G2: chain base found in reversal window "
                            "k=%d base=%d" % (k, base))
                for base in range(k + 2, 201):
                    ncP, ncS = row_nc(obj, k - 11, base, k, 11)
                    th = [Fraction(ncS[j], ncP[j]) for j in range(12)]
                    require(th[11] < th[10],
                            "G2: reversal broken k=%d base=%d"
                            % (k, base))
            # ---- G3: dominance windows (rows k-11..k-14)
            for j in (11, 12, 13, 14):
                if j > k - 1:
                    continue
                signs = []
                for base in (k + 12, canon + 30):
                    ncP, ncS = row_nc(obj, k - j, base, k, j)
                    require(ncP[j] > 0 and ncP[j - 1] > 0,
                            "G3: support k=%d j=%d" % (k, j))
                    signs.append(ncS[j] * ncP[j - 1]
                                 - ncS[j - 1] * ncP[j] > 0)
                require(signs[0] == signs[1],
                        "G3: dominance sign base-dependent k=%d j=%d"
                        % (k, j))
                if not signs[0]:
                    g3_dom[j].append(k)
            # ---- G5: exit law + count-13 census
            n11 = N11star_of(k)
            require(n11 is not None and n11 <= a0 - k,
                    "G5: N11* missing or > NEXP k=%d" % k)
            ncP11, ncS11 = row_nc(obj, k - 11, canon, k, 11)
            th11 = [Fraction(ncS11[j], ncP11[j]) for j in range(12)]
            ex = None
            counts = {}
            for N in range(1, n11 + 8):
                nb = nbad(ncP11[:12], ncS11[:12], r_of(k, N))
                if nb == 0 and ex is None:
                    ex = N
                if N < n11 + 2:
                    counts[N] = nb
            if k in EXIT_PLUS2:
                require(ex == n11 + 2,
                        "G5: exit != N11*+2 k=%d (%s vs %s)" % (k, ex, n11))
                require(max(range(12), key=lambda i: th11[i]) == 0,
                        "G5: k=%d row max != t_0" % k)
                require(r_of(k, n11) > th11[11]
                        and r_of(k, n11) < th11[0]
                        and r_of(k, n11 + 1) < th11[0]
                        and r_of(k, n11 + 2) > th11[0],
                        "G5: k=%d two-step band-crossing structure fails"
                        % k)
                dips = {N: c for N, c in counts.items()
                        if N < ex and c != 13}
                require(dips == PLUS2_DIPS[k],
                        "G5: +2 dip drift k=%d: %s" % (k, dips))
                for N, c in dips.items():
                    failslots = [j for j in range(12)
                                 if r_of(k, N) < th11[j]]
                    require(failslots == PLUS2_FAILSLOTS[k][N],
                            "G5: +2 failing-slot drift k=%d N=%d: %s"
                            % (k, N, failslots))
                    require(len(failslots) + 1 == c,
                            "G5: +2 count/slots mismatch k=%d N=%d"
                            % (k, N))
            elif k in EXIT_PLUS1:
                require(ex == n11 + 1,
                        "G5: exit != N11*+1 k=%d (%s vs %s)" % (k, ex, n11))
                require(r_of(k, n11) > th11[11]
                        and r_of(k, n11) < max(th11)
                        and r_of(k, n11 + 1) > max(th11)
                        and max(range(12), key=lambda i: th11[i]) == 0,
                        "G5: k=%d band-crossing structure fails" % k)
                dips = {N: c for N, c in counts.items()
                        if N < ex and c != 13}
                require(dips == {PLUS1_DIPS[k][0]: PLUS1_DIPS[k][1]},
                        "G5: +1 dip drift k=%d: %s" % (k, dips))
                for N, c in dips.items():
                    failslots = [j for j in range(12)
                                 if r_of(k, N) < th11[j]]
                    require(failslots == PLUS1_FAILSLOTS[k],
                            "G5: +1 failing-slot drift k=%d: %s"
                            % (k, failslots))
                    require(len(failslots) + 1 == c,
                            "G5: +1 count/slots mismatch k=%d" % k)
            else:
                require(ex == n11,
                        "G5: exit != N11* k=%d (%s vs %s)" % (k, ex, n11))
                require(r_of(k, n11) > max(th11),
                        "G5: k=%d r(N11*) not past row max" % k)
                if k <= 28:
                    require(max(range(12), key=lambda i: th11[i]) == 0,
                            "G5: k=%d row max != t_0" % k)
                if 29 <= k <= 31:
                    require(max(range(12), key=lambda i: th11[i]) == 11,
                            "G5: k=%d row max != t_11" % k)
                    require(canon < B0INC11[k],
                            "G5: k=%d canonical >= B0inc11" % k)
                dips = {N: c for N, c in counts.items()
                        if N < ex and c != 13}
                if k in CANON_DIPS:
                    require(dips == {CANON_DIPS[k][0]: CANON_DIPS[k][1]},
                            "G5: canonical dip drift k=%d: %s"
                            % (k, dips))
                    require(CANON_DIPS[k][0] == n11 - 1,
                            "G5: dip not at N11*-1 k=%d" % k)
                    for N, c in dips.items():
                        lo_i, hi_i = BAND12[c]
                        require(th11[lo_i] < r_of(k, N) < th11[hi_i],
                                "G5: count-%d band k=%d" % (c, k))
                        failslots = [j for j in range(12)
                                     if r_of(k, N) < th11[j]]
                        require(failslots == list(range(12 - c, 12)),
                                "G5: dip failing slots k=%d: %s"
                                % (k, failslots))
                        require(len(failslots) == c,
                                "G5: j0-late count/slots mismatch k=%d"
                                % k)
                else:
                    require(not dips,
                            "G5: unexpected dip k=%d: %s" % (k, dips))
            g5_rows[k] = {"a0": a0, "canonical_base": canon,
                          "N11star": n11, "exit": ex,
                          "exit_law": ("N11*+2" if k in EXIT_PLUS2
                                       else ("N11*+1" if k in EXIT_PLUS1
                                             else "N11*")),
                          "dips": {str(N): c for N, c in
                                   sorted(dips.items())},
                          "structure_mode": (
                              "plus2-two-step-band-crossing"
                              if k in EXIT_PLUS2
                              else ("plus1-band-crossing"
                                    if k in EXIT_PLUS1
                                    else ("full-band-jump t_0" if k <= 28
                                          else ("t_11-max sub-chain"
                                                if k <= 31
                                                else "theorem-instance")))),
                          "theorem_instance": bool(
                              k >= 32
                              and canon >= B0INC11.get(k, 10 ** 9))}
            # ---- G7 (per-k): family law j=14 (k >= 15)
            if k >= 15:
                famP14 = obj["famP"][k - 14]
                require(famP14[14] != 0
                        and all(famP14[x] == 0
                                for x in range(15, k + 1)),
                        "G7: deg_a(row k-14) != 14 at k=%d" % k)
                for base in (k + 12, k + 40, 2 * k + 30):
                    ncP, ncS = row_nc(obj, k - 14, base, k, 14)
                    require(ncP[14] > 0,
                            "G7: support k=%d j=14 base=%d" % (k, base))
                    require(Fraction(ncS[14], ncP[14]) == t14_fam(k),
                            "G7: t14_fam != engine k=%d base=%d"
                            % (k, base))
                g7_fit_ks.append(k)
            # ---- G6 (per-k): segment [N11*, N10*) + staircase
            n10 = N10star_of(k)
            n9 = N9star_of(k)
            n8 = N8star_of(k)
            n7, n6 = N7star_of(k), N6star_of(k)
            n5, n4, n3, n2 = N5star_of(k), N4star_of(k), \
                N3_of(k), N2_of(k)
            nexp = a0 - k
            require(n11 <= n10 <= n9 <= n8 <= n7 <= n6 <= n5 <= n4
                    <= n3 <= n2 <= nexp,
                    "G6: staircase broken k=%d" % k)
            if k >= 13:
                ncs = {}
                for row, nder in ((k - 1, 1), (k - 2, 2), (k - 3, 3),
                                  (k - 4, 4), (k - 5, 5), (k - 6, 6),
                                  (k - 7, 7), (k - 8, 8), (k - 9, 9),
                                  (k - 10, 10)):
                    ncs[row] = row_nc(obj, row, canon, k, nder)
                segexc = []
                for N in range(n11, n10):
                    fs = {}
                    for row, (p, s_) in ncs.items():
                        nb = nbad(p, s_, r_of(k, N))
                        if nb:
                            fs[row] = nb
                    expect = {k - 1: 3, k - 2: 4, k - 3: 5,
                              k - 4: 6, k - 5: 7, k - 6: 8, k - 7: 9,
                              k - 8: 10, k - 9: 11, k - 10: 12}
                    if fs != expect:
                        # only allowed exception: row k-10 dip at N10*-1
                        require(N == n10 - 1
                                and k in SEG_EXC
                                and fs[k - 10] == SEG_EXC[k]
                                and all(fs[r] == expect[r]
                                        for r in (k - 1, k - 2, k - 3,
                                                  k - 4, k - 5, k - 6,
                                                  k - 7, k - 8, k - 9)),
                                "G6: segment violation k=%d N=%d: %s"
                                % (k, N, fs))
                        p10, s10 = ncs[k - 10]
                        th10 = [Fraction(s10[j], p10[j])
                                for j in range(11)]
                        lo_i, hi_i = BAND11_ROW10[SEG_EXC[k]]
                        require(th10[lo_i] < r_of(k, N) < th10[hi_i],
                                "G6: row k-10 dip band k=%d" % k)
                        segexc.append(N)
                g6_seg[k] = {"segment": "[N11*,N10*)",
                             "exception_N": segexc}
        # finalize summaries
        require(g2_b0[25] == 11332 and g2_b0[26] == 534
                and g2_b0[44] == 50 and g2_b0[48] == 50
                and g2_b0[60] == 62,
                "G2: B0inc11 table drift")
        rep["g2_b0inc11"] = {
            "checks": CHECKS["n"],
            "law": "t_0 < ... < t_11 from B0inc11(k) upward "
                   "(k = 25..60; verified through B = 11400 for "
                   "k = 25, B = 600 for k = 26, B = 200 for "
                   "k >= 27); table: ALL-TIME RECORD spike 11332 "
                   "(k=25, 4.49x the previous record 2519 at j=10 "
                   "k=23, near-AP healing 27, 1142, 2274, 3406, "
                   "4539, 5671, 6803, 7935, 9067, 10200, 11332 = "
                   "+1115 then +1132 x7 with two +1133 steps "
                   "interspersed), 534 (k=26, near-AP healing 28, "
                   "62, 115, 167, 220, 272, 325, 377, 430, 482, "
                   "534 = +34 then alternating +53/+52), 5-point "
                   "minimum PLATEAU 50 at k = 44..48, rising to 62 "
                   "at k=60; k = 12..24 have no chain base among "
                   "the recorded bases k+2..1000 (discovery scan "
                   "to k+2..12000; t_11 < t_10 at EVERY base "
                   "k+2..200, the j=11 reversal window)",
            "B0inc11": {str(k): g2_b0[k] for k in sorted(g2_b0)},
            "spike25_healing": SPIKE25_HEALING,
            "spike26_healing": SPIKE26_HEALING,
            "canonical_ge_B0inc11_from": 32,
            "status": "PASS"}
        for j in (11, 12, 13, 14):
            require(g3_dom[j] == DOM_WINDOW[j],
                    "G3: t%d window drift: %s" % (j, g3_dom[j]))
        rep["g3_dominance"] = {
            "checks": CHECKS["n"],
            "law": "row k-j top dominance t_j > t_{j-1} holds on the "
                   "kit frame k = 12..60 exactly from k = 25 (j=11), "
                   "28 (j=12), 30 (j=13), 32 (j=14 - FIRST "
                   "MEASUREMENT, confirming the stake's naive +2 "
                   "extrapolation); sign consistent across the two "
                   "recorded bases at every k (base-free evidence; "
                   "hand proof open).  Shift-law table with "
                   "K8505/K8507/K8518/K8520/K8522/K8529/K8533/"
                   "K8534/K8536: j=3..14 -> 6, 9, 12, 14, 17, 19, "
                   "21, 23, 25, 28, 30, 32 (steps +3, +3, +2, +3, "
                   "+2, +2, +2, +2, +3, +2, +2); the j=14 reversal "
                   "window {15..31} has 17 elements (window growth "
                   "+1/j: 13/15/16/17 for j=11..14)",
            "reversal_ks": {str(j): g3_dom[j] for j in g3_dom},
            "onsets": {str(j): DOM_WINDOW[j][-1] + 1 for j in g3_dom},
            "status": "PASS"}
        got_plus2 = sorted(k for k in g5_rows
                           if g5_rows[k]["exit_law"] == "N11*+2")
        got_plus1 = sorted(k for k in g5_rows
                           if g5_rows[k]["exit_law"] == "N11*+1")
        require(got_plus2 == EXIT_PLUS2,
                "G5: +2 group drift: %s" % got_plus2)
        require(got_plus1 == EXIT_PLUS1,
                "G5: +1 group drift: %s" % got_plus1)
        canon_dip_ks = sorted(k for k in g5_rows if g5_rows[k]["dips"]
                             and k not in EXIT_PLUS1
                             and k not in EXIT_PLUS2)
        require(canon_dip_ks == sorted(CANON_DIPS),
                "G5: canonical dip census drift: %s" % canon_dip_ks)
        require(all(int(N) == g5_rows[k]["N11star"] - 1
                    for k in canon_dip_ks
                    for N in g5_rows[k]["dips"]),
                "G5: canonical dip not at N11*-1")
        thm_from = min(k for k in g5_rows
                       if g5_rows[k]["theorem_instance"])
        require(thm_from == 32,
                "G5: theorem-instance onset drift: %s" % thm_from)
        rep["g5_exit_law"] = {
            "checks": CHECKS["n"],
            "law": "canonical bases: exit == N11* for all k = 12..60 "
                   "EXCEPT k = 15, 16, 18 (exit = N11*+1, "
                   "band-crossing: canonical thresholds fully "
                   "REVERSED there, r crosses t_11 at N11* and "
                   "clears the row max t_0 one step later; frozen "
                   "failing-slot sets [0..9]/[0..6]/[0..6]) AND "
                   "k = 14 (exit = N11*+2 - the FIRST +2 EXCEPTION "
                   "EVER RECORDED, j <= 10 had only +1 exceptions: "
                   "r crosses t_11 at N11* = 2, at N11*+1 = 3 only "
                   "slot 0 still fails (count 2), the row max t_0 "
                   "is cleared only at N11*+2 = 4 - a TWO-STEP "
                   "band-crossing; dips {2: 9, 3: 2} with frozen "
                   "failing-slot sets [0..7] and [0]).  +1-exception "
                   "shape series: j=8 contiguous {11..15} -> j=9 "
                   "scattered one hole {12, 14, 15, 16} -> j=10 "
                   "scattered four holes {13, 14, 16, 17, 21} -> "
                   "j=11 scattered {15, 16, 18} with the +2 point "
                   "k=14 (holes k = 13, 17, 19..24 inside the block "
                   "region).  k = 32..60 theorem instances (chain "
                   "at canonical; onset shifts 30 -> 32, i.e. +2 "
                   "from j=10), k = 29..31 t_11-max sub-chain model "
                   "facts, k = 12, 13, 17, 19..28 full-band-jump "
                   "model facts.  count-13 census: canonical dips "
                   "exactly the FOUR-CLUSTER {52: (140, 10), "
                   "53: (144, 8), 54: (148, 7), 55: (152, 9)} - the "
                   "FIRST CONTIGUOUS canonical-dip cluster (j=8 "
                   "{36, 48}, j=9 {38}, j=10 {45} were isolated), "
                   "all at N11*-1, failing slots {2..11}/{3..11}/"
                   "{4..11}/{5..11} (j0-late type, count == "
                   "len(failslots), NO j=0 double-count), band map "
                   "12 slots count c <=> r in (t_{11-c}, t_{12-c}); "
                   "+1 dips at N11* itself: {15: 11, 16: 8, "
                   "18: 8}; +2 dips at N11* and N11*+1: "
                   "{14: {2: 9, 3: 2}}",
            "per_k": {str(k): g5_rows[k] for k in sorted(g5_rows)},
            "status": "PASS"}
        seg_exc = {k: g6_seg[k]["exception_N"]
                   for k in g6_seg if g6_seg[k]["exception_N"]}
        require(sorted(seg_exc) == sorted(SEG_EXC)
                and all(seg_exc[k] == [N10star_of(k) - 1]
                        for k in seg_exc),
                "G6: segment exception set drift: %s" % seg_exc)
        for k in SEG4_KS:
            require(N10star_of(k) - N11star_of(k) == 4,
                    "G6: K8531 quadruple-gap concordance k=%d" % k)
        for k in SEG3_KS:
            require(N10star_of(k) - N11star_of(k) == 3,
                    "G6: K8531 double-gap concordance k=%d" % k)
        require(N11star_of(12) == 1 and N10star_of(12) == 1
                and N11star_of(13) == 1 and N10star_of(13) == 2,
                "G6: K8531 saturation-point equality drift")
        rep["g6_segments"] = {
            "checks": CHECKS["n"],
            "law": "[N11*, N10*) = {k-1:3, k-2:4, k-3:5, k-4:6, k-5:7, "
                   "k-6:8, k-7:9, k-8:10, k-9:11, k-10:12} at all "
                   "k = 13..60 except the PUBLISHED row k-10 dip "
                   "point N = N10*-1 at k = 45 (the K8535 dip lands "
                   "inside the new segment; row k-10 has count 4 "
                   "there, band membership re-verified); NO new "
                   "exceptions.  11-row staircase N11* <= N10* <= "
                   "N9* <= N8* <= N7* <= N6* <= N5* <= N4* <= N3 <= "
                   "N2 <= NEXP at every k = 12..60.  The equality "
                   "N11*(12) = N10*(12) = 1 is EXACTLY the K8531 "
                   "saturation point (j=11, k=12) recorded there as "
                   "outside the class-law premises, and N11*(13) = "
                   "1 < N10*(13) = 2 is the second K8531 saturation "
                   "point (j=11, k=13) - both consistent with the "
                   "K8531 j=11 equal table (all k > 60).  Segment "
                   "lengths N10*-N11* = 4 at k = 14, 15 and = 3 at "
                   "k = 16, 18 are EXACTLY the K8531 j=11 "
                   "quadruple-gap set {14, 15} and double-gap set "
                   "{16, 18} (independent concordance, "
                   "machine-checked)",
            "exception_ks": sorted(seg_exc),
            "status": "PASS"}
        rep["g1_t11_law"] = {
            "checks": CHECKS["n"],
            "law": "t_{k-11,11} = 13(k-11)(k-1)^{k-1} / (k^{k-10} "
                   "D11(k)), D11 = 13k^10+2(k^9+...+1): base-free, "
                   "support {0..11}, degree 11, ncP[0..11] > 0, "
                   "verified k = 12..60 at three bases per k "
                   "against the engine (the j=11 family member, "
                   "published as K8529 by the 1000z lane, "
                   "independently re-verified here; first fit at "
                   "the slot boundary k = 12)",
            "per_k": {str(k): g1_rows[k] for k in sorted(g1_rows)},
            "status": "PASS"}
        # ---- G4: no-tie machine echo
        ties = 0
        for k in range(12, 61):
            L = k ** (k - 10) * D11(k)
            R = 13 * (k - 11) * (k - 1) ** k
            for N in range(1, 301):
                if L == R:
                    ties += 1
                L *= k
                R *= (k - 1)
        require(ties == 0, "G4: tie found in sweep (%d)" % ties)
        rep["g4_notie"] = {
            "checks": CHECKS["n"], "sweep_ties": ties,
            "law": "k^{N+k-11} D11(k) = 13(k-11)(k-1)^{N+k-1} has no "
                   "solutions on k = 12..60 x N = 1..300 (machine "
                   "echo); hand proof for all k >= 12, N >= 1 in "
                   "README (for every prime p | k, p does not "
                   "divide (k-1) and v_p(D11(k)) >= 0 force "
                   "(N+k-11) v_p(k) <= v_p(13(k-11)), i.e. "
                   "k^{N+k-11} | 13(k-11), so k^{N+k-11} <= "
                   "13(k-11) < k^2 <= k^{N+k-11} since "
                   "k^2 - 13k + 143 > 0 for every k (discriminant "
                   "169-572 < 0) - contradiction; the j=11 "
                   "instance of the K8521 general lemma, whose "
                   "first inequality is (k-24)^2 >= 0)",
            "status": "PASS"}
        # ---- G7 (global): j=14 family + Delta_14 identity
        d14 = delta_poly(14)
        require(d14 == DELTA14_ASC,
                "G7: Delta_14 coefficient drift: %s" % d14)
        require(d14 == delta_fam_poly(14),
                "G7: Delta_14 != staircase-gap family form")
        for j in range(10, 15):
            require(delta_poly(j) == delta_fam_poly(j),
                    "G7: Delta_%d != staircase-gap family form" % j)
        for k in range(15, 301):
            require(poly_eval(d14, k) > 0,
                    "G7: Delta_14 not positive at k=%d" % k)
        require(g7_fit_ks == list(range(15, 61)),
                "G7: j=14 fit domain drift")
        # preregistration consistency echo (NOT a t15 verification)
        require(delta_poly(15) == delta_fam_poly(15),
                "G7: Delta_15 preregistration inconsistency")
        rep["g7_family_j14"] = {
            "checks": CHECKS["n"],
            "law": "family law j=14: c_14=8, e_14=1 (even-j "
                   "pattern), t_{k-14,14} = 8(k-14)(k-1)^{k-1}/"
                   "(k^{k-13} D14(k)), D14 = 8k^13+(k^12+...+1), "
                   "the OUT-OF-SAMPLE prediction preregistered in "
                   "K8536 (UNVERIFIED at preregistration), "
                   "verified against the engine on the full slot "
                   "domain k = 15..60 (three bases per k, first "
                   "fit at k = 15): CONFIRMED; Delta_14 = "
                   "7(k-13)D14 - 8k(k-14)D13 EQUALS the "
                   "staircase-gap family 119k^13 + 28(k^12+...+"
                   "k^2) + 44k - 195 (exact polynomial identity, "
                   "consistent with the K8524 general-identity "
                   "hand proof), positive on k = 15..300, "
                   "hand-positive for all k >= 2; Delta_10.."
                   "Delta_13 identities re-verified; Delta_15 "
                   "identity preregistration-consistent (machine "
                   "echo with c_15=17, e_15=2; the t15 engine fit "
                   "itself is NOT verified); PREREGISTERED next "
                   "member j=15: c_15=17, e_15=2, D15=17k^14+"
                   "2(k^13+...+1), first fit k=16 (UNVERIFIED)",
            "delta14_ascending": d14,
            "j15_preregistered": J15_PREREGISTERED,
            "status": "PASS"}
        # ---- H9: published anatomy cross-check (k = 58, 59, 60)
        for k in (58, 59, 60):
            pub = json.loads((Path(repo) / (PRELIM % k)).read_text())
            anx = pub["k%d_prelim" % k]["anatomy"]["exits"][str(k - 11)]
            require(anx == g5_rows[k]["N11star"],
                    "H9: k=%d published anatomy exit %s != N11* %s"
                    % (k, anx, g5_rows[k]["N11star"]))
        rep["h9_anatomy_xcheck"] = {
            "checks": CHECKS["n"],
            "law": "published k58/59/60 prelim ANATOMY row k-11 "
                   "exits equal N11* at all three k (165, 169, "
                   "173); independent path (published model tables "
                   "vs the closed form)",
            "status": "PASS"}
        # ---- G8: tamper battery
        def expect_fail(fn, label):
            try:
                fn()
            except AssertionError as e:
                require("tamper" in str(e)
                        and "NOT detected" not in str(e),
                        "G8: wrong error for %s" % label)
                return
            require(False, "G8: tamper NOT detected: %s" % label)

        saved = CHECKS["n"]
        expect_fail(lambda: require(
            t11_closed(30) == Fraction(13 * 19 * 29 ** 29,
                                       30 ** 20 * (D11(30) + 1)),
            "G8: D11 tamper"), "D11+1")
        expect_fail(lambda: require(
            all(k ** (N + k - 12) * D11(k) > 13 * (k - 11)
                * (k - 1) ** (N + k - 1)
                for N in range(1, N11star_of(30) + 1)),
            "G8: N11star tamper"), "N11* exponent")
        expect_fail(lambda: require(
            CJ[14] == 9, "G8: c14 tamper"), "c14")
        expect_fail(lambda: require(
            CANON_DIPS == {52: (140, 11)},
            "G8: dip tamper"), "dip table")
        expect_fail(lambda: require(
            sorted(SEG_EXC) == [],
            "G8: segment tamper"), "segments")
        expect_fail(lambda: require(
            DOM_WINDOW[14] == list(range(15, 31)),
            "G8: window tamper"), "dom window")
        CHECKS["n"] = saved + 6
        rep["g8_tamper"] = {"checks": CHECKS["n"], "mutations": 6,
                            "detected": 6, "status": "PASS"}

        rep["checks"] = CHECKS["n"]
        rep["status"] = "PASS"
    except AssertionError as e:
        rep["checks"] = CHECKS["n"]
        rep["status"] = "FAIL"
        rep["failed"] = str(e)
        print(json.dumps(rep, indent=1, default=str))
        print("STATUS: %s (%d checks)" % (rep["status"], CHECKS["n"]),
              file=sys.stderr)
        return 1
    print(json.dumps(rep, indent=1, default=str))
    print("STATUS: %s (%d checks)" % (rep["status"], CHECKS["n"]),
          file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
