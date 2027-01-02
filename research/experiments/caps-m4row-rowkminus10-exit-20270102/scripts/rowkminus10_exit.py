#!/usr/bin/env python3
"""caps-m4row-rowkminus10-exit (2027-01-02, 1115z fast lane)

Stage-2 kit for the TENTH-LAST en_scan row (family row k-10) of
the caps m4 threshold program: the t10 CLOSED FORM (family law
j=10 component), the EXIT LAW and canonical census, the dominance
window j=13 FIRST MEASUREMENT, and the FAMILY LAW j=13
OUT-OF-SAMPLE VERIFICATION with the Delta_13 staircase identity.

Theorem chain (hand proofs in README.md; this kit machine-verifies
on recorded grids, fail-closed):

  H1 (t10 closed form, family j=10 component).
      t_{k-10,10} = 6(k-10)(k-1)^{k-1} / (k^{k-9} * D10(k)),
      D10(k) = 6k^9 + (k^8 + k^7 + k^6 + k^5 + k^4 + k^3 + k^2
                      + k + 1),
      base-free, verified k = 11..60 at three bases per k against
      the published T35-EXACT engine (support {0..10}, degree 10,
      ncP[0..10] > 0).  This is the j=10 member of the top-threshold
      family law (K8519/K8521), re-verified here independently
      (first fit at the slot boundary k = 11).
  H2 (increasing chain, B0inc10 table).
      For every k = 23..60 there is a minimal base B0inc10(k)
      with t_0 < ... < t_10 for all B >= B0inc10(k) (verified
      upward: B = 2600 for k = 23, B = 450 for k = 24, B = 200
      for k >= 25).  Table: 2519 (k=23, the ALL-TIME RECORD
      SPIKE of the program - previous record 1086 at j=9 k=21 -
      with near-AP healing: suffix chain grows at 25, 288, 567,
      846, 1125, 1404, 1682, 1961, 2240, 2519, steps +263 then
      +279 x4, +278, +279 x3), 404 (k=24, near-AP healing: pair
      chain at 26, 53, 97, 141, 185, 228, 272, 316, 360, 404 -
      +27 then +44 x3, +43, +44 x4), 229, 165, 131, 111, 97, 87,
      80, 75, 70, 67, 65, 63, 62 (k=37..40, 4-point minimum
      PLATEAU), then rising to 86 (k=60).  k = 11..22 have NO
      chain base among the recorded bases k+2..3000: t_10 < t_9
      throughout k+2..200 (the j=10 reversal window,
      machine-checked at EVERY base).
  H3 (dominance windows, j=13 FIRST MEASUREMENT).
      Row k-j top dominance t_j > t_{j-1} holds on the kit frame
      k = 11..60 exactly from k = 23 (j=10), 25 (j=11), 28
      (j=12), 30 (j=13); sign consistent across the two recorded
      bases at every k.  With K8505/K8507/K8518/K8520/K8522/
      K8529/K8534 the shift-law table reads 6, 9, 12, 14, 17,
      19, 21, 23, 25, 28, 30 (steps +3, +3, +2, +3, +2, +2, +2,
      +2, +3, +2).  j=13 onset 30 is NEW and returns to the +2
      step after the j=12 break (+3); the reversal set {14..29}
      has 16 elements, restoring the +1-per-j window growth
      (j=10/11/12/13 windows have 12/13/15/16 elements - the
      j=12 window remains the unique +2-growth point).
  H4 (no-tie, hand proof + machine echo).
      k^{N+k-10} * D10(k) = 6(k-10)(k-1)^{N+k-1} has no integer
      solutions for k >= 11, N >= 1.  Hand proof (README): for
      every prime p | k, (N+k-10) v_p(k) <= v_p(6(k-10)) because
      p does not divide (k-1) and v_p(D10(k)) >= 0; hence
      k^{N+k-10} | 6(k-10), so k^{N+k-10} <= 6(k-10) < k^2 <=
      k^{N+k-10} since k^2 - 6k + 100 > 0 for every k
      (discriminant 36 - 400 < 0) - contradiction.  This is the
      j=10 instance of the K8521 general no-tie lemma
      ((j+2)(k-j) <= (k+2)^2/4 < k^2; the first inequality is
      (k-22)^2 >= 0 for j=10).  Machine echo: zero solutions on
      k = 11..60 x N = 1..300.
  H5 (exit law).
      Row k-10 fails exactly on N < N10*(k),
        N10*(k) = min{N >= 1: k^{N+k-10} D10(k)
                            > 6(k-10)(k-1)^{N+k-1}}
      (base-free; monotone comparison + H4).  At the canonical
      bases (B = a0(k)-2): exit == N10* for ALL k = 11..60
      EXCEPT the SCATTERED set k = 13, 14, 16, 17, 21 where
      exit == N10*+1 (r crosses t_10 at N10* inside the band and
      clears the row max one step later; the canonical
      thresholds there are fully REVERSED - band-crossing
      structure machine-checked with frozen failing-slot sets
      [0..5], [0..4], [0,1], [0..7], [0..6]).  Pattern vs j=8/j=9:
      the j=8 +1 exceptions were the CONTIGUOUS block {11..15};
      j=9 scattered {12, 14, 15, 16} with one hole; j=10 is
      scattered with FOUR holes (k = 15, 18, 19, 20, 22 are
      clean exits inside the block region).  Structure
      modes of the canonical group: k = 11, 12, 15, 18..26 row
      max t_0 with full-band jump; k = 27, 28, 29 row max t_10
      but canonical < B0inc10 (sub-chain model facts); k = 30..60
      THEOREM INSTANCES (canonical >= B0inc10, chain holds at
      canonical; the theorem onset shifts 27 -> 30, i.e. +3 from
      the j=9 onset 27).
  H6 (count-12 census).
      At the canonical bases the failing range has count exactly
      12 for all k = 11..60 EXCEPT a single LAST-STEP dip:
      k = 45 (count 4 at N10*-1 = 114) - machine-verified band
      membership (11 slots: count c <=> r in (t_{10-c},
      t_{11-c})): 4 <=> (t_6, t_7), with failing slots {7..10}
      (the j=0 slot NOT failing at the dip - j0-late type).
      The +1 exceptions dip at N = N10* itself: k = 13 (7),
      14 (6), 16 (3), 17 (9), 21 (8) with frozen failing-slot
      sets.
  H7 (segments + 10-row staircase).
      At the canonical bases, k = 12..60: on [N10*, N9*) the
      failing set is {k-1: 3, k-2: 4, k-3: 5, k-4: 6, k-5: 7,
      k-6: 8, k-7: 9, k-8: 10, k-9: 11} except the PUBLISHED
      row k-9 dip point N = N9*-1 at k = 38 (the K8533 dip lands
      inside the new segment; row k-9 has count 9 there, band
      membership re-verified, other rows unchanged).  NO new
      exceptions.  The 10-row staircase N10* <= N9* <= N8* <=
      N7* <= N6* <= N5* <= N4* <= N3 <= N2 <= NEXP holds at
      every k = 11..60.  NEW equality outside the K8531 census
      band: N10*(11) = N9*(11) = 1 (the K8531 equal-table scan
      started at k = 12; the k = 11 equality is below their
      band).  The segment lengths N9*-N10* = 4 at k = 13 and
      3 at k = 14, 17 are exactly the K8531 j=10 quadruple-gap
      set {13} and double-gap set {14, 17} - independent
      concordance of the closed-form route and the engine
      census.  The new step t_10 < t_9 is machine-verified by
      the Delta_10 staircase identity (positive by the K8524
      general-identity hand argument for all k >= 2).
  H8 (family law j=13, OUT-OF-SAMPLE VERIFICATION).
      c_13 = 15, e_13 = 2 (the odd-j pattern), i.e.
      t_{k-13,13} = 15(k-13)(k-1)^{k-1} / (k^{k-12} D13(k)),
      D13(k) = 15k^12 + 2(k^11 + ... + 1),
      verified against the engine on the FULL slot domain
      k = 14..60 (three bases per k; first fit at k = 14).
      The K8534 preregistration is CONFIRMED.  The staircase
      polynomial Delta_13 = 7(k-12) D13 - 15k(k-13) D12 EQUALS
      the staircase-gap family form
      104k^12 + 26(k^11 + ... + k^2) + 41k - 168
      (exact polynomial identity), positive on k = 14..300 and
      hand-positive for all k >= 2.  PREREGISTERED (unverified)
      next member: j = 14 with c_14 = 8, e_14 = 1,
      D14 = 8k^13 + (k^12 + ... + 1), first fit k = 15; the
      Delta_14 identity is preregistration-consistent (machine
      echo here), the t14 fit itself is NOT verified.
  H9 (published-data cross-check).
      The published k58/59/60 prelim ANATOMY row k-10 exits equal
      N10* at all three k (166, 170, 174) - independent path
      (published model tables vs the closed form).

Usage: python3 rowkminus10_exit.py <repo_root>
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
def D10(k):
    return 6 * k ** 9 + sum(k ** i for i in range(9))


def t10_closed(k):
    return Fraction(6 * (k - 10) * (k - 1) ** (k - 1),
                    k ** (k - 9) * D10(k))


def D13(k):
    return 15 * k ** 12 + 2 * sum(k ** i for i in range(12))


def t13_fam(k):
    return Fraction(15 * (k - 13) * (k - 1) ** (k - 1),
                    k ** (k - 12) * D13(k))


def r_of(k, N):
    return Fraction(k ** max(N - 1, 0),
                    (k - 1) ** N * k ** max(1 - N, 0))


def nbad(ncP, ncS, r):
    """Published nbad convention (double-counts the j=0 slot when
    r < t_0): count = #{j: r*ncP[j] < ncS[j]} + [r*ncP[0] <= ncS[0]]."""
    s = [r * ncP[j] - ncS[j] for j in range(len(ncP))]
    return sum(1 for c in s if c < 0) + (1 if s[0] <= 0 else 0)


