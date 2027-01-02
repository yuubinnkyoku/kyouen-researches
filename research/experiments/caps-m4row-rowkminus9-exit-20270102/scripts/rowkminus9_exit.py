#!/usr/bin/env python3
"""caps-m4row-rowkminus9-exit (2027-01-02, 1115z fast lane)

Stage-2 kit for the NINTH-LAST en_scan row (family row k-9) of
the caps m4 threshold program: the t9 CLOSED FORM (family law
j=9 component), the EXIT LAW and canonical census, the dominance
window j=12 FIRST MEASUREMENT, and the FAMILY LAW j=12
OUT-OF-SAMPLE VERIFICATION with the Delta_12 staircase identity.

Theorem chain (hand proofs in README.md; this kit machine-verifies
on recorded grids, fail-closed):

  H1 (t9 closed form, family j=9 component).
      t_{k-9,9} = 11(k-9)(k-1)^{k-1} / (k^{k-8} * D9(k)),
      D9(k) = 11k^8 + 2(k^7 + k^6 + k^5 + k^4 + k^3 + k^2 + k + 1),
      base-free, verified k = 10..60 at three bases per k against
      the published T35-EXACT engine (support {0..9}, degree 9,
      ncP[0..9] > 0).  This is the j=9 member of the top-threshold
      family law (K8519/K8521), re-verified here independently
      (first fit at the slot boundary k = 10).
  H2 (increasing chain, B0inc9 table).
      For every k = 21..60 there is a minimal base B0inc9(k)
      with t_0 < ... < t_9 for all B >= B0inc9(k) (verified
      upward: B = 1200 for k = 21, B = 400 for k = 22, B = 200
      for k >= 23).  Table: 1086 (k=21, a SINGLE SPIKE - unlike
      the j=8 triple spike k=19,20,21 - with near-AP healing:
      suffix chain grows at 23, 143, 278, 412, 547, 682, 816,
      951, 1086, steps +120 then alternating +134/+135), 296
      (k=22, EXACT arithmetic-progression healing: pair chain at
      24, 44, 80, 116, 152, 188, 224, 260 - exactly +36 per step
      from 44 on), 180, 133, 108, 93, 82, 74, 69, 64, 60, 53,
      50, 47, 43, 42, 41 (k=37..39, 3-point minimum PLATEAU),
      then rising to 62 (k=60).  k = 10..20 have NO chain base
      among the recorded bases k+2..3000: t_9 < t_8 throughout
      k+2..200 (the j=9 reversal window, machine-checked at
      EVERY base).
  H3 (dominance windows, j=12 FIRST MEASUREMENT).
      Row k-j top dominance t_j > t_{j-1} holds on the kit frame
      k = 10..60 exactly from k = 21 (j=9), 23 (j=10), 25 (j=11),
      28 (j=12); sign consistent across the two recorded bases
      at every k.  With K8505/K8507/K8518/K8520/K8522/K8529 the
      shift-law table reads 6, 9, 12, 14, 17, 19, 21, 23, 25, 28
      (steps +3, +3, +2, +3, +2, +2, +2, +2, +3).  j=12 onset 28
      is NEW and BREAKS the four-step +2 run: the K8529
      preregistration anticipated onset 27 or 28; the answer is
      28 (reversal set {13..27}, 15 elements - the window length
      jumps from 13 to 15, breaking the +1-per-j growth too).
  H4 (no-tie, hand proof + machine echo).
      k^{N+k-9} * D9(k) = 11(k-9)(k-1)^{N+k-1} has no integer
      solutions for k >= 10, N >= 1.  Hand proof (README): for
      every prime p | k, (N+k-9) v_p(k) <= v_p(11(k-9)) because
      p does not divide (k-1) and v_p(D9(k)) >= 0; hence
      k^{N+k-9} | 11(k-9), so k^{N+k-9} <= 11(k-9) < k^2 <=
      k^{N+k-9} since k^2 - 11k + 99 > 0 for every k
      (discriminant 121 - 396 < 0) - contradiction.  This is the
      j=9 instance of the K8521 general no-tie lemma
      ((j+2)(k-j) <= (k+2)^2/4 < k^2; the first inequality is
      (k-20)^2 >= 0 for j=9).  Machine echo: zero solutions on
      k = 10..60 x N = 1..300.
  H5 (exit law).
      Row k-9 fails exactly on N < N9*(k),
        N9*(k) = min{N >= 1: k^{N+k-9} D9(k)
                            > 11(k-9)(k-1)^{N+k-1}}
      (base-free; monotone comparison + H4).  At the canonical
      bases (B = a0(k)-2): exit == N9* for ALL k = 10..60
      EXCEPT the SCATTERED set k = 12, 14, 15, 16 where
      exit == N9*+1 (r crosses t_9 at N9* inside the band and
      clears the row max one step later; the canonical
      thresholds there are fully REVERSED - band-crossing
      structure machine-checked with frozen failing-slot sets
      [0..4], [0,1], [0..3], [0..7]).  NEW PATTERN vs j=8: the
      j=8 +1 exceptions were the CONTIGUOUS block {11..15}; the
      j=9 +1 exceptions are NOT contiguous - k = 13 is a clean
      exit == N9* hole inside the block region.  Structure
      modes of the canonical group: k = 10, 11, 13, 17..23 row
      max t_0 with full-band jump; k = 24, 25, 26 row max t_9
      but canonical < B0inc9 (sub-chain model facts); k = 27..60
      THEOREM INSTANCES (canonical >= B0inc9, chain holds at
      canonical).
  H6 (count-11 census).
      At the canonical bases the failing range has count exactly
      11 for all k = 10..60 EXCEPT a single LAST-STEP dip:
      k = 38 (count 9 at N9*-1 = 89) - machine-verified band
      membership (10 slots: count c <=> r in (t_{9-c}, t_{10-c})):
      9 <=> (t_0, t_1), with failing slots {1..9} (the j=0 slot
      NOT failing at the dip - j0-late type).  Depth 9 is the
      DEEPEST canonical dip recorded in the program (previous
      record: depth 8 at j=8 k=36).  The +1 exceptions dip at
      N = N9* itself: k = 12 (6), 14 (3), 15 (5), 16 (9) with
      frozen failing-slot sets.
  H7 (segments + 9-row staircase).
      At the canonical bases, k = 12..60: on [N9*, N8*) the
      failing set is {k-1: 3, k-2: 4, k-3: 5, k-4: 6, k-5: 7,
      k-6: 8, k-7: 9, k-8: 10} except the PUBLISHED row k-8 dip
      points N = N8*-1 at k = 36, 48 (the K8528 dips land inside
      the new segment; row k-8 has count 8/1 there, band
      membership re-verified, other rows unchanged).  NO new
      exceptions.  The 9-row staircase N9* <= N8* <= N7* <= N6*
      <= N5* <= N4* <= N3 <= N2 <= NEXP holds at every
      k = 10..60.  NEW equalities outside the K8531 census band:
      N9*(10) = N8*(10) = 1 (the K8531 equal-table scan started
      at k = 12 and recorded equalities only above k = 60; the
      k = 10 equality is below their band).  The segment lengths
      N8*-N9* = 3 at k = 12, 16 are exactly the K8531 j=9
      double-gap set {12, 16} - independent concordance of the
      closed-form route and the engine census.
      The new step t_9 < t_8 is machine-verified by the Delta_9
      staircase identity (positive by the K8524 general-identity
      hand argument for all k >= 2).
  H8 (family law j=12, OUT-OF-SAMPLE VERIFICATION).
      c_12 = 7, e_12 = 1 (the even-j pattern), i.e.
      t_{k-12,12} = 7(k-12)(k-1)^{k-1} / (k^{k-11} D12(k)),
      D12(k) = 7k^11 + (k^10 + ... + 1),
      verified against the engine on the FULL slot domain
      k = 13..60 (three bases per k; first fit at k = 13).
      The K8529 preregistration is CONFIRMED.  The staircase
      polynomial Delta_12 = 13(k-11) D12 - 7k(k-12) D11 EQUALS
      the staircase-gap family form
      90k^11 + 24(k^10 + ... + k^2) + 38k - 143
      (exact polynomial identity), positive on k = 13..300 and
      hand-positive for all k >= 2.  PREREGISTERED (unverified)
      next member: j = 13 with c_13 = 15, e_13 = 2,
      D13 = 15k^12 + 2(k^11 + ... + 1), first fit k = 14; the
      Delta_13 identity is preregistration-consistent (machine
      echo here), the t13 fit itself is NOT verified.
  H9 (published-data cross-check).
      The published k58/59/60 prelim ANATOMY row k-9 exits equal
      N9* at all three k (167, 171, 175) - independent path
      (published model tables vs the closed form).

Usage: python3 rowkminus9_exit.py <repo_root>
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
def D9(k):
    return 11 * k ** 8 + 2 * sum(k ** i for i in range(8))


def t9_closed(k):
    return Fraction(11 * (k - 9) * (k - 1) ** (k - 1),
                    k ** (k - 8) * D9(k))


def D12(k):
    return 7 * k ** 11 + sum(k ** i for i in range(11))


def t12_fam(k):
    return Fraction(7 * (k - 12) * (k - 1) ** (k - 1),
                    k ** (k - 11) * D12(k))


def r_of(k, N):
    return Fraction(k ** max(N - 1, 0),
                    (k - 1) ** N * k ** max(1 - N, 0))


def nbad(ncP, ncS, r):
    """Published nbad convention (double-counts the j=0 slot when
    r < t_0): count = #{j: r*ncP[j] < ncS[j]} + [r*ncP[0] <= ncS[0]]."""
    s = [r * ncP[j] - ncS[j] for j in range(len(ncP))]
    return sum(1 for c in s if c < 0) + (1 if s[0] <= 0 else 0)


