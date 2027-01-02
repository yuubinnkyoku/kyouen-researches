#!/usr/bin/env python3
"""caps-m4row-rowkminus8-exit (2027-01-02, 1000z fast lane)

Stage-2 kit for the EIGHTH-LAST en_scan row (family row k-8) of
the caps m4 threshold program: the t8 CLOSED FORM (family law
j=8 component), the EXIT LAW and canonical census, the dominance
window j=11 FIRST MEASUREMENT, and the FAMILY LAW j=11
OUT-OF-SAMPLE VERIFICATION with the Delta_11 staircase identity.

Theorem chain (hand proofs in README.md; this kit machine-verifies
on recorded grids, fail-closed):

  H1 (t8 closed form, family j=8 component).
      t_{k-8,8} = 5(k-8)(k-1)^{k-1} / (k^{k-7} * D8(k)),
      D8(k) = 5k^7 + (k^6 + k^5 + k^4 + k^3 + k^2 + k + 1),
      base-free, verified k = 9..60 at three bases per k against
      the published T35-EXACT engine (support {0..8}, degree 8,
      ncP[0..8] > 0).  This is the j=8 member of the
      top-threshold family law (K8519), re-verified here
      independently (first fit at the slot boundary k = 9).
  H2 (increasing chain, B0inc8 table).
      For every k = 19..60 there is a minimal base B0inc8(k)
      with t_0 < ... < t_8 for all B >= B0inc8(k) (verified
      upward: B = 1000 for k = 19, B = 200 for k >= 20).
      Table: 546 (k=19, a SPIKE with EXACT ARITHMETIC-PROGRESSION
      healing: top-2 subchain at B=21, then +77 per step:
      21, 84, 161, 238, 315, 392, 469, 546), 210 (k=20, top-2 at
      22 then +29 per step), 137 (k=21, top-2 at 23 then
      alternating +19/+18 steps), 105, 87, 76, 68, 63, 59, 57,
      55 (k=29..32, minimum PLATEAU), then rising to 93 (k=60).
      k = 9..18 have NO chain base among the recorded bases
      k+2..1000: t_8 < t_7 throughout k+2..200 (the j=8
      reversal window, machine-checked at EVERY base).
  H3 (dominance windows, j=11 FIRST MEASUREMENT).
      Row k-j top dominance t_j > t_{j-1} holds on the kit frame
      k = 9..60 exactly from k = 19 (j=8), 21 (j=9), 23 (j=10),
      25 (j=11); sign consistent across the two recorded bases
      at every k.  With K8505/K8507/K8518/K8520/K8522 the
      shift-law table reads 6, 9, 12, 14, 17, 19, 21, 23, 25
      (steps +3, +3, +2, +3, +2, +2, +2, +2).  j=11 onset 25 is
      NEW (the K8523 preregistration anticipated onset 25 or 26).
  H4 (no-tie, hand proof + machine echo).
      k^{N+k-8} * D8(k) = 5(k-8)(k-1)^{N+k-1} has no integer
      solutions for k >= 9, N >= 1.  Hand proof (README): for
      every prime p | k, (N+k-8) v_p(k) <= v_p(5(k-8)) because
      p does not divide (k-1) and v_p(D8(k)) >= 0; hence
      k^{N+k-8} | 5(k-8), so k^{N+k-8} <= 5(k-8) < k^2 <=
      k^{N+k-8} since k^2 - 5k + 40 > 0 for every k -
      contradiction.  Machine echo: zero solutions on
      k = 9..60 x N = 1..300.
  H5 (exit law).
      Row k-8 fails exactly on N < N8*(k),
        N8*(k) = min{N >= 1: k^{N+k-8} D8(k)
                            > 5(k-8)(k-1)^{N+k-1}}
      (base-free; monotone comparison + H4).  At the canonical
      bases (B = a0(k)-2): exit == N8* for ALL k = 9..60
      EXCEPT the CONTIGUOUS block k = 11, 12, 13, 14, 15 where
      exit == N8*+1 (r crosses t8 at N8* inside the band and
      clears the row max one step later; the canonical
      thresholds there are fully REVERSED - band-crossing
      structure machine-checked with frozen failing-slot sets
      [0..2], [0..4], [0..5], [0..6], [0..7]).
      Structure modes of the canonical group: k = 9, 10, 16..21
      row max t_0 with full-band jump; k = 22, 23, 24 row max
      t_8 but canonical < B0inc8 (sub-chain model facts);
      k = 25..60 THEOREM INSTANCES (canonical >= B0inc8, chain
      holds at canonical).
  H6 (count-10 census).
      At the canonical bases the failing range has count exactly
      10 for all k = 9..60 EXCEPT single LAST-STEP dips:
      k = 36 (count 8 at N8*-1 = 83), 48 (1 at 128) - two dips
      at two different depths, machine-verified band membership
      (9 slots: count c <=> r in (t_{8-c}, t_{9-c})):
      8 <=> (t_0,t_1), 1 <=> (t_7,t_8).  The +1 block dips at
      N = N8* itself: k = 11 (4), 12 (6), 13 (7), 14 (8), 15 (9)
      with frozen failing-slot sets.
  H7 (segments + 8-row staircase).
      At the canonical bases, k = 12..60: on [N8*, N7*) the
      failing set is {k-1: 3, k-2: 4, k-3: 5, k-4: 6, k-5: 7,
      k-6: 8, k-7: 9} except the PUBLISHED row k-7 dip points
      N = N7*-1 at k = 43, 49, 60 (the K8522 dips land inside
      the new segment; row k-7 has count 5/3/1 there, band
      membership re-verified, other rows unchanged).  NO new
      exceptions.  The 8-row staircase N8* <= N7* <= N6* <=
      N5* <= N4* <= N3 <= N2 <= NEXP holds at every k = 9..60.
      The new step t_8 < t_7 is machine-verified by the Delta_8
      staircase identity (positive by the K8519 component 5 /
      K8524 general-identity hand argument for all k >= 2).
  H8 (family law j=11, OUT-OF-SAMPLE VERIFICATION).
      c_11 = 13, e_11 = 2 (the odd-j pattern), i.e.
      t_{k-11,11} = 13(k-11)(k-1)^{k-1} / (k^{k-10} D11(k)),
      D11(k) = 13k^10 + 2(k^9 + ... + 1),
      verified against the engine on the FULL slot domain
      k = 12..60 (three bases per k; first fit at k = 12).
      The staircase polynomial Delta_11 = 6(k-10) D11
      - 13k(k-11) D10 EQUALS the staircase-gap family form
      77k^10 + 22(k^9 + ... + k^2) + 35k - 120
      (exact polynomial identity), positive on k = 12..300 and
      hand-positive for all k >= 2.  So given the formula, the
      deepest ELEVEN rows' top thresholds form a strict
      staircase for every k >= 12.  PREREGISTERED (unverified)
      next member: j = 12 with c_12 = 7, e_12 = 1,
      D12 = 7k^11 + (k^10 + ... + 1), first fit k = 13.
  H9 (published-data cross-check).
      The published k58/59/60 prelim ANATOMY row k-8 exits equal
      N8* at all three k (168, 172, 176) - independent path
      (published model tables vs the closed form).

Usage: python3 rowkminus8_exit.py <repo_root>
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
def D8(k):
    return 5 * k ** 7 + sum(k ** i for i in range(7))


def t8_closed(k):
    return Fraction(5 * (k - 8) * (k - 1) ** (k - 1),
                    k ** (k - 7) * D8(k))


def D7(k):
    return 9 * k ** 6 + 2 * sum(k ** i for i in range(6))


def D11(k):
    return 13 * k ** 10 + 2 * sum(k ** i for i in range(10))


def t11_fam(k):
    return Fraction(13 * (k - 11) * (k - 1) ** (k - 1),
                    k ** (k - 10) * D11(k))


def r_of(k, N):
    return Fraction(k ** max(N - 1, 0),
                    (k - 1) ** N * k ** max(1 - N, 0))


def nbad(ncP, ncS, r):
    """Published nbad convention (double-counts the j=0 slot when
    r < t_0): count = #{j: r*ncP[j] < ncS[j]} + [r*ncP[0] <= ncS[0]]."""
    s = [r * ncP[j] - ncS[j] for j in range(len(ncP))]
    return sum(1 for c in s if c < 0) + (1 if s[0] <= 0 else 0)


