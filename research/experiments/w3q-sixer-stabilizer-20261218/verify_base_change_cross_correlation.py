#!/usr/bin/env python
"""Independent verification of K3074 (base_change_cross_correlation).

Run from anywhere; reads only (never writes) inside the repository.
Writes results JSON into C:\\Users\\yuubi\\zeta_round8.

Own implementation from the mathematical definitions:
  pi_S(C)       = #1-cycles of the cycle type of C on scheme S
  pi_T(C^d)     = #1-cycles of the d-th power; independently = sum_{m|d} m c_m
  P_C(q)        = q^4 + a q^3 + b q^2 + c q + d
  A_d(S,T;q)    = sum_C |C| P_C(q) pi_S(C) pi_T(C^d) / (51840 q^4)
  M_d(T;q)      = E[pi_T(C^d)],  m1(S) = E[pi_S]
  Cov = A - m1 M_d, corr = Cov / sqrt(Var(pi_S) Var(pi_T(C^d))).

Data sources (read-only):
  output/field_spectrum.json, output/we6_set_census.json,
  output/f2_isomorphism_classes.json, output/config_stats_10sets.json,
  output/base_change_correlation.json, output/w_e6_character_table.json,
  output/class_power_map.json, and the target JSON itself.
"""
import hashlib
import json
import math
import os
import sys
from collections import Counter, defaultdict
from fractions import Fraction

REPO = r"C:\Users\yuubi\ghq\github.com\yuubinnkyoku\kyouen-researches"
EXP = os.path.join(REPO, "research", "experiments", "w3q-sixer-stabilizer-20261218")
OUT = os.path.join(EXP, "output")
SCRATCH = r"C:\Users\yuubi\zeta_round8"
W = 51840
QS = [2, 3, 4, 5, 7, 8, 9, 11, 13, 16, 17, 19, 23, 25, 27, 29, 31, 32, 37,
      41, 43, 49, 64, 128]
DS = list(range(2, 13))
TARGET = "base_change_cross_correlation.json"


def load(name):
    with open(os.path.join(OUT, name), encoding="utf-8") as fh:
        return json.load(fh)


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def fracs(xs):
    return [Fraction(x) for x in xs]