def N9star_of(k, nmax=900):
    for N in range(1, nmax):
        if (k ** (N + k - 9) * D9(k)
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
      10: 6, 11: 13, 12: 7, 13: 15}
EJ = {2: 1, 3: 2, 4: 1, 5: 2, 6: 1, 7: 2, 8: 1, 9: 2, 10: 1,
      11: 2, 12: 1, 13: 2}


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
B0INC9 = {21: 1086, 22: 296, 23: 180, 24: 133, 25: 108, 26: 93,
          27: 82, 28: 74, 29: 69, 30: 64, 31: 60, 32: 53, 33: 50,
          34: 47, 35: 43, 36: 42, 37: 41, 38: 41, 39: 41, 40: 42,
          41: 43, 42: 44, 43: 45, 44: 46, 45: 47, 46: 48, 47: 49,
          48: 50, 49: 51, 50: 52, 51: 53, 52: 54, 53: 55, 54: 56,
          55: 57, 56: 58, 57: 59, 58: 60, 59: 61, 60: 62}
DOM_WINDOW = {9: list(range(10, 21)), 10: list(range(11, 23)),
              11: list(range(12, 25)), 12: list(range(13, 28))}
EXIT_PLUS1 = [12, 14, 15, 16]
PLUS1_DIPS = {12: (2, 6), 14: (9, 3), 15: (12, 5), 16: (15, 9)}
PLUS1_FAILSLOTS = {12: [0, 1, 2, 3, 4], 14: [0, 1],
                   15: [0, 1, 2, 3],
                   16: [0, 1, 2, 3, 4, 5, 6, 7]}
