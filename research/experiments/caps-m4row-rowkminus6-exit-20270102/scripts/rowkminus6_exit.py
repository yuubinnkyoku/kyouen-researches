#!/usr/bin/env python3
"""caps-m4row-rowkminus6-exit (2027-01-02, 0930z fast lane)

Stage-2 kit for the SIXTH-LAST en_scan row (family row k-6) of
the caps m4 threshold program: the t6 CLOSED FORM (family law
j=6 component), the EXIT LAW and canonical census, the dominance
shift law extension (j = 6..9), and the FAMILY LAW j=9
OUT-OF-SAMPLE VERIFICATION with the Delta_9 staircase identity.

Theorem chain (hand proofs in README.md; this kit machine-verifies
on recorded grids, fail-closed):

  H1 (t6 closed form, family j=6 component).
      t_{k-6,6} = 4(k-6)(k-1)^{k-1} / (k^{k-5} * D6(k)),
      D6(k) = 4k^5 + k^4 + k^3 + k^2 + k + 1,
      base-free, verified k = 9..60 at three bases per k against
      the published T35-EXACT engine (support {0..6}, degree 6,
      ncP[0..6] > 0).  This is the j=6 member of the top-threshold
      family law (K8519), re-verified here independently.
  H2 (increasing chain, B0inc6 table).
      For every k = 14..60 there is a minimal base B0inc6(k)
      with t_0 < ... < t_6 for all B >= B0inc6(k) (verified
      upward: B = 200 for k >= 15, B = 1000 for k = 14).
      Table: 738 (k=14, a SPIKE - the chain heals step by step
      from the top as B grows), 154, 93, 70, 59, 53, 49, 47
      (k=21..24, minimum plateau), 48, ..., 108 (k=60).
      k = 9..13 have NO chain base among the recorded bases
      k+2..200: t_6 < t_5 throughout (the j=6 reversal window).
  H3 (dominance windows, shift law extension).
      Row k-j top dominance t_j > t_{j-1} holds on the kit frame
      exactly from k = 14 (j=6), 17 (j=7), 19 (j=8), 21 (j=9);
      sign consistent across the two recorded bases at every k.
      With K8505/K8507/K8518 the shift-law table reads
      6, 9, 12, 14, 17, 19, 21 (steps +3, +3, +2, +3, +2, +2).
  H4 (no-tie, hand proof D4''' + machine echo).
      k^{N+k-6} * D6(k) = 4(k-6)(k-1)^{N+k-1} has no integer
      solutions for k >= 9, N >= 1.  Hand proof (README): gcd
      forces k^{N+k-6} | 4(k-6), but k^{N+k-6} >= k^2 > 4(k-6)
      since k^2 - 4k + 24 > 0 - contradiction.  Machine echo:
      zero solutions on k = 9..60 x N = 1..300.
  H5 (exit law).
      Under the chain (k >= 14, B >= B0inc6(k)), row k-6 fails
      exactly on N < N6*(k),
        N6*(k) = min{N >= 1: k^{N+k-6} D6(k)
                            > 4(k-6)(k-1)^{N+k-1}}
      (base-free; monotone comparison + D4''').  At the canonical
      bases (B = a0(k)-2): exit == N6* for ALL k = 12..60
      (49/49; k = 19..60 are theorem instances, canonical >=
      B0inc6; k = 12..18 are recorded model facts - at k = 12..16
      the row max is t_0 and r(N6*) jumps past the whole band, at
      k = 17, 18 the row max is t_6 but canonical < B0inc6).
      At k = 9, 10, 11 the exit is N6*+1 (r crosses t6 at N6*
      inside the band and clears the row max one step later).
  H6 (count-8 census).
      At the canonical bases the failing range has count exactly
      8 for all k = 12..60 EXCEPT single LAST-STEP dips at
      N = N6*-1: k = 37 (count 5), 40 (2), 50 (4), 59 (1),
      60 (6) - five dips at FIVE different depths, machine-verified
      band membership: count 5 <=> r in (t_1,t_2), 4 <=> (t_2,t_3),
      2 <=> (t_4,t_5), 1 <=> (t_5,t_6), 6 <=> (t_0,t_1).
      k = 59, 60 are CONSECUTIVE (new phenomenon).
  H7 (segments + 6-row staircase).
      At the canonical bases, k = 12..60: on [N6*, N5*) the
      failing set is {k-1: 3, k-2: 4, k-3: 5, k-4: 6, k-5: 7}
      except the PUBLISHED row k-5 dip points N = N5*-1 at
      k = 31, 35, 44, 51, 59 (the K8518 dips land inside the new
      segment; row k-5 has count 4/3/4/3/4 there, other rows
      unchanged).  NO new exceptions.  The 6-row staircase
      N6* <= N5* <= N4* <= N3 <= N2 <= NEXP holds at every
      k = 9..60.  The new step t_6 < t_5 is hand-proved for all
      k >= 2 (Delta_6 > 0, K8519 component 5).
  H8 (family law j=9, OUT-OF-SAMPLE VERIFICATION).
      c_9 = 11, e_9 = 2 (the odd-j pattern), i.e.
      t_{k-9,9} = 11(k-9)(k-1)^{k-1} / (k^{k-8} D9(k)),
      D9(k) = 11k^8 + 2(k^7 + ... + 1),
      verified against the engine on the FULL slot domain
      k = 10..60 (three bases per k; first fit at k = 10).
      The staircase polynomial Delta_9 = 5(k-7) D9 - 11k(k-9) D8
      EQUALS the staircase-gap family form
      54k^8 + 18(k^7 + ... + k^2) + 29k - 80
      (exact polynomial identity), positive on k = 10..200 and
      hand-positive for all k >= 2.  So given the formula, the
      deepest NINE rows' top thresholds form a strict staircase
      for every k >= 10.
  H9 (published-data cross-check).
      The published k58/59/60 prelim ANATOMY row k-6 exits equal
      N6* at all three k (170, 175, 179) - independent path
      (published model tables vs the closed form).

Usage: python3 rowkminus6_exit.py <repo_root>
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
def D6(k):
    return 4 * k ** 5 + k ** 4 + k ** 3 + k ** 2 + k + 1


def t6_closed(k):
    return Fraction(4 * (k - 6) * (k - 1) ** (k - 1),
                    k ** (k - 5) * D6(k))


def D9(k):
    return 11 * k ** 8 + 2 * sum(k ** i for i in range(8))


def t9_fam(k):
    return Fraction(11 * (k - 9) * (k - 1) ** (k - 1),
                    k ** (k - 8) * D9(k))


def r_of(k, N):
    return Fraction(k ** max(N - 1, 0),
                    (k - 1) ** N * k ** max(1 - N, 0))


def nbad(ncP, ncS, r):
    """Published nbad convention (double-counts the j=0 slot when
    r < t_0): count = #{j: r*ncP[j] < ncS[j]} + [r*ncP[0] <= ncS[0]]."""
    s = [r * ncP[j] - ncS[j] for j in range(len(ncP))]
    return sum(1 for c in s if c < 0) + (1 if s[0] <= 0 else 0)


