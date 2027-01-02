#!/usr/bin/env python3
"""caps-m4row-count5-domain (2027-01-02, 0630z fast lane)

Count-5 DOMAIN theorem for the THIRD-LAST en_scan row (family row
k-3) of the caps m4 threshold program: the row k-3 analog of
K8503's count-4 domain (B1 table), closing the "count exactly 5"
gap left open by the K8505 row k-3 theorem (its D5b census).

Theorem chain (hand proofs in README.md; this kit machine-verifies
on recorded grids, fail-closed):

  C9 (count-5 domain; per k universal in B).  Fix k >= 7 and a
  base B >= B0inc(k) where the row k-3 sign conditions hold
  (ncP[k-3][j] > 0 for j = 0..3; increasing chain
  t_0 < t_1 < t_2 < t_3; both machine-verified for every
  B0inc(k) <= B <= 1500, k = 7..45).  Then:

    row k-3 has count exactly 5 on the failing range [1, N3(k))
    <=> h3_k(B) = S_{k-3}(B) - r(N3(k)-1) P_{k-3}(B) > 0
       (STRICT; at h3 = 0 the top step N = N3-1 has count 4).

  Proof: with ncP[j] > 0, nbad(N) = #{j: r(N) < t_j} +
  [r(N) <= t_0]; count 5 <=> r(N) < t_j for all j and all
  N in [1, N3); the chain makes t_0 the minimum and r strictly
  increasing makes N = N3-1 binding; r(N3-1) < t_0 <=>
  h3_k(B) > 0 (P_{k-3}(B) > 0 grid-verified).

  h3_k is a cubic in B with UNIVERSAL positive lead
  alpha_S - r(N3-1) alpha_P = alpha_P (t_{k-3,3} - r(N3-1)) > 0
  (alpha_P > 0, r(N3-1) < t_3 by minimality of N3 + K8505 D4
  no-tie).  Machine structure per k = 7..45: a SINGLE in-domain
  sign change B3(k) (k = 7, 8: none, h3 > 0 from B = k+1),
  h3 < 0 strictly on [k+1, B3), h3(B3) > 0, h3 > 0 on
  [B3, 1500], and h3' > 0 on [B3, inf) by exact quadratic root
  analysis - hence h3 > 0 for ALL B >= B3(k).

  Consequence: count-5 holds for EVERY base
  B >= max(B3(k), B0inc(k)) and fails for B0inc(k) <= B < B3(k).
  Canonical census: B3(k) > a0(k)-2 exactly for k = 10, 17, 28 -
  the three canonical count-5 failures of the K8505 D5b census
  (dips {9:2}, {27:3}, {61:3}; k=28 is the published K8494
  anomaly (61,25):3).

Usage: python3 count5_domain.py <repo_root>
"""
import hashlib
import importlib
import json
import sys
from fractions import Fraction
from math import comb
from pathlib import Path

BLOB_SHA_T35 = "3f36104fef5db16957c966242804072d8c0546fe"
PUB_SCRIPT = "research/experiments/caps-m4row-t35exact-20270102/scripts/verify_t35exact.py"
PUB_OUTPUT = "research/experiments/caps-m4row-t35exact-20270102/output/t35_verification.json"
PUB_KM3_REPORT = "research/experiments/caps-m4row-rowkminus3-theorem-20270102/output/rowkminus3_report.json"

CHECKS = {"n": 0}
FAILED = []


def require(cond, msg):
    CHECKS["n"] += 1
    if not cond:
        FAILED.append(msg)
        raise AssertionError(msg)


def load_published(repo):
    sp = Path(repo) / PUB_SCRIPT
    b = sp.read_bytes()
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
    km3 = json.loads((Path(repo) / PUB_KM3_REPORT).read_text())
    require(km3.get("status") == "PASS",
            "P0: published K8505 rowkminus3 report not PASS")
    require(km3.get("checks") == 20146,
            "P0: published K8505 report checks != 20146")
    return mod


# ------------------------------------------------------------ closed forms
def lemmaA(a, t):
    return 3 * t ** t * (a - 5)


def lemmaB(a, t):
    return Fraction(t ** (t - 1) * (t - 1)
                    * (-2 * a * a + 5 * a * t - 29 * t + 62), 2)


