#!/usr/bin/env python3
"""Independent verification of the K2977 base-change tower summary.

This script does NOT import tower_summary.py.  It rebuilds every row from the
per-field JSONs (using the per-rep `rows` arrays, not the stored summaries),
and it also recomputes the Frobenius-class partitions directly from the
W(E6) group (e6.enumerate_group), including the power-map claims
[g^14]=[g^2], [g^7]=[g^11]=[g^13]=[g^17]=[g], [g^16]=[g^8].

Run: uv run --locked python verify_tower_summary.py
Writes: output/verify_tower_summary.json
"""
import json
import os
import sys
import time
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")
E6_DIR = os.path.join(os.path.dirname(HERE), "w3q-e6-trace-set-20261217")
if E6_DIR not in sys.path:
    sys.path.insert(0, E6_DIR)
import e6  # noqa: E402  (shared W(E6) model; group computation done here)


def load(name):
    with open(os.path.join(OUT, name), encoding="utf-8") as fh:
        return json.load(fh)


QS = [2, 4, 8, 16, 32, 64, 128, 256, 512, 1024, 2048, 4096, 8192,
      16384, 32768, 65536, 131072, 262144]


def dlog2(q):
    d = 0
    while (1 << d) < q:
        d += 1
    assert 1 << d == q
    return d


def partition_of(mapping):
    """frozenset of frozenset(labels) for a rep->label mapping."""
    g = defaultdict(list)
    for rep, lab in mapping.items():
        g[lab].append(rep)
    return frozenset(frozenset(v) for v in g.values())


def groups_of(partitions):
    sig = defaultdict(list)
    for q, p in partitions.items():
        sig[p].append(q)
    return sorted(sorted(v) for v in sig.values() if len(v) > 1)