def main():
    tgt = load(TARGET)
    fs = load("field_spectrum.json")
    cen = load("we6_set_census.json")
    iso = load("f2_isomorphism_classes.json")
    k3070 = load("config_stats_10sets.json")
    k3073 = load("base_change_correlation.json")
    char = load("w_e6_character_table.json")
    pmap = load("class_power_map.json")

    res = {"title": "Independent verification of K3074 base_change_cross_correlation",
           "repo": REPO, "read_only": True}
    fail = []

    def check(name, ok, detail=None):
        res[name] = {"ok": bool(ok)}
        if detail is not None:
            res[name]["detail"] = detail
        if not ok:
            fail.append(name)
        return bool(ok)

    # ---------- 0. file identity ----------
    files = {}
    for n in [TARGET, "field_spectrum.json", "we6_set_census.json",
              "f2_isomorphism_classes.json", "config_stats_10sets.json",
              "base_change_correlation.json", "w_e6_character_table.json",
              "class_power_map.json"]:
        p = os.path.join(OUT, n)
        files[n] = {"sha256": sha256(p), "bytes": os.path.getsize(p)}
    for n in ["base_change_cross_correlation.py", "base_change_cross_correlation.log"]:
        p = os.path.join(EXP, "output", n) if n.endswith(".log") else os.path.join(EXP, n)
        files[n] = {"sha256": sha256(p), "bytes": os.path.getsize(p)}
    res["inputs"] = files

    # ---------- 1. source sanity ----------
    pc_list = fs["per_class"]
    pc = {e["short_label"]: e for e in pc_list}
    labels = sorted(pc, key=lambda c: int(c[1:]))
    schemes = list(cen["schemes"])
    sizes = {s: int(cen["sizes"][s]) for s in schemes}
    ct = cen["cycle_types"]
    res["source_sanity"] = {}

    check("src_25_classes_labels_C1_C25",
          labels == ["C%d" % i for i in range(1, 26)] and len(pc_list) == 25,
          labels)
    check("src_sum_class_sizes_51840",
          sum(pc[c]["size"] for c in labels) == W,
          sum(pc[c]["size"] for c in labels))
    check("src_10_schemes",
          len(schemes) == 10 and len(set(schemes)) == 10, schemes)

    # all cycle-type lists are partitions of the scheme degree and their lcm
    # is the W(E6) class order (no 7- or 11-cycles are possible).
    ct_ok = True
    lcm_ok = True
    ct27_ok = True
    bad_ct = []
    for s in schemes:
        if set(ct[s]) != set(labels):
            ct_ok = False
        for c in labels:
            cyc = ct[s][c]
            if sum(cyc) != sizes[s] or any((not isinstance(x, int)) or x < 1 for x in cyc):
                ct_ok = False
                bad_ct.append([s, c, "sum/parts"])
            l = 1
            for m in cyc:
                l = l * m // math.gcd(l, m)
            if l != pc[c]["order"]:
                lcm_ok = False
                bad_ct.append([s, c, "lcm", l, pc[c]["order"]])
    for c in labels:
        a = sorted(ct["lines27"][c], reverse=True)
        b = sorted(pc[c]["cycle_type_27"], reverse=True)
        if a != b:
            ct27_ok = False
    check("src_cycle_types_partition_degrees", ct_ok, bad_ct[:10])
    check("src_cycle_lcm_equals_class_order", lcm_ok, bad_ct[:10])
    check("src_lines27_cycle_types_match_field_spectrum", ct27_ok)

    # order histogram: no class order divisible by 7 or 11, all divide 360.
    orders = sorted(set(pc[c]["order"] for c in labels))
    check("src_class_orders_divide_360_no_7_11",
          all(360 % o == 0 for o in orders) and all(o % 7 and o % 11 for o in orders),
          orders)

    # P_C(q) identity and non-negativity at all 24 q.
    q_ident = {}
    p_ok = True
    p_nonneg = True
    for q in QS:
        tot = 0
        for c in labels:
            a, b, cc, dd = pc[c]["abcd"]
            P = q ** 4 + a * q ** 3 + b * q ** 2 + cc * q + dd
            if P < 0:
                p_nonneg = False
            tot += pc[c]["size"] * P
        q_ident[q] = {"sum": tot, "expected": W * q ** 4, "ok": tot == W * q ** 4}
        p_ok = p_ok and (tot == W * q ** 4)
    check("src_P_C_q_identity_all_24q", p_ok and p_nonneg,
          {"all_sum_ok": p_ok, "all_nonnegative": p_nonneg,
           "first_failure": next((q for q in QS if not q_ident[q]["ok"]), None)})

    # permutation characters: fixed counts pi_S(C) from cycle types vs
    # irreducible character values and the stored decompositions.
    cv = char["character_values"]
    c_labels = char["labels"]
    char_ok = c_labels == labels and len(cv) == 25
    char_mism = []
    if char_ok:
        for s in schemes:
            dec = cen["character_decompositions"][s]
            for j, c in enumerate(labels):
                val = sum(e["multiplicity"] * cv[e["row"]][j] for e in dec)
                if val != ct[s][c].count(1):
                    char_mism.append([s, c, val, ct[s][c].count(1)])
    check("src_fixed_counts_match_character_decomposition",
          char_ok and not char_mism,
          {"n_checked": 250, "mismatches": len(char_mism), "first": char_mism[:5]})

    # cycle-power consistency against class_power_map (d = 2..6, 8..10, 12);
    # d = 7,11: all class orders are coprime to d and have no 7/11-cycles, so
    # C^d has the same cycle type (checked explicitly just below).
    power = pmap["power"]
    def power_class(c, d):
        if d in (2, 3, 4, 5, 6):
            return power[str(d)][c]
        if d == 8:
            return power["2"][power["4"][c]]
        if d == 9:
            return power["3"][power["3"][c]]
        if d == 10:
            return power["2"][power["5"][c]]
        if d == 12:
            return power["2"][power["6"][c]]
        return None

    pw_mism = []
    pw_n = 0
    for d in (2, 3, 4, 5, 6, 8, 9, 10, 12):
        for T in schemes:
            for c in labels:
                D = power_class(c, d)
                pid = sum(m for m in ct[T][c] if d % m == 0)
                if ct[T][D].count(1) != pid:
                    pw_mism.append([d, T, c, D, ct[T][D].count(1), pid])
                pw_n += 1
    check("src_power_map_character_consistency",
          not pw_mism, {"n_checked": pw_n, "mismatches": len(pw_mism),
                        "first": pw_mism[:5]})

    # ---------- 2. own power / cycle / moment computation ----------
    def pi(s, c):
        return ct[s][c].count(1)

    def pid_formula(s, c, d):
        return sum(m for m in ct[s][c] if d % m == 0)

    def pid_by_expansion(s, c, d):
        # explicitly raise every cycle of g to the d-th power:
        # an m-cycle splits into gcd(m,d) cycles of length m/gcd(m,d).
        n1 = 0
        for m in ct[s][c]:
            g = math.gcd(m, d)
            if m // g == 1:
                n1 += g
        return n1

    # verify the two independent power computations for every (s,c,d)
    power_mism = []
    for d in DS:
        for s in schemes:
            for c in labels:
                a = pid_formula(s, c, d)
                b = pid_by_expansion(s, c, d)
                if a != b:
                    power_mism.append([d, s, c, a, b])
    check("own_power_formula_equals_cycle_expansion",
          not power_mism, {"n_checked": len(DS) * 250, "mismatches": len(power_mism)})

    def poly_coeffs(c):
        a, b, cc, dd = pc[c]["abcd"]
        return [1, a, b, cc, dd]        # coefficients of q^4, q^3, q^2, q, 1

    def Pval(c, q):
        a, b, cc, dd = pc[c]["abcd"]
        return q ** 4 + a * q ** 3 + b * q ** 2 + cc * q + dd

    m1 = {s: Fraction(sum(pc[c]["size"] * pi(s, c) for c in labels), W) for s in schemes}
    v1 = {s: Fraction(sum(pc[c]["size"] * pi(s, c) ** 2 for c in labels), W) - m1[s] ** 2
          for s in schemes}
    # number of orbits = mean number of fixed points (Burnside)
    orbits_expected = {s: int(m1[s]) for s in schemes}

    per_d = {}
    mism = {"corr": [], "cov": [], "coeffs": [], "key_missing": []}
    max_corr_diff = 0.0
    max_corr_diff_at = None
    corr_checked = 0
    cov_ok = coeff_entries_ok = coeff_arrays_ok = 0
    sign_census = {"positive": 0, "zero": 0, "negative": 0}
    sign_by_d = {}
    zeros = []
    all_neg = []
    row_neg = defaultdict(lambda: defaultdict(int))
    row_zero = defaultdict(lambda: defaultdict(int))
    row_pos = defaultdict(lambda: defaultdict(int))

    for d in DS:
        md = {t: Fraction(sum(pc[c]["size"] * pid_formula(t, c, d) for c in labels), W)
              for t in schemes}
        vd = {t: Fraction(sum(pc[c]["size"] * pid_formula(t, c, d) ** 2 for c in labels), W)
              - md[t] ** 2 for t in schemes}
        if any(vd[t] <= 0 for t in schemes):
            fail.append("nonpositive_vd_d%d" % d)

        # coefficients of M_d(T;q) (unused by target but needed for K3073 diag)
        mean_coeffs = {}
        for t in schemes:
            mean_coeffs[t] = [Fraction(sum(pc[c]["size"] * poly_coeffs(c)[k]
                                           * pid_formula(t, c, d) for c in labels), W)
                              for k in range(5)]
            assert mean_coeffs[t][0] == md[t]

        dcorr = {}
        dcov = {}
        dcoef = {}
        for s in schemes:
            for t in schemes:
                key = "%s|%s" % (s, t)
                w = {c: pi(s, c) * pid_formula(t, c, d) for c in labels}
                co = [Fraction(sum(pc[c]["size"] * poly_coeffs(c)[k] * w[c]
                                   for c in labels), W) for k in range(5)]
                A0 = co[0]
                cv = A0 - m1[s] * md[t]
                corr = float(cv) / math.sqrt(float(v1[s] * vd[t]))
                dcorr[key] = corr
                dcov[key] = str(cv)
                dcoef[key] = [str(x) for x in co]

                # compare against target
                kp = tgt["per_d"][str(d)]["correlation"]
                if key not in kp:
                    mism["key_missing"].append([d, key])
                else:
                    diff = abs(kp[key] - corr)
                    corr_checked += 1
                    if diff > max_corr_diff:
                        max_corr_diff = diff
                        max_corr_diff_at = [d, s, t, kp[key], corr]
                    if diff > 1e-12:
                        mism["corr"].append([d, s, t, kp[key], corr, diff])
                ts = tgt["per_d"][str(d)]["haar_covariance"]
                if ts.get(key) != dcov[key]:
                    mism["cov"].append([d, s, t, ts.get(key), dcov[key]])
                else:
                    cov_ok += 1
                tc = tgt["per_d"][str(d)]["cross_coeffs"]
                if tc.get(key) != dcoef[key]:
                    mism["coeffs"].append([d, s, t, tc.get(key), dcoef[key]])
                else:
                    coeff_arrays_ok += 1
                    coeff_entries_ok += 5

                # sign census from exact rational covariance
                if cv > 0:
                    sign = "positive"
                    row_pos[d][s] += 1
                elif cv < 0:
                    sign = "negative"
                    row_neg[d][s] += 1
                    all_neg.append([d, s, t, corr, str(cv)])
                else:
                    sign = "zero"
                    row_zero[d][s] += 1
                    zeros.append([d, s, t])
                sign_census[sign] += 1
                # float sign must agree with exact sign
                if (cv > 0 and not corr > 0) or (cv < 0 and not corr < 0) or (cv == 0 and corr != 0.0):
                    fail.append("float_sign_mismatch_%s_%d" % (key, d))

        # direct 24-q evaluation for this d: compare to recomputed coefficients
        # (and require the denominator identity to hold exactly).
        direct_bad = []
        direct_n = 0
        for s in schemes:
            for t in schemes:
                w = {c: pi(s, c) * pid_formula(t, c, d) for c in labels}
                co = [Fraction(x) for x in dcoef["%s|%s" % (s, t)]]
                for q in QS:
                    den = sum(pc[c]["size"] * Pval(c, q) for c in labels)
                    num = sum(pc[c]["size"] * Pval(c, q) * w[c] for c in labels)
                    direct = Fraction(num, den)
                    via = sum(co[k] / q ** k for k in range(5))
                    direct_n += 1
                    if direct != via or den != W * q ** 4:
                        direct_bad.append([d, s, t, q])
        sign_by_d[str(d)] = {
            "positive": sum(row_pos[d].values()),
            "zero": sum(row_zero[d].values()),
            "negative": sum(row_neg[d].values()),
        }

        per_d[str(d)] = {
            "m_d": {t: str(md[t]) for t in schemes},
            "v_d": {t: str(vd[t]) for t in schemes},
            "mean_d_coeffs": {t: [str(x) for x in mean_coeffs[t]] for t in schemes},
            "correlation": dcorr,
            "haar_covariance": dcov,
            "cross_coeffs": dcoef,
            "direct_24q": {"n": direct_n, "mismatches": len(direct_bad),
                           "first": direct_bad[:5]},
        }
        if direct_bad:
            fail.append("direct_24q_d%d" % d)

    res["own"] = {
        "m1": {s: str(m1[s]) for s in schemes},
        "v1": {s: str(v1[s]) for s in schemes},
        "orbits_inferred_from_m1": orbits_expected,
        "sign_census": sign_census,
        "sign_by_d": sign_by_d,
        "negative_counts_by_d": {str(d): sum(row_neg[d].values()) for d in DS
                                 if sum(row_neg[d].values())},
        "zero_counts_by_d": {str(d): sum(row_zero[d].values()) for d in DS
                             if sum(row_zero[d].values())},
        "negative_rows_by_d": {str(d): {s: row_neg[d][s] for s in schemes if row_neg[d][s]}
                               for d in DS if sum(row_neg[d].values())},
        "zero_rows_by_d": {str(d): {s: row_zero[d][s] for s in schemes if row_zero[d][s]}
                           for d in DS if sum(row_zero[d].values())},
        "zero_cases": zeros,
        "diagonal_negatives": sorted([[d, s, float(per_d[str(d)]["correlation"]["%s|%s" % (s, s)])]
                                       for d in DS for s in schemes
                                       if Fraction(per_d[str(d)]["haar_covariance"]["%s|%s" % (s, s)]) < 0]),
        "per_d": per_d,
    }

    # ---------- 3. verdicts on the seven claimed facts ----------
    claims = {}
    claims["claim1_sign_census"] = sign_census == {"positive": 993, "zero": 14, "negative": 93}
    res["claim1_sign_census"] = {
        "ok": claims["claim1_sign_census"], "recomputed": sign_census,
        "expected": {"positive": 993, "zero": 14, "negative": 93},
    }
    if not claims["claim1_sign_census"]:
        fail.append("claim1_sign_census")

    neg_counts = {d: sum(row_neg[d].values()) for d in DS if sum(row_neg[d].values())}
    claims["claim2_negative_only_d5_d9_d10"] = (
        neg_counts == {5: 38, 9: 45, 10: 10}
        and all(sign_by_d[str(d)]["negative"] == 0 for d in DS if d not in (5, 9, 10))
        and all(sign_by_d[str(d)]["positive"] == 100 for d in DS if d not in (5, 9, 10))
    )
    res["claim2_negative_only_d5_d9_d10"] = {
        "ok": claims["claim2_negative_only_d5_d9_d10"],
        "negative_counts_by_d": {str(k): v for k, v in neg_counts.items()},
        "all_other_d_all_100_positive": all(sign_by_d[str(d)]["positive"] == 100
                                            for d in DS if d not in (5, 9, 10)),
        "sign_by_d": sign_by_d,
    }
    if not claims["claim2_negative_only_d5_d9_d10"]:
        fail.append("claim2_negative_only_d5_d9_d10")

    # claim 3: negative rows and zero counts
    exp_neg_rows = {
        5: {"tri45": 10, "int135": 10, "flags135": 10, "pairs351": 8},
        9: {"lines27": 10, "ds36": 8, "int135": 7, "flags135": 7,
            "tri45": 7, "pairs351": 6},
        10: {"tri45": 10},
    }
    exp_zero = {5: 1, 9: 13}
    got_neg_rows = {d: {s: row_neg[d][s] for s in schemes if row_neg[d][s]}
                    for d in (5, 9, 10)}
    got_zero_counts = {d: sum(row_zero[d].values()) for d in DS if sum(row_zero[d].values())}
    other_rows_nonneg = all(row_neg[d][s] == 0 for d in DS for s in schemes if s not in exp_neg_rows.get(d, {}))
    claim3 = (got_neg_rows == exp_neg_rows and other_rows_nonneg
              and got_zero_counts == exp_zero
              and all(sign_by_d[str(d)]["zero"] == 0 for d in DS if d not in exp_zero))
    res["claim3_negative_rows_and_zeros"] = {
        "ok": claim3,
        "negative_rows_by_d": {str(d): got_neg_rows[d] for d in (5, 9, 10)},
        "other_rows_nonnegative": other_rows_nonneg,
        "zero_counts_by_d": {str(k): v for k, v in got_zero_counts.items()},
        "zero_rows_by_d": res["own"]["zero_rows_by_d"],
        "zero_cases": zeros,
    }
    if not claim3:
        fail.append("claim3_negative_rows_and_zeros")

    # claim 4: top negative cases
    all_neg_sorted = sorted(all_neg, key=lambda z: z[3])
    stored_top = tgt["top_negative_cases"]
    top_rows_ok = []
    for i, row in enumerate(stored_top):
        if i >= len(all_neg_sorted):
            top_rows_ok.append(False)
            continue
        d, s, t, corr, cov = all_neg_sorted[i]
        ok = (row[0] == d and row[1] == s and row[2] == t
              and abs(row[3] - corr) <= 1e-15 and row[4] == cov)
        top_rows_ok.append(ok)
    top30_ok = len(stored_top) == 30 and all(top_rows_ok)
    top_sorted_ok = all(stored_top[i][3] <= stored_top[i + 1][3] for i in range(len(stored_top) - 1))
    specific = {}
    for (d, s, t) in [(5, "tri45", "sixers72"), (5, "tri45", "sixerline432"),
                      (5, "tri45", "dsline432"), (5, "tri45", "skew216"),
                      (5, "tri45", "pairs351"), (5, "tri45", "int135"),
                      (5, "tri45", "flags135"), (5, "tri45", "ds36"),
                      (5, "tri45", "lines27"), (5, "tri45", "tri45"),
                      (9, "lines27", "skew216"), (9, "lines27", "sixerline432"),
                      (10, "tri45", "sixerline432"), (10, "tri45", "skew216")]:
        key = "%s|%s" % (s, t)
        specific["%d|%s" % (d, key)] = {
            "corr": per_d[str(d)]["correlation"][key],
            "cov": per_d[str(d)]["haar_covariance"][key],
        }
    check("claim4_top_negative_30_matches",
          top30_ok and top_sorted_ok,
          {"n_stored": len(stored_top), "all_rows_match": all(top_rows_ok),
           "sorted_ascending": top_sorted_ok, "top_counts_by_d": dict(Counter(r[0] for r in stored_top)),
           "specific": specific})
    claims["claim4_top_negative"] = top30_ok and top_sorted_ok
    if not claims["claim4_top_negative"]:
        fail.append("claim4_top_negative_30_matches")

    # claim 5: d=7,11 equal K3070 Haar cross-correlation for all 100 pairs
    kc = k3070["haar_correlation"]
    kcov = k3070["haar_covariance"]
    kmom = {}
    for row in k3070["cross_moments"]:
        kmom["%s|%s" % (row["a"], row["b"])] = row["haar_cross"]
        kmom["%s|%s" % (row["b"], row["a"])] = row["haar_cross"]
    # check K3070 stores exactly the 55 unordered pairs
    idx = {s: i for i, s in enumerate(k3070["schemes"])}
    kc_keys_ok = (len(kc) == 55 and
                  set(kc) == {"%s|%s" % (a, b) for i, a in enumerate(k3070["schemes"])
                              for b in k3070["schemes"][i:]})
    kcomp = {}
    for d in (7, 11):
        mdiffs = []
        cov_mism = []
        mom_mism = []
        pi_diff = 0
        for s in schemes:
            for t in schemes:
                key = "%s|%s" % (s, t)
                k = kc.get(key)
                if k is None:
                    k = kc["%s|%s" % (t, s)]
                mdiffs.append(abs(per_d[str(d)]["correlation"][key] - float(k)))
                kv = kcov.get(key)
                if kv is None:
                    kv = kcov["%s|%s" % (t, s)]
                if kv != per_d[str(d)]["haar_covariance"][key]:
                    cov_mism.append([s, t, kv, per_d[str(d)]["haar_covariance"][key]])
                km = kmom.get(key)
                if km != per_d[str(d)]["cross_coeffs"][key][0]:
                    mom_mism.append([s, t, km, per_d[str(d)]["cross_coeffs"][key][0]])
                for c in labels:
                    if pid_formula(t, c, d) != pi(t, c):
                        pi_diff += 1
        kcomp[str(d)] = {
            "n_pairs": 100,
            "max_abs_corr_diff_vs_K3070": max(mdiffs),
            "n_diff_gt_1e-12": sum(1 for x in mdiffs if x > 1e-12),
            "cov_mismatches": len(cov_mism), "cross_moment_mismatches": len(mom_mism),
            "pi_T_Cd_neq_pi_T_count": pi_diff,
        }
    claim5 = (kc_keys_ok and all(v["n_diff_gt_1e-12"] == 0 and v["cov_mismatches"] == 0
                                 and v["cross_moment_mismatches"] == 0 and v["pi_T_Cd_neq_pi_T_count"] == 0
                                 for v in kcomp.values()))
    res["claim5_d7_d11_equals_K3070"] = {
        "ok": claim5, "K3070_55_unordered_keys": kc_keys_ok,
        "per_d": kcomp,
        "K3070_all_correlations_positive": k3070["checks"]["all_haar_correlations_positive"],
    }
    claims["claim5_d7_d11_equals_K3070"] = claim5
    if not claim5:
        fail.append("claim5_d7_d11_equals_K3070")

    # claim 6: direct 24q, q2 orbit weighted, checks all true, mismatches empty
    # q2 orbit aggregation
    orbits = iso["orbits"]
    n_forms = iso["n_forms"]
    orbit_total = sum(o["size"] for o in orbits)
    orbit_class = defaultdict(int)
    for o in orbits:
        orbit_class[o["class"]] += o["size"]
    # predicted forms per class at q=2: |C| P_C(2) * 20160 / 51840
    form_pred = {}
    form_mism = []
    for c in labels:
        pred_num = pc[c]["size"] * Pval(c, 2) * 20160
        if pred_num % W:
            form_mism.append([c, "nonintegral", pred_num])
        pred = pred_num // W
        form_pred[c] = pred
        if orbit_class.get(c, 0) != pred:
            form_mism.append([c, orbit_class.get(c, 0), pred])
    q2_mism = []
    q2_n = 0
    for d in DS:
        for s in schemes:
            for t in schemes:
                w = {c: pi(s, c) * pid_formula(t, c, d) for c in labels}
                num = sum(o["size"] * w[o["class"]] for o in orbits)
                q2_orb = Fraction(num, n_forms)
                den = sum(pc[c]["size"] * Pval(c, 2) for c in labels)
                num2 = sum(pc[c]["size"] * Pval(c, 2) * w[c] for c in labels)
                direct = Fraction(num2, den)
                co = [Fraction(x) for x in per_d[str(d)]["cross_coeffs"]["%s|%s" % (s, t)]]
                via = sum(co[k] / 2 ** k for k in range(5))
                q2_n += 1
                if q2_orb != direct or q2_orb != via:
                    q2_mism.append([d, s, t, str(q2_orb), str(direct), str(via)])
    q2_ok = (not q2_mism and not form_mism and orbit_total == n_forms == 322560)
    direct_total = sum(per_d[str(d)]["direct_24q"]["n"] for d in DS)
    direct_mism_total = sum(per_d[str(d)]["direct_24q"]["mismatches"] for d in DS)
    checks_expected = {
        "all_100_ordered_pairs_per_d": all(len(tgt["per_d"][str(d)]["correlation"]) == 100
                                           and len(tgt["per_d"][str(d)]["haar_covariance"]) == 100
                                           and len(tgt["per_d"][str(d)]["cross_coeffs"]) == 100
                                           for d in DS),
        "negative_cases_only_d5_d9_d10": sorted(neg_counts) == [5, 9, 10],
        "negative_counts_by_d": {str(k): v for k, v in neg_counts.items()},
        "negative_total_93": sum(neg_counts.values()) == 93,
        "d7_d11_corr_equals_K3070_haar_corr": claim5,
        "all_coeff_formula_direct_24q": direct_mism_total == 0,
        "q2_orbit_weighted_matches": q2_ok,
    }
    stored_checks = tgt["checks"]
    norm_stored_checks = {k: (v if not isinstance(v, dict) else {str(kk): vv for kk, vv in v.items()})
                          for k, v in stored_checks.items()}
    checks_match = norm_stored_checks == checks_expected
    checks_all_true = all(v is True or (isinstance(v, dict) and isinstance(v.get("negative_counts_by_d"), (int, type(None)) )) for v in [])
    # every stored check is either True or the expected count dict
    checks_value_ok = all(v is True or isinstance(v, dict) for v in stored_checks.values()) and \
        all(v is True for k, v in stored_checks.items() if k != "negative_counts_by_d")
    claim6 = (direct_mism_total == 0 and direct_total == 1100 * 24 and q2_ok
              and tgt["mismatches"] == [] and tgt["q2_mismatches"] == []
              and checks_match and checks_value_ok
              and tgt["q_values_checked"] == QS
              and tgt["d_values"] == DS
              and tgt["schemes"] == schemes)
    res["claim6_direct_q2_checks"] = {
        "ok": claim6,
        "direct_24q_comparisons": direct_total, "direct_mismatches": direct_mism_total,
        "q2_orbit_comparisons": q2_n, "q2_mismatches": len(q2_mism),
        "q2_orbit_form_class_mismatches": len(form_mism),
        "orbit_total": orbit_total, "n_forms": n_forms,
        "target_mismatches_len": len(tgt["mismatches"]),
        "target_q2_mismatches_len": len(tgt["q2_mismatches"]),
        "q_values_checked_equal_24": tgt["q_values_checked"] == QS,
        "stored_checks": stored_checks,
        "recomputed_checks": checks_expected,
        "stored_checks_equal_recomputed": checks_match,
        "mismatch_examples": q2_mism[:5] + form_mism[:5],
    }
    claims["claim6_direct_q2_checks"] = claim6
    if not claim6:
        fail.append("claim6_direct_q2_checks")

    # claim 7: diagonal reproduces K3073, 9 negative cases
    diag_bad = {"haar_corr": [], "haar_cov": [], "cross_coeffs": [],
                "haar_cross": [], "haar_mean_d": [], "mean_d_coeffs": [],
                "cov_negative": []}
    diag_corr_max = 0.0
    diag_n = 0
    for d in DS:
        for s in schemes:
            key = "%s|%s" % (s, s)
            e = k3073["per_d"][str(d)]["schemes"][s]
            got_corr = per_d[str(d)]["correlation"][key]
            dd = abs(got_corr - e["haar_corr"])
            diag_corr_max = max(diag_corr_max, dd)
            diag_n += 1
            if dd > 1e-12:
                diag_bad["haar_corr"].append([d, s, e["haar_corr"], got_corr])
            if e["haar_cov"] != per_d[str(d)]["haar_covariance"][key]:
                diag_bad["haar_cov"].append([d, s, e["haar_cov"], per_d[str(d)]["haar_covariance"][key]])
            if e["cross_coeffs"] != per_d[str(d)]["cross_coeffs"][key]:
                diag_bad["cross_coeffs"].append([d, s, e["cross_coeffs"], per_d[str(d)]["cross_coeffs"][key]])
            if e["haar_cross"] != per_d[str(d)]["cross_coeffs"][key][0]:
                diag_bad["haar_cross"].append([d, s, e["haar_cross"], per_d[str(d)]["cross_coeffs"][key][0]])
            if e["haar_mean_d"] != per_d[str(d)]["m_d"][s]:
                diag_bad["haar_mean_d"].append([d, s, e["haar_mean_d"], per_d[str(d)]["m_d"][s]])
            if e["mean_d_coeffs"] != per_d[str(d)]["mean_d_coeffs"][s]:
                diag_bad["mean_d_coeffs"].append([d, s, e["mean_d_coeffs"], per_d[str(d)]["mean_d_coeffs"][s]])
            want_neg = Fraction(per_d[str(d)]["haar_covariance"][key]) < 0
            if bool(e["cov_negative"]) != want_neg:
                diag_bad["cov_negative"].append([d, s, e["cov_negative"], want_neg])

    our_diag_neg = sorted([[d, s, per_d[str(d)]["correlation"]["%s|%s" % (s, s)]]
                           for d in DS for s in schemes
                           if Fraction(per_d[str(d)]["haar_covariance"]["%s|%s" % (s, s)]) < 0])
    k3073_neg = sorted([[r[0], r[1], r[2]] for r in k3073["negative_correlations"]])
    neg_set_ok = (len(our_diag_neg) == 9 and len(k3073_neg) == 9
                  and [r[:2] for r in our_diag_neg] == [r[:2] for r in k3073_neg]
                  and all(abs(a[2] - b[2]) <= 1e-12 for a, b in zip(our_diag_neg, k3073_neg)))
    diag_ok = (not any(diag_bad.values()) and diag_n == 110 and neg_set_ok
               and all(abs(per_d[str(d)]["correlation"]["%s|%s" % (s, s)] - 1.0) <= 1e-12
                       for d in (7, 11) for s in schemes))
    res["claim7_diagonal_equals_K3073"] = {
        "ok": diag_ok,
        "n_diagonal_compared": diag_n,
        "max_abs_haar_corr_diff": diag_corr_max,
        "field_mismatches": {k: len(v) for k, v in diag_bad.items()},
        "first_mismatches": {k: v[:3] for k, v in diag_bad.items() if v},
        "diagonal_negative_cases": our_diag_neg,
        "K3073_negative_correlations": k3073_neg,
        "negative_set_and_values_match": neg_set_ok,
        "d7_d11_diagonal_all_1": all(abs(per_d[str(d)]["correlation"]["%s|%s" % (s, s)] - 1.0) <= 1e-12
                                     for d in (7, 11) for s in schemes),
    }
    claims["claim7_diagonal_equals_K3073"] = diag_ok
    if not diag_ok:
        fail.append("claim7_diagonal_equals_K3073")

    # ---------- 4. stored-vs-recomputed summary ----------
    res["comparisons"] = {
        "n_ordered_pairs_per_d": 100, "n_d": 11, "n_cells": 1100,
        "corr_cells_compared": corr_checked,
        "corr_max_abs_diff": max_corr_diff,
        "corr_max_abs_diff_at": max_corr_diff_at,
        "corr_mismatches_gt_1e-12": len(mism["corr"]),
        "cov_exact_matches": cov_ok,
        "cov_mismatches": len(mism["cov"]),
        "cross_coeffs_arrays_exact": coeff_arrays_ok,
        "cross_coeff_entries_exact": coeff_entries_ok,
        "cross_coeff_mismatches": len(mism["coeffs"]),
        "missing_keys": len(mism["key_missing"]),
        "first_corr_mismatches": mism["corr"][:5],
        "first_cov_mismatches": mism["cov"][:5],
        "first_coeff_mismatches": mism["coeffs"][:5],
    }
    stored_cmp_ok = (corr_checked == 1100 and len(mism["corr"]) == 0
                     and cov_ok == 1100 and coeff_arrays_ok == 1100
                     and coeff_entries_ok == 5500 and not mism["key_missing"])
    check("stored_json_matches_independent_recompute", stored_cmp_ok,
          res["comparisons"])

    # additional K3070 single statistics and K3073 consistency (extra evidence)
    extra = {}
    sm = k3070["single"]
    extra["K3070_single_mean_second_moment_matches"] = all(
        sm[s]["haar_mean"] == str(m1[s])
        and sm[s]["haar_second_moment"] == str(v1[s] + m1[s] ** 2)
        for s in schemes)
    extra["K3070_all_correlations_positive"] = k3070["checks"]["all_haar_correlations_positive"]
    extra["K3070_min_correlation"] = k3070["checks"]["haar_min_correlation_positive"]
    # d=7,11: because pi_T(C^d)=pi_T(C), the whole cross-moment polynomial
    # (all five u coefficients) should equal K3070 cross_moments.
    kmc = {}
    for row in k3070["cross_moments"]:
        kmc["%s|%s" % (row["a"], row["b"])] = row["cross_moment_coeffs"]
        kmc["%s|%s" % (row["b"], row["a"])] = row["cross_moment_coeffs"]
    full_coeff = {}
    for d in (7, 11):
        bad = []
        for s in schemes:
            for t in schemes:
                k = "%s|%s" % (s, t)
                if per_d[str(d)]["cross_coeffs"][k] != kmc[k]:
                    bad.append([s, t])
        full_coeff[str(d)] = {"n": 100, "mismatches": len(bad), "first": bad[:5]}
    extra["K3070_full_cross_moment_coeffs_d7_d11"] = full_coeff
    # pairs of schemes that share the same cycle-type map for all classes
    ct_ident = []
    for i, a in enumerate(schemes):
        for b in schemes[i + 1:]:
            if all(ct[a][c] == ct[b][c] for c in labels):
                ct_ident.append([a, b])
    extra["cycle_type_identical_scheme_pairs"] = ct_ident
    # target's own top-level negative census equals recomputation
    extra["target_negative_counts_by_d"] = tgt["negative_counts_by_d"]
    extra["target_negative_counts_equal_recomputed"] = (
        tgt["negative_counts_by_d"] == {str(k): v for k, v in neg_counts.items()})
    # log file: first 20 top-negative rows and header lines should match JSON
    log_path = os.path.join(OUT, "base_change_cross_correlation.log")
    log_lines = open(log_path, encoding="utf-8").read().splitlines()
    log_top_ok = len(log_lines) >= 20 and all(
        log_lines[2 + i] == "  d=%d %-13s -> %-13s corr=%.4f cov=%s" % tuple(tgt["top_negative_cases"][i])
        for i in range(20))
    log_zero_ok = ("mismatches 0 q2 0" in log_lines[-2])
    extra["log_matches_json_top20_and_zero_mismatches"] = log_top_ok and log_zero_ok
    res["extra_cross_checks"] = extra

    res["claims"] = claims
    res["failed_checks"] = fail
    res["verdict"] = "PASS: all seven claimed facts independently reproduced" if not fail else "FAIL: " + ",".join(fail)

    outp = os.path.join(SCRATCH, "bc_cross_verify_results.json")
    with open(outp, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(res, fh, indent=1, sort_keys=True)
        fh.write("\n")

    # ---------- compact console summary ----------
    print("RESULT:", res["verdict"])
    print("failed checks:", fail)
    print("sign census:", sign_census)
    print("sign by d:", json.dumps(sign_by_d))
    print("negative counts:", neg_counts)
    print("zero counts:", got_zero_counts)
    print("negative rows:", {d: got_neg_rows[d] for d in (5, 9, 10)})
    print("zero rows:", res["own"]["zero_rows_by_d"])
    print("top negative 30 match:", top30_ok, "sorted:", top_sorted_ok)
    print("d7 K3070 max diff:", kcomp["7"]["max_abs_corr_diff_vs_K3070"],
          "d11:", kcomp["11"]["max_abs_corr_diff_vs_K3070"])
    print("diag K3073 max corr diff:", diag_corr_max, "diag neg:", our_diag_neg)
    print("direct 24q:", direct_total, "mismatches:", direct_mism_total)
    print("q2 orbit:", q2_n, "mismatches:", len(q2_mism), "forms class mismatch:", len(form_mism))
    print("stored vs recomputed: corr_mismatch", len(mism["corr"]),
          "cov_mismatch", len(mism["cov"]), "coeff_mismatch", len(mism["coeffs"]),
          "max corr diff", max_corr_diff)
    print("checks stored == recomputed:", checks_match)
    print("wrote", outp)
    return 0 if not fail else 1


if __name__ == "__main__":
    sys.exit(main())