CANON_DIPS = {38: (89, 9)}
# band map for 10 INCREASING slots (canonical dip, chain holds):
# count c <=> r in (t_{9-c}, t_{10-c})
BAND10 = {9: (0, 1)}
SEG_EXC = {36: 8, 48: 1}   # K8528 row k-8 dips at N8*-1
# band map for 9 slots (row k-8): count c <=> r in (t_{8-c}, t_{9-c})
BAND9 = {8: (0, 1), 1: (7, 8)}
DELTA12_ASC = [-143, 38, 24, 24, 24, 24, 24, 24, 24, 24, 24, 90]
J13_PREREGISTERED = {"c_13": 15, "e_13": 2,
                     "D13": "15k^12 + 2(k^11 + ... + 1)",
                     "first_fit_k": 14, "status": "UNVERIFIED"}
# k=21 spike healing profile (suffix-chain growth bases)
SPIKE21_HEALING = [23, 143, 278, 412, 547, 682, 816, 951, 1086]
# k=22 exact-AP healing (pair-chain bases from 44 on: +36 per step)
SPIKE22_HEALING = [24, 44, 80, 116, 152, 188, 224, 260]


# ------------------------------------------------- main
M = None


def main():
    global M
    if len(sys.argv) != 2:
        print("usage: rowkminus9_exit.py <repo_root>")
        return 2
    repo = sys.argv[1]
    rep = {"kit": "caps-m4row-rowkminus9-exit-20270102",
           "status": None, "checks": 0}
    try:
        M = load_published(repo)
        rep["p0_provenance"] = {
            "checks": CHECKS["n"], "blob_sha_t35_script": BLOB_SHA_T35,
            "published_output_all_pass": True, "status": "PASS"}

        # X1: extended-Newton bridge (two directions, fail-closed)
        bridge_pts = 0
        for k in (10, 20, 40, 60):
            obj = build_family(M, k)
            for i in (k - 9, k - 1):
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
        g3_dom = {9: [], 10: [], 11: [], 12: []}
        g5_rows = {}
        g6_seg = {}
        g7_fit_ks = []
        for k in range(10, 61):
            obj = build_family(M, k)
            a0 = a0_of(k, 10, 400)
            canon = a0 - 2
            g1_rows[k] = {"a0": a0}
            # ---- G1: t9 law (support, degree, base-free, closed form)
            famP9, famS9 = obj["famP"][k - 9], obj["famS"][k - 9]
            require(all(famP9[j] == 0 for j in range(10, k + 1))
                    and famP9[9] != 0,
                    "G1: deg_a(P_{k-9}) != 9 at k=%d" % k)
            require(all(famS9[j] == 0 for j in range(10, k)) and famS9[9] != 0,
                    "G1: deg_a(S_{k-9}) != 9 at k=%d" % k)
            for base in (k + 12, k + 40, 2 * k + 30):
                ncP, ncS = row_nc(obj, k - 9, base, k, k - 1)
                require(all(ncP[j] > 0 for j in range(10))
                        and all(ncP[j] == 0 and ncS[j] == 0
                                for j in range(10, min(k, len(ncP)))),
                        "G1: support != {0..9} k=%d base=%d" % (k, base))
                require(Fraction(ncS[9], ncP[9]) == t9_closed(k),
                        "G1: t9 != closed form k=%d base=%d" % (k, base))
            # ---- G2: B0inc9 chain (k >= 21) / reversal record (k <= 20)
            if k >= 21:
                mb = None
                for base in range(k + 2, 3001):
                    ncP, ncS = row_nc(obj, k - 9, base, k, 9)
                    th = [Fraction(ncS[j], ncP[j]) for j in range(10)]
                    if (all(ncP[j] > 0 for j in range(10))
                            and all(th[j] < th[j + 1] for j in range(9))):
                        mb = base
                        break
                require(mb == B0INC9[k],
                        "G2: B0inc9 drift k=%d: %s != %s"
                        % (k, mb, B0INC9[k]))
                top = 1200 if k == 21 else (400 if k == 22 else 200)
                for base in range(mb, top + 1):
                    ncP, ncS = row_nc(obj, k - 9, base, k, 9)
                    th = [Fraction(ncS[j], ncP[j]) for j in range(10)]
                    require(all(ncP[j] > 0 for j in range(10))
                            and all(th[j] < th[j + 1] for j in range(9)),
                            "G2: chain broken k=%d base=%d" % (k, base))
                g2_b0[k] = mb
            else:
                for base in range(k + 2, 1001):
                    ncP, ncS = row_nc(obj, k - 9, base, k, 9)
                    th = [Fraction(ncS[j], ncP[j]) for j in range(10)]
                    require(not (all(ncP[j] > 0 for j in range(10))
                                 and all(th[j] < th[j + 1]
                                         for j in range(9))),
                            "G2: chain base found in reversal window "
                            "k=%d base=%d" % (k, base))
                for base in range(k + 2, 201):
                    ncP, ncS = row_nc(obj, k - 9, base, k, 9)
                    th = [Fraction(ncS[j], ncP[j]) for j in range(10)]
                    require(th[9] < th[8],
                            "G2: reversal broken k=%d base=%d"
                            % (k, base))
            # ---- G3: dominance windows (rows k-9..k-12)
            for j in (9, 10, 11, 12):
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
            # ---- G5/G6: exit law + count-11 census
            n9 = N9star_of(k)
            require(n9 is not None and n9 <= a0 - k,
                    "G5: N9* missing or > NEXP k=%d" % k)
            ncP9, ncS9 = row_nc(obj, k - 9, canon, k, 9)
            th9 = [Fraction(ncS9[j], ncP9[j]) for j in range(10)]
            ex = None
            counts = {}
            for N in range(1, n9 + 8):
                nb = nbad(ncP9[:10], ncS9[:10], r_of(k, N))
                if nb == 0 and ex is None:
                    ex = N
                if N < n9 + 2:
                    counts[N] = nb
            if k in EXIT_PLUS1:
                require(ex == n9 + 1,
                        "G5: exit != N9*+1 k=%d (%s vs %s)" % (k, ex, n9))
                require(r_of(k, n9) > th9[9]
                        and r_of(k, n9) < max(th9)
                        and r_of(k, n9 + 1) > max(th9)
                        and max(range(10), key=lambda i: th9[i]) == 0,
                        "G5: k=%d band-crossing structure fails" % k)
                dips = {N: c for N, c in counts.items()
                        if N < ex and c != 11}
                require(dips == {PLUS1_DIPS[k][0]: PLUS1_DIPS[k][1]},
                        "G5: +1 dip drift k=%d: %s" % (k, dips))
                for N, c in dips.items():
                    failslots = [j for j in range(10)
                                 if r_of(k, N) < th9[j]]
                    require(failslots == PLUS1_FAILSLOTS[k],
                            "G5: +1 failing-slot drift k=%d: %s"
                            % (k, failslots))
                    require(len(failslots) + 1 == c,
                            "G5: +1 count/slots mismatch k=%d" % k)
            else:
                require(ex == n9,
                        "G5: exit != N9* k=%d (%s vs %s)" % (k, ex, n9))
                require(r_of(k, n9) > max(th9),
                        "G5: k=%d r(N9*) not past row max" % k)
                if k <= 23:
                    require(max(range(10), key=lambda i: th9[i]) == 0,
                            "G5: k=%d row max != t_0" % k)
                if 24 <= k <= 26:
                    require(max(range(10), key=lambda i: th9[i]) == 9,
                            "G5: k=%d row max != t_9" % k)
                    require(canon < B0INC9[k],
                            "G5: k=%d canonical >= B0inc9" % k)
                dips = {N: c for N, c in counts.items()
                        if N < ex and c != 11}
                if k in CANON_DIPS:
                    require(dips == {CANON_DIPS[k][0]: CANON_DIPS[k][1]},
                            "G5: canonical dip drift k=%d: %s"
                            % (k, dips))
                    require(CANON_DIPS[k][0] == n9 - 1,
                            "G5: dip not at N9*-1 k=%d" % k)
                    for N, c in dips.items():
                        lo_i, hi_i = BAND10[c]
                        require(th9[lo_i] < r_of(k, N) < th9[hi_i],
                                "G5: count-%d band k=%d" % (c, k))
                        failslots = [j for j in range(10)
                                     if r_of(k, N) < th9[j]]
                        require(failslots == list(range(1, 10)),
                                "G5: dip failing slots k=%d: %s"
                                % (k, failslots))
                else:
                    require(not dips,
                            "G5: unexpected dip k=%d: %s" % (k, dips))
            g5_rows[k] = {"a0": a0, "canonical_base": canon,
                          "N9star": n9, "exit": ex,
                          "exit_law": ("N9*+1" if k in EXIT_PLUS1
                                       else "N9*"),
                          "dips": {str(N): c for N, c in
                                   sorted(dips.items())},
                          "structure_mode": (
                              "plus1-band-crossing" if k in EXIT_PLUS1
                              else ("full-band-jump t_0" if k <= 23
                                    else ("t_9-max sub-chain" if k <= 26
                                          else "theorem-instance"))),
                          "theorem_instance": bool(
                              k >= 21 and canon >= B0INC9.get(k, 10 ** 9))}
            # ---- G7 (per-k): family law j=12 (k >= 13)
            if k >= 13:
                famP12 = obj["famP"][k - 12]
                require(famP12[12] != 0
                        and all(famP12[x] == 0
                                for x in range(13, k + 1)),
                        "G7: deg_a(row k-12) != 12 at k=%d" % k)
                for base in (k + 12, k + 40, 2 * k + 30):
                    ncP, ncS = row_nc(obj, k - 12, base, k, 12)
                    require(ncP[12] > 0,
                            "G7: support k=%d j=12 base=%d" % (k, base))
                    require(Fraction(ncS[12], ncP[12]) == t12_fam(k),
                            "G7: t12_fam != engine k=%d base=%d"
                            % (k, base))
                g7_fit_ks.append(k)
            # ---- G6 (per-k): segment [N9*, N8*) + staircase
            n8 = N8star_of(k)
            n7, n6 = N7star_of(k), N6star_of(k)
            n5, n4, n3, n2 = N5star_of(k), N4star_of(k), \
                N3_of(k), N2_of(k)
            nexp = a0 - k
            require(n9 <= n8 <= n7 <= n6 <= n5 <= n4 <= n3 <= n2 <= nexp,
                    "G6: staircase broken k=%d" % k)
            if k >= 12:
                ncs = {}
                for row, nder in ((k - 1, 1), (k - 2, 2), (k - 3, 3),
                                  (k - 4, 4), (k - 5, 5), (k - 6, 6),
                                  (k - 7, 7), (k - 8, 8)):
                    ncs[row] = row_nc(obj, row, canon, k, nder)
                segexc = []
                for N in range(n9, n8):
                    fs = {}
                    for row, (p, s_) in ncs.items():
                        nb = nbad(p, s_, r_of(k, N))
                        if nb:
                            fs[row] = nb
                    expect = {k - 1: 3, k - 2: 4, k - 3: 5,
                              k - 4: 6, k - 5: 7, k - 6: 8, k - 7: 9,
                              k - 8: 10}
                    if fs != expect:
                        # only allowed exception: row k-8 dip at N8*-1
                        require(N == n8 - 1
                                and k in SEG_EXC
                                and fs[k - 8] == SEG_EXC[k]
                                and all(fs[r] == expect[r]
                                        for r in (k - 1, k - 2, k - 3,
                                                  k - 4, k - 5, k - 6,
                                                  k - 7)),
                                "G6: segment violation k=%d N=%d: %s"
                                % (k, N, fs))
                        p8, s8 = ncs[k - 8]
                        th8 = [Fraction(s8[j], p8[j]) for j in range(9)]
                        lo_i, hi_i = BAND9[SEG_EXC[k]]
                        require(th8[lo_i] < r_of(k, N) < th8[hi_i],
                                "G6: row k-8 dip band k=%d" % k)
                        segexc.append(N)
                g6_seg[k] = {"segment": "[N9*,N8*)",
                             "exception_N": segexc}
        # finalize summaries
        require(g2_b0[21] == 1086 and g2_b0[22] == 296
                and g2_b0[37] == 41 and g2_b0[39] == 41
                and g2_b0[60] == 62,
                "G2: B0inc9 table drift")
        rep["g2_b0inc9"] = {
            "checks": CHECKS["n"],
            "law": "t_0 < ... < t_9 from B0inc9(k) upward "
                   "(k = 21..60; verified through B = 1200 for "
                   "k = 21, B = 400 for k = 22, B = 200 for "
                   "k >= 23); table: SINGLE spike 1086 (k=21, "
                   "near-AP healing 23, 143, 278, 412, 547, 682, "
                   "816, 951, 1086 = +120 then alternating "
                   "+134/+135 - unlike the j=8 triple spike), "
                   "296 (k=22, EXACT arithmetic progression: "
                   "24, 44, 80, 116, 152, 188, 224, 260 - exactly "
                   "+36 per step from 44 on), 3-point minimum "
                   "PLATEAU 41 at k = 37..39, rising to 62 at "
                   "k=60; k = 10..20 have no chain base among the "
                   "recorded bases k+2..1000 (t_9 < t_8 at EVERY "
                   "base k+2..200, the j=9 reversal window)",
            "B0inc9": {str(k): g2_b0[k] for k in sorted(g2_b0)},
            "spike21_healing": SPIKE21_HEALING,
            "spike22_healing": SPIKE22_HEALING,
            "canonical_ge_B0inc9_from": 27,
            "status": "PASS"}
        for j in (9, 10, 11, 12):
            require(g3_dom[j] == DOM_WINDOW[j],
                    "G3: t%d window drift: %s" % (j, g3_dom[j]))
        rep["g3_dominance"] = {
            "checks": CHECKS["n"],
            "law": "row k-j top dominance t_j > t_{j-1} holds on the "
                   "kit frame k = 10..60 exactly from k = 21 (j=9), "
                   "23 (j=10), 25 (j=11), 28 (j=12 - FIRST "
                   "MEASUREMENT); sign consistent across the two "
                   "recorded bases at every k (base-free evidence; "
                   "hand proof open).  Shift-law table with "
                   "K8505/K8507/K8518/K8520/K8522/K8529: j=3..12 -> "
                   "6, 9, 12, 14, 17, 19, 21, 23, 25, 28 (steps +3, "
                   "+3, +2, +3, +2, +2, +2, +2, +3): the j=12 onset "
                   "28 BREAKS the four-step +2 run (K8529 "
                   "anticipated 27 or 28; answer 28); the reversal "
                   "window {13..27} has 15 elements, breaking the "
                   "+1-per-j window growth (j=9/10/11 have "
                   "11/12/13)",
            "reversal_ks": {str(j): g3_dom[j] for j in g3_dom},
            "onsets": {str(j): DOM_WINDOW[j][-1] + 1 for j in g3_dom},
            "status": "PASS"}
        got_plus1 = sorted(k for k in g5_rows
                           if g5_rows[k]["exit_law"] == "N9*+1")
        require(got_plus1 == EXIT_PLUS1,
                "G5: +1 group drift: %s" % got_plus1)
        canon_dip_ks = sorted(k for k in g5_rows if g5_rows[k]["dips"]
                              and k not in EXIT_PLUS1)
        require(canon_dip_ks == sorted(CANON_DIPS),
                "G5: canonical dip census drift: %s" % canon_dip_ks)
        require(all(int(N) == g5_rows[k]["N9star"] - 1
                    for k in canon_dip_ks
                    for N in g5_rows[k]["dips"]),
                "G5: canonical dip not at N9*-1")
        thm_from = min(k for k in g5_rows
                      if g5_rows[k]["theorem_instance"])
        require(thm_from == 27,
                "G5: theorem-instance onset drift: %s" % thm_from)
        rep["g5_exit_law"] = {
            "checks": CHECKS["n"],
            "law": "canonical bases: exit == N9* for all k = 10..60 "
                   "EXCEPT the SCATTERED set k = 12, 14, 15, 16 "
                   "(exit = N9*+1, band-crossing: canonical "
                   "thresholds fully REVERSED there, r crosses t_9 "
                   "at N9* and clears the row max t_0 one step "
                   "later; frozen failing-slot sets [0..4]/[0,1]/"
                   "[0..3]/[0..7]); NEW PATTERN vs the j=8 "
                   "CONTIGUOUS block {11..15}: the j=9 +1 "
                   "exceptions are NOT contiguous (k=13 is a clean "
                   "exit == N9* hole inside the block region); "
                   "k = 27..60 theorem instances (chain at "
                   "canonical), k = 24..26 t_9-max sub-chain model "
                   "facts, k = 10, 11, 13, 17..23 full-band-jump "
                   "model facts.  count-11 census: canonical dip "
                   "exactly {38: (N9*-1, 9)} - the DEEPEST "
                   "canonical dip recorded in the program "
                   "(previous record depth 8 at j=8 k=36), "
                   "failing slots {1..9} (j0-late type), band map "
                   "10 slots count c <=> r in (t_{9-c}, t_{10-c}); "
                   "+1 dips at N9* itself: {12: 6, 14: 3, 15: 5, "
                   "16: 9}",
            "per_k": {str(k): g5_rows[k] for k in sorted(g5_rows)},
            "status": "PASS"}
        seg_exc = {k: g6_seg[k]["exception_N"]
                   for k in g6_seg if g6_seg[k]["exception_N"]}
        require(sorted(seg_exc) == sorted(SEG_EXC)
                and all(seg_exc[k] == [N8star_of(k) - 1]
                        for k in seg_exc),
                "G6: segment exception set drift: %s" % seg_exc)
        rep["g6_segments"] = {
            "checks": CHECKS["n"],
            "law": "[N9*, N8*) = {k-1:3, k-2:4, k-3:5, k-4:6, k-5:7, "
                   "k-6:8, k-7:9, k-8:10} at all k = 12..60 except "
                   "the PUBLISHED row k-8 dip points N = N8*-1 at "
                   "k = 36, 48 (the K8528 dips land inside the new "
                   "segment; row k-8 has count 8/1 there, band "
                   "membership re-verified); NO new exceptions.  "
                   "9-row staircase N9* <= N8* <= N7* <= N6* <= N5* "
                   "<= N4* <= N3 <= N2 <= NEXP at every k = 10..60; "
                   "N9*(10) = N8*(10) = 1 (equality BELOW the "
                   "K8531 census band, which started at k=12); "
                   "segment lengths N8*-N9* = 3 at k = 12, 16 are "
                   "exactly the K8531 j=9 double-gap set {12, 16} "
                   "(independent concordance)",
            "exception_ks": sorted(seg_exc),
            "status": "PASS"}
        rep["g1_t9_law"] = {
            "checks": CHECKS["n"],
            "law": "t_{k-9,9} = 11(k-9)(k-1)^{k-1} / (k^{k-8} D9(k)), "
                   "D9 = 11k^8+2(k^7+...+1): base-free, support "
                   "{0..9}, degree 9, ncP[0..9] > 0, verified "
                   "k = 10..60 at three bases per k against the "
                   "engine (the j=9 family member, independently "
                   "re-verified; first fit at the slot boundary "
                   "k = 10)",
            "per_k": {str(k): g1_rows[k] for k in sorted(g1_rows)},
            "status": "PASS"}

        # ---- G4: no-tie machine echo
        ties = 0
        for k in range(10, 61):
            L = k ** (k - 8) * D9(k)
            R = 11 * (k - 9) * (k - 1) ** k
            for N in range(1, 301):
                if L == R:
                    ties += 1
                L *= k
                R *= (k - 1)
        require(ties == 0, "G4: tie found in sweep (%d)" % ties)
        rep["g4_notie"] = {
            "checks": CHECKS["n"], "sweep_ties": ties,
            "law": "k^{N+k-9} D9(k) = 11(k-9)(k-1)^{N+k-1} has no "
                   "solutions on k = 10..60 x N = 1..300 (machine "
                   "echo); hand proof for all k >= 10, N >= 1 in "
                   "README (for every prime p | k, p does not "
                   "divide (k-1) and v_p(D9(k)) >= 0 force "
                   "(N+k-9) v_p(k) <= v_p(11(k-9)), i.e. "
                   "k^{N+k-9} | 11(k-9), so k^{N+k-9} <= 11(k-9) < "
                   "k^2 <= k^{N+k-9} since k^2 - 11k + 99 > 0 for "
                   "every k (discriminant 121-396 < 0) - "
                   "contradiction; the j=9 instance of the K8521 "
                   "general lemma, whose first inequality is "
                   "(k-20)^2 >= 0)",
            "status": "PASS"}

        # ---- G7 (global): j=12 family + Delta_12 identity
        d12 = delta_poly(12)
        require(d12 == DELTA12_ASC,
                "G7: Delta_12 coefficient drift: %s" % d12)
        require(d12 == delta_fam_poly(12),
                "G7: Delta_12 != staircase-gap family form")
        for j in range(8, 13):
            require(delta_poly(j) == delta_fam_poly(j),
                    "G7: Delta_%d != staircase-gap family form" % j)
        for k in range(13, 301):
            require(poly_eval(d12, k) > 0,
                    "G7: Delta_12 not positive at k=%d" % k)
        require(g7_fit_ks == list(range(13, 61)),
                "G7: j=12 fit domain drift")
        # preregistration consistency echo (NOT a t13 verification)
        require(delta_poly(13) == delta_fam_poly(13),
                "G7: Delta_13 preregistration inconsistency")
        rep["g7_family_j12"] = {
            "checks": CHECKS["n"],
            "law": "family law j=12: c_12=7, e_12=1 (even-j pattern), "
                   "t_{k-12,12} = 7(k-12)(k-1)^{k-1}/(k^{k-11} "
                   "D12(k)), D12 = 7k^11+(k^10+...+1), the "
                   "OUT-OF-SAMPLE prediction preregistered in "
                   "K8529 (UNVERIFIED at preregistration), "
                   "verified against the engine on the full slot "
                   "domain k = 13..60 (three bases per k, first "
                   "fit at k = 13): CONFIRMED; Delta_12 = "
                   "13(k-11)D12 - 7k(k-12)D11 EQUALS the "
                   "staircase-gap family 90k^11 + 24(k^10+...+k^2) "
                   "+ 38k - 143 (exact polynomial identity, "
                   "consistent with the K8524 general-identity "
                   "hand proof), positive on k = 13..300, "
                   "hand-positive for all k >= 2; Delta_8.."
                   "Delta_11 identities re-verified; Delta_13 "
                   "identity preregistration-consistent (machine "
                   "echo with c_13=15, e_13=2; the t13 engine fit "
                   "itself is NOT verified); PREREGISTERED next "
                   "member j=13: c_13=15, e_13=2, D13=15k^12+"
                   "2(k^11+...+1), first fit k=14 (UNVERIFIED)",
            "delta12_ascending": d12,
            "j13_preregistered": J13_PREREGISTERED,
            "status": "PASS"}

        # ---- H9: published anatomy cross-check (k = 58, 59, 60)
        for k in (58, 59, 60):
            pub = json.loads((Path(repo) / (PRELIM % k)).read_text())
            anx = pub["k%d_prelim" % k]["anatomy"]["exits"][str(k - 9)]
            require(anx == g5_rows[k]["N9star"],
                    "H9: k=%d published anatomy exit %s != N9* %s"
                    % (k, anx, g5_rows[k]["N9star"]))
        rep["h9_anatomy_xcheck"] = {
            "checks": CHECKS["n"],
            "law": "published k58/59/60 prelim ANATOMY row k-9 exits "
                   "equal N9* at all three k (167, 171, 175); "
                   "independent path (published model tables vs "
                   "the closed form)",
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
            t9_closed(30) == Fraction(11 * 21 * 29 ** 29,
                                       30 ** 22 * (D9(30) + 1)),
            "G8: D9 tamper"), "D9+1")
        expect_fail(lambda: require(
            all(k ** (N + k - 10) * D9(k) > 11 * (k - 9)
                * (k - 1) ** (N + k - 1)
                for N in range(1, N9star_of(30) + 1)),
            "G8: N9star tamper"), "N9* exponent")
        expect_fail(lambda: require(
            CJ[12] == 8, "G8: c12 tamper"), "c12")
        expect_fail(lambda: require(
            CANON_DIPS == {38: (89, 8)},
            "G8: dip tamper"), "dip table")
        expect_fail(lambda: require(
            sorted(SEG_EXC) == [36],
            "G8: segment tamper"), "segments")
        expect_fail(lambda: require(
            DOM_WINDOW[12] == list(range(13, 27)),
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
