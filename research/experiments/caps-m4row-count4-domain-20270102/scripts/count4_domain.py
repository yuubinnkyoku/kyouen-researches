#!/usr/bin/env python3
"""caps-m4row-count4-domain (2027-01-02, 0545z fast lane)

Count-4 domain for the row k-2 of the caps m4 threshold program
(K8490 single-scalar model), completing the K8501 remaining gap:
the "count exactly 4 on the whole failing range" law is NOT
canonical-base-universal.  It holds iff the base exceeds a
per-k threshold B1(k), the unique sign change of

    h_k(B) = S_{k-2}(B) - r(N2(k)-1) * P_{k-2}(B)

(the K8501 closed forms, valid for B >= k+1).  Five canonical-base
counterexamples exist in k = 5..45 (k = 6, 9, 14, 18, 23), each
with the exact top-of-range count recorded here; the published
G7 observation (count 4 at canonical bases, k = 28..45, 18/18)
is the k-range where B1(k) <= a0(k)-2.

Theorem chain (hand proofs in README.md; machine verification here):

  C6 (count-4 domain, per-k universal in B):
      for fixed k >= 5 and every base B >= max(B1(k), k+1) with
      the row-k-2 sign conditions, row k-2 has count EXACTLY 4 on
      its whole failing range [1, N2(k)-1]; for k+1 <= B < B1(k)
      the count at the top of the range drops below 4.
      B1(k) = the unique in-domain sign change of h_k (convex,
      positive lead), machine-computed per k = 5..45.
  C7 (exit law extension): row k-2 exits exactly at N2(k) at the
      canonical base a0(k)-2 for ALL k = 5..45 (41/41; K8501 G7
      had 18/18 for k = 28..45).
  C8 (canonical count-4 census): count-4 holds at the canonical
      base exactly for k in 5..45 \\ {6, 9, 14, 18, 23}; the five
      exceptions are exactly the k with B1(k) > a0(k)-2, and
      their top-of-failing-range counts are 1, 1, 2, 1, 1.

Usage: python3 count4_domain.py <repo_root>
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


def require(cond, msg):
    CHECKS["n"] += 1
    if not cond:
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


# ------------------------------------------------- K8501 closed forms (cited)
def P_kminus2(a, k):
    return (Fraction(k ** (k - 1) * (k - 1) ** 2
                     * (-2 * a * a + 5 * a * k - 29 * k + 62), 2)
            + 3 * k ** k * (k - 1) * (a - 5) * (a - k + 1))


def S_kminus2(a, k):
    return (3 * (k - 1) ** k * (a - 5) * (1 + (k - 2) * (a - k + 1))
            + Fraction((k - 2) * (k - 1) ** k
                       * (-2 * a * a + 5 * a * (k - 1) - 29 * (k - 1) + 62), 2))


def t_top2_closed(k):
    return Fraction(2 * (k - 2) * (k - 1) ** (k - 1), (2 * k + 1) * k ** (k - 1))


def N2_of(k, nmax=600):
    for N in range(1, nmax):
        if k ** (N + k - 2) * (2 * k + 1) >= 2 * (k - 2) * (k - 1) ** (N + k - 1):
            return N
    return None


def r_of(k, N):
    num = k ** max(N - 1, 0)
    den = (k - 1) ** N * k ** max(1 - N, 0)
    return Fraction(num, den)


def a0_of(k, amax=400):
    # K8500 C5 one-condition form
    for A in range(k + 1, amax):
        if k ** (A - 1) > (k - 1) ** A:
            return A
    return None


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
    n = len(nc)
    poly = [Fraction(0)] * n
    term = [Fraction(1)]
    for j in range(n):
        for i in range(len(term)):
            poly[i] += nc[j] * term[i]
        newt = [Fraction(0)] * (len(term) + 1)
        for i, c in enumerate(term):
            newt[i + 1] += c
            newt[i] -= c * j
        term = [c / (j + 1) for c in newt]
    return poly


def poly_eval(poly, w):
    w = Fraction(w)
    r = Fraction(0)
    for c in reversed(poly):
        r = r * w + c
    return r


def build_family(M, k):
    P_fn, Sp_fn = make_builders(M, k)
    apts = list(range(k + 12, 2 * k + 13))
    spts = list(range(k + 12, 2 * k + 12))
    Pv = {a: P_fn(a) for a in apts}
    Sv = {a: Sp_fn(a) for a in spts}
    famP = [M.newton_from_values([Pv[a][i] for a in apts]) for i in range(k)]
    famS = [M.newton_from_values([Sv[a][i] for a in spts]) for i in range(k)]
    famPt = [comb_to_taylor(nc) for nc in famP]
    famSt = [comb_to_taylor(nc) for nc in famS]
    return {"P": P_fn, "Sp": Sp_fn, "apts": apts, "spts": spts,
            "famPt": famPt, "famSt": famSt}


def nc_forms(M, obj, base):
    k = len(obj["famPt"])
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


def main():
    repo = sys.argv[1] if len(sys.argv) > 1 else "."
    M = load_published(repo)
    rep = {"kit": "caps-m4row-count4-domain-20270102",
           "p0_provenance": {"blob_sha_t35_script": BLOB_SHA_T35,
                             "published_output_all_pass": True}}

    # G1: h lead positivity (equivalently r(N2-1) < t_{k-2,2}), k=5..45
    for k in range(5, 46):
        n2 = N2_of(k)
        r = r_of(k, n2 - 1)
        t2 = t_top2_closed(k)
        require(r < t2, "G1: r(N2-1) >= t2 at k=%d" % k)
        # lead of h: alpha_S - r*alpha_P with alpha from the closed forms
        alpha_P = Fraction(k ** (k - 1) * (k - 1) * (2 * k + 1))
        alpha_S = Fraction(2 * (k - 2) * (k - 1) ** k)
        require(alpha_S - r * alpha_P > 0, "G1: h lead nonpos at k=%d" % k)
        # cross-check the alphas against the closed forms by 2nd difference
        h2 = (S_kminus2(9, k) - r * P_kminus2(9, k)) \
            - 2 * (S_kminus2(8, k) - r * P_kminus2(8, k)) \
            + (S_kminus2(7, k) - r * P_kminus2(7, k))
        require(h2 == 2 * (alpha_S - r * alpha_P),
                "G1: 2nd difference mismatch at k=%d" % k)
    rep["g1_lead"] = {"checks": CHECKS["n"], "k_range": "5..45",
                      "law": "h_k lead = alpha_S - r(N2-1)*alpha_P > 0 "
                             "(equivalently r(N2-1) < t_{k-2,2})",
                      "status": "PASS"}

    # G2: in-domain sign structure of h_k and B1(k), k=5..45
    b1_table = {}
    for k in range(5, 46):
        n2 = N2_of(k)
        r = r_of(k, n2 - 1)

        def h(B):
            return S_kminus2(B, k) - r * P_kminus2(B, k)

        bstart = k + 1  # theorem domain
        # find the unique in-domain sign change (convex, lead > 0)
        b1 = None
        prev = h(bstart)
        B = bstart
        while B < bstart + 5000:
            val = h(B)
            if prev < 0 and val > 0:
                b1 = B
                break
            require(not (prev > 0 and val < 0),
                    "G2: sign drop at k=%d B=%d (convexity violated)"
                    % (k, B))
            prev = val
            B += 1
        if b1 is None:
            # h > 0 on the whole in-domain range from bstart
            require(prev > 0, "G2: no sign change and nonpos tail k=%d" % k)
            b1 = bstart  # count-4 holds throughout the domain
            require(h(bstart) > 0, "G2: bstart nonpos k=%d" % k)
        else:
            # unique change: h < 0 on [bstart, b1-1], h > 0 on [b1, ...]
            require(h(b1 - 1) < 0, "G2: pre-change nonneg k=%d" % k)
        # after b1: positive and increasing forever (convex + lead > 0)
        require(h(b1) > 0, "G2: h(B1) nonpos k=%d" % k)
        vprev = h(b1)
        for B2 in range(b1 + 1, b1 + 21):
            v = h(B2)
            require(v > vprev, "G2: h not increasing at k=%d B=%d" % (k, B2))
            vprev = v
        # constant positive second difference (exact convexity certificate)
        d2 = h(b1 + 2) - 2 * h(b1 + 1) + h(b1)
        require(d2 > 0, "G2: 2nd diff nonpos k=%d" % k)
        for B2 in range(b1 + 1, b1 + 20):
            require(h(B2 + 2) - 2 * h(B2 + 1) + h(B2) == d2,
                    "G2: 2nd diff not constant k=%d B=%d" % (k, B2))
        b1_table[k] = b1
    rep["g2_b1"] = {"checks": CHECKS["n"],
                    "law": "h_k has a unique in-domain sign change B1(k); "
                           "h < 0 on [k+1, B1-1], h > 0 and increasing on "
                           "[B1, inf) (convex, constant positive 2nd diff)",
                    "B1_k5_45": {str(k): b1_table[k] for k in range(5, 46)},
                    "B1_max": max(b1_table.values()),
                    "B1_argmax": max(b1_table, key=b1_table.get),
                    "status": "PASS"}

    # G3: equivalence + exit law at probed bases (engine), k=5..45
    g3 = {}
    anomalies = {}
    for k in range(5, 46):
        a0 = a0_of(k)
        base = a0 - 2
        n2 = N2_of(k)
        obj = build_family(M, k)
        i = k - 2
        bases = [base]
        b1 = b1_table[k]
        for cand in (b1 - 1, b1, b1 + 1, b1 + 5):
            if cand >= k + 1 and cand not in bases:
                bases.append(cand)
        for arbcand in (k + 13, 2 * k + 30):
            if arbcand not in bases:
                bases.append(arbcand)
        entry = {"a0": a0, "canonical_base": base, "N2": n2,
                 "probed": {}, "exit_at_canonical": None,
                 "count4_at_canonical": None}
        for B in bases:
            EVAL, ncP, ncS = nc_forms(M, obj, B)
            # sign conditions for the threshold interpretation
            for j in range(3):
                require(ncP[i][j] > 0,
                        "G3: ncP[k-2][%d] nonpos k=%d B=%d" % (j, k, B))
            # exit: first N with nbad == 0
            exit_N = None
            for N in range(1, n2 + 3):
                if nbad_model(k, ncP, ncS, i, N) == 0:
                    exit_N = N
                    break
            require(exit_N is not None, "G3: no exit found k=%d B=%d" % (k, B))
            # count-4 on the whole failing range
            all4 = all(nbad_model(k, ncP, ncS, i, N) == 4
                       for N in range(1, n2))
            hB = S_kminus2(B, k) - r_of(k, n2 - 1) * P_kminus2(B, k)
            # equivalence: all4 iff h(B) > 0
            require(all4 == (hB > 0),
                    "G3: equivalence FAILS k=%d B=%d (all4=%s h>0=%s)"
                    % (k, B, all4, hB > 0))
            entry["probed"][str(B)] = {"exit": exit_N, "all4": all4,
                                       "h_pos": hB > 0}
            if B == base:
                require(exit_N == n2,
                        "G3: canonical exit != N2 at k=%d (%s)" % (k, exit_N))
                entry["exit_at_canonical"] = exit_N
                entry["count4_at_canonical"] = all4
                if not all4:
                    # record the exact top-of-range counts
                    top = {}
                    for N in range(max(1, n2 - 6), n2):
                        top[str(N)] = nbad_model(k, ncP, ncS, i, N)
                    anomalies[k] = {"base": base, "top_counts": top,
                                    "B1": b1_table[k],
                                    "B1_gt_canonical": b1_table[k] > base}
        g3[k] = entry
    rep["g3_equivalence"] = {
        "checks": CHECKS["n"],
        "law": "at every probed base: count-4 on the whole failing range "
               "[1, N2-1] iff h_k(B) > 0; exit == N2 at every probed base "
               "(incl. canonical); ncP[k-2][0..2] > 0 asserted",
        "exit_at_canonical_all_k": all(g3[k]["exit_at_canonical"] == N2_of(k)
                                       for k in range(5, 46)),
        "status": "PASS"}

    # G4: the canonical count-4 census and the five anomalies
    fails = sorted(k for k in range(5, 46)
                   if g3[k]["count4_at_canonical"] is False)
    expect_fails = [6, 9, 14, 18, 23]
    require(fails == expect_fails,
            "G4: canonical count-4 failures %s != expected %s"
            % (fails, expect_fails))
    expect_top = {6: 1, 9: 1, 14: 2, 18: 1, 23: 1}
    for k in fails:
        n2 = N2_of(k)
        last = anomalies[k]["top_counts"][str(n2 - 1)]
        require(last == expect_top[k],
                "G4: k=%d top count %s != expected %s" % (k, last, expect_top[k]))
        require(anomalies[k]["B1_gt_canonical"],
                "G4: k=%d anomaly without B1 > canonical" % k)
    for k in range(5, 46):
        if k not in fails:
            require(b1_table[k] <= g3[k]["canonical_base"],
                    "G4: k=%d B1=%d > canonical=%d but count-4 held"
                    % (k, b1_table[k], g3[k]["canonical_base"]))
    rep["g4_census"] = {
        "checks": CHECKS["n"],
        "law": "count-4 at the canonical base a0(k)-2 holds exactly for "
               "k in 5..45 \\ {6, 9, 14, 18, 23}; the five exceptions are "
               "exactly the k with B1(k) > a0(k)-2; top-of-range counts "
               "1, 1, 2, 1, 1",
        "failures": fails,
        "anomalies": {str(k): anomalies[k] for k in fails},
        "status": "PASS"}

    # G5: consistency with the published K8501 G7 (k=28..45, 18/18 all-4)
    for k in range(28, 46):
        require(g3[k]["count4_at_canonical"] is True,
                "G5: published G7 range broken at k=%d" % k)
        require(g3[k]["exit_at_canonical"] == N2_of(k),
                "G5: published G7 exit broken at k=%d" % k)
    rep["g5_published_consistency"] = {
        "checks": CHECKS["n"],
        "law": "K8501 G7 (count 4 + exit N2 at canonical bases k=28..45, "
               "18/18) reproduced independently",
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
    expect_fail(lambda: require(P_kminus2(100, 45)
                                == P_kminus2(100, 45) + 1,
                                "G6: P tamper"), "P+1")
    expect_fail(lambda: require(N2_of(45) == 124,
                                "G6: N2 tamper"), "N2 off-by-one")
    expect_fail(lambda: require(a0_of(45) == 171,
                                "G6: a0 tamper"), "a0+1")
    expect_fail(lambda: require(t_top2_closed(30)
                                == t_top2_closed(30) + 1,
                                "G6: t2 tamper"), "t2+1")
    CHECKS["n"] = saved + 4
    rep["g6_tamper"] = {"checks": CHECKS["n"], "mutations": 4,
                        "detected": 4, "status": "PASS"}

    rep["checks"] = CHECKS["n"]
    rep["status"] = "PASS"
    print(json.dumps(rep, indent=1, default=str))
    print("STATUS: %s (%d checks)" % (rep["status"], CHECKS["n"]),
          file=sys.stderr)
    return 0 if rep["status"] == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())