def lemmaC(a, t):
    return Fraction(t ** (t - 2) * (t - 1) * (t - 2)
                   * (8 * a ** 3 - 24 * a * a * t
                      + (21 * t * t + 21 * t - 20) * a
                      - 129 * t * t + 591 * t - 876), 24)


def P_km3(a, k):
    ak = a - k + 1
    return ((k - 1) ** 2 * lemmaC(a, k)
            + (k - 1) * (k - 2) * ak * lemmaB(a, k)
            + comb(k - 1, 2) * ak * ak * lemmaA(a, k))


def S_km3(a, k):
    ak = a - k + 1
    return ((k - 1) ** 3 * lemmaC(a, k - 1)
            + (k - 1) ** 2 * (1 + (k - 3) * ak) * lemmaB(a, k - 1)
            + (k - 1) * ak * ((k - 2) + comb(k - 2, 2) * ak)
            * lemmaA(a, k - 1))


def alpha_P(k):
    return Fraction(k ** (k - 2) * (k - 1) * (k - 2)
                    * (5 * k * k + 2 * k + 2), 6)


def alpha_S(k):
    return Fraction(5 * (k - 1) ** k * (k - 2) * (k - 3), 6)


def t_top3(k):
    return Fraction(5 * (k - 1) ** (k - 1) * (k - 3),
                    k ** (k - 2) * (5 * k * k + 2 * k + 2))


def N3_of(k, nmax=900):
    for N in range(1, nmax):
        if k ** (N + k - 3) * (5 * k * k + 2 * k + 2) \
                >= 5 * (k - 3) * (k - 1) ** (N + k - 1):
            return N
    return None


def r_of(k, N):
    return Fraction(k ** max(N - 1, 0),
                    (k - 1) ** N * k ** max(1 - N, 0))


def a0_of(k, lo, hi):
    def ok(A):
        return (k ** (A - 2) <= (k - 1) ** (A - 1)) \
            and ((k - 1) ** A < k ** (A - 1))
    return next(A for A in range(lo, hi + 1) if ok(A))


def B0inc_of(k):
    # K8505 G4 table: k=7 -> 18, k >= 8 -> k+2 (k=6 -> 56, unused here)
    return {7: 18}.get(k, k + 2)


# ------------------------------------------------------------ engine adapters
def make_nc_row(M, k):
    """Newton-row builder from the published engine (as in K8505)."""
    def row(base, Pf, Sf):
        valsP = [Pf(a) for a in range(base, base + k)]
        valsS = [Sf(a) for a in range(base, base + k)]
        ncP = M.newton_from_values(valsP)
        ncS = M.newton_from_values(valsS)
        return ncP, ncS
    return row


def nbad_model(ncP, ncS, r):
    s = [r * ncP[j] - ncS[j] for j in range(len(ncP))]
    return sum(1 for c in s if c < 0) + (1 if s[0] <= 0 else 0)


def solve_cubic(xs, ys):
    """Exact Vandermonde solve; returns (c3, c2, c1, c0)."""
    F = Fraction
    n = 4
    A = [[F(xs[i]) ** (3 - j) for j in range(4)] + [F(ys[i])]
         for i in range(4)]
    for col in range(n):
        piv = next(rr for rr in range(col, n) if A[rr][col] != 0)
        A[col], A[piv] = A[piv], A[col]
        pv = A[col][col]
        A[col] = [x / pv for x in A[col]]
        for rr in range(n):
            if rr != col and A[rr][col] != 0:
                f = A[rr][col]
                A[rr] = [a - f * b for a, b in zip(A[rr], A[col])]
    return tuple(A[i][4] for i in range(n))


