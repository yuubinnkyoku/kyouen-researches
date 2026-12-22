"""Independent verification of output/f4096_base_change_geometry.json (K2973).

Does NOT import f4096_base_change_geometry.py.  Recomputes everything from the
input JSONs and from a fresh enumeration of W(E6) with e6.enumerate_group
(51840 elements, 25 classes):

  1. labels all 51840 elements by (order, 27-line cycle type, trace), checks the
     class sizes, computes literal g^k for k = 1..6 and g^12 = (g^6)^2 for every
     element, and verifies
         [g^12] = power[2][power[6][[g]]]   (constant on each class),
     that the stored power maps power[1..6] are correct, and that
         trace(g^12) == field_spectrum.trace of the class [g^12].
  2. rebuilds the 36 rows of the F_4096 base-change file: F_4096-Frobenius
     class, t12, #X(F_4096) = 4096^2 + 1 + 4096*t12, and
     #F_4096-lines = c1 + 2 c2 + 3 c3 + 4 c4 + 6 c6 + 12 c12, where the latter
     is also checked against the literal number of fixed points of g^12 on the
     27 lines.  Verifies the partition, its sizes, both histograms, the t12
     value set and the 24-element list of orbits with 27 F_4096-lines.
  3. recomputes the transitive closure of the F16-isomorphism classes and the
     F64-isomorphism components: 19 components, a partition of the 36 reps,
     every component inside one F_4096-Frobenius class, and compares with the
     claimed closure.  Also re-derives the F64 closure from the stored F4/F8
     isomorphism classes as an integrity check of the F64 relation.
  4. verifies the subfield containment arithmetic (F16, F64 subset F4096; F32,
     F128, F256, F512, F1024, F2048 not) and the bound logic 4 <= N <= 19.
  5. small-q sanity of the formula machinery: q=2 direct evaluation of the
     cubic at all 15 points of PG(3,2) for all 36 reps, and the stored direct
     point/line counts at q = 4, 8, 16, 32 (plus q = 64) compared with
     q^2 + 1 + q*trace(g^k) and fixed points of g^k on the 27 lines.

Writes only output/verify_f4096_geometry.json.  Run with:
    uv run --locked python verify_f4096_geometry.py
"""
import hashlib
import json
import os
import sys
from collections import Counter, defaultdict
from math import gcd

HERE = os.path.dirname(os.path.abspath(__file__))
for _path in (HERE, os.path.join(os.path.dirname(HERE), "w3q-e6-trace-set-20261217")):
    if _path not in sys.path:
        sys.path.insert(0, _path)
import e6  # noqa: E402
import census  # noqa: E402

OUT = os.path.join(HERE, "output")
Q = 4096
EXP = 12
POINT_BASE = Q * Q + 1  # 16777217

INPUT_FILES = [
    "f4096_base_change_geometry.json",
    "f2_isomorphism_classes.json",
    "field_spectrum.json",
    "class_power_map.json",
    "f16_isomorphism_classes_final.json",
    "f64_base_change_geometry.json",
    "f4_isomorphism_classes.json",
    "f8_isomorphism_classes.json",
    "f4_base_change_geometry.json",
    "f8_base_change_geometry.json",
    "f16_base_change_geometry.json",
    "f32_base_change_geometry.json",
    "f64_base_change_geometry.json",
    "verify_f1024_geometry.json",
]


def load_json(name):
    with open(os.path.join(OUT, name), encoding="utf-8") as fh:
        return json.load(fh)