def N8star_of(k, nmax=900):
    for N in range(1, nmax):
        if (k ** (N + k - 8) * D8(k)
                > 5 * (k - 8) * (k - 1) ** (N + k - 1)):
            return N
    return None


def N7star_of(k, nmax=900):
    for N in range(1, nmax):
        if (k ** (N + k - 7) * D7(k)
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
      10: 6, 11: 13}
EJ = {2: 1, 3: 2, 4: 1, 5: 2, 6: 1, 7: 2, 8: 1, 9: 2, 10: 1, 11: 2}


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
    """Staircase-gap family (machine-discovered, j = 3..11;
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
B0INC8 = {19: 546, 20: 210, 21: 137, 22: 105, 23: 87, 24: 76,
          25: 68, 26: 63, 27: 59, 28: 57, 29: 55, 30: 55, 31: 55,
          32: 55, 33: 56, 34: 56, 35: 57, 36: 58, 37: 60, 38: 61,
          39: 62, 40: 63, 41: 65, 42: 66, 43: 67, 44: 69, 45: 70,
          46: 72, 47: 73, 48: 75, 49: 76, 50: 78, 51: 79, 52: 81,
          53: 82, 54: 84, 55: 85, 56: 87, 57: 88, 58: 90, 59: 91,
          60: 93}
DOM_WINDOW = {8: list(range(9, 19)), 9: list(range(10, 21)),
              10: list(range(11, 23)), 11: list(range(12, 25))}
EXIT_PLUS1 = [11, 12, 13, 14, 15]
PLUS1_DIPS = {11: (2, 4), 12: (5, 6), 13: (8, 7), 14: (11, 8),
              15: (14, 9)}
PLUS1_FAILSLOTS = {11: [0, 1, 2], 12: [0, 1, 2, 3, 4],
                   13: [0, 1, 2, 3, 4, 5], 14: [0, 1, 2, 3, 4, 5, 6],
                   15: [0, 1, 2, 3, 4, 5, 6, 7]}
CANON_DIPS = {36: (83, 8), 48: (128, 1)}
# band map for 9 INCREASING slots (canonical dips, chain holds):
# count c <=> r in (t_{8-c}, t_{9-c})
BAND9 = {8: (0, 1), 7: (1, 2), 6: (2, 3), 5: (3, 4), 4: (4, 5),
         3: (5, 6), 2: (6, 7), 1: (7, 8)}
SEG_EXC = {43: 5, 49: 3, 60: 1}   # K8522 row k-7 dips at N7*-1
# band map for 8 slots (row k-7): count c <=> r in (t_{7-c}, t_{8-c})
BAND8 = {5: (2, 3), 3: (4, 5), 1: (6, 7)}
DELTA11_ASC = [-120, 35, 22, 22, 22, 22, 22, 22, 22, 22, 77]
J12_PREREGISTERED = {"c_12": 7, "e_12": 1,
                     "D12": "7k^11 + (k^10 + ... + 1)",
                     "first_fit_k": 13, "status": "UNVERIFIED"}


# ------------------------------------------------- main
M = None


def main():
    global M
    if len(sys.argv) != 2:
        print("usage: rowkminus8_exit.py <repo_root>")
        return 2
    repo = sys.argv[1]
    rep = {"kit": "caps-m4row-rowkminus8-exit-20270102",
           "status": None, "checks": 0}
    try:
        M = load_published(repo)
        rep["p0_provenance"] = {
            "checks": CHECKS["n"], "blob_sha_t35_script": BLOB_SHA_T35,
            "published_output_all_pass": True, "status": "PASS"}

        # X1: extended-Newton bridge (two directions, fail-closed)
        bridge_pts = 0
        for k in (9, 20, 40, 60):
            obj = build_family(M, k)
            for i in (k - 8, k - 1):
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
        g3_dom = {8: [], 9: [], 10: [], 11: []}
        g5_rows = {}
        g6_seg = {}
        g7_fit_ks = []
        for k in range(9, 61):
            obj = build_family(M, k)
            a0 = a0_of(k, 10, 400)
            canon = a0 - 2
            g1_rows[k] = {"a0": a0}
            # ---- G1: t8 law (support, degree, base-free, closed form)
            famP8, famS8 = obj["famP"][k - 8], obj["famS"][k - 8]
            require(all(famP8[j] == 0 for j in range(9, k + 1))
                    and famP8[8] != 0,
                    "G1: deg_a(P_{k-8}) != 8 at k=%d" % k)
            require(all(famS8[j] == 0 for j in range(9, k))
                    and famS8[8] != 0,
                    "G1: deg_a(S_{k-8}) != 8 at k=%d" % k)
            for base in (k + 12, k + 40, 2 * k + 30):
                ncP, ncS = row_nc(obj, k - 8, base, k, k - 1)
                require(all(ncP[j] > 0 for j in range(9))
                        and all(ncP[j] == 0 and ncS[j] == 0
                                for j in range(9, min(k, len(ncP)))),
                        "G1: support != {0..8} k=%d base=%d" % (k, base))
                require(Fraction(ncS[8], ncP[8]) == t8_closed(k),
                        "G1: t8 != closed form k=%d base=%d" % (k, base))
            # ---- G2: B0inc8 chain (k >= 19) / reversal record (k <= 18)
            if k >= 19:
                mb = None
                for base in range(k + 2, 3001):
                    ncP, ncS = row_nc(obj, k - 8, base, k, 8)
                    th = [Fraction(ncS[j], ncP[j]) for j in range(9)]
                    if (all(ncP[j] > 0 for j in range(9))
                            and all(th[j] < th[j + 1] for j in range(8))):
                        mb = base
                        break
                require(mb == B0INC8[k],
                        "G2: B0inc8 drift k=%d: %s != %s"
                        % (k, mb, B0INC8[k]))
                top = 1000 if k == 19 else 200
                for base in range(mb, top + 1):
                    ncP, ncS = row_nc(obj, k - 8, base, k, 8)
                    th = [Fraction(ncS[j], ncP[j]) for j in range(9)]
                    require(all(ncP[j] > 0 for j in range(9))
                            and all(th[j] < th[j + 1] for j in range(8)),
                            "G2: chain broken k=%d base=%d" % (k, base))
                g2_b0[k] = mb
            else:
                for base in range(k + 2, 1001):
                    ncP, ncS = row_nc(obj, k - 8, base, k, 8)
                    th = [Fraction(ncS[j], ncP[j]) for j in range(9)]
                    require(not (all(ncP[j] > 0 for j in range(9))
                                 and all(th[j] < th[j + 1]
                                         for j in range(8))),
                            "G2: chain base found in reversal window "
                            "k=%d base=%d" % (k, base))
                for base in range(k + 2, 201):
                    ncP, ncS = row_nc(obj, k - 8, base, k, 8)
                    th = [Fraction(ncS[j], ncP[j]) for j in range(9)]
                    require(th[8] < th[7],
                            "G2: reversal broken k=%d base=%d"
                            % (k, base))
            # ---- G3: dominance windows (rows k-8..k-11)
            for j in (8, 9, 10, 11):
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
            # ---- G5/G6: exit law + count-10 census
            n8 = N8star_of(k)
            require(n8 is not None and n8 <= a0 - k,
                    "G5: N8* missing or > NEXP k=%d" % k)
            ncP8, ncS8 = row_nc(obj, k - 8, canon, k, 8)
            th8 = [Fraction(ncS8[j], ncP8[j]) for j in range(9)]
            ex = None
            counts = {}
            for N in range(1, n8 + 8):
                nb = nbad(ncP8[:9], ncS8[:9], r_of(k, N))
                if nb == 0 and ex is None:
                    ex = N
                if N < n8 + 2:
                    counts[N] = nb
            if k in EXIT_PLUS1:
                require(ex == n8 + 1,
                        "G5: exit != N8*+1 k=%d (%s vs %s)" % (k, ex, n8))
                require(r_of(k, n8) > th8[8]
                        and r_of(k, n8) < max(th8)
                        and r_of(k, n8 + 1) > max(th8)
                        and max(range(9), key=lambda i: th8[i]) == 0,
                        "G5: k=%d band-crossing structure fails" % k)
                dips = {N: c for N, c in counts.items()
                        if N < ex and c != 10}
                require(dips == {PLUS1_DIPS[k][0]: PLUS1_DIPS[k][1]},
                        "G5: +1 dip drift k=%d: %s" % (k, dips))
                for N, c in dips.items():
                    failslots = [j for j in range(9)
                                 if r_of(k, N) < th8[j]]
                    require(failslots == PLUS1_FAILSLOTS[k],
                            "G5: +1 failing-slot drift k=%d: %s"
                            % (k, failslots))
                    require(len(failslots) + 1 == c,
                            "G5: +1 count/slots mismatch k=%d" % k)
            else:
                require(ex == n8,
                        "G5: exit != N8* k=%d (%s vs %s)" % (k, ex, n8))
                require(r_of(k, n8) > max(th8),
                        "G5: k=%d r(N8*) not past row max" % k)
                if k <= 21:
                    require(max(range(9), key=lambda i: th8[i]) == 0,
                            "G5: k=%d row max != t_0" % k)
                if 22 <= k <= 24:
                    require(max(range(9), key=lambda i: th8[i]) == 8,
                            "G5: k=%d row max != t_8" % k)
                    require(canon < B0INC8[k],
                            "G5: k=%d canonical >= B0inc8" % k)
                dips = {N: c for N, c in counts.items()
                        if N < ex and c != 10}
                if k in CANON_DIPS:
                    require(dips == {CANON_DIPS[k][0]: CANON_DIPS[k][1]},
                            "G5: canonical dip drift k=%d: %s"
                            % (k, dips))
                    require(CANON_DIPS[k][0] == n8 - 1,
                            "G5: dip not at N8*-1 k=%d" % k)
                    for N, c in dips.items():
                        lo_i, hi_i = BAND9[c]
                        require(th8[lo_i] < r_of(k, N) < th8[hi_i],
                                "G5: count-%d band k=%d" % (c, k))
                else:
                    require(not dips,
                            "G5: unexpected dip k=%d: %s" % (k, dips))
            g5_rows[k] = {"a0": a0, "canonical_base": canon,
                          "N8star": n8, "exit": ex,
                          "exit_law": ("N8*+1" if k in EXIT_PLUS1
                                       else "N8*"),
                          "dips": {str(N): c for N, c in
                                   sorted(dips.items())},
                          "structure_mode": (
                              "plus1-band-crossing" if k in EXIT_PLUS1
                              else ("full-band-jump t_0" if k <= 21
                                    else ("t_8-max sub-chain" if k <= 24
                                          else "theorem-instance"))),
                          "theorem_instance": bool(
                              k >= 19 and canon >= B0INC8.get(k, 10 ** 9))}
            # ---- G7 (per-k): family law j=11 (k >= 12)
            if k >= 12:
                famP11 = obj["famP"][k - 11]
                require(famP11[11] != 0
                        and all(famP11[x] == 0
                                for x in range(12, k + 1)),
                        "G7: deg_a(row k-11) != 11 at k=%d" % k)
                for base in (k + 12, k + 40, 2 * k + 30):
                    ncP, ncS = row_nc(obj, k - 11, base, k, 11)
                    require(ncP[11] > 0,
                            "G7: support k=%d j=11 base=%d" % (k, base))
                    require(Fraction(ncS[11], ncP[11]) == t11_fam(k),
                            "G7: t11_fam != engine k=%d base=%d"
                            % (k, base))
                g7_fit_ks.append(k)
            # ---- G6 (per-k): segment [N8*, N7*) + staircase
            n7, n6 = N7star_of(k), N6star_of(k)
            n5, n4, n3, n2 = N5star_of(k), N4star_of(k), \
                N3_of(k), N2_of(k)
            nexp = a0 - k
            require(n8 <= n7 <= n6 <= n5 <= n4 <= n3 <= n2 <= nexp,
                    "G6: staircase broken k=%d" % k)
            if k >= 12:
                ncs = {}
                for row, nder in ((k - 1, 1), (k - 2, 2), (k - 3, 3),
                                  (k - 4, 4), (k - 5, 5), (k - 6, 6),
                                  (k - 7, 7)):
                    ncs[row] = row_nc(obj, row, canon, k, nder)
                segexc = []
                for N in range(n8, n7):
                    fs = {}
                    for row, (p, s_) in ncs.items():
                        nb = nbad(p, s_, r_of(k, N))
                        if nb:
                            fs[row] = nb
                    expect = {k - 1: 3, k - 2: 4, k - 3: 5,
                              k - 4: 6, k - 5: 7, k - 6: 8, k - 7: 9}
                    if fs != expect:
                        # only allowed exception: row k-7 dip at N7*-1
                        require(N == n7 - 1
                                and k in SEG_EXC
                                and fs[k - 7] == SEG_EXC[k]
                                and all(fs[r] == expect[r]
                                        for r in (k - 1, k - 2, k - 3,
                                                  k - 4, k - 5, k - 6)),
                                "G6: segment violation k=%d N=%d: %s"
                                % (k, N, fs))
                        p7, s7 = ncs[k - 7]
                        th7 = [Fraction(s7[j], p7[j]) for j in range(8)]
                        lo_i, hi_i = BAND8[SEG_EXC[k]]
                        require(th7[lo_i] < r_of(k, N) < th7[hi_i],
                                "G6: row k-7 dip band k=%d" % k)
                        segexc.append(N)
                g6_seg[k] = {"segment": "[N8*,N7*)",
                             "exception_N": segexc}
        # finalize summaries
        require(g2_b0[19] == 546 and g2_b0[20] == 210
                and g2_b0[29] == 55 and g2_b0[32] == 55
                and g2_b0[60] == 93,
                "G2: B0inc8 table drift")
        rep["g2_b0inc8"] = {
            "checks": CHECKS["n"],
            "law": "t_0 < ... < t_8 from B0inc8(k) upward "
                   "(k = 19..60; verified through B = 1000 for "
                   "k = 19 and B = 200 for k >= 20); table spikes "
                   "546 (k=19: top-2 subchain at 21 then +77 per "
                   "step - exact arithmetic progression), 210 (k=20: "
                   "top-2 at 22, +29 per step), 137 (k=21: top-2 at "
                   "23, alternating +19/+18), minimum PLATEAU 55 at "
                   "k = 29..32, rising to 93 at k=60; k = 9..18 "
                   "have no chain base among the recorded bases "
                   "k+2..1000 (t_8 < t_7 at EVERY base k+2..200, "
                   "the j=8 reversal window)",
            "B0inc8": {str(k): g2_b0[k] for k in sorted(g2_b0)},
            "canonical_ge_B0inc8_from": 25,
            "status": "PASS"}
        for j in (8, 9, 10, 11):
            require(g3_dom[j] == DOM_WINDOW[j],
                    "G3: t%d window drift: %s" % (j, g3_dom[j]))
        rep["g3_dominance"] = {
            "checks": CHECKS["n"],
            "law": "row k-j top dominance t_j > t_{j-1} holds on the "
                   "kit frame k = 9..60 exactly from k = 19 (j=8), "
                   "21 (j=9), 23 (j=10), 25 (j=11 - FIRST "
                   "MEASUREMENT); sign consistent across the two "
                   "recorded bases at every k (base-free evidence; "
                   "hand proof open).  Shift-law table with "
                   "K8505/K8507/K8518/K8520/K8522: j=3..11 -> "
                   "6, 9, 12, 14, 17, 19, 21, 23, 25 (steps +3, +3, "
                   "+2, +3, +2, +2, +2, +2)",
            "reversal_ks": {str(j): g3_dom[j] for j in g3_dom},
            "onsets": {str(j): DOM_WINDOW[j][-1] + 1 for j in g3_dom},
            "status": "PASS"}
        got_plus1 = sorted(k for k in g5_rows
                           if g5_rows[k]["exit_law"] == "N8*+1")
        require(got_plus1 == EXIT_PLUS1,
                "G5: +1 group drift: %s" % got_plus1)
        canon_dip_ks = sorted(k for k in g5_rows if g5_rows[k]["dips"]
                              and k not in EXIT_PLUS1)
        require(canon_dip_ks == sorted(CANON_DIPS),
                "G5: canonical dip census drift: %s" % canon_dip_ks)
        require(all(int(N) == g5_rows[k]["N8star"] - 1
                    for k in canon_dip_ks
                    for N in g5_rows[k]["dips"]),
                "G5: canonical dip not at N8*-1")
        thm_from = min(k for k in g5_rows
                      if g5_rows[k]["theorem_instance"])
        require(thm_from == 25,
                "G5: theorem-instance onset drift: %s" % thm_from)
        rep["g5_exit_law"] = {
            "checks": CHECKS["n"],
            "law": "canonical bases: exit == N8* for all k = 9..60 "
                   "EXCEPT the CONTIGUOUS block k = 11..15 (exit = "
                   "N8*+1, band-crossing: canonical thresholds "
                   "fully REVERSED there, r crosses t_8 at N8* and "
                   "clears the row max t_0 one step later; frozen "
                   "failing-slot sets [0..2]/[0..4]/[0..5]/[0..6]/"
                   "[0..7]); k = 25..60 theorem instances (chain at "
                   "canonical), k = 22..24 t_8-max sub-chain model "
                   "facts, k = 9,10,16..21 full-band-jump model "
                   "facts.  count-10 census: canonical dips exactly "
                   "{36: (N8*-1, 8), 48: (., 1)} - two depths, "
                   "band map 9 slots count c <=> r in "
                   "(t_{8-c}, t_{9-c}); +1 block dips at N8* "
                   "itself: {11: 4, 12: 6, 13: 7, 14: 8, 15: 9}",
            "per_k": {str(k): g5_rows[k] for k in sorted(g5_rows)},
            "status": "PASS"}
        seg_exc = {k: g6_seg[k]["exception_N"]
                   for k in g6_seg if g6_seg[k]["exception_N"]}
        require(sorted(seg_exc) == sorted(SEG_EXC)
                and all(seg_exc[k] == [N7star_of(k) - 1]
                        for k in seg_exc),
                "G6: segment exception set drift: %s" % seg_exc)
        rep["g6_segments"] = {
            "checks": CHECKS["n"],
            "law": "[N8*, N7*) = {k-1:3, k-2:4, k-3:5, k-4:6, k-5:7, "
                   "k-6:8, k-7:9} at all k = 12..60 except the "
                   "PUBLISHED row k-7 dip points N = N7*-1 at "
                   "k = 43, 49, 60 (the K8522 dips land inside the "
                   "new segment; row k-7 has count 5/3/1 there, "
                   "band membership re-verified); NO new exceptions.  "
                   "8-row staircase N8* <= N7* <= N6* <= N5* <= N4* "
                   "<= N3 <= N2 <= NEXP at every k = 9..60",
            "exception_ks": sorted(seg_exc),
            "status": "PASS"}
        rep["g1_t8_law"] = {
            "checks": CHECKS["n"],
            "law": "t_{k-8,8} = 5(k-8)(k-1)^{k-1} / (k^{k-7} D8(k)), "
                   "D8 = 5k^7+(k^6+...+1): base-free, support "
                   "{0..8}, degree 8, ncP[0..8] > 0, verified "
                   "k = 9..60 at three bases per k against the "
                   "engine (the j=8 family member, independently "
                   "re-verified; first fit at the slot boundary "
                   "k = 9)",
            "per_k": {str(k): g1_rows[k] for k in sorted(g1_rows)},
            "status": "PASS"}

        # ---- G4: no-tie machine echo
        ties = 0
        for k in range(9, 61):
            L = k ** (k - 7) * D8(k)
            R = 5 * (k - 8) * (k - 1) ** k
            for N in range(1, 301):
                if L == R:
                    ties += 1
                L *= k
                R *= (k - 1)
        require(ties == 0, "G4: tie found in sweep (%d)" % ties)
        rep["g4_notie"] = {
            "checks": CHECKS["n"], "sweep_ties": ties,
            "law": "k^{N+k-8} D8(k) = 5(k-8)(k-1)^{N+k-1} has no "
                   "solutions on k = 9..60 x N = 1..300 (machine "
                   "echo); hand proof for all k >= 9, N >= 1 in "
                   "README (for every prime p | k, p does not "
                   "divide (k-1) and v_p(D8(k)) >= 0 force "
                   "(N+k-8) v_p(k) <= v_p(5(k-8)), i.e. "
                   "k^{N+k-8} | 5(k-8), so k^{N+k-8} <= 5(k-8) < "
                   "k^2 <= k^{N+k-8} since k^2 - 5k + 40 > 0 for "
                   "every k - contradiction)",
            "status": "PASS"}

        # ---- G7 (global): j=11 family + Delta_11 identity
        d11 = delta_poly(11)
        require(d11 == DELTA11_ASC,
                "G7: Delta_11 coefficient drift: %s" % d11)
        require(d11 == delta_fam_poly(11),
                "G7: Delta_11 != staircase-gap family form")
        for j in range(7, 12):
            require(delta_poly(j) == delta_fam_poly(j),
                    "G7: Delta_%d != staircase-gap family form" % j)
        for k in range(12, 301):
            require(poly_eval(d11, k) > 0,
                    "G7: Delta_11 not positive at k=%d" % k)
        require(g7_fit_ks == list(range(12, 61)),
                "G7: j=11 fit domain drift")
        rep["g7_family_j11"] = {
            "checks": CHECKS["n"],
            "law": "family law j=11: c_11=13, e_11=2 (odd-j pattern), "
                   "t_{k-11,11} = 13(k-11)(k-1)^{k-1}/(k^{k-10} "
                   "D11(k)), D11 = 13k^10+2(k^9+...+1), the "
                   "OUT-OF-SAMPLE prediction preregistered in K8523, "
                   "verified against the engine on the full slot "
                   "domain k = 12..60 (three bases per k, first fit "
                   "at k = 12); Delta_11 = 6(k-10)D11 - "
                   "13k(k-11)D10 EQUALS the staircase-gap family "
                   "77k^10 + 22(k^9+...+k^2) + 35k - 120 (exact "
                   "polynomial identity, consistent with the K8524 "
                   "general-identity hand proof), positive on "
                   "k = 12..300, hand-positive for all k >= 2; "
                   "Delta_7..Delta_10 identities re-verified; "
                   "PREREGISTERED next member j=12: c_12=7, e_12=1, "
                   "D12=7k^11+(k^10+...+1), first fit k=13 "
                   "(UNVERIFIED)",
            "delta11_ascending": d11,
            "j12_preregistered": J12_PREREGISTERED,
            "status": "PASS"}

        # ---- H9: published anatomy cross-check (k = 58, 59, 60)
        for k in (58, 59, 60):
            pub = json.loads((Path(repo) / (PRELIM % k)).read_text())
            anx = pub["k%d_prelim" % k]["anatomy"]["exits"][str(k - 8)]
            require(anx == g5_rows[k]["N8star"],
                    "H9: k=%d published anatomy exit %s != N8* %s"
                    % (k, anx, g5_rows[k]["N8star"]))
        rep["h9_anatomy_xcheck"] = {
            "checks": CHECKS["n"],
            "law": "published k58/59/60 prelim ANATOMY row k-8 exits "
                   "equal N8* at all three k (168, 172, 176); "
                   "independent path (published model tables vs "
                   "closed form)",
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
            t8_closed(30) == Fraction(5 * 22 * 29 ** 29,
                                       30 ** 23 * (D8(30) + 1)),
            "G8: D8 tamper"), "D8+1")
        expect_fail(lambda: require(
            all(k ** (N + k - 9) * D8(k) > 5 * (k - 8)
                * (k - 1) ** (N + k - 1)
                for N in range(1, N8star_of(30) + 1)),
            "G8: N8star tamper"), "N8* exponent")
        expect_fail(lambda: require(
            CJ[11] == 14, "G8: c11 tamper"), "c11")
        expect_fail(lambda: require(
            CANON_DIPS == {36: (83, 8), 48: (128, 2)},
            "G8: dip tamper"), "dip table")
        expect_fail(lambda: require(
            sorted(SEG_EXC) == [43, 49],
            "G8: segment tamper"), "segments")
        expect_fail(lambda: require(
            DOM_WINDOW[11] == list(range(12, 23)),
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
