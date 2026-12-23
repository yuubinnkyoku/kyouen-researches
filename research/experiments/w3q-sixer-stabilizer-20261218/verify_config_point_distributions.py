#!/usr/bin/env python3
"""Independent verification of config_point_distributions.py / .json (K3077).

This script does NOT import or execute the repository computation.  It reads
only the source JSON data and the claimed output JSON, recomputes every
distribution and summary from scratch with exact Fractions, and compares.

Scratch output only: dist_verify_result.json next to this script.
"""
from __future__ import annotations

import hashlib
import json
import os
import sys
from collections import Counter
from datetime import datetime, timezone
from fractions import Fraction as F
from pathlib import Path

REPO = Path(r"C:\Users\yuubi\ghq\github.com\yuubinnkyoku\kyouen-researches")
EXP = REPO / "research" / "experiments" / "w3q-sixer-stabilizer-20261218"
OUT = EXP / "output"
SCRATCH = Path(__file__).resolve().parent

FIELD = OUT / "field_spectrum.json"
CENSUS = OUT / "we6_set_census.json"
ISO = OUT / "f2_isomorphism_classes.json"
K3070 = OUT / "config_stats_10sets.json"
CLAIM = OUT / "config_point_distributions.json"
LOG = OUT / "config_point_distributions.log"
SCRIPT = EXP / "config_point_distributions.py"

W = 51840
QS = [2, 3, 4, 5, 7, 8, 9, 11, 13, 16, 17, 19, 23, 25, 27, 29, 31, 32, 37,
      41, 43, 49, 64, 128]
SCHEMES_EXPECTED = [
    "lines27", "ds36", "tri45", "sixers72", "int135", "skew216",
    "pairs351", "flags135", "sixerline432", "dsline432",
]
SYMMETRY_PAIRS = [("flags135", "int135"), ("sixerline432", "dsline432")]


def load(path: Path):
    with path.open("r", encoding="utf-8") as fh:
        return json.load(fh)


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def ev_poly(coeffs, q):
    """Evaluate sum_j coeffs[j] / q**j, exactly (accepts Fraction/int/str)."""
    ans = F(0)
    qpow = 1
    for x in coeffs:
        ans += F(x) / qpow
        qpow *= q
    return ans


def ev_int_poly(coeffs, q):
    """Evaluate descending integer polynomial coeffs at integer q."""
    ans = 0
    for x in coeffs:
        ans = ans * q + x
    return ans


def poly_mul_desc(a, b):
    res = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            res[i + j] += x * y
    return res


def poly_from_factorisation(factors):
    p = [1]
    for factor in factors:
        p = poly_mul_desc(p, factor)
    return p


def count_leaves(obj, prefix=""):
    """Count atomic values in a JSON-like structure (for comparison coverage)."""
    if isinstance(obj, dict):
        return sum(count_leaves(v, prefix + "/" + str(k)) for k, v in obj.items())
    if isinstance(obj, list):
        return sum(count_leaves(v, prefix + "/" + str(i)) for i, v in enumerate(obj))
    return 1


def collect_diffs(a, b, path="", out=None):
    """Collect exact path-level differences between two JSON-like objects."""
    if out is None:
        out = []
    if type(a) is not type(b):
        out.append((path, f"type {type(a).__name__} != {type(b).__name__}"))
    elif isinstance(a, dict):
        for k in sorted(set(a) | set(b), key=str):
            if k not in a:
                out.append((path + "/" + str(k), "missing in recomputed"))
            elif k not in b:
                out.append((path + "/" + str(k), "missing in claimed"))
            else:
                collect_diffs(a[k], b[k], path + "/" + str(k), out)
    elif isinstance(a, list):
        if len(a) != len(b):
            out.append((path, f"length {len(a)} != {len(b)}"))
        for i, (x, y) in enumerate(zip(a, b)):
            collect_diffs(x, y, path + "/" + str(i), out)
    elif a != b:
        out.append((path, f"{a!r} != {b!r}"))
    return out