def sha256_file(name):
    h = hashlib.sha256()
    with open(os.path.join(OUT, name), "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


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
    """Fixed points of g^k on the 27 lines, from the cycle type of g."""
    return sum(d for d in ct if k % d == 0)


def pow_perm(p, k, ident):
    r = ident
    for _ in range(k):
        r = e6.compose(r, p)
    return r


def partition_set(groups):
    return {frozenset(sorted(g)) for g in groups}


def union_closure(groups, reps):
    """Transitive closure of a list of groups on the 36 reps."""
    idx = {r: i for i, r in enumerate(reps)}
    parent = list(range(len(reps)))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def union(a, b):
        ra, rb = find(a), find(b)
        if ra != rb:
            parent[ra] = rb

    for grp in groups:
        members = sorted(grp)
        for x in members[1:]:
            union(idx[members[0]], idx[x])
    byroot = defaultdict(list)
    for r in reps:
        byroot[find(idx[r])].append(r)
    return sorted((sorted(v) for v in byroot.values()), key=lambda v: (-len(v), v))


def balanced_checks(checks, failures, name, ok, detail=None):
    checks[name] = bool(ok)
    if not ok:
        failures.append({"check": name, "detail": detail})
    return bool(ok)


def main():
    inputs = {name: load_json(name) for name in sorted(set(INPUT_FILES))}
    fs = inputs["field_spectrum.json"]
    iso = inputs["f2_isomorphism_classes.json"]
    cpm = inputs["class_power_map.json"]
    f16 = inputs["f16_isomorphism_classes_final.json"]
    f64 = inputs["f64_base_change_geometry.json"]
    f4096 = inputs["f4096_base_change_geometry.json"]

    checks = {}
    failures = []
    info = {}

    # ------------------------------------------------------------ class dictionary
    pc = {r["short_label"]: r for r in fs["per_class"]}
    labels = sorted(pc, key=lambda s: int(s[1:]))
    assert labels == ["C%d" % i for i in range(1, 26)]
    key_to_label = {}
    for c in labels:
        r = pc[c]
        ct = tuple(sorted(r["cycle_type_27"], reverse=True))
        assert sum(ct) == 27 and perm_order(ct) == r["order"], c
        key = (r["order"], ct, r["trace"])
        assert key not in key_to_label, c
        key_to_label[key] = c
    balanced_checks(checks, failures, "field_spectrum_25_distinct_class_keys",
                    len(key_to_label) == 25)
    balanced_checks(checks, failures, "field_spectrum_sizes_sum_51840",
                    sum(pc[c]["size"] for c in labels) == 51840)

    # --------------------------------------------------- independent W(E6) group
    group = list(e6.enumerate_group(e6.generators()))
    oracle = e6.TraceOracle()
    ident = e6.identity(27)
    balanced_checks(checks, failures, "group_order_51840",
                    len(group) == 51840 and len(set(group)) == 51840,
                    len(group))
    balanced_checks(checks, failures, "all_elements_are_permutations_of_27_lines",
                    all(len(p) == 27 and sorted(p) == list(range(27)) for p in group))
    balanced_checks(checks, failures, "identity_trace_7", oracle.trace(ident) == 7,
                    oracle.trace(ident))

    group_by_label = defaultdict(list)
    elem_label = {}
    elem_ct = {}
    unmatched = 0
    for p in group:
        ct = cycle_type(p)
        lab = key_to_label.get((perm_order(ct), ct, oracle.trace(p)))
        if lab is None:
            unmatched += 1
        else:
            elem_label[p] = lab
            elem_ct[p] = ct
            group_by_label[lab].append(p)
    balanced_checks(checks, failures, "every_group_element_identified_with_a_class",
                    unmatched == 0, unmatched)
    ours_sizes = {c: len(group_by_label[c]) for c in labels}
    claimed_sizes_ps = {c: pc[c]["size"] for c in labels}
    balanced_checks(checks, failures, "class_sizes_equal_field_spectrum",
                    ours_sizes == claimed_sizes_ps,
                    {c: [ours_sizes[c], claimed_sizes_ps[c]] for c in labels
                     if ours_sizes[c] != claimed_sizes_ps[c]})

    # ----------------------------------- literal powers g^k and g^12 for all 51840
    power_classes = {n: defaultdict(set) for n in range(1, 7)}  # n -> F2 label -> {class of g^n}
    trace_of_power = {n: defaultdict(set) for n in range(1, 7)}
    class12_values = defaultdict(set)
    trace12_values = defaultdict(set)
    unmatched_powers = 0
    naive_mismatch = 0

    for p in group:
        lab = elem_label[p]
        p2 = e6.compose(p, p)
        p3 = e6.compose(p2, p)
        p4 = e6.compose(p2, p2)
        p5 = e6.compose(p4, p)
        p6 = e6.compose(p3, p3)
        p12 = e6.compose(p6, p6)
        # naive repeated composition g^12 = g o g o ... o g (11 further factors)
        run = p
        for _ in range(11):
            run = e6.compose(run, p)
        if run != p12:
            naive_mismatch += 1
        for n, h in ((1, p), (2, p2), (3, p3), (4, p4), (5, p5), (6, p6)):
            ctn = cycle_type(h)
            trn = oracle.trace(h)
            labn = key_to_label.get((perm_order(ctn), ctn, trn))
            if labn is None:
                unmatched_powers += 1
            trace_of_power[n][lab].add(trn)
            power_classes[n][lab].add(labn)
        ct12 = cycle_type(p12)
        tr12 = oracle.trace(p12)
        lab12 = key_to_label.get((perm_order(ct12), ct12, tr12))
        if lab12 is None:
            unmatched_powers += 1
        class12_values[lab].add(lab12)
        trace12_values[lab].add(tr12)

    balanced_checks(checks, failures,
                    "g12_by_g6_squared_equals_naive_repeated_composition_all_51840",
                    naive_mismatch == 0, naive_mismatch)
    balanced_checks(checks, failures, "all_power_classes_identified",
                    unmatched_powers == 0, unmatched_powers)

    direct_power = {}
    for n in range(1, 7):
        direct = {}
        for c in labels:
            vals = power_classes[n][c]
            direct[c] = next(iter(vals)) if len(vals) == 1 else None
        direct_power[n] = direct
    direct12 = {}
    for c in labels:
        vals = class12_values[c]
        direct12[c] = next(iter(vals)) if len(vals) == 1 else None
    t_by_class = {}
    for n in range(1, 7):
        t_by_class[n] = {
            c: (next(iter(trace_of_power[n][c]))
                if len(trace_of_power[n][c]) == 1 else None)
            for c in labels
        }
    t12_by_class = {
        c: (next(iter(trace12_values[c])) if len(trace12_values[c]) == 1 else None)
        for c in labels
    }

    constant_ok = (all(direct_power[n][c] is not None for n in range(1, 7)
                       for c in labels)
                   and all(direct12[c] is not None for c in labels))
    balanced_checks(checks, failures,
                    "each_power_class_is_constant_on_each_conjugacy_class_all_elements",
                    constant_ok,
                    {"class12_sizes": {c: len(class12_values[c]) for c in labels},
                     "trace12_sizes": {c: len(trace12_values[c]) for c in labels}})

    # stored class_power_map power[1..6] agrees with literal g^k for every class
    cpm_power_keys = sorted(cpm["power"], key=int)
    power_map_mismatches = []
    for n in range(1, 7):
        for c in labels:
            stored = cpm["power"][str(n)][c]
            if stored != direct_power[n][c]:
                power_map_mismatches.append(
                    {"n": n, "class": c, "stored": stored,
                     "literal": direct_power[n][c]})
    balanced_checks(checks, failures,
                    "stored_class_power_map_1_to_6_equals_literal_group_powers",
                    cpm_power_keys == [str(i) for i in range(1, 7)]
                    and not power_map_mismatches,
                    power_map_mismatches[:10])

    cls12_from_map = {c: cpm["power"]["2"][cpm["power"]["6"][c]] for c in labels}
    cls12_from_literal_maps = {
        c: direct_power[2][direct_power[6][c]] for c in labels}
    balanced_checks(checks, failures,
                    "cls12_equals_power2_of_power6_all_25_classes",
                    cls12_from_map == cls12_from_literal_maps == direct12,
                    {c: [cls12_from_map[c], cls12_from_literal_maps[c],
                         direct12[c]] for c in labels
                     if not (cls12_from_map[c] == cls12_from_literal_maps[c]
                             == direct12[c])})

    t12_matches_trace = {
        c: [t12_by_class[c], pc[direct12[c]]["trace"]] for c in labels
        if t12_by_class[c] != pc[direct12[c]]["trace"]}
    balanced_checks(checks, failures,
                    "trace_g12_in_class_c_equals_field_spectrum_trace_of_cls12",
                    not t12_matches_trace, t12_matches_trace)

    # trace of a class representative matches the stored field_spectrum trace
    trace_rep_mismatch = {
        c: [oracle.trace(group_by_label[c][0]), pc[c]["trace"]] for c in labels
        if oracle.trace(group_by_label[c][0]) != pc[c]["trace"]}
    balanced_checks(checks, failures,
                    "oracle_trace_of_rep_equals_field_spectrum_trace_all_25",
                    not trace_rep_mismatch, trace_rep_mismatch)

    info["frobenius_power"] = {
        "exponent": EXP,
        "cls12_by_class": {c: direct12[c] for c in labels},
        "t12_by_class": {c: t12_by_class[c] for c in labels},
        "distinct_cls12": sorted(set(direct12.values()), key=lambda s: int(s[1:])),
        "map_definition": "cls12[c] = power[2][power[6][c]] = class of literal g^12",
        "g12_equals_g6_squared_naive_mismatches": naive_mismatch,
        "power_map_mismatches": power_map_mismatches,
    }

    # ------------------------------------------------------------- F4096 rows
    orbits = iso["orbits"]
    reps = sorted(o["rep"] for o in orbits)
    cls_f2 = {o["rep"]: o["class"] for o in orbits}
    rep_coeffs = {o["rep"]: o["rep_coefficients"] for o in orbits}
    balanced_checks(checks, failures, "36_f2_orbits_distinct",
                    len(reps) == 36 and len(set(reps)) == 36
                    and all(c in pc for c in cls_f2.values()))
    claimed_rows = f4096["rows"]
    claimed_by_rep = {}
    for row in claimed_rows:
        claimed_by_rep.setdefault(row["rep"], []).append(row)
    balanced_checks(checks, failures,
                    "f4096_rows_are_36_unique_reps_equal_f2_reps",
                    len(claimed_rows) == 36 and len(claimed_by_rep) == 36
                    and sorted(claimed_by_rep) == reps,
                    {"n_rows": len(claimed_rows),
                     "n_distinct": len(claimed_by_rep)})

    pred_rows = {}
    row_mismatches = []
    fixed_literal_mismatch = []
    fixed_formula_mismatch = []
    for rep in reps:
        cl = cls_f2[rep]
        c12 = direct12[cl]
        t12 = t12_by_class[cl]
        ct_g = tuple(sorted(pc[cl]["cycle_type_27"], reverse=True))
        p = group_by_label[cl][0]
        h12 = pow_perm(p, 12, ident)
        direct_fixed = sum(1 for i in range(27) if h12[i] == i)
        formula_fixed = fixed_lines_for_power(ct_g, 12)
        cc = Counter(ct_g)
        sum_formula = sum(d * cc.get(d, 0) for d in (1, 2, 3, 4, 6, 12))
        if not (direct_fixed == formula_fixed == sum_formula):
            fixed_literal_mismatch.append(
                {"rep": rep, "literal": direct_fixed, "formula": formula_fixed,
                 "sum_formula": sum_formula})
        # also verify literal h12 fixes according to g^12 cycle type directly
        hct = cycle_type(h12)
        direct_from_h12_ct = sum(1 for d in hct if d == 1)
        if direct_from_h12_ct != direct_fixed:
            fixed_formula_mismatch.append(
                {"rep": rep, "fixed": direct_fixed,
                 "ones_in_cycle_type_of_h12": direct_from_h12_ct})
        n_points = POINT_BASE + Q * t12
        pred = {"rep": rep, "class_f2": cl, "class_f4096": c12, "t12": t12,
                "n_points_f4096": n_points, "n_lines_f4096": formula_fixed}
        pred_rows[rep] = pred
        row = claimed_by_rep.get(rep, [{}])[0]
        for field in ("class_f2", "class_f4096", "t12", "n_points_f4096",
                      "n_lines_f4096"):
            if row.get(field) != pred[field]:
                row_mismatches.append({"rep": rep, "field": field,
                                       "claimed": row.get(field),
                                       "ours": pred[field]})
    balanced_checks(checks, failures,
                    "fixed_lines_of_g12_equal_c1_plus_2c2_plus_3c3_plus_4c4_plus_6c6_plus_12c12",
                    not fixed_literal_mismatch and not fixed_formula_mismatch,
                    {"literal_vs_formula": fixed_literal_mismatch[:8],
                     "h12_cycle_type": fixed_formula_mismatch[:8]})
    balanced_checks(checks, failures,
                    "all_36_rows_match_claim_class_t12_points_lines",
                    not row_mismatches, row_mismatches[:15])

    our_part = defaultdict(list)
    for rep in reps:
        our_part[pred_rows[rep]["class_f4096"]].append(rep)
    our_part = {c: sorted(v) for c, v in our_part.items()}
    our_part_sizes = {c: len(v) for c, v in our_part.items()}

    claimed_cls = f4096["f4096_frobenius_classes"]
    claimed_partition = {c: sorted(v) for c, v in claimed_cls["class_to_reps"].items()}
    claimed_sizes = {c: int(v) for c, v in claimed_cls["sizes"].items()}
    balanced_checks(checks, failures,
                    "f4096_frobenius_partition_matches_claim",
                    our_part == claimed_partition
                    and our_part_sizes == claimed_sizes
                    and claimed_cls["n"] == len(our_part),
                    {"ours_sizes": our_part_sizes,
                     "claimed_sizes": claimed_sizes})
    balanced_checks(checks, failures, "four_f4096_frobenius_classes",
                    len(our_part) == 4, our_part_sizes)
    balanced_checks(checks, failures, "f4096_class_sizes_24_6_2_4",
                    our_part_sizes == {"C1": 24, "C3": 6, "C11": 2, "C15": 4},
                    our_part_sizes)

    point_hist = dict(Counter(pred_rows[r]["n_points_f4096"] for r in reps))
    line_hist = dict(Counter(pred_rows[r]["n_lines_f4096"] for r in reps))
    claimed_point_hist = {int(k): int(v) for k, v in
                          f4096["point_count_histogram"].items()}
    claimed_line_hist = {int(k): int(v) for k, v in
                         f4096["line_count_histogram"].items()}
    balanced_checks(checks, failures, "point_count_histogram_matches_claim",
                    point_hist == claimed_point_hist,
                    {"ours": point_hist, "claimed": claimed_point_hist})
    balanced_checks(checks, failures, "line_count_histogram_matches_claim",
                    line_hist == claimed_line_hist,
                    {"ours": line_hist, "claimed": claimed_line_hist})
    balanced_checks(checks, failures,
                    "point_histogram_is_16769025_2_16773121_6_16785409_4_16805889_24",
                    point_hist == {16769025: 2, 16773121: 6,
                                   16785409: 4, 16805889: 24}, point_hist)
    balanced_checks(checks, failures,
                    "line_histogram_is_0_2_2_4_3_6_27_24",
                    line_hist == {0: 2, 2: 4, 3: 6, 27: 24}, line_hist)

    t12_values = sorted(set(pred_rows[r]["t12"] for r in reps))
    balanced_checks(checks, failures, "t12_values_equal_minus2_minus1_2_7",
                    t12_values == [-2, -1, 2, 7]
                    and sorted(f4096["summary"]["t12_values"]) == t12_values,
                    t12_values)

    orbits_27 = sorted(r for r in reps if pred_rows[r]["n_lines_f4096"] == 27)
    claimed_27 = sorted(f4096["summary"]["orbits_with_27_f4096_lines"])
    balanced_checks(checks, failures,
                    "24_orbits_with_27_f4096_lines_list_matches_claim",
                    len(orbits_27) == 24 and orbits_27 == claimed_27
                    and f4096["summary"]["n_orbits_with_27_f4096_lines"] == 24,
                    {"ours": orbits_27, "claimed": claimed_27})
    balanced_checks(checks, failures,
                    "orbits_with_27_lines_are_exactly_f4096_identity_class_C1",
                    set(orbits_27) == set(our_part.get("C1", [])),
                    {"n_27": len(orbits_27), "C1_size": len(our_part.get("C1", []))})

    summary = f4096["summary"]
    summary_consistent = (
        summary["min_points"] == min(r["n_points_f4096"] for r in pred_rows.values())
        and summary["max_points"] == max(r["n_points_f4096"] for r in pred_rows.values())
        and summary["lower_bound_f4096_classes"] == len(our_part)
        and summary["upper_bound_f4096_classes"] == 19)
    balanced_checks(checks, failures, "summary_min_max_and_bounds_fields_match",
                    summary_consistent, summary)
    balanced_checks(checks, failures, "claim_checks_block_all_true",
                    all(v is True for v in f4096["checks"].values()),
                    f4096["checks"])

    info["f4096_partition"] = {
        "n": len(our_part),
        "sizes": our_part_sizes,
        "class_to_reps": claimed_partition,
        "point_count_histogram": {str(k): v for k, v in sorted(point_hist.items())},
        "line_count_histogram": {str(k): v for k, v in sorted(line_hist.items())},
        "t12_values": t12_values,
        "orbits_with_27_lines": orbits_27,
        "point_count_formula_base": POINT_BASE,
        "rows_checked": len(pred_rows),
    }

    # ------------------------------------------------------------------ closure
    f16_groups = [sorted(int(x) for x in g) for g in f16["isomorphism_classes"]]
    f64_components = [sorted(int(x) for x in g)
                      for g in f64["isomorphism_closure"]["components"]]

    def is_partition(groups):
        flat = [x for g in groups for x in g]
        return sorted(flat) == reps and len(flat) == len(set(flat))

    balanced_checks(checks, failures, "f16_22_classes_partition_36",
                    is_partition(f16_groups) and len(f16_groups) == 22
                    and f16["n_f16_isomorphism_classes"] == 22,
                    len(f16_groups))
    f16_merged = [sorted(int(x) for x in g) for g in f16["merged_groups"]]
    f16_nonsingletons = sorted(g for g in f16_groups if len(g) > 1)
    balanced_checks(checks, failures,
                    "f16_class_list_consistent_with_merged_groups_and_singletons",
                    sorted(f16_merged) == f16_nonsingletons
                    and len(f16_merged) == f16["n_merged_groups"] == 9
                    and sum(1 for g in f16_groups if len(g) == 1)
                    == f16["n_singletons"] == 13,
                    {"merged": len(f16_merged),
                     "non_singletons": len(f16_nonsingletons)})
    balanced_checks(checks, failures, "f64_21_components_partition_36",
                    is_partition(f64_components) and len(f64_components) == 21
                    and f64["isomorphism_closure"]["n_components"] == 21,
                    len(f64_components))

    # integrity of the stored F64 closure: recompute it from F4/F8 classes
    f4_groups = [sorted(int(x) for x in c["members"])
                 for c in inputs["f4_isomorphism_classes.json"]["f4_isomorphism_classes"]]
    f8_groups = [sorted(int(x) for x in c["members"])
                 for c in inputs["f8_isomorphism_classes.json"]["f8_isomorphism_classes"]]
    f64_recomputed = union_closure(f4_groups + f8_groups, reps)
    balanced_checks(checks, failures,
                    "f64_closure_equals_transitive_closure_of_stored_f4_f8_isomorphisms",
                    partition_set(f64_recomputed) == partition_set(f64_components),
                    {"recomputed_n": len(f64_recomputed),
                     "stored_n": len(f64_components)})

    # F64 components inside one F64-Frobenius class (claim of the F64 file)
    f64_rows = {r["rep"]: r for r in f64["rows"]}
    f64_class_ok = all(
        len({f64_rows[r]["class_f64"] for r in comp}) == 1
        for comp in f64_components)
    balanced_checks(checks, failures,
                    "f64_components_inside_one_f64_frobenius_class",
                    f64_class_ok)

    # F16 classes and F64 components each inside one F4096-Frobenius class
    def blocks_inside_one_f4096_class(groups):
        bad = []
        for g in groups:
            vals = {direct12[cls_f2[r]] for r in g}
            if len(vals) != 1:
                bad.append(sorted(g))
        return bad

    f16_bad = blocks_inside_one_f4096_class(f16_groups)
    f64_bad = blocks_inside_one_f4096_class(f64_components)
    balanced_checks(checks, failures,
                    "f16_classes_each_inside_one_f4096_frobenius_class",
                    not f16_bad, f16_bad[:5])
    balanced_checks(checks, failures,
                    "f64_components_each_inside_one_f4096_frobenius_class",
                    not f64_bad, f64_bad[:5])

    closure = union_closure(f16_groups + f64_components, reps)
    claimed_closure = [sorted(int(x) for x in c)
                       for c in f4096["isomorphism_closure"]["components"]]
    closure_matches = (partition_set(closure) == partition_set(claimed_closure)
                       and closure == claimed_closure)
    balanced_checks(checks, failures,
                    "closure_of_f16_and_f64_isomorphisms_is_19_components_matching_claim",
                    len(closure) == 19
                    and f4096["isomorphism_closure"]["n_components"] == 19
                    and closure_matches,
                    {"ours_n": len(closure), "claimed_n": len(claimed_closure),
                     "exact_list_equal": closure == claimed_closure})
    balanced_checks(checks, failures, "closure_components_form_partition_of_36",
                    is_partition(closure))
    closure_inside = blocks_inside_one_f4096_class(closure)
    balanced_checks(checks, failures,
                    "every_closure_component_inside_one_f4096_frobenius_class",
                    not closure_inside, closure_inside[:5])
    balanced_checks(checks, failures,
                    "claim_closure_flag_true_matches_recomputation",
                    f4096["isomorphism_closure"]
                    ["each_component_inside_one_f4096_frobenius_class"] is True
                    and not closure_inside)

    closure_sizes = sorted((len(c) for c in closure), reverse=True)
    info["closure"] = {
        "n_f16_classes": len(f16_groups),
        "n_f64_components": len(f64_components),
        "n_closure_components": len(closure),
        "closure_component_sizes": closure_sizes,
        "components": closure,
        "matches_claimed_components": closure_matches,
        "f16_classes_inside_one_f4096_class": not f16_bad,
        "f64_components_inside_one_f4096_class": not f64_bad,
    }

    # ------------------------------------------------------------------- bounds
    lower = len(our_part)
    upper = len(closure)
    bounds_claim = f4096["bounds_f4096_classes"]
    bounds_ok = (bounds_claim["lower"] == lower
                 and bounds_claim["upper"] == upper
                 and lower <= upper
                 and bounds_claim["lower"] == 4
                 and bounds_claim["upper"] == 19)
    balanced_checks(checks, failures, "bounds_4_and_19_match_recomputation",
                    bounds_ok,
                    {"lower": lower, "upper": upper,
                     "claimed_lower": bounds_claim["lower"],
                     "claimed_upper": bounds_claim["upper"]})

    # subfield containment arithmetic
    dividers = [d for d in range(1, 13) if 12 % d == 0]
    non_dividers = [d for d in range(1, 13) if 12 % d != 0]
    contained = sorted("F%d" % (2 ** d) for d in dividers)
    not_contained = sorted("F%d" % (2 ** d) for d in non_dividers)
    divisor_criterion = {
        d: ((2 ** 12 - 1) % (2 ** d - 1) == 0) for d in range(1, 13)}
    criterion_ok = all(divisor_criterion[d] == (12 % d == 0)
                       for d in range(1, 13))
    subfield_ok = (
        contained == sorted(["F2", "F4", "F8", "F16", "F64", "F4096"])
        and not_contained == sorted(["F32", "F128", "F256", "F512",
                                     "F1024", "F2048"])
        and criterion_ok and 12 % 4 == 0 and 12 % 6 == 0)
    balanced_checks(checks, failures,
                    "subfields_F16_F64_in_F4096_and_F32_etc_not",
                    subfield_ok,
                    {"contained": contained, "not_contained": not_contained,
                     "divisibility_criterion_ok": criterion_ok})
    balanced_checks(checks, failures,
                    "bounds_logic_consistent_lower_classes_upper_closure",
                    lower <= upper and len(closure) == 19
                    and all(len({direct12[cls_f2[r]] for r in comp}) == 1
                            for comp in closure),
                    "distinct F4096-Frobenius classes are F4096-isomorphism "
                    "invariants (>=4); F16 and F64 isomorphisms persist over "
                    "F4096 (<=19)")

    info["bounds"] = {
        "lower": lower,
        "upper": upper,
        "claimed": {"lower": bounds_claim["lower"],
                    "upper": bounds_claim["upper"]},
        "lower_argument": "class of Frob_4096 = class of g^12 is an "
                          "F4096-isomorphism invariant; 4 distinct classes "
                          "among the 36 F2-orbits => N_F4096 >= 4",
        "upper_argument": "F16, F64 subset F4096 (4|12, 6|12), so every "
                          "F16- or F64-isomorphism persists over F4096; the "
                          "19-component generated relation is contained in "
                          "F4096-isomorphism => N_F4096 <= 19",
        "nesting_consistent_19_components_inside_4_classes": lower <= upper,
    }

    # ------------------------------------------------------- small-q sanity
    # q=2: direct evaluation at all 15 points of PG(3,2) for all 36 reps.
    MONO = list(census.MONO)

    def eval_f2(coeffs, x):
        val = 0
        for c, (a, b, cc, d) in zip(coeffs, MONO):
            if not c:
                continue
            if a and not ((x >> 0) & 1):
                continue
            if b and not ((x >> 1) & 1):
                continue
            if cc and not ((x >> 2) & 1):
                continue
            if d and not ((x >> 3) & 1):
                continue
            val ^= 1
        return val

    f2_counts = {}
    f2_mismatch = []
    for rep in reps:
        cnt = sum(1 for x in range(1, 16) if eval_f2(rep_coeffs[rep], x) == 0)
        f2_counts[rep] = cnt
        cl = cls_f2[rep]
        t1 = t_by_class[1][cl]
        if cnt != 4 + 1 + 2 * t1:
            f2_mismatch.append({"rep": rep, "count": cnt, "q2_plus_1_plus_q_t1": 5 + 2 * t1})
    f2_hist = dict(Counter(f2_counts[r] for r in reps))
    v1024 = inputs["verify_f1024_geometry.json"]
    stored_q2_hist = {int(k): int(v) for k, v in
                      v1024["small_q_direct"]["2"]["point_histogram"].items()}
    balanced_checks(checks, failures,
                    "q2_direct_15_point_counts_equal_5_plus_2_t1_all_36",
                    not f2_mismatch, f2_mismatch[:8])
    balanced_checks(checks, failures,
                    "q2_direct_point_histogram_matches_stored_direct_histogram",
                    f2_hist == stored_q2_hist,
                    {"ours": f2_hist, "stored": stored_q2_hist})

    small_q = {"2": {"source": "own direct evaluation at all 15 points of PG(3,2)",
                     "point_histogram": {str(k): v for k, v in sorted(f2_hist.items())},
                     "all_36_match": not f2_mismatch,
                     "matches_stored_direct_histogram": f2_hist == stored_q2_hist}}

    # Stored direct counts at q = 4, 8, 16, 32 (+ q = 64) from the geometry files.
    geo_specs = [
        (4, 2, "f4_base_change_geometry.json", "square_class_f4",
         "n_points_f4", "n_lines_f4"),
        (8, 3, "f8_base_change_geometry.json", "class_f8",
         "n_points_f8", "n_lines_f8"),
        (16, 4, "f16_base_change_geometry.json", "class_f16",
         "n_points_f16", "n_lines_f16"),
        (32, 5, "f32_base_change_geometry.json", "class_f32",
         "n_points_f32", "n_lines_f32"),
        (64, 6, "f64_base_change_geometry.json", "class_f64",
         "n_points_f64", "n_lines_f64"),
    ]
    for q, k, fname, cls_key, pts_key, lines_key in geo_specs:
        geo = inputs[fname]
        rows = {r["rep"]: r for r in geo["rows"]}
        point_mism = []
        line_mism = []
        class_mism = []
        for rep in reps:
            row = rows[rep]
            cl = cls_f2[rep]
            t = t_by_class[k][cl]
            expected_points = q * q + 1 + q * t
            if row.get(pts_key) != expected_points:
                point_mism.append({"rep": rep, "stored": row.get(pts_key),
                                   "formula": expected_points, "t": t})
            ct_g = tuple(sorted(pc[cl]["cycle_type_27"], reverse=True))
            expected_lines = fixed_lines_for_power(ct_g, k)
            if row.get(lines_key) != expected_lines:
                line_mism.append({"rep": rep, "stored": row.get(lines_key),
                                  "formula": expected_lines})
            if row.get(cls_key) != direct_power[k][cl]:
                class_mism.append({"rep": rep, "stored": row.get(cls_key),
                                   "literal_power_class": direct_power[k][cl]})
        ok = not point_mism and not line_mism and not class_mism
        balanced_checks(checks, failures,
                        "q%d_stored_direct_points_lines_and_class_match_formula"
                        % q, ok,
                        {"points": point_mism[:6], "lines": line_mism[:6],
                         "classes": class_mism[:6]})
        small_q[str(q)] = {
            "source": "stored direct counts in " + fname,
            "k": k,
            "rows_checked": len(reps),
            "point_mismatches": len(point_mism),
            "line_mismatches": len(line_mism),
            "class_mismatches": len(class_mism),
            "all_36_match": ok,
        }

    info["small_q"] = small_q

    # ------------------------------------------------------------------ verdict
    agreement = not failures
    out = {
        "verifier": "verify_f4096_geometry.py",
        "target": "output/f4096_base_change_geometry.json",
        "claim": "F_4096 base change: 4 F4096-Frobenius classes "
                 "(C1:24, C3:6, C11:2, C15:4); #X=16777217+4096*t12; "
                 "4 <= N_F4096 <= 19",
        "verdict": "agreement" if agreement else "discrepancies",
        "agreement": agreement,
        "n_checks": len(checks),
        "n_failed": len(failures),
        "checks": checks,
        "failures": failures,
        "field": {"q": Q, "degree_over_F2": EXP,
                  "q_squared_plus_1": POINT_BASE},
        "group": {
            "order": len(group),
            "class_count": len(labels),
            "class_sizes_match_field_spectrum": ours_sizes == claimed_sizes_ps,
            "unmatched_elements": unmatched,
            "element_class_size_by_label": ours_sizes,
        },
        "frobenius_power": info["frobenius_power"],
        "f4096_partition": info["f4096_partition"],
        "closure": info["closure"],
        "bounds": info["bounds"],
        "subfields": {
            "degrees_dividing_12": dividers,
            "contained": contained,
            "not_contained": not_contained,
            "divisibility_witness_2d_minus_1_divides_2to12_minus_1":
                divisor_criterion,
            "F16_subset_F4096": 12 % 4 == 0,
            "F64_subset_F4096": 12 % 6 == 0,
            "F4_and_F8_subset_F4096": (12 % 2 == 0 and 12 % 3 == 0),
        },
        "small_q": info["small_q"],
        "inputs_sha256": {name: sha256_file(name)
                          for name in sorted(set(INPUT_FILES))},
        "flaws_considered": [
            "The F_4096 values are formula-based (no direct 17M-point "
            "enumeration); the formula #X(F_q)=q^2+1+q*Tr(Frob_q) is checked "
            "directly at q=2 and against stored direct counts at q=4,8,16,32,64.",
            "The lower bound 4 uses that the W(E6) class of Frob_4096=g^12 is "
            "an F4096-isomorphism invariant; the upper bound 19 uses that "
            "isomorphisms over F16 and F64 persist over F4096. Both are "
            "standard and the containment 19 components inside 4 classes is "
            "consistent with them.",
            "F16 and F64 are not nested subfields (gcd(4,6)=2), so the F16 "
            "classes need not be unions of F64 closure components; they are "
            "not, which is expected and harmless. Only their generated "
            "closure (19 components) is used.",
            "The bound 4 <= N_F4096 <= 19 does not assert N_F4096=19; the "
            "closure relations only give an upper bound.",
        ],
    }
    with open(os.path.join(OUT, "verify_f4096_geometry.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")

    print("checks: %d, failed: %d" % (len(checks), len(failures)))
    for f in failures:
        print("FAIL:", f["check"], str(f["detail"])[:400])
    print("F4096 classes:", info["f4096_partition"]["sizes"])
    print("point hist:", info["f4096_partition"]["point_count_histogram"])
    print("line hist:", info["f4096_partition"]["line_count_histogram"])
    print("t12:", info["f4096_partition"]["t12_values"])
    print("closure components:", len(closure), closure_sizes)
    print("bounds: %d <= N <= %d" % (lower, upper))
    print("verdict:", out["verdict"])
    return 0 if agreement else 1


if __name__ == "__main__":
    sys.exit(main())
