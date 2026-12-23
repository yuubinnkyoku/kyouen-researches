#!/usr/bin/env python3
"""Independent verification of K3070 (10 natural W(E6)-sets: moments/covariance).

Read-only w.r.t. the repo: loads only JSON/Markdown inputs, writes only under
C:\\Users\\yuubi\\zeta_round6\\.  Does not import config_stats_10sets.py.

Arithmetic is exact (fractions.Fraction) throughout the moment/covariance work.
"""
from __future__ import annotations

import hashlib
import json
import math
import os
import re
from collections import Counter
from fractions import Fraction

DST = r"C:\Users\yuubi\zeta_round6"
REPO = r"C:\Users\yuubi\ghq\github.com\yuubinnkyoku\kyouen-researches"
EXP = os.path.join(REPO, "research", "experiments", "w3q-sixer-stabilizer-20261218")
OUT = os.path.join(EXP, "output")
K3070 = os.path.join(REPO, "research", "knowledge", "items",
                     "K3070-natural-sets-configuration-stats-covariance.md")
W = 51840
QS_EXPECTED = [2, 3, 4, 5, 7, 8, 9, 11, 13, 16, 17, 19, 23, 25, 27, 29, 31,
               32, 37, 41, 43, 49, 64, 128]
ALIAS = {"lines": "lines27", "ds": "ds36", "tri": "tri45", "sixers": "sixers72",
         "int": "int135", "int135": "int135", "skew": "skew216",
         "skew216": "skew216", "pairs": "pairs351", "pairs351": "pairs351",
         "flags": "flags135", "flags135": "flags135",
         "sixerline": "sixerline432", "sixerline432": "sixerline432",
         "dsline": "dsline432", "dsline432": "dsline432"}

FAIL = []          # hard verification failures
NOTES = []         # informational / metadata notes


def check(cond, msg):
    ok = bool(cond)
    if not ok:
        FAIL.append(msg)
    return ok


def load(name):
    with open(os.path.join(OUT, name), encoding="utf-8") as fh:
        return json.load(fh)


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def as_fracs(xs):
    return [Fraction(x) for x in xs]