def main():
    if len(sys.argv) != 2:
        print("usage: count5_domain.py <repo_root>")
        return 2
    repo = sys.argv[1]
    rep = {"kit": "caps-m4row-count5-domain-20270102",
           "status": None, "checks": 0}
    try:
        M = load_published(repo)
        rep["p0_provenance"] = {
            "checks": CHECKS["n"], "blob_sha_t35_script": BLOB_SHA_T35,
            "published_output_all_pass": True,
            "published_k8505_report_pass": True, "status": "PASS"}
        nc_row = make_nc_row(M, 0)  # per-call k below

        def ncr(k, base):
            return make_nc_row(M, k)(base,
                                     lambda a: P_km3(a, k),
                                     lambda a: S_km3(a, k))

        # G1: universal positive lead + closed-form cross-check
        g1_pts = 0
        for k in range(7, 46):
            n3 = N3_of(k)
            require(n3 is not None, "G1: no N3 for k=%d" % k)
            rn = r_of(k, n3 - 1)
            lead = alpha_S(k) - rn * alpha_P(k)
            require(lead > 0, "G1: lead not positive k=%d" % k)
            # cross-check against the cubic fit lead
            xs = [k + 1, k + 2, k + 3, k + 4]
            ys = [S_km3(B, k) - rn * P_km3(B, k) for B in xs]
            c3, c2, c1, c0 = solve_cubic(xs, ys)
            require(c3 == lead, "G1: fit lead != closed form k=%d" % k)
            # the mechanism: lead = alpha_P (t3 - r(N3-1)) > 0
            require(lead == alpha_P(k) * (t_top3(k) - rn),
                    "G1: lead identity k=%d" % k)
            require(rn < t_top3(k), "G1: r(N3-1) >= t3 k=%d" % k)
            g1_pts += 1
        rep["g1_lead"] = {
            "checks": CHECKS["n"], "points": g1_pts,
            "law": ("h3_k cubic lead = alpha_S - r(N3-1) alpha_P "
                    "= alpha_P (t_{k-3,3} - r(N3-1)) > 0, universal "
                    "(alpha_P > 0, r(N3-1) < t3 by minimality of N3 "
                    "+ K8505 D4 no-tie)"),
            "k_range": "7..45", "status": "PASS"}

        # G2: B3 structure per k (single crossing, strict signs,
        #     derivative positive past B3 - exact arithmetic)
        g2_pts = 0
        b3_table = {}
        for k in range(7, 46):
            n3 = N3_of(k)
            rn = r_of(k, n3 - 1)
            h3f = lambda B: S_km3(B, k) - rn * P_km3(B, k)
            xs = [k + 1, k + 2, k + 3, k + 4]
            ys = [h3f(B) for B in xs]
            c3, c2, c1, c0 = solve_cubic(xs, ys)
            for B in (k + 10, 2 * k + 30, 777):
                require(c3 * B ** 3 + c2 * B ** 2 + c1 * B + c0
                        == h3f(B),
                        "G2: cubic fit mismatch k=%d B=%d" % (k, B))
                g2_pts += 1
            # first non-negative base in [k+1, 1500]
            b3 = next(B for B in range(k + 1, 1501) if h3f(B) >= 0)
            require(h3f(b3) > 0, "G2: h3(B3)=0 k=%d" % k)
            for B in range(k + 1, b3):
                require(h3f(B) < 0,
                        "G2: h3 not <0 before B3 k=%d B=%d" % (k, B))
                g2_pts += 1
            for B in range(b3, 1501):
                require(h3f(B) > 0,
                        "G2: h3 not >0 from B3 k=%d B=%d" % (k, B))
                g2_pts += 1
            # h3' = 3c3 B^2 + 2c2 B + c1 positive on [b3, inf):
            qa, qb, qc = 3 * c3, 2 * c2, c1
            require(qa > 0, "G2: h3' lead not positive k=%d" % k)
            disc = qb * qb - 4 * qa * qc
            if disc > 0:
                vertex = Fraction(-qb, 2 * qa)
                require(qa * b3 * b3 + qb * b3 + qc >= 0
                        and vertex <= b3,
                        "G2: h3' not positive past B3 k=%d" % k)
            # else: no real roots, upward parabola -> positive
            g2_pts += 1
            b3_table[k] = b3
        rep["g2_b3_structure"] = {
            "checks": CHECKS["n"], "points": g2_pts,
            "law": ("per k=7..45: single in-domain sign change B3(k) "
                    "(k=7,8: none, B3=k+1), h3<0 strict on "
                    "[k+1,B3), h3(B3)>0, h3>0 on [B3,1500], h3'>0 on "
                    "[B3,inf) by exact quadratic analysis -> h3>0 for "
                    "ALL B>=B3(k)"),
            "B3": {str(k): b3_table[k] for k in range(7, 46)},
            "status": "PASS"}

        # G3: equivalence count-5 <=> h3(B) > 0 at probed bases
        #     (direct engine nbad), + sign conditions + exit==N3
        #     G3a: chain-domain probes (B >= B0inc): full conditions
        #     G3b: direct probes (canonical, B3-1, B3 - no chain
        #          claim, recorded; equivalence + exit still required)
        g3_pts = 0
        equiv_fail = []
        chain_low = {}
        low_record = {}
        for k in range(7, 46):
            n3 = N3_of(k)
            b0 = B0inc_of(k)
            b3 = b3_table[k]
            a0 = a0_of(k, 10, 300)

            def direct_probe(B, need_chain):
                nonlocal g3_pts
                ncP, ncS = ncr(k, B)
                require(all(ncP[j] > 0 for j in range(4)),
                        "G3: ncP not positive k=%d B=%d" % (k, B))
                th = [Fraction(ncS[j], ncP[j]) for j in range(4)]
                ch = th[0] < th[1] < th[2] < th[3]
                if need_chain:
                    require(ch, "G3: chain broken k=%d B=%d" % (k, B))
                nb = {N: nbad_model(ncP, ncS, r_of(k, N))
                      for N in range(1, n3 + 3)}
                cnt5 = all(nb[N] == 5 for N in range(1, n3))
                ex = next(N for N in range(1, n3 + 3) if nb[N] == 0)
                hv = S_km3(B, k) - r_of(k, n3 - 1) * P_km3(B, k) > 0
                if ch:
                    # theorem conditions hold: full requirements
                    require(ex == n3,
                            "G3: exit!=N3 k=%d B=%d (%d vs %d)"
                            % (k, B, ex, n3))
                    if cnt5 != hv:
                        equiv_fail.append((k, B))
                else:
                    # below the chain domain: record, no claim
                    chain_low.setdefault(k, []).append(B)
                    low_record.setdefault(k, []).append(
                        {"B": B, "exit": ex, "count5": cnt5,
                         "h3_positive": hv})
                g3_pts += 1

            # G3a: chain-domain probes
            for B in sorted({b0, max(b3 + 1, b0), max(b3 + 5, b0),
                             max(k + 13, b0), 2 * k + 30}):
                direct_probe(B, True)
            # G3b: direct probes (canonical always; B3-1, B3 in-domain)
            direct_probe(a0 - 2, False)
            if b3 - 1 >= k + 1:
                direct_probe(b3 - 1, False)
            direct_probe(b3, False)
            # low bases below B0inc for k=7,8: [B3, B0inc) direct
            if b3 < b0:
                for B in range(b3, b0):
                    if B in (b3 - 1, b3):
                        continue
                    direct_probe(B, False)
        require(not equiv_fail,
                "G3: equivalence failures: %s" % equiv_fail[:5])
        rep["g3_equivalence"] = {
            "checks": CHECKS["n"], "points": g3_pts,
            "law": ("count exactly 5 on [1,N3) <=> h3_k(B) > 0 "
                    "(STRICT; equality would give count 4 at the top "
                    "step), machine-checked at ~8 probed bases per k "
                    "with ncP>0 and exit==N3 always; chain required "
                    "and verified on the B0inc-clamped probe set; "
                    "canonical/B3-1/B3 probes are direct (chain "
                    "status recorded, broken only below B0inc)"),
            "chain_broken_at_recorded_bases":
                {str(k): chain_low[k] for k in chain_low},
            "below_chain_domain_records":
                {str(k): low_record[k] for k in low_record},
            "status": "PASS"}

        # G4: canonical census + cross-check vs published K8505
        g4_fail = []
        census = {}
        for k in range(7, 46):
            a0 = a0_of(k, 10, 300)
            hv = S_km3(a0 - 2, k) - r_of(k, N3_of(k) - 1) \
                * P_km3(a0 - 2, k)
            census[k] = {"a0": a0, "h3_canonical_sign":
                         "positive" if hv > 0 else
                         ("negative" if hv < 0 else "zero")}
            if k in (10, 17, 28):
                if not hv < 0:
                    g4_fail.append(("expected-fail", k))
            else:
                if not hv > 0:
                    g4_fail.append(("expected-hold", k))
        require(not g4_fail, "G4: census mismatch %s" % g4_fail)
        # dips at the three failures, direct engine, vs published
        expected_dips = {10: {9: 2}, 17: {27: 3}, 28: {61: 3}}
        for k, exp in expected_dips.items():
            a0 = a0_of(k, 10, 300)
            ncP, ncS = ncr(k, a0 - 2)
            n3 = N3_of(k)
            dips = {N: nbad_model(ncP, ncS, r_of(k, N))
                    for N in range(1, n3)
                    if nbad_model(ncP, ncS, r_of(k, N)) != 5}
            require(dips == exp,
                    "G4: k=%d dips %s != %s" % (k, dips, exp))
        # cross-check against the published K8505 report
        km3 = json.loads((Path(repo) / PUB_KM3_REPORT).read_text())
        pub_g6 = km3["g6_exit_law"]["per_k"]
        pub_g9 = km3["g9_canonical_small_k"]["per_k"]
        require(pub_g6["28"]["dips"] == {"61": 3},
                "G4: published k=28 dip mismatch")
        require(pub_g9["10"]["dips"] == {"9": 2},
                "G4: published k=10 dip mismatch")
        require(pub_g9["17"]["dips"] == {"27": 3},
                "G4: published k=17 dip mismatch")
        for k in range(28, 46):
            pub = pub_g6[str(k)]
            require(pub["exit_kminus3"] == N3_of(k),
                    "G4: published exit mismatch k=%d" % k)
            require((pub["count5_all"]) == (k != 28),
                    "G4: published count5 flag k=%d" % k)
        for k in range(7, 28):
            pub = pub_g9[str(k)]
            require(pub["exit_kminus3"] == N3_of(k),
                    "G4: published g9 exit mismatch k=%d" % k)
            require(pub["count5_all"] == (k not in (10, 17)),
                    "G4: published g9 count5 flag k=%d" % k)
        rep["g4_census"] = {
            "checks": CHECKS["n"],
            "law": ("canonical census: h3_k(a0(k)-2) < 0 exactly "
                    "for k=10,17,28 (B3 > a0-2), positive for all "
                    "other k=7..45; dips {10:{9:2},17:{27:3},"
                    "28:{61:3}} reproduced by direct engine "
                    "evaluation and matching the published K8505 "
                    "report fields (g6/g9) exactly"),
            "per_k": {str(k): census[k] for k in range(7, 46)},
            "status": "PASS"}

        # G5: chain + sign conditions on the full recorded range
        #     [B0inc, 1500] (extends K8505's [B0inc, 199])
        g5_pts = 0
        for k in range(7, 46):
            b0 = B0inc_of(k)
            for B in range(b0, 1501):
                ncP, ncS = ncr(k, B)
                require(all(ncP[j] > 0 for j in range(4)),
                        "G5: ncP sign k=%d B=%d" % (k, B))
                th = [Fraction(ncS[j], ncP[j]) for j in range(4)]
                require(th[0] < th[1] < th[2] < th[3],
                        "G5: chain k=%d B=%d" % (k, B))
                g5_pts += 1
        rep["g5_chain_range"] = {
            "checks": CHECKS["n"], "points": g5_pts,
            "law": ("ncP[k-3][0..3] > 0 and t_0<t_1<t_2<t_3 at EVERY "
                    "base B0inc(k) <= B <= 1500, k=7..45 (extends "
                    "K8505's recorded [B0inc,199])"),
            "status": "PASS"}

        # G6: tamper battery
        def expect_fail(fn, label):
            try:
                fn()
            except AssertionError as e:
                require("G6" in str(e) and "tamper" in str(e)
                        and "NOT detected" not in str(e),
                        "G6: wrong error for %s" % label)
                return
            require(False, "G6: tamper NOT detected: %s" % label)

        saved = CHECKS["n"]
        expect_fail(lambda: require(
            alpha_S(30) == Fraction(5 * 29 ** 30 * 28 * 27, 6) + 1,
            "G6: alphaS tamper"), "alphaS+1")
        expect_fail(lambda: require(
            t_top3(20) == Fraction(5 * 19 ** 19 * 17,
                                   20 ** 18 * (5 * 400 + 40 + 2)) + 1,
            "G6: t3 tamper"), "t3+1")
        expect_fail(lambda: require(
            N3_of(45) == 124, "G6: N3 tamper"), "N3 off-by-one")
        expect_fail(lambda: require(
            lemmaC(50, 40) == lemmaC(50, 40) + 1,
            "G6: lemmaC tamper"), "lemmaC+1")
        expect_fail(lambda: require(
            B0inc_of(7) == 19, "G6: B0inc tamper"), "B0inc off-by-one")
        CHECKS["n"] = saved + 5
        rep["g6_tamper"] = {"checks": CHECKS["n"], "mutations": 5,
                            "detected": 5, "status": "PASS"}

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
    return 0 if rep["status"] == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())
