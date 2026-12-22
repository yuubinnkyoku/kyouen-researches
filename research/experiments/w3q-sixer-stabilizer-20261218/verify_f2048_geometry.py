"""Independent verification of output/f2048_base_change_geometry.json (K2972).

This script does NOT import f2048_base_change_geometry.py.  It re-enumerates
W(E6) with e6.enumerate_group (51840 elements), labels every element by
(order, cycle type, trace), composes literal g^11 = g^8 g^2 g for every element
(and cross-checks against naive repeated composition), and re-derives the
F_2048 partition, histograms and bounds.  It also cross-checks the smaller
q=4 and q=128 geometry files, whose point counts come from direct point
enumeration, as a sanity check of the q^2+1+q*Tr(Frob) formula.

Writes only output/verify_f2048_geometry.json.  Run with:
    uv run --locked python verify_f2048_geometry.py
"""
import json
import os
import sys
from collections import Counter, defaultdict
from math import gcd

HERE = os.path.dirname(os.path.abspath(__file__))
for path in (HERE, os.path.join(os.path.dirname(HERE), "w3q-e6-trace-set-20261217")):
    if path not in sys.path:
        sys.path.insert(0, path)
import e6  # noqa: E402

OUT = os.path.join(HERE, "output")
Q = 2048


def load_json(name):
    with open(os.path.join(OUT, name), encoding="utf-8") as fh:
        return json.load(fh)


def cycle_type(perm):
    seen = [False] * len(perm)
    parts = []
    for i in range(len(perm)):
        if seen[i]:
            continue
        j = i
        n = 0
        while not seen[j]:
            seen[j] = True
            j = perm[j]
            n += 1
        parts.append(n)
    return tuple(sorted(parts, reverse=True))


def perm_order(ct):
    o = 1
    for x in ct:
        o = o * x // gcd(o, x)
    return o


def fixed_lines_for_power(ct, k):
    """Number of fixed points of g^k on the 27 lines from cycle type of g."""
    return sum(d for d in ct if k % d == 0)


def pow_perm(p, k, ident):
    r = ident
    for _ in range(k):
        r = e6.compose(r, p)
    return r


