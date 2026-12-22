"""Independent verification of output/f32768_base_change_geometry.json and
output/f65536_base_change_geometry.json (K2975, Round 26).

Does NOT import f32768_f65536_census.py.  Recomputes everything from the input
JSONs and from a fresh enumeration of W(E6) with e6.enumerate_group (51840
elements, 25 classes):

  1. labels all 51840 elements by (order, 27-line cycle type, trace), checks
     the class sizes and the occurring class orders / cycle lengths, and
     computes literal g^15 and g^16 for EVERY element (two addition chains
     each, plus a naive repeated composition for g^15).  Verifies for all 25
     classes: the g^7 identity map, class(g^8) = power[2][power[4][class]],
     class(g^16) = power[2][class(g^8)] = class(g^8), class(g^15) = power-map
     at 15 mod order (C1 for remainder 0, class(g) for the unique remainder-7
     class C20 of order 8, where class(g^7)=class(g)), the traces and cycle
     types of g^15 and g^16, and that the stored power map 1..6 equals literal
     powers.
  2. rebuilds both 36-row tables: F32768-Frobenius classes, t15, #X(F32768)
     = 32768^2+1+32768*t15, #F32768-lines = c1+3c3+5c5; t16, #X(F65536) =
     65536^2+1+65536*t16, #F65536-lines = c1+2c2+4c4+8c8+16c16.  The line
     counts are checked both from the F2-class cycle type and as literal fixed
     points of g^15 / g^16 on the 27 lines.  Verifies partitions, sizes,
     histograms, t-value sets, 27-line orbit lists, and the full summary /
     checks / bounds blocks.
  3. recomputes the F8- and F32-isomorphism closure (29 components) and the
     F16-isomorphism closure (22 components) from the stored class partitions,
     checks they equal the claimed component lists, that every component lies
     in one Frobenius class and every Frobenius class is a union of components.
     Verifies the F65536 partition AND per-rep class map equal those of F256
     (independently recomputed with literal g^8), and checks the F4 closure
     refines the F16 partition (F4 subset F16).
  4. checks the subfield arithmetic (divisors of 15: 1,3,5,15 -> F2,F8,F32;
     divisors of 16: 1,2,4,8,16 -> F2,F4,F16,F256), the bound logic
     (10 <= N_F32768 <= 29; 6 <= N_F65536 <= 22), and small-q sanity:
     direct q=2 point evaluation over PG(3,2) for all 36 reps plus the stored
     direct q=4,8,16,32,64,128,256 geometry rows.

Writes only output/verify_f32768_f65536_geometry.json.  Run with:
    uv run --locked python verify_f32768_f65536_geometry.py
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
Q15 = 32768
Q16 = 65536
BASE15 = Q15 * Q15 + 1    # 1073741825
BASE16 = Q16 * Q16 + 1    # 4294967297

INPUT_FILES = [
    "f32768_base_change_geometry.json",
    "f65536_base_change_geometry.json",
    "f2_isomorphism_classes.json",
    "field_spectrum.json",
    "class_power_map.json",
    "f8_isomorphism_classes.json",
    "f32_isomorphism_classes.json",
    "f16_isomorphism_classes_final.json",
    "f4_isomorphism_classes.json",
    "f4_base_change_geometry.json",
    "f8_base_change_geometry.json",
    "f16_base_change_geometry.json",
    "f32_base_change_geometry.json",
    "f64_base_change_geometry.json",
    "f128_base_change_geometry.json",
    "f256_base_change_geometry.json",
]

EXPECTED_SIZES_15 = {
    "C1": 4, "C2": 2, "C3": 4, "C4": 4, "C11": 2,
    "C16": 6, "C17": 3, "C18": 2, "C19": 3, "C20": 6,
}
EXPECTED_POINT_HIST_15 = {
    1073676289: 2, 1073709057: 7, 1073774593: 9,
    1073840129: 8, 1073905665: 6, 1073971201: 4,
}
EXPECTED_LINE_HIST_15 = {0: 2, 1: 9, 3: 11, 5: 2, 7: 2, 15: 6, 27: 4}
EXPECTED_T15 = [-2, -1, 1, 3, 5, 7]
EXPECTED_ORBITS_27_15 = [66912, 67195, 69936, 73248]

EXPECTED_SIZES_16 = {
    "C1": 11, "C6": 9, "C9": 4, "C11": 6, "C14": 2, "C15": 4,
}
EXPECTED_POINT_HIST_16 = {
    4294836225: 6, 4295032833: 6, 4295098369: 4,
    4295229441: 9, 4295426049: 11,
}
EXPECTED_LINE_HIST_16 = {0: 12, 2: 4, 9: 9, 27: 11}
EXPECTED_T16 = [-2, 1, 2, 4, 7]
EXPECTED_ORBITS_27_16 = [
    66880, 66881, 66882, 66891, 66904, 67920, 67928,
    68105, 68109, 70192, 78091,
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


def is_union_of(group, components):
    s = sorted(group)
    parts = [c for c in components if set(c) & set(s)]
    return sorted(x for c in parts for x in c) == s


def main():
    checks = {}
    failures = []
    info = {}

    inputs = {name: load_json(name) for name in INPUT_FILES}
    g15_geo = inputs["f32768_base_change_geometry.json"]
    g16_geo = inputs["f65536_base_change_geometry.json"]
    f2 = inputs["f2_isomorphism_classes.json"]
    fs = inputs["field_spectrum.json"]
    cpm = inputs["class_power_map.json"]
    f8 = inputs["f8_isomorphism_classes.json"]
    f32 = inputs["f32_isomorphism_classes.json"]
    f16 = inputs["f16_isomorphism_classes_final.json"]
    f4 = inputs["f4_isomorphism_classes.json"]
    f256_geo = inputs["f256_base_change_geometry.json"]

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
    cycle_lengths = sorted(set(d for c in labels for d in pc[c]["cycle_type_27"]))
    check(checks, failures, "class_orders_are_1_2_3_4_5_6_8_9_10_12",
          orders == [1, 2, 3, 4, 5, 6, 8, 9, 10, 12], orders)
    check(checks, failures, "cycle_lengths_are_1_2_3_4_5_6_8_9_10_12",
          cycle_lengths == [1, 2, 3, 4, 5, 6, 8, 9, 10, 12], cycle_lengths)
    check(checks, failures, "no_15_or_16_cycle_and_no_order_divisible_by_15",
          15 not in cycle_lengths and 16 not in cycle_lengths
          and all(o % 15 != 0 for o in orders), cycle_lengths)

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

    # ------------------------ literal g^k for ALL 51840 elements, k in POWERS
    POWERS = [1, 2, 3, 4, 5, 6, 7, 8, 15, 16]
    pow_cls = {k: defaultdict(set) for k in POWERS}
    pow_traces = {k: defaultdict(set) for k in POWERS}
    pow_ct = {k: defaultdict(set) for k in POWERS}
    unmatched_powers = 0
    g15_naive_bad = g15_alt_bad = g16_alt_bad = g16_via15_bad = 0

    for p in group:
        p2 = e6.compose(p, p)
        p3 = e6.compose(p2, p)
        p4 = e6.compose(p2, p2)
        p5 = e6.compose(p4, p)
        p6 = e6.compose(p3, p3)
        p7 = e6.compose(p6, p)
        p8 = e6.compose(p4, p4)
        p12 = e6.compose(p6, p6)
        p15 = e6.compose(e6.compose(e6.compose(p8, p4), p2), p)
        p15_alt = e6.compose(p12, p3)              # g^12 * g^3
        n15 = p
        for _ in range(14):
            n15 = e6.compose(n15, p)               # naive g * ... * g
        p16 = e6.compose(p8, p8)                   # (g^8)^2
        p16_alt = e6.compose(p4, p12)              # g^4 * g^12
        if p15 != n15:
            g15_naive_bad += 1
        if p15 != p15_alt:
            g15_alt_bad += 1
        if p16 != p16_alt:
            g16_alt_bad += 1
        if p16 != e6.compose(p15, p):              # g^15 * g
            g16_via15_bad += 1
        hs = {1: p, 2: p2, 3: p3, 4: p4, 5: p5, 6: p6, 7: p7,
              8: p8, 15: p15, 16: p16}
        lab = elem_label[p]
        for k, h in hs.items():
            ct = cycle_type(h)
            tr = oracle.trace(h)
            labk = key_to_label.get((perm_order(ct), ct, tr))
            if labk is None:
                unmatched_powers += 1
            pow_cls[k][lab].add(labk)
            pow_traces[k][lab].add(tr)
            pow_ct[k][lab].add(ct)

    check(checks, failures,
          "g15_computed_three_ways_agree_all_51840 "
          "(g8*g4*g2*g, g12*g3, naive repeated)",
          g15_naive_bad == 0 and g15_alt_bad == 0,
          {"naive_repeated_bad": g15_naive_bad,
           "g12_times_g3_bad": g15_alt_bad})
    check(checks, failures,
          "g16_computed_three_ways_agree_all_51840 "
          "(g8*g8, g4*g12, g15*g)",
          g16_alt_bad == 0 and g16_via15_bad == 0,
          {"g4_times_g12_bad": g16_alt_bad,
           "g15_times_g_bad": g16_via15_bad})
    check(checks, failures, "all_power_classes_identified",
          unmatched_powers == 0, unmatched_powers)

    constant_ok = all(
        len(pow_cls[k][c]) == 1 and len(pow_traces[k][c]) == 1
        and len(pow_ct[k][c]) == 1
        for k in POWERS for c in labels)
    check(checks, failures,
          "each_power_class_trace_cycle_type_constant_on_class_all_51840",
          constant_ok,
          {str(k): {c: [len(pow_cls[k][c]), len(pow_traces[k][c]),
                        len(pow_ct[k][c])] for c in labels
                    if len(pow_cls[k][c]) != 1 or len(pow_traces[k][c]) != 1
                    or len(pow_ct[k][c]) != 1}
           for k in POWERS
           if any(len(pow_cls[k][c]) != 1 or len(pow_traces[k][c]) != 1
                  or len(pow_ct[k][c]) != 1 for c in labels)})

    direct = {k: {c: next(iter(pow_cls[k][c])) for c in labels}
              for k in POWERS}
    trace_k = {k: {c: next(iter(pow_traces[k][c])) for c in labels}
               for k in POWERS}
    ctype_k = {k: {c: next(iter(pow_ct[k][c])) for c in labels}
               for k in POWERS}

    # class labels of literal powers must carry the class trace/cycle type
    # (these are how the labels were read off, so this is a consistency check)
    check(checks, failures,
          "stored_class_power_map_1_to_6_equals_literal_group_powers",
          all(cpm["power"][str(k)][c] == direct[k][c]
              for k in range(1, 7) for c in labels))
    check(checks, failures, "g7_belongs_to_same_class_all_25_identity_map",
          all(direct[7][c] == c for c in labels),
          {c: [c, direct[7][c]] for c in labels if direct[7][c] != c})

    g8_formula = {c: cpm["power"]["2"][cpm["power"]["4"][c]] for c in labels}
    cls16_formula = {c: cpm["power"]["2"][g8_formula[c]] for c in labels}
    check(checks, failures,
          "literal_g8_class_equals_power2_after_power4_all_25",
          all(direct[8][c] == g8_formula[c] for c in labels),
          {c: [direct[8][c], g8_formula[c]] for c in labels
           if direct[8][c] != g8_formula[c]})
    check(checks, failures,
          "literal_g16_class_equals_power2_of_g8_class_all_25",
          all(direct[16][c] == cls16_formula[c] for c in labels),
          {c: [direct[16][c], cls16_formula[c]] for c in labels
           if direct[16][c] != cls16_formula[c]})
    check(checks, failures, "literal_g16_class_equals_g8_class_all_25",
          all(direct[16][c] == direct[8][c] for c in labels),
          {c: [direct[8][c], direct[16][c]] for c in labels
           if direct[16][c] != direct[8][c]})

    # ------------- g^15 via 15 mod order (k=7 -> class(g), k=0 -> C1)
    cls15_formula = {}
    rem15 = {}
    for c in labels:
        d = pc[c]["order"]
        k = 15 % d
        rem15[c] = k
        if k == 0:
            cls15_formula[c] = "C1"
        elif k == 7:
            cls15_formula[c] = c
        else:
            cls15_formula[c] = cpm["power"][str(k)][c]
    rem15_values = sorted(set(rem15.values()))
    k7_classes = [c for c in labels if rem15[c] == 7]
    check(checks, failures,
          "15_mod_order_in_0_1_3_5_6_7_for_all_25",
          rem15_values == [0, 1, 3, 5, 6, 7], rem15_values)
    check(checks, failures,
          "remainder_7_occurs_only_for_order_8_class_C20",
          k7_classes == ["C20"] and pc["C20"]["order"] == 8,
          {"k7_classes": k7_classes,
           "orders": {c: pc[c]["order"] for c in k7_classes}})
    check(checks, failures,
          "literal_g15_class_equals_order_power_map_formula_all_25",
          all(direct[15][c] == cls15_formula[c] for c in labels),
          {c: [direct[15][c], cls15_formula[c]] for c in labels
           if direct[15][c] != cls15_formula[c]})
    check(checks, failures,
          "k7_step_class_g7_equals_class_g_for_order8_C20",
          direct[7]["C20"] == "C20" and direct[15]["C20"] == "C20"
          and cls15_formula["C20"] == "C20",
          {"g7": direct[7]["C20"], "g15": direct[15]["C20"]})

    # traces and cycle types of literal g^15 and g^16
    check(checks, failures,
          "trace_g15_equals_field_spectrum_trace_of_cls15_all_25",
          all(trace_k[15][c] == pc[direct[15][c]]["trace"] for c in labels),
          {c: [trace_k[15][c], pc[direct[15][c]]["trace"]] for c in labels
           if trace_k[15][c] != pc[direct[15][c]]["trace"]})
    check(checks, failures,
          "cycle_type_g15_equals_field_spectrum_cycle_type_of_cls15_all_25",
          all(ctype_k[15][c]
              == tuple(sorted(pc[direct[15][c]]["cycle_type_27"],
                              reverse=True)) for c in labels))
    check(checks, failures,
          "trace_g16_equals_field_spectrum_trace_of_cls16_all_25",
          all(trace_k[16][c] == pc[direct[16][c]]["trace"] for c in labels),
          {c: [trace_k[16][c], pc[direct[16][c]]["trace"]] for c in labels
           if trace_k[16][c] != pc[direct[16][c]]["trace"]})
    check(checks, failures,
          "cycle_type_g16_equals_field_spectrum_cycle_type_of_cls16_all_25",
          all(ctype_k[16][c]
              == tuple(sorted(pc[direct[16][c]]["cycle_type_27"],
                              reverse=True)) for c in labels))
    check(checks, failures,
          "trace_g15_equals_trace_at_15_mod_order_and_trace_g16_equals_g8",
          all(trace_k[15][c] == (7 if rem15[c] == 0 else trace_k[rem15[c]][c])
              and trace_k[16][c] == trace_k[8][c] for c in labels),
          {c: [trace_k[15][c], rem15[c], trace_k[16][c], trace_k[8][c]]
           for c in labels
           if not (trace_k[15][c]
                   == (7 if rem15[c] == 0 else trace_k[rem15[c]][c])
                   and trace_k[16][c] == trace_k[8][c])})

    info["frobenius"] = {
        "exponents": [15, 16],
        "class_orders": {c: pc[c]["order"] for c in labels},
        "remainder_15_mod_order": rem15,
        "remainder_15_values": rem15_values,
        "classes_with_remainder_7": k7_classes,
        "g7_class_identity_map_all25": all(direct[7][c] == c for c in labels),
        "g8_class_map": {c: direct[8][c] for c in labels},
        "g15_class_map": {c: direct[15][c] for c in labels},
        "g16_class_map": {c: direct[16][c] for c in labels},
        "cls15_from_order_power_map": cls15_formula,
        "cls16_from_power2_composition": cls16_formula,
        "cls15_formula_equals_literal": all(
            direct[15][c] == cls15_formula[c] for c in labels),
        "cls16_formula_equals_literal": all(
            direct[16][c] == cls16_formula[c] for c in labels),
        "g8_formula_equals_literal": all(
            direct[8][c] == g8_formula[c] for c in labels),
        "g16_class_equals_g8_class_all25": all(
            direct[16][c] == direct[8][c] for c in labels),
        "trace_g15_by_class": trace_k[15],
        "trace_g16_by_class": trace_k[16],
        "cycle_type_g15_by_class": {
            c: list(ctype_k[15][c]) for c in labels},
        "cycle_type_g16_by_class": {
            c: list(ctype_k[16][c]) for c in labels},
        "literal_power_agreement": {
            "g15_naive_repeated_bad": g15_naive_bad,
            "g15_via_g12_g3_bad": g15_alt_bad,
            "g16_via_g4_g12_bad": g16_alt_bad,
            "g16_via_g15_g_bad": g16_via15_bad,
        },
        "stored_power_map_1_to_6_equals_literal": all(
            cpm["power"][str(k)][c] == direct[k][c]
            for k in range(1, 7) for c in labels),
    }

    # ------------------------------------------------------------- F2 orbits
    orbits = f2["orbits"]
    reps = sorted(o["rep"] for o in orbits)
    cls_f2 = {o["rep"]: o["class"] for o in orbits}
    coeffs = {o["rep"]: o["rep_coefficients"] for o in orbits}
    check(checks, failures, "36_f2_orbits_distinct_with_valid_classes",
          len(reps) == 36 and len(set(reps)) == 36
          and all(cls_f2[r] in pc for r in reps)
          and len(set(cls_f2.values())) == 18,
          {"n_reps": len(reps), "n_classes": len(set(cls_f2.values()))})
    check(checks, failures, "f2_rep_coefficients_20_bits_present_all36",
          all(len(coeffs[r]) == 20 for r in reps))

    def line_formula_15(ct):
        cc = Counter(ct)
        return cc.get(1, 0) + 3 * cc.get(3, 0) + 5 * cc.get(5, 0)

    def line_formula_16(ct):
        cc = Counter(ct)
        return (cc.get(1, 0) + 2 * cc.get(2, 0) + 4 * cc.get(4, 0)
                + 8 * cc.get(8, 0) + 16 * cc.get(16, 0))

    # ---------------------------------------------------------- F32768 rows
    pred15 = {}
    bad_line15 = []
    for rep in reps:
        cl = cls_f2[rep]
        ct_g = tuple(sorted(pc[cl]["cycle_type_27"], reverse=True))
        c15 = direct[15][cl]
        t15 = trace_k[15][cl]
        nl15 = line_formula_15(ct_g)
        fx15 = fixed_lines_for_power(ct_g, 15)
        lit15 = ctype_k[15][cl].count(1)
        cls15 = pc[c15]["cycle_type_27"].count(1)
        if not (nl15 == fx15 == lit15 == cls15):
            bad_line15.append({"rep": rep, "formula": nl15,
                               "fixed_from_ct": fx15, "literal": lit15,
                               "class_c1": cls15})
        pred15[rep] = {
            "rep": rep, "class_f2": cl, "class_f32768": c15,
            "t15": t15, "n_points_f32768": BASE15 + Q15 * t15,
            "n_lines_f32768": nl15,
        }
    check(checks, failures,
          "f32768_line_formula_equals_literal_fixed_points_and_C1_all36",
          not bad_line15, bad_line15[:10])

    def compare_rows(claimed_rows, pred, name):
        by_rep = defaultdict(list)
        for row in claimed_rows:
            by_rep[row.get("rep")].append(row)
        ok = (len(claimed_rows) == 36 and len(by_rep) == 36
              and sorted(by_rep) == reps)
        mismatches = []
        for rep in reps:
            rows = by_rep.get(rep, [])
            row = rows[0] if len(rows) == 1 else {}
            if row != pred[rep]:
                mismatches.append({"rep": rep, "claimed": row,
                                   "ours": pred[rep]})
        check(checks, failures, name + "_36_unique_reps_equal_f2_reps", ok)
        check(checks, failures,
              name + "_all_36_rows_exactly_match_recomputed_fields",
              not mismatches, mismatches[:8])
        return by_rep

    by_rep15 = compare_rows(g15_geo["rows"], pred15, "f32768_rows")

    part15 = partition_of(
        {r: pred15[r]["class_f32768"] for r in reps}, reps)
    sizes15 = {c: len(v) for c, v in part15.items()}
    claimed15 = g15_geo["f32768_frobenius_classes"]
    claimed_part15 = {c: sorted(int(x) for x in v)
                      for c, v in claimed15["class_to_reps"].items()}
    check(checks, failures, "f32768_frobenius_partition_matches_claim",
          part15 == claimed_part15
          and sizes15 == {k: int(v) for k, v in claimed15["sizes"].items()}
          and claimed15["n"] == len(part15),
          {"ours_sizes": sizes15, "claimed_sizes": claimed15["sizes"]})
    check(checks, failures,
          "f32768_ten_frobenius_classes_with_claimed_sizes",
          len(part15) == 10 and sizes15 == EXPECTED_SIZES_15,
          sizes15)

    point_hist15 = dict(Counter(pred15[r]["n_points_f32768"] for r in reps))
    line_hist15 = dict(Counter(pred15[r]["n_lines_f32768"] for r in reps))
    check(checks, failures,
          "f32768_point_histogram_matches_claim_and_expected",
          point_hist15
          == {int(k): int(v) for k, v in
              g15_geo["point_count_histogram"].items()}
          == EXPECTED_POINT_HIST_15,
          {"ours": point_hist15})
    check(checks, failures,
          "f32768_line_histogram_matches_claim_and_expected",
          line_hist15
          == {int(k): int(v) for k, v in
              g15_geo["line_count_histogram"].items()}
          == EXPECTED_LINE_HIST_15,
          {"ours": line_hist15})

    t15_values = sorted(set(pred15[r]["t15"] for r in reps))
    orbits27_15 = sorted(r for r in reps
                         if pred15[r]["n_lines_f32768"] == 27)
    check(checks, failures, "f32768_t15_values_expected",
          t15_values == EXPECTED_T15, t15_values)

    # ------------- F8 / F32 closure for F32768
    f8_groups = [sorted(int(x) for x in c["members"])
                 for c in f8["f8_isomorphism_classes"]]
    f32_groups = [sorted(int(x) for x in c)
                  for c in f32["isomorphism_classes"]]
    check(checks, failures, "f8_isomorphism_30_classes_partition_36_reps",
          len(f8_groups) == 30
          and f8["n_f8_isomorphism_classes"] == 30
          and f8["n_f2_orbits"] == 36
          and groups_partition(f8_groups, reps),
          {"n_groups": len(f8_groups)})
    check(checks, failures, "f32_isomorphism_35_classes_partition_36_reps",
          len(f32_groups) == 35
          and f32["n_f32_isomorphism_classes"] == 35
          and f32["n_f2_orbits"] == 36
          and groups_partition(f32_groups, reps),
          {"n_groups": len(f32_groups)})
    f8_inside_g3 = [grp for grp in f8_groups
                    if len({direct[3][cls_f2[r]] for r in grp}) != 1]
    f32_inside_g5 = [grp for grp in f32_groups
                     if len({direct[5][cls_f2[r]] for r in grp}) != 1]
    check(checks, failures,
          "f8_groups_each_inside_one_g3_frobenius_class",
          not f8_inside_g3, f8_inside_g3[:5])
    check(checks, failures,
          "f32_groups_each_inside_one_g5_frobenius_class",
          not f32_inside_g5, f32_inside_g5[:5])

    closure15 = union_closure(f8_groups + f32_groups, reps)
    claimed_closure15 = g15_geo["isomorphism_closure"]
    claimed_components15 = normalize_components(
        claimed_closure15["components"])
    check(checks, failures,
          "f8_f32_closure_29_components_equals_claimed_components",
          len(closure15) == 29
          and closure15 == claimed_components15
          and claimed_closure15["n_components"] == 29,
          {"ours_n": len(closure15),
           "claimed_n": claimed_closure15["n_components"],
           "exact_list_equal": closure15 == claimed_components15})
    check(checks, failures,
          "each_f8_group_and_each_f32_group_is_subset_of_one_closure_component",
          all(any(set(grp) <= set(comp) for comp in closure15)
              for grp in f8_groups + f32_groups))
    check(checks, failures,
          "each_closure15_component_is_union_of_f8_groups_and_of_f32_groups",
          all(is_union_of(comp, f8_groups)
              and is_union_of(comp, f32_groups) for comp in closure15))
    check(checks, failures,
          "closure15_components_form_partition_of_36_reps",
          groups_partition(closure15, reps))

    inside15 = [list(grp) for grp in closure15
                if len({pred15[r]["class_f32768"] for r in grp}) != 1]
    check(checks, failures,
          "every_f8_f32_closure_component_inside_one_f32768_frob_class",
          not inside15 and claimed_closure15
          ["each_component_inside_one_f32768_frobenius_class"] is True,
          inside15[:5])
    comps_by_class15 = defaultdict(list)
    for grp in closure15:
        comps_by_class15[pred15[grp[0]]["class_f32768"]].append(grp)
    union_ok15 = (set(comps_by_class15) == set(part15)
                  and all(sorted(x for grp in comps_by_class15[c] for x in grp)
                          == part15[c] for c in part15))
    check(checks, failures,
          "each_f32768_frob_class_is_union_of_closure_components",
          union_ok15)
    ncomp15 = {c: len(v) for c, v in sorted(
        comps_by_class15.items(), key=lambda kv: int(kv[0][1:]))}

    expected_summary15 = {
        "t15_values": t15_values,
        "min_points": min(pred15[r]["n_points_f32768"] for r in reps),
        "max_points": max(pred15[r]["n_points_f32768"] for r in reps),
        "n_orbits_with_27_f32768_lines": len(orbits27_15),
        "orbits_with_27_f32768_lines": orbits27_15,
        "lower_bound_f32768_classes": len(part15),
        "upper_bound_f32768_classes": len(closure15),
    }
    check(checks, failures,
          "f32768_summary_block_exactly_equals_recomputation",
          g15_geo["summary"] == expected_summary15,
          {"claimed": g15_geo["summary"], "ours": expected_summary15})
    check(checks, failures,
          "f32768_27_line_orbits_expected_and_exactly_C1_reps",
          orbits27_15 == EXPECTED_ORBITS_27_15
          == sorted(r for r in reps
                    if pred15[r]["class_f32768"] == "C1"),
          orbits27_15)

    b15 = g15_geo["bounds_f32768_classes"]
    stmt15 = ("10 <= N_F32768 <= 29 (F32768-Frobenius classes; "
              "F8/F32 closure)")
    check(checks, failures,
          "f32768_bounds_10_le_N_le_29_match_recomputed_lower_upper",
          b15 == {"lower": len(part15), "upper": len(closure15),
                  "statement": stmt15}
          and b15["lower"] == 10 and b15["upper"] == 29
          and b15["lower"] <= b15["upper"] <= len(reps)
          and g15_geo["summary"]["lower_bound_f32768_classes"] == b15["lower"]
          and g15_geo["summary"]["upper_bound_f32768_classes"] == b15["upper"],
          {"lower": len(part15), "upper": len(closure15), "claimed": b15})
    check(checks, failures, "f32768_claim_checks_block_all_true",
          g15_geo["checks"] == {
              "all_36_rows": True,
              "ten_f32768_frobenius_classes": True,
              "closure_29_components_inside_frobenius_classes": True}
          and g15_geo["q_from"] == 2 and g15_geo["q_to"] == 32768
          and g15_geo["n_f2_orbits"] == 36,
          g15_geo["checks"])

    div15 = [d for d in range(1, 16) if 15 % d == 0]
    crit15 = {str(d): ((2 ** 15 - 1) % (2 ** d - 1) == 0)
              for d in range(1, 16)}
    subfields15 = {
        "degree": 15,
        "divisors_of_15": div15,
        "contained_fields": ["F%d" % (2 ** d) for d in div15],
        "F8_subset": 15 % 3 == 0,
        "F32_subset": 15 % 5 == 0,
        "F4_subset": 15 % 2 == 0,
        "F16_subset": 15 % 4 == 0,
        "divisibility_criterion": crit15,
    }
    check(checks, failures,
          "f32768_subfields_are_F2_F8_F32_F32768_only",
          div15 == [1, 3, 5, 15]
          and all(crit15[str(d)] == (15 % d == 0) for d in range(1, 16))
          and 15 % 3 == 0 and 15 % 5 == 0
          and 15 % 2 != 0 and 15 % 4 != 0 and 15 % 6 != 0 and 15 % 7 != 0,
          subfields15)

    info["f32768"] = {
        "q": Q15, "degree_over_F2": 15, "q_squared_plus_1": BASE15,
        "n_classes": len(part15), "sizes": sizes15, "partition": part15,
        "point_histogram": {str(k): v for k, v in
                            sorted(point_hist15.items())},
        "line_histogram": {str(k): v for k, v in
                           sorted(line_hist15.items())},
        "t15_values": t15_values,
        "orbits_with_27_lines": orbits27_15,
        "rows_checked": len(pred15),
        "all_rows_match_claim": all(
            by_rep15[r][0] == pred15[r] for r in reps),
        "recomputed_rows": [pred15[r] for r in reps],
        "closure": {
            "n_components": len(closure15),
            "component_sizes": sorted((len(g) for g in closure15),
                                      reverse=True),
            "components": closure15,
            "matches_claim": closure15 == claimed_components15,
            "every_component_inside_one_f32768_class": not inside15,
            "each_f32768_class_union_of_components": union_ok15,
            "n_components_per_f32768_class": ncomp15,
            "f8_groups": len(f8_groups), "f32_groups": len(f32_groups),
            "f8_groups_inside_one_g3_class": not f8_inside_g3,
            "f32_groups_inside_one_g5_class": not f32_inside_g5,
        },
        "bounds": {"lower": len(part15), "upper": len(closure15),
                   "claimed": b15},
        "subfields": subfields15,
    }

    # ---------------------------------------------------------- F65536 rows
    pred16 = {}
    bad_line16 = []
    for rep in reps:
        cl = cls_f2[rep]
        ct_g = tuple(sorted(pc[cl]["cycle_type_27"], reverse=True))
        c16 = direct[16][cl]
        t16 = trace_k[16][cl]
        nl16 = line_formula_16(ct_g)
        fx16 = fixed_lines_for_power(ct_g, 16)
        lit16 = ctype_k[16][cl].count(1)
        cls16 = pc[c16]["cycle_type_27"].count(1)
        if not (nl16 == fx16 == lit16 == cls16):
            bad_line16.append({"rep": rep, "formula": nl16,
                               "fixed_from_ct": fx16, "literal": lit16,
                               "class_c1": cls16})
        pred16[rep] = {
            "rep": rep, "class_f2": cl, "class_f65536": c16,
            "t16": t16, "n_points_f65536": BASE16 + Q16 * t16,
            "n_lines_f65536": nl16,
        }
    check(checks, failures,
          "f65536_line_formula_equals_literal_fixed_points_and_C1_all36",
          not bad_line16, bad_line16[:10])

    by_rep16 = compare_rows(g16_geo["rows"], pred16, "f65536_rows")

    part16 = partition_of(
        {r: pred16[r]["class_f65536"] for r in reps}, reps)
    sizes16 = {c: len(v) for c, v in part16.items()}
    claimed16 = g16_geo["f65536_frobenius_classes"]
    claimed_part16 = {c: sorted(int(x) for x in v)
                      for c, v in claimed16["class_to_reps"].items()}
    check(checks, failures, "f65536_frobenius_partition_matches_claim",
          part16 == claimed_part16
          and sizes16 == {k: int(v) for k, v in claimed16["sizes"].items()}
          and claimed16["n"] == len(part16),
          {"ours_sizes": sizes16, "claimed_sizes": claimed16["sizes"]})
    check(checks, failures,
          "f65536_six_frobenius_classes_with_claimed_sizes",
          len(part16) == 6 and sizes16 == EXPECTED_SIZES_16, sizes16)

    point_hist16 = dict(Counter(pred16[r]["n_points_f65536"] for r in reps))
    line_hist16 = dict(Counter(pred16[r]["n_lines_f65536"] for r in reps))
    check(checks, failures,
          "f65536_point_histogram_matches_claim_and_expected",
          point_hist16
          == {int(k): int(v) for k, v in
              g16_geo["point_count_histogram"].items()}
          == EXPECTED_POINT_HIST_16,
          {"ours": point_hist16})
    check(checks, failures,
          "f65536_line_histogram_matches_claim_and_expected",
          line_hist16
          == {int(k): int(v) for k, v in
              g16_geo["line_count_histogram"].items()}
          == EXPECTED_LINE_HIST_16,
          {"ours": line_hist16})

    t16_values = sorted(set(pred16[r]["t16"] for r in reps))
    orbits27_16 = sorted(r for r in reps
                         if pred16[r]["n_lines_f65536"] == 27)
    check(checks, failures, "f65536_t16_values_expected",
          t16_values == EXPECTED_T16, t16_values)

    # ------------- F16 closure for F65536
    f16_groups = [sorted(int(x) for x in c)
                  for c in f16["isomorphism_classes"]]
    check(checks, failures, "f16_isomorphism_22_classes_partition_36_reps",
          len(f16_groups) == 22
          and f16["n_f16_isomorphism_classes"] == 22
          and f16["n_f2_orbits"] == 36
          and groups_partition(f16_groups, reps),
          {"n_groups": len(f16_groups)})
    f16_inside_g4 = [grp for grp in f16_groups
                     if len({direct[4][cls_f2[r]] for r in grp}) != 1]
    check(checks, failures,
          "f16_groups_each_inside_one_g4_frobenius_class",
          not f16_inside_g4, f16_inside_g4[:5])

    closure16 = union_closure(f16_groups, reps)
    claimed_closure16 = g16_geo["isomorphism_closure"]
    claimed_components16 = normalize_components(
        claimed_closure16["components"])
    check(checks, failures,
          "f16_closure_22_components_equals_claimed_components",
          len(closure16) == 22
          and closure16 == claimed_components16
          and claimed_closure16["n_components"] == 22,
          {"ours_n": len(closure16),
           "claimed_n": claimed_closure16["n_components"],
           "exact_list_equal": closure16 == claimed_components16})
    check(checks, failures,
          "each_f16_group_and_component_union_closure_components",
          all(is_union_of(grp, closure16) for grp in f16_groups)
          and all(is_union_of(comp, f16_groups) for comp in closure16))

    inside16 = [list(grp) for grp in closure16
                if len({pred16[r]["class_f65536"] for r in grp}) != 1]
    check(checks, failures,
          "every_f16_closure_component_inside_one_f65536_frob_class",
          not inside16 and claimed_closure16
          ["each_component_inside_one_f65536_frobenius_class"] is True,
          inside16[:5])
    comps_by_class16 = defaultdict(list)
    for grp in closure16:
        comps_by_class16[pred16[grp[0]]["class_f65536"]].append(grp)
    union_ok16 = (set(comps_by_class16) == set(part16)
                  and all(sorted(x for grp in comps_by_class16[c] for x in grp)
                          == part16[c] for c in part16))
    check(checks, failures,
          "each_f65536_frob_class_is_union_of_f16_closure_components",
          union_ok16)
    ncomp16 = {c: len(v) for c, v in sorted(
        comps_by_class16.items(), key=lambda kv: int(kv[0][1:]))}

    # F4 subset F16: F4-isomorphism closure (25) must refine the F16 partition
    f4_groups = [sorted(int(x) for x in c["members"])
                 for c in f4["f4_isomorphism_classes"]]
    f4_closure = union_closure(f4_groups, reps)
    check(checks, failures,
          "f4_closure_25_refines_f16_22_partition (F4 subset F16)",
          len(f4_groups) == 25
          and f4["n_f4_isomorphism_classes"] == 25
          and groups_partition(f4_groups, reps)
          and len(f4_closure) == 25
          and all(is_union_of(grp, f4_closure) for grp in f16_groups),
          {"n_f4_groups": len(f4_groups), "n_f4_closure": len(f4_closure)})

    expected_summary16 = {
        "t16_values": t16_values,
        "min_points": min(pred16[r]["n_points_f65536"] for r in reps),
        "max_points": max(pred16[r]["n_points_f65536"] for r in reps),
        "n_orbits_with_27_f65536_lines": len(orbits27_16),
        "orbits_with_27_f65536_lines": orbits27_16,
        "lower_bound_f65536_classes": len(part16),
        "upper_bound_f65536_classes": len(closure16),
        "partition_equals_f256": True,
    }
    check(checks, failures,
          "f65536_summary_block_exactly_equals_recomputation",
          g16_geo["summary"] == expected_summary16,
          {"claimed": g16_geo["summary"], "ours": expected_summary16})
    check(checks, failures,
          "f65536_27_line_orbits_expected_and_exactly_C1_reps",
          orbits27_16 == EXPECTED_ORBITS_27_16
          == sorted(r for r in reps
                    if pred16[r]["class_f65536"] == "C1"),
          orbits27_16)

    b16 = g16_geo["bounds_f65536_classes"]
    stmt16 = ("6 <= N_F65536 <= 22 (F65536-Frobenius classes; "
              "F16 closure 22)")
    check(checks, failures,
          "f65536_bounds_6_le_N_le_22_match_recomputed_lower_upper",
          b16 == {"lower": len(part16), "upper": len(closure16),
                  "statement": stmt16}
          and b16["lower"] == 6 and b16["upper"] == 22
          and b16["lower"] <= b16["upper"] <= len(reps)
          and g16_geo["summary"]["lower_bound_f65536_classes"] == b16["lower"]
          and g16_geo["summary"]["upper_bound_f65536_classes"] == b16["upper"],
          {"lower": len(part16), "upper": len(closure16), "claimed": b16})
    check(checks, failures, "f65536_claim_checks_block_all_true",
          g16_geo["checks"] == {
              "all_36_rows": True,
              "six_f65536_frobenius_classes": True,
              "f16_closure_22_components_inside_frobenius_classes": True,
              "partition_equals_f256": True}
          and g16_geo["q_from"] == 2 and g16_geo["q_to"] == 65536
          and g16_geo["n_f2_orbits"] == 36,
          g16_geo["checks"])

    div16 = [d for d in range(1, 17) if 16 % d == 0]
    crit16 = {str(d): ((2 ** 16 - 1) % (2 ** d - 1) == 0)
              for d in range(1, 17)}
    subfields16 = {
        "degree": 16,
        "divisors_of_16": div16,
        "contained_fields": ["F%d" % (2 ** d) for d in div16],
        "F4_subset": 16 % 2 == 0,
        "F16_subset": 16 % 4 == 0,
        "F256_subset": 16 % 8 == 0,
        "F8_subset": 16 % 3 == 0,
        "divisibility_criterion": crit16,
    }
    check(checks, failures,
          "f65536_subfields_are_F2_F4_F16_F256_F65536_only",
          div16 == [1, 2, 4, 8, 16]
          and all(crit16[str(d)] == (16 % d == 0) for d in range(1, 17))
          and 16 % 2 == 0 and 16 % 4 == 0 and 16 % 8 == 0
          and 16 % 3 != 0 and 16 % 5 != 0 and 16 % 6 != 0
          and 16 % 7 != 0,
          subfields16)

    # ------------- F65536 partition equals F256 partition and class map
    f256_part = {c: sorted(int(x) for x in v)
                 for c, v in
                 f256_geo["f256_frobenius_classes"]["class_to_reps"].items()}
    f256_rows = {int(r["rep"]): r for r in f256_geo["rows"]}
    f256_map = {r: f256_rows[r]["class_f256"] for r in reps}
    g8_part = partition_of({r: direct[8][cls_f2[r]] for r in reps}, reps)
    g16_part = partition_of({r: direct[16][cls_f2[r]] for r in reps}, reps)
    check(checks, failures,
          "f65536_partition_equals_stored_f256_partition",
          part16 == f256_part
          and f256_geo["f256_frobenius_classes"]["n"] == len(part16)
          and len(part16) == 6,
          {"equal": part16 == f256_part})
    check(checks, failures,
          "f65536_and_f256_class_maps_identical_all36_and_equal_literal_g8_g16",
          all(f256_map[r] == pred16[r]["class_f65536"]
              == pred16[r]["class_f65536"]
              == direct[16][cls_f2[r]]
              == direct[8][cls_f2[r]] for r in reps)
          and g8_part == g16_part == part16 == f256_part,
          {"map_differences": [r for r in reps
                               if f256_map[r] != pred16[r]["class_f65536"]]})
    check(checks, failures,
          "claim_flags_partition_equals_f256_true",
          g16_geo["summary"]["partition_equals_f256"] is True
          and g16_geo["checks"]["partition_equals_f256"] is True)

    info["f65536"] = {
        "q": Q16, "degree_over_F2": 16, "q_squared_plus_1": BASE16,
        "n_classes": len(part16), "sizes": sizes16, "partition": part16,
        "point_histogram": {str(k): v for k, v in
                            sorted(point_hist16.items())},
        "line_histogram": {str(k): v for k, v in
                           sorted(line_hist16.items())},
        "t16_values": t16_values,
        "orbits_with_27_lines": orbits27_16,
        "rows_checked": len(pred16),
        "all_rows_match_claim": all(
            by_rep16[r][0] == pred16[r] for r in reps),
        "recomputed_rows": [pred16[r] for r in reps],
        "closure": {
            "n_components": len(closure16),
            "component_sizes": sorted((len(g) for g in closure16),
                                      reverse=True),
            "components": closure16,
            "matches_claim": closure16 == claimed_components16,
            "every_component_inside_one_f65536_class": not inside16,
            "each_f65536_class_union_of_components": union_ok16,
            "n_components_per_f65536_class": ncomp16,
            "f16_groups": len(f16_groups),
            "f16_groups_inside_one_g4_class": not f16_inside_g4,
            "f4_closure_refines_f16_partition": (
                len(f4_closure) == 25
                and all(is_union_of(grp, f4_closure)
                        for grp in f16_groups)),
        },
        "bounds": {"lower": len(part16), "upper": len(closure16),
                   "claimed": b16},
        "subfields": subfields16,
    }
    info["partition_equals_f256"] = {
        "partitions_equal": part16 == f256_part,
        "class_maps_identical_all36": all(
            f256_map[r] == pred16[r]["class_f65536"] for r in reps),
        "class_map_equals_literal_g8": all(
            f256_map[r] == direct[8][cls_f2[r]] for r in reps),
        "class_map_equals_literal_g16": all(
            f256_map[r] == direct[16][cls_f2[r]] for r in reps),
        "f256_sizes": f256_geo["f256_frobenius_classes"]["sizes"],
    }

    # ----------------------------------------------------- small-q sanity
    MONO = list(census.MONO)

    def eval_f2(cs, x):
        val = 0
        for c, (a, b, cc, d) in zip(cs, MONO):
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
    f2_bad = []
    for rep in reps:
        cnt = sum(1 for x in range(1, 16)
                  if eval_f2(coeffs[rep], x) == 0)
        f2_counts[rep] = cnt
        t1 = trace_k[1][cls_f2[rep]]
        if cnt != 5 + 2 * t1:
            f2_bad.append({"rep": rep, "count": cnt,
                           "5_plus_2_t1": 5 + 2 * t1})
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
            exp_lines = fixed_lines_for_power(ct, k)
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
              "q%d_stored_direct_points_lines_class_match_literal_g%d"
              % (q, k), ok, mism[:6])
        small_q[str(q)] = {
            "source": "stored direct counts in " + fname,
            "k": k, "rows_checked": len(reps),
            "all_36_match": ok,
        }
    info["small_q"] = small_q

    # ------------------------------------------------------------ verdict
    agreement = not failures
    flaws = [
        "SCOPE of N_Fq: the bounds 10 <= N_F32768 <= 29 and "
        "6 <= N_F65536 <= 22 concern the Fq-isomorphism classes among the 36 "
        "base-changed F2 forms only (the scope used in K2955/K2956 and earlier "
        "rounds), not a census of all smooth cubic surfaces over F32768 or "
        "F65536. If N_Fq were read globally, these bounds would not be proved "
        "by this data.",
        "Point counts at F32768 and F65536 are formula-based: "
        "#X(Fq)=q^2+1+q*Tr(Frob_q | NS) and #lines(Fq)=#Fix(Frob_q on the 27 "
        "lines); no direct ~1.07e9 / ~4.29e9 point enumeration was done. The "
        "formula machinery is checked at q=2 by direct evaluation over PG(3,2) "
        "and against stored direct counts at q=4,8,16,32,64,128,256.",
        "The F8 (30 classes), F32 (35 classes) and F16 (22 classes) "
        "isomorphism partitions are taken from the stored prior-round JSONs; "
        "the individual isomorphisms are not re-proved here. The upper bounds "
        "are therefore conditional on those partitions. Consistency checks "
        "passed: each F8/F32/F16 group lies in one g^3/g^5/g^4 Frobenius class "
        "and the F4 closure refines the F16 partition.",
        "F32768: the k=7 branch is valid because the only class with "
        "15 mod order = 7 is C20 of order 8, and literal g^7 lies in class C20 "
        "(in fact g^7 lies in the same class for all 25 classes, verified for "
        "all 51840 elements). It is a special class-map fact, not a generic "
        "exponent simplification. The stored power map covers only k=1..6; "
        "g^7, g^8, g^15, g^16 were all recomputed literally here.",
        "F32768 line formula c1+3c3+5c5 omits c15 because no element of W(E6) "
        "(class orders {1,2,3,4,5,6,8,9,10,12}; cycle lengths {1,2,3,4,5,6,8,"
        "9,10,12}) has order divisible by 15. Note |W(E6)|=51840 IS divisible "
        "by 15, so this is an observed class-order fact, not a group-order "
        "argument. Verified literally on all 51840 elements' g^15 cycle types "
        "and all 36 reps.",
        "F65536 line formula includes c16 but no 16-cycles occur in W(E6) "
        "cycle lengths; verified literally for all 51840 elements' g^16 cycle "
        "types. Also c3,c5,c6,c9,c10,c12 terms are absent because those lengths "
        "do not divide 16.",
        "F65536 partition equals F256 not merely at partition level: the class "
        "map cls16 equals cls8 (g^16 and g^8 lie in the same class) for all 25 "
        "classes and all 36 reps. This is a class-map coincidence specific to "
        "the occurring classes, verified literally, not a generic field fact.",
        "F65536 upper bound 22 uses the F16-isomorphism closure. F256 is also "
        "a subfield of F65536 (8|16) and F256-isomorphism classes were not "
        "computed; if they were, the upper bound might be tighter than 22. "
        "The bound 22 itself remains valid. Similarly F4 closure 25 is weaker "
        "and is refined by F16 closure.",
        "F32768 upper bound 29 is the closure of F8- and F32-isomorphism "
        "classes (both subfields; the only proper subfields other than F2). "
        "The upper bound is a genuine upper bound if those isomorphisms "
        "persist (they do: an isomorphism over a subfield is an isomorphism "
        "over the extension) and if transitive closure is taken over "
        "isomorphisms over F32768 (it is). New F32768-isomorphisms not defined "
        "over F8 or F32 could only lower the true count, so 29 need not be "
        "tight. Likewise 10 is only a lower bound from Frobenius classes.",
        "The lower bounds (10 and 6) use only the number of distinct Frobenius "
        "classes among the 36 reps: distinct Frobenius classes cannot be "
        "isomorphic over Fq. No claim of equality with the upper bound is made.",
        "The F2 orbit-to-class assignment (36 reps -> 18 F2 classes) and the "
        "F2 isomorphism classes are prior-round inputs (K2950); they are not "
        "independently re-derived here. The q=2 direct point counts match the "
        "class traces for all 36 reps, a consistency check on that input.",
    ]

    out = {
        "verifier": "verify_f32768_f65536_geometry.py",
        "targets": ["output/f32768_base_change_geometry.json",
                    "output/f65536_base_change_geometry.json"],
        "claim": "F_32768 (degree 15): literal g^15 class map via 15 mod "
                 "order (k=7 only C20, g^7~g), 10 Frob classes, 27-line "
                 "orbits [66912,67195,69936,73248], F8/F32 closure 29, "
                 "10<=N<=29. F_65536 (degree 16): literal g^16 = "
                 "power[2](power[2](power[4](class))), 6 Frob classes equal "
                 "to F256 partition, F16 closure 22, 6<=N<=22.",
        "verdict": "agreement" if agreement else "discrepancies",
        "agreement": agreement,
        "n_checks": len(checks),
        "n_failed": len(failures),
        "checks": checks,
        "failures": failures,
        "fields": {
            "F32768": {"q": Q15, "degree_over_F2": 15,
                       "q_squared_plus_1": BASE15},
            "F65536": {"q": Q16, "degree_over_F2": 16,
                       "q_squared_plus_1": BASE16},
        },
        "group": {
            "order": len(group),
            "class_count": len(labels),
            "class_sizes_match_field_spectrum": ours_sizes == claimed_sizes,
            "unmatched_elements": unmatched,
            "element_class_size_by_label": ours_sizes,
            "class_orders": {c: pc[c]["order"] for c in labels},
            "cycle_lengths": cycle_lengths,
            "literal_powers_computed_for_all_51840_elements":
                [1, 2, 3, 4, 5, 6, 7, 8, 15, 16],
        },
        "frobenius": info["frobenius"],
        "f32768_partition": info["f32768"],
        "f65536_partition": info["f65536"],
        "partition_equals_f256": info["partition_equals_f256"],
        "small_q": info["small_q"],
        "inputs_sha256": {name: sha256_file(name)
                          for name in sorted(set(INPUT_FILES))},
        "flaws_considered": flaws,
    }
    with open(os.path.join(OUT, "verify_f32768_f65536_geometry.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")

    print("checks: %d, failed: %d" % (len(checks), len(failures)))
    for f in failures:
        print("FAIL:", f["check"], str(f["detail"])[:500])
    print("F32768 classes:", sizes15, "t15:", t15_values)
    print("  point hist:", point_hist15)
    print("  line hist:", line_hist15, "27-orbits:", orbits27_15)
    print("  closure:", len(closure15), "components per class:", ncomp15)
    print("F65536 classes:", sizes16, "t16:", t16_values)
    print("  point hist:", point_hist16)
    print("  line hist:", line_hist16, "27-orbits:", orbits27_16)
    print("  closure:", len(closure16), "components per class:", ncomp16)
    print("  partition == F256:", part16 == f256_part,
          " maps identical:", all(
              f256_map[r] == pred16[r]["class_f65536"] for r in reps))
    print("verdict:", out["verdict"])
    return 0 if agreement else 1


if __name__ == "__main__":
    sys.exit(main())