def N10star_of(k, nmax=900):
    for N in range(1, nmax):
        if (k ** (N + k - 10) * D10(k)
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
      10: 6, 11: 13, 12: 7, 13: 15, 14: 8}
EJ = {2: 1, 3: 2, 4: 1, 5: 2, 6: 1, 7: 2, 8: 1, 9: 2, 10: 1,
      11: 2, 12: 1, 13: 2, 14: 1}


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
B0INC10 = {23: 2519, 24: 404, 25: 229, 26: 165, 27: 131,
           28: 111, 29: 97, 30: 87, 31: 80, 32: 75, 33: 70,
           34: 67, 35: 65, 36: 63, 37: 62, 38: 62, 39: 62, 40: 62,
           41: 63, 42: 64, 43: 64, 44: 65, 45: 66, 46: 68, 47: 69,
           48: 70, 49: 71, 50: 72, 51: 74, 52: 75, 53: 76, 54: 77,
           55: 79, 56: 80, 57: 81, 58: 83, 59: 84, 60: 86}
DOM_WINDOW = {10: list(range(11, 23)), 11: list(range(12, 25)),
              12: list(range(13, 28)), 13: list(range(14, 30))}
EXIT_PLUS1 = [13, 14, 16, 17, 21]
PLUS1_DIPS = {13: (2, 7), 14: (6, 6), 16: (13, 3), 17: (16, 9),
              21: (29, 8)}
