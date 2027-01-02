#!/usr/bin/env python3
"""caps-m4row-rowkminus5-exit (2027-01-02, 0930z fast lane)

Stage-2 kit for the FIFTH-LAST en_scan row (family row k-5) of the
caps m4 threshold program: the t5 CLOSED FORM, the EXIT LAW and
canonical census, plus the TOP-THRESHOLD FAMILY LAW for rows
k-j (j = 1..8).

Theorem chain (hand proofs in README.md; this kit machine-verifies
on recorded grids, fail-closed):

  F1 (t5 closed form, machine-derived + verified).
      t_{k-5,5} = 7(k-5)(k-1)^{k-1} / (k^{k-4} * A5(k)),
      A5(k) = 7k^4 + 2k^3 + 2k^2 + 2k + 2,
      base-free, verified k = 9..60 at three bases per k against
      the published T35-EXACT engine (support {0..5}, degree 5,
      ncP[0..5] > 0).  Derived by exact rational-function fit of
      u5(k) = t5 * k^{k-3}/(k-1)^{k-1} = 7k(k-5)/A5(k) on 52
      points; the Lemma-E hand derivation (fifth lead
      coefficient) stays open.
  F2 (increasing chain, B0inc5 table).
      For every k = 12..60 there is a minimal base B0inc5(k)
      with t_0 < t_1 < t_2 < t_3 < t_4 < t_5 for all
      B >= B0inc5(k) (table recorded; verified through B = 200).
      k = 9..11 have NO chain base: t_5 < t_4 there at every
      recorded base (base-free reversal, the k-5 row analogue of
      the K8507 D3' window, one row deeper).
  F3 (dominance windows, shift law).
      Row k-j top dominance t_j > t_{j-1} holds on the kit frame
      k = 9..60 exactly from k = 12 (j=5), 14 (j=6), 17 (j=7);
      sign consistent across the two recorded bases at every k.
      With K8505 (j=3: k>=6) and K8507 D3' (j=4: k>=9) the
      shift-law table reads 6, 9, 12, 14, 17 (the j=6 step is
      +2, not +3).
  F4 (no-tie, hand proof D4'' + machine echo).
      k^{N+k-5} * A5(k) = 7(k-5)(k-1)^{N+k-1} has no integer
      solutions for k >= 9, N >= 1.  Hand proof (README D4''):
      gcd(k, k-1) = 1 forces k^{N+k-5} | 7(k-5), but
      k^{N+k-5} >= k^2 > 7(k-5) since k^2 - 7k + 35 > 0 -
      contradiction.  Machine echo: zero solutions on
      k = 9..60 x N = 1..300.
  F5 (exit law).
      Under the chain (k >= 12, B >= B0inc5(k)), row k-5 fails
      exactly on N < N5*(k),
        N5*(k) = min{N >= 1: k^{N+k-5} A5(k)
                            > 7(k-5)(k-1)^{N+k-1}}
      (base-free; monotone comparison + D4'').  At the canonical
      bases (B = a0(k)-2): exit == N5* for ALL k = 11..60
      (k = 16..60 are theorem instances, canonical >= B0inc5;
      k = 11..15 are recorded model facts; at k = 11 the row max
      is t_0 and r(N5*) jumps past the whole band).  At
      k = 9, 10 the exit is N5*+1 (r crosses t5 at N5* inside
      the band and clears the row max t_0 one step later).
  F6 (count-7 census).
      At the canonical bases the failing range has count exactly
      7 for all k = 12..60 EXCEPT single LAST-STEP dips at
      N = N5*-1: k = 31 (count 4), 35 (3), 44 (4), 51 (3),
      59 (4) - machine-verified band membership
      count 4 <=> r in (t_1, t_2), count 3 <=> r in (t_2, t_3).
  F7 (segments + 5-row staircase).
      At the canonical bases, k = 12..60: on [N5*, N4*) the
      failing set is {k-1: 3, k-2: 4, k-3: 5, k-4: 6} except the
      row k-4 dip points N = N4*-1 at k = 24, 28 (PUBLISHED
      K8508 dips) and k = 52, 58 (NEW instances of the same
      phenomenon, r(N4*-1) in (t_2, t_3) of row k-4), where
      row k-4 has count 2.  The 5-row staircase
      N5* <= N4* <= N3 <= N2 <= NEXP holds at every k = 12..60
      (the new step t_{k-5,5} < t_{k-4,4} is hand-proved:
      20k^4 + 10k^3 + 10k^2 + 17k - 24 > 0 for all k >= 1).
  F8 (top-threshold family law, j = 1..8).
      t_{k-j,j} = c_j (k-j) (k-1)^{k-1} / (k^{k-j+1} D_j(k)),
      D_j(k) = c_j k^{j-1} + e_j (k^{j-2} + ... + k + 1),
      c_j = j+2 (j odd), (j+2)/2 (j even);  e_j = 2 (j odd),
      1 (j even).  j = 2..5 reproduce the PUBLISHED closed forms
      (K8501/K8505/K8507/F1) exactly; j = 6, 7, 8 were obtained
      as OUT-OF-SAMPLE PREDICTIONS of the c/e pattern and are
      verified against the engine on the full slot domain
      k = j+1..60 (three bases per k for k >= 9).  The
      adjacent-row staircase polynomials Delta_j(k) =
      c_{j-1}(k-j+1) D_j - c_j k (k-j) D_{j-1} are recorded for
      j = 2..8, positive on k = j+1..200, and follow the
      staircase-gap family Delta_j = [j(j+3)/2] k^{j-1}
      + 2j (k^{j-2}+...+k^2) + (3j+2) k - (j^2-1)
      (j = 3..8; j = 2: 3k-1), hand-positive for all k >= 2.
  F9 (published-data cross-check).
      The published k58/59/60 prelim kit row k-5 exits equal N5*
      (k = 58, 60) and N5*-1 (k = 59, where the published
      last-count-7 convention lands on the dip point
      {175: 4} of F6).

Usage: python3 rowkminus5_exit.py <repo_root>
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
                    "R%dp: non-integer (s+1)-coefficient at a=%d" % (k - 1, a))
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
def A5(k):
    return 7 * k ** 4 + 2 * k ** 3 + 2 * k ** 2 + 2 * k + 2


def t5_closed(k):
    return Fraction(7 * (k - 5) * (k - 1) ** (k - 1),
                    k ** (k - 4) * A5(k))


def r_of(k, N):
    return Fraction(k ** max(N - 1, 0),
                    (k - 1) ** N * k ** max(1 - N, 0))


def nbad(ncP, ncS, r):
    """Published nbad convention (double-counts the j=0 slot when
    r < t_0): count = #{j: r*ncP[j] < ncS[j]} + [r*ncP[0] <= ncS[0]]."""
    s = [r * ncP[j] - ncS[j] for j in range(len(ncP))]
    return sum(1 for c in s if c < 0) + (1 if s[0] <= 0 else 0)