def has_key_recursive(obj, target):
    if isinstance(obj, dict):
        return target in obj or any(has_key_recursive(v, target) for v in obj.values())
    if isinstance(obj, list):
        return any(has_key_recursive(v, target) for v in obj)
    return False


def main():
    fs = load(FIELD)
    cen = load(CENSUS)
    iso = load(ISO)
    k3070 = load(K3070)
    claim = load(CLAIM)

    # ---------- source sanity checks ----------
    source = {}
    source["field_spectrum"] = {}
    per_class = fs["per_class"]
    labels = [e["short_label"] for e in per_class]
    labels_numeric = sorted(labels, key=lambda c: int(c[1:]))
    source["field_spectrum"]["n_classes"] = len(per_class)
    source["field_spectrum"]["labels_numeric"] = labels_numeric
    source["field_spectrum"]["labels_unique"] = len(set(labels)) == len(labels)
    source["field_spectrum"]["labels_are_C1_to_C25"] = (
        sorted(labels, key=lambda c: int(c[1:])) == [f"C{i}" for i in range(1, 26)]
    )
    source["field_spectrum"]["sizes_sum"] = sum(e["size"] for e in per_class)
    source["field_spectrum"]["sizes_sum_W"] = (
        sum(e["size"] for e in per_class) == W
    )
    source["field_spectrum"]["all_abcd_len4_int"] = all(
        len(e["abcd"]) == 4 and all(isinstance(x, int) for x in e["abcd"])
        for e in per_class
    )
    fs_factor_bad = []
    for e in per_class:
        p = [1] + e["abcd"]
        if poly_from_factorisation(e["factorisation"]) != p:
            fs_factor_bad.append(e["short_label"])
    source["field_spectrum"]["factorisation_matches_abcd_bad"] = fs_factor_bad
    # Sum_C |C| P_C(q) = W q^4 at all 24 q values.
    fs_sum_bad = []
    fs_neg = []
    for q in QS:
        tot = sum(e["size"] * ev_int_poly([1] + e["abcd"], q) for e in per_class)
        if tot != W * q ** 4:
            fs_sum_bad.append([q, str(tot)])
        for e in per_class:
            if ev_int_poly([1] + e["abcd"], q) < 0:
                fs_neg.append([e["short_label"], q])
    source["field_spectrum"]["sum_size_times_PC_equals_W_q4_bad"] = fs_sum_bad
    source["field_spectrum"]["negative_PC_bad"] = fs_neg

    # Census cycle types.
    cen_schemes = cen["schemes"]
    source["census"] = {}
    source["census"]["schemes"] = cen_schemes
    source["census"]["schemes_match_expected_order"] = (cen_schemes == SCHEMES_EXPECTED)
    ct = cen["cycle_types"]
    source["census"]["ct_scheme_keys_match"] = (set(ct) == set(cen_schemes))
    source["census"]["ct_class_keys_all_25"] = all(
        set(ct[s]) == set(labels) for s in cen_schemes
    )
    cycle_bad = []
    pi_by_scheme = {}
    for s in cen_schemes:
        scheme_size = int("".join(ch for ch in s if ch.isdigit()))
        pi_by_scheme[s] = {}
        for c in labels:
            cyc = ct[s][c]
            if len(cyc) == 0 or any((not isinstance(x, int)) or x < 1 for x in cyc):
                cycle_bad.append([s, c, "bad_entries"])
            if sum(cyc) != scheme_size:
                cycle_bad.append([s, c, "sum", sum(cyc), scheme_size])
            pi_by_scheme[s][c] = sum(1 for x in cyc if x == 1)
        if cen["sizes"].get(s) != scheme_size:
            cycle_bad.append([s, "size_field", cen["sizes"].get(s), scheme_size])
        if sum(ct[s]["C1"]) != scheme_size or any(x != 1 for x in ct[s]["C1"]):
            cycle_bad.append([s, "identity_not_all_ones"])
        if pi_by_scheme[s]["C1"] != scheme_size:
            cycle_bad.append([s, "identity_pi", pi_by_scheme[s]["C1"], scheme_size])
    source["census"]["cycle_type_bad"] = cycle_bad
    # All values of pi, and the full support as independently computed.
    pi_values = {
        s: sorted(set(pi_by_scheme[s].values())) for s in cen_schemes
    }

    # Isomorphism-class census at q=2.
    source["iso_q2"] = {}
    iso_orbs = iso["orbits"]
    iso_pc = iso["per_class"]
    iso_pc_by_class = {e["class"]: e for e in iso_pc}
    orb_sizes_by_class = Counter()
    orb_count_by_class = Counter()
    for o in iso_orbs:
        orb_sizes_by_class[o["class"]] += o["size"]
        orb_count_by_class[o["class"]] += 1
    source["iso_q2"]["q_is_2"] = (iso.get("q") == 2)
    source["iso_q2"]["n_orbits"] = len(iso_orbs)
    source["iso_q2"]["n_orbits_36"] = (len(iso_orbs) == 36)
    source["iso_q2"]["n_forms"] = iso["n_forms"]
    source["iso_q2"]["sum_orbit_sizes"] = sum(o["size"] for o in iso_orbs)
    source["iso_q2"]["orbit_sizes_sum_n_forms"] = (
        sum(o["size"] for o in iso_orbs) == iso["n_forms"]
    )
    source["iso_q2"]["n_forms_322560"] = (iso["n_forms"] == 322560)
    source["iso_q2"]["orbit_classes_all_known"] = all(
        o["class"] in set(labels) for o in iso_orbs
    )
    source["iso_q2"]["iso_per_class_n"] = len(iso_pc)
    source["iso_q2"]["iso_per_class_classes_match"] = (
        set(iso_pc_by_class) == set(labels)
    )
    iso_pc_bad = []
    for c in labels:
        e = iso_pc_by_class[c]
        if e["size"] != next(x["size"] for x in per_class if x["short_label"] == c):
            iso_pc_bad.append([c, "size_mismatch"])
        if e["forms"] != orb_sizes_by_class[c]:
            iso_pc_bad.append([c, "forms_vs_orbit_sum", e["forms"], orb_sizes_by_class[c]])
        if e["n_iso"] != orb_count_by_class[c]:
            iso_pc_bad.append([c, "n_iso_vs_orbit_count", e["n_iso"], orb_count_by_class[c]])
        if F(e["mass"]) != F(e["forms"], iso["group_order"]):
            iso_pc_bad.append([c, "mass_vs_forms_over_group_order"])
        # q=2 class mass from field spectrum must equal census mass.
        pc2 = next(x for x in per_class if x["short_label"] == c)
        p2 = ev_int_poly([1] + pc2["abcd"], 2)
        formula_mass = F(pc2["size"] * p2, W * 16)
        if formula_mass != F(e["forms"], iso["n_forms"]):
            iso_pc_bad.append([c, "q2_class_mass_formula_vs_census", str(formula_mass), str(F(e["forms"], iso["n_forms"]))])
        if e["forms"] != F(pc2["size"] * p2 * iso["n_forms"], W * 16):
            iso_pc_bad.append([c, "forms_formula"])
    source["iso_q2"]["per_class_bad"] = iso_pc_bad
    mass_total = sum(F(e["mass"]) for e in iso_pc)
    source["iso_q2"]["mass_total"] = str(mass_total)
    source["iso_q2"]["mass_total_16"] = (mass_total == 16)

    # ---------- independent recomputation ----------
    pc_by_class = {e["short_label"]: e for e in per_class}
    rebuilt = {}
    dists = {}
    probs_at_q = {}
    tv_all = {}
    moments = {}
    zero_info = {}
    q2_vs_census = {}
    cubic_data = {}
    mismatches = []
    q2_mismatches = []
    all_prob_negative = []
    all_prob_sum_bad = []
    coeff_sum_bad = []
    error_checks = {}

    for s in cen_schemes:
        pi = pi_by_scheme[s]
        vals = pi_values[s]
        # Coefficient arrays: w_C * coefficients of P_C, with w_C=|C|/W.
        dist = {}
        for k in vals:
            vec = [F(0) for _ in range(5)]
            for c in labels:
                if pi[c] == k:
                    w = F(pc_by_class[c]["size"], W)
                    pcoef = [1] + pc_by_class[c]["abcd"]
                    for j in range(5):
                        vec[j] += w * pcoef[j]
            dist[k] = vec
        dists[s] = dist
        # Coefficientwise sum.
        if [sum(dist[k][j] for k in vals) for j in range(5)] != [F(1), F(0), F(0), F(0), F(0)]:
            coeff_sum_bad.append(s)
            mismatches.append([s, "coeff_sum"])
        # Exact 24-q probabilities.
        probs_at_q[s] = {}
        for q in QS:
            probs_at_q[s][q] = {k: ev_poly(dist[k], q) for k in vals}
            for k in vals:
                if probs_at_q[s][q][k] < 0:
                    all_prob_negative.append([s, q, k, str(probs_at_q[s][q][k])])
                    mismatches.append([s, "negative", k, q])
            if sum(probs_at_q[s][q].values()) != 1:
                all_prob_sum_bad.append([s, q, str(sum(probs_at_q[s][q].values()))])
                mismatches.append([s, "sumq", q])
        haar = {k: dist[k][0] for k in vals}
        q2 = {k: ev_poly(dist[k], 2) for k in vals}

        # q=2 direct 36-orbit size-weighted census.
        orb_by_value = Counter()
        forms_by_value_perclass = Counter()
        for o in iso_orbs:
            orb_by_value[pi[o["class"]]] += o["size"]
        for c in labels:
            forms_by_value_perclass[pi[c]] += iso_pc_by_class[c]["forms"]
        direct_orb = {k: F(orb_by_value.get(k, 0), iso["n_forms"]) for k in vals}
        direct_pc = {k: F(forms_by_value_perclass.get(k, 0), iso["n_forms"]) for k in vals}
        if direct_orb != q2:
            q2_mismatches.append([s, "orbits"])
            mismatches.append([s, "q2_orbit"])
        if direct_pc != q2:
            q2_mismatches.append([s, "per_class_forms"])
            mismatches.append([s, "q2_perclass"])
        q2_vs_census[s] = {
            "matched_orbit_weighted": direct_orb == q2,
            "matched_per_class_forms_weighted": direct_pc == q2,
        }

        # TV to Haar at all 24 q.  Use both half-L1 and positive-part forms.
        tv = {}
        tv_alt_bad = []
        for q in QS:
            l1 = sum(abs(probs_at_q[s][q][k] - haar[k]) for k in vals)
            t = l1 / 2
            t_alt = sum(max(F(0), probs_at_q[s][q][k] - haar[k]) for k in vals)
            if t != t_alt:
                tv_alt_bad.append(q)
            tv[q] = t
        tv_all[s] = tv
        error_checks.setdefault("tv_alt_bad", {})[s] = tv_alt_bad

        # Moments 1..4, Haar and exact q=2.
        mh = [sum(F(k) ** r * haar[k] for k in vals) for r in range(1, 5)]
        m2 = [sum(F(k) ** r * q2[k] for k in vals) for r in range(1, 5)]
        moments[s] = {"haar": mh, "q2": m2}

        # P(X=0) polynomial and values.
        zvec = dist.get(0, [F(0)] * 5)
        zero_info[s] = {
            "coeffs": zvec,
            "haar": haar.get(0, F(0)),
            "q2": q2.get(0, F(0)),
            "eval_matches": ev_poly(zvec, 2) == q2.get(0, F(0))
                             and zvec[0] == haar.get(0, F(0)),
        }

        # Full rebuilt output object for this scheme.
        rebuilt[s] = {
            "values": vals,
            "support_size": len(vals),
            "distribution_coeffs": {str(k): [str(x) for x in dist[k]] for k in vals},
            "haar_probabilities": {str(k): str(haar[k]) for k in vals},
            "q2_probabilities": {str(k): str(q2[k]) for k in vals},
            "zero_prob_coeffs": [str(x) for x in zvec],
            "haar_moments_1_to_4": [str(x) for x in mh],
            "q2_moments_1_to_4": [str(x) for x in m2],
            "tv_to_haar": {str(q): str(tv[q]) for q in QS},
        }

        # Moments/polynomials against K3070 (K3070's own labels).
        mean_coeffs = [sum(F(k) * dist[k][j] for k in vals) for j in range(5)]
        sq_coeffs = [sum(F(k) ** 2 * dist[k][j] for k in vals) for j in range(5)]
        k3070s = k3070["single"][s]
        cubic_data[s] = {
            "mean_coeffs": [str(x) for x in mean_coeffs],
            "second_moment_coeffs": [str(x) for x in sq_coeffs],
            "mean_coeffs_match_k3070": [str(x) for x in mean_coeffs] == k3070s["mean_coeffs"],
            "second_moment_coeffs_match_k3070": [str(x) for x in sq_coeffs] == k3070s["second_moment_coeffs"],
            "haar_mean_match_k3070": mh[0] == F(k3070s["haar_mean"]),
            "haar_second_match_k3070": mh[1] == F(k3070s["haar_second_moment"]),
            "q2_mean_match_k3070_poly": m2[0] == ev_poly(k3070s["mean_coeffs"], 2),
            "q2_second_match_k3070_poly": m2[1] == ev_poly(k3070s["second_moment_coeffs"], 2),
        }

    # ---------- alternate arithmetic route: group Pr[C](q), not coefficients ----------
    # At each q, compute Pr[C](q)=|C|P_C(q)/(W q^4) directly and group by pi_S(C).
    direct_class_route_bad = []
    q2_census_moment_mismatches = []
    for s in cen_schemes:
        vals = pi_values[s]
        for q in QS:
            grouped = {k: F(0) for k in vals}
            for c in labels:
                class_p = F(
                    pc_by_class[c]["size"] * ev_int_poly([1] + pc_by_class[c]["abcd"], q),
                    W * q ** 4,
                )
                grouped[pi_by_scheme[s][c]] += class_p
            if grouped != probs_at_q[s][q]:
                direct_class_route_bad.append([s, q])
        # Moment route directly from the q=2 orbit census.
        orb_m = []
        for r in range(1, 5):
            orb_m.append(sum(
                F(pi_by_scheme[s][o["class"]] ** r * o["size"], iso["n_forms"])
                for o in iso_orbs
            ))
        if orb_m != moments[s]["q2"]:
            q2_census_moment_mismatches.append([s, [str(x) for x in orb_m],
                                                [str(x) for x in moments[s]["q2"]]])

    # ---------- expected checks block ----------
    zero_diff = {s: str(zero_info[s]["q2"] - zero_info[s]["haar"]) for s in cen_schemes}
    expected_checks = {
        "distributions_sum_to_1_coeffwise": (coeff_sum_bad == [] and mismatches == []),
        "q2_distribution_matches_36_orbit_census": (q2_mismatches == []),
        "zero_prob_q2_minus_haar": zero_diff,
        "support_sizes": {s: len(pi_values[s]) for s in cen_schemes},
        "haar_zero_probabilities": {s: str(zero_info[s]["haar"]) for s in cen_schemes},
        "q2_zero_probabilities": {s: str(zero_info[s]["q2"]) for s in cen_schemes},
        "max_tv_at_q2": [
            [s, val] for s, val in sorted(
                [(s, float(tv_all[s][2])) for s in cen_schemes], key=lambda x: -x[1]
            )[:3]
        ],
    }

    # ---------- compare claimed output ----------
    claim_per = claim.get("per_scheme", {})
    diff_per = collect_diffs(claim_per, rebuilt, "/per_scheme")
    diff_checks = collect_diffs(claim.get("checks"), expected_checks, "/checks")
    expected_top_keys = {
        "title", "formula", "schemes", "q_values", "per_scheme",
        "mismatches", "q2_mismatches", "checks",
    }
    meta_ok = {
        "top_level_keys_exact": set(claim.keys()) == expected_top_keys,
        "schemes_equal": claim.get("schemes") == cen_schemes,
        "schemes_equal_expected_order": claim.get("schemes") == SCHEMES_EXPECTED,
        "q_values_equal_24": claim.get("q_values") == QS,
        "formula": claim.get("formula")
                   == "P(X_S=k;q)=sum_{C:pi_S(C)=k}|C|P_C(q)/(51840 q^4)",
        "title_present_nonempty": isinstance(claim.get("title"), str)
                                  and bool(claim.get("title")),
        "per_scheme_has_all_10": set(claim_per) == set(cen_schemes),
        "mismatches_present_list_empty": isinstance(claim.get("mismatches"), list)
                                         and claim.get("mismatches") == [],
        "q2_mismatches_present_list_empty": isinstance(claim.get("q2_mismatches"), list)
                                             and claim.get("q2_mismatches") == [],
        "mismatches_equal_independent": claim.get("mismatches") == mismatches,
        "q2_mismatches_equal_independent": claim.get("q2_mismatches") == q2_mismatches,
    }
    symmetry = {}
    for a, b in SYMMETRY_PAIRS:
        symmetry[a + "=" + b] = {
            "claimed_distributions_equal": claim_per.get(a) == claim_per.get(b),
            "recomputed_distributions_equal": rebuilt[a] == rebuilt[b],
            "cycle_types_literally_equal": ct[a] == ct[b],
            "pi_maps_equal": pi_by_scheme[a] == pi_by_scheme[b],
            "moment_vectors_equal": moments[a] == moments[b],
            "tv_vectors_equal": tv_all[a] == tv_all[b],
        }

    # q=128 threshold and q=2 claimed values.
    q128 = {s: tv_all[s][128] for s in cen_schemes}
    q2tv = {s: tv_all[s][2] for s in cen_schemes}
    q128_ok = {s: q128[s] < F(3, 1000) for s in cen_schemes}
    q2_claims = {
        "lines27": F(67, 1080),
        "ds36": F(901, 5184),
        "tri45": F(229, 5184),
        "sixers72": F(6589, 51840),
        "int135": F(559, 6912),
        "flags135": F(559, 6912),
        "skew216": F(1001, 10368),
        "pairs351": F(823, 6912),
        "sixerline432": F(625, 20736),
        "dsline432": F(625, 20736),
    }
    q2_claim_ok = {s: q2tv[s] == q2_claims[s] for s in cen_schemes}

    zero_claims = {
        "lines27": (F(19, 45), F(371, 810)),
        "ds36": (F(121, 192), F(1183, 2592)),
        "tri45": (F(289, 720), F(19, 45)),
        "sixers72": (F(9079, 11520), F(34469, 51840)),
        "int135": (F(449, 720), F(271, 405)),
        "skew216": (F(1631, 2304), F(6385, 10368)),
        "pairs351": (F(121, 288), F(143, 324)),
        "flags135": (F(449, 720), F(271, 405)),
        "sixerline432": (F(4787, 5760), F(43049, 51840)),
        "dsline432": (F(4787, 5760), F(43049, 51840)),
    }
    zero_claims_ok = {
        s: zero_info[s]["q2"] == zero_claims[s][0] and zero_info[s]["haar"] == zero_claims[s][1]
        for s in cen_schemes
    }

    moment_claims = {
        "lines27": ["1", "3", "15", "116"],
        "ds36": ["1", "3", "16", "152"],
        "tri45": ["1", "3", "17", "198"],
        "sixers72": ["1", "5", "55", "1345"],
        "int135": ["1", "8", "173", "10043"],
        "skew216": ["1", "10", "474", "56546"],
        "pairs351": ["2", "32", "2252", "411921"],
        "flags135": ["1", "8", "173", "10043"],
        "sixerline432": ["1", "26", "3066", "825516"],
        "dsline432": ["1", "26", "3066", "825516"],
    }
    moment_claims_ok = {
        s: [str(x) for x in moments[s]["haar"]] == moment_claims[s] for s in cen_schemes
    }

    # Mismatch output, log, and script assertions.
    log_text = LOG.read_text(encoding="utf-8")
    process_checks = {
        "output_json_has_mismatches_key": has_key_recursive(claim, "mismatches"),
        "output_json_has_q2_mismatches_key": has_key_recursive(claim, "q2_mismatches"),
        "output_json_mismatches_is_empty_list": claim.get("mismatches") == [],
        "output_json_q2_mismatches_is_empty_list": claim.get("q2_mismatches") == [],
        "log_reports_mismatches_0_q2_mism_0": "mismatches 0 q2_mism 0" in log_text,
        "script_asserts_empty_mismatch_lists": "assert mismatches == [] and q2_mism == []" in SCRIPT.read_text(encoding="utf-8"),
        "independent_mismatches": mismatches,
        "independent_q2_mismatches": q2_mismatches,
    }

    verdict = (
        all(meta_ok.values())
        and diff_per == []
        and diff_checks == []
        and not mismatches
        and not q2_mismatches
        and all(q128_ok.values())
        and all(q2_claim_ok.values())
        and all(zero_claims_ok.values())
        and all(moment_claims_ok.values())
        and all(all(v for k, v in d.items() if isinstance(v, bool)) for d in cubic_data.values())
        and all(all(v for k, v in sym.items() if isinstance(v, bool)) for sym in symmetry.values())
        and direct_class_route_bad == []
        and q2_census_moment_mismatches == []
    )

    atomic_claims_compared = count_leaves(claim_per) + count_leaves(claim.get("checks"))
    result = {
        "generated_utc": datetime.now(timezone.utc).isoformat(),
        "verdict": "PASS" if verdict else "FAIL",
        "repo_read_only_path": str(REPO),
        "inputs_sha256": {str(p): sha256(p) for p in [FIELD, CENSUS, ISO, K3070, CLAIM]},
        "script_sha256": sha256(SCRIPT),
        "source_checks": source,
        "meta_checks": meta_ok,
        "rebuilt_checks_match": diff_checks == [],
        "rebuilt_per_scheme_match": diff_per == [],
        "claimed_vs_rebuilt_diffs": diff_per + diff_checks,
        "atomic_claimed_values_compared": atomic_claims_compared,
        "mismatches": mismatches,
        "q2_mismatches": q2_mismatches,
        "direct_class_probability_route_bad": direct_class_route_bad,
        "q2_census_moment_mismatches": q2_census_moment_mismatches,
        "negative_probabilities": all_prob_negative,
        "probability_sum_failures": all_prob_sum_bad,
        "coeff_sum_failures": coeff_sum_bad,
        "q2_orbit_matches": q2_vs_census,
        "q2_tv_exact": {s: str(q2tv[s]) for s in cen_schemes},
        "q2_tv_claim_ok": q2_claim_ok,
        "q128_tv_exact": {s: str(q128[s]) for s in cen_schemes},
        "q128_tv_float": {s: float(q128[s]) for s in cen_schemes},
        "q128_lt_0.003": q128_ok,
        "q128_max": {"scheme": max(cen_schemes, key=lambda s: q128[s]),
                     "exact": str(max(q128.values())),
                     "float": float(max(q128.values()))},
        "zero_probs": {
            s: {"q2": str(zero_info[s]["q2"]), "haar": str(zero_info[s]["haar"]),
                "coeffs": [str(x) for x in zero_info[s]["coeffs"]]}
            for s in cen_schemes
        },
        "zero_claims_ok": zero_claims_ok,
        "moments": {
            s: {"haar": [str(x) for x in moments[s]["haar"]],
                "q2": [str(x) for x in moments[s]["q2"]]}
            for s in cen_schemes
        },
        "moment_claims_ok": moment_claims_ok,
        "k3070_comparison": cubic_data,
        "symmetry": symmetry,
        "process_checks": process_checks,
        "per_scheme": {
            s: {
                "values": pi_values[s],
                "support_size": len(pi_values[s]),
                "zero_prob_coeffs": [str(x) for x in zero_info[s]["coeffs"]],
                "haar_zero": str(zero_info[s]["haar"]),
                "q2_zero": str(zero_info[s]["q2"]),
                "tv_q2": str(tv_all[s][2]),
                "tv_q128": str(tv_all[s][128]),
                "haar_moments": [str(x) for x in moments[s]["haar"]],
                "q2_moments": [str(x) for x in moments[s]["q2"]],
                "q2_support_nonzero": [k for k in pi_values[s] if ev_poly(dists[s][k], 2) != 0],
                "distribution_coeffs": {str(k): [str(x) for x in dists[s][k]]
                                         for k in pi_values[s]},
            }
            for s in cen_schemes
        },
    }
    res_path = SCRATCH / "dist_verify_result.json"
    with res_path.open("w", encoding="utf-8", newline="\n") as fh:
        json.dump(result, fh, indent=2, sort_keys=True)
        fh.write("\n")

    # ---------- concise console summary ----------
    print("VERDICT:", result["verdict"])
    print("atomic claimed values compared:", atomic_claims_compared)
    print("per_scheme exact match:", diff_per == [], "checks exact match:", diff_checks == [])
    print("source: FS sum_bad", fs_sum_bad, "neg_PC_bad", fs_neg,
          "factor_bad", fs_factor_bad, "cycle_bad", cycle_bad,
          "iso_bad", iso_pc_bad)
    print("mismatches", mismatches, "q2_mismatches", q2_mismatches)
    print("neg probs", len(all_prob_negative), "sum failures", all_prob_sum_bad,
          "coeff sum failures", coeff_sum_bad)
    print("%-14s %2s %-12s %-12s %-12s %-14s %s" % (
        "scheme", "n", "P0(q2)", "P0(Haar)", "TV(q2)", "TV(q128)", "q2 moments"))
    for s in cen_schemes:
        print("%-14s %2d %-12s %-12s %-12s %-14s %s" % (
            s, len(pi_values[s]), str(zero_info[s]["q2"]), str(zero_info[s]["haar"]),
            str(tv_all[s][2]), str(tv_all[s][128]), [str(x) for x in moments[s]["q2"]]))
    print("q128 max", result["q128_max"])
    print("q2 TV claim OK:", all(q2_claim_ok.values()))
    print("zero claim OK:", all(zero_claims_ok.values()))
    print("moment claims OK:", all(moment_claims_ok.values()))
    print("symmetry:", {k: {kk: vv for kk, vv in v.items() if isinstance(vv, bool)}
                        for k, v in symmetry.items()})
    print("process:", {k: v for k, v in process_checks.items()
                       if k not in ("independent_mismatches", "independent_q2_mismatches")})
    return 0 if verdict else 1


if __name__ == "__main__":
    sys.exit(main())