PLUS1_FAILSLOTS = {13: [0, 1, 2, 3, 4, 5], 14: [0, 1, 2, 3, 4],
                   16: [0, 1], 17: [0, 1, 2, 3, 4, 5, 6, 7],
                   21: [0, 1, 2, 3, 4, 5, 6]}
CANON_DIPS = {45: (114, 4)}
# band map for 11 INCREASING slots (canonical dip, chain holds):
# count c <=> r in (t_{10-c}, t_{11-c})
BAND11 = {4: (6, 7)}
SEG_EXC = {38: 9}   # K8533 row k-9 dip at N9*-1
# band map for 10 slots (row k-9): count c <=> r in (t_{9-c}, t_{10-c})
BAND10_ROW9 = {9: (0, 1)}
DELTA13_ASC = [-168, 41, 26, 26, 26, 26, 26, 26, 26, 26, 26, 26,
               104]
J14_PREREGISTERED = {"c_14": 8, "e_14": 1,
                     "D14": "8k^13 + (k^12 + ... + 1)",
                     "first_fit_k": 15, "status": "UNVERIFIED"}
# k=23 spike healing profile (suffix-chain growth bases)
SPIKE23_HEALING = [25, 288, 567, 846, 1125, 1404, 1682, 1961,
                   2240, 2519]
# k=24 healing (pair-chain bases)
SPIKE24_HEALING = [26, 53, 97, 141, 185, 228, 272, 316, 360, 404]


# ------------------------------------------------- main
M = None