def main():
    fs = load_json("field_spectrum.json")
    iso = load_json("f2_isomorphism_classes.json")
    f4 = load_json("f4_base_change_geometry.json")
    f128 = load_json("f128_base_change_geometry.json")
    f2048 = load_json("f2048_base_change_geometry.json")
    cpm = load_json("class_power_map.json")

    pc = {r["short_label"]: r for r in fs["per_class"]}
    labels = sorted(pc, key=lambda s: int(s[1:]))
    assert labels == ["C%d" % i for i in range(1, 26)]

    # ---- label dictionary from the stored class descriptors -------------
    key_to_label = {}
    for c in labels:
        r = pc[c]
        ct = tuple(sorted(r["cycle_type_27"], reverse=True))
        assert perm_order(ct) == r["order"], c
        key = (r["order"], ct, r["trace"])
        assert key not in key_to_label, c
        key_to_label[key] = c
    assert len(key_to_label) == 25
    assert sum(pc[c]["size"] for c in labels) == 51840

    # ---- independent W(E6) enumeration ----------------------------------
    gens = e6.generators()
    gd = e6.enumerate_group(gens)
    group = list(gd)
    assert len(group) == 51840 and len(set(group)) == 51840
    assert all(len(p) == 27 and sorted(p) == list(range(27)) for p in group)
    oracle = e6.TraceOracle()
    ident = e6.identity(27)
    assert e6.compose(ident, ident) == ident
    assert oracle.trace(ident) == 7

    elem_label = {}
    elem_ct = {}
    group_by_label = defaultdict(list)
    unmatched = 0
    order_count = Counter()
    for p in group:
        ct = cycle_type(p)
        key = (perm_order(ct), ct, oracle.trace(p))
        lab = key_to_label.get(key)
        order_count[perm_order(ct)] += 1
        if lab is None:
            unmatched += 1
        else:
            elem_label[p] = lab
            elem_ct[p] = ct
            group_by_label[lab].append(p)
    assert unmatched == 0, unmatched

    class_size_mismatches = {
        c: [len(group_by_label[c]), pc[c]["size"]]
        for c in labels
        if len(group_by_label[c]) != pc[c]["size"]
    }
    orders = sorted(order_count)
    orders_divisible_by_11 = [o for o in orders if o % 11 == 0]

    # ---- literal g^11 (and g^7) for every element -----------------------
    map11 = {}
    map7 = {}
    trace11_cls = {}
    trace7_cls = {}
    counts11 = Counter()
    counts7 = Counter()
    inconsistent11 = 0
    inconsistent7 = 0
    trace11_inconsistent = 0
    trace7_inconsistent = 0
    unmatched11 = 0
    unmatched7 = 0
    fast_naive_mismatch = 0
    ct11_differs = 0
    order11_differs = 0
    no_11_cycles_in_g = True
    no_11_cycles_in_g11 = True

    for p in group:
        lab = elem_label[p]
        ct = elem_ct[p]
        p2 = e6.compose(p, p)
        p4 = e6.compose(p2, p2)
        p8 = e6.compose(p4, p4)
        # claimed literal computation p^11 = p^8 * p^2 * p
        h11 = e6.compose(p8, e6.compose(p2, p))
        # naive repeated composition p^11 = p o p o ... o p
        r = p
        for _ in range(10):
            r = e6.compose(r, p)
        if r != h11:
            fast_naive_mismatch += 1
        # p^7 = p^4 * p^2 * p
        h7 = e6.compose(p4, e6.compose(p2, p))

        ct11 = cycle_type(h11)
        ct7 = cycle_type(h7)
        if ct11 != ct:
            ct11_differs += 1
        if perm_order(ct11) != perm_order(ct):
            order11_differs += 1
        if 11 in ct:
            no_11_cycles_in_g = False
        if 11 in ct11:
            no_11_cycles_in_g11 = False

        tr11 = oracle.trace(h11)
        tr7 = oracle.trace(h7)
        l11 = key_to_label.get((perm_order(ct11), ct11, tr11))
        l7 = key_to_label.get((perm_order(ct7), ct7, tr7))
        if l11 is None:
            unmatched11 += 1
        else:
            counts11[l11] += 1
            if lab in map11:
                if map11[lab] != l11:
                    inconsistent11 += 1
            else:
                map11[lab] = l11
            if lab in trace11_cls:
                if trace11_cls[lab] != tr11:
                    trace11_inconsistent += 1
            else:
                trace11_cls[lab] = tr11
        if l7 is None:
            unmatched7 += 1
        else:
            counts7[l7] += 1
            if lab in map7:
                if map7[lab] != l7:
                    inconsistent7 += 1
            else:
                map7[lab] = l7
            if lab in trace7_cls:
                if trace7_cls[lab] != tr7:
                    trace7_inconsistent += 1
            else:
                trace7_cls[lab] = tr7

    assert set(map11) == set(labels) and set(map7) == set(labels)
    assert set(trace11_cls) == set(labels) and set(trace7_cls) == set(labels)

    # ---- stored class_power_map has only powers 1..6 -------------------
    stored_power_keys = sorted(cpm["power"], key=int)
    stored_power_mismatches = []
    for n in range(1, 7):
        for c in labels:
            p = group_by_label[c][0]
            h = pow_perm(p, n, ident)
            ctn = cycle_type(h)
            labn = key_to_label.get((perm_order(ctn), ctn, oracle.trace(h)))
            if labn != cpm["power"][str(n)][c]:
                stored_power_mismatches.append({"n": n, "class": c,
                                                "ours": labn,
                                                "stored": cpm["power"][str(n)][c]})
    stored_power_map_agrees = not stored_power_mismatches

    # ---- 36 F2 orbits, classes, and the F2048 partition ----------------
    orbs = iso["orbits"]
    reps = sorted(o["rep"] for o in orbs)
    cls_f2 = {o["rep"]: o["class"] for o in orbs}
    assert len(reps) == 36 and len(set(reps)) == 36
    assert all(c in pc for c in cls_f2.values())
    f2_partition = defaultdict(list)
    for rep in reps:
        f2_partition[cls_f2[rep]].append(rep)
    f2_partition = {c: sorted(v) for c, v in f2_partition.items()}
    f2_sizes = {c: len(v) for c, v in f2_partition.items()}

    f2048_rows = {r["rep"]: r for r in f2048["rows"]}
    f128_rows = {r["rep"]: r for r in f128["rows"]}
    f4_rows = {r["rep"]: r for r in f4["rows"]}
    assert set(f2048_rows) == set(reps) and len(f2048["rows"]) == 36
    assert set(f128_rows) == set(reps) and len(f128["rows"]) == 36
    assert set(f4_rows) == set(reps) and len(f4["rows"]) == 36

    our_partition = defaultdict(list)
    pred_rows = {}
    row_mismatches = []
    direct_line_equals_c1_rows = 0
    cycle_type_formula_rows = 0
    point_formula_rows = 0
    for rep in reps:
        cl = cls_f2[rep]
        c11 = map11[cl]
        t11 = trace11_cls[cl]
        ct_g = tuple(sorted(pc[cl]["cycle_type_27"], reverse=True))
        # literal fixed-line count from the group representative's g^11
        p = group_by_label[cl][0]
        p2 = e6.compose(p, p)
        p4 = e6.compose(p2, p2)
        p8 = e6.compose(p4, p4)
        h11 = e6.compose(p8, e6.compose(p2, p))
        direct_fixed = sum(1 for i in range(27) if h11[i] == i)
        c1 = pc[cl]["cycle_type_27"].count(1)
        formula_fixed = fixed_lines_for_power(ct_g, 11)
        c11_cycles = pc[cl]["cycle_type_27"].count(11)
        expected_lines = c1 + 11 * c11_cycles
        if direct_fixed == expected_lines and formula_fixed == expected_lines:
            cycle_type_formula_rows += 1
        if direct_fixed == c1:
            direct_line_equals_c1_rows += 1

        n_points = Q * Q + 1 + Q * t11
        if n_points == 4194305 + 2048 * t11:
            point_formula_rows += 1
        our_partition[c11].append(rep)
        pred = {"rep": rep, "class_f2": cl, "class_f2048": c11, "t11": t11,
                "n_points_f2048": n_points, "n_lines_f2048": direct_fixed}
        pred_rows[rep] = pred
        row = f2048_rows[rep]
        for k in ("class_f2", "class_f2048", "t11", "n_points_f2048",
                  "n_lines_f2048"):
            if row.get(k) != pred[k]:
                row_mismatches.append({"rep": rep, "field": k,
                                       "claimed": row.get(k), "ours": pred[k]})
    our_partition = {c: sorted(v) for c, v in our_partition.items()}
    our_sizes = {c: len(v) for c, v in our_partition.items()}

    claimed_sizes = f2048["f2048_frobenius_classes"]["sizes"]
    claimed_partition = f2048["f2048_frobenius_classes"]["class_to_reps"]
    f128_sizes = f128["f128_frobenius_classes"]["sizes"]
    f128_partition = f128["f128_frobenius_classes"]["class_to_reps"]

    partition_matches_claimed = (
        our_partition == {c: sorted(v) for c, v in claimed_partition.items()}
        and our_sizes == {c: int(v) for c, v in claimed_sizes.items()})
    partition_matches_f128 = (
        our_partition == {c: sorted(v) for c, v in f128_partition.items()}
        and our_sizes == {c: int(v) for c, v in f128_sizes.items()})
    partition_matches_f2 = (our_partition == f2_partition)
    claimed_partition_matches_f128 = (
        {c: sorted(v) for c, v in claimed_partition.items()}
        == {c: sorted(v) for c, v in f128_partition.items()}
        and {c: int(v) for c, v in claimed_sizes.items()}
        == {c: int(v) for c, v in f128_sizes.items()})

    # ---- histograms -----------------------------------------------------
    point_hist_ours_int = Counter(pred_rows[r]["n_points_f2048"] for r in reps)
    line_hist_ours_int = Counter(pred_rows[r]["n_lines_f2048"] for r in reps)
    point_hist_claimed_int = {int(k): int(v) for k, v in
                              f2048["point_count_histogram"].items()}
    line_hist_claimed_int = {int(k): int(v) for k, v in
                             f2048["line_count_histogram"].items()}
    point_hist_matches = dict(point_hist_ours_int) == point_hist_claimed_int
    line_hist_matches = dict(line_hist_ours_int) == line_hist_claimed_int
    t11_values_ours = sorted(set(pred_rows[r]["t11"] for r in reps))
    t11_values_claimed = sorted(f2048["summary"]["t11_values"])
    means = {
        "min_points_ours": min(pred_rows[r]["n_points_f2048"] for r in reps),
        "max_points_ours": max(pred_rows[r]["n_points_f2048"] for r in reps),
        "min_points_claimed": f2048["summary"]["min_points"],
        "max_points_claimed": f2048["summary"]["max_points"],
    }
    n27_ours = sum(1 for r in reps if pred_rows[r]["n_lines_f2048"] == 27)
    n27_claimed = f2048["summary"]["n_orbits_with_27_f2048_lines"]

    # ---- claimed maps and the t11=t7 observation -----------------------
    present = sorted(set(cls_f2.values()), key=lambda s: int(s[1:]))
    absent = [c for c in labels if c not in set(present)]
    claimed_present_map = {c: v for c, v in
                           f2048["class_f2_to_class_f2048"].items()}
    f128_map = {c: (v[0] if isinstance(v, list) else v) for c, v in
                f128["class_f2_to_class_f128"].items()}
    our_present_map = {c: map11[c] for c in present}
    present_map_matches_claimed = our_present_map == claimed_present_map
    present_map_matches_f128 = our_present_map == f128_map
    f128_map_matches_claimed = {c: f128_map[c] for c in present} == claimed_present_map
    our_g7_present_map = {c: map7[c] for c in present}
    g7_map_matches_f128 = our_g7_present_map == f128_map

    map11_identity_all = all(map11[c] == c for c in labels)
    map7_identity_all = all(map7[c] == c for c in labels)
    t11_eq_t1_all = all(trace11_cls[c] == pc[c]["trace"] for c in labels)
    t7_eq_t1_all = all(trace7_cls[c] == pc[c]["trace"] for c in labels)
    t11_eq_t7_present = all(
        trace11_cls[c] == trace7_cls[c] and map11[c] == map7[c] for c in present)
    t11_eq_t7_absent = all(
        trace11_cls[c] == trace7_cls[c] and map11[c] == map7[c] for c in absent)
    t11_eq_t7_all = all(trace11_cls[c] == trace7_cls[c] for c in labels)
    claimed_t11 = {c: f2048["t11_of_class"][c] for c in labels}
    t11_matches_claimed_all = all(claimed_t11[c] == trace11_cls[c]
                                  for c in labels)

    # ---- bounds and subfields ------------------------------------------
    n_distinct = len(our_partition)
    upper = len(reps)
    claimed_lower = f2048["bounds_f2048_classes"]["lower"]
    claimed_upper = f2048["bounds_f2048_classes"]["upper"]
    subfield_degrees = list(range(1, 12))
    field_labels = ["F%d" % (2 ** d) for d in subfield_degrees]
    proper_divisors = [d for d in subfield_degrees
                       if d != 11 and 11 % d == 0]
    proper_subfields = [f for f, d in zip(field_labels, subfield_degrees)
                        if d != 11 and 11 % d == 0]
    proper_intersections = sorted({gcd(11, d) for d in range(1, 11)})
    only_f2_proper_subfield = proper_subfields == ["F2"]
    eleven_is_prime = all(11 % k for k in range(2, 11))

    # ---- smaller-q sanity: q=4 and q=128 direct point counts ------------
    f4_info = {"rows_checked": 0, "class_mismatches": [],
               "point_mismatches": [], "line_mismatches": [],
               "point_formula_matches": True, "line_formula_matches": True,
               "square_class_matches": True}
    for rep in reps:
        cl = cls_f2[rep]
        ct_g = tuple(sorted(pc[cl]["cycle_type_27"], reverse=True))
        p = group_by_label[cl][0]
        h2 = e6.compose(p, p)
        ct2 = cycle_type(h2)
        t2 = oracle.trace(h2)
        cls2 = key_to_label.get((perm_order(ct2), ct2, t2))
        row = f4_rows[rep]
        f4_info["rows_checked"] += 1
        if row.get("class_f2") != cl or cls2 is None or row.get("square_class_f4") != cls2:
            f4_info["class_mismatches"].append(rep)
            f4_info["square_class_matches"] = False
        exp_points = 4 * 4 + 1 + 4 * t2
        if row.get("n_points_f4") != exp_points:
            f4_info["point_mismatches"].append(
                {"rep": rep, "claimed": row.get("n_points_f4"),
                 "formula": exp_points, "t2": t2})
            f4_info["point_formula_matches"] = False
        exp_lines = fixed_lines_for_power(ct_g, 2)
        if row.get("n_lines_f4") != exp_lines:
            f4_info["line_mismatches"].append(rep)
            f4_info["line_formula_matches"] = False

    f128_info = {"rows_checked": 0, "class_mismatches": [],
                 "point_mismatches": [], "line_mismatches": [],
                 "t7_matches_t11_rows": 0,
                 "point_formula_matches": True, "line_formula_matches": True}
    for rep in reps:
        cl = cls_f2[rep]
        ct_g = tuple(sorted(pc[cl]["cycle_type_27"], reverse=True))
        p = group_by_label[cl][0]
        p2 = e6.compose(p, p)
        p4 = e6.compose(p2, p2)
        h7 = e6.compose(p4, e6.compose(p2, p))
        ct7 = cycle_type(h7)
        t7 = oracle.trace(h7)
        cls7 = key_to_label.get((perm_order(ct7), ct7, t7))
        row = f128_rows[rep]
        f128_info["rows_checked"] += 1
        if cls7 != map7[cl] or row.get("class_f2") != cl or row.get("class_f128") != cls7:
            f128_info["class_mismatches"].append(rep)
        exp_points = 128 * 128 + 1 + 128 * t7
        if row.get("n_points_f128") != exp_points or row.get("t7") != t7:
            f128_info["point_mismatches"].append(
                {"rep": rep, "claimed": row.get("n_points_f128"),
                 "formula": exp_points, "t7": t7,
                 "claimed_t7": row.get("t7")})
            f128_info["point_formula_matches"] = False
        exp_lines = fixed_lines_for_power(ct_g, 7)
        if row.get("n_lines_f128") != exp_lines:
            f128_info["line_mismatches"].append(rep)
            f128_info["line_formula_matches"] = False
        if row.get("t7") == trace11_cls[cl] and row.get("class_f128") == map11[cl]:
            f128_info["t7_matches_t11_rows"] += 1

    # ---- assemble discrepancies ----------------------------------------
    discrepancies = []
    if unmatched or class_size_mismatches:
        discrepancies.append("element class labelling does not match field_spectrum")
    if inconsistent11 or unmatched11 or trace11_inconsistent:
        discrepancies.append("g^11 class/trace not constant on a conjugacy class")
    if fast_naive_mismatch:
        discrepancies.append("p^8*p^2*p differs from naive p^11")
    if ct11_differs or order11_differs:
        discrepancies.append("g^11 cycle type/order not preserved")
    if orders_divisible_by_11:
        discrepancies.append("element order divisible by 11")
    if not present_map_matches_claimed:
        discrepancies.append("our g^11 map on present classes differs from claimed map")
    if not t11_matches_claimed_all:
        discrepancies.append("t11_of_class differs from computed trace(g^11)")
    if not partition_matches_claimed:
        discrepancies.append("F2048 partition differs from claimed")
    if not partition_matches_f128:
        discrepancies.append("F2048 partition differs from F128 partition")
    if not point_hist_matches:
        discrepancies.append("point histogram differs")
    if not line_hist_matches:
        discrepancies.append("line histogram differs")
    if t11_values_ours != t11_values_claimed:
        discrepancies.append("t11 value set differs")
    if row_mismatches:
        discrepancies.append("F2048 rows differ")
    if n_distinct != claimed_lower or upper != claimed_upper:
        discrepancies.append("bounds numbers differ from claimed")
    if not (direct_line_equals_c1_rows == 36 and cycle_type_formula_rows == 36):
        discrepancies.append("line count formula c1 / fixed points of g^11 fails")
    if n27_ours != 0 or n27_claimed != 0:
        discrepancies.append("27-line orbit present")
    if not t11_eq_t7_present:
        discrepancies.append("t11=t7 fails on present classes")
    if not (f4_info["point_formula_matches"] and f4_info["line_formula_matches"]
            and f4_info["square_class_matches"]):
        discrepancies.append("q=4 sanity check fails")
    if not (f128_info["point_formula_matches"] and f128_info["line_formula_matches"]
            and not f128_info["class_mismatches"]):
        discrepancies.append("q=128 sanity check fails")
    if not only_f2_proper_subfield:
        discrepancies.append("only-F2-subfield statement fails")

    caveats = []
    if not map11_identity_all:
        caveats.append("our full 25-class power-11 map is not the identity; see power11.map11")
    caveats.append(
        "f2048_base_change_geometry.json stores class_f2_to_class_f2048 only for the "
        "18 present (F2-rational) classes; the 7 absent classes have t11 stored but no "
        "explicit g^11 class. Our independent full map gives [g^11]=[g] for %s classes."
        % (25 if map11_identity_all else "NOT all"))
    caveats.append(
        "bounds: 18 is valid because iso over F2048 => conjugate F2048-Frobenius => same "
        "class. 36 is valid for any base change (F2-iso => F2048-iso); it is not a "
        "consequence of 'no subfield closure'. The absence of a proper subfield only "
        "removes any additional closure constraint from intermediate fields.")
    if not map7_identity_all:
        caveats.append("g^7 class map is not the identity on all 25 classes; see power11.map7")
    if not (t11_eq_t7_absent):
        caveats.append("t11=t7 fails on some of the 7 classes absent over F2 (not claimed by K2972).")
    if not t11_eq_t1_all:
        caveats.append("t11 != t1 for some classes")
    if not map11_identity_all:
        caveats.append("claimed output implies identity via its t11=t1 for all 25, "
                       "but does not store the absent map")

    result = {
        "about": "independent verification of output/f2048_base_change_geometry.json (K2972)",
        "verdict": "AGREE" if not discrepancies else "DISCREPANCIES",
        "discrepancies": discrepancies,
        "caveats": caveats,
        "group": {
            "order": len(group),
            "distinct": len(set(group)),
            "n_classes": len(labels),
            "element_orders": {str(k): v for k, v in sorted(order_count.items())},
            "orders_divisible_by_11": orders_divisible_by_11,
            "class_sizes_match_field_spectrum": not class_size_mismatches,
            "class_size_mismatches": class_size_mismatches,
            "unmatched_elements": unmatched,
            "identity_trace": oracle.trace(ident),
        },
        "power11": {
            "elements_checked": len(group),
            "map11": {c: map11[c] for c in labels},
            "map7": {c: map7[c] for c in labels},
            "trace11_of_class": {c: trace11_cls[c] for c in labels},
            "trace7_of_class": {c: trace7_cls[c] for c in labels},
            "trace1_of_class": {c: pc[c]["trace"] for c in labels},
            "all_elements_consistent": (inconsistent11 == 0 and unmatched11 == 0
                                        and trace11_inconsistent == 0),
            "inconsistent_elements": inconsistent11,
            "unmatched_g11": unmatched11,
            "trace11_inconsistent_elements": trace11_inconsistent,
            "fast_equals_naive_all_elements": fast_naive_mismatch == 0,
            "fast_naive_mismatches": fast_naive_mismatch,
            "cycle_type_preserved_all_elements": ct11_differs == 0,
            "cycle_type_differences": ct11_differs,
            "order_preserved_all_elements": order11_differs == 0,
            "order_differences": order11_differs,
            "order_g11_image_counts_equal_class_sizes": all(
                counts11[c] == pc[c]["size"] for c in labels),
            "no_11_cycles_in_g": no_11_cycles_in_g,
            "no_11_cycles_in_g11": no_11_cycles_in_g11,
            "map11_identity_all_25": map11_identity_all,
            "map7_identity_all_25": map7_identity_all,
            "g7_equals_g11_all_25": all(map11[c] == map7[c] for c in labels),
            "g7_equals_g11_present": all(map11[c] == map7[c] for c in present),
            "g7_equals_g11_absent": all(map11[c] == map7[c] for c in absent),
            "g7_equals_g11_absent_classes": [c for c in absent
                                              if map11[c] != map7[c]],
            "t11_eq_t7_present": t11_eq_t7_present,
            "t11_eq_t7_absent": t11_eq_t7_absent,
            "t11_eq_t7_all_25": t11_eq_t7_all,
            "t11_eq_t1_all_25": t11_eq_t1_all,
            "t7_eq_t1_all_25": t7_eq_t1_all,
            "t11_matches_claimed_all_25": t11_matches_claimed_all,
            "t11_equals_g7_class_trace": all(
                trace11_cls[c] == trace7_cls[c] for c in labels),
            "claimed_present_map": claimed_present_map,
            "our_present_map": our_present_map,
            "present_map_matches_claimed": present_map_matches_claimed,
            "present_map_matches_f128": present_map_matches_f128,
            "f128_map_matches_claimed": f128_map_matches_claimed,
            "g7_present_map_matches_f128": g7_map_matches_f128,
            "stored_class_power_map_keys": stored_power_keys,
            "stored_class_power_map_has_power_11": "11" in cpm["power"],
            "stored_class_power_map_n1_to_6_agrees": stored_power_map_agrees,
            "stored_power_map_mismatches": stored_power_mismatches,
            "why_t11_eq_t7": ("direct computation gives [g^11]=[g^7]=[g] on the 18 "
                              "present classes (indeed all 25), hence traces agree; "
                              "the F128 label map is the identity on those classes."),
        },
        "f2048_partition": {
            "n_f2_orbits": len(reps),
            "our_n_classes": n_distinct,
            "our_sizes": {c: our_sizes[c] for c in sorted(our_sizes, key=lambda s: int(s[1:]))},
            "claimed_sizes": {c: int(v) for c, v in claimed_sizes.items()},
            "our_class_to_reps": {c: our_partition[c] for c in
                                  sorted(our_partition, key=lambda s: int(s[1:]))},
            "matches_claimed_partition": partition_matches_claimed,
            "matches_f128_partition": partition_matches_f128,
            "matches_f2_class_partition": partition_matches_f2,
            "claimed_matches_f128_partition": claimed_partition_matches_f128,
            "f2_class_partition_sizes": f2_sizes,
            "row_mismatches": row_mismatches,
            "rows_checked": len(reps),
            "point_histogram_ours": {str(k): v for k, v in sorted(point_hist_ours_int.items())},
            "point_histogram_claimed": {str(k): v for k, v in sorted(point_hist_claimed_int.items())},
            "point_histogram_matches": point_hist_matches,
            "point_formula_rows_ok": point_formula_rows,
            "line_histogram_ours": {str(k): v for k, v in sorted(line_hist_ours_int.items())},
            "line_histogram_claimed": {str(k): v for k, v in sorted(line_hist_claimed_int.items())},
            "line_histogram_matches": line_hist_matches,
            "direct_fixed_lines_equal_c1_rows": direct_line_equals_c1_rows,
            "cycle_type_line_formula_rows_ok": cycle_type_formula_rows,
            "t11_values_ours": t11_values_ours,
            "t11_values_claimed": t11_values_claimed,
            "t11_values_match": t11_values_ours == t11_values_claimed,
            "points_minmax": means,
            "n_orbits_with_27_lines_ours": n27_ours,
            "n_orbits_with_27_lines_claimed": n27_claimed,
            "no_27_line_orbits": n27_ours == 0,
        },
        "bounds": {
            "lower": n_distinct,
            "upper": upper,
            "claimed_lower": claimed_lower,
            "claimed_upper": claimed_upper,
            "lower_matches_claimed": n_distinct == claimed_lower,
            "upper_matches_claimed": upper == claimed_upper,
            "lower_equals_distinct_f2048_frobenius_classes": n_distinct == 18,
            "upper_equals_number_of_f2_orbits": len(reps) == 36,
            "lower_valid_reason": ("if two F2-classes became isomorphic over F2048, "
                                   "their F2048-Frobenius elements would be conjugate "
                                   "in W(E6); our 18 distinct classes force >=18 "
                                   "F2048-isomorphism classes."),
            "upper_valid_reason": ("every base-changed surface is the base change of "
                                   "one of the 36 F2-isomorphism classes and base "
                                   "change can only merge, never split, classes; so "
                                   "N_F2048 <= 36 for any extension."),
            "upper_requires_no_subfield_closure": False,
            "subfields": {
                "F2048": "F_{2^11}, 11 prime",
                "eleven_is_prime": eleven_is_prime,
                "our_field_degrees": subfield_degrees,
                "our_fields": field_labels,
                "degrees_of_proper_subfields": proper_divisors,
                "proper_subfields_among_our_fields": proper_subfields,
                "only_F2_is_proper_subfield": only_f2_proper_subfield,
                "intersection_with_F2_through_F1024": "F%d" % (2 ** proper_intersections[0]),
                "note": ("F_{2^a} subset F_{2^b} iff a|b; among degrees 1..10 only "
                         "degree 1 divides 11, so only F2 is a proper subfield."),
            },
        },
        "sanity_smaller_q": {
            "q4_direct_geometry": f4_info,
            "q128_direct_geometry": f128_info,
            "t7_matches_t11_all_36_reps": f128_info["t7_matches_t11_rows"] == 36,
            "direct_point_counts_source": ("f4 n_points_f4 and f128 n_points_f128 are "
                                           "direct point enumerations in the stored "
                                           "outputs; both obey q^2+1+q*t."),
        },
    }

    with open(os.path.join(OUT, "verify_f2048_geometry.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(result, fh, indent=1, sort_keys=True)
        fh.write("\n")

    print("verdict:", result["verdict"])
    for d in discrepancies:
        print("DISCREPANCY:", d)
    print("orders:", orders, "div by 11:", orders_divisible_by_11)
    print("map11 identity all 25:", map11_identity_all,
          "map7 identity all 25:", map7_identity_all)
    print("map11:", {c: map11[c] for c in labels})
    print("map7:", {c: map7[c] for c in labels})
    print("t11==t7 present/absent/all:", t11_eq_t7_present, t11_eq_t7_absent, t11_eq_t7_all)
    print("present map matches claimed/f128:", present_map_matches_claimed,
          present_map_matches_f128)
    print("n classes:", n_distinct, "sizes:", our_sizes)
    print("partition==claimed/f128/f2:", partition_matches_claimed,
          partition_matches_f128, partition_matches_f2)
    print("point hist matches:", point_hist_matches, "line hist matches:", line_hist_matches)
    print("row mismatches:", len(row_mismatches), "n27:", n27_ours)
    print("q4 sanity:", {k: f4_info[k] for k in ("point_formula_matches",
                                                 "line_formula_matches",
                                                 "square_class_matches")})
    print("q128 sanity:", {k: f128_info[k] for k in ("point_formula_matches",
                                                     "line_formula_matches",
                                                     "t7_matches_t11_rows")})
    print("proper subfields among our fields:", proper_subfields)
    print("caveats:")
    for c in caveats:
        print(" -", c)
    return result


if __name__ == "__main__":
    main()
