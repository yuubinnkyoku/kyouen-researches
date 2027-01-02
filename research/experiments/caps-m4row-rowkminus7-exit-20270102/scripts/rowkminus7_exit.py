#!/usr/bin/env python3
"""caps-m4row-rowkminus7-exit (2027-01-02, 1000z fast lane)

Stage-2 kit for the SEVENTH-LAST en_scan row (family row k-7) of
the caps m4 threshold program: the t7 CLOSED FORM (family law
j=7 component), the EXIT LAW and canonical census, the dominance
window j=10 FIRST MEASUREMENT, and the FAMILY LAW j=10
OUT-OF-SAMPLE VERIFICATION with the Delta_10 staircase identity.

Theorem chain (hand proofs in README.md; this kit machine-verifies
on recorded grids, fail-closed):

  H1 (t7 closed form, family j=7 component).
      t_{k-7,7} = 9(k-7)(k-1)^{k-1} / (k^{k-6} * D7(k)),
      D7(k) = 9k^6 + 2(k^5 + k^4 + k^3 + k^2 + k + 1),
      base-free, verified k = 8..60 at three bases per k against
      the published T35-EXACT engine (support {0..7}, degree 7,
      ncP[0..7] > 0).  k = 8 (row 1) is a RECORDED EXTENSION of
      the K8519 domain.  This is the j=7 member of the
      top-threshold family law (K8519), re-verified independently.
  H2 (increasing chain, B0inc7 table).
      For every k = 17..60 there is a minimal base B0inc7(k)
      with t_0 < ... < t_7 for all B >= B0inc7(k) (verified
      upward: B = 1000 for k = 17, B = 200 for k >= 18).
      Table: 289 (k=17, a SPIKE - the j=6 analogue was 738 at
      k=14), 143, 100, 80, 68, 59, 53, 43, 39, 33, 32, 32,
      31 (k=29, single minimum), then k+2 for every k = 30..60.
      k = 9..16 have NO chain base among the recorded bases
      k+2..1000: t_7 < t_6 throughout k+2..200 (the j=7
      reversal window, machine-checked at EVERY base).
  H3 (dominance windows, j=10 FIRST MEASUREMENT).
      Row k-j top dominance t_j > t_{j-1} holds on the kit frame
      k = 9..60 exactly from k = 17 (j=7), 19 (j=8), 21 (j=9),
      23 (j=10); sign consistent across the two recorded bases
      at every k.  With K8505/K8507/K8518/K8520 the shift-law
      table reads 6, 9, 12, 14, 17, 19, 21, 23 (steps +3, +3,
      +2, +3, +2, +2, +2).  j=10 onset 23 is NEW.
  H4 (no-tie, hand proof + machine echo).
      k^{N+k-7} * D7(k) = 9(k-7)(k-1)^{N+k-1} has no integer
      solutions for k >= 9, N >= 1.  Hand proof (README): for
      every prime p | k, (N+k-7) v_p(k) <= v_p(9(k-7)) because
      p does not divide (k-1) and v_p(D7(k)) >= 0; hence
      k^{N+k-7} | 9(k-7), so k^{N+k-7} <= 9(k-7) < k^3 <=
      k^{N+k-7} since k^3 - 9k + 63 > 0 for k >= 9 -
      contradiction.  (Independent sharpening of the K8521
      general no-tie lemma, which already covers j = 7.)
      Machine echo: zero solutions on k = 9..60 x N = 1..300.
  H5 (exit law).
      Row k-7 fails exactly on N < N7*(k),
        N7*(k) = min{N >= 1: k^{N+k-7} D7(k)
                            > 9(k-7)(k-1)^{N+k-1}}
      (base-free; monotone comparison + H4).  At the canonical
      bases (B = a0(k)-2): exit == N7* for ALL k = 9..60
      EXCEPT k = 10, 11, 15 where exit == N7*+1 (r crosses t7
      at N7* inside the band, clears the row max t_0 one step
      later - band-crossing structure machine-checked).
      Structure modes of the canonical group: k = 9..19 row
      max t_0 with full-band jump; k = 20, 21 row max t_7 but
      canonical < B0inc7 (chain broken at canonical, top still
      max); k = 22..60 THEOREM INSTANCES (canonical >= B0inc7,
      chain holds at canonical).
  H6 (count-9 census).
      At the canonical bases the failing range has count exactly
      9 for all k = 9..60 EXCEPT single LAST-STEP dips:
      k = 43 (count 5 at N7*-1), 49 (3), 60 (1) - three dips at
      THREE different depths, machine-verified band membership
      (8 slots: count c <=> r in (t_{7-c}, t_{8-c})): 5 <=> (t_2,t_3),
      3 <=> (t_4,t_5), 1 <=> (t_6,t_7).  The +1 group dips at
      N = N7* itself: k = 10 (3), 11 (2), 15 (3) with band checks
      3 <=> (t_4,t_5), 2 <=> (t_5,t_6).
  H7 (segments + 7-row staircase).
      At the canonical bases, k = 12..60: on [N7*, N6*) the
      failing set is {k-1: 3, k-2: 4, k-3: 5, k-4: 6, k-5: 7,
      k-6: 8} except the PUBLISHED row k-6 dip points
      N = N6*-1 at k = 37, 40, 50, 59, 60 (the K8520 dips land
      inside the new segment; row k-6 has count 5/2/4/1/6 there,
      other rows unchanged).  NO new exceptions.  The 7-row
      staircase N7* <= N6* <= N5* <= N4* <= N3 <= N2 <= NEXP
      holds at every k = 9..60.  The new step t_7 < t_6 is
      machine-verified by the Delta_7 staircase identity
      (positive on k = 9..300; hand-positive for k >= 2 by
      the K8519 component 5).
  H8 (family law j=10, OUT-OF-SAMPLE VERIFICATION).
      c_10 = 6, e_10 = 1 (the even-j pattern), i.e.
      t_{k-10,10} = 6(k-10)(k-1)^{k-1} / (k^{k-9} D10(k)),
      D10(k) = 6k^9 + (k^8 + ... + 1),
      verified against the engine on the FULL slot domain
      k = 11..60 (three bases per k; first fit at k = 11).
      The staircase polynomial Delta_10 = 11(k-9) D10
      - 6k(k-10) D9 EQUALS the staircase-gap family form
      65k^9 + 20(k^8 + ... + k^2) + 32k - 99
      (exact polynomial identity), positive on k = 11..300 and
      hand-positive for all k >= 2 (65k^9 >= 33280 > 99 at
      k = 2, leading term dominates).  So given the formula,
      the deepest TEN rows' top thresholds form a strict
      staircase for every k >= 11.  PREREGISTERED (unverified)
      next member: j = 11 with c_11 = 13, e_11 = 2,
      D11 = 13k^10 + 2(k^9 + ... + 1), first fit k = 12.
  H9 (published-data cross-check).
      The published k58/59/60 prelim ANATOMY row k-7 exits equal
      N7* at all three k (169, 173, 178) - independent path
      (published model tables vs the closed form).

Usage: python3 rowkminus7_exit.py <repo_root>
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
def D7(k):
    return 9 * k ** 6 + 2 * sum(k ** i for i in range(6))


def t7_closed(k):
    return Fraction(9 * (k - 7) * (k - 1) ** (k - 1),
                    k ** (k - 6) * D7(k))


def D10(k):
    return 6 * k ** 9 + sum(k ** i for i in range(9))


def t10_fam(k):
    return Fraction(6 * (k - 10) * (k - 1) ** (k - 1),
                    k ** (k - 9) * D10(k))


def r_of(k, N):
    return Fraction(k ** max(N - 1, 0),
                    (k - 1) ** N * k ** max(1 - N, 0))


def nbad(ncP, ncS, r):
    """Published nbad convention (double-counts the j=0 slot when
    r < t_0): count = #{j: r*ncP[j] < ncS[j]} + [r*ncP[0] <= ncS[0]]."""
    s = [r * ncP[j] - ncS[j] for j in range(len(ncP))]
    return sum(1 for c in s if c < 0) + (1 if s[0] <= 0 else 0)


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
CJ = {1: 1, 2: 2, 3: 5, 4: 3, 5: 7, 6: 4, 7: 9, 8: 5, 9: 11, 10: 6}
EJ = {2: 1, 3: 2, 4: 1, 5: 2, 6: 1, 7: 2, 8: 1, 9: 2, 10: 1}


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
    """Staircase-gap family (machine-discovered, j = 3..10):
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
B0INC7 = {17: 289, 18: 143, 19: 100, 20: 80, 21: 68, 22: 59,
          23: 53, 24: 43, 25: 39, 26: 33, 27: 32, 28: 32, 29: 31}
B0INC7.update({k: k + 2 for k in range(30, 61)})
REVERSAL_KS = list(range(9, 17))            # j=7 reversal window
DOM_WINDOW = {7: list(range(9, 17)),        # dominance fails here
              8: list(range(9, 19)),
              9: list(range(10, 21)),
              10: list(range(11, 23))}
EXIT_PLUS1 = [10, 11, 15]                   # exit == N7*+1
CANON_DIPS = {43: (110, 5), 49: (133, 3), 60: (177, 1)}
PLUS1_DIPS = {10: (2, 3), 11: (5, 2), 15: (16, 3)}
# at the +1 dips the canonical thresholds are fully REVERSED
# (decreasing); the dip count is the count of failing TOP slots
# plus the j=0 double-count.  Frozen failing slot sets:
PLUS1_FAILSLOTS = {10: [0, 1], 11: [0], 15: [0, 1]}
# band map for 8 INCREASING slots (canonical dips, chain holds):
# count c <=> r in (t_{7-c}, t_{8-c})
BAND8 = {5: (2, 3), 4: (3, 4), 3: (4, 5), 2: (5, 6), 1: (6, 7),
         7: (0, 1), 6: (1, 2)}
SEG_EXC = {37: 5, 40: 2, 50: 4, 59: 1, 60: 6}   # K8520 dips at N6*-1
# band map for 7 slots (row k-6): count c <=> r in (t_{6-c}, t_{7-c})
BAND7 = {6: (0, 1), 5: (1, 2), 4: (2, 3), 3: (3, 4), 2: (4, 5), 1: (5, 6)}
DELTA10_ASC = [-99, 32, 20, 20, 20, 20, 20, 20, 20, 65]
J11_PREREGISTERED = {"c_11": 13, "e_11": 2,
                     "D11": "13k^10 + 2(k^9 + ... + 1)",
                     "first_fit_k": 12, "status": "UNVERIFIED"}


# ------------------------------------------------- main
M = None


def main():
    global M
    if len(sys.argv) != 2:
        print("usage: rowkminus7_exit.py <repo_root>")
        return 2
    repo = sys.argv[1]
    rep = {"kit": "caps-m4row-rowkminus7-exit-20270102",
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
            for i in (k - 7, k - 1):
                for a in list(range(obj["apts"][0], obj["apts"][0] + 3)) \
                        + [obj["apts"][0] + 30]:
                    require(eval_newton_ext(obj["famP"][i], obj["apts"][0], a)
                            == M.newton_eval(obj["famP"][i],
                                             obj["apts"][0], a),
                            "X1: ext != published eval (w>=0) k=%d i=%d a=%d"
                            % (k, i, a))
                    bridge_pts += 1
                # below the anchor: ext must reproduce the direct engine row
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
        g3_dom = {7: [], 8: [], 9: [], 10: []}
        g5_rows = {}
        g6_seg = {}
        g7_fit_ks = []
        for k in range(8, 61):
            obj = build_family(M, k)
            # ---- G1: t7 law (support, degree, base-free, closed form)
            famP7, famS7 = obj["famP"][k - 7], obj["famS"][k - 7]
            require(all(famP7[j] == 0 for j in range(8, k + 1))
                    and famP7[7] != 0,
                    "G1: deg_a(P_{k-7}) != 7 at k=%d" % k)
            require(all(famS7[j] == 0 for j in range(8, k)) 
                    and famS7[7] != 0,
                    "G1: deg_a(S_{k-7}) != 7 at k=%d" % k)
            for base in (k + 12, k + 40, 2 * k + 30):
                ncP, ncS = row_nc(obj, k - 7, base, k, k - 1)
                require(all(ncP[j] > 0 for j in range(8))
                        and all(ncP[j] == 0 and ncS[j] == 0
                                for j in range(8, min(k, len(ncP)))),
                        "G1: support != {0..7} k=%d base=%d" % (k, base))
                require(Fraction(ncS[7], ncP[7]) == t7_closed(k),
                        "G1: t7 != closed form k=%d base=%d" % (k, base))
            if k >= 9:
                g1_rows[k] = {"a0": a0_of(k, 10, 400)}
            # gates below need k >= 9
            if k < 9:
                continue
            a0 = g1_rows[k]["a0"]
            canon = a0 - 2
            # ---- G2: B0inc7 chain (k >= 17) / reversal record (k <= 16)
            if k >= 17:
                mb = None
                for base in range(k + 2, 3001):
                    ncP, ncS = row_nc(obj, k - 7, base, k, 7)
                    th = [Fraction(ncS[j], ncP[j]) for j in range(8)]
                    if (all(ncP[j] > 0 for j in range(8))
                            and all(th[j] < th[j + 1] for j in range(7))):
                        mb = base
                        break
                require(mb == B0INC7[k],
                        "G2: B0inc7 drift k=%d: %s != %s"
                        % (k, mb, B0INC7[k]))
                top = 1000 if k == 17 else 200
                for base in range(mb, top + 1):
                    ncP, ncS = row_nc(obj, k - 7, base, k, 7)
                    th = [Fraction(ncS[j], ncP[j]) for j in range(8)]
                    require(all(ncP[j] > 0 for j in range(8))
                            and all(th[j] < th[j + 1] for j in range(7)),
                            "G2: chain broken k=%d base=%d" % (k, base))
                g2_b0[k] = mb
            else:
                for base in range(k + 2, 1001):
                    ncP, ncS = row_nc(obj, k - 7, base, k, 7)
                    th = [Fraction(ncS[j], ncP[j]) for j in range(8)]
                    require(not (all(ncP[j] > 0 for j in range(8))
                                 and all(th[j] < th[j + 1]
                                         for j in range(7))),
                            "G2: chain base found in reversal window "
                            "k=%d base=%d" % (k, base))
                for base in range(k + 2, 201):
                    ncP, ncS = row_nc(obj, k - 7, base, k, 7)
                    th = [Fraction(ncS[j], ncP[j]) for j in range(8)]
                    require(th[7] < th[6],
                            "G2: reversal broken k=%d base=%d"
                            % (k, base))
            # ---- G3: dominance windows (rows k-7..k-10)
            for j in (7, 8, 9, 10):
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
            # ---- G5/G6: exit law + count-9 census
            n7 = N7star_of(k)
            require(n7 is not None and n7 <= a0 - k,
                    "G5: N7* missing or > NEXP k=%d" % k)
            ncP7, ncS7 = row_nc(obj, k - 7, canon, k, 7)
            th7 = [Fraction(ncS7[j], ncP7[j]) for j in range(8)]
            ex = None
            counts = {}
            for N in range(1, n7 + 8):
                nb = nbad(ncP7[:8], ncS7[:8], r_of(k, N))
                if nb == 0 and ex is None:
                    ex = N
                if N < n7 + 2:
                    counts[N] = nb
            if k in EXIT_PLUS1:
                require(ex == n7 + 1,
                        "G5: exit != N7*+1 k=%d (%s vs %s)" % (k, ex, n7))
                require(r_of(k, n7) > th7[7]
                        and r_of(k, n7) < max(th7)
                        and r_of(k, n7 + 1) > max(th7)
                        and max(range(8), key=lambda i: th7[i]) == 0,
                        "G5: k=%d band-crossing structure fails" % k)
                dips = {N: c for N, c in counts.items()
                        if N < ex and c != 9}
                require(dips == {PLUS1_DIPS[k][0]: PLUS1_DIPS[k][1]},
                        "G5: +1 dip drift k=%d: %s" % (k, dips))
                for N, c in dips.items():
                    failslots = [j for j in range(8)
                                 if r_of(k, N) < th7[j]]
                    require(failslots == PLUS1_FAILSLOTS[k],
                            "G5: +1 failing-slot drift k=%d: %s"
                            % (k, failslots))
                    require(len(failslots) + 1 == c,
                            "G5: +1 count/slots mismatch k=%d" % k)
            else:
                require(ex == n7,
                        "G5: exit != N7* k=%d (%s vs %s)" % (k, ex, n7))
                require(r_of(k, n7) > max(th7),
                        "G5: k=%d r(N7*) not past row max" % k)
                if 9 <= k <= 19:
                    require(max(range(8), key=lambda i: th7[i]) == 0,
                            "G5: k=%d row max != t_0" % k)
                if k in (20, 21):
                    require(max(range(8), key=lambda i: th7[i]) == 7,
                            "G5: k=%d row max != t_7" % k)
                    require(canon < B0INC7[k],
                            "G5: k=%d canonical >= B0inc7" % k)
                dips = {N: c for N, c in counts.items()
                        if N < ex and c != 9}
                if k in CANON_DIPS:
                    require(dips == {CANON_DIPS[k][0]: CANON_DIPS[k][1]},
                            "G5: canonical dip drift k=%d: %s"
                            % (k, dips))
                    require(CANON_DIPS[k][0] == n7 - 1,
                            "G5: dip not at N7*-1 k=%d" % k)
                    for N, c in dips.items():
                        lo_i, hi_i = BAND8[c]
                        require(th7[lo_i] < r_of(k, N) < th7[hi_i],
                                "G5: count-%d band k=%d" % (c, k))
                else:
                    require(not dips,
                            "G5: unexpected dip k=%d: %s" % (k, dips))
            g5_rows[k] = {"a0": a0, "canonical_base": canon,
                          "N7star": n7, "exit": ex,
                          "exit_law": ("N7*+1" if k in EXIT_PLUS1
                                       else "N7*"),
                          "dips": {str(N): c for N, c in
                                   sorted(dips.items())},
                          "structure_mode": (
                              "plus1-band-crossing" if k in EXIT_PLUS1
                              else ("full-band-jump t_0" if k <= 19
                                    else ("t_7-max sub-chain" if k <= 21
                                          else "theorem-instance"))),
                          "theorem_instance": bool(
                              k >= 17 and canon >= B0INC7.get(k, 10 ** 9))}
            # ---- G7 (per-k): family law j=10 (k >= 11)
            if k >= 11:
                famP10 = obj["famP"][k - 10]
                require(famP10[10] != 0
                        and all(famP10[x] == 0
                                for x in range(11, k + 1)),
                        "G7: deg_a(row k-10) != 10 at k=%d" % k)
                for base in (k + 12, k + 40, 2 * k + 30):
                    ncP, ncS = row_nc(obj, k - 10, base, k, 10)
                    require(ncP[10] > 0,
                            "G7: support k=%d j=10 base=%d" % (k, base))
                    require(Fraction(ncS[10], ncP[10]) == t10_fam(k),
                            "G7: t10_fam != engine k=%d base=%d"
                            % (k, base))
                g7_fit_ks.append(k)
            # ---- G6 (per-k): segment [N7*, N6*) + staircase
            n6, n5 = N6star_of(k), N5star_of(k)
            n4, n3, n2 = N4star_of(k), N3_of(k), N2_of(k)
            nexp = a0 - k
            require(n7 <= n6 <= n5 <= n4 <= n3 <= n2 <= nexp,
                    "G6: staircase broken k=%d" % k)
            if k >= 12:
                ncs = {}
                for row, nder in ((k - 1, 1), (k - 2, 2), (k - 3, 3),
                                  (k - 4, 4), (k - 5, 5), (k - 6, 6)):
                    ncs[row] = row_nc(obj, row, canon, k, nder)
                segexc = []
                for N in range(n7, n6):
                    fs = {}
                    for row, (p, s_) in ncs.items():
                        nb = nbad(p, s_, r_of(k, N))
                        if nb:
                            fs[row] = nb
                    expect = {k - 1: 3, k - 2: 4, k - 3: 5,
                              k - 4: 6, k - 5: 7, k - 6: 8}
                    if fs != expect:
                        # only allowed exception: row k-6 dip at N6*-1
                        require(N == n6 - 1
                                and k in SEG_EXC
                                and fs[k - 6] == SEG_EXC[k]
                                and all(fs[r] == expect[r]
                                        for r in (k - 1, k - 2, k - 3,
                                                  k - 4, k - 5)),
                                "G6: segment violation k=%d N=%d: %s"
                                % (k, N, fs))
                        p6, s6 = ncs[k - 6]
                        th6 = [Fraction(s6[j], p6[j]) for j in range(7)]
                        lo_i, hi_i = BAND7[SEG_EXC[k]]
                        require(th6[lo_i] < r_of(k, N) < th6[hi_i],
                                "G6: row k-6 dip band k=%d" % k)
                        segexc.append(N)
                g6_seg[k] = {"segment": "[N7*,N6*)",
                             "exception_N": segexc}
        # finalize summaries
        require(g2_b0[17] == 289 and g2_b0[18] == 143
                and g2_b0[29] == 31 and g2_b0[30] == 32
                and g2_b0[60] == 62,
                "G2: B0inc7 table drift")
        require(all(g2_b0[k] == k + 2 for k in range(30, 61)),
                "G2: k+2 regime drift")
        rep["g2_b0inc7"] = {
            "checks": CHECKS["n"],
            "law": "t_0 < ... < t_7 from B0inc7(k) upward "
                   "(k = 17..60; verified through B = 1000 for "
                   "k = 17 and B = 200 for k >= 18); table spike "
                   "289 at k=17, minimum 31 at k=29 (single), "
                   "k+2 for every k = 30..60; k = 9..16 have no "
                   "chain base among the recorded bases k+2..1000 "
                   "(t_7 < t_6 at EVERY base k+2..200, the j=7 "
                   "reversal window)",
            "B0inc7": {str(k): g2_b0[k] for k in sorted(g2_b0)},
            "canonical_ge_B0inc7_from": 22,
            "status": "PASS"}
        for j in (7, 8, 9, 10):
            require(g3_dom[j] == DOM_WINDOW[j],
                    "G3: t%d window drift: %s" % (j, g3_dom[j]))
        rep["g3_dominance"] = {
            "checks": CHECKS["n"],
            "law": "row k-j top dominance t_j > t_{j-1} holds on the "
                   "kit frame k = 9..60 exactly from k = 17 (j=7), "
                   "19 (j=8), 21 (j=9), 23 (j=10 - FIRST MEASUREMENT); "
                   "sign consistent across the two recorded bases at "
                   "every k (base-free evidence; hand proof open).  "
                   "Shift-law table with K8505/K8507/K8518/K8520: "
                   "j=3..10 -> 6, 9, 12, 14, 17, 19, 21, 23 (steps "
                   "+3, +3, +2, +3, +2, +2, +2)",
            "reversal_ks": {str(j): g3_dom[j] for j in g3_dom},
            "onsets": {str(j): DOM_WINDOW[j][-1] + 1 for j in g3_dom},
            "status": "PASS"}
        got_plus1 = sorted(k for k in g5_rows
                           if g5_rows[k]["exit_law"] == "N7*+1")
        require(got_plus1 == EXIT_PLUS1,
                "G5: +1 group drift: %s" % got_plus1)
        canon_dip_ks = sorted(k for k in g5_rows if g5_rows[k]["dips"]
                              and k not in EXIT_PLUS1)
        require(canon_dip_ks == sorted(CANON_DIPS),
                "G5: canonical dip census drift: %s" % canon_dip_ks)
        require(all(int(N) == g5_rows[k]["N7star"] - 1
                    for k in canon_dip_ks
                    for N in g5_rows[k]["dips"]),
                "G5: canonical dip not at N7*-1")
        thm_from = min(k for k in g5_rows
                      if g5_rows[k]["theorem_instance"])
        require(thm_from == 22,
                "G5: theorem-instance onset drift: %s" % thm_from)
        rep["g5_exit_law"] = {
            "checks": CHECKS["n"],
            "law": "canonical bases: exit == N7* for all k = 9..60 "
                   "EXCEPT k = 10, 11, 15 (exit = N7*+1, band-"
                   "crossing structure: r crosses t_7 at N7* inside "
                   "the band, clears the row max t_0 one step "
                   "later); k = 22..60 theorem instances (chain at "
                   "canonical), k = 20, 21 t_7-max sub-chain model "
                   "facts, k = 9..19 full-band-jump model facts.  "
                   "count-9 census: canonical dips exactly "
                   "{43: (N7*-1, 5), 49: (.,3), 60: (.,1)} - three "
                   "depths, band map 8 slots count c <=> r in "
                   "(t_{7-c}, t_{8-c}); +1 dips at N7* itself: "
                   "{10: 3, 11: 2, 15: 3}",
            "per_k": {str(k): g5_rows[k] for k in sorted(g5_rows)},
            "status": "PASS"}
        seg_exc = {k: g6_seg[k]["exception_N"]
                   for k in g6_seg if g6_seg[k]["exception_N"]}
        require(sorted(seg_exc) == sorted(SEG_EXC)
                and all(seg_exc[k] == [N6star_of(k) - 1]
                        for k in seg_exc),
                "G6: segment exception set drift: %s" % seg_exc)
        rep["g6_segments"] = {
            "checks": CHECKS["n"],
            "law": "[N7*, N6*) = {k-1:3, k-2:4, k-3:5, k-4:6, k-5:7, "
                   "k-6:8} at all k = 12..60 except the PUBLISHED row "
                   "k-6 dip points N = N6*-1 at k = 37, 40, 50, 59, "
                   "60 (the K8520 dips land inside the new segment; "
                   "row k-6 has count 5/2/4/1/6 there, band "
                   "membership re-verified); NO new exceptions.  "
                   "7-row staircase N7* <= N6* <= N5* <= N4* <= N3 "
                   "<= N2 <= NEXP at every k = 9..60",
            "exception_ks": sorted(seg_exc),
            "status": "PASS"}
        rep["g1_t7_law"] = {
            "checks": CHECKS["n"],
            "law": "t_{k-7,7} = 9(k-7)(k-1)^{k-1} / (k^{k-6} D7(k)), "
                   "D7 = 9k^6+2(k^5+...+1): base-free, support "
                   "{0..7}, degree 7, ncP[0..7] > 0, verified "
                   "k = 8..60 at three bases per k against the "
                   "engine (k=8 / row 1 is a recorded extension of "
                   "the K8519 domain; the j=7 family member, "
                   "independently re-verified)",
            "per_k": {str(k): g1_rows[k] for k in sorted(g1_rows)},
            "status": "PASS"}

        # ---- G4: no-tie machine echo
        ties = 0
        for k in range(9, 61):
            L = k ** (k - 6) * D7(k)
            R = 9 * (k - 7) * (k - 1) ** k
            for N in range(1, 301):
                if L == R:
                    ties += 1
                L *= k
                R *= (k - 1)
        require(ties == 0, "G4: tie found in sweep (%d)" % ties)
        rep["g4_notie"] = {
            "checks": CHECKS["n"], "sweep_ties": ties,
            "law": "k^{N+k-7} D7(k) = 9(k-7)(k-1)^{N+k-1} has no "
                   "solutions on k = 9..60 x N = 1..300 (machine "
                   "echo); hand proof for all k >= 9, N >= 1 in "
                   "README (for every prime p | k, p does not "
                   "divide (k-1) and v_p(D7(k)) >= 0 force "
                   "(N+k-7) v_p(k) <= v_p(9(k-7)), i.e. "
                   "k^{N+k-7} | 9(k-7), so k^{N+k-7} <= 9(k-7) < "
                   "k^3 <= k^{N+k-7} since k^3 - 9k + 63 > 0 for "
                   "k >= 9 - contradiction)",
            "status": "PASS"}

        # ---- G7 (global): j=10 family + Delta_10 identity
        d10 = delta_poly(10)
        require(d10 == DELTA10_ASC,
                "G7: Delta_10 coefficient drift: %s" % d10)
        require(d10 == delta_fam_poly(10),
                "G7: Delta_10 != staircase-gap family form")
        for j in (7, 8, 9):
            require(delta_poly(j) == delta_fam_poly(j),
                    "G7: Delta_%d != staircase-gap family form" % j)
        for k in range(11, 301):
            require(poly_eval(d10, k) > 0,
                    "G7: Delta_10 not positive at k=%d" % k)
        require(g7_fit_ks == list(range(11, 61)),
                "G7: j=10 fit domain drift")
        rep["g7_family_j10"] = {
            "checks": CHECKS["n"],
            "law": "family law j=10: c_10=6, e_10=1 (even-j pattern), "
                   "t_{k-10,10} = 6(k-10)(k-1)^{k-1}/(k^{k-9} D10(k)), "
                   "D10 = 6k^9+(k^8+...+1), OUT-OF-SAMPLE prediction "
                   "of the K8519/K8521 c/e pattern, verified against "
                   "the engine on the full slot domain k = 11..60 "
                   "(three bases per k, first fit at k = 11); "
                   "Delta_10 = 11(k-9)D10 - 6k(k-10)D9 EQUALS the "
                   "staircase-gap family 65k^9 + 20(k^8+...+k^2) + "
                   "32k - 99 (exact polynomial identity), positive "
                   "on k = 11..300, hand-positive for all k >= 2 "
                   "(65k^9 >= 33280 > 99 at k = 2); Delta_7/8/9 "
                   "identities re-verified; PREREGISTERED next "
                   "member j=11: c_11=13, e_11=2, "
                   "D11=13k^10+2(k^9+...+1), first fit k=12 "
                   "(UNVERIFIED)",
            "delta10_ascending": d10,
            "j11_preregistered": J11_PREREGISTERED,
            "status": "PASS"}

        # ---- H9: published anatomy cross-check (k = 58, 59, 60)
        for k in (58, 59, 60):
            pub = json.loads((Path(repo) / (PRELIM % k)).read_text())
            anx = pub["k%d_prelim" % k]["anatomy"]["exits"][str(k - 7)]
            require(anx == g5_rows[k]["N7star"],
                    "H9: k=%d published anatomy exit %s != N7* %s"
                    % (k, anx, g5_rows[k]["N7star"]))
        rep["h9_anatomy_xcheck"] = {
            "checks": CHECKS["n"],
            "law": "published k58/59/60 prelim ANATOMY row k-7 exits "
                   "equal N7* at all three k (169, 173, 178); "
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
            t7_closed(30) == Fraction(9 * 23 * 29 ** 29,
                                       30 ** 24 * (D7(30) + 1)),
            "G8: D7 tamper"), "D7+1")
        expect_fail(lambda: require(
            all(k ** (N + k - 8) * D7(k) > 9 * (k - 7)
                * (k - 1) ** (N + k - 1)
                for N in range(1, N7star_of(30) + 1)),
            "G8: N7star tamper"), "N7* exponent")
        expect_fail(lambda: require(
            CJ[10] == 7, "G8: c10 tamper"), "c10")
        expect_fail(lambda: require(
            CANON_DIPS == {43: (110, 5), 49: (133, 4), 60: (177, 1)},
            "G8: dip tamper"), "dip table")
        expect_fail(lambda: require(
            sorted(SEG_EXC) == [37, 40, 50],
            "G8: segment tamper"), "segments")
        expect_fail(lambda: require(
            DOM_WINDOW[10] == list(range(11, 21)),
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