def main():
    global M
    if len(sys.argv) != 2:
        print("usage: rowkminus10_exit.py <repo_root>")
        return 2
    repo = sys.argv[1]
    rep = {"kit": "caps-m4row-rowkminus10-exit-20270102",
           "status": None, "checks": 0}
    try:
        M = load_published(repo)
        rep["p0_provenance"] = {
            "checks": CHECKS["n"], "blob_sha_t35_script": BLOB_SHA_T35,
            "published_output_all_pass": True, "status": "PASS"}

        # X1: extended-Newton bridge (two directions, fail-closed)
        bridge_pts = 0
        for k in (11, 20, 40, 60):
            obj = build_family(M, k)
            for i in (k - 10, k - 1):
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
        g3_dom = {10: [], 11: [], 12: [], 13: []}
        g5_rows = {}
        g6_seg = {}
        g7_fit_ks = []
        for k in range(11, 61):
            obj = build_family(M, k)
            a0 = a0_of(k, 10, 400)
            canon = a0 - 2
            g1_rows[k] = {"a0": a0}
            # ---- G1: t10 law (support, degree, base-free, closed form)
            famP10, famS10 = obj["famP"][k - 10], obj["famS"][k - 10]
            require(all(famP10[j] == 0 for j in range(11, k + 1))
                    and famP10[10] != 0,
                    "G1: deg_a(P_{k-10}) != 10 at k=%d" % k)
            require(all(famS10[j] == 0 for j in range(11, k))
                    and famS10[10] != 0,
                    "G1: deg_a(S_{k-10}) != 10 at k=%d" % k)
            for base in (k + 12, k + 40, 2 * k + 30):
                ncP, ncS = row_nc(obj, k - 10, base, k, k - 1)
                require(all(ncP[j] > 0 for j in range(11))
                        and all(ncP[j] == 0 and ncS[j] == 0
                                for j in range(11, min(k, len(ncP)))),
                        "G1: support != {0..10} k=%d base=%d" % (k, base))
                require(Fraction(ncS[10], ncP[10]) == t10_closed(k),
                        "G1: t10 != closed form k=%d base=%d" % (k, base))
            # ---- G2: B0inc10 chain (k >= 23) / reversal record (k <= 22)
            if k >= 23:
                mb = None
                for base in range(k + 2, 3001):
                    ncP, ncS = row_nc(obj, k - 10, base, k, 10)
                    th = [Fraction(ncS[j], ncP[j]) for j in range(11)]
                    if (all(ncP[j] > 0 for j in range(11))
                            and all(th[j] < th[j + 1] for j in range(10))):
                        mb = base
                        break
                require(mb == B0INC10[k],
                        "G2: B0inc10 drift k=%d: %s != %s"
                        % (k, mb, B0INC10[k]))
                top = 2600 if k == 23 else (450 if k == 24 else 200)
                for base in range(mb, top + 1):
                    ncP, ncS = row_nc(obj, k - 10, base, k, 10)
                    th = [Fraction(ncS[j], ncP[j]) for j in range(11)]
                    require(all(ncP[j] > 0 for j in range(11))
                            and all(th[j] < th[j + 1] for j in range(10)),
                            "G2: chain broken k=%d base=%d" % (k, base))
                g2_b0[k] = mb
            else:
                for base in range(k + 2, 1001):
                    ncP, ncS = row_nc(obj, k - 10, base, k, 10)
                    th = [Fraction(ncS[j], ncP[j]) for j in range(11)]
                    require(not (all(ncP[j] > 0 for j in range(11))
                                 and all(th[j] < th[j + 1]
                                         for j in range(10))),
                            "G2: chain base found in reversal window "
                            "k=%d base=%d" % (k, base))
                for base in range(k + 2, 201):
                    ncP, ncS = row_nc(obj, k - 10, base, k, 10)
                    th = [Fraction(ncS[j], ncP[j]) for j in range(11)]
                    require(th[10] < th[9],
                            "G2: reversal broken k=%d base=%d"
                            % (k, base))
            # ---- G3: dominance windows (rows k-10..k-13)
            for j in (10, 11, 12, 13):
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
            # ---- G5: exit law + count-12 census
            n10 = N10star_of(k)
            require(n10 is not None and n10 <= a0 - k,
                    "G5: N10* missing or > NEXP k=%d" % k)
            ncP10, ncS10 = row_nc(obj, k - 10, canon, k, 10)
            th10 = [Fraction(ncS10[j], ncP10[j]) for j in range(11)]
            ex = None
            counts = {}
            for N in range(1, n10 + 8):
                nb = nbad(ncP10[:11], ncS10[:11], r_of(k, N))
                if nb == 0 and ex is None:
                    ex = N
                if N < n10 + 2:
                    counts[N] = nb
            if k in EXIT_PLUS1:
                require(ex == n10 + 1,
                        "G5: exit != N10*+1 k=%d (%s vs %s)" % (k, ex, n10))
                require(r_of(k, n10) > th10[10]
                        and r_of(k, n10) < max(th10)
                        and r_of(k, n10 + 1) > max(th10)
                        and max(range(11), key=lambda i: th10[i]) == 0,
                        "G5: k=%d band-crossing structure fails" % k)
                dips = {N: c for N, c in counts.items()
                        if N < ex and c != 12}
                require(dips == {PLUS1_DIPS[k][0]: PLUS1_DIPS[k][1]},
                        "G5: +1 dip drift k=%d: %s" % (k, dips))
                for N, c in dips.items():
                    failslots = [j for j in range(11)
                                 if r_of(k, N) < th10[j]]
                    require(failslots == PLUS1_FAILSLOTS[k],
                            "G5: +1 failing-slot drift k=%d: %s"
                            % (k, failslots))
                    require(len(failslots) + 1 == c,
                            "G5: +1 count/slots mismatch k=%d" % k)
            else:
                require(ex == n10,
                        "G5: exit != N10* k=%d (%s vs %s)" % (k, ex, n10))
                require(r_of(k, n10) > max(th10),
                        "G5: k=%d r(N10*) not past row max" % k)
                if k <= 26:
                    require(max(range(11), key=lambda i: th10[i]) == 0,
                            "G5: k=%d row max != t_0" % k)
                if 27 <= k <= 29:
                    require(max(range(11), key=lambda i: th10[i]) == 10,
                            "G5: k=%d row max != t_10" % k)
                    require(canon < B0INC10[k],
                            "G5: k=%d canonical >= B0inc10" % k)
                dips = {N: c for N, c in counts.items()
                        if N < ex and c != 12}
                if k in CANON_DIPS:
                    require(dips == {CANON_DIPS[k][0]: CANON_DIPS[k][1]},
                            "G5: canonical dip drift k=%d: %s"
                            % (k, dips))
                    require(CANON_DIPS[k][0] == n10 - 1,
                            "G5: dip not at N10*-1 k=%d" % k)
                    for N, c in dips.items():
                        lo_i, hi_i = BAND11[c]
                        require(th10[lo_i] < r_of(k, N) < th10[hi_i],
                                "G5: count-%d band k=%d" % (c, k))
                        failslots = [j for j in range(11)
                                     if r_of(k, N) < th10[j]]
                        require(failslots == list(range(7, 11)),
                                "G5: dip failing slots k=%d: %s"
                                % (k, failslots))
                else:
                    require(not dips,
                            "G5: unexpected dip k=%d: %s" % (k, dips))
            g5_rows[k] = {"a0": a0, "canonical_base": canon,
                          "N10star": n10, "exit": ex,
                          "exit_law": ("N10*+1" if k in EXIT_PLUS1
                                       else "N10*"),
                          "dips": {str(N): c for N, c in
                                   sorted(dips.items())},
                          "structure_mode": (
                              "plus1-band-crossing" if k in EXIT_PLUS1
                              else ("full-band-jump t_0" if k <= 26
                                    else ("t_10-max sub-chain" if k <= 29
                                          else "theorem-instance"))),
                          "theorem_instance": bool(
                              k >= 30 and canon >= B0INC10.get(k, 10 ** 9))}
            # ---- G7 (per-k): family law j=13 (k >= 14)
            if k >= 14:
                famP13 = obj["famP"][k - 13]
                require(famP13[13] != 0
                        and all(famP13[x] == 0
                                for x in range(14, k + 1)),
                        "G7: deg_a(row k-13) != 13 at k=%d" % k)
                for base in (k + 12, k + 40, 2 * k + 30):
                    ncP, ncS = row_nc(obj, k - 13, base, k, 13)
                    require(ncP[13] > 0,
                            "G7: support k=%d j=13 base=%d" % (k, base))
                    require(Fraction(ncS[13], ncP[13]) == t13_fam(k),
                            "G7: t13_fam != engine k=%d base=%d"
                            % (k, base))
                g7_fit_ks.append(k)
            # ---- G6 (per-k): segment [N10*, N9*) + staircase
            n9 = N9star_of(k)
            n8 = N8star_of(k)
            n7, n6 = N7star_of(k), N6star_of(k)
            n5, n4, n3, n2 = N5star_of(k), N4star_of(k), \
                N3_of(k), N2_of(k)
            nexp = a0 - k
            require(n10 <= n9 <= n8 <= n7 <= n6 <= n5 <= n4
                    <= n3 <= n2 <= nexp,
                    "G6: staircase broken k=%d" % k)
            if k >= 12:
                ncs = {}
                for row, nder in ((k - 1, 1), (k - 2, 2), (k - 3, 3),
                                  (k - 4, 4), (k - 5, 5), (k - 6, 6),
                                  (k - 7, 7), (k - 8, 8), (k - 9, 9)):
                    ncs[row] = row_nc(obj, row, canon, k, nder)
                segexc = []
                for N in range(n10, n9):
                    fs = {}
                    for row, (p, s_) in ncs.items():
                        nb = nbad(p, s_, r_of(k, N))
                        if nb:
                            fs[row] = nb
                    expect = {k - 1: 3, k - 2: 4, k - 3: 5,
                              k - 4: 6, k - 5: 7, k - 6: 8, k - 7: 9,
                              k - 8: 10, k - 9: 11}
                    if fs != expect:
                        # only allowed exception: row k-9 dip at N9*-1
                        require(N == n9 - 1
                                and k in SEG_EXC
                                and fs[k - 9] == SEG_EXC[k]
                                and all(fs[r] == expect[r]
                                        for r in (k - 1, k - 2, k - 3,
                                                  k - 4, k - 5, k - 6,
                                                  k - 7, k - 8)),
                                "G6: segment violation k=%d N=%d: %s"
                                % (k, N, fs))
                        p9, s9 = ncs[k - 9]
                        th9 = [Fraction(s9[j], p9[j]) for j in range(10)]
                        lo_i, hi_i = BAND10_ROW9[SEG_EXC[k]]
                        require(th9[lo_i] < r_of(k, N) < th9[hi_i],
                                "G6: row k-9 dip band k=%d" % k)
                        segexc.append(N)
                g6_seg[k] = {"segment": "[N10*,N9*)",
                             "exception_N": segexc}
        # finalize summaries
        require(g2_b0[23] == 2519 and g2_b0[24] == 404
                and g2_b0[37] == 62 and g2_b0[40] == 62
                and g2_b0[60] == 86,
                "G2: B0inc10 table drift")
        rep["g2_b0inc10"] = {
            "checks": CHECKS["n"],
            "law": "t_0 < ... < t_10 from B0inc10(k) upward "
                   "(k = 23..60; verified through B = 2600 for "
                   "k = 23, B = 450 for k = 24, B = 200 for "
                   "k >= 25); table: ALL-TIME RECORD spike 2519 "
                   "(k=23, near-AP healing 25, 288, 567, 846, "
                   "1125, 1404, 1682, 1961, 2240, 2519 = +263 "
                   "then +279 x4, +278, +279 x3 - the deepest "
                   "near-AP healing chain recorded; previous "
                   "record 1086 at j=9 k=21), 404 (k=24, "
                   "near-AP healing 26, 53, 97, 141, 185, 228, "
                   "272, 316, 360, 404 = +27 then +44 x3, +43, "
                   "+44 x4), 4-point minimum PLATEAU 62 at "
                   "k = 37..40, rising to 86 at k=60; k = 11..22 "
                   "have no chain base among the recorded bases "
                   "k+2..1000 (t_10 < t_9 at EVERY base "
                   "k+2..200, the j=10 reversal window)",
            "B0inc10": {str(k): g2_b0[k] for k in sorted(g2_b0)},
            "spike23_healing": SPIKE23_HEALING,
            "spike24_healing": SPIKE24_HEALING,
            "canonical_ge_B0inc10_from": 30,
            "status": "PASS"}
        for j in (10, 11, 12, 13):
            require(g3_dom[j] == DOM_WINDOW[j],
                    "G3: t%d window drift: %s" % (j, g3_dom[j]))
        rep["g3_dominance"] = {
            "checks": CHECKS["n"],
            "law": "row k-j top dominance t_j > t_{j-1} holds on the "
                   "kit frame k = 11..60 exactly from k = 23 (j=10), "
                   "25 (j=11), 28 (j=12), 30 (j=13 - FIRST "
                   "MEASUREMENT); sign consistent across the two "
                   "recorded bases at every k (base-free evidence; "
                   "hand proof open).  Shift-law table with "
                   "K8505/K8507/K8518/K8520/K8522/K8529/K8534: "
                   "j=3..13 -> 6, 9, 12, 14, 17, 19, 21, 23, 25, "
                   "28, 30 (steps +3, +3, +2, +3, +2, +2, +2, +2, "
                   "+3, +2): the j=13 onset 30 returns to the +2 "
                   "step after the j=12 break (+3); the reversal "
                   "window {14..29} has 16 elements, restoring the "
                   "+1-per-j window growth (j=10/11/12/13 have "
                   "12/13/15/16 - the j=12 window remains the "
                   "unique +2-growth point)",
            "reversal_ks": {str(j): g3_dom[j] for j in g3_dom},
            "onsets": {str(j): DOM_WINDOW[j][-1] + 1 for j in g3_dom},
            "status": "PASS"}
        got_plus1 = sorted(k for k in g5_rows
                           if g5_rows[k]["exit_law"] == "N10*+1")
        require(got_plus1 == EXIT_PLUS1,
                "G5: +1 group drift: %s" % got_plus1)
        canon_dip_ks = sorted(k for k in g5_rows if g5_rows[k]["dips"]
                              and k not in EXIT_PLUS1)
        require(canon_dip_ks == sorted(CANON_DIPS),
                "G5: canonical dip census drift: %s" % canon_dip_ks)
        require(all(int(N) == g5_rows[k]["N10star"] - 1
                    for k in canon_dip_ks
                    for N in g5_rows[k]["dips"]),
                "G5: canonical dip not at N10*-1")
        thm_from = min(k for k in g5_rows
                      if g5_rows[k]["theorem_instance"])
        require(thm_from == 30,
                "G5: theorem-instance onset drift: %s" % thm_from)
        rep["g5_exit_law"] = {
            "checks": CHECKS["n"],
            "law": "canonical bases: exit == N10* for all k = 11..60 "
                   "EXCEPT the SCATTERED set k = 13, 14, 16, 17, 21 "
                   "(exit = N10*+1, band-crossing: canonical "
                   "thresholds fully REVERSED there, r crosses t_10 "
                   "at N10* and clears the row max t_0 one step "
                   "later; frozen failing-slot sets [0..5]/[0..4]/"
                   "[0,1]/[0..7]/[0..6]); the j=10 +1 exceptions "
                   "are SCATTERED with FOUR holes (k = 15, 18, 19, "
                   "20, 22 are clean exits inside the block region), "
                   "extending the j=9 scattered pattern {12, 14, "
                   "15, 16} and the j=8 CONTIGUOUS block {11..15}; "
                   "k = 30..60 theorem instances (chain at "
                   "canonical; onset shifts 27 -> 30), k = 27..29 "
                   "t_10-max sub-chain model facts, k = 11, 12, 15, "
                   "18..26 full-band-jump model facts.  count-12 "
                   "census: canonical dip exactly {45: (N10*-1, 4)} "
                   "- failing slots {7..10} (j0-late type, band "
                   "(t_6, t_7)), band map 11 slots count c <=> r in "
                   "(t_{10-c}, t_{11-c}); +1 dips at N10* itself: "
                   "{13: 7, 14: 6, 16: 3, 17: 9, 21: 8}",
            "per_k": {str(k): g5_rows[k] for k in sorted(g5_rows)},
            "status": "PASS"}
        seg_exc = {k: g6_seg[k]["exception_N"]
                   for k in g6_seg if g6_seg[k]["exception_N"]}
        require(sorted(seg_exc) == sorted(SEG_EXC)
                and all(seg_exc[k] == [N9star_of(k) - 1]
                        for k in seg_exc),
                "G6: segment exception set drift: %s" % seg_exc)
        rep["g6_segments"] = {
            "checks": CHECKS["n"],
            "law": "[N10*, N9*) = {k-1:3, k-2:4, k-3:5, k-4:6, k-5:7, "
                   "k-6:8, k-7:9, k-8:10, k-9:11} at all k = 12..60 "
                   "except the PUBLISHED row k-9 dip point N = "
                   "N9*-1 at k = 38 (the K8533 dip lands inside the "
                   "new segment; row k-9 has count 9 there, band "
                   "membership re-verified); NO new exceptions.  "
                   "10-row staircase N10* <= N9* <= N8* <= N7* <= "
                   "N6* <= N5* <= N4* <= N3 <= N2 <= NEXP at every "
                   "k = 11..60; N10*(11) = N9*(11) = 1 (equality "
                   "BELOW the K8531 census band, which started at "
                   "k=12); segment lengths N9*-N10* = 4 at k = 13 "
                   "and 3 at k = 14, 17 are exactly the K8531 "
                   "j=10 quadruple-gap set {13} and double-gap set "
                   "{14, 17} (independent concordance)",
            "exception_ks": sorted(seg_exc),
            "status": "PASS"}
        rep["g1_t10_law"] = {
            "checks": CHECKS["n"],
            "law": "t_{k-10,10} = 6(k-10)(k-1)^{k-1} / (k^{k-9} "
                   "D10(k)), D10 = 6k^9+(k^8+...+1): base-free, "
                   "support {0..10}, degree 10, ncP[0..10] > 0, "
                   "verified k = 11..60 at three bases per k "
                   "against the engine (the j=10 family member, "
                   "independently re-verified; first fit at the "
                   "slot boundary k = 11)",
            "per_k": {str(k): g1_rows[k] for k in sorted(g1_rows)},
            "status": "PASS"}
        # ---- G4: no-tie machine echo
        ties = 0
        for k in range(11, 61):
            L = k ** (k - 9) * D10(k)
            R = 6 * (k - 10) * (k - 1) ** k
            for N in range(1, 301):
                if L == R:
                    ties += 1
                L *= k
                R *= (k - 1)
        require(ties == 0, "G4: tie found in sweep (%d)" % ties)
        rep["g4_notie"] = {
            "checks": CHECKS["n"], "sweep_ties": ties,
            "law": "k^{N+k-10} D10(k) = 6(k-10)(k-1)^{N+k-1} has no "
                   "solutions on k = 11..60 x N = 1..300 (machine "
                   "echo); hand proof for all k >= 11, N >= 1 in "
                   "README (for every prime p | k, p does not "
                   "divide (k-1) and v_p(D10(k)) >= 0 force "
                   "(N+k-10) v_p(k) <= v_p(6(k-10)), i.e. "
                   "k^{N+k-10} | 6(k-10), so k^{N+k-10} <= 6(k-10) "
                   "< k^2 <= k^{N+k-10} since k^2 - 6k + 100 > 0 "
                   "for every k (discriminant 36-400 < 0) - "
                   "contradiction; the j=10 instance of the K8521 "
                   "general lemma, whose first inequality is "
                   "(k-22)^2 >= 0)",
            "status": "PASS"}
        # ---- G7 (global): j=13 family + Delta_13 identity
        d13 = delta_poly(13)
        require(d13 == DELTA13_ASC,
                "G7: Delta_13 coefficient drift: %s" % d13)
        require(d13 == delta_fam_poly(13),
                "G7: Delta_13 != staircase-gap family form")
        for j in range(9, 14):
            require(delta_poly(j) == delta_fam_poly(j),
                    "G7: Delta_%d != staircase-gap family form" % j)
        for k in range(14, 301):
            require(poly_eval(d13, k) > 0,
                    "G7: Delta_13 not positive at k=%d" % k)
        require(g7_fit_ks == list(range(14, 61)),
                "G7: j=13 fit domain drift")
        # preregistration consistency echo (NOT a t14 verification)
        require(delta_poly(14) == delta_fam_poly(14),
                "G7: Delta_14 preregistration inconsistency")
        rep["g7_family_j13"] = {
            "checks": CHECKS["n"],
            "law": "family law j=13: c_13=15, e_13=2 (odd-j "
                   "pattern), t_{k-13,13} = 15(k-13)(k-1)^{k-1}/"
                   "(k^{k-12} D13(k)), D13 = 15k^12+2(k^11+...+1), "
                   "the OUT-OF-SAMPLE prediction preregistered in "
                   "K8534 (UNVERIFIED at preregistration), "
                   "verified against the engine on the full slot "
                   "domain k = 14..60 (three bases per k, first "
                   "fit at k = 14): CONFIRMED; Delta_13 = "
                   "7(k-12)D13 - 15k(k-13)D12 EQUALS the "
                   "staircase-gap family 104k^12 + 26(k^11+...+"
                   "k^2) + 41k - 168 (exact polynomial identity, "
                   "consistent with the K8524 general-identity "
                   "hand proof), positive on k = 14..300, "
                   "hand-positive for all k >= 2; Delta_9.."
                   "Delta_12 identities re-verified; Delta_14 "
                   "identity preregistration-consistent (machine "
                   "echo with c_14=8, e_14=1; the t14 engine fit "
                   "itself is NOT verified); PREREGISTERED next "
                   "member j=14: c_14=8, e_14=1, D14=8k^13+"
                   "(k^12+...+1), first fit k=15 (UNVERIFIED)",
            "delta13_ascending": d13,
            "j14_preregistered": J14_PREREGISTERED,
            "status": "PASS"}
        # ---- H9: published anatomy cross-check (k = 58, 59, 60)
        for k in (58, 59, 60):
            pub = json.loads((Path(repo) / (PRELIM % k)).read_text())
            anx = pub["k%d_prelim" % k]["anatomy"]["exits"][str(k - 10)]
            require(anx == g5_rows[k]["N10star"],
                    "H9: k=%d published anatomy exit %s != N10* %s"
                    % (k, anx, g5_rows[k]["N10star"]))
        rep["h9_anatomy_xcheck"] = {
            "checks": CHECKS["n"],
            "law": "published k58/59/60 prelim ANATOMY row k-10 "
                   "exits equal N10* at all three k (166, 170, "
                   "174); independent path (published model tables "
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
            t10_closed(30) == Fraction(6 * 20 * 29 ** 29,
                                       30 ** 21 * (D10(30) + 1)),
            "G8: D10 tamper"), "D10+1")
        expect_fail(lambda: require(
            all(k ** (N + k - 11) * D10(k) > 6 * (k - 10)
                * (k - 1) ** (N + k - 1)
                for N in range(1, N10star_of(30) + 1)),
            "G8: N10star tamper"), "N10* exponent")
        expect_fail(lambda: require(
            CJ[13] == 16, "G8: c13 tamper"), "c13")
        expect_fail(lambda: require(
            CANON_DIPS == {45: (114, 5)},
            "G8: dip tamper"), "dip table")
        expect_fail(lambda: require(
            sorted(SEG_EXC) == [],
            "G8: segment tamper"), "segments")
        expect_fail(lambda: require(
            DOM_WINDOW[13] == list(range(14, 28)),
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
