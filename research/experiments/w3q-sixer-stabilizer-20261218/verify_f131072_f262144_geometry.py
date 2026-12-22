"""Independent verification of the F131072 and F262144 base-change geometry.

Checks output/f131072_base_change_geometry.json and
output/f262144_base_change_geometry.json (Round 27) without importing
f131072_f262144_census.py.

The verifier:
  1. Enumerates W(E6) from e6.generators()/e6.enumerate_group (51840 elements)
     and labels every element with its (order, 27-line cycle type, trace)
     read off output/field_spectrum.json.
  2. Computes literal powers g^k for every one of the 51840 elements for
     k = 1..9, 16, 17, 18 (with independent addition chains and a naive
     repeated composition for g^17 and g^18).  Verifies on all 25 classes:
     the stored power map 1..6, g^7 ~ g (K2972), the g^8 and g^9 composition
     formulas, the g^17 / g^18 class maps, traces and cycle types.
  3. Rebuilds the 36-row tables for both fields and compares every row, the
     Frobenius partitions, point/line histograms, t-value sets, the 27-line
     lists, summary blocks, bounds and checks blocks.
  4. Recomputes the F8- and F64-isomorphism closure (21 components), checks
     that it equals the stored F64 closure and the claimed F262144 closure,
     that every component lies in one F262144-Frobenius class and every
     F262144-Frobenius class is a union of components; checks F131072's
     partition against F128, and the subfield arithmetic.
  5. Small-q sanity: direct evaluation of the 36 forms at all 15 points of
     PG(3,2), plus the stored geometry rows for q = 4, 8, 16, 32, 64, 128,
     256, 512 checked against literal powers.

Writes only output/verify_f131072_f262144_geometry.json.
Run with:  uv run --locked python verify_f131072_f262144_geometry.py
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

OUT = os.path.join(HERE, "output")
Q17 = 131072          # 2^17
Q18 = 262144          # 2^18
BASE17 = Q17 * Q17 + 1
BASE18 = Q18 * Q18 + 1

INPUT_FILES = [
    "f131072_base_change_geometry.json",
    "f262144_base_change_geometry.json",
    "f2_isomorphism_classes.json",
    "field_spectrum.json",
    "class_power_map.json",
    "f8_isomorphism_classes.json",
    "f64_base_change_geometry.json",
    "f128_base_change_geometry.json",
    "f4_isomorphism_classes.json",
    "f16_isomorphism_classes_final.json",
    "f32_isomorphism_classes.json",
    "f512_base_change_geometry.json",
    "f4_base_change_geometry.json",
    "f8_base_change_geometry.json",
    "f16_base_change_geometry.json",
    "f32_base_change_geometry.json",
    "f64_base_change_geometry.json",
    "f128_base_change_geometry.json",
    "f256_base_change_geometry.json",
    "f512_base_change_geometry.json",
]

# Constants quoted in the Round-27 claim (hard-coded so a changed JSON cannot
# move the goalposts).
EXPECTED_SIZES_17 = {
    "C6": 1, "C7": 3, "C8": 2, "C11": 1, "C12": 1, "C13": 4,
    "C14": 2, "C15": 2, "C16": 1, "C17": 1, "C18": 2, "C19": 1,
    "C20": 6, "C21": 1, "C22": 2, "C23": 2, "C24": 2, "C25": 2,
}
EXPECTED_POINT_HIST_17 = {
    17179607041: 1, 17179738113: 3, 17179869185: 8,
    17180000257: 11, 17180131329: 9, 17180262401: 2,
    17180393473: 1, 17180524545: 1,
}
EXPECTED_LINE_HIST_17 = {0: 14, 1: 11, 2: 2, 3: 5, 5: 2, 9: 1, 15: 1}
EXPECTED_T17 = [-2, -1, 0, 1, 2, 3, 4, 5]

EXPECTED_SIZES_18 = {"C1": 17, "C2": 5, "C3": 4, "C4": 6, "C15": 4}
EXPECTED_POINT_HIST_18 = {
    68719214593: 4, 68720001025: 4, 68720263169: 11, 68721311745: 17,
}
EXPECTED_LINE_HIST_18 = {2: 4, 3: 10, 7: 5, 27: 17}
EXPECTED_T18 = [-1, 2, 3, 7]
EXPECTED_ORBITS_27_18 = [
    66880, 66881, 66912, 66913, 66920, 66921, 67144, 67145,
    67194, 67195, 68121, 68125, 68169, 68173, 69968, 70193, 72226,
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


def check(checks, failures, name, ok, detail=None):
    checks[name] = bool(ok)
    if not ok:
        failures.append({"check": name, "detail": detail})


def cycle_type(perm):
    n = len(perm)
    seen = bytearray(n)
    lengths = []
    for i in range(n):
        if seen[i]:
            continue
        j = i
        ln = 0
        while not seen[j]:
            seen[j] = 1
            j = perm[j]
            ln += 1
        lengths.append(ln)
    lengths.sort(reverse=True)
    return tuple(lengths)


def perm_order(ct):
    o = 1
    for x in ct:
        o = o * x // gcd(o, x)
    return o


def fixed_lines(ct, k):
    """Fixed points of g^k on the 27 lines, from the cycle type of g."""
    return sum(d for d in ct if k % d == 0)


def partition_of(mapping, reps):
    by = defaultdict(list)
    for r in reps:
        by[mapping[r]].append(r)
    return {c: sorted(v) for c, v in by.items()}


def normalize_components(groups):
    return sorted((sorted(int(x) for x in g) for g in groups),
                  key=lambda v: (-len(v), v))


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
        members = sorted(int(x) for x in grp)
        for x in members[1:]:
            union(idx[members[0]], idx[x])
    byroot = defaultdict(list)
    for r in reps:
        byroot[find(idx[r])].append(r)
    return normalize_components(byroot.values())


def groups_partition(groups, reps):
    flat = [x for grp in groups for x in grp]
    return (len(groups) > 0 and all(groups)
            and len(flat) == len(reps) and len(set(flat)) == len(flat)
            and sorted(flat) == sorted(reps))


def is_union_of(group, groups):
    s = sorted(group)
    parts = [g for g in groups if set(g) & set(s)]
    return sorted(x for g in parts for x in g) == s


def contained_in_one(groups, components):
    return all(any(set(g) <= set(c) for c in components) for g in groups)


def main():
    checks = {}
    failures = []
    info = {}
    inputs = {}
    for name in dict.fromkeys(INPUT_FILES):
        inputs[name] = load_json(name)

    geo17 = inputs["f131072_base_change_geometry.json"]
    geo18 = inputs["f262144_base_change_geometry.json"]
    f2 = inputs["f2_isomorphism_classes.json"]
    fs = inputs["field_spectrum.json"]
    cpm = inputs["class_power_map.json"]
    f8 = inputs["f8_isomorphism_classes.json"]
    f64 = inputs["f64_base_change_geometry.json"]
    f128 = inputs["f128_base_change_geometry.json"]
    f4 = inputs["f4_isomorphism_classes.json"]
    f16 = inputs["f16_isomorphism_classes_final.json"]
    f32 = inputs["f32_isomorphism_classes.json"]
    f512 = inputs["f512_base_change_geometry.json"]

    info["input_sha256"] = {
        name: sha256_file(name) for name in dict.fromkeys(INPUT_FILES)
    }

    # ------------------------------------------------------ class dictionary
    pc = {r["short_label"]: r for r in fs["per_class"]}
    labels = sorted(pc, key=lambda s: int(s[1:]))
    check(checks, failures, "field_spectrum_labels_C1_to_C25",
          labels == ["C%d" % i for i in range(1, 26)], labels)
    key_to_label = {}
    duplicate_keys = []
    bad_ct = []
    for c in labels:
        r = pc[c]
        ct = tuple(sorted(r["cycle_type_27"], reverse=True))
        key = (r["order"], ct, r["trace"])
        if key in key_to_label:
            duplicate_keys.append(c)
        key_to_label[key] = c
        if sum(ct) != 27 or perm_order(ct) != r["order"]:
            bad_ct.append(c)
    check(checks, failures, "field_spectrum_25_distinct_class_keys",
          len(key_to_label) == 25 and not duplicate_keys, duplicate_keys)
    check(checks, failures,
          "field_spectrum_cycle_type_sums_27_and_order_matches_all25",
          not bad_ct, bad_ct)
    check(checks, failures, "field_spectrum_class_sizes_sum_51840",
          sum(pc[c]["size"] for c in labels) == 51840,
          sum(pc[c]["size"] for c in labels))
    orders = sorted(set(pc[c]["order"] for c in labels))
    cycle_lengths = sorted(set(d for c in labels
                               for d in pc[c]["cycle_type_27"]))
    check(checks, failures, "class_orders_are_1_2_3_4_5_6_8_9_10_12",
          orders == [1, 2, 3, 4, 5, 6, 8, 9, 10, 12], orders)
    check(checks, failures, "cycle_lengths_are_1_2_3_4_5_6_8_9_10_12",
          cycle_lengths == [1, 2, 3, 4, 5, 6, 8, 9, 10, 12], cycle_lengths)
    check(checks, failures,
          "no_17_or_18_cycle_in_any_class_and_17_not_dividing_group_order",
          17 not in cycle_lengths and 18 not in cycle_lengths
          and all(o % 17 != 0 for o in orders)
          and all(o % 18 != 0 for o in orders)
          and 51840 % 17 != 0 and 51840 % 18 == 0,
          {"orders": orders, "cycle_lengths": cycle_lengths})

    # --------------------------------------------- independent W(E6) group
    group = list(e6.enumerate_group(e6.generators()))
    oracle = e6.TraceOracle()
    ident = e6.identity(27)
    check(checks, failures, "group_order_51840_distinct",
          len(group) == 51840 and len(set(group)) == 51840, len(group))
    check(checks, failures, "all_elements_are_permutations_of_27_lines",
          all(len(p) == 27 and sorted(p) == list(range(27)) for p in group))
    check(checks, failures, "identity_trace_7", oracle.trace(ident) == 7,
          oracle.trace(ident))

    elem_label = {}
    group_by_label = defaultdict(list)
    unmatched = 0
    for p in group:
        ct = cycle_type(p)
        lab = key_to_label.get((perm_order(ct), ct, oracle.trace(p)))
        if lab is None:
            unmatched += 1
        else:
            elem_label[p] = lab
            group_by_label[lab].append(p)
    check(checks, failures, "every_group_element_identified_with_a_class",
          unmatched == 0, unmatched)
    ours_sizes = {c: len(group_by_label[c]) for c in labels}
    claimed_sizes = {c: pc[c]["size"] for c in labels}
    check(checks, failures, "class_sizes_equal_field_spectrum",
          ours_sizes == claimed_sizes,
          {c: [ours_sizes[c], claimed_sizes[c]] for c in labels
           if ours_sizes[c] != claimed_sizes[c]})

    # ------------------------ literal g^k for ALL 51840 elements
    POWERS = [1, 2, 3, 4, 5, 6, 7, 8, 9, 16, 17, 18]
    pow_cls = {k: defaultdict(set) for k in POWERS}
    pow_tr = {k: defaultdict(set) for k in POWERS}
    pow_ct = {k: defaultdict(set) for k in POWERS}
    literal_cycle_lengths = {17: set(), 18: set()}
    alt_bad = Counter()
    unmatched_powers = 0

    for p in group:
        p2 = e6.compose(p, p)
        p3 = e6.compose(p2, p)
        p4 = e6.compose(p2, p2)
        p5 = e6.compose(p4, p)
        p6 = e6.compose(p3, p3)
        p7 = e6.compose(p6, p)
        p8 = e6.compose(p4, p4)
        p9 = e6.compose(p8, p)
        p16 = e6.compose(p8, p8)
        p17 = e6.compose(p16, p)
        p18 = e6.compose(p9, p9)
        # independent addition chains
        if e6.compose(p9, p8) != p17:
            alt_bad["g17_as_g9_g8"] += 1
        if e6.compose(p16, p2) != p18:
            alt_bad["g18_as_g16_g2"] += 1
        if e6.compose(p17, p) != p18:
            alt_bad["g18_as_g17_g"] += 1
        naive = p
        for _ in range(16):
            naive = e6.compose(naive, p)          # naive repeated composition
        if naive != p17:
            alt_bad["g17_naive_repeated"] += 1
        if e6.compose(naive, p) != p18:
            alt_bad["g18_naive_repeated"] += 1

        hs = {1: p, 2: p2, 3: p3, 4: p4, 5: p5, 6: p6, 7: p7, 8: p8,
              9: p9, 16: p16, 17: p17, 18: p18}
        lab = elem_label[p]
        for k, h in hs.items():
            ct = cycle_type(h)
            tr = oracle.trace(h)
            if k in literal_cycle_lengths:
                literal_cycle_lengths[k].update(ct)
            labk = key_to_label.get((perm_order(ct), ct, tr))
            if labk is None:
                unmatched_powers += 1
            else:
                pow_cls[k][lab].add(labk)
            pow_tr[k][lab].add(tr)
            pow_ct[k][lab].add(ct)

    check(checks, failures,
          "g17_computed_three_ways_agree_all_51840 "
          "(g16*g, g9*g8, naive g^17)",
          alt_bad["g17_as_g9_g8"] == 0 and alt_bad["g17_naive_repeated"] == 0,
          dict(alt_bad))
    check(checks, failures,
          "g18_computed_four_ways_agree_all_51840 "
          "(g9^2, g16*g2, g17*g, naive g^18)",
          alt_bad["g18_as_g16_g2"] == 0 and alt_bad["g18_as_g17_g"] == 0
          and alt_bad["g18_naive_repeated"] == 0,
          dict(alt_bad))
    check(checks, failures, "all_power_classes_identified",
          unmatched_powers == 0, unmatched_powers)
    check(checks, failures,
          "no_17_cycle_in_literal_g17_and_no_18_cycle_in_literal_g18 "
          "across_all_51840",
          17 not in literal_cycle_lengths[17]
          and 18 not in literal_cycle_lengths[18],
          {str(k): sorted(v) for k, v in literal_cycle_lengths.items()})

    constant_ok = all(
        len(pow_cls[k][c]) == 1 and len(pow_tr[k][c]) == 1
        and len(pow_ct[k][c]) == 1
        for k in POWERS for c in labels)
    check(checks, failures,
          "each_power_class_trace_cycle_type_constant_on_class_all_51840",
          constant_ok,
          {str(k): {c: [len(pow_cls[k][c]), len(pow_tr[k][c]),
                        len(pow_ct[k][c])] for c in labels
                    if len(pow_cls[k][c]) != 1 or len(pow_tr[k][c]) != 1
                    or len(pow_ct[k][c]) != 1}
           for k in POWERS
           if any(len(pow_cls[k][c]) != 1 or len(pow_tr[k][c]) != 1
                  or len(pow_ct[k][c]) != 1 for c in labels)})

    direct = {k: {c: next(iter(pow_cls[k][c])) for c in labels}
              for k in POWERS}
    trace_k = {k: {c: next(iter(pow_tr[k][c])) for c in labels}
               for k in POWERS}
    ctype_k = {k: {c: next(iter(pow_ct[k][c])) for c in labels}
               for k in POWERS}

    power = cpm["power"]
    check(checks, failures,
          "stored_class_power_map_1_to_6_equals_literal_group_powers",
          all(power[str(k)][c] == direct[k][c]
              for k in range(1, 7) for c in labels))
    check(checks, failures, "g7_belongs_to_same_class_all_25_identity_map",
          all(direct[7][c] == c for c in labels),
          {c: [c, direct[7][c]] for c in labels if direct[7][c] != c})
    check(checks, failures, "g1_class_identity_map_all_25",
          all(direct[1][c] == c for c in labels))

    g8_formula = {c: power["2"][power["4"][c]] for c in labels}
    g9_formula = {c: power["3"][power["3"][c]] for c in labels}
    check(checks, failures,
          "literal_g8_class_equals_power2_after_power4_all_25",
          all(direct[8][c] == g8_formula[c] for c in labels),
          {c: [direct[8][c], g8_formula[c]] for c in labels
           if direct[8][c] != g8_formula[c]})
    check(checks, failures,
          "literal_g9_class_equals_power3_after_power3_all_25",
          all(direct[9][c] == g9_formula[c] for c in labels),
          {c: [direct[9][c], g9_formula[c]] for c in labels
           if direct[9][c] != g9_formula[c]})

    # ------------------------- class maps from the claimed formulas
    rem17 = {c: 17 % pc[c]["order"] for c in labels}
    rem17_values = sorted(set(rem17.values()))
    k7_classes = [c for c in labels if rem17[c] == 7]
    k8_classes = [c for c in labels if rem17[c] == 8]
    check(checks, failures, "17_mod_order_in_0_1_2_5_7_8_for_all_25",
          rem17_values == [0, 1, 2, 5, 7, 8], rem17_values)
    check(checks, failures,
          "remainder_7_occurs_only_for_order_10_classes",
          all(pc[c]["order"] == 10 for c in k7_classes)
          and sorted(k7_classes) == sorted(
              c for c in labels if pc[c]["order"] == 10),
          {"k7": k7_classes,
           "orders": {c: pc[c]["order"] for c in k7_classes}})
    check(checks, failures,
          "remainder_8_occurs_only_for_order_9_classes",
          all(pc[c]["order"] == 9 for c in k8_classes)
          and sorted(k8_classes) == sorted(
              c for c in labels if pc[c]["order"] == 9),
          {"k8": k8_classes,
           "orders": {c: pc[c]["order"] for c in k8_classes}})

    cls17_formula = {}
    for c in labels:
        k = rem17[c]
        if k == 0:
            cls17_formula[c] = "C1"
        elif k == 7:
            cls17_formula[c] = c
        elif k == 8:
            cls17_formula[c] = g8_formula[c]
        else:
            cls17_formula[c] = power[str(k)][c]
    check(checks, failures,
          "literal_g17_class_equals_order_power_map_formula_all_25",
          all(direct[17][c] == cls17_formula[c] for c in labels),
          {c: [direct[17][c], cls17_formula[c]] for c in labels
           if direct[17][c] != cls17_formula[c]})
    check(checks, failures,
          "literal_g17_class_equals_original_class_all_25_identity_map",
          all(direct[17][c] == c for c in labels),
          {c: [c, direct[17][c]] for c in labels if direct[17][c] != c})
    check(checks, failures,
          "trace_g17_equals_field_spectrum_trace_of_cls17_all_25",
          all(trace_k[17][c] == pc[cls17_formula[c]]["trace"]
              for c in labels),
          {c: [trace_k[17][c], pc[cls17_formula[c]]["trace"]]
           for c in labels
           if trace_k[17][c] != pc[cls17_formula[c]]["trace"]})
    check(checks, failures,
          "cycle_type_g17_equals_field_spectrum_cycle_type_of_cls17_all_25",
          all(ctype_k[17][c] == tuple(sorted(
              pc[cls17_formula[c]]["cycle_type_27"], reverse=True))
              for c in labels))

    cls18_formula = {c: power["2"][g9_formula[c]] for c in labels}
    check(checks, failures,
          "literal_g18_class_equals_power2_after_g9_chain_all_25",
          all(direct[18][c] == cls18_formula[c] for c in labels),
          {c: [direct[18][c], cls18_formula[c]] for c in labels
           if direct[18][c] != cls18_formula[c]})
    rem18 = {c: 18 % pc[c]["order"] for c in labels}
    rem18_values = sorted(set(rem18.values()))
    cls18_rem = {}
    for c in labels:
        k = rem18[c]
        if k == 0:
            cls18_rem[c] = "C1"
        elif k == 8:
            cls18_rem[c] = g8_formula[c]
        else:
            cls18_rem[c] = power[str(k)][c]
    check(checks, failures,
          "18_mod_order_in_0_2_3_6_8_and_remainder_formula_equals_literal_all_25",
          rem18_values == [0, 2, 3, 6, 8]
          and all(direct[18][c] == cls18_rem[c] for c in labels),
          {"rem_values": rem18_values,
           "diff": {c: [direct[18][c], cls18_rem[c]] for c in labels
                    if direct[18][c] != cls18_rem[c]}})
    check(checks, failures,
          "trace_g18_equals_field_spectrum_trace_of_cls18_all_25",
          all(trace_k[18][c] == pc[cls18_formula[c]]["trace"]
              for c in labels),
          {c: [trace_k[18][c], pc[cls18_formula[c]]["trace"]]
           for c in labels
           if trace_k[18][c] != pc[cls18_formula[c]]["trace"]})
    check(checks, failures,
          "cycle_type_g18_equals_field_spectrum_cycle_type_of_cls18_all_25",
          all(ctype_k[18][c] == tuple(sorted(
              pc[cls18_formula[c]]["cycle_type_27"], reverse=True))
              for c in labels))

    info["frobenius"] = {
        "exponents": [17, 18],
        "class_orders": {c: pc[c]["order"] for c in labels},
        "remainder_17_mod_order": rem17,
        "remainder_17_values": rem17_values,
        "classes_with_remainder_7": k7_classes,
        "classes_with_remainder_8": k8_classes,
        "remainder_18_mod_order": rem18,
        "remainder_18_values": rem18_values,
        "g7_class_identity_map_all25": all(direct[7][c] == c for c in labels),
        "g8_formula_equals_literal": all(
            direct[8][c] == g8_formula[c] for c in labels),
        "g9_formula_equals_literal": all(
            direct[9][c] == g9_formula[c] for c in labels),
        "cls17_formula_equals_literal_all25": all(
            direct[17][c] == cls17_formula[c] for c in labels),
        "g17_class_identity_map_all25": all(
            direct[17][c] == c for c in labels),
        "cls18_formula_equals_literal_all25": all(
            direct[18][c] == cls18_formula[c] for c in labels),
        "cls17_class_map": cls17_formula,
        "cls18_class_map": cls18_formula,
        "trace_g17_by_class": trace_k[17],
        "trace_g18_by_class": trace_k[18],
        "cycle_type_g17_by_class": {
            c: list(ctype_k[17][c]) for c in labels},
        "cycle_type_g18_by_class": {
            c: list(ctype_k[18][c]) for c in labels},
        "literal_power_agreement": dict(alt_bad),
        "literal_power_agreement_explicit": {
            "g17_as_g9_g8_bad": alt_bad.get("g17_as_g9_g8", 0),
            "g17_naive_repeated_bad": alt_bad.get("g17_naive_repeated", 0),
            "g18_as_g16_g2_bad": alt_bad.get("g18_as_g16_g2", 0),
            "g18_as_g17_g_bad": alt_bad.get("g18_as_g17_g", 0),
            "g18_naive_repeated_bad": alt_bad.get(
                "g18_naive_repeated", 0),
        },
        "literal_g17_class_map": direct[17],
        "literal_g18_class_map": direct[18],
    }

    # ------------------------------------------------------------- F2 orbits
    orbits = f2["orbits"]
    reps = sorted(int(o["rep"]) for o in orbits)
    cls_f2 = {int(o["rep"]): o["class"] for o in orbits}
    coeffs = {int(o["rep"]): o["rep_coefficients"] for o in orbits}
    check(checks, failures, "36_f2_orbits_distinct_with_valid_classes",
          len(reps) == 36 and len(set(reps)) == 36
          and all(cls_f2[r] in pc for r in reps)
          and len(set(cls_f2.values())) == 18,
          {"n_reps": len(reps), "n_classes": len(set(cls_f2.values()))})
    check(checks, failures, "f2_rep_coefficients_20_bits_present_all36",
          all(len(coeffs[r]) == 20 for r in reps))
    check(checks, failures,
          "f2_reps_occupy_18_classes_and_none_is_C1",
          "C1" not in set(cls_f2.values()),
          sorted(set(cls_f2.values())))

    # ========================================================== F131072
    pred17 = {}
    bad_line17 = []
    for rep in reps:
        cl = cls_f2[rep]
        c17 = direct[17][cl]
        t17 = trace_k[17][cl]
        ct_g = tuple(sorted(pc[cl]["cycle_type_27"], reverse=True))
        cc = Counter(ct_g)
        nl17 = cc.get(1, 0) + 17 * cc.get(17, 0)   # c1 + 17*c17
        lit17 = ctype_k[17][cl].count(1)
        cls_c1 = pc[c17]["cycle_type_27"].count(1)
        if not (nl17 == lit17 == cls_c1):
            bad_line17.append({"rep": rep, "formula": nl17,
                               "literal_fixed": lit17,
                               "class_c1": cls_c1})
        pred17[rep] = {
            "rep": rep, "class_f2": cl, "class_f131072": c17,
            "t17": t17, "n_points_f131072": BASE17 + Q17 * t17,
            "n_lines_f131072": nl17,
        }
    check(checks, failures,
          "f131072_line_formula_c1_equals_literal_fixed_points_and_C1_all36",
          not bad_line17, bad_line17[:10])

    by_rep17 = defaultdict(list)
    for row in geo17["rows"]:
        by_rep17[row.get("rep")].append(row)
    check(checks, failures, "f131072_rows_36_unique_reps_equal_f2_reps",
          len(geo17["rows"]) == 36 and len(by_rep17) == 36
          and sorted(by_rep17) == reps)
    mism17 = [
        {"rep": rep, "claimed": by_rep17.get(rep), "ours": pred17[rep]}
        for rep in reps
        if len(by_rep17.get(rep, [])) != 1
        or by_rep17[rep][0] != pred17[rep]
    ]
    check(checks, failures,
          "f131072_all_36_rows_exactly_match_recomputed_fields",
          not mism17, mism17[:8])

    part17 = partition_of(
        {r: pred17[r]["class_f131072"] for r in reps}, reps)
    sizes17 = {c: len(v) for c, v in part17.items()}
    claimed17 = geo17["f131072_frobenius_classes"]
    claimed_part17 = {c: sorted(int(x) for x in v)
                      for c, v in claimed17["class_to_reps"].items()}
    check(checks, failures, "f131072_frobenius_partition_matches_claim",
          part17 == claimed_part17
          and sizes17 == {k: int(v) for k, v in claimed17["sizes"].items()}
          and claimed17["n"] == len(part17),
          {"ours_sizes": sizes17, "claimed_sizes": claimed17["sizes"]})
    check(checks, failures,
          "f131072_eighteen_frobenius_classes_with_claim_sizes",
          len(part17) == 18 and sizes17 == EXPECTED_SIZES_17, sizes17)

    point_hist17 = dict(Counter(pred17[r]["n_points_f131072"] for r in reps))
    line_hist17 = dict(Counter(pred17[r]["n_lines_f131072"] for r in reps))
    claimed_ph17 = {int(k): int(v)
                    for k, v in geo17["point_count_histogram"].items()}
    claimed_lh17 = {int(k): int(v)
                    for k, v in geo17["line_count_histogram"].items()}
    check(checks, failures,
          "f131072_point_histogram_matches_claim_and_expected",
          point_hist17 == claimed_ph17 == EXPECTED_POINT_HIST_17,
          {"ours": point_hist17})
    check(checks, failures,
          "f131072_line_histogram_matches_claim_and_expected",
          line_hist17 == claimed_lh17 == EXPECTED_LINE_HIST_17,
          {"ours": line_hist17})
    t17_values = sorted(set(pred17[r]["t17"] for r in reps))
    orbits27_17 = sorted(r for r in reps
                         if pred17[r]["n_lines_f131072"] == 27)
    check(checks, failures, "f131072_t17_values_expected",
          t17_values == EXPECTED_T17, t17_values)
    check(checks, failures,
          "f131072_no_rep_with_27_lines_and_none_in_class_C1",
          orbits27_17 == []
          and all(pred17[r]["class_f131072"] != "C1" for r in reps),
          orbits27_17)

    # partition equals F128 (as a set partition), and stronger per-rep facts
    f128_claimed = f128["f128_frobenius_classes"]
    f128_part = {c: sorted(int(x) for x in v)
                 for c, v in f128_claimed["class_to_reps"].items()}
    f128_rows = {int(r["rep"]): r for r in f128["rows"]}
    f128_map = {r: f128_rows[r]["class_f128"] for r in reps}
    check(checks, failures,
          "f131072_partition_equals_stored_f128_partition",
          part17 == f128_part and f128_claimed["n"] == len(part17)
          and geo17["partition_equals_f128"] is True
          and geo17["checks"]["partition_equals_f128"] is True,
          {"equal": part17 == f128_part,
           "f128_n": f128_claimed["n"]})
    check(checks, failures,
          "f131072_per_rep_class_map_and_t17_equal_f128_class_map_and_t7_all36",
          all(pred17[r]["class_f131072"] == f128_map[r]
              and pred17[r]["t17"] == f128_rows[r]["t7"] for r in reps),
          {"class_differences": [
              r for r in reps if pred17[r]["class_f131072"] != f128_map[r]],
           "t_differences": [
              r for r in reps if pred17[r]["t17"] != f128_rows[r]["t7"]]})

    expected_summary17 = {
        "t17_values": t17_values,
        "min_points": min(pred17[r]["n_points_f131072"] for r in reps),
        "max_points": max(pred17[r]["n_points_f131072"] for r in reps),
        "n_orbits_with_27_f131072_lines": len(orbits27_17),
        "orbits_with_27_f131072_lines": orbits27_17,
        "lower_bound_f131072_classes": len(part17),
        "upper_bound_f131072_classes": 36,
    }
    check(checks, failures,
          "f131072_summary_block_exactly_equals_recomputation",
          geo17["summary"] == expected_summary17,
          {"claimed": geo17["summary"], "ours": expected_summary17})

    b17 = geo17["bounds_f131072_classes"]
    stmt17 = ("18 <= N_F131072 <= 36 (F131072-Frobenius classes; trivial "
              "upper bound \u2014 F131072 has only F2 as subfield of our fields)")
    check(checks, failures,
          "f131072_bounds_18_le_N_le_36_match_recomputed_lower_upper",
          b17 == {"lower": len(part17), "upper": 36, "statement": stmt17}
          and b17["lower"] == 18 and b17["upper"] == 36
          and b17["lower"] <= b17["upper"] <= len(reps)
          and geo17["summary"]["lower_bound_f131072_classes"] == b17["lower"]
          and geo17["summary"]["upper_bound_f131072_classes"] == b17["upper"],
          {"lower": len(part17), "claimed": b17})
    check(checks, failures, "f131072_claim_checks_block_all_true",
          geo17["checks"] == {
              "all_36_rows": True,
              "eighteen_f131072_frobenius_classes": True,
              "partition_equals_f128": True}
          and geo17["q_from"] == 2 and geo17["q_to"] == Q17
          and geo17["n_f2_orbits"] == 36,
          geo17["checks"])

    info["f131072"] = {
        "q": Q17, "degree_over_F2": 17, "q_squared_plus_1": BASE17,
        "n_classes": len(part17), "sizes": sizes17, "partition": part17,
        "point_histogram": {str(k): v for k, v in sorted(point_hist17.items())},
        "line_histogram": {str(k): v for k, v in sorted(line_hist17.items())},
        "t17_values": t17_values,
        "orbits_with_27_lines": orbits27_17,
        "rows_checked": len(pred17),
        "all_rows_match_claim": not mism17,
        "partition_equals_f128": part17 == f128_part,
        "class_map_equals_f128": all(
            pred17[r]["class_f131072"] == f128_map[r] for r in reps),
        "t17_equals_f128_t7": all(
            pred17[r]["t17"] == f128_rows[r]["t7"] for r in reps),
        "recomputed_rows": [pred17[r] for r in reps],
        "bounds": {"lower": len(part17), "upper": 36, "claimed": b17},
    }

    # ========================================================== F262144
    pred18 = {}
    bad_line18 = []
    for rep in reps:
        cl = cls_f2[rep]
        c18 = direct[18][cl]
        t18 = trace_k[18][cl]
        ct_g = tuple(sorted(pc[cl]["cycle_type_27"], reverse=True))
        cc = Counter(ct_g)
        nl18 = sum(d * cc.get(d, 0) for d in (1, 2, 3, 6, 9, 18))
        lit18 = ctype_k[18][cl].count(1)
        cls_c1 = pc[c18]["cycle_type_27"].count(1)
        if not (nl18 == lit18 == cls_c1):
            bad_line18.append({"rep": rep, "formula": nl18,
                               "literal_fixed": lit18,
                               "class_c1": cls_c1})
        pred18[rep] = {
            "rep": rep, "class_f2": cl, "class_f262144": c18,
            "t18": t18, "n_points_f262144": BASE18 + Q18 * t18,
            "n_lines_f262144": nl18,
        }
    check(checks, failures,
          "f262144_line_formula_c1_2c2_3c3_6c6_9c9_18c18_equals_literal_all36",
          not bad_line18, bad_line18[:10])

    by_rep18 = defaultdict(list)
    for row in geo18["rows"]:
        by_rep18[row.get("rep")].append(row)
    check(checks, failures, "f262144_rows_36_unique_reps_equal_f2_reps",
          len(geo18["rows"]) == 36 and len(by_rep18) == 36
          and sorted(by_rep18) == reps)
    mism18 = [
        {"rep": rep, "claimed": by_rep18.get(rep), "ours": pred18[rep]}
        for rep in reps
        if len(by_rep18.get(rep, [])) != 1
        or by_rep18[rep][0] != pred18[rep]
    ]
    check(checks, failures,
          "f262144_all_36_rows_exactly_match_recomputed_fields",
          not mism18, mism18[:8])

    part18 = partition_of(
        {r: pred18[r]["class_f262144"] for r in reps}, reps)
    sizes18 = {c: len(v) for c, v in part18.items()}
    claimed18 = geo18["f262144_frobenius_classes"]
    claimed_part18 = {c: sorted(int(x) for x in v)
                      for c, v in claimed18["class_to_reps"].items()}
    check(checks, failures, "f262144_frobenius_partition_matches_claim",
          part18 == claimed_part18
          and sizes18 == {k: int(v) for k, v in claimed18["sizes"].items()}
          and claimed18["n"] == len(part18),
          {"ours_sizes": sizes18, "claimed_sizes": claimed18["sizes"]})
    check(checks, failures,
          "f262144_five_frobenius_classes_with_claim_sizes",
          len(part18) == 5 and sizes18 == EXPECTED_SIZES_18, sizes18)

    point_hist18 = dict(Counter(pred18[r]["n_points_f262144"] for r in reps))
    line_hist18 = dict(Counter(pred18[r]["n_lines_f262144"] for r in reps))
    claimed_ph18 = {int(k): int(v)
                    for k, v in geo18["point_count_histogram"].items()}
    claimed_lh18 = {int(k): int(v)
                    for k, v in geo18["line_count_histogram"].items()}
    check(checks, failures,
          "f262144_point_histogram_matches_claim_and_expected",
          point_hist18 == claimed_ph18 == EXPECTED_POINT_HIST_18,
          {"ours": point_hist18})
    check(checks, failures,
          "f262144_line_histogram_matches_claim_and_expected",
          line_hist18 == claimed_lh18 == EXPECTED_LINE_HIST_18,
          {"ours": line_hist18})
    t18_values = sorted(set(pred18[r]["t18"] for r in reps))
    orbits27_18 = sorted(r for r in reps
                         if pred18[r]["n_lines_f262144"] == 27)
    check(checks, failures, "f262144_t18_values_expected",
          t18_values == EXPECTED_T18, t18_values)
    check(checks, failures,
          "f262144_27_line_orbit_list_matches_claim_and_equals_class_C1_reps",
          orbits27_18 == EXPECTED_ORBITS_27_18
          == [int(x) for x in geo18["summary"]
              ["orbits_with_27_f262144_lines"]]
          == sorted(r for r in reps
                    if pred18[r]["class_f262144"] == "C1"),
          orbits27_18)

    # ---------------- F8 / F64 / F4 closure for F262144
    f8_groups = [sorted(int(x) for x in c["members"])
                 for c in f8["f8_isomorphism_classes"]]
    f64_groups = [sorted(int(x) for x in g)
                  for g in f64["isomorphism_closure"]["components"]]
    f4_groups = [sorted(int(x) for x in c["members"])
                 for c in f4["f4_isomorphism_classes"]]
    check(checks, failures,
          "f8_isomorphism_30_classes_partition_36_reps",
          len(f8_groups) == 30
          and f8["n_f8_isomorphism_classes"] == 30
          and f8["n_f2_orbits"] == 36
          and groups_partition(f8_groups, reps),
          {"n_groups": len(f8_groups)})
    check(checks, failures,
          "f64_closure_21_components_partition_36_reps",
          len(f64_groups) == 21
          and f64["isomorphism_closure"]["n_components"] == 21
          and groups_partition(f64_groups, reps),
          {"n_groups": len(f64_groups)})
    check(checks, failures,
          "f4_isomorphism_25_classes_partition_36_reps",
          len(f4_groups) == 25
          and f4["n_f4_isomorphism_classes"] == 25
          and groups_partition(f4_groups, reps),
          {"n_groups": len(f4_groups)})

    closure_f8 = union_closure(f8_groups, reps)
    closure_f4_f8 = union_closure(f4_groups + f8_groups, reps)
    closure_f8_f64 = union_closure(f8_groups + f64_groups, reps)
    closure_all = union_closure(f4_groups + f8_groups + f64_groups, reps)
    claimed_closure = geo18["isomorphism_closure"]
    claimed_components = normalize_components(claimed_closure["components"])
    check(checks, failures,
          "closure_of_f8_groups_alone_is_30_f8_classes",
          len(closure_f8) == 30 and closure_f8 == normalize_components(f8_groups),
          {"n": len(closure_f8)})
    check(checks, failures,
          "closure_f4_f8_recomputed_equals_stored_f64_closure_21",
          len(closure_f4_f8) == 21
          and closure_f4_f8 == normalize_components(f64_groups),
          {"n": len(closure_f4_f8),
           "equal": closure_f4_f8 == normalize_components(f64_groups)})
    check(checks, failures,
          "f8_f64_closure_21_equals_claimed_components_and_n",
          len(closure_f8_f64) == 21
          and closure_f8_f64 == claimed_components
          and claimed_closure["n_components"] == 21
          and closure_all == closure_f8_f64,
          {"ours_n": len(closure_f8_f64),
           "claimed_n": claimed_closure["n_components"],
           "exact_list_equal": closure_f8_f64 == claimed_components})
    check(checks, failures,
          "each_f8_group_and_each_f4_group_is_subset_of_one_f64_component",
          contained_in_one(f8_groups, f64_groups)
          and contained_in_one(f4_groups, f64_groups))
    check(checks, failures,
          "each_f64_component_is_union_of_f8_groups_and_of_f4_groups",
          all(is_union_of(comp, f8_groups)
              and is_union_of(comp, f4_groups) for comp in closure_f8_f64))
    check(checks, failures,
          "closure_components_form_partition_of_36_reps",
          groups_partition(closure_f8_f64, reps))

    inside18 = [list(grp) for grp in closure_f8_f64
                if len({pred18[r]["class_f262144"] for r in grp}) != 1]
    check(checks, failures,
          "every_closure_component_inside_one_f262144_frob_class",
          not inside18
          and claimed_closure[
              "each_component_inside_one_f262144_frobenius_class"] is True,
          inside18[:5])
    comps_by_class18 = defaultdict(list)
    for grp in closure_f8_f64:
        comps_by_class18[pred18[grp[0]]["class_f262144"]].append(grp)
    union_ok18 = (set(comps_by_class18) == set(part18)
                  and all(sorted(x for grp in comps_by_class18[c]
                                 for x in grp) == part18[c]
                          for c in part18))
    check(checks, failures,
          "each_f262144_frob_class_is_union_of_closure_components",
          union_ok18)
    check(checks, failures,
          "closure_21_refines_frob_partition_5_and_every_frob_class_has_a_component",
          len(closure_f8_f64) == 21 and len(part18) == 5
          and all(comps_by_class18.get(c) for c in part18),
          {c: len(v) for c, v in comps_by_class18.items()})
    ncomp18 = {c: len(v) for c, v in sorted(
        comps_by_class18.items(), key=lambda kv: int(kv[0][1:]))}

    # F8 / F512 consistency: F8 subset F512, so F8-isomorphic forms must lie in
    # one F512-Frobenius class (g^9), and the stored F512 rows must equal g^9.
    f512_rows = {int(r["rep"]): r for r in f512["rows"]}
    f512_map = {r: f512_rows[r]["class_f512"] for r in reps}
    g9_map = {r: direct[9][cls_f2[r]] for r in reps}
    f512_claimed = f512["f512_frobenius_classes"]
    f512_part = {c: sorted(int(x) for x in v)
                 for c, v in f512_claimed["class_to_reps"].items()}
    g9_part = partition_of(g9_map, reps)
    check(checks, failures,
          "f512_rows_class_map_equal_literal_g9_and_partition_11_classes",
          all(f512_map[r] == g9_map[r] for r in reps)
          and g9_part == f512_part and len(g9_part) == 11,
          {"n_classes": len(g9_part),
           "diff": [r for r in reps if f512_map[r] != g9_map[r]]})
    f8_inside_g9 = [grp for grp in f8_groups
                    if len({g9_map[r] for r in grp}) != 1]
    check(checks, failures,
          "each_f8_group_inside_one_f512_frob_class_literal_g9",
          not f8_inside_g9, f8_inside_g9[:5])

    # F64 closure / F8 partition refine the F262144 Frobenius partition.
    check(checks, failures,
          "f64_components_each_inside_one_f262144_frob_class_checked_again",
          contained_in_one(f64_groups, list(part18.values())))

    expected_summary18 = {
        "t18_values": t18_values,
        "min_points": min(pred18[r]["n_points_f262144"] for r in reps),
        "max_points": max(pred18[r]["n_points_f262144"] for r in reps),
        "n_orbits_with_27_f262144_lines": len(orbits27_18),
        "orbits_with_27_f262144_lines": orbits27_18,
        "lower_bound_f262144_classes": len(part18),
        "upper_bound_f262144_classes": len(closure_f8_f64),
    }
    check(checks, failures,
          "f262144_summary_block_exactly_equals_recomputation",
          geo18["summary"] == expected_summary18,
          {"claimed": geo18["summary"], "ours": expected_summary18})

    b18 = geo18["bounds_f262144_classes"]
    stmt18 = ("5 <= N_F262144 <= 21 (F262144-Frobenius classes; "
              "F8/F64 closure)")
    check(checks, failures,
          "f262144_bounds_5_le_N_le_21_match_recomputed_lower_upper",
          b18 == {"lower": len(part18), "upper": len(closure_f8_f64),
                  "statement": stmt18}
          and b18["lower"] == 5 and b18["upper"] == 21
          and b18["lower"] <= b18["upper"] <= len(reps)
          and geo18["summary"]["lower_bound_f262144_classes"] == b18["lower"]
          and geo18["summary"]["upper_bound_f262144_classes"] == b18["upper"],
          {"lower": len(part18), "upper": len(closure_f8_f64),
           "claimed": b18})
    check(checks, failures, "f262144_claim_checks_block_all_true",
          geo18["checks"] == {
              "all_36_rows": True,
              "closure_21_components_inside_frobenius_classes": True,
              "five_f262144_frobenius_classes": True}
          and geo18["q_from"] == 2 and geo18["q_to"] == Q18
          and geo18["n_f2_orbits"] == 36,
          geo18["checks"])

    info["f262144"] = {
        "q": Q18, "degree_over_F2": 18, "q_squared_plus_1": BASE18,
        "n_classes": len(part18), "sizes": sizes18, "partition": part18,
        "point_histogram": {str(k): v for k, v in sorted(point_hist18.items())},
        "line_histogram": {str(k): v for k, v in sorted(line_hist18.items())},
        "t18_values": t18_values,
        "orbits_with_27_lines": orbits27_18,
        "rows_checked": len(pred18),
        "all_rows_match_claim": not mism18,
        "recomputed_rows": [pred18[r] for r in reps],
        "closure": {
            "n_components": len(closure_f8_f64),
            "component_sizes": sorted((len(g) for g in closure_f8_f64),
                                      reverse=True),
            "components": closure_f8_f64,
            "matches_claim": closure_f8_f64 == claimed_components,
            "equals_stored_f64_components": (
                closure_f8_f64 == normalize_components(f64_groups)),
            "every_component_inside_one_f262144_class": not inside18,
            "each_f262144_class_union_of_components": union_ok18,
            "n_components_per_f262144_class": ncomp18,
            "f8_groups": len(f8_groups),
            "f4_groups": len(f4_groups),
            "f64_groups": len(f64_groups),
            "closure_f8_alone": len(closure_f8),
            "closure_f4_f8": len(closure_f4_f8),
            "closure_all_f4_f8_f64": len(closure_all),
            "f8_groups_inside_one_g9_f512_class": not f8_inside_g9,
            "f8_groups_refine_f64_closure": contained_in_one(
                f8_groups, f64_groups),
            "f4_groups_refine_f64_closure": contained_in_one(
                f4_groups, f64_groups),
        },
        "bounds": {"lower": len(part18), "upper": len(closure_f8_f64),
                   "claimed": b18},
    }

    # ------------------------------------------------- subfield arithmetic
    is_prime17 = all(17 % d != 0 for d in range(2, 17))
    crit17 = {str(d): ((2 ** 17 - 1) % (2 ** d - 1) == 0)
              for d in range(1, 18)}
    div17 = [d for d in range(1, 18) if 17 % d == 0]
    contained17 = [d for d in range(1, 18) if crit17[str(d)]]
    check(checks, failures,
          "f131072_degree17_prime_only_F2_subfield_among_small_fields",
          is_prime17 and div17 == [1, 17]
          and contained17 == [1, 17]
          and all(crit17[str(d)] == (d == 1)
                  for d in range(1, 10))
          and 17 % 7 != 0 and 17 % 3 != 0 and 17 % 5 != 0
          and 17 % 2 != 0,
          {"divisors": div17, "contained": contained17})
    crit18 = {str(d): ((2 ** 18 - 1) % (2 ** d - 1) == 0)
              for d in range(1, 19)}
    div18 = [d for d in range(1, 19) if 18 % d == 0]
    contained18 = [d for d in range(1, 19) if crit18[str(d)]]
    check(checks, failures,
          "f262144_degree18_contains_F4_F8_F64_F512_only",
          div18 == [1, 2, 3, 6, 9, 18]
          and contained18 == [1, 2, 3, 6, 9, 18]
          and all(crit18[str(d)] == (18 % d == 0) for d in range(1, 19))
          and 18 % 2 == 0 and 18 % 3 == 0 and 18 % 6 == 0
          and 18 % 9 == 0 and 18 % 4 != 0 and 18 % 5 != 0
          and 18 % 7 != 0 and 18 % 8 != 0,
          {"divisors": div18, "contained": contained18})
    info["subfields"] = {
        "F131072": {"degree": 17, "is_prime": is_prime17,
                    "divisors": div17,
                    "contained_small_fields": ["F%d" % (2 ** d) for d in div17],
                    "contained_degrees_up_to_17": contained17},
        "F262144": {"degree": 18,
                    "divisors": div18,
                    "contained_fields": ["F%d" % (2 ** d) for d in div18],
                    "contained_degrees_up_to_18": contained18,
                    "F4_subset": 18 % 2 == 0,
                    "F8_subset": 18 % 3 == 0,
                    "F64_subset": 18 % 6 == 0,
                    "F512_subset": 18 % 9 == 0,
                    "F16_subset": 18 % 4 == 0,
                    "F32_subset": 18 % 5 == 0,
                    "F128_subset": 18 % 7 == 0},
    }

    # ----------------------------------------------------- small-q sanity
    MONO = [(a, b, c, d) for a in range(4) for b in range(4)
            for c in range(4) for d in range(4) if a + b + c + d == 3]

    def eval_f2(cs, x):
        val = 0
        for coef, (a, b, c, d) in zip(cs, MONO):
            if not coef:
                continue
            if a and not ((x >> 0) & 1):
                continue
            if b and not ((x >> 1) & 1):
                continue
            if c and not ((x >> 2) & 1):
                continue
            if d and not ((x >> 3) & 1):
                continue
            val ^= 1
        return val

    f2_counts = {}
    f2_bad = []
    for rep in reps:
        cnt = sum(1 for x in range(1, 16)
                  if eval_f2(coeffs[rep], x) == 0)
        f2_counts[rep] = cnt
        t1 = trace_k[1][cls_f2[rep]]
        if cnt != 5 + 2 * t1 or pc[cls_f2[rep]]["t1"] != t1:
            f2_bad.append({"rep": rep, "count": cnt,
                           "5_plus_2_t1": 5 + 2 * t1,
                           "stored_t1": pc[cls_f2[rep]]["t1"],
                           "literal_t1": t1})
    f2_hist = dict(Counter(f2_counts.values()))
    check(checks, failures,
          "q2_direct_15_point_counts_equal_5_plus_2_t1_all36",
          not f2_bad and all(v % 2 == 1 for v in f2_counts.values()),
          f2_bad[:8])
    small_q = {"2": {
        "source": "own direct evaluation at all 15 nonzero points of F2^4",
        "point_histogram": {str(k): v for k, v in sorted(f2_hist.items())},
        "all_36_match": not f2_bad,
    }}

    geo_specs = [
        (4, 2, "f4_base_change_geometry.json", "square_class_f4"),
        (8, 3, "f8_base_change_geometry.json", "class_f8"),
        (16, 4, "f16_base_change_geometry.json", "class_f16"),
        (32, 5, "f32_base_change_geometry.json", "class_f32"),
        (64, 6, "f64_base_change_geometry.json", "class_f64"),
        (128, 7, "f128_base_change_geometry.json", "class_f128"),
        (256, 8, "f256_base_change_geometry.json", "class_f256"),
        (512, 9, "f512_base_change_geometry.json", "class_f512"),
    ]
    for q, k, fname, cls_key in geo_specs:
        geo = inputs[fname]
        rows = {int(r["rep"]): r for r in geo["rows"]}
        mism = []
        for rep in reps:
            row = rows.get(rep)
            if row is None:
                mism.append({"rep": rep, "error": "missing row"})
                continue
            cl = cls_f2[rep]
            ct = tuple(sorted(pc[cl]["cycle_type_27"], reverse=True))
            exp_t = trace_k[k][cl]
            exp_cls = direct[k][cl]
            exp_pts = q * q + 1 + q * exp_t
            exp_lines = fixed_lines(ct, k)
            lit_lines = ctype_k[k][cl].count(1)
            problems = []
            if row.get(cls_key) != exp_cls:
                problems.append(["class", row.get(cls_key), exp_cls])
            if row.get("n_points_f%d" % q) != exp_pts:
                problems.append(["points", row.get("n_points_f%d" % q),
                                 exp_pts])
            if row.get("n_lines_f%d" % q) != exp_lines:
                problems.append(["lines", row.get("n_lines_f%d" % q),
                                 exp_lines])
            if exp_lines != lit_lines:
                problems.append(["literal_lines", lit_lines, exp_lines])
            if row.get("rep") != rep or row.get("class_f2") != cl:
                problems.append(["identity", row.get("rep"),
                                 row.get("class_f2")])
            tkey = "t%d" % k
            if tkey in row and row[tkey] != exp_t:
                problems.append([tkey, row[tkey], exp_t])
            if problems:
                mism.append({"rep": rep, "problems": problems})
        ok = (len(rows) == 36 and set(rows) == set(reps) and not mism)
        check(checks, failures,
              "q%d_stored_points_lines_class_match_literal_g%d" % (q, k),
              ok, mism[:6])
        small_q[str(q)] = {
            "source": "stored counts in " + fname,
            "k": k, "rows_checked": len(reps), "all_36_match": ok,
        }
    info["small_q"] = small_q

    # ------------------------------------------------------------ verdict
    agreement = not failures
    info["frobenius_scope"] = {
        "definition": "The F-q Frobenius class of a base-changed F2 form is "
                      "the W(E6) class of g^d (d=log_2 q); class(g^d) is "
                      "constant on each W(E6) class (verified literally for "
                      "g^17 and g^18 over all 51840 elements).",
        "lower_bound_logic": "F_q-isomorphic forms have conjugate q-Frobenius "
                             "actions on NS, hence equal class(g^d); so each "
                             "F_q-isomorphism class lies in one Frobenius class "
                             "and N_Fq >= #Frobenius classes.",
        "upper_bound_logic": "If forms are isomorphic over a subfield F_{2^e} "
                             "of F_q (e|d), they are isomorphic over F_q; the "
                             "transitive closure of the known subfield "
                             "isomorphisms has 21 components for F262144, so "
                             "N_F262144 <= 21.  For F131072 only F2 is a "
                             "subfield, so the only closure is the 36 F2 "
                             "classes (trivial upper bound 36).",
    }
    info["scope_notes"] = [
        "N_Fq means the number of F_q-isomorphism classes among the 36 "
        "base-changed F2 forms only, not a census of all smooth cubic "
        "surfaces over F_q.",
        "Point counts and line counts at q=131072 and q=262144 are "
        "formula-based (#X(Fq)=q^2+1+q*Tr(Frob_q|NS), #lines(Fq)=#fixed lines "
        "of g^d); no direct point enumeration at those q was done. The "
        "formula machinery is checked by direct evaluation over PG(3,2) and "
        "against the stored geometry rows at q=4..512.",
        "The F8, F4 and F64/F512 partitions are taken from the stored prior "
        "JSONs; the individual isomorphisms are not re-proved here.  Upper "
        "bound 21 is conditional on the F8/F64 isomorphism data.  "
        "F4/f8 closure was recomputed and equals the stored F64 closure.  "
        "F512-isomorphism closure is not re-proved and is not needed for "
        "the bound; only its Frobenius partition (g^9) is cross-checked, "
        "and F8 groups each lie in one F512-Frobenius class.",
        "The equality of the F131072 and F128 partitions is a special "
        "class-map fact verified literally on all 25 classes/all 51840 "
        "elements, not a consequence of subfield containment: 7 does not "
        "divide 17, so F128 is not a subfield of F131072.  In fact the "
        "per-rep class map and t17=t7 coincide with F128 for all 36 reps, "
        "and literal g^17 (like g^7) lies in class(g) for all 25 W(E6) "
        "classes, so the F131072 class map is the identity on the 25 "
        "classes used for the F2 forms.",
        "F131072: 17 is prime and does not divide |W(E6)|=51840, so no "
        "17-cycle exists; the k=7 branch (17 mod 10 = 7) is valid because "
        "g^7 lies in the same class as g for all 25 classes (verified on "
        "all 51840 elements); the k=8 branch (17 mod 9 = 8) uses "
        "class(g^8)=power[2][power[4][class]], also literal-verified.",
        "F262144: 18 divides |W(E6)|=51840, so the absence of 18-cycles is "
        "an observed class-order fact (orders have no multiple of 18), "
        "verified on the literal g^18 cycle types of all 51840 elements.  "
        "The c18 term in the line formula contributes 0 for every rep.",
        "The '27-line orbits' list is the list of reps whose 27 lines are "
        "all defined over Fq (17 reps for F262144), equivalently the reps "
        "in Frobenius class C1; it is not an orbit count of the group on "
        "the 27 lines.",
        "Checks that each W(E6) class of g^17/g^18 has constant trace and "
        "cycle type over all 51840 elements were done literally; the "
        "power-map formulas (stored power map 1..6, g^8, g^9, g^17, g^18) "
        "were all compared with literal group powers.",
    ]
    result = {
        "verifier": "verify_f131072_f262144_geometry.py",
        "subject": "Round-27 F131072/F262144 base changes of the 36 F2 "
                   "isomorphism classes (K2976)",
        "agreement": agreement,
        "n_checks": len(checks),
        "n_checks_passed": sum(1 for v in checks.values() if v),
        "failures": failures,
        "checks": checks,
        "info": info,
    }
    out_name = "verify_f131072_f262144_geometry.json"
    with open(os.path.join(OUT, out_name), "w", encoding="utf-8",
              newline="\n") as fh:
        json.dump(result, fh, indent=1, sort_keys=True)
        fh.write("\n")

    print("checks: %d/%d passed; failures: %d"
          % (result["n_checks_passed"], result["n_checks"], len(failures)))
    for f in failures[:30]:
        print("FAIL", f)
    print("F131072: classes=%d sizes=%s" % (len(part17), sizes17))
    print("  ==F128 partition:", part17 == f128_part,
          "class map==F128:", all(
              pred17[r]["class_f131072"] == f128_map[r] for r in reps),
          "t17==t7:", all(
              pred17[r]["t17"] == f128_rows[r]["t7"] for r in reps))
    print("  point hist:", point_hist17)
    print("  line hist:", line_hist17)
    print("  t17:", t17_values, "27-line reps:", orbits27_17)
    print("F262144: classes=%d sizes=%s" % (len(part18), sizes18))
    print("  point hist:", point_hist18)
    print("  line hist:", line_hist18)
    print("  t18:", t18_values, "27-line reps:", orbits27_18)
    print("  closure:", len(closure_f8_f64), "components;",
          "inside one frob class:", not inside18,
          "; per frob class:", ncomp18)
    return result


if __name__ == "__main__":
    main()
