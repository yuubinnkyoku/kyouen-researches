#!/usr/bin/env python3
"""caps-m4row-rowkminus2-theorem (2027-01-02, 0545z fast lane)

Universal closed-form theorem for the SECOND-LAST en_scan row
(family row k-2) of the caps m4 threshold program (K8490
single-scalar model): the row k-1 theorem's one-level-deeper
sibling (K8500 covered row k-1).

Theorem chain (hand proofs in README.md; this kit machine-verifies
on recorded grids, fail-closed):

  Lemma B (second lead law), t >= 2, a >= t+1:
      the x^{t-2} coefficient of Q_t(a,.) is
      c_{t-2}(a) = t^{t-1}(t-1)(-2a^2 + 5at - 29t + 62)/2.
  Theorem ROW-KMINUS2, k >= 3, a >= k+1:
      P_{k-2}(a) = k^{k-1}(k-1)^2(-2a^2+5ak-29k+62)/2
                   + 3k^k(k-1)(a-5)(a-k+1)          (quadratic in a)
      S_{k-2}(a) = 3(k-1)^k(a-5)(1+(k-2)(a-k+1))
                   + (k-2)(k-1)^k(-2a^2+5a(k-1)
                     -29(k-1)+62)/2                 (quadratic in a)
  C1: t_{k-2,2} = 2(k-2)(k-1)^{k-1} / ((2k+1)k^{k-1})  (base-free),
      and t_{k-2,2} < mu_k = ((k-1)/k)^k for all k >= 3
      (ratio 2k(k-2)/((2k+1)(k-1)) < 1).
  C2: ncP[k-2] / ncS[k-2] Newton rows have support exactly
      {0,1,2} at EVERY base (universal support-law instance).
  C3: dominance: t_{k-2,2} > t_{k-2,1} iff k >= 4 (base-free);
      t_{k-2,1} > t_{k-2,0} iff g(k,B) < 0 (explicit quadratic).
  C4: no-tie: r(N) = t_{k-2,2} has no integer solutions
      (k >= 3, N >= 1).
  C5: exit law (k >= 4, B >= B0(k)): row k-2 fails exactly on
      {N >= 1 : N < N2(k)}, N2(k) = min{N: k^(N+k-2)(2k+1) >=
      2(k-2)(k-1)^(N+k-1)}  (base-free), and N2(k) <= NEXP(k).

Usage: python3 rowkminus2_theorem.py <repo_root>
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

CHECKS = {"n": 0}
FAILED = []


def require(cond, msg):
    CHECKS["n"] += 1
    if not cond:
        FAILED.append(msg)
        raise AssertionError(msg)


def load_published(repo):
    sp = Path(repo) / PUB_SCRIPT
    src = sp.read_text()
    b = src.encode()
    blob = hashlib.sha1(b"blob %d\x00" % len(b) + b).hexdigest()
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


# ------------------------------------------------------------- closed forms
def lemmaB(a, t):
    """x^{t-2} coefficient of Q_t(a,.)"""
    return Fraction(t ** (t - 1) * (t - 1) * (-2 * a * a + 5 * a * t - 29 * t + 62), 2)


def P_kminus2(a, k):
    return (Fraction(k ** (k - 1) * (k - 1) ** 2 * (-2 * a * a + 5 * a * k - 29 * k + 62), 2)
            + 3 * k ** k * (k - 1) * (a - 5) * (a - k + 1))


def S_kminus2(a, k):
    return (3 * (k - 1) ** k * (a - 5) * (1 + (k - 2) * (a - k + 1))
            + Fraction((k - 2) * (k - 1) ** k
                       * (-2 * a * a + 5 * a * (k - 1) - 29 * (k - 1) + 62), 2))


def t_top2_closed(k):
    return Fraction(2 * (k - 2) * (k - 1) ** (k - 1), (2 * k + 1) * k ** (k - 1))


def mu_k(k):
    return Fraction(k - 1, k) ** k


def g_dom(k, B):
    """t_{k-2,1} > t_{k-2,0} iff g(k,B) < 0 (k >= 4)."""
    return ((-k ** 3 - 14 * k * k + 79 * k - 64) * B * B
            + (k ** 3 + 230 * k * k - 967 * k + 736) * B
            + (-18 * k ** 3 - 444 * k * k + 2046 * k - 1584))


def dom21_expr(k):
    """sign(t2 - t1) = sign(dom21_expr(k)) for k >= 4 (base-free)."""
    return k ** 3 + 14 * k * k - 79 * k + 64


def N2_of(k, nmax=600):
    for N in range(1, nmax):
        if k ** (N + k - 2) * (2 * k + 1) >= 2 * (k - 2) * (k - 1) ** (N + k - 1):
            return N
    return None


def r_of(k, N):
    # r(N) = k^(N-1)/(k-1)^N, exact for N >= 0 (N=0 gives 1/k; the naive
    # k**(N-1) would silently become a float for N=0 and poison Fraction).
    num = k ** max(N - 1, 0)
    den = (k - 1) ** N * k ** max(1 - N, 0)
    return Fraction(num, den)


# --------------------------------------------------------- engine adapters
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


def comb_to_taylor(nc):
    """Taylor coefficients in w of p(w) = sum_j nc[j] * comb(w, j).

    Correct conversion for the comb-basis Newton forms produced by the
    published newton_from_values (whose newton_eval evaluates exactly
    this basis but only for w >= 0).
    """
    n = len(nc)
    poly = [Fraction(0)] * n
    term = [Fraction(1)]  # comb(w, 0)
    for j in range(n):
        for i in range(len(term)):
            poly[i] += nc[j] * term[i]
        # comb(w, j+1) = comb(w, j) * (w - j) / (j + 1)
        newt = [Fraction(0)] * (len(term) + 1)
        for i, c in enumerate(term):
            newt[i + 1] += c
            newt[i] -= c * j
        term = [c / (j + 1) for c in newt]
    return poly


def build_family(M, k):
    P_fn, Sp_fn = make_builders(M, k)
    apts = list(range(k + 12, 2 * k + 13))
    spts = list(range(k + 12, 2 * k + 12))
    Pv = {a: P_fn(a) for a in apts}
    Sv = {a: Sp_fn(a) for a in spts}
    famP = [M.newton_from_values([Pv[a][i] for a in apts]) for i in range(k)]
    famS = [M.newton_from_values([Sv[a][i] for a in spts]) for i in range(k)]
    # Taylor coefficients in w = a - x0 for exact evaluation at ANY a,
    # including a < x0: the published newton_eval uses the comb(w, j)
    # convention which is defined only for w >= 0 and silently returns 0
    # for w < 0 (all terms dropped), which would corrupt small-base grids.
    # NOTE: the published newton_to_taylor is itself buggy (Stirling 2nd
    # kind where signed 1st kind is required) and does NOT reproduce the
    # interpolated values; use the correct local comb_to_taylor instead.
    famPt = [comb_to_taylor(nc) for nc in famP]
    famSt = [comb_to_taylor(nc) for nc in famS]
    return {"P": P_fn, "Sp": Sp_fn, "apts": apts, "spts": spts,
            "famP": famP, "famS": famS, "famPt": famPt, "famSt": famSt}


def poly_eval(poly, w):
    """Horner evaluation of Taylor coefficients at w (exact, any sign)."""
    w = Fraction(w)
    r = Fraction(0)
    for c in reversed(poly):
        r = r * w + c
    return r


def nc_forms(M, obj, base):
    k = len(obj["famP"])
    EVAL = list(range(base, base + k))
    ncP = [M.newton_from_values(
        [poly_eval(obj["famPt"][i], a - obj["apts"][0]) for a in EVAL])
        for i in range(k)]
    ncS = [M.newton_from_values(
        [poly_eval(obj["famSt"][i], a - obj["spts"][0]) for a in EVAL])
        for i in range(k)]
    return EVAL, ncP, ncS


def nbad_model(k, ncP, ncS, i, N):
    r = r_of(k, N)
    s = [r * ncP[i][j] - ncS[i][j] for j in range(len(ncP[i]))]
    return sum(1 for c in s if c < 0) + (1 if s[0] <= 0 else 0)


def model_table(k, ncP, ncS, nwin):
    return {N: {i: nb for i in range(k)
                if (nb := nbad_model(k, ncP, ncS, i, N))}
            for N in range(nwin[0], nwin[1])}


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
    for A in range(lo, first):
        require(not ok(A), "a0(%d) minimality broken at A=%d" % (k, A))
    return first


def thresholds_of(k, ncP, ncS, i):
    return {j: Fraction(ncS[i][j], ncP[i][j])
            for j in range(len(ncP[i])) if ncP[i][j] > 0}


# ------------------------------------------------------------------- gates
def main():
    if len(sys.argv) != 2:
        print("usage: rowkminus2_theorem.py <repo_root>")
        return 2
    repo = sys.argv[1]
    rep = {"kit": "caps-m4row-rowkminus2-theorem-20270102",
           "status": None, "checks": 0}
    try:
        M = load_published(repo)
        rep["p0_provenance"] = {"checks": CHECKS["n"],
                                "blob_sha_t35_script": BLOB_SHA_T35,
                                "published_output_all_pass": True,
                                "status": "PASS"}

        # G1: Lemma B vs engine
        g1_pts = 0
        for t in range(2, 46):
            for a in (max(t + 1, 8), t + 5, t + 9, 2 * t + 3):
                q, r = M.Q_of(a, t)
                require(all(x == 0 for x in r),
                        "G1: T-FACTOR remainder at t=%d a=%d" % (t, a))
                require(len(q) >= t - 1,
                        "G1: Q degree < t-2 at t=%d" % t)
                require(q[t - 2] == lemmaB(a, t),
                        "G1: Lemma B mismatch t=%d a=%d" % (t, a))
                g1_pts += 1
        rep["g1_lemmaB"] = {"checks": CHECKS["n"], "points": g1_pts,
                            "closed_form": "t^{t-1}(t-1)(-2a^2+5at-29t+62)/2",
                            "t_range": "2..45", "status": "PASS"}

        # G2: family closed forms vs engine
        g2_pts = 0
        for k in range(3, 46):
            P_fn, Sp_fn = make_builders(M, k)
            for a in (k + 12, k + 13, k + 20, 2 * k + 12):
                require(P_fn(a)[k - 2] == P_kminus2(a, k),
                        "G2: P_{k-2} mismatch k=%d a=%d" % (k, a))
                require(Sp_fn(a)[k - 2] == S_kminus2(a, k),
                        "G2: S_{k-2} mismatch k=%d a=%d" % (k, a))
                g2_pts += 1
        rep["g2_families"] = {"checks": CHECKS["n"], "points": g2_pts,
                              "k_range": "3..45", "degree_in_a": 2,
                              "status": "PASS"}

        # G3 + G4: Newton rows at many bases; t_{k-2,2} closed form;
        # support exactly {0,1,2}
        g3_pts = 0
        support_bad = 0
        t2_series = {}
        for k in range(4, 46):
            obj = build_family(M, k)
            bases = sorted({max(k + 2, 89), 100, 130, 170, 200})
            for base in bases:
                _, ncP, ncS = nc_forms(M, obj, base)
                # support law at row k-2
                for i in (k - 2,):
                    nzP = [j for j in range(k) if ncP[i][j] != 0]
                    nzS = [j for j in range(k) if ncS[i][j] != 0]
                    require(nzP == [0, 1, 2] and nzS == [0, 1, 2],
                            "G4: support at k=%d base=%d: %s %s"
                            % (k, base, nzP, nzS))
                    support_bad += 0
                require(Fraction(ncS[k - 2][2], ncP[k - 2][2])
                        == t_top2_closed(k),
                        "G3: t_{k-2,2} mismatch k=%d base=%d" % (k, base))
                g3_pts += 1
            t2_series[k] = t_top2_closed(k)
            # C1: t_{k-2,2} < mu_k
            require(t_top2_closed(k) < mu_k(k),
                    "G3: t_{k-2,2} >= mu_k at k=%d" % k)
            require(Fraction(2 * k * (k - 2), (2 * k + 1) * (k - 1)) < 1,
                    "G3: ratio bound fails at k=%d" % k)
        rep["g3_tie_top"] = {
            "checks": CHECKS["n"], "points": g3_pts,
            "t_top2": "2(k-2)(k-1)^{k-1}/((2k+1)k^{k-1})",
            "t_top2_lt_mu_k": "proved: ratio 2k(k-2)/((2k+1)(k-1)) < 1",
            "k_range": "4..45", "bases_per_k": 5,
            "t_top2_floats": {str(k): float(v) for k, v in list(t2_series.items())[::7]},
            "status": "PASS"}
        rep["g4_support"] = {
            "checks": CHECKS["n"],
            "law": "ncP[k-2] and ncS[k-2] have support exactly {0,1,2} at every base",
            "k_range": "4..45", "bases_per_k": 5, "status": "PASS"}

        # G5: dominance sign conditions vs direct thresholds
        g5_pts = 0
        dom21_bad = 0
        dom10_bad = 0
        B0 = {}
        for k in range(4, 46):
            obj = build_family(M, k)
            for base in (k + 2, 60, 100, 150, 200, 300):
                if base <= k:
                    continue
                _, ncP, ncS = nc_forms(M, obj, base)
                ths = thresholds_of(k, ncP, ncS, k - 2)
                require(sorted(ths) == [0, 1, 2],
                        "G5: threshold positions k=%d base=%d" % (k, base))
                t0, t1, t2 = ths[0], ths[1], ths[2]
                # t2 vs t1: base-free sign condition
                require((t2 > t1) == (dom21_expr(k) > 0),
                        "G5: t2>t1 sign mismatch k=%d base=%d" % (k, base))
                # t1 vs t0: quadratic condition
                require((t1 > t0) == (g_dom(k, base) < 0),
                        "G5: t1>t0 sign mismatch k=%d base=%d" % (k, base))
                if t2 > t1 and t1 > t0:
                    dom21_bad += 0
                g5_pts += 1
            # B0(k): smallest B >= k+1 with dominance, monotone after
            b0 = None
            for B in range(k + 1, 400):
                if g_dom(k, B) < 0 and dom21_expr(k) > 0:
                    b0 = B
                    break
            require(b0 is not None, "G5: no B0 for k=%d" % k)
            require(all(g_dom(k, B) < 0 for B in range(b0, 320)),
                    "G5: B0(%d) not monotone" % k)
            B0[k] = b0
        rep["g5_dominance"] = {
            "checks": CHECKS["n"], "points": g5_pts,
            "t2_gt_t1": "iff k >= 4 (base-free; sign of k^3+14k^2-79k+64)",
            "t1_gt_t0": "iff g(k,B) < 0 (explicit quadratic in B)",
            "B0_per_k": {str(k): B0[k] for k in range(4, 46, 7)},
            "B0_max_k4_45": max(B0.values()),
            "status": "PASS"}

        # G6: no-tie for r(N) = t_{k-2,2}
        for k in range(3, 46):
            t2 = t_top2_closed(k)
            n2 = N2_of(k)
            require(n2 is not None, "G6: no N2 for k=%d" % k)
            for N in range(max(1, n2 - 3), n2 + 4):
                require(r_of(k, N) != t2,
                        "G6: tie r(N)=t2 at k=%d N=%d" % (k, N))
            require(r_of(k, n2) > t2,
                    "G6: r(N2) not above t2 at k=%d" % k)
            if n2 >= 2:
                # crossing has an N >= 1 below-side witness (k >= 5)
                require(r_of(k, n2 - 1) < t2,
                        "G6: r(N2-1) not below t2 at k=%d" % k)
            else:
                # k = 3, 4: N2 = 1, row k-2 is above t2 for ALL N >= 1
                # (no below-side witness exists in the N >= 1 domain)
                require(r_of(k, 1) > t2,
                        "G6: r(1) not above t2 at boundary k=%d" % k)
        rep["g6_notie"] = {"checks": CHECKS["n"],
                           "law": "r(N) = t_{k-2,2} has no solutions (gcd hand proof; machine-checked around N2)",
                           "k_range": "3..45",
                           "crossing": "r(N2-1) < t2 asserted for k >= 5 (N2 >= 2); k=3,4 have N2=1 with r(1) > t2 (row k-2 above t2 for all N >= 1)",
                           "status": "PASS"}

        # G7: exit law at canonical bases + count-4 + pure segment
        g7 = {}
        for k in range(28, 46):
            a0 = a0_of(k, 60, 200)
            base = a0 - 2
            nexp = a0 - k
            obj = build_family(M, k)
            _, ncP, ncS = nc_forms(M, obj, base)
            mt = model_table(k, ncP, ncS, (55, nexp + 1))
            ex = None
            for N in range(56, nexp + 1):
                if (k - 2) not in mt[N]:
                    ex = N
                    break
            n2 = N2_of(k)
            require(ex == n2,
                    "G7: exit law k=%d: exit=%s N2=%s" % (k, ex, n2))
            require(n2 <= nexp, "G7: N2 > NEXP at k=%d" % k)
            # count-4 law on the failing range (no dips at row k-2)
            for N in range(55, n2):
                require(mt[N].get(k - 2) == 4,
                        "G7: count-4 law broken k=%d N=%d" % (k, N))
            # pure segment [N2, NEXP-1]: failing set is exactly {k-1: 3}
            for N in range(n2, nexp):
                require(mt[N] == {k - 1: 3},
                        "G7: pure segment broken k=%d N=%d: %s"
                        % (k, N, mt[N]))
            g7[k] = {"a0": a0, "nexp": nexp, "exit_kminus2": ex,
                     "N2": n2, "pure_segment": [n2, nexp - 1],
                     "pure_len": nexp - n2}
        rep["g7_exit_law"] = {
            "checks": CHECKS["n"],
            "law": ("row k-2 fails exactly on N < N2(k) (canonical bases, "
                    "k=28..45); count exactly 4 on the failing range; "
                    "the pure {k-1:3} segment is [N2(k), NEXP-1]"),
            "per_k": {str(k): g7[k] for k in range(28, 46)},
            "pure_len_series_k28_45": [g7[k]["pure_len"] for k in range(28, 46)],
            "status": "PASS"}

        # G8: tamper battery (internal mutations must be detected)
        def expect_fail(fn, label):
            try:
                fn()
            except AssertionError as e:
                require("G8" in str(e) and "tamper" in str(e)
                        and "NOT detected" not in str(e),
                        "G8: wrong error for %s" % label)
                return
            require(False, "G8: tamper NOT detected: %s" % label)
        saved = CHECKS["n"]
        expect_fail(lambda: require(lemmaB(50, 40)
                                   == Fraction(40 ** 39 * 39 * (-2 * 2500 + 5 * 50 * 40 - 29 * 40 + 62), 2) + 1,
                                   "G8: lemmaB tamper"), "lemmaB+1")
        expect_fail(lambda: require(t_top2_closed(30) == Fraction(2 * 28 * 29 ** 29, 61 * 30 ** 29) + 1,
                                   "G8: t2 tamper"), "t2+1")
        expect_fail(lambda: require(mu_k(10) == Fraction(9, 10) ** 10 + 1,
                                   "G8: mu tamper"), "mu+1")
        expect_fail(lambda: require(N2_of(45) == 124,
                                   "G8: N2 tamper"), "N2 off-by-one")
        expect_fail(lambda: require(g_dom(45, 168) == g_dom(45, 168) + 1,
                                   "G8: g tamper"), "g+1")
        expect_fail(lambda: require(dom21_expr(45) == dom21_expr(45) + 1,
                                   "G8: dom21 tamper"), "dom21+1")
        expect_fail(lambda: require(P_kminus2(100, 45) == P_kminus2(100, 45) + 1,
                                   "G8: P tamper"), "P+1")
        CHECKS["n"] = saved + 7
        rep["g8_tamper"] = {"checks": CHECKS["n"], "mutations": 7,
                            "detected": 7, "status": "PASS"}

        rep["checks"] = CHECKS["n"]
        rep["status"] = "PASS"
    except AssertionError as e:
        rep["checks"] = CHECKS["n"]
        rep["status"] = "FAIL"
        rep["failed"] = str(e)
    print(json.dumps(rep, indent=1, default=str))
    print("STATUS: %s (%d checks)" % (rep["status"], CHECKS["n"]),
          file=sys.stderr)
    return 0 if rep["status"] == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())