def N5star_of(k, nmax=900):
    for N in range(1, nmax):
        if k ** (N + k - 5) * A5(k) > 7 * (k - 5) * (k - 1) ** (N + k - 1):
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
            first = A
            break
    require(first is not None, "a0: no flip in window for k=%d" % k)
    return first


# ------------------------------------------------- family law (j = 1..8)
CJ = {1: 1, 2: 2, 3: 5, 4: 3, 5: 7, 6: 4, 7: 9, 8: 5}
EJ = {2: 1, 3: 2, 4: 1, 5: 2, 6: 1, 7: 2, 8: 1}


def Dfam(k, j):
    return (CJ[j] * k ** (j - 1)
            + EJ.get(j, 0) * sum(k ** i for i in range(j - 1)))


def t_fam(k, j):
    """Family top threshold t_{k-j,j}; j=1 gives mu_k exactly."""
    return Fraction(CJ[j] * (k - j) * (k - 1) ** (k - 1),
                    k ** (k - j + 1) * Dfam(k, j))


def t2_pub(k):
    return Fraction(2 * (k - 2) * (k - 1) ** (k - 1),
                    (2 * k + 1) * k ** (k - 1))


def t3_pub(k):
    return Fraction(5 * (k - 1) ** (k - 1) * (k - 3),
                    k ** (k - 2) * (5 * k * k + 2 * k + 2))