def poly_mul(a, b):
    r = [Fraction(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            r[i + j] += x * y
    return r


def sqrt_fraction(x):
    """Exact sqrt if x is a square of a rational, else None."""
    n, d = math.isqrt(x.numerator), math.isqrt(x.denominator)
    if n * n == x.numerator and d * d == x.denominator:
        return Fraction(n, d)
    return None


def main():
    fs = load("field_spectrum.json")
    census = load("we6_set_census.json")
    iso = load("f2_isomorphism_classes.json")
    ks = load("config_stats_10sets.json")
    ch = load("w_e6_character_table.json")

    R = {"inputs": {}, "checks": {}, "numbers": {}, "mismatches": []}

    # ------------------------------------------------------------------ inputs
    for name, path in [
            ("K3070.md", K3070),
            ("config_stats_10sets.py", os.path.join(EXP, "config_stats_10sets.py")),
            ("config_stats_10sets.json", os.path.join(OUT, "config_stats_10sets.json")),
            ("we6_set_census.json", os.path.join(OUT, "we6_set_census.json")),
            ("field_spectrum.json", os.path.join(OUT, "field_spectrum.json")),
            ("f2_isomorphism_classes.json", os.path.join(OUT, "f2_isomorphism_classes.json")),
            ("w_e6_character_table.json", os.path.join(OUT, "w_e6_character_table.json"))]:
        R["inputs"][name] = {"bytes": os.path.getsize(path), "sha256": sha256(path)}

    pc_list = sorted(fs["per_class"], key=lambda e: int(e["short_label"][1:]))
    labels = [e["short_label"] for e in pc_list]
    pc = {e["short_label"]: e for e in pc_list}
    assert labels == ["C%d" % i for i in range(1, 26)]
    schemes = census["schemes"]
    assert schemes == ks["schemes"] and len(schemes) == 10
    assert census["sizes"] == ks["sizes"]
    assert sum(pc[c]["size"] for c in labels) == W
    QS = ks["q_values_checked"]

    R["checks"]["q_list_is_24_expected_values"] = check(
        QS == QS_EXPECTED and len(QS) == 24 and QS[0] == 2 and QS[-1] == 128,
        "q_values_checked != expected 24-value list")
    # explicit prime-power check
    pp_ok = True
    for q in QS:
        m = q
        for p in range(2, q + 1):
            if q % p == 0:
                while m % p == 0:
                    m //= p
                pp_ok &= (m == 1) and all(p % d for d in range(2, int(p ** 0.5) + 1))
                break
    R["checks"]["q_list_all_prime_powers"] = check(pp_ok, "a q value is not a prime power")

    # -------------------------------------------------- coefficient helpers
    def P_of(c, q):
        a, b, cc, d = pc[c]["abcd"]
        return q ** 4 + a * q ** 3 + b * q ** 2 + cc * q + d

    def coeffs(weight):
        vals = [0, 0, 0, 0, 0]
        for c in labels:
            a, b, cc, d = pc[c]["abcd"]
            k = pc[c]["size"] * weight[c]
            vals[0] += k
            vals[1] += k * a
            vals[2] += k * b
            vals[3] += k * cc
            vals[4] += k * d
        return [Fraction(v, W) for v in vals]

    def eval_poly(co, q):
        return sum(co[k] / q ** k for k in range(len(co)))

    # ------------------------------------------------- 1. input data sanity
    # denominator identity as a polynomial: sum_C |C| P_C(q) == W q^4
    den = [0, 0, 0, 0, 0]
    for c in labels:
        a, b, cc, d = pc[c]["abcd"]
        n = pc[c]["size"]
        den[0] += n
        den[1] += n * a
        den[2] += n * b
        den[3] += n * cc
        den[4] += n * d
    R["checks"]["denominator_polynomial_identity"] = check(
        den == [W, 0, 0, 0, 0], "sum |C| P_C(q) != W q^4 (coeffs %s)" % den)

    # P_C(q) >= 0 at all 24 q; P_C(2) matches P_at_2 etc.
    nonneg_ok = True
    min_P = None
    for q in QS:
        for c in labels:
            v = P_of(c, q)
            nonneg_ok &= (v >= 0)
            min_P = v if min_P is None else min(min_P, v)
    R["checks"]["P_C_nonnegative_at_24q"] = check(nonneg_ok, "P_C(q) < 0 at some checked q")
    R["numbers"]["min_P_over_24q"] = min_P
    for q in (2, 3, 4, 5):
        ok = all(P_of(c, q) == pc[c]["P_at_%d" % q] for c in labels)
        R["checks"]["P_at_%d_matches_abcd" % q] = check(ok, "P_at_%d mismatch" % q)

    # cycle types -> pi_S
    pi = {}
    degree_ok = True
    for s in schemes:
        ct = census["cycle_types"][s]
        assert set(ct) == set(labels)
        pi[s] = {}
        for c in labels:
            seq = ct[c]
            degree_ok &= (sum(seq) == census["sizes"][s])
            pi[s][c] = seq.count(1)
        n_distinct = len(set(tuple(ct[c]) for c in labels))
        check(n_distinct == census["distinct_counts"][s],
              "distinct cycle type count mismatch for %s" % s)
    R["checks"]["cycle_type_degrees_match_sizes"] = check(
        degree_ok, "cycle type sum != scheme size")

    # independent consistency: permutation character from the W(E6) character table
    # (census 'row' index is 0-based; row 3 is the 6-dim chi6).
    cv = ch["character_values"]
    char_ok = ch["labels"] == labels and ch["degrees"][3] == 6
    for s in schemes:
        rec = {c: sum(d["multiplicity"] * cv[d["row"]][j]
                      for d in census["character_decompositions"][s])
               for j, c in enumerate(labels)}
        char_ok &= (rec == pi[s]) and all(v >= 0 for v in rec.values())
    R["checks"]["pi_matches_character_table_reconstruction"] = check(
        char_ok, "pi_S != character-table reconstruction for some S")
    R["checks"]["trace_equals_1_plus_chi6"] = check(
        all(pc[c]["trace"] == 1 + cv[3][j] for j, c in enumerate(labels)),
        "field_spectrum trace != 1 + chi6")
    R["checks"]["trace_equals_t1"] = check(
        all(pc[c]["trace"] == pc[c]["t1"] for c in labels), "trace != t1")
    R["checks"]["pi_lines27_matches_field_cycle_type_27"] = check(
        all(pi["lines27"][c] == sum(1 for x in pc[c]["cycle_type_27"] if x == 1)
            for c in labels), "pi_lines27 mismatch vs field_spectrum cycle_type_27")
    R["checks"]["pi_sixers72_matches_field_sixers_fixed"] = check(
        all(pi["sixers72"][c] == pc[c]["sixers_fixed"] for c in labels),
        "pi_sixers72 mismatch vs field_spectrum sixers_fixed")
    R["checks"]["pi_flags135_equals_pi_int135"] = check(
        all(pi["flags135"][c] == pi["int135"][c] for c in labels),
        "pi_flags135 != pi_int135")
    R["checks"]["pi_sixerline432_equals_pi_dsline432"] = check(
        all(pi["sixerline432"][c] == pi["dsline432"][c] for c in labels),
        "pi_sixerline432 != pi_dsline432")

    # zeta-function strings of the 6 incidence schemes encode the same cycle types
    def zeta_expr(ct):
        cnt = Counter(ct)
        return "1 / (" + "*".join(
            "(1-T^%s)%s" % (m, "" if k == 1 else "^%d" % k)
            for m, k in sorted(cnt.items())) + ")"

    zeta_ok = True
    for s, d in census["zeta_functions_of_incidence_schemes"].items():
        for c in labels:
            zeta_ok &= (d[c] == zeta_expr(census["cycle_types"][s][c]))
    R["checks"]["zeta_strings_match_cycle_types"] = check(zeta_ok, "zeta string mismatch")

    # Burnside: (1/W) sum |C| pi_S(C) = #orbits of W on S (1; 2 for pairs351)
    burn = {s: Fraction(sum(pc[c]["size"] * pi[s][c] for c in labels), W)
            for s in schemes}
    R["checks"]["burnside_mean_is_1_except_pairs_2"] = check(
        all(burn[s] == (2 if s == "pairs351" else 1) for s in schemes),
        "Burnside orbit count unexpected: %s" % {s: str(v) for s, v in burn.items()})
    R["numbers"]["burnside_orbits_on_S"] = {s: str(burn[s]) for s in schemes}

    # ------------------------------------------------- 2. moments and coeffs
    single = {}
    for s in schemes:
        single[s] = {
            "mean_coeffs": coeffs(pi[s]),
            "second_moment_coeffs": coeffs({c: pi[s][c] ** 2 for c in labels}),
            "trace_cross_coeffs": coeffs(
                {c: pc[c]["trace"] * pi[s][c] for c in labels}),
        }

    cross = {}
    for i, a in enumerate(schemes):
        for j in range(i, len(schemes)):
            b = schemes[j]
            cross[(a, b)] = coeffs({c: pi[a][c] * pi[b][c] for c in labels})

    cov = {}
    for (a, b), cr in cross.items():
        prod = poly_mul(single[a]["mean_coeffs"], single[b]["mean_coeffs"])
        cov[(a, b)] = [(cr[k] if k < 5 else Fraction(0)) - prod[k]
                       for k in range(9)]

    haar_mean = {s: single[s]["mean_coeffs"][0] for s in schemes}
    haar_var = {s: single[s]["second_moment_coeffs"][0] - haar_mean[s] ** 2
                for s in schemes}
    haar_cov = {k: cr[0] - haar_mean[k[0]] * haar_mean[k[1]]
                for k, cr in cross.items()}
    R["checks"]["haar_cross_all_positive_integers"] = check(
        all(cr[0].denominator == 1 and cr[0] >= 1 for cr in cross.values()),
        "Haar cross moment not a positive integer")
    R["checks"]["haar_cross_diag_equals_second_moment"] = check(
        all(cross[(s, s)][0] == single[s]["second_moment_coeffs"][0]
            for s in schemes), "diag Haar cross != Haar second moment")
    R["checks"]["haar_cov_strictly_positive"] = check(
        all(v > 0 for v in haar_cov.values()), "some Haar covariance <= 0")
    R["numbers"]["haar_cross_diag"] = {s: str(cross[(s, s)][0]) for s in schemes}
    R["numbers"]["haar_cross_min"] = str(min(cr[0] for cr in cross.values()))
    R["numbers"]["haar_cross_max"] = str(max(cr[0] for cr in cross.values()))
    corr_sq = {}
    for (a, b) in cross:
        if a == b:
            corr_sq[(a, b)] = Fraction(1)
        else:
            corr_sq[(a, b)] = haar_cov[(a, b)] ** 2 / (haar_var[a] * haar_var[b])

    # equivariant-isomorphic pairs: identical moment/covariance/correlation rows
    ord_s = {s: i for i, s in enumerate(schemes)}

    def pair_key(a, b):
        return (a, b) if ord_s[a] <= ord_s[b] else (b, a)

    iso_row_ok = True
    for a, b in (("int135", "flags135"), ("sixerline432", "dsline432")):
        for x in schemes:
            ka, kb = pair_key(a, x), pair_key(b, x)
            iso_row_ok &= (cross[ka] == cross[kb] and cov[ka] == cov[kb]
                           and corr_sq[ka] == corr_sq[kb])
    R["checks"]["iso_pairs_have_identical_cross_cov_corr_rows"] = check(
        iso_row_ok, "isomorphic pair rows differ")

    # ------------------------------------------------- compare against JSON
    def compare_coeffs(mine, theirs, tag):
        if len(mine) != len(theirs) or as_fracs(theirs) != mine:
            FAIL.append("coeff mismatch: " + tag)
            R["mismatches"].append(tag)

    for s in schemes:
        sj = ks["single"][s]
        for key in ("mean_coeffs", "second_moment_coeffs", "trace_cross_coeffs"):
            compare_coeffs(single[s][key], sj[key], "single/%s/%s" % (s, key))
        check(Fraction(sj["haar_mean"]) == single[s]["mean_coeffs"][0],
              "single haar_mean %s" % s)
        check(Fraction(sj["haar_second_moment"]) == single[s]["second_moment_coeffs"][0],
              "single haar_second_moment %s" % s)
        check(Fraction(sj["haar_trace_cross"]) == single[s]["trace_cross_coeffs"][0],
              "single haar_trace_cross %s" % s)
    R["checks"]["single_json_all_coefficients_match"] = check(
        not any(m.startswith("single/") for m in R["mismatches"]),
        "single JSON mismatch")
    R["checks"]["single_json_haar_fields_match"] = check(
        not any(m.startswith("single haar") for m in FAIL),
        "single haar JSON mismatch")

    cross_items = ks["cross_moments"]
    check(len(cross_items) == 55, "cross_moments length != 55")
    check([(p["a"], p["b"]) for p in cross_items] == list(cross),
          "cross_moments ordering/keyset mismatch")
    for p in cross_items:
        k = (p["a"], p["b"])
        if k in cross:
            compare_coeffs(cross[k], p["cross_moment_coeffs"], "cross/%s|%s" % k)
            check(Fraction(p["haar_cross"]) == cross[k][0],
                  "haar_cross mismatch %s|%s" % k)
    R["checks"]["cross_json_55_coefficients_match"] = check(
        not any(m.startswith("cross/") for m in R["mismatches"]),
        "cross JSON mismatch")
    R["checks"]["cross_json_haar_match"] = check(
        not any(m.startswith("haar_cross") for m in FAIL), "haar_cross JSON mismatch")

    cov_items = ks["covariance_pairs"]
    check(len(cov_items) == 55, "covariance_pairs length != 55")
    check([(p["a"], p["b"]) for p in cov_items] == list(cov),
          "covariance_pairs ordering/keyset mismatch")
    for p in cov_items:
        k = (p["a"], p["b"])
        if k in cov:
            compare_coeffs(cov[k], p["covariance_coeffs_u0_to_u8"],
                           "cov/%s|%s" % k)
    R["checks"]["covariance_json_55_arrays_match"] = check(
        not any(m.startswith("cov/") for m in R["mismatches"]),
        "covariance JSON mismatch")

    # closed means / Haar covariance / correlation JSON
    check(all(as_fracs(ks["closed_means"][s]) == single[s]["mean_coeffs"]
              for s in schemes), "closed_means != recomputed means")
    R["checks"]["closed_means_json_match"] = check(
        all(as_fracs(ks["closed_means"][s]) == single[s]["mean_coeffs"]
            for s in schemes), "closed_means != recomputed means")

    key_set = {"%s|%s" % k for k in cov}
    check(set(ks["haar_covariance"]) == key_set, "haar_covariance key set mismatch")
    cov_json_ok = True
    for k in cov:
        key = "%s|%s" % k
        try:
            v = Fraction(ks["haar_covariance"][key])
        except Exception:
            cov_json_ok = False
            continue
        cov_json_ok &= (v == haar_cov[k])
    R["checks"]["haar_covariance_json_exact_55"] = check(
        cov_json_ok, "haar_covariance JSON mismatch")

    check(set(ks["haar_correlation"]) == key_set, "haar_correlation key set mismatch")
    max_corr_diff = 0.0
    corr_json_ok = True
    for k in cov:
        key = "%s|%s" % k
        jf = float(ks["haar_correlation"][key])
        if k[0] == k[1]:
            exp_f = 1.0
        else:
            exp_f = float(haar_cov[k]) / math.sqrt(float(haar_var[k[0]] * haar_var[k[1]]))
        d = abs(jf - exp_f)
        max_corr_diff = max(max_corr_diff, d)
        corr_json_ok &= (d <= 1e-15) and (jf > 0)
        exact = sqrt_fraction(corr_sq[k])
        if exact is not None:
            corr_json_ok &= (jf == float(exact))
    R["checks"]["haar_correlation_json_55_matches_exact_sqrt"] = check(
        corr_json_ok, "haar_correlation JSON mismatch")
    R["numbers"]["max_abs_haar_corr_json_vs_exact_float"] = max_corr_diff

    # ------------------------------------------------- 3. Haar limits / claims
    R["checks"]["all_haar_covariances_integer"] = check(
        all(v.denominator == 1 for v in haar_cov.values()),
        "Haar covariance not integral")
    R["checks"]["all_haar_covariances_nonnegative"] = check(
        all(v >= 0 for v in haar_cov.values()), "negative Haar covariance")
    neg = [k for k, v in haar_cov.items() if v < 0]
    zero_offdiag = [k for k, v in haar_cov.items() if k[0] != k[1] and v == 0]
    R["numbers"]["haar_cov_min"] = str(min(haar_cov.values()))
    R["numbers"]["haar_cov_min_pairs"] = ["%s|%s" % k for k, v in haar_cov.items()
                                          if v == min(haar_cov.values())]
    R["numbers"]["haar_cov_offdiag_zero_count"] = len(zero_offdiag)
    R["numbers"]["haar_cov_negative_count"] = len(neg)

    R["checks"]["all_haar_correlations_positive"] = check(
        all(v > 0 for k, v in corr_sq.items() if k[0] != k[1]),
        "non-positive off-diagonal Haar correlation")
    R["checks"]["haar_corr_diagonal_1"] = check(
        all(corr_sq[(s, s)] == 1 and haar_cov[(s, s)] == haar_var[s]
            for s in schemes), "diagonal correlation/variance mismatch")
    R["checks"]["haar_cov_diag_equals_variance"] = check(
        all(haar_cov[(s, s)] == haar_var[s] for s in schemes),
        "diagonal cov != variance")

    min_sq = min(corr_sq.values())
    min_pairs = [k for k, v in corr_sq.items() if v == min_sq]
    R["checks"]["haar_min_corr_squared_is_1_8"] = check(
        min_sq == Fraction(1, 8), "min corr^2 != 1/8")
    R["checks"]["haar_min_corr_at_tri45_sixers72_uniquely"] = check(
        min_pairs == [("tri45", "sixers72")], "min corr pair not uniquely tri45-sixers72")
    R["numbers"]["haar_min_corr_squared"] = str(min_sq)
    R["numbers"]["haar_min_corr_pair"] = ["%s|%s" % k for k in min_pairs]
    min_corr_f = 1.0 / (2.0 * math.sqrt(2.0))
    R["numbers"]["haar_min_corr_float"] = min_corr_f
    R["checks"]["haar_min_corr_json_float_equals_1_over_2sqrt2"] = check(
        abs(float(ks["haar_correlation"]["tri45|sixers72"]) - min_corr_f) <= 1e-16
        and abs(float(ks["checks"]["haar_min_correlation_positive"]) - min_corr_f) <= 1e-16,
        "JSON min corr float != 1/(2 sqrt 2)")
    R["checks"]["k3070_min_corr_claim_1_over_2sqrt2"] = check(
        "1/(2√2)" in open(K3070, encoding="utf-8").read(), "K3070 min corr text missing")

    # special exact correlations
    def exact_corr(k):
        return sqrt_fraction(corr_sq[k])

    spec = {
        ("int135", "flags135"): Fraction(1),
        ("sixerline432", "dsline432"): Fraction(1),
        ("int135", "pairs351"): Fraction(13, 14),
    }
    for k, v in spec.items():
        R["checks"]["special_corr_%s_%s" % k] = check(
            corr_sq[k] == v * v and exact_corr(k) == v,
            "special corr mismatch %s: corr^2=%s" % (k, corr_sq[k]))
        R["numbers"]["special_corr_%s|%s" % k] = str(exact_corr(k))
    R["checks"]["k3070_pairs_int_corr_093_via_13_14"] = check(
        abs(float(Fraction(13, 14)) - 0.9285714285714286) < 1e-16,
        "13/14 float mismatch")

    R["numbers"]["haar_mean"] = {s: str(haar_mean[s]) for s in schemes}
    R["numbers"]["haar_variance"] = {s: str(haar_var[s]) for s in schemes}
    R["numbers"]["haar_cov"] = {"%s|%s" % k: str(v) for k, v in haar_cov.items()}
    R["numbers"]["haar_corr_squared"] = {"%s|%s" % k: str(v)
                                         for k, v in corr_sq.items()}

    # -------------------------------------------- 4. direct rational check 24q
    Pqs = {}
    for q in QS:
        Ps = {c: P_of(c, q) for c in labels}
        Pqs[q] = Ps
        check(sum(pc[c]["size"] * Ps[c] for c in labels) == W * q ** 4,
              "denominator != W q^4 at q=%d" % q)
        check(all(v >= 0 for v in Ps.values()), "negative P at q=%d" % q)
    R["checks"]["denominator_identity_at_24q"] = check(
        all(sum(pc[c]["size"] * Pqs[q][c] for c in labels) == W * q ** 4
            for q in QS), "denominator identity at 24q")

    counts = {"single_direct": 0, "single_vs_json": 0, "cross_direct": 0,
              "cross_vs_json": 0, "cov_direct": 0, "cov_vs_json": 0}
    direct_mism = []
    json_mism = []

    # 10 schemes x 3 moment kinds x 24 q
    single_weights = {}
    for s in schemes:
        single_weights[s] = {
            "mean_coeffs": pi[s],
            "second_moment_coeffs": {c: pi[s][c] ** 2 for c in labels},
            "trace_cross_coeffs": {c: pc[c]["trace"] * pi[s][c] for c in labels},
        }
    for s in schemes:
        for kind in ("mean_coeffs", "second_moment_coeffs", "trace_cross_coeffs"):
            w = single_weights[s][kind]
            mine_co = single[s][kind]
            json_co = as_fracs(ks["single"][s][kind])
            for q in QS:
                Ps = Pqs[q]
                direct = Fraction(sum(pc[c]["size"] * Ps[c] * w[c] for c in labels),
                                  W * q ** 4)
                counts["single_direct"] += 1
                if direct != eval_poly(mine_co, q):
                    direct_mism.append(["single", s, kind, q, str(direct)])
                counts["single_vs_json"] += 1
                if direct != eval_poly(json_co, q):
                    json_mism.append(["single-json", s, kind, q, str(direct)])

    # 55 pairs x 24 q: cross and cov
    for (a, b), w in (((a, b), {c: pi[a][c] * pi[b][c] for c in labels})
                      for i, a in enumerate(schemes)
                      for b in schemes[i:]):
        mine_cross = cross[(a, b)]
        json_cross = as_fracs(next(p for p in ks["cross_moments"]
                                   if p["a"] == a and p["b"] == b)["cross_moment_coeffs"])
        mine_cov = cov[(a, b)]
        json_cov = as_fracs(next(p for p in ks["covariance_pairs"]
                                 if p["a"] == a and p["b"] == b)["covariance_coeffs_u0_to_u8"])
        for q in QS:
            Ps = Pqs[q]
            d_cross = Fraction(sum(pc[c]["size"] * Ps[c] * w[c] for c in labels),
                               W * q ** 4)
            d_mean_a = Fraction(sum(pc[c]["size"] * Ps[c] * pi[a][c] for c in labels),
                                W * q ** 4)
            d_mean_b = Fraction(sum(pc[c]["size"] * Ps[c] * pi[b][c] for c in labels),
                                W * q ** 4)
            d_cov = d_cross - d_mean_a * d_mean_b
            counts["cross_direct"] += 1
            if d_cross != eval_poly(mine_cross, q):
                direct_mism.append(["cross", a, b, q, str(d_cross)])
            counts["cross_vs_json"] += 1
            if d_cross != eval_poly(json_cross, q):
                json_mism.append(["cross-json", a, b, q, str(d_cross)])
            counts["cov_direct"] += 1
            if d_cov != eval_poly(mine_cov, q):
                direct_mism.append(["cov", a, b, q, str(d_cov)])
            counts["cov_vs_json"] += 1
            if d_cov != eval_poly(json_cov, q):
                json_mism.append(["cov-json", a, b, q, str(d_cov)])

    R["numbers"]["direct_eval_counts"] = counts
    R["checks"]["direct_24q_polynomial_matches_exact_rational"] = check(
        direct_mism == [], "direct polynomial mismatch: %s" % direct_mism[:5])
    R["checks"]["json_24q_polynomial_matches_exact_rational"] = check(
        json_mism == [], "JSON polynomial mismatch: %s" % json_mism[:5])
    R["checks"]["json_mismatches_list_empty"] = check(ks["mismatches"] == [],
                                                      "JSON mismatches nonempty")

    # ---------------------------------------- 5. q=2 orbit-weighted census
    orbits = iso["orbits"]
    n_forms = iso["n_forms"]
    check(len(orbits) == 36, "orbit count != 36")
    R["numbers"]["q2"] = {"n_orbits": len(orbits), "n_forms": n_forms,
                          "sum_orbit_sizes": sum(o["size"] for o in orbits)}
    R["checks"]["q2_36_orbits_sum_to_n_forms"] = check(
        len(orbits) == 36 and sum(o["size"] for o in orbits) == n_forms,
        "orbit sizes do not sum to n_forms")
    R["checks"]["q2_n_forms_is_322560"] = check(n_forms == 322560, "n_forms != 322560")
    R["checks"]["q2_orbit_size_times_aut_order_20160"] = check(
        all(o["size"] * o["aut_order"] == 20160 for o in orbits),
        "orbit size * aut_order != 20160")
    per_class_forms = {c: sum(o["size"] for o in orbits if o["class"] == c)
                       for c in labels}
    R["checks"]["q2_orbit_class_sizes_match_spectrum_PC2"] = check(
        all(Fraction(per_class_forms[c]) ==
            Fraction(n_forms * pc[c]["size"] * P_of(c, 2), W * 16) for c in labels),
        "orbit class mass != |C|P_C(2)/(W 16)")
    R["checks"]["q2_orbit_class_sizes_match_per_class_forms"] = check(
        all(per_class_forms[c] == iso["per_class"][i]["forms"]
            for i, c in enumerate(labels)),
        "orbit class sizes != iso per_class forms")
    R["checks"]["q2_per_class_checks_all_true"] = check(
        all(iso["per_class"][i].get("forms_ok") is True and
            iso["per_class"][i].get("mass_ok") is True for i in range(25)),
        "some iso per_class check is not true")
    R["checks"]["q2_iso_all_checks_true"] = check(
        all(v is True or isinstance(v, (int, str, dict, list))
            for v in iso["checks"].values()) and
        all(v for v in iso["checks"].values() if isinstance(v, bool)),
        "iso checks false")

    orbit_single = {}
    for s in schemes:
        orbit_single[s] = {
            "mean": Fraction(sum(o["size"] * pi[s][o["class"]] for o in orbits), n_forms),
            "second": Fraction(sum(o["size"] * pi[s][o["class"]] ** 2
                                   for o in orbits), n_forms),
            "trace_cross": Fraction(sum(o["size"] * pc[o["class"]]["trace"] *
                                        pi[s][o["class"]] for o in orbits), n_forms),
        }
    orbit_cross = {}
    for i, a in enumerate(schemes):
        for b in schemes[i:]:
            orbit_cross[(a, b)] = Fraction(
                sum(o["size"] * pi[a][o["class"]] * pi[b][o["class"]]
                    for o in orbits), n_forms)
    orbit_cov = {}
    for (a, b) in orbit_cross:
        orbit_cov[(a, b)] = orbit_cross[(a, b)] - orbit_single[a]["mean"] * orbit_single[b]["mean"]

    q2_counts = {"single": 0, "cross": 0, "cov": 0}
    q2_mism = []
    for s in schemes:
        for okind, mine_key, json_key in (
                ("mean", "mean_coeffs", "mean_coeffs"),
                ("second", "second_moment_coeffs", "second_moment_coeffs"),
                ("trace_cross", "trace_cross_coeffs", "trace_cross_coeffs")):
            v = orbit_single[s][okind]
            q2_counts["single"] += 1
            if v != eval_poly(single[s][mine_key], 2):
                q2_mism.append(["orbit-single-vs-mine", s, okind, str(v)])
            if v != eval_poly(as_fracs(ks["single"][s][json_key]), 2):
                q2_mism.append(["orbit-single-vs-json", s, okind, str(v)])
            # direct P_C(2) sum, explicit denominator W*16
            w = single_weights[s][mine_key]
            direct = Fraction(sum(pc[c]["size"] * P_of(c, 2) * w[c] for c in labels),
                              W * 16)
            if v != direct:
                q2_mism.append(["orbit-single-vs-direct", s, okind, str(v)])
    for (a, b), v in orbit_cross.items():
        q2_counts["cross"] += 1
        if v != eval_poly(cross[(a, b)], 2):
            q2_mism.append(["orbit-cross-vs-mine", a, b, str(v)])
        jc = as_fracs(next(p for p in ks["cross_moments"]
                           if p["a"] == a and p["b"] == b)["cross_moment_coeffs"])
        if v != eval_poly(jc, 2):
            q2_mism.append(["orbit-cross-vs-json", a, b, str(v)])
        w = {c: pi[a][c] * pi[b][c] for c in labels}
        direct = Fraction(sum(pc[c]["size"] * P_of(c, 2) * w[c] for c in labels),
                          W * 16)
        if v != direct:
            q2_mism.append(["orbit-cross-vs-direct", a, b, str(v)])
    for (a, b), v in orbit_cov.items():
        q2_counts["cov"] += 1
        if v != eval_poly(cov[(a, b)], 2):
            q2_mism.append(["orbit-cov-vs-mine", a, b, str(v)])
        jv = as_fracs(next(p for p in ks["covariance_pairs"]
                           if p["a"] == a and p["b"] == b)["covariance_coeffs_u0_to_u8"])
        if v != eval_poly(jv, 2):
            q2_mism.append(["orbit-cov-vs-json", a, b, str(v)])

    R["numbers"]["q2_orbit_counts"] = q2_counts
    R["checks"]["q2_orbit_all_moments_match_polynomial_and_direct"] = check(
        q2_mism == [], "q2 orbit mismatch: %s" % q2_mism[:5])
    R["checks"]["json_q2_mismatches_list_empty"] = check(ks["q2_mismatches"] == [],
                                                         "JSON q2_mismatches nonempty")
    R["numbers"]["q2_orbit_stack_means"] = {s: str(orbit_single[s]["mean"]) for s in schemes}

    # uniform-over-isomorphism-class means at q=2
    unif = {s: Fraction(sum(pi[s][o["class"]] for o in orbits), len(orbits))
            for s in schemes}
    unif_expected = {"lines27": "16/9", "ds36": "13/9", "tri45": "9/4",
                     "sixers72": "11/6", "int135": "13/4", "skew216": "28/9",
                     "pairs351": "229/36", "flags135": "13/4",
                     "sixerline432": "91/18", "dsline432": "91/18"}
    R["checks"]["uniform_q2_matches_expected"] = check(
        all(unif[s] == Fraction(unif_expected[s]) for s in schemes),
        "uniform q2 mean mismatch")
    R["checks"]["uniform_q2_json_matches"] = check(
        all(Fraction(ks["uniform_over_iso_class_means_q2"][s]) == unif[s]
            for s in schemes), "uniform q2 JSON mismatch")
    R["numbers"]["uniform_q2"] = {s: str(unif[s]) for s in schemes}

    # ------------------------------------------ 6. parse and check K3070 text
    md = open(K3070, encoding="utf-8").read()
    mdlines = md.splitlines()
    text_checks = {"table_rows": 0, "table_bad": [], "cross_examples": 0,
                   "cross_bad": [], "corr_claims": 0, "corr_bad": [],
                   "q2_claims": 0, "q2_bad": []}

    def parse_vec(cell):
        m = re.search(r"\[([^\]]+)\]", cell)
        return [int(x) for x in m.group(1).replace("−", "-").replace(" ", "").split(",")]

    in_tab = False
    table = {}
    for line in mdlines:
        if line.startswith("| scheme |"):
            in_tab = True
            continue
        if in_tab:
            if not line.startswith("|"):
                break
            cells = [x.strip() for x in line.strip().strip("|").split("|")]
            if cells[0] == "scheme" or cells[0].startswith("---"):
                continue
            table[cells[0]] = {"size": int(cells[1]),
                               "mean": parse_vec(cells[2]),
                               "second": parse_vec(cells[3]),
                               "trace_cross": parse_vec(cells[4])}
    check(set(table) == set(schemes),
          "K3070 table schemes mismatch: %s" % sorted(table))
    for s in schemes:
        if s not in table:
            continue
        text_checks["table_rows"] += 1
        row = table[s]
        good = (row["size"] == census["sizes"][s] and
                as_fracs(row["mean"]) == single[s]["mean_coeffs"] and
                as_fracs(row["second"]) == single[s]["second_moment_coeffs"] and
                as_fracs(row["trace_cross"]) == single[s]["trace_cross_coeffs"])
        if not good:
            text_checks["table_bad"].append(s)
    R["checks"]["k3070_table_all_10_rows_match"] = check(
        text_checks["table_rows"] == 10 and not text_checks["table_bad"],
        "K3070 table mismatch: %s" % text_checks["table_bad"])

    # cross examples in K3070 text
    pos = {s: i for i, s in enumerate(schemes)}
    for m in re.finditer(r"([a-z0-9]+)×([a-z0-9]+) \[([^\]]+)\]", md):
        a = ALIAS.get(m.group(1))
        b = ALIAS.get(m.group(2))
        if a is None or b is None:
            continue
        vals = [int(x) for x in m.group(3).replace("−", "-").replace(" ", "").split(",")]
        key = (a, b) if pos[a] <= pos[b] else (b, a)
        text_checks["cross_examples"] += 1
        if as_fracs(vals) != cross[key]:
            text_checks["cross_bad"].append((m.group(0), str(cross[key])))
    R["checks"]["k3070_cross_examples_match"] = check(
        text_checks["cross_examples"] == 6 and not text_checks["cross_bad"],
        "K3070 cross example mismatch: %s" % text_checks["cross_bad"])

    # correlation upper-triangle excerpt in K3070
    try:
        i0 = next(i for i, l in enumerate(mdlines) if "Haar 相関行列 (対称):" in l)
        i1 = next(i for i, l in enumerate(mdlines) if "(完全行列は" in l)
        seg = "\n".join(mdlines[i0 + 1:i1])
        bullets = [b.strip() for b in re.split(r"(?m)^\s*-\s+", seg) if b.strip()]
        corr_claims = {}
        for b in bullets:
            head, rest = b.split(":", 1)
            src = ALIAS.get(head.strip())
            if src is None:
                continue
            for ent in re.split(r",\s*", rest.replace("\n", " ").strip()):
                ent = ent.strip()
                if not ent:
                    continue
                name, val = ent.split()
                dst = ALIAS.get(name.replace("*", ""))
                if dst is None:
                    continue
                v = val.replace("*", "")
                if v.startswith("."):
                    v = "0" + v
                corr_claims[(src, dst)] = v
        for (a, b), v in corr_claims.items():
            key = (a, b) if pos[a] <= pos[b] else (b, a)
            exact_f = float(sqrt_fraction(corr_sq[key])) if sqrt_fraction(corr_sq[key]) is not None \
                else float(haar_cov[key]) / math.sqrt(float(haar_var[a] * haar_var[b]))
            text_checks["corr_claims"] += 1
            if ("%.2f" % exact_f) != v:
                text_checks["corr_bad"].append((a, b, v, "%.2f" % exact_f))
        R["numbers"]["k3070_corr_claims_parsed"] = len(corr_claims)
        # K3070 says "上三角の抜粋" (excerpt): it lists 38 entries (it omits the
        # dsline column except sixerline-dsline, which is stated explicitly).
        R["checks"]["k3070_corr_upper_triangle_excerpt_claims_match"] = check(
            len(corr_claims) == 38 and not text_checks["corr_bad"],
            "K3070 corr claims mismatch: %s" % text_checks["corr_bad"])
    except StopIteration:
        check(False, "could not locate K3070 correlation section")

    # q=2 stack vs uniform paragraph in K3070
    try:
        i2 = next(i for i, l in enumerate(mdlines)
                  if "q=2 の stack 平均 vs 一様-over-iso 平均" in l)
        i3 = next(i for i, l in enumerate(mdlines) if "一様平均は 10 集合" in l)
        seg2 = "\n".join(mdlines[i2:i3])
        pairs = re.findall(r"([a-z0-9]+) ([0-9/]+) vs ([0-9/]+)", seg2)
        text_checks["q2_claims"] = len(pairs)
        for name, sv, uv in pairs:
            s = ALIAS[name]
            if Fraction(sv) != eval_poly(single[s]["mean_coeffs"], 2) or \
                    Fraction(uv) != unif[s]:
                text_checks["q2_bad"].append((name, sv, uv))
        R["checks"]["k3070_q2_stack_uniform_claims_match"] = check(
            len(pairs) == 10 and not text_checks["q2_bad"],
            "K3070 q2 claims mismatch: %s" % text_checks["q2_bad"])
    except StopIteration:
        check(False, "could not locate K3070 q2 paragraph")

    R["numbers"]["k3070_text_checks"] = text_checks

    # closed-form means exactly as written in K3070 (q^-0 ... q^-4)
    exp_mean_arrays = {
        "lines27": ["1", "0", "0", "0", "0"],
        "ds36": ["1", "-1", "0", "0", "0"],
        "tri45": ["1", "0", "0", "0", "0"],
        "sixers72": ["1", "-1", "0", "0", "1"],
        "int135": ["1", "0", "0", "0", "0"],
        "skew216": ["1", "-1", "0", "0", "1"],
        "pairs351": ["2", "-1", "0", "0", "1"],
        "flags135": ["1", "0", "0", "0", "0"],
        "sixerline432": ["1", "-1", "1", "-1", "2"],
        "dsline432": ["1", "-1", "1", "-1", "2"],
    }
    R["checks"]["closed_form_means_from_K3070_match"] = check(
        all(single[s]["mean_coeffs"] == as_fracs(exp_mean_arrays[s])
            for s in schemes), "closed-form means mismatch")

    # consistency of the self-reported JSON checks block with this recomputation
    chk = ks["checks"]
    expected_self = {
        "coefficient_formula_matches_direct_24q": direct_mism == [],
        "q2_orbit_weighted_matches": q2_mism == [],
        "closed_means_expected":
            all(single[s]["mean_coeffs"] == as_fracs(exp_mean_arrays[s])
                for s in schemes),
        "all_haar_covariances_nonnegative":
            all(v >= 0 for v in haar_cov.values()),
        "haar_corr_flags135_int135_equals_1":
            corr_sq[("int135", "flags135")] == 1,
        "haar_corr_sixerline_dsline_equals_1":
            corr_sq[("sixerline432", "dsline432")] == 1,
        "uniform_q2_means_known":
            all(unif[s] == Fraction(unif_expected[s]) for s in schemes),
        "all_haar_correlations_positive":
            all(v > 0 for k, v in corr_sq.items() if k[0] != k[1]),
    }
    self_ok = all(chk.get(k) == v for k, v in expected_self.items())
    self_ok &= abs(float(chk["haar_corr_pairs351_int135"]) -
                   float(Fraction(13, 14))) <= 1e-15
    self_ok &= abs(float(chk["haar_min_correlation_positive"]) -
                   min_corr_f) <= 1e-15
    R["checks"]["json_checks_block_matches_recomputation"] = check(
        self_ok, "self-reported checks block inconsistent with recomputation")
    R["numbers"]["self_reported_checks_expected"] = expected_self

    selected_keys = [("lines27", "lines27"), ("sixers72", "sixers72"),
                     ("int135", "skew216"), ("int135", "flags135"),
                     ("sixerline432", "dsline432"), ("tri45", "sixers72"),
                     ("int135", "pairs351"), ("lines27", "ds36")]
    sel_out = {}
    for k in selected_keys:
        prod = poly_mul(single[k[0]]["mean_coeffs"], single[k[1]]["mean_coeffs"])
        jc = as_fracs(next(p for p in ks["covariance_pairs"]
                           if p["a"] == k[0] and p["b"] == k[1])
                      ["covariance_coeffs_u0_to_u8"])
        sel_out["%s|%s" % k] = {
            "mean_product": [str(x) for x in prod],
            "cross": [str(x) for x in cross[k]],
            "cov": [str(x) for x in cov[k]],
            "cov_json_equal": jc == cov[k],
        }
    R["numbers"]["selected_cov_arrays"] = sel_out

    # ------------------------------------------------- 7. extras / metadata
    # finite-q covariances: supplementary (K3070 explicitly leaves this unverified)
    fin = {"q2_min_cov": None, "q2_min_corr": None, "all_24q_cov_nonneg": True,
           "all_24q_corr_positive": True, "min_cov_24q": None}
    worst = None
    min_corr_sq_24q = None
    worst_corr = None
    for q in QS:
        for (a, b), co in cov.items():
            v = eval_poly(co, q)
            if v < 0:
                fin["all_24q_cov_nonneg"] = False
            if fin["min_cov_24q"] is None or v < fin["min_cov_24q"]:
                fin["min_cov_24q"] = v
                worst = (a, b, q, v)
            va = eval_poly(cov[(a, a)], q)
            vb = eval_poly(cov[(b, b)], q)
            if a != b:
                if v <= 0:
                    fin["all_24q_corr_positive"] = False
                else:
                    csq = v * v / (va * vb)
                    if min_corr_sq_24q is None or csq < min_corr_sq_24q:
                        min_corr_sq_24q = csq
                        worst_corr = (a, b, q)
    fin["all_24q_cov_strictly_positive"] = all(
        eval_poly(co, q) > 0 for q in QS for co in cov.values())
    fin["min_cov_24q"] = str(fin["min_cov_24q"])
    fin["min_cov_24q_pair"] = "%s|%s@q=%s" % worst[:3]
    fin["min_corr_sq_24q"] = str(min_corr_sq_24q)
    fin["min_corr_24q"] = math.sqrt(float(min_corr_sq_24q))
    fin["min_corr_24q_pair"] = "%s|%s@q=%s" % worst_corr
    q2v = {k: eval_poly(v, 2) for k, v in cov.items()}
    fin["q2_min_cov"] = str(min(q2v.values()))
    fin["q2_min_cov_pairs"] = ["%s|%s" % k for k, v in q2v.items()
                               if v == min(q2v.values())]
    q2corr = {}
    for (a, b), v in q2v.items():
        q2corr[(a, b)] = Fraction(1) if a == b else (v * v) / (
            q2v[(a, a)] * q2v[(b, b)])
    minq2c = min(q2corr.values())
    fin["q2_min_corr"] = math.sqrt(float(minq2c))
    fin["q2_min_corr_pairs"] = ["%s|%s" % k for k, v in q2corr.items()
                                if v == minq2c]
    fin["q2_all_cov_nonneg"] = all(v >= 0 for v in q2v.values())
    R["numbers"]["finite_q_supplement"] = fin

    # metadata nits (not numerical failures)
    chk = ks["checks"]
    n_bool = sum(1 for v in chk.values() if isinstance(v, bool))
    n_true = sum(1 for v in chk.values() if v is True)
    R["numbers"]["checks_dict"] = {"n_keys": len(chk), "n_bool": n_bool,
                                   "n_true_bool": n_true,
                                   "non_bool_keys": [k for k, v in chk.items()
                                                     if not isinstance(v, bool)]}
    if "checks 9 all True" in md:
        NOTES.append("K3070 artifact note says 'checks 9 all True'.")
    if "追加予定" in md and "CFGSTAT10" in open(
            os.path.join(EXP, "run.py"), encoding="utf-8").read():
        NOTES.append("K3070 artifact note for run.py says 'CFGSTAT10/* ゲート (追加予定)', "
                     "but run.py already contains gate_config_stats_10sets() with three "
                     "CFGSTAT10 gates (body says gates exist). Stale note only.")
    if not NOTES:
        NOTES.append("No metadata discrepancy against the current K3070 (sha256 %s)."
                     % R["inputs"]["K3070.md"]["sha256"])

    # ------------------------------------------------------ summary / write
    R["checks"]["all_passed"] = not FAIL
    R["failures"] = FAIL
    R["notes"] = NOTES

    # matrices as plain lists for the report
    pos_all = {s: i for i, s in enumerate(schemes)}

    def key_of(a, b):
        return (a, b) if pos_all[a] <= pos_all[b] else (b, a)

    R["numbers"]["haar_corr_matrix_10x10"] = [
        [("%.15g" % (float(sqrt_fraction(corr_sq[key_of(a, b)]))
                     if sqrt_fraction(corr_sq[key_of(a, b)]) is not None
                     else float(haar_cov[key_of(a, b)]) /
                     math.sqrt(float(haar_var[a] * haar_var[b]))))
         for b in schemes] for a in schemes]
    R["numbers"]["haar_cov_matrix_10x10"] = [
        [str(haar_cov[key_of(a, b)]) for b in schemes] for a in schemes]

    with open(os.path.join(DST, "stats10_verify_results.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(R, fh, indent=1, sort_keys=True, ensure_ascii=False)
        fh.write("\n")

    print("=" * 72)
    print("VERDICT:", "ALL CHECKS PASSED" if not FAIL else "FAILURES: %d" % len(FAIL))
    print("checks:", sum(1 for v in R["checks"].values() if v is True), "true /",
          len(R["checks"]), "total")
    for i, f in enumerate(FAIL):
        print("FAIL[%d]: %s" % (i, f))
    print("direct eval counts:", counts, "mismatches:",
          len(direct_mism), len(json_mism))
    print("q2 orbit counts:", q2_counts, "mismatches:", len(q2_mism))
    print("min Haar corr^2:", min_sq, "pair:", min_pairs,
          "float:", min_corr_f)
    print("Haar cov min:", min(haar_cov.values()), "neg:",
          sum(1 for v in haar_cov.values() if v < 0))
    print("uniform q2:", {s: str(unif[s]) for s in schemes})
    print("finite q supplement:", {k: v for k, v in fin.items()
                                   if k != "all_24q_corr_positive"})
    print("notes:", NOTES)
    print("wrote", os.path.join(DST, "stats10_verify_results.json"))


if __name__ == "__main__":
    main()