def N6star_of(k, nmax=900):
    for N in range(1, nmax):
        if (k ** (N + k - 6) * D6(k)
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
CJ = {1: 1, 2: 2, 3: 5, 4: 3, 5: 7, 6: 4, 7: 9, 8: 5, 9: 11}
EJ = {2: 1, 3: 2, 4: 1, 5: 2, 6: 1, 7: 2, 8: 1, 9: 2}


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
    """Staircase-gap family (machine-discovered, j = 3..9):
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


# ------------------------------------------------- main
M = None


def main():
    global M
    if len(sys.argv) != 2:
        print("usage: rowkminus6_exit.py <repo_root>")
        return 2
    repo = sys.argv[1]
    rep = {"kit": "caps-m4row-rowkminus6-exit-20270102",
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
            for i in (k - 6, k - 1):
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
        g3_dom = {6: [], 7: [], 8: [], 9: []}
        g5_rows = {}
        g6_seg = {}
        for k in range(9, 61):
            obj = build_family(M, k)
            a0 = a0_of(k, 10, 400)
            canon = a0 - 2
            bases = sorted({canon, k + 12, canon + 30})
            # ---- G1: t6 law (support, degree, base-free, closed form)
            famP6, famS6 = obj["famP"][k - 6], obj["famS"][k - 6]
            require(all(famP6[j] == 0 for j in range(7, k + 1))
                    and famP6[6] != 0,
                    "G1: deg_a(P_{k-6}) != 6 at k=%d" % k)
            require(all(famS6[j] == 0 for j in range(7, k))
                    and famS6[6] != 0,
                    "G1: deg_a(S_{k-6}) != 6 at k=%d" % k)
            for base in bases:
                ncP, ncS = row_nc(obj, k - 6, base, k, k - 1)
                require(all(ncP[j] > 0 for j in range(7))
                        and all(ncP[j] == 0 and ncS[j] == 0
                                for j in range(7, k)),
                        "G1: support != {0..6} k=%d base=%d" % (k, base))
                require(Fraction(ncS[6], ncP[6]) == t6_closed(k),
                        "G1: t6 != closed form k=%d base=%d" % (k, base))
            g1_rows[k] = {"a0": a0, "canonical_base": canon}
            # ---- G2: B0inc6 chain (k >= 14) / reversal record (k <= 13)
            if k >= 14:
                hi = 1000 if k == 14 else 300
                mb = None
                for base in range(k + 2, hi + 1):
                    ncP, ncS = row_nc(obj, k - 6, base, k, 6)
                    th = [Fraction(ncS[j], ncP[j]) for j in range(7)]
                    if (all(ncP[j] > 0 for j in range(7))
                            and all(th[j] < th[j + 1] for j in range(6))):
                        mb = base
                        break
                require(mb is not None,
                        "G2: no chain base found k=%d" % k)
                top = 1000 if k == 14 else 200
                for base in range(mb, top + 1):
                    ncP, ncS = row_nc(obj, k - 6, base, k, 6)
                    th = [Fraction(ncS[j], ncP[j]) for j in range(7)]
                    require(all(ncP[j] > 0 for j in range(7))
                            and all(th[j] < th[j + 1] for j in range(6)),
                            "G2: chain broken k=%d base=%d" % (k, base))
                g2_b0[k] = mb
            else:
                for base in range(k + 2, 201):
                    ncP, ncS = row_nc(obj, k - 6, base, k, 6)
                    require(all(ncP[j] > 0 for j in range(7)),
                            "G2: support k=%d base=%d" % (k, base))
                    th = [Fraction(ncS[j], ncP[j]) for j in range(7)]
                    require(th[6] < th[5],
                            "G2: reversal broken k=%d base=%d" % (k, base))
            # ---- G3: dominance windows (rows k-6..k-9)
            for j in (6, 7, 8, 9):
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
            # ---- G5/G6: exit law + count-8 census
            n6 = N6star_of(k)
            require(n6 is not None and n6 <= a0 - k,
                    "G5: N6* missing or > NEXP k=%d" % k)
            ncP6, ncS6 = row_nc(obj, k - 6, canon, k, k - 1)
            th6 = [Fraction(ncS6[j], ncP6[j]) for j in range(7)]
            ex = None
            counts = {}
            for N in range(1, n6 + 8):
                nb = nbad(ncP6[:7], ncS6[:7], r_of(k, N))
                if nb == 0 and ex is None:
                    ex = N
                if N < n6 + 2:
                    counts[N] = nb
            if k >= 12:
                require(ex == n6,
                        "G5: exit != N6* k=%d (%s vs %s)" % (k, ex, n6))
                if 12 <= k <= 16:
                    require(max(th6) == th6[0]
                            and r_of(k, n6) > max(th6),
                            "G5: k=%d full-band jump structure fails" % k)
                if k in (17, 18):
                    require(max(th6) == th6[6],
                            "G5: k=%d row max != t6" % k)
            else:
                require(ex == n6 + 1,
                        "G5: k=%d exit != N6*+1" % k)
                require(r_of(k, n6) < max(th6)
                        and r_of(k, n6 + 1) > max(th6)
                        and r_of(k, n6) > th6[6],
                        "G5: k=%d band-crossing structure fails" % k)
            dips = {N: c for N, c in counts.items()
                    if N < (ex or n6) and c != 8}
            if k >= 12:
                require(all(N == n6 - 1 for N in dips),
                        "G5: dip not at N6*-1 k=%d: %s" % (k, dips))
                for N, c in dips.items():
                    rprev = r_of(k, N)
                    if c == 5:
                        require(th6[1] < rprev < th6[2],
                                "G5: count-5 band k=%d" % k)
                    elif c == 4:
                        require(th6[2] < rprev < th6[3],
                                "G5: count-4 band k=%d" % k)
                    elif c == 2:
                        require(th6[4] < rprev < th6[5],
                                "G5: count-2 band k=%d" % k)
                    elif c == 1:
                        require(th6[5] < rprev < th6[6],
                                "G5: count-1 band k=%d" % k)
                    elif c == 6:
                        require(th6[0] < rprev < th6[1],
                                "G5: count-6 band k=%d" % k)
                    else:
                        require(False,
                                "G5: unexpected dip count k=%d: %s"
                                % (k, dips))
            g5_rows[k] = {"a0": a0, "canonical_base": canon,
                          "N6star": n6, "exit": ex,
                          "exit_law": ("N6*" if ex == n6 else "N6*+1"),
                          "dips": {str(N): c for N, c in
                                   sorted(dips.items())},
                          "theorem_instance": bool(
                              k >= 14 and canon >= g2_b0.get(k, 10 ** 9))}
            # ---- G7 (per-k): family law j=9 (k >= 10)
            if k >= 10:
                famP9 = obj["famP"][k - 9]
                require(famP9[9] != 0
                        and all(famP9[x] == 0
                                for x in range(10, k + 1)),
                        "G7: deg_a(row k-9) != 9 at k=%d" % k)
                for base in bases:
                    ncP, ncS = row_nc(obj, k - 9, base, k, 9)
                    require(ncP[9] > 0,
                            "G7: support k=%d j=9 base=%d" % (k, base))
                    require(Fraction(ncS[9], ncP[9]) == t9_fam(k),
                            "G7: t9_fam != engine k=%d base=%d"
                            % (k, base))
            # ---- G6 (per-k): segment [N6*, N5*) + staircase
            n5, n4 = N5star_of(k), N4star_of(k)
            n3, n2 = N3_of(k), N2_of(k)
            nexp = a0 - k
            require(n6 <= n5 <= n4 <= n3 <= n2 <= nexp,
                    "G6: staircase broken k=%d" % k)
            if k >= 12:
                ncs = {}
                for row, nder in ((k - 1, 1), (k - 2, 2), (k - 3, 3),
                                  (k - 4, 4), (k - 5, 5)):
                    ncs[row] = row_nc(obj, row, canon, k, nder)
                segexc = []
                for N in range(n6, n5):
                    fs = {}
                    for row, (p, s_) in ncs.items():
                        nb = nbad(p, s_, r_of(k, N))
                        if nb:
                            fs[row] = nb
                    expect = {k - 1: 3, k - 2: 4, k - 3: 5,
                              k - 4: 6, k - 5: 7}
                    if fs != expect:
                        # only allowed exception: row k-5 dip at N5*-1
                        require(N == n5 - 1
                                and fs[k - 5] in (3, 4)
                                and all(fs[r] == expect[r]
                                        for r in (k - 1, k - 2, k - 3,
                                                  k - 4)),
                                "G6: segment violation k=%d N=%d: %s"
                                % (k, N, fs))
                        p5, s5 = ncs[k - 5]
                        th5 = [Fraction(s5[j], p5[j]) for j in range(6)]
                        if fs[k - 5] == 4:
                            require(th5[1] < r_of(k, N) < th5[2],
                                    "G6: row k-5 dip band k=%d" % k)
                        else:
                            require(th5[2] < r_of(k, N) < th5[3],
                                    "G6: row k-5 dip band k=%d" % k)
                        segexc.append(N)
                g6_seg[k] = {"segment": "[N6*,N5*)",
                             "exception_N": segexc}
        # finalize summaries
        require(g2_b0[14] == 738 and g2_b0[15] == 154
                and g2_b0[21] == 47 and g2_b0[24] == 47
                and g2_b0[60] == 108,
                "G2: B0inc6 table drift")
        rep["g2_b0inc6"] = {
            "checks": CHECKS["n"],
            "law": "t_0 < ... < t_6 from B0inc6(k) upward "
                   "(k = 14..60; verified through B = 200 for "
                   "k >= 15 and B = 1000 for k = 14); table spike "
                   "738 at k=14 (the chain heals step by step from "
                   "the top as B grows), minimum plateau 47 at "
                   "k = 21..24; k = 9..13 have no chain base "
                   "(t_6 < t_5 at every recorded base k+2..200, "
                   "the j=6 reversal window)",
            "B0inc6": {str(k): g2_b0[k] for k in sorted(g2_b0)},
            "canonical_ge_B0inc6_from": 19,
            "status": "PASS"}
        require(g3_dom[6] == [9, 10, 11, 12, 13],
                "G3: t6>t5 window drift: %s" % g3_dom[6])
        require(g3_dom[7] == [9, 10, 11, 12, 13, 14, 15, 16],
                "G3: t7>t6 window drift: %s" % g3_dom[7])
        require(g3_dom[8] == [9, 10, 11, 12, 13, 14, 15, 16, 17, 18],
                "G3: t8>t7 window drift: %s" % g3_dom[8])
        require(g3_dom[9] == [10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20],
                "G3: t9>t8 window drift: %s" % g3_dom[9])
        rep["g3_dominance"] = {
            "checks": CHECKS["n"],
            "law": "row k-j top dominance t_j > t_{j-1} holds on the "
                   "kit frame k = 9..60 exactly from k = 14 (j=6), "
                   "17 (j=7), 19 (j=8), 21 (j=9); sign consistent "
                   "across the two recorded bases at every k "
                   "(base-free evidence; hand proof open).  "
                   "Shift-law table with K8505/K8507/K8518: "
                   "j=3..9 -> 6, 9, 12, 14, 17, 19, 21 (steps "
                   "+3, +3, +2, +3, +2, +2)",
            "reversal_ks": {str(j): g3_dom[j] for j in g3_dom},
            "status": "PASS"}
        expected_dips = {37: 5, 40: 2, 50: 4, 59: 1, 60: 6}
        got_dips = {k: list(g5_rows[k]["dips"].values())[0]
                    for k in range(12, 61) if g5_rows[k]["dips"]}
        require(got_dips == expected_dips,
                "G5: count-8 dip census drift: %s" % got_dips)
        require(all(int(N) == g5_rows[k]["N6star"] - 1
                    for k in got_dips
                    for N in g5_rows[k]["dips"]),
                "G5: dip not at N6*-1")
        rep["g5_exit_law"] = {
            "checks": CHECKS["n"],
            "law": "canonical bases: exit == N6* for all k = 12..60 "
                   "(49/49; k = 19..60 theorem instances, k = 12..18 "
                   "model facts - k=12..16 row max t_0 with full-band "
                   "jump, k=17,18 row max t_6 but canonical < B0inc6); "
                   "k = 9, 10, 11: exit = N6*+1 (r crosses t6 inside "
                   "the band, clears the row max one step later).  "
                   "count-8 census: dips exactly {37: (N6*-1, 5), "
                   "40: (.,2), 50: (.,4), 59: (.,1), 60: (.,6)}, all "
                   "single last-step, five DIFFERENT depths, "
                   "k=59,60 consecutive; count 5 <=> r in (t_1,t_2), "
                   "4 <=> (t_2,t_3), 2 <=> (t_4,t_5), 1 <=> (t_5,t_6), "
                   "6 <=> (t_0,t_1)",
            "per_k": {str(k): g5_rows[k] for k in sorted(g5_rows)},
            "status": "PASS"}
        seg_exc = {k: g6_seg[k]["exception_N"]
                   for k in g6_seg if g6_seg[k]["exception_N"]}
        require(sorted(seg_exc) == [31, 35, 44, 51, 59]
               and all(seg_exc[k] == [N5star_of(k) - 1]
                        for k in seg_exc),
               "G6: segment exception set drift: %s" % seg_exc)
        rep["g6_segments"] = {
            "checks": CHECKS["n"],
            "law": "[N6*, N5*) = {k-1:3, k-2:4, k-3:5, k-4:6, k-5:7} "
                   "at all k = 12..60 except the PUBLISHED row k-5 dip "
                   "points N = N5*-1 at k = 31, 35, 44, 51, 59 "
                   "(the K8518 dips land inside the new segment; "
                   "row k-5 has count 4/3/4/3/4 there, band "
                   "membership re-verified); NO new exceptions.  "
                   "6-row staircase N6* <= N5* <= N4* <= N3 <= N2 <= "
                   "NEXP at every k = 9..60",
            "exception_ks": sorted(seg_exc),
            "status": "PASS"}
        rep["g1_t6_law"] = {
            "checks": CHECKS["n"],
            "law": "t_{k-6,6} = 4(k-6)(k-1)^{k-1} / (k^{k-5} D6(k)), "
                   "D6 = 4k^5+k^4+k^3+k^2+k+1: base-free, support "
                   "{0..6}, degree 6, ncP[0..6] > 0, verified "
                   "k = 9..60 at three bases per k against the "
                   "engine (the j=6 member of the K8519 family law, "
                   "independently re-verified)",
            "per_k": {str(k): g1_rows[k] for k in sorted(g1_rows)},
            "status": "PASS"}

        # ---- G4: no-tie machine echo
        ties = 0
        for k in range(9, 61):
            L = k ** (k - 5) * D6(k)
            R = 4 * (k - 6) * (k - 1) ** k
            for N in range(1, 301):
                if L == R:
                    ties += 1
                L *= k
                R *= (k - 1)
        require(ties == 0, "G4: tie found in sweep (%d)" % ties)
        rep["g4_notie"] = {
            "checks": CHECKS["n"], "sweep_ties": ties,
            "law": "k^{N+k-6} D6(k) = 4(k-6)(k-1)^{N+k-1} has no "
                   "solutions on k = 9..60 x N = 1..300 (machine "
                   "echo); hand proof for all k >= 9, N >= 1 in "
                   "README (D4''': gcd(k, k-1) = 1 forces "
                   "k^{N+k-6} | 4(k-6), but k^{N+k-6} >= k^2 > "
                   "4(k-6) since k^2 - 4k + 24 > 0 - contradiction)",
            "status": "PASS"}

        # ---- G7 (global): j=9 family + Delta_9 identity
        d9 = delta_poly(9)
        require(d9 == [-80, 29, 18, 18, 18, 18, 18, 18, 54],
                "G7: Delta_9 coefficient drift: %s" % d9)
        require(d9 == delta_fam_poly(9),
                "G7: Delta_9 != staircase-gap family form")
        require(delta_poly(6) == delta_fam_poly(6),
                "G7: Delta_6 != staircase-gap family form")
        for k in range(10, 201):
            require(poly_eval(d9, k) > 0,
                    "G7: Delta_9 not positive at k=%d" % k)
        rep["g7_family_j9"] = {
            "checks": CHECKS["n"],
            "law": "family law j=9: c_9=11, e_9=2 (odd-j pattern), "
                   "t_{k-9,9} = 11(k-9)(k-1)^{k-1}/(k^{k-8} D9(k)), "
                   "D9 = 11k^8+2(k^7+...+1), OUT-OF-SAMPLE prediction "
                   "of the K8519 c/e pattern, verified against the "
                   "engine on the full slot domain k = 10..60 "
                   "(three bases per k, first fit at k = 10); "
                   "Delta_9 = 5(k-7)D9 - 11k(k-9)D8 EQUALS the "
                   "staircase-gap family 54k^8 + 18(k^7+...+k^2) + "
                   "29k - 80 (exact polynomial identity), positive "
                   "on k = 10..200, hand-positive for all k >= 2 "
                   "(K8519 component 5 covers j = 9); Delta_6 "
                   "identity re-verified",
            "delta9_ascending": d9,
            "status": "PASS"}

        # ---- H9: published anatomy cross-check (k = 58, 59, 60)
        for k in (58, 59, 60):
            pub = json.loads((Path(repo) / (PRELIM % k)).read_text())
            anx = pub["k%d_prelim" % k]["anatomy"]["exits"][str(k - 6)]
            require(anx == g5_rows[k]["N6star"],
                    "H9: k=%d published anatomy exit %s != N6* %s"
                    % (k, anx, g5_rows[k]["N6star"]))
        rep["h9_anatomy_xcheck"] = {
            "checks": CHECKS["n"],
            "law": "published k58/59/60 prelim ANATOMY row k-6 exits "
                   "equal N6* at all three k (170, 175, 179); "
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
            t6_closed(30) == Fraction(4 * 24 * 29 ** 29,
                                       30 ** 25 * (D6(30) + 1)),
            "G8: D6 tamper"), "D6+1")
        expect_fail(lambda: require(
            all(k ** (N + k - 7) * D6(k) > 4 * (k - 6)
                * (k - 1) ** (N + k - 1)
                for N in range(1, N6star_of(30) + 1)),
            "G8: N6star tamper"), "N6* exponent")
        expect_fail(lambda: require(
            CJ[9] == 12, "G8: c9 tamper"), "c9")
        expect_fail(lambda: require(
            got_dips == {37: 5, 40: 2, 50: 4, 59: 1, 60: 5},
            "G8: dip tamper"), "dip table")
        expect_fail(lambda: require(
            sorted(seg_exc) == [31, 35, 44],
            "G8: segment tamper"), "segments")
        expect_fail(lambda: require(
            g3_dom[8] == [9, 10], "G8: window tamper"), "dom window")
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