def t4_pub(k):
    return Fraction(3 * (k - 1) ** (k - 1) * (k - 4),
                    k ** (k - 3) * (3 * k ** 3 + k * k + k + 1))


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


def poly_eval(p, x):
    r = Fraction(0)
    for c in reversed(p):
        r = r * x + c
    return r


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
    """Staircase-gap family (machine-discovered, j = 3..8):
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
        print("usage: rowkminus5_exit.py <repo_root>")
        return 2
    repo = sys.argv[1]
    rep = {"kit": "caps-m4row-rowkminus5-exit-20270102",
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
            for i in (k - 5, k - 1):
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
        g3_dom = {5: [], 6: [], 7: []}
        g5_rows = {}
        g6_seg = {}
        g7_fam = {}
        fam_dom = {6: None, 7: None, 8: None}
        # sub-9 domain scan for the family law (j = 6, 7, 8)
        for j in (6, 7, 8):
            for k in range(j + 1, 9):
                obj = build_family(M, k)
                require(k - j >= 1, "domain scan row")
                famPj = obj["famP"][k - j]
                require(famPj[j] != 0
                        and all(famPj[x] == 0
                                for x in range(j + 1, k + 1)),
                        "G7: sub-9 degree k=%d j=%d" % (k, j))
                ncP, ncS = row_nc(obj, k - j, k + 12, k, j)
                require(ncP[j] > 0,
                        "G7: sub-9 support k=%d j=%d" % (k, j))
                require(Fraction(ncS[j], ncP[j]) == t_fam(k, j),
                        "G7: sub-9 t_fam(%d) != engine k=%d" % (j, k))
                if fam_dom[j] is None:
                    fam_dom[j] = k
        for k in range(9, 61):
            obj = build_family(M, k)
            a0 = a0_of(k, 10, 400)
            canon = a0 - 2
            bases = sorted({canon, k + 12, canon + 30})
            # ---- G1: t5 law (support, degree, base-free, closed form)
            famP5, famS5 = obj["famP"][k - 5], obj["famS"][k - 5]
            require(all(famP5[j] == 0 for j in range(6, k + 1))
                    and famP5[5] != 0,
                    "G1: deg_a(P_{k-5}) != 5 at k=%d" % k)
            require(all(famS5[j] == 0 for j in range(6, k))
                    and famS5[5] != 0,
                    "G1: deg_a(S_{k-5}) != 5 at k=%d" % k)
            for base in bases:
                ncP, ncS = row_nc(obj, k - 5, base, k, k - 1)
                require(all(ncP[j] > 0 for j in range(6))
                        and all(ncP[j] == 0 and ncS[j] == 0
                                for j in range(6, k)),
                        "G1: support != {0..5} k=%d base=%d" % (k, base))
                require(Fraction(ncS[5], ncP[5]) == t5_closed(k),
                        "G1: t5 != closed form k=%d base=%d" % (k, base))
            g1_rows[k] = {"a0": a0, "canonical_base": canon}
            # ---- G2: B0inc5 chain (k >= 12) / reversal record (k <= 11)
            if k >= 12:
                mb = None
                for base in range(k + 2, 301):
                    ncP, ncS = row_nc(obj, k - 5, base, k, 5)
                    th = [Fraction(ncS[j], ncP[j]) for j in range(6)]
                    if (all(ncP[j] > 0 for j in range(6))
                            and all(th[j] < th[j + 1] for j in range(5))):
                        mb = base
                        break
                require(mb is not None,
                        "G2: no chain base found k=%d" % k)
                for base in range(mb, 201):
                    ncP, ncS = row_nc(obj, k - 5, base, k, 5)
                    th = [Fraction(ncS[j], ncP[j]) for j in range(6)]
                    require(all(ncP[j] > 0 for j in range(6))
                            and all(th[j] < th[j + 1] for j in range(5)),
                            "G2: chain broken k=%d base=%d" % (k, base))
                g2_b0[k] = mb
            else:
                for base in range(k + 2, 201):
                    ncP, ncS = row_nc(obj, k - 5, base, k, 5)
                    require(all(ncP[j] > 0 for j in range(6)),
                            "G2: support k=%d base=%d" % (k, base))
                    th = [Fraction(ncS[j], ncP[j]) for j in range(6)]
                    require(th[5] < th[4],
                            "G2: reversal broken k=%d base=%d" % (k, base))
            # ---- G3: dominance windows (rows k-5, k-6, k-7)
            for j in (5, 6, 7):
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
            # ---- G5/G6: exit law + count-7 census
            n5 = N5star_of(k)
            require(n5 is not None and n5 <= a0 - k,
                    "G5: N5* missing or > NEXP k=%d" % k)
            ncP5, ncS5 = row_nc(obj, k - 5, canon, k, k - 1)
            th5 = [Fraction(ncS5[j], ncP5[j]) for j in range(6)]
            ex = None
            counts = {}
            for N in range(1, n5 + 8):
                nb = nbad(ncP5[:6], ncS5[:6], r_of(k, N))
                if nb == 0 and ex is None:
                    ex = N
                if N < n5 + 2:
                    counts[N] = nb
            if k >= 12:
                require(ex == n5,
                        "G5: exit != N5* k=%d (%s vs %s)" % (k, ex, n5))
            elif k == 11:
                require(ex == n5, "G5: k=11 exit != N5*")
                require(r_of(k, n5 - 1) < th5[5]
                        and r_of(k, n5) > max(th5),
                        "G5: k=11 full-band jump fails")
            else:
                require(ex == n5 + 1,
                        "G5: k=%d exit != N5*+1" % k)
                require(r_of(k, n5) < max(th5)
                        and r_of(k, n5 + 1) > max(th5)
                        and r_of(k, n5) > th5[5],
                        "G5: k=%d band-crossing structure fails" % k)
            dips = {N: c for N, c in counts.items()
                    if N < (ex or n5) and c != 7}
            if k >= 12:
                require(all(N == n5 - 1 for N in dips),
                        "G5: dip not at N5*-1 k=%d: %s" % (k, dips))
                for N, c in dips.items():
                    rprev = r_of(k, N)
                    if c == 4:
                        require(th5[1] < rprev < th5[2],
                                "G5: count-4 band k=%d" % k)
                    elif c == 3:
                        require(th5[2] < rprev < th5[3],
                                "G5: count-3 band k=%d" % k)
                    else:
                        require(False,
                                "G5: unexpected dip count k=%d: %s"
                                % (k, dips))
            g5_rows[k] = {"a0": a0, "canonical_base": canon,
                          "N5star": n5, "exit": ex,
                          "exit_law": ("N5*" if ex == n5 else "N5*+1"),
                          "dips": {str(N): c for N, c in
                                   sorted(dips.items())},
                          "theorem_instance": bool(
                              k >= 12 and canon >= g2_b0.get(k, 10 ** 9))}
            # ---- G7 (per-k): family law j = 1..8
            for j in (2, 3, 4, 5, 6, 7, 8):
                if k - j < 1:
                    continue
                famPj = obj["famP"][k - j]
                require(famPj[j] != 0
                        and all(famPj[x] == 0
                                for x in range(j + 1, k + 1)),
                        "G7: deg_a(row k-%d) != %d at k=%d" % (j, j, k))
                for base in (bases if j >= 6 else (k + 12,)):
                    ncP, ncS = row_nc(obj, k - j, base, k, j)
                    require(ncP[j] > 0,
                            "G7: support k=%d j=%d base=%d" % (k, j, base))
                    require(Fraction(ncS[j], ncP[j]) == t_fam(k, j),
                            "G7: t_fam(%d) != engine k=%d base=%d"
                            % (j, k, base))
            require(t_fam(k, 2) == t2_pub(k)
                    and t_fam(k, 3) == t3_pub(k)
                    and t_fam(k, 4) == t4_pub(k)
                    and t_fam(k, 5) == t5_closed(k),
                    "G7: family != published forms k=%d" % k)
            require(t_fam(k, 1) == Fraction((k - 1) ** k, k ** k),
                    "G7: t_fam(1) != mu_k k=%d" % k)
            g7_fam[k] = {"verified_j": [j for j in range(2, 9)
                                        if k - j >= 1]}
            for j in (6, 7, 8):
                if fam_dom[j] is None and k - j >= 1:
                    fam_dom[j] = k
            # ---- G6 (per-k): segment [N5*, N4*) + staircase
            n4, n3, n2 = N4star_of(k), N3_of(k), N2_of(k)
            nexp = a0 - k
            require(n5 <= n4 <= n3 <= n2 <= nexp,
                    "G6: staircase broken k=%d" % k)
            if k >= 12:
                ncs = {}
                for row, nder in ((k - 1, 1), (k - 2, 2),
                                   (k - 3, 3), (k - 4, 4)):
                    ncs[row] = row_nc(obj, row, canon, k, nder)
                segexc = []
                for N in range(n5, n4):
                    fs = {}
                    for row, (p, s_) in ncs.items():
                        nb = nbad(p, s_, r_of(k, N))
                        if nb:
                            fs[row] = nb
                    expect = {k - 1: 3, k - 2: 4, k - 3: 5, k - 4: 6}
                    if fs != expect:
                        # only allowed exception: row k-4 dip at N4*-1
                        require(N == n4 - 1 and fs[k - 4] == 2
                                and all(fs[r] == expect[r]
                                        for r in (k - 1, k - 2, k - 3)),
                                "G6: segment violation k=%d N=%d: %s"
                                % (k, N, fs))
                        p4, s4 = ncs[k - 4]
                        th4 = [Fraction(s4[j], p4[j]) for j in range(5)]
                        require(th4[2] < r_of(k, N) < th4[3],
                                "G6: row k-4 dip band k=%d" % k)
                        segexc.append(N)
                g6_seg[k] = {"segment": "[N5*,N4*)",
                             "exception_N": segexc}
        # finalize summaries
        require(g2_b0[12] == 161 and g2_b0[18] == 20,
                "G2: B0inc5 table drift")
        rep["g2_b0inc5"] = {
            "checks": CHECKS["n"],
            "law": "t_0 < ... < t_5 from B0inc5(k) upward "
                   "(k = 12..60, verified through B = 200); "
                   "k = 9..11 have no chain base (t_5 < t_4 at every "
                   "recorded base, one-row-deeper analogue of the "
                   "K8507 D3' reversal window)",
            "B0inc5": {str(k): g2_b0[k] for k in sorted(g2_b0)},
            "canonical_ge_B0inc5_from": 16,
            "status": "PASS"}
        require(g3_dom[5] == [9, 10, 11],
                "G3: t5>t4 window drift: %s" % g3_dom[5])
        require(g3_dom[6] == [9, 10, 11, 12, 13],
                "G3: t6>t5 window drift: %s" % g3_dom[6])
        require(g3_dom[7] == [9, 10, 11, 12, 13, 14, 15, 16],
                "G3: t7>t6 window drift: %s" % g3_dom[7])
        rep["g3_dominance"] = {
            "checks": CHECKS["n"],
            "law": "row k-j top dominance t_j > t_{j-1} holds on the "
                   "kit frame k = 9..60 exactly from k = 12 (j=5), "
                   "14 (j=6), 17 (j=7); sign consistent across the "
                   "two recorded bases at every k (base-free "
                   "evidence; Wronskian-style hand proof open).  "
                   "Shift-law table with K8505/K8507: j=3: k>=6, "
                   "j=4: k>=9, j=5: k>=12, j=6: k>=14, j=7: k>=17 "
                   "(the j=6 step is +2, not +3)",
            "reversal_ks": {"5": g3_dom[5], "6": g3_dom[6],
                            "7": g3_dom[7]},
            "status": "PASS"}
        expected_dips = {31: 4, 35: 3, 44: 4, 51: 3, 59: 4}
        got_dips = {k: list(g5_rows[k]["dips"].values())[0]
                    for k in range(12, 61) if g5_rows[k]["dips"]}
        require(got_dips == expected_dips,
                "G5: count-7 dip census drift: %s" % got_dips)
        require(all(int(N) == g5_rows[k]["N5star"] - 1
                    for k in got_dips
                    for N in g5_rows[k]["dips"]),
                "G5: dip not at N5*-1")
        rep["g5_exit_law"] = {
            "checks": CHECKS["n"],
            "law": "canonical bases: exit == N5* for all k = 11..60 "
                   "(50/50; k = 16..60 theorem instances, k = 11..15 "
                   "model facts; at k = 11 the row max is t_0 and "
                   "r(N5*) jumps the whole band); k = 9, 10: exit = "
                   "N5*+1 (r crosses t5 inside the band, clears the "
                   "row max one step later).  count-7 census: dips "
                   "exactly {31: (N5*-1, 4), 35: (.,3), 44: (.,4), "
                   "51: (.,3), 59: (.,4)}, all single last-step, "
                   "count 4 <=> r in (t_1,t_2), count 3 <=> r in "
                   "(t_2,t_3)",
            "per_k": {str(k): g5_rows[k] for k in sorted(g5_rows)},
            "status": "PASS"}
        seg_exc_ks = sorted(k for k in g6_seg if g6_seg[k]["exception_N"])
        require(seg_exc_ks == [24, 28, 52, 58],
                 "G6: segment exception set drift: %s" % seg_exc_ks)
        rep["g6_segments"] = {
            "checks": CHECKS["n"],
            "law": "[N5*, N4*) = {k-1:3, k-2:4, k-3:5, k-4:6} at all "
                   "k = 12..60 except the row k-4 dip points "
                   "N = N4*-1 at k = 24, 28 (published K8508 dips) "
                   "and k = 52, 58 (new instances, r(N4*-1) in "
                   "(t_2,t_3) of row k-4); 5-row staircase "
                   "N5* <= N4* <= N3 <= N2 <= NEXP at every "
                   "k = 12..60",
            "exception_ks": seg_exc_ks,
            "status": "PASS"}
        rep["g1_t5_law"] = {
            "checks": CHECKS["n"],
            "law": "t_{k-5,5} = 7(k-5)(k-1)^{k-1} / (k^{k-4} A5(k)), "
                   "A5 = 7k^4+2k^3+2k^2+2k+2: base-free, support "
                   "{0..5}, degree 5, ncP[0..5] > 0, verified k = 9..60 "
                   "at three bases per k against the engine "
                   "(machine-derived by 52-point exact rational fit; "
                   "Lemma-E hand derivation open)",
            "per_k": {str(k): g1_rows[k] for k in sorted(g1_rows)},
            "status": "PASS"}

        # ---- G4: no-tie machine echo (sweep + integer bounds)
        ties = 0
        for k in range(9, 61):
            L = k ** (k - 4) * A5(k)
            R = 7 * (k - 5) * (k - 1) ** k
            for N in range(1, 301):
                if L == R:
                    ties += 1
                L *= k
                R *= (k - 1)
            require(ties == 0, "G4: tie found in sweep (%d)" % ties)
        rep["g4_notie"] = {
            "checks": CHECKS["n"], "sweep_ties": ties,
            "law": "k^{N+k-5} A5(k) = 7(k-5)(k-1)^{N+k-1} has no "
                   "solutions on k = 9..60 x N = 1..300 (machine "
                   "echo); hand proof for all k >= 9, N >= 1 in "
                   "README (D4'': gcd(k, k-1) = 1 forces "
                   "k^{N+k-5} | 7(k-5), but k^{N+k-5} >= k^2 > "
                   "7(k-5) since k^2 - 7k + 35 > 0 - contradiction)",
            "status": "PASS"}

        # ---- G7 (global): family law summary + staircase polys
        require(fam_dom == {6: 7, 7: 8, 8: 9},
                "G7: family domain drift: %s" % fam_dom)
        deltas = {}
        for j in range(2, 9):
            d = delta_poly(j)
            deltas[str(j)] = d
            for k in range(j + 1, 201):
                require(poly_eval(d, k) > 0,
                        "G7: Delta_%d not positive at k=%d" % (j, k))
        require(deltas["5"] == [-24, 17, 10, 10, 20],
                "G7: Delta_5 != hand-proved polynomial")
        require(deltas["2"] == [-1, 3],
                "G7: Delta_2 != 3k-1")
        for j in range(2, 9):
            require(deltas[str(j)] == delta_fam_poly(j),
                    "G7: Delta_%d != staircase-gap family form" % j)
        rep["g7_family"] = {
            "checks": CHECKS["n"],
            "law": "top-threshold family law j = 1..8: t_{k-j,j} = "
                   "c_j (k-j) (k-1)^{k-1} / (k^{k-j+1} D_j(k)), "
                   "D_j = c_j k^{j-1} + e_j (k^{j-2}+...+1), "
                   "(c_j, e_j) = (1,-),(2,1),(5,2),(3,1),(7,2),(4,1),"
                   "(9,2),(5,1); j=2..5 equal the PUBLISHED closed "
                   "forms exactly; j=6,7,8 were OUT-OF-SAMPLE "
                   "PREDICTIONS of the c/e pattern, verified against "
                   "the engine on the full slot domain k = j+1..60 "
                   "(three bases per k for k >= 9); adjacent-row "
                   "staircase polynomials Delta_j positive on "
                   "k = j+1..200 AND follow the staircase-gap family "
                   "Delta_j = [j(j+3)/2]k^{j-1} + 2j(k^{j-2}+...+k^2)"
                   " + (3j+2)k - (j^2-1) for j = 3..8 (j=2: 3k-1), "
                   "hand-positive for all k >= 2 (leading term vs "
                   "constant: j(j+3)/2 * k^2 > j^2-1)",
            "support_domains": {str(j): fam_dom[j] for j in fam_dom},
            "delta_polys_ascending": deltas,
            "status": "PASS"}

        # ---- F9: published prelim cross-check (k = 58, 59, 60)
        for k in (58, 59, 60):
            pub = json.loads((Path(repo) / (PRELIM % k)).read_text())
            rm = pub["k%d_prelim" % k]["rows_k_minus_1_to_k_minus_5"]
            pub_exit = rm[str(k - 5)]["exit"]
            n5 = g5_rows[k]["N5star"]
            if g5_rows[k]["dips"]:
                require(pub_exit == n5 - 1,
                        "F9: k=%d published exit %s != N5*-1 %s"
                        % (k, pub_exit, n5 - 1))
            else:
                require(pub_exit == n5,
                        "F9: k=%d published exit %s != N5* %s"
                        % (k, pub_exit, n5))
        rep["f9_prelim_xcheck"] = {
            "checks": CHECKS["n"],
            "law": "published k58/59/60 prelim row k-5 exits equal "
                   "N5* (k = 58, 60) and N5*-1 (k = 59, where the "
                   "published last-count-7 convention lands on the "
                   "F6 dip point {175: 4}); independent path "
                   "(published model tables vs closed form)",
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
            t5_closed(30) == Fraction(7 * 25 * 29 ** 29,
                                       30 ** 26 * (A5(30) + 1)),
            "G8: A5 tamper"), "A5+1")
        expect_fail(lambda: require(
            all(k ** (N + k - 6) * A5(k) > 7 * (k - 5)
                * (k - 1) ** (N + k - 1)
                for N in range(1, N5star_of(30) + 1)),
            "G8: N5star tamper"), "N5* exponent")
        expect_fail(lambda: require(
            CJ[7] == 10, "G8: c7 tamper"), "c7")
        expect_fail(lambda: require(
            got_dips == {31: 4, 35: 3, 44: 4, 51: 3, 59: 5},
            "G8: dip tamper"), "dip table")
        expect_fail(lambda: require(
            seg_exc_ks == [24, 28], "G8: segment tamper"), "segments")
        expect_fail(lambda: require(
            g3_dom[5] == [9, 10], "G8: window tamper"), "dom window")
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