def main():
    t_start = time.time()
    checks = {}
    discrepancies = []
    concerns = []

    tower = load("tower_summary.json")
    trows = {r["q"]: r for r in tower["rows"]}
    f2iso = load("f2_isomorphism_classes.json")
    fs = load("field_spectrum.json")
    pc = {r["short_label"]: r for r in fs["per_class"]}
    cpj = load("class_power_map.json")

    # ---------------------------------------------------------------- basics
    reps = sorted(o["rep"] for o in f2iso["orbits"])
    rep_cls = {o["rep"]: o["class"] for o in f2iso["orbits"]}
    checks["36_f2_reps"] = len(reps) == 36 and len(set(reps)) == 36
    checks["tower_q_order"] = [r["q"] for r in tower["rows"]] == QS
    checks["tower_degree_order"] = all(
        r["degree"] == dlog2(r["q"]) for r in tower["rows"])

    # ------------------------------------------------- per-field rep tables
    rows = {}
    meta = {}  # q -> (row, class_key, point_key, line_key, json)
    q2geom = load("q2_geometric_fingerprints.json")
    rows[2] = {r["rep"]: r for r in q2geom["rows"]}
    meta[2] = ("class", "n_points", "n_lines")
    for q in QS[1:]:
        j = load("f%d_base_change_geometry.json" % q)
        if q == 4:
            ck, pk, lk = "square_class_f4", "n_points_f4", "n_lines_f4"
        else:
            ck, pk, lk = "class_f%d" % q, "n_points_f%d" % q, "n_lines_f%d" % q
        rr = {r["rep"]: r for r in j["rows"]}
        rows[q] = rr
        meta[q] = (ck, pk, lk)
        checks["rows36_q%d" % q] = (len(j["rows"]) == 36
                                    and set(rr) == set(reps))
        # cross-check the stored class_to_reps / partition_by_square_class
        if q == 4:
            stored = {g["square_class"]: sorted(g["reps"])
                      for g in j["partition_by_square_class"]}
        else:
            stored = {lab: sorted(v)
                      for lab, v in j["f%d_frobenius_classes" % q]
                      ["class_to_reps"].items()}
        derived = defaultdict(list)
        for rep in reps:
            derived[rr[rep][ck]].append(rep)
        derived = {lab: sorted(v) for lab, v in derived.items()}
        checks["stored_partition_matches_rows_q%d" % q] = stored == derived

    # ------------------------------------------ class labels per (q, rep)
    # part_frob: the genuine W(E6)-Frobenius-class partition of the 36 reps
    # part_tower: convention used by tower_summary (q=2 as 36 singletons)
    part_frob = {}
    part_tower = {}
    lab_at = {}  # q -> rep -> W(E6) class label of g^d
    lab_at[2] = dict(rep_cls)
    part_frob[2] = partition_of(lab_at[2])
    part_tower[2] = frozenset(frozenset([r]) for r in reps)
    for q in QS[1:]:
        ck = meta[q][0]
        lab_at[q] = {r: rows[q][r][ck] for r in reps}
        part_frob[q] = partition_of(lab_at[q])
        part_tower[q] = part_frob[q]

    # ------------------------------------------------------ t values, points
    recomputed = {}
    for q in QS:
        ck, pk, lk = meta[q]
        block_labels = sorted({lab_at[q][r] for r in reps})
        tvals = sorted({pc[lab]["trace"] for lab in block_labels})
        point_vals = [rows[q][r][pk] for r in reps]
        line_vals = [rows[q][r][lk] for r in reps]
        n27_by_lines = sum(1 for x in line_vals if x == 27)
        c1 = [r for r in reps if lab_at[q][r] == "C1"]
        sizes_strict = Counter(len([r for r in reps if lab_at[q][r] == lab])
                               for lab in block_labels)
        sizes_tower = ({1: 36} if q == 2 else sizes_strict)
        recomputed[q] = {
            "n_frob_classes_strict": len(part_frob[q]),
            "n_frob_classes_tower_convention": len(part_tower[q]),
            "n_iso_lower": (trows[q]["n_iso_classes_lower"]),
            "n_iso_upper": (trows[q]["n_iso_classes_upper"]),
            "n_27_line_orbits_by_C1": len(c1),
            "n_27_line_orbits_by_27_lines": n27_by_lines,
            "t_values": tvals,
            "min_points": min(point_vals),
            "max_points": max(point_vals),
            "min_points_formula": q * q + 1 + q * min(tvals),
            "max_points_formula": q * q + 1 + q * max(tvals),
            "partition_sizes": {str(k): v for k, v in sorted(sizes_tower.items())},
            "partition_sizes_strict":
                {str(k): v for k, v in sorted(sizes_strict.items())},
        }
    # q=2 tangent profile distinctness + Aut
    checks["q2_36_distinct_tangent_profiles"] = bool(
        q2geom["checks"]["all_36_tangent_profiles_distinct"])
    checks["q2_tangent_profile_separation_36"] = (
        q2geom["tangent_profile_separation"]["n_distinct"] == 36
        and q2geom["tangent_profile_separation"]["collisions"] == [])

    # -------------------------------------------------- W(E6) group audit
    t0 = time.time()
    gens = e6.generators()
    group = e6.enumerate_group(gens)
    ident = e6.identity(27)
    inv_gens = []
    for s in gens:
        inv = [0] * 27
        for i, x in enumerate(s):
            inv[x] = i
        inv_gens.append(tuple(inv))
    oracle = e6.TraceOracle()
    labkey = {}
    for lab, r in pc.items():
        key = (r["order"], r["trace"], tuple(sorted(r["cycle_type_27"])))
        assert key not in labkey, (lab, key)
        labkey[key] = lab
    checks["25_unique_field_spectrum_invariant_keys"] = len(labkey) == 25

    elem_label = {}
    buckets = Counter()
    unmatched = 0
    for p in group:
        o = 1
        x = p
        while x != ident:
            x = e6.compose(p, x)
            o += 1
        seen = set()
        clen = []
        for i in range(27):
            if i not in seen:
                j, l = i, 0
                while j not in seen:
                    seen.add(j)
                    j = p[j]
                    l += 1
                clen.append(l)
        key = (o, oracle.trace(p), tuple(sorted(clen)))
        lab = labkey.get(key)
        if lab is None:
            unmatched += 1
        else:
            elem_label[p] = lab
            buckets[lab] += 1
    checks["w_e6_group_order_51840"] = len(group) == 51840
    checks["all_group_elements_matched_to_a_class"] = unmatched == 0
    checks["all_25_classes_occur"] = set(buckets) == set(pc)
    checks["class_sizes_match_field_spectrum"] = (
        {k: buckets[k] for k in pc} == {k: pc[k]["size"] for k in pc})

    # each (order, trace, 27-cycle-type) bucket closed under conjugation by
    # the generators => it is a union of W(E6) conjugacy classes; with the
    # sizes above (25 nonempty, sum 51840) the buckets are exactly the classes.
    bad_conj = 0
    for p, lab in elem_label.items():
        for s, si in zip(gens, inv_gens):
            c = e6.compose(e6.compose(s, p), si)
            if elem_label.get(c) != lab:
                bad_conj += 1
    checks["class_buckets_closed_under_generator_conjugation"] = bad_conj == 0
    checks["class_buckets_size_sum_51840"] = sum(buckets.values()) == 51840

    rep_by_label = {}
    for p, lab in elem_label.items():
        rep_by_label.setdefault(lab, p)

    def perm_power(p, k):
        res, base = ident, p
        while k:
            if k & 1:
                res = e6.compose(base, res)
            base = e6.compose(base, base)
            k >>= 1
        return res

    KMAX = 18
    powermap = {1: {lab: lab for lab in rep_by_label}}
    for k in range(2, KMAX + 1):
        powermap[k] = {lab: elem_label[perm_power(p, k)]
                       for lab, p in rep_by_label.items()}

    # verify the existing class_power_map.json (k=1..6) against direct powers
    pow_json_mismatch = []
    for k in range(1, 7):
        for lab in pc:
            a = cpj["power"][str(k)][lab]
            b = powermap[k][lab]
            if a != b:
                pow_json_mismatch.append([k, lab, a, b])
    checks["class_power_map_json_matches_direct_powers_k1_6"] = (
        pow_json_mismatch == [])

    # rows' class labels at every q must equal class(g^d) from the group power
    label_row_mismatch = []
    for q in QS:
        d = dlog2(q)
        for r in reps:
            pred = powermap[d][rep_cls[r]]
            got = lab_at[q][r]
            if pred != got:
                label_row_mismatch.append([q, r, pred, got])
    checks["all_18x36_row_labels_match_group_power_map"] = (
        label_row_mismatch == [])

    # independent partitions from the power map
    pm_part = {}
    for q in QS:
        d = dlog2(q)
        pm_part[q] = partition_of({r: powermap[d][rep_cls[r]] for r in reps})
    checks["all_q_partitions_match_group_power_map"] = all(
        pm_part[q] == part_frob[q] for q in QS)

    # the algebraic claims, on all 25 W(E6) classes
    classes = sorted(pc)
    g14_eq_g2 = {c: powermap[14][c] == powermap[2][c] for c in classes}
    gk_eq_g = {k: {c: powermap[k][c] == c for c in classes}
               for k in (7, 11, 13, 17)}
    g16_eq_g8 = {c: powermap[16][c] == powermap[8][c] for c in classes}
    checks["all25_g14_eq_g2"] = all(g14_eq_g2.values())
    checks["all25_g7_eq_g"] = all(gk_eq_g[7].values())
    checks["all25_g11_eq_g"] = all(gk_eq_g[11].values())
    checks["all25_g13_eq_g"] = all(gk_eq_g[13].values())
    checks["all25_g17_eq_g"] = all(gk_eq_g[17].values())
    checks["all25_g16_eq_g8"] = all(g16_eq_g8.values())

    power_table = {
        c: {
            "order": pc[c]["order"],
            "g2": powermap[2][c], "g7": powermap[7][c],
            "g8": powermap[8][c], "g11": powermap[11][c],
            "g13": powermap[13][c], "g14": powermap[14][c],
            "g16": powermap[16][c], "g17": powermap[17][c],
        } for c in classes
    }
    e6_seconds = round(time.time() - t0, 1)

    # ---------------------------------------- compare tower rows to recompute
    row_mismatches = []
    for q in QS:
        tr = trows[q]
        rc = recomputed[q]
        pairs = [
            ("n_frobenius_classes",
             tr["n_frobenius_classes"], rc["n_frob_classes_tower_convention"]),
            ("n_27_line_orbits",
             tr["n_27_line_orbits"], rc["n_27_line_orbits_by_C1"]),
            ("t_values", tr["t_values"], rc["t_values"]),
            ("min_points", tr["min_points"], rc["min_points"]),
            ("max_points", tr["max_points"], rc["max_points"]),
            ("partition_sizes", tr["partition_sizes"], rc["partition_sizes"]),
            ("n_iso_classes_lower", tr["n_iso_classes_lower"], rc["n_iso_lower"]),
            ("n_iso_classes_upper", tr["n_iso_classes_upper"], rc["n_iso_upper"]),
        ]
        for key, a, b in pairs:
            if a != b:
                row_mismatches.append({"q": q, "field": key,
                                       "tower": a, "recomputed": b})
    checks["tower_rows_match_recomputation_tower_convention"] = (
        row_mismatches == [])
    checks["q2_partition_sizes_tower_is_36_singletons"] = (
        trows[2]["partition_sizes"] == {"1": 36})
    checks["q2_strict_partition_sizes_not_singletons"] = (
        recomputed[2]["partition_sizes_strict"]
        == {"1": 7, "2": 8, "3": 1, "4": 1, "6": 1})
    checks["n27_by_C1_equals_n27_by_27_lines"] = all(
        recomputed[q]["n_27_line_orbits_by_C1"]
        == recomputed[q]["n_27_line_orbits_by_27_lines"] for q in QS)
    checks["point_minmax_formula_equals_rows"] = all(
        recomputed[q]["min_points"] == recomputed[q]["min_points_formula"]
        and recomputed[q]["max_points"] == recomputed[q]["max_points_formula"]
        for q in QS)

    # per-field summaries / point histograms agree with row point min/max
    field_hist_ok = True
    for q in QS[1:]:
        j = load("f%d_base_change_geometry.json" % q)
        s = j.get("summary")
        if s is not None and "min_points" in s:
            field_hist_ok &= (s["min_points"] == recomputed[q]["min_points"]
                              and s["max_points"] == recomputed[q]["max_points"])
        h = j.get("point_count_histogram")
        if h:
            hk = sorted(int(x) for x in h)
            field_hist_ok &= (hk[0] == recomputed[q]["min_points"]
                              and hk[-1] == recomputed[q]["max_points"])
    checks["field_summary_and_point_histograms_agree_with_rows"] = bool(field_hist_ok)

    # --------------------------------------------- iso exact / bounds checks
    iso_sources = {
        2: ("f2_isomorphism_classes.json", "n_iso_classes", 36),
        4: ("f4_isomorphism_classes.json", "n_f4_isomorphism_classes", 25),
        8: ("f8_isomorphism_classes.json", "n_f8_isomorphism_classes", 30),
        16: ("f16_isomorphism_classes_final.json",
             "n_f16_isomorphism_classes", 22),
        32: ("f32_isomorphism_classes.json", "n_f32_isomorphism_classes", 35),
    }
    iso_evidence = {}
    for q, (fn, key, _) in iso_sources.items():
        v = load(fn)[key]
        iso_evidence[q] = {"file": fn, "field": key, "value": v}
        if not (trows[q]["iso_classes_exact"] and trows[q]["n_iso_classes_lower"]
                == v == trows[q]["n_iso_classes_upper"]):
            discrepancies.append(
                {"kind": "iso_exact_mismatch", "q": q, "value": v})
    v64 = load("verify_f64_two_point.json")
    iso_evidence[64] = {
        "file": "verify_f64_two_point.json",
        "fields": {"N_F64_exact_21": v64["checks"]["N_F64_exact_21"],
                   "n_closure_components":
                       v64["closure_audit"]["n_closure_components"]},
    }
    checks["iso_exact_64_is_21"] = (
        trows[64]["iso_classes_exact"]
        and trows[64]["n_iso_classes_lower"] == 21
        and trows[64]["n_iso_classes_upper"] == 21
        and v64["checks"]["N_F64_exact_21"] is True)

    # upper bounds and their sources
    upper_expect = {
        128: 36, 256: 22, 512: 30, 1024: 24, 2048: 36, 4096: 19,
        8192: 36, 16384: 25, 32768: 29, 65536: 22, 131072: 36, 262144: 21,
    }
    bounds_evidence = {}
    for q in QS:
        if q <= 64:
            continue
        j = load("f%d_base_change_geometry.json" % q)
        bk = "bounds_f%d_classes" % q
        lo_ok = trows[q]["n_iso_classes_lower"] == recomputed[q]["n_frob_classes_strict"]
        if bk in j:
            b = j[bk]
            src = "bounds_f%d_classes" % q
            got_lo, got_up = b["lower"], b["upper"]
            if q == 128:
                got_lo = j["summary"]["lower_bound_f128_classes"]
        else:
            # q=128: only summary lower bound recorded; upper is trivial 36
            assert q == 128
            src = "summary.lower_bound_f128_classes + trivial F2 bound"
            got_lo = j["summary"]["lower_bound_f128_classes"]
            got_up = 36
        up_ok = got_up == upper_expect[q] == trows[q]["n_iso_classes_upper"]
        bounds_evidence[q] = {"source": src, "lower": got_lo, "upper": got_up,
                              "expected_upper": upper_expect[q]}
        if not (lo_ok and up_ok and got_lo == trows[q]["n_iso_classes_lower"]):
            discrepancies.append({"kind": "bounds_mismatch", "q": q,
                                  "got": [got_lo, got_up]})
        # if an explicit closure is stored, validate its component count and
        # that each component lies in a single Frobenius class
        if "isomorphism_closure" in j:
            cl = j["isomorphism_closure"]
            comp = [frozenset(x) for x in cl["components"]]
            cover = frozenset().union(*comp) == frozenset(reps)
            blocks = [frozenset(v) for v in part_frob[q]]
            inside = all(any(c <= b for b in blocks) for c in comp)
            checks["closure_components_valid_q%d" % q] = (
                cover and inside and len(comp) == got_up)
            if not checks["closure_components_valid_q%d" % q]:
                discrepancies.append({"kind": "closure_invalid", "q": q})
    checks["bounds_lower_equals_strict_frob_count"] = all(
        bounds_evidence[q]["lower"] == recomputed[q]["n_frob_classes_strict"]
        for q in bounds_evidence)
    checks["bounds_upper_match_sources"] = all(
        bounds_evidence[q]["upper"] == upper_expect[q] for q in bounds_evidence)

    # -------------------------------------------- same-partition-group audit
    groups_tower = groups_of(part_tower)
    groups_frob = groups_of(part_frob)
    checks["tower_same_partition_groups_reproduced"] = (
        groups_tower == tower["same_partition_groups"])
    checks["frobenius_partition_groups"] = groups_frob == [
        [2, 128, 2048, 8192, 131072], [4, 16384], [256, 65536]]
    eq_pairs = []
    for i, a in enumerate(QS):
        for b in QS[i + 1:]:
            if part_frob[a] == part_frob[b]:
                eq_pairs.append([a, b])
    eq_pairs_tower = []
    for i, a in enumerate(QS):
        for b in QS[i + 1:]:
            if part_tower[a] == part_tower[b]:
                eq_pairs_tower.append([a, b])

    # ---------------------------------------------- invariants completeness
    inv = {}
    inv[2] = {"tangent_profile_values": 36,
              "source": "q2_geometric_fingerprints.json"}
    f4t = load("f4_two_point_invariant.json")
    f4i = load("f4_isomorphism_classes.json")
    inv[4] = {"two_point_values": f4t["n_distinct"],
              "two_point_complete": f4t["equals_f4_isomorphism_classes"],
              "tangent_profile_values": f4i["n_f4_tangent_profiles"]}
    f8j = load("f8_base_change_geometry.json")
    inv[8] = {"tangent_profile_values": f8j["f8_tangent_profile"]["n_distinct"],
              "two_point_values": f8j["f8_two_point_profile"]["n_distinct"]}
    f16j = load("f16_isomorphism_classes_final.json")
    inv[16] = {"tangent_profile_values": f16j["n_f16_tangent_profiles"],
               "two_point_values": f16j["n_f16_two_point_values"],
               "tangent_profile_complete": f16j["tangent_profile_complete"],
               "two_point_complete": f16j["two_point_complete"]}
    f32p = load("f32_tangent_profiles.json")
    f32i = load("f32_isomorphism_classes.json")
    inv[32] = {"tangent_profile_values": f32p["summary"]["f32_profile_values"],
               "two_point_values": f32p["summary"]["f32_two_point_values"],
               "tangent_profile_complete":
                   f32i["profile_complete_for_these_classes"]}
    f64p = load("f64_tangent_profiles.json")
    inv[64] = {"tangent_profile_values": f64p["n_profile_values"],
               "two_point_complete": v64["checks"]["N_F64_exact_21"],
               "two_point_values": 21 if v64["checks"]["N_F64_exact_21"] else None}
    inv_expected = {
        2: "tangent profile complete (36 values)",
        4: "two-point complete (25 values)",
        8: "tangent profile complete (30 values)",
        16: "two-point complete (22 values); tangent profile 21 values (incomplete)",
        32: "tangent profile complete (35 values)",
        64: "two-point complete (21 values); tangent profile 19 values (incomplete)",
    }
    inv_mismatch = []
    for q in QS:
        exp = inv_expected.get(q)
        if trows[q]["invariants_complete"] != exp:
            inv_mismatch.append([q, trows[q]["invariants_complete"], exp])
    checks["invariants_strings_match_prior_outputs"] = inv_mismatch == []
    # q>=128: no per-field JSON computes a tangent/two-point invariant
    later_profile_keys = {}
    for q in QS:
        if q <= 64:
            continue
        j = load("f%d_base_change_geometry.json" % q)
        keys = [k for k in j if "tangent" in k.lower() or "two_point" in k.lower()
                or "profile" in k.lower()]
        later_profile_keys[q] = keys
    checks["no_invariant_profile_data_for_q_ge_128"] = all(
        v == [] for v in later_profile_keys.values())
    checks["invariants_complete_only_q_le_64_in_tower"] = (
        all(trows[q]["invariants_complete"] is None for q in QS if q >= 128)
        and all(trows[q]["invariants_complete"] is not None for q in QS
                if q <= 64))

    # ------------------------------------------------------------------ Aut
    aut = {}
    aut[2] = {"value": 720,
              "evidence": "f2_isomorphism_classes.aut_order_histogram has 720;"
                          " max orbit aut_order = 720"}
    aut[4] = {"value": 25920,
              "evidence": "f4_base_change_geometry.identity_class_mass_argument."
                          "aut_fermat_f4 = 25920"}
    aut[16] = {"value": load("f16_aut_count_66880.json")["n_aut_f16"],
               "verify_verdict": load("verify_f16_aut_count.json")["verdict"]}
    aut[32] = {"value": load("f32_aut_count_66880.json")["n_aut_f32"],
               "verify_verdict": load("verify_f32_aut_count.json")["verdict"]}
    aut[64] = {"value": load("f64_aut_count_66880.json")["n_aut_f64"],
               "verify_verdict": load("verify_f64_aut_count.json")["verdict"]}
    aut_expected = {2: 720, 4: 25920, 16: 25920, 32: 720, 64: 25920}
    aut_mismatch = []
    for q in QS:
        ev = aut.get(q)
        val = ev["value"] if ev else None
        if trows[q]["aut"] != val:
            aut_mismatch.append([q, trows[q]["aut"], val])
        if q in aut_expected and val != aut_expected[q]:
            aut_mismatch.append(["expect", q, val, aut_expected[q]])
    checks["aut_values_match_prior_outputs"] = aut_mismatch == []
    checks["f2_aut_720_in_histogram"] = "720" in f2iso["aut_order_histogram"]
    checks["f1024_aut_not_enumerated"] = trows[1024]["aut"] is None
    checks["aut_note_values"] = load("verify_f16_aut_count.json")["verdict"].startswith("AGREES")

    # ------------------------------------------------- K2950..K2976 spot checks
    ktitles = {}
    kbodies = {}
    for k in range(2950, 2978):
        import glob
        hit = glob.glob(os.path.join(os.path.dirname(HERE), "..",
                                     "knowledge", "items", "K%d-*.md" % k))
        if hit:
            txt = open(hit[0], encoding="utf-8").read()
            kbodies[k] = txt
            line = [x for x in txt.splitlines() if x.startswith("title: ")][0]
            ktitles[k] = line
    # K2964 explicitly says F2 has 18 Frobenius classes (contradicting q=2=36)
    checks["k2964_explicitly_states_f2_frobenius_18"] = (
        "F2-Frobenius 類 (18 個)" in kbodies.get(2964, ""))
    # K2950 per-class orbit counts support 36 orbits in 18 classes
    orbit_classes = Counter(rep_cls.values())
    checks["k2950_class_counts_match_f2_orbits"] = (
        orbit_classes["C20"] == 6 and orbit_classes["C13"] == 4
        and orbit_classes["C7"] == 3
        and all(orbit_classes[c] == 1 for c in
                ("C6", "C11", "C12", "C16", "C17", "C19", "C21"))
        and len(orbit_classes) == 18)
    spot = []

    def ks(k, token, value):
        title = ktitles.get(k, "")
        spot.append({"item": "K%d" % k, "token": token,
                     "found_in_title": token in title, "recomputed_value": value})

    ks(2950, "36 個", 36)
    ks(2953, "25 の同型類", 25)
    ks(2953, "10 個の平方クラス", 10)
    ks(2953, "24 値", 24)
    ks(2954, "12 の F8-Frobenius 類", 12)
    ks(2954, "30 値", 30)
    ks(2956, "7 の F16-Frobenius 類", 7)
    ks(2956, "21 値", 21)
    ks(2956, "22 値", 22)
    ks(2958, "17 の F32-Frobenius 類", 17)
    ks(2958, "961〜1249 点", [961, 1249])
    ks(2960, "6 の F64-Frobenius 類", 6)
    ks(2960, "3969〜4545 点", [3969, 4545])
    ks(2961, "35 ちょうど", 35)
    ks(2962, "22 ちょうど", 22)
    ks(2963, "19 種", 19)
    ks(2964, "18 の F128-Frobenius 類", 18)
    ks(2964, "16129〜17025 点", [16129, 17025])
    ks(2965, "21 ちょうど", 21)
    ks(2966, "6 の F256-Frobenius 類", 6)
    ks(2966, "65025〜67329", [65025, 67329])
    ks(2967, "11 の F512-Frobenius 類", 11)
    ks(2967, "261633〜265729", [261633, 265729])
    ks(2968, "25920", 25920)
    ks(2969, "720", 720)
    ks(2970, "9 の F1024-Frobenius 類", 9)
    ks(2970, "1046529〜1055745", [1046529, 1055745])
    ks(2971, "25920", 25920)
    ks(2972, "18 の F2048-Frobenius 類", 18)
    ks(2972, "4190209〜4204545", [4190209, 4204545])
    ks(2973, "4 の F4096-Frobenius 類", 4)
    ks(2973, "16769025〜16805889", [16769025, 16805889])
    ks(2974, "18 F8192-Frobenius 類", 18)
    ks(2974, "10 F16384-Frobenius 類", 10)
    ks(2975, "10 F32768-Frobenius 類", 10)
    ks(2975, "6 F65536", 6)
    ks(2976, "18 F131072-Frobenius 類", 18)
    ks(2976, "5 F262144-Frobenius 類", 5)
    k_spots_missing = [s for s in spot if not s["found_in_title"]]

    # --------------------------------------------- errors / misstatements
    errors = []
    # (1) q=2 counts 36 "Frobenius classes", but the 36 F2 orbits occupy only
    # 18 W(E6) Frobenius classes (K2964 explicitly says F2 has 18).
    if trows[2]["n_frobenius_classes"] != len(part_frob[2]):
        errors.append({
            "severity": "definitional error (table + summary JSON)",
            "field": "rows[q=2].n_frobenius_classes",
            "tower_value": trows[2]["n_frobenius_classes"],
            "correct_frobenius_class_count": len(part_frob[2]),
            "detail": "The 36 F2-isomorphism classes occupy only 18 W(E6) "
                      "Frobenius classes (C20:6, C13:4, C7:3, and 15 more; "
                      "K2964 calls these 'F2-Frobenius 類 (18 個)'). "
                      "tower_summary.py sets parts[2] = 36 singletons, so it "
                      "reports #F2-isomorphism classes as #Frobenius classes. "
                      "For q>=4 the column counts distinct classes of g^d "
                      "(e.g. 10 at q=4), so 36 is inconsistent. The same bug "
                      "produces rows[q=2].partition_sizes = {'1': 36}; the "
                      "genuine class partition is {1:7, 2:8, 3:1, 4:1, 6:1} "
                      "(= the F128 partition sizes). K2950's per-class counts "
                      "C20:6, C13:4, C7:3, ... sum to 36 over 18 classes.",
        })
    # (2) same-partition groups miss F2 from the g^7=g group
    if groups_frob != groups_tower:
        errors.append({
            "severity": "definitional error (same_partition_groups)",
            "tower_groups": tower["same_partition_groups"],
            "frobenius_class_groups": groups_frob,
            "detail": "Under the Frobenius-class partition used for every "
                      "q>=4, F2's partition (18 blocks) equals the partition "
                      "at q=128, 2048, 8192, 131072 (all have g^k ~ g). "
                      "The summary omits 2 only because it uses a singleton "
                      "partition at q=2. K2977's own note says the F128 "
                      "partition equals the F2 class partition, so the group "
                      "should be [2,128,2048,8192,131072]. No other pair is "
                      "equal in either convention.",
        })
    # (3) footnote upper-bound justification for F1024 Aut
    errors.append({
        "severity": "minor reasoning error in K2977 footnote (value unaffected)",
        "field": "K2977 footnote on Aut(F1024) sandwich",
        "detail": "K2977 writes |Aut_F4| = 25920 <= |Aut_F1024| <= "
                  "|Aut_F16| = 25920. The lower bound is valid (F4 subset "
                  "F1024, 2|10), but F1024 is NOT a subfield of F16 (10 does "
                  "not divide 4), so no monotonicity gives |Aut_F1024| <= "
                  "|Aut_F16|. The value 25920 still follows from "
                  "|Aut_F4(Fermat)| = 25920 and geometric Aut = |PSU4(2)| = "
                  "25920 (K2968); the summary JSON's 'sandwich' wording omits "
                  "which upper bound it uses and is defensible only as "
                  "geometric-Aut upper bound.",
    })
    # (4) observation 5 about t-width
    errors.append({
        "severity": "minor overstatement in K2977 observation 5",
        "field": "K2977 'F4096 以降は t の幅が縮む'",
        "detail": "t-width (max-min) is 9 at F4096 (the maximum, same as F4), "
                  "then 7,9,9,9,7,8 for F8192..F262144; it is not a monotone "
                  "shrink after F4096. The number of t-values also oscillates "
                  "(4,8,7,6,5,8,4).",
        "t_widths": {q: recomputed[q]["t_values"][-1]
                     - recomputed[q]["t_values"][0] for q in QS},
    })
    # (5) observation 1 wording about equality of Frob count with iso count
    errors.append({
        "severity": "minor wording issue in K2977 observation 1",
        "field": "K2977 'Frob 類の数は下界であり、同型類数と一致するのは q<=64 のみ'",
        "detail": "At the exact levels q=4..64 the Frobenius count is strictly "
                  "below the iso count (10<25, 12<30, 7<22, 17<35, 6<21); "
                  "with q=2 corrected to 18 it is below 36 as well. Only the "
                  "tower's erroneous q=2 value 36 coincides with the exact "
                  "iso count. The intended statement appears to be that the "
                  "lower bound equals the exact iso count only where exact "
                  "counts are known (q<=64), which is trivially vacuous.",
    })

    # ------------------------------------------------ assemble output JSON
    checks_all_pass = all(checks.values())
    result = {
        "script": "verify_tower_summary.py",
        "purpose": "independent recomputation of K2977 tower summary from "
                   "per-field JSONs + direct W(E6) group computation",
        "verdict": (
            "NUMERIC ROWS AGREE with independent recomputation; the three "
            "algebraic power claims hold on all 25 W(E6) classes; invariants "
            "and Aut values agree with prior outputs. TWO DEFINITIONAL "
            "ERRORS: q=2 '#Frobenius classes' is 18, not 36; and under the "
            "same Frobenius-class definition F2 belongs in the "
            "same-partition group [2,128,2048,8192,131072] (tower omits it). "
            "Minor wording/reasoning issues listed in errors."
        ) if (len(errors) > 0 and checks_all_pass) else (
            "See checks / discrepancies / errors."),
        "elapsed_seconds": round(time.time() - t_start, 1),
        "w_e6_group_seconds": e6_seconds,
        "checks": checks,
        "checks_all_pass": checks_all_pass,
        "numeric_row_mismatches": row_mismatches,
        "discrepancies": discrepancies,
        "recomputed_rows": recomputed,
        "tower_rows": {str(q): trows[q] for q in QS},
        "frobenius_classes": {
            "strict_counts": {str(q): len(part_frob[q]) for q in QS},
            "tower_counts": {str(q): trows[q]["n_frobenius_classes"] for q in QS},
            "strict_partition_sizes": {
                str(q): {str(k): v for k, v in sorted(
                    Counter(len(b) for b in part_frob[q]).items())}
                for q in QS},
        },
        "same_partition_groups": {
            "tower_json": tower["same_partition_groups"],
            "tower_convention_reproduced": groups_tower,
            "frobenius_class_convention": groups_frob,
            "equal_pairs_frobenius": eq_pairs,
            "equal_pairs_tower_convention": eq_pairs_tower,
        },
        "w_e6": {
            "group_order": len(group),
            "n_classes": len(buckets),
            "unmatched_elements": unmatched,
            "bad_conjugation_edges": bad_conj,
            "class_sizes_match_field_spectrum": checks[
                "class_sizes_match_field_spectrum"],
            "g14_eq_g2_all25": checks["all25_g14_eq_g2"],
            "g7_eq_g": checks["all25_g7_eq_g"],
            "g11_eq_g": checks["all25_g11_eq_g"],
            "g13_eq_g": checks["all25_g13_eq_g"],
            "g17_eq_g": checks["all25_g17_eq_g"],
            "g16_eq_g8": checks["all25_g16_eq_g8"],
            "power_table": power_table,
            "class_power_map_json_mismatch_k1_6": pow_json_mismatch,
            "row_label_mismatches_18x36": label_row_mismatch,
        },
        "iso_counts": {
            "exact_evidence": iso_evidence,
            "bounds_evidence": {str(q): bounds_evidence[q] for q in bounds_evidence},
        },
        "invariants": {
            "q_le_64": {str(q): inv[q] for q in sorted(inv)},
            "tower_strings": {str(q): trows[q]["invariants_complete"] for q in QS},
            "tower_string_mismatches": inv_mismatch,
            "profile_keys_q_ge_128": {str(q): later_profile_keys[q] for q in QS
                                       if q >= 128},
        },
        "aut": {
            "evidence": {str(q): aut[q] for q in sorted(aut)},
            "tower_aut": {str(q): trows[q]["aut"] for q in QS},
            "mismatches": aut_mismatch,
            "f1024_note": "not enumerated in K2970; predicted 25920 via "
                          "|Aut_F4|=25920 <= |Aut_F1024| <= geometric Aut=25920",
        },
        "k2950_2976_spotcheck": {
            "items_read": sorted(ktitles),
            "title_token_checks": spot,
            "tokens_not_found": k_spots_missing,
        },
        "errors_and_misstatements": errors,
        "concerns": [
            "q=2 row mixes '#F2-isomorphism classes' with '#Frobenius classes'; "
            "K2964 explicitly says F2 has 18 Frobenius classes.",
            "Because of the q=2 convention, same_partition_groups omits F2 from "
            "the 128/2048/8192/131072 group, contradicting K2977's own "
            "statement that F128's partition equals the F2 class partition.",
            "K2977 footnote's |Aut_F16| upper-bound justification for F1024 is "
            "not a field-containment argument (F1024 not a subfield of F16); "
            "value 25920 is still correct via geometric Aut=25920.",
        ],
    }
    with open(os.path.join(OUT, "verify_tower_summary.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(result, fh, indent=1, sort_keys=True, ensure_ascii=False)
        fh.write("\n")

    # ------------------------------------------------------------- console
    print("checks:", sum(1 for v in checks.values() if v), "/", len(checks),
          "passed; all_pass =", checks_all_pass)
    failed = [k for k, v in checks.items() if not v]
    if failed:
        print("FAILED checks:", failed)
    print("row mismatches (tower convention):", row_mismatches)
    print("iso/bounds discrepancies:", discrepancies)
    print("q=2 #Frob: tower", trows[2]["n_frobenius_classes"],
          "vs strict", len(part_frob[2]))
    print("tower groups:", tower["same_partition_groups"])
    print("frobenius groups:", groups_frob)
    print("g14=g2 all25:", checks["all25_g14_eq_g2"],
          "| g7=g11=g13=g17=g all25:",
          all(checks["all25_g%d_eq_g" % k] for k in (7, 11, 13, 17)),
          "| g16=g8 all25:", checks["all25_g16_eq_g8"])
    print("K spot tokens not found:", [s["item"] + ":" + s["token"]
                                         for s in k_spots_missing])
    print("elapsed:", round(time.time() - t_start, 1), "s")
    return result


if __name__ == "__main__":
    main()
