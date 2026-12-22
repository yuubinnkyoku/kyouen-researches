"""Independent verification of Round-29: F524288 and F1048576 base changes.

Checks output/f524288_base_change_geometry.json,
output/f1048576_base_change_geometry.json and the extended
output/tower_summary.json (20 rows) without importing
f524288_f1048576_census.py or tower_summary.py.

The verifier:
  1. Enumerates W(E6) from e6.generators()/e6.enumerate_group (51840 elements)
     and labels every element by (order, 27-cycle type, trace) from
     field_spectrum.json.
  2. Computes literal g^19 and g^20 (plus g^1..g^10, g^16) for all 51840
     elements using several addition chains and a naive repeated composition.
     Verifies on all 25 classes: 19 mod order in {0,1,3,4,7,9}, 20 mod order in
     {0,2,4,8}, g^19 ~ g (identity map), class(g^19)=class(g^9) on order-10
     classes via power[3]^2, class(g^20)=power[2][class(g^10)] with
     class(g^10)=power[2][power[5][c]], plus literal traces/cycle types.
  3. Rebuilds all 36 rows for both fields and compares every row, partition,
     point/line histogram, t-value set, 27-line orbit list, summary, bounds
     and checks block against the stored JSONs and the Round-29 constants.
  4. Verifies the F524288 partition equals the F128 partition (and per-rep
     class/t7), and recomputes the F1024- and F16-isomorphism closure for
     F1048576 (24 and 22 groups -> 21 components), checking each component
     lies inside one Frobenius class and each class is a union of components.
  5. Verifies the 20-row tower_summary.json: every row rebuilt from per-field
     rows, exact counts, bounds, Frobenius counts, 27-line counts, t-values,
     point ranges, same_partition_groups (including F524288 with F128), and
     the new q=524288 / q=1048576 rows.
  6. Small-q sanity: direct evaluation at all 15 points of PG(3,2), plus the
     stored q=4..1024 geometry rows checked against literal g^k.

Writes only output/verify_f524288_f1048576_geometry.json.
Run with:  uv run --locked python verify_f524288_f1048576_geometry.py
"""
import hashlib
import json
import os
import sys
import time
from collections import Counter, defaultdict
from math import gcd

HERE = os.path.dirname(os.path.abspath(__file__))
for _path in (HERE, os.path.join(os.path.dirname(HERE),
                                 "w3q-e6-trace-set-20261217")):
    if _path not in sys.path:
        sys.path.insert(0, _path)
import e6  # noqa: E402

OUT = os.path.join(HERE, "output")
Q19 = 524288           # 2^19
Q20 = 1048576          # 2^20
BASE19 = Q19 * Q19 + 1
BASE20 = Q20 * Q20 + 1

# Round-29 claimed constants, hard-coded so a changed JSON cannot move them.
EXPECTED_SIZES_19 = {
    "C6": 1, "C7": 3, "C8": 2, "C11": 1, "C12": 1, "C13": 4,
    "C14": 2, "C15": 2, "C16": 1, "C17": 1, "C18": 2, "C19": 1,
    "C20": 6, "C21": 1, "C22": 2, "C23": 2, "C24": 2, "C25": 2,
}
EXPECTED_POINT_HIST_19 = {
    274876858369: 1, 274877382657: 3, 274877906945: 8,
    274878431233: 11, 274878955521: 9, 274879479809: 2,
    274880004097: 1, 274880528385: 1,
}
EXPECTED_LINE_HIST_19 = {0: 14, 1: 11, 2: 2, 3: 5, 5: 2, 9: 1, 15: 1}
EXPECTED_T19 = [-2, -1, 0, 1, 2, 3, 4, 5]

EXPECTED_SIZES_20 = {"C1": 9, "C3": 6, "C6": 9, "C9": 4, "C11": 6,
                     "C14": 2}
EXPECTED_POINT_HIST_20 = {
    1099509530625: 6, 1099510579201: 6, 1099512676353: 6,
    1099515822081: 9, 1099518967809: 9,
}
EXPECTED_LINE_HIST_20 = {0: 12, 3: 6, 9: 9, 27: 9}
EXPECTED_T20 = [-2, -1, 1, 4, 7]
EXPECTED_ORBITS_27_20 = [66880, 66881, 66882, 66891, 67920, 69936,
                         70162, 73248, 73250]

QS = [2, 4, 8, 16, 32, 64, 128, 256, 512, 1024, 2048, 4096, 8192,
      16384, 32768, 65536, 131072, 262144, 524288, 1048576]
EXPECTED_NFROB = [18, 10, 12, 7, 17, 6, 18, 6, 11, 9, 18, 4, 18, 10,
                  10, 6, 18, 5, 18, 6]
EXPECTED_N27 = [0, 2, 2, 5, 2, 15, 0, 11, 4, 6, 0, 24, 0, 2, 4, 11,
                0, 17, 0, 9]
EXPECTED_GROUPS = [[2, 128, 2048, 8192, 131072, 524288],
                   [4, 16384], [256, 65536]]
ISO_EXACT = {2: 36, 4: 25, 8: 30, 16: 22, 32: 35, 64: 21}
UPPER_EXPECT = {
    128: 36, 256: 22, 512: 30, 1024: 24, 2048: 36, 4096: 19, 8192: 36,
    16384: 25, 32768: 29, 65536: 22, 131072: 36, 262144: 21,
    524288: 36, 1048576: 21,
}

INPUT_FILES = [
    "f524288_base_change_geometry.json",
    "f1048576_base_change_geometry.json",
    "tower_summary.json",
    "f2_isomorphism_classes.json",
    "field_spectrum.json",
    "class_power_map.json",
    "f128_base_change_geometry.json",
    "f1024_base_change_geometry.json",
    "f16_isomorphism_classes_final.json",
    "q2_geometric_fingerprints.json",
] + ["f%d_base_change_geometry.json" % q for q in QS if q >= 4]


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


def partition_of(mapping):
    by = defaultdict(list)
    for rep, lab in mapping.items():
        by[lab].append(rep)
    return {lab: sorted(v) for lab, v in by.items()}


def normalize_groups(groups):
    return sorted((sorted(int(x) for x in g) for g in groups),
                  key=lambda v: (-len(v), v))


def union_closure(groups, reps):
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
    return normalize_groups(byroot.values())


def groups_partition(groups, reps):
    flat = [x for grp in groups for x in grp]
    return (len(groups) > 0 and all(groups)
            and len(flat) == len(reps) and len(set(flat)) == len(flat)
            and sorted(flat) == sorted(reps))


def contained_in_one(groups, components):
    return all(any(set(g) <= set(c) for c in components) for g in groups)


def is_union_of(group, groups):
    s = sorted(group)
    parts = [g for g in groups if set(g) & set(s)]
    return sorted(x for g in parts for x in g) == s


def is_prime(n):
    return n >= 2 and all(n % d != 0 for d in range(2, int(n ** 0.5) + 1))


def main():
    t_start = time.time()
    checks = {}
    failures = []
    info = {}
    inputs = {}
    for name in dict.fromkeys(INPUT_FILES):
        inputs[name] = load_json(name)
    info["input_sha256"] = {
        name: sha256_file(name) for name in dict.fromkeys(INPUT_FILES)
    }

    geo19 = inputs["f524288_base_change_geometry.json"]
    geo20 = inputs["f1048576_base_change_geometry.json"]
    tower = inputs["tower_summary.json"]
    f2 = inputs["f2_isomorphism_classes.json"]
    fs = inputs["field_spectrum.json"]
    cpm = inputs["class_power_map.json"]
    f128 = inputs["f128_base_change_geometry.json"]
    f1024 = inputs["f1024_base_change_geometry.json"]
    f16 = inputs["f16_isomorphism_classes_final.json"]
    q2geom = inputs["q2_geometric_fingerprints.json"]

    # --------------------------------------------------- field spectrum
    pc = {r["short_label"]: r for r in fs["per_class"]}
    labels = sorted(pc, key=lambda s: int(s[1:]))
    check(checks, failures, "field_spectrum_labels_C1_to_C25",
          labels == ["C%d" % i for i in range(1, 26)], labels)
    key_to_label = {}
    bad_ct = []
    duplicate_keys = []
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
          "no_19_or_20_cycle_in_any_class_and_group_order_has_no_19",
          19 not in cycle_lengths and 20 not in cycle_lengths
          and all(o % 19 != 0 for o in orders)
          and all(o % 20 != 0 for o in orders)
          and 51840 % 19 != 0 and 51840 % 20 == 0,
          {"orders": orders, "cycle_lengths": cycle_lengths})

    # --------------------------------------- independent W(E6) computation
    group = list(e6.enumerate_group(e6.generators()))
    oracle = e6.TraceOracle()
    ident = e6.identity(27)
    check(checks, failures, "group_order_51840_distinct",
          len(group) == 51840 and len(set(group)) == 51840, len(group))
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

    # ---------------------------------------- literal g^k, all 51840 elements
    POWERS = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 16, 19, 20]
    pow_cls = {k: defaultdict(set) for k in POWERS}
    pow_tr = {k: defaultdict(set) for k in POWERS}
    pow_ct = {k: defaultdict(set) for k in POWERS}
    literal_cycle_lengths = {19: set(), 20: set()}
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
        p10 = e6.compose(p5, p5)
        p16 = e6.compose(p8, p8)
        p19 = e6.compose(p16, p3)
        p20 = e6.compose(p16, p4)
        # independent addition chains / naive repeated composition
        if e6.compose(p10, p9) != p19:
            alt_bad["g19_as_g10_g9"] += 1
        if e6.compose(p9, p9) != e6.compose(p16, p2):
            alt_bad["g18_as_g9sq_vs_g16_g2"] += 1
        if e6.compose(p10, p10) != p20:
            alt_bad["g20_as_g10sq"] += 1
        if e6.compose(p19, p) != p20:
            alt_bad["g20_as_g19_g"] += 1
        naive = p
        n19 = n20 = None
        for k in range(2, 21):
            naive = e6.compose(naive, p)
            if k == 19:
                n19 = naive
            if k == 20:
                n20 = naive
        if n19 != p19:
            alt_bad["g19_naive_repeated"] += 1
        if n20 != p20:
            alt_bad["g20_naive_repeated"] += 1
        if e6.compose(p8, p) != p9:
            alt_bad["g9_as_g8_g"] += 1

        hs = {1: p, 2: p2, 3: p3, 4: p4, 5: p5, 6: p6, 7: p7, 8: p8,
              9: p9, 10: p10, 16: p16, 19: p19, 20: p20}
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
          "g19_computed_three_ways_agree_all_51840 "
          "(g16*g3, g10*g9, naive g^19)",
          alt_bad["g19_as_g10_g9"] == 0
          and alt_bad["g19_naive_repeated"] == 0, dict(alt_bad))
    check(checks, failures,
          "g20_computed_four_ways_agree_all_51840 "
          "(g16*g4, g10^2, g19*g, naive g^20)",
          alt_bad["g20_as_g10sq"] == 0
          and alt_bad["g20_as_g19_g"] == 0
          and alt_bad["g20_naive_repeated"] == 0, dict(alt_bad))
    check(checks, failures,
          "g18_via_g9_squared_equals_g16_g2_all_51840",
          alt_bad["g18_as_g9sq_vs_g16_g2"] == 0, dict(alt_bad))
    check(checks, failures, "g9_via_g8_g_consistent_all_51840",
          alt_bad["g9_as_g8_g"] == 0, dict(alt_bad))
    check(checks, failures, "all_power_classes_identified",
          unmatched_powers == 0, unmatched_powers)
    check(checks, failures,
          "no_19_cycle_in_literal_g19_and_no_20_cycle_in_literal_g20 "
          "across_all_51840",
          19 not in literal_cycle_lengths[19]
          and 20 not in literal_cycle_lengths[20],
          {str(k): sorted(v) for k, v in literal_cycle_lengths.items()})

    constant_ok = all(
        len(pow_cls[k][c]) == 1 and len(pow_tr[k][c]) == 1
        and len(pow_ct[k][c]) == 1
        for k in POWERS for c in labels)
    bad_const = {str(k): {c: [len(pow_cls[k][c]), len(pow_tr[k][c]),
                             len(pow_ct[k][c])] for c in labels
                         if len(pow_cls[k][c]) != 1
                         or len(pow_tr[k][c]) != 1
                         or len(pow_ct[k][c]) != 1}
                 for k in POWERS
                 if any(len(pow_cls[k][c]) != 1 or len(pow_tr[k][c]) != 1
                        or len(pow_ct[k][c]) != 1 for c in labels)}
    check(checks, failures,
          "each_power_class_trace_cycle_type_constant_on_class_all_51840",
          constant_ok, bad_const)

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
    g8_formula = {c: power["2"][power["4"][c]] for c in labels}
    g9_formula = {c: power["3"][power["3"][c]] for c in labels}
    g10_formula = {c: power["2"][power["5"][c]] for c in labels}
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
    check(checks, failures,
          "literal_g10_class_equals_power2_after_power5_all_25",
          all(direct[10][c] == g10_formula[c] for c in labels),
          {c: [direct[10][c], g10_formula[c]] for c in labels
           if direct[10][c] != g10_formula[c]})

    # ------------------------------- residuals 19 and 20 modulo class order
    rem19 = {c: 19 % pc[c]["order"] for c in labels}
    rem20 = {c: 20 % pc[c]["order"] for c in labels}
    check(checks, failures, "19_mod_order_in_0_1_3_4_7_9_for_all_25",
          sorted(set(rem19.values())) == [0, 1, 3, 4, 7, 9],
          sorted(set(rem19.values())))
    check(checks, failures, "20_mod_order_in_0_2_4_8_for_all_25",
          sorted(set(rem20.values())) == [0, 2, 4, 8],
          sorted(set(rem20.values())))
    k7_classes = [c for c in labels if rem19[c] == 7]
    k9_classes = [c for c in labels if rem19[c] == 9]
    check(checks, failures,
          "remainder_7_is_order_12_and_remainder_9_is_order_10",
          sorted(k7_classes) == sorted(
              c for c in labels if pc[c]["order"] == 12)
          and sorted(k9_classes) == sorted(
              c for c in labels if pc[c]["order"] == 10),
          {"k7": k7_classes, "k9": k9_classes})

    cls19_formula = {}
    for c in labels:
        k = rem19[c]
        if k == 0:
            cls19_formula[c] = "C1"
        elif k == 7:
            cls19_formula[c] = c
        elif k == 9:
            cls19_formula[c] = g9_formula[c]
        else:
            cls19_formula[c] = power[str(k)][c]
    check(checks, failures,
          "literal_g19_class_equals_order_power_map_formula_all_25",
          all(direct[19][c] == cls19_formula[c] for c in labels),
          {c: [direct[19][c], cls19_formula[c]] for c in labels
           if direct[19][c] != cls19_formula[c]})
    check(checks, failures,
          "literal_g19_class_equals_original_class_all_25_identity_map",
          all(direct[19][c] == c for c in labels),
          {c: [c, direct[19][c]] for c in labels if direct[19][c] != c})
    check(checks, failures,
          "trace_g19_equals_field_spectrum_trace_of_cls19_all_25",
          all(trace_k[19][c] == pc[direct[19][c]]["trace"]
              for c in labels),
          {c: [trace_k[19][c], pc[direct[19][c]]["trace"]]
           for c in labels
           if trace_k[19][c] != pc[direct[19][c]]["trace"]})
    check(checks, failures,
          "cycle_type_g19_equals_field_spectrum_cycle_type_of_cls19_all_25",
          all(ctype_k[19][c] == tuple(sorted(
              pc[direct[19][c]]["cycle_type_27"], reverse=True))
              for c in labels))

    cls10 = dict(g10_formula)
    cls20_formula = {c: power["2"][cls10[c]] for c in labels}
    cls20_rem = {}
    for c in labels:
        k = rem20[c]
        if k == 0:
            cls20_rem[c] = "C1"
        elif k == 2:
            cls20_rem[c] = power["2"][c]
        elif k == 4:
            cls20_rem[c] = power["2"][power["2"][c]]
        elif k == 8:
            cls20_rem[c] = g8_formula[c]
        else:
            raise AssertionError((c, k))
    check(checks, failures,
          "20_mod_order_remainder_formula_equals_literal_all_25",
          all(direct[20][c] == cls20_rem[c] for c in labels),
          {c: [direct[20][c], cls20_rem[c]] for c in labels
           if direct[20][c] != cls20_rem[c]})
    check(checks, failures,
          "literal_g20_class_equals_power2_after_cls10_all_25",
          all(direct[20][c] == cls20_formula[c] for c in labels),
          {c: [direct[20][c], cls20_formula[c]] for c in labels
           if direct[20][c] != cls20_formula[c]})
    check(checks, failures,
          "trace_g20_equals_field_spectrum_trace_of_cls20_all_25",
          all(trace_k[20][c] == pc[direct[20][c]]["trace"]
              for c in labels),
          {c: [trace_k[20][c], pc[direct[20][c]]["trace"]]
           for c in labels
           if trace_k[20][c] != pc[direct[20][c]]["trace"]})
    check(checks, failures,
          "cycle_type_g20_equals_field_spectrum_cycle_type_of_cls20_all_25",
          all(ctype_k[20][c] == tuple(sorted(
              pc[direct[20][c]]["cycle_type_27"], reverse=True))
              for c in labels))

    info["frobenius"] = {
        "exponents": [19, 20],
        "class_orders": {c: pc[c]["order"] for c in labels},
        "remainder_19_mod_order": rem19,
        "remainder_19_values": sorted(set(rem19.values())),
        "classes_with_remainder_7": k7_classes,
        "classes_with_remainder_9": k9_classes,
        "remainder_20_mod_order": rem20,
        "remainder_20_values": sorted(set(rem20.values())),
        "g7_class_identity_map_all25": all(direct[7][c] == c
                                           for c in labels),
        "g8_formula_equals_literal": all(
            direct[8][c] == g8_formula[c] for c in labels),
        "g9_formula_equals_literal": all(
            direct[9][c] == g9_formula[c] for c in labels),
        "g10_formula_equals_literal": all(
            direct[10][c] == g10_formula[c] for c in labels),
        "cls19_formula_equals_literal_all25": all(
            direct[19][c] == cls19_formula[c] for c in labels),
        "g19_class_identity_map_all25": all(
            direct[19][c] == c for c in labels),
        "cls20_formula_equals_literal_all25": all(
            direct[20][c] == cls20_formula[c] for c in labels),
        "cls19_class_map": direct[19],
        "cls20_class_map": direct[20],
        "cls10_class_map": direct[10],
        "trace_g19_by_class": trace_k[19],
        "trace_g20_by_class": trace_k[20],
        "cycle_type_g19_by_class": {
            c: list(ctype_k[19][c]) for c in labels},
        "cycle_type_g20_by_class": {
            c: list(ctype_k[20][c]) for c in labels},
        "literal_power_agreement": dict(alt_bad),
        "literal_cycle_lengths_g19": sorted(literal_cycle_lengths[19]),
        "literal_cycle_lengths_g20": sorted(literal_cycle_lengths[20]),
    }

    # --------------------------------------------------------- F2 orbits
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

    # ========================================================== F524288
    pred19 = {}
    bad_line19 = []
    for rep in reps:
        cl = cls_f2[rep]
        c19 = direct[19][cl]
        t19 = trace_k[19][cl]
        ct = tuple(sorted(pc[cl]["cycle_type_27"], reverse=True))
        cc = Counter(ct)
        nl19 = cc.get(1, 0) + 19 * cc.get(19, 0)
        lit19 = ctype_k[19][cl].count(1)
        cls_c1 = pc[c19]["cycle_type_27"].count(1)
        if not (nl19 == lit19 == cls_c1):
            bad_line19.append({"rep": rep, "formula": nl19,
                               "literal_fixed": lit19,
                               "class_c1": cls_c1})
        pred19[rep] = {
            "rep": rep, "class_f2": cl, "class_f524288": c19,
            "t19": t19, "n_points_f524288": BASE19 + Q19 * t19,
            "n_lines_f524288": nl19,
        }
    check(checks, failures,
          "f524288_line_formula_c1_equals_literal_fixed_points_and_C1_all36",
          not bad_line19, bad_line19[:10])

    by_rep19 = defaultdict(list)
    for row in geo19["rows"]:
        by_rep19[row.get("rep")].append(row)
    check(checks, failures, "f524288_rows_36_unique_reps_equal_f2_reps",
          len(geo19["rows"]) == 36 and len(by_rep19) == 36
          and sorted(by_rep19) == reps)
    mism19 = [
        {"rep": rep, "claimed": by_rep19.get(rep), "ours": pred19[rep]}
        for rep in reps
        if len(by_rep19.get(rep, [])) != 1
        or by_rep19[rep][0] != pred19[rep]
    ]
    check(checks, failures,
          "f524288_all_36_rows_exactly_match_recomputed_fields",
          not mism19, mism19[:8])

    part19 = partition_of(
        {r: pred19[r]["class_f524288"] for r in reps})
    sizes19 = {c: len(v) for c, v in part19.items()}
    claimed19 = geo19["f524288_frobenius_classes"]
    claimed_part19 = {c: sorted(int(x) for x in v)
                      for c, v in claimed19["class_to_reps"].items()}
    check(checks, failures, "f524288_frobenius_partition_matches_claim",
          part19 == claimed_part19
          and sizes19 == {k: int(v) for k, v in claimed19["sizes"].items()}
          and claimed19["n"] == len(part19),
          {"ours_sizes": sizes19, "claimed_sizes": claimed19["sizes"]})
    check(checks, failures,
          "f524288_eighteen_frobenius_classes_with_claim_sizes",
          len(part19) == 18 and sizes19 == EXPECTED_SIZES_19, sizes19)

    point_hist19 = dict(Counter(pred19[r]["n_points_f524288"]
                                for r in reps))
    line_hist19 = dict(Counter(pred19[r]["n_lines_f524288"]
                               for r in reps))
    claimed_ph19 = {int(k): int(v)
                    for k, v in geo19["point_count_histogram"].items()}
    claimed_lh19 = {int(k): int(v)
                    for k, v in geo19["line_count_histogram"].items()}
    check(checks, failures,
          "f524288_point_histogram_matches_claim_and_expected",
          point_hist19 == claimed_ph19 == EXPECTED_POINT_HIST_19,
          {"ours": point_hist19})
    check(checks, failures,
          "f524288_line_histogram_matches_claim_and_expected",
          line_hist19 == claimed_lh19 == EXPECTED_LINE_HIST_19,
          {"ours": line_hist19})
    t19_values = sorted(set(pred19[r]["t19"] for r in reps))
    orbits27_19 = sorted(r for r in reps
                         if pred19[r]["n_lines_f524288"] == 27)
    check(checks, failures, "f524288_t19_values_expected",
          t19_values == EXPECTED_T19, t19_values)
    check(checks, failures,
          "f524288_no_rep_with_27_lines_and_no_C1_rep",
          orbits27_19 == []
          and all(pred19[r]["class_f524288"] != "C1" for r in reps),
          orbits27_19)
    check(checks, failures,
          "f524288_min_max_points_formula_and_rows",
          min(pred19[r]["n_points_f524288"] for r in reps)
          == Q19 * Q19 + 1 + Q19 * min(t19_values)
          == 274876858369
          and max(pred19[r]["n_points_f524288"] for r in reps)
          == Q19 * Q19 + 1 + Q19 * max(t19_values)
          == 274880528385)

    f128_claimed = f128["f128_frobenius_classes"]
    f128_part = {c: sorted(int(x) for x in v)
                 for c, v in f128_claimed["class_to_reps"].items()}
    f128_rows = {int(r["rep"]): r for r in f128["rows"]}
    f128_map = {r: f128_rows[r]["class_f128"] for r in reps}
    check(checks, failures,
          "f524288_partition_equals_stored_f128_partition",
          part19 == f128_part and f128_claimed["n"] == len(part19)
          and geo19["partition_equals_f128"] is True
          and geo19["checks"]["partition_equals_f128"] is True,
          {"equal": part19 == f128_part,
           "f128_n": f128_claimed["n"]})
    check(checks, failures,
          "f524288_per_rep_class_map_and_t19_equal_f128_class_map_and_t7_all36",
          all(pred19[r]["class_f524288"] == f128_map[r]
              and pred19[r]["t19"] == f128_rows[r]["t7"] for r in reps),
          {"class_differences": [
              r for r in reps if pred19[r]["class_f524288"] != f128_map[r]],
           "t_differences": [
               r for r in reps if pred19[r]["t19"] != f128_rows[r]["t7"]]})

    expected_summary19 = {
        "t19_values": t19_values,
        "min_points": min(pred19[r]["n_points_f524288"] for r in reps),
        "max_points": max(pred19[r]["n_points_f524288"] for r in reps),
        "n_orbits_with_27_f524288_lines": len(orbits27_19),
        "orbits_with_27_f524288_lines": orbits27_19,
        "lower_bound_f524288_classes": len(part19),
        "upper_bound_f524288_classes": 36,
    }
    check(checks, failures,
          "f524288_summary_block_exactly_equals_recomputation",
          geo19["summary"] == expected_summary19,
          {"claimed": geo19["summary"], "ours": expected_summary19})

    b19 = geo19["bounds_f524288_classes"]
    stmt19 = ("18 <= N_F524288 <= 36 (F524288-Frobenius classes; trivial "
              "upper bound \u2014 F524288 has only F2 as subfield of our "
              "fields)")
    check(checks, failures,
          "f524288_bounds_18_le_N_le_36_match_recomputed_lower_upper",
          b19 == {"lower": len(part19), "upper": 36, "statement": stmt19}
          and b19["lower"] == 18 and b19["upper"] == 36
          and b19["lower"] <= b19["upper"] <= len(reps)
          and geo19["summary"]["lower_bound_f524288_classes"] == b19["lower"]
          and geo19["summary"]["upper_bound_f524288_classes"] == b19["upper"],
          {"lower": len(part19), "claimed": b19})
    check(checks, failures, "f524288_claim_checks_block_all_true",
          geo19["checks"] == {
              "all_36_rows": True,
              "eighteen_f524288_frobenius_classes": True,
              "partition_equals_f128": True}
          and geo19["q_from"] == 2 and geo19["q_to"] == Q19
          and geo19["n_f2_orbits"] == 36,
          geo19["checks"])

    info["f524288"] = {
        "q": Q19, "degree_over_F2": 19, "q_squared_plus_1": BASE19,
        "n_classes": len(part19), "sizes": sizes19, "partition": part19,
        "point_histogram": {str(k): v for k, v in sorted(point_hist19.items())},
        "line_histogram": {str(k): v for k, v in sorted(line_hist19.items())},
        "t19_values": t19_values,
        "orbits_with_27_lines": orbits27_19,
        "rows_checked": len(pred19),
        "all_rows_match_claim": not mism19,
        "partition_equals_f128": part19 == f128_part,
        "class_map_equals_f128": all(
            pred19[r]["class_f524288"] == f128_map[r] for r in reps),
        "t19_equals_f128_t7": all(
            pred19[r]["t19"] == f128_rows[r]["t7"] for r in reps),
        "recomputed_rows": [pred19[r] for r in reps],
        "bounds": {"lower": len(part19), "upper": 36, "claimed": b19},
    }

    # ========================================================== F1048576
    pred20 = {}
    bad_line20 = []
    for rep in reps:
        cl = cls_f2[rep]
        c20 = direct[20][cl]
        t20 = trace_k[20][cl]
        ct = tuple(sorted(pc[cl]["cycle_type_27"], reverse=True))
        cc = Counter(ct)
        nl20 = sum(d * cc.get(d, 0) for d in (1, 2, 4, 5, 10, 20))
        lit20 = ctype_k[20][cl].count(1)
        cls_c1 = pc[c20]["cycle_type_27"].count(1)
        if not (nl20 == lit20 == cls_c1):
            bad_line20.append({"rep": rep, "formula": nl20,
                               "literal_fixed": lit20,
                               "class_c1": cls_c1})
        pred20[rep] = {
            "rep": rep, "class_f2": cl, "class_f1048576": c20,
            "t20": t20, "n_points_f1048576": BASE20 + Q20 * t20,
            "n_lines_f1048576": nl20,
        }
    check(checks, failures,
          "f1048576_line_formula_c1_2c2_4c4_5c5_10c10_20c20_equals_literal_all36",
          not bad_line20, bad_line20[:10])

    by_rep20 = defaultdict(list)
    for row in geo20["rows"]:
        by_rep20[row.get("rep")].append(row)
    check(checks, failures, "f1048576_rows_36_unique_reps_equal_f2_reps",
          len(geo20["rows"]) == 36 and len(by_rep20) == 36
          and sorted(by_rep20) == reps)
    mism20 = [
        {"rep": rep, "claimed": by_rep20.get(rep), "ours": pred20[rep]}
        for rep in reps
        if len(by_rep20.get(rep, [])) != 1
        or by_rep20[rep][0] != pred20[rep]
    ]
    check(checks, failures,
          "f1048576_all_36_rows_exactly_match_recomputed_fields",
          not mism20, mism20[:8])

    part20 = partition_of(
        {r: pred20[r]["class_f1048576"] for r in reps})
    sizes20 = {c: len(v) for c, v in part20.items()}
    claimed20 = geo20["f1048576_frobenius_classes"]
    claimed_part20 = {c: sorted(int(x) for x in v)
                      for c, v in claimed20["class_to_reps"].items()}
    check(checks, failures, "f1048576_frobenius_partition_matches_claim",
          part20 == claimed_part20
          and sizes20 == {k: int(v) for k, v in claimed20["sizes"].items()}
          and claimed20["n"] == len(part20),
          {"ours_sizes": sizes20, "claimed_sizes": claimed20["sizes"]})
    check(checks, failures,
          "f1048576_six_frobenius_classes_with_claim_sizes",
          len(part20) == 6 and sizes20 == EXPECTED_SIZES_20, sizes20)

    point_hist20 = dict(Counter(pred20[r]["n_points_f1048576"]
                                for r in reps))
    line_hist20 = dict(Counter(pred20[r]["n_lines_f1048576"]
                               for r in reps))
    claimed_ph20 = {int(k): int(v)
                    for k, v in geo20["point_count_histogram"].items()}
    claimed_lh20 = {int(k): int(v)
                    for k, v in geo20["line_count_histogram"].items()}
    check(checks, failures,
          "f1048576_point_histogram_matches_claim_and_expected",
          point_hist20 == claimed_ph20 == EXPECTED_POINT_HIST_20,
          {"ours": point_hist20})
    check(checks, failures,
          "f1048576_line_histogram_matches_claim_and_expected",
          line_hist20 == claimed_lh20 == EXPECTED_LINE_HIST_20,
          {"ours": line_hist20})
    t20_values = sorted(set(pred20[r]["t20"] for r in reps))
    orbits27_20 = sorted(r for r in reps
                         if pred20[r]["n_lines_f1048576"] == 27)
    check(checks, failures, "f1048576_t20_values_expected",
          t20_values == EXPECTED_T20, t20_values)
    check(checks, failures,
          "f1048576_27_line_orbit_list_matches_claim_and_equals_C1_reps",
          orbits27_20 == EXPECTED_ORBITS_27_20
          == [int(x) for x in geo20["summary"]
              ["orbits_with_27_f1048576_lines"]]
          == sorted(r for r in reps
                    if pred20[r]["class_f1048576"] == "C1"),
          orbits27_20)
    check(checks, failures,
          "f1048576_min_max_points_formula_and_rows",
          min(pred20[r]["n_points_f1048576"] for r in reps)
          == Q20 * Q20 + 1 + Q20 * min(t20_values)
          == 1099509530625
          and max(pred20[r]["n_points_f1048576"] for r in reps)
          == Q20 * Q20 + 1 + Q20 * max(t20_values)
          == 1099518967809)

    # ------------- F1024 / F16 closure (24 and 22 groups -> 21 components)
    f1024_groups = normalize_groups(f1024["isomorphism_closure"]["components"])
    f16_groups = normalize_groups(
        c["members"] if isinstance(c, dict) else c
        for c in f16["isomorphism_classes"])
    check(checks, failures,
          "f1024_closure_24_components_partition_36_reps",
          len(f1024_groups) == 24
          and f1024["isomorphism_closure"]["n_components"] == 24
          and groups_partition(f1024_groups, reps),
          {"n_groups": len(f1024_groups)})
    check(checks, failures,
          "f16_isomorphism_22_classes_partition_36_reps",
          len(f16_groups) == 22
          and f16["n_f16_isomorphism_classes"] == 22
          and groups_partition(f16_groups, reps),
          {"n_groups": len(f16_groups)})

    closure_1024_alone = union_closure(f1024_groups, reps)
    closure_16_alone = union_closure(f16_groups, reps)
    closure_1024_16 = union_closure(f1024_groups + f16_groups, reps)
    closure_16_1024 = union_closure(f16_groups + f1024_groups, reps)
    claimed_closure = geo20["isomorphism_closure"]
    claimed_components = normalize_groups(claimed_closure["components"])
    check(checks, failures,
          "individual_closures_are_24_and_22_and_order_independent_21",
          len(closure_1024_alone) == 24
          and len(closure_16_alone) == 22
          and len(closure_1024_16) == 21
          and closure_1024_16 == closure_16_1024,
          {"f1024": len(closure_1024_alone),
           "f16": len(closure_16_alone),
           "both": len(closure_1024_16)})
    check(checks, failures,
          "f1024_f16_closure_21_equals_claimed_components_and_n",
          len(closure_1024_16) == 21
          and closure_1024_16 == claimed_components
          and claimed_closure["n_components"] == 21,
          {"ours_n": len(closure_1024_16),
           "claimed_n": claimed_closure["n_components"],
           "exact_list_equal": closure_1024_16 == claimed_components})
    check(checks, failures,
          "closure_components_form_partition_of_36_reps",
          groups_partition(closure_1024_16, reps))
    check(checks, failures,
          "each_f1024_and_each_f16_group_is_subset_of_one_closure_component",
          contained_in_one(f1024_groups, closure_1024_16)
          and contained_in_one(f16_groups, closure_1024_16))
    check(checks, failures,
          "each_closure_component_is_union_of_f1024_and_of_f16_groups",
          all(is_union_of(comp, f1024_groups)
              and is_union_of(comp, f16_groups)
              for comp in closure_1024_16))

    inside20 = [list(grp) for grp in closure_1024_16
                if len({pred20[r]["class_f1048576"] for r in grp}) != 1]
    check(checks, failures,
          "every_closure_component_inside_one_f1048576_frob_class",
          not inside20
          and claimed_closure[
              "each_component_inside_one_f1048576_frobenius_class"] is True,
          inside20[:5])
    comps_by_class20 = defaultdict(list)
    for grp in closure_1024_16:
        comps_by_class20[pred20[grp[0]]["class_f1048576"]].append(grp)
    union_ok20 = (set(comps_by_class20) == set(part20)
                  and all(sorted(x for grp in comps_by_class20[c]
                                 for x in grp) == part20[c]
                          for c in part20))
    check(checks, failures,
          "each_f1048576_frob_class_is_union_of_closure_components",
          union_ok20)
    ncomp20 = {c: len(v) for c, v in sorted(
        comps_by_class20.items(), key=lambda kv: int(kv[0][1:]))}
    check(checks, failures,
          "closure_21_refines_frob_partition_6_and_every_class_has_component",
          len(closure_1024_16) == 21 and len(part20) == 6
          and all(comps_by_class20.get(c) for c in part20),
          ncomp20)

    # F1024-isomorphisms live over a subfield (10|20); F16 ones too (4|20).
    part10 = partition_of(
        {r: direct[10][cls_f2[r]] for r in reps})
    part4 = partition_of(
        {r: direct[4][cls_f2[r]] for r in reps})
    inside10 = [list(grp) for grp in f1024_groups
                if len({direct[10][cls_f2[r]] for r in grp}) != 1]
    inside4 = [list(grp) for grp in f16_groups
               if len({direct[4][cls_f2[r]] for r in grp}) != 1]
    check(checks, failures,
          "f1024_components_inside_one_g10_class_and_f16_groups_inside_one_g4_class",
          not inside10 and not inside4
          and contained_in_one(f1024_groups, list(part10.values()))
          and contained_in_one(f16_groups, list(part4.values())),
          {"inside10": inside10[:5], "inside4": inside4[:5]})
    check(checks, failures,
          "f1024_components_and_f16_groups_each_inside_one_frob20_class",
          contained_in_one(f1024_groups, list(part20.values()))
          and contained_in_one(f16_groups, list(part20.values())))

    expected_summary20 = {
        "t20_values": t20_values,
        "min_points": min(pred20[r]["n_points_f1048576"] for r in reps),
        "max_points": max(pred20[r]["n_points_f1048576"] for r in reps),
        "n_orbits_with_27_f1048576_lines": len(orbits27_20),
        "orbits_with_27_f1048576_lines": orbits27_20,
        "lower_bound_f1048576_classes": len(part20),
        "upper_bound_f1048576_classes": len(closure_1024_16),
    }
    check(checks, failures,
          "f1048576_summary_block_exactly_equals_recomputation",
          geo20["summary"] == expected_summary20,
          {"claimed": geo20["summary"], "ours": expected_summary20})

    b20 = geo20["bounds_f1048576_classes"]
    stmt20 = ("6 <= N_F1048576 <= 21 (F1048576-Frobenius classes; "
              "F1024/F16 closure)")
    check(checks, failures,
          "f1048576_bounds_6_le_N_le_21_match_recomputed_lower_upper",
          b20 == {"lower": len(part20), "upper": len(closure_1024_16),
                  "statement": stmt20}
          and b20["lower"] == 6 and b20["upper"] == 21
          and b20["lower"] <= b20["upper"] <= len(reps)
          and geo20["summary"]["lower_bound_f1048576_classes"] == b20["lower"]
          and geo20["summary"]["upper_bound_f1048576_classes"] == b20["upper"],
          {"lower": len(part20), "upper": len(closure_1024_16),
           "claimed": b20})
    check(checks, failures, "f1048576_claim_checks_block_all_true",
          geo20["checks"] == {
              "all_36_rows": True,
              "six_f1048576_frobenius_classes": True,
              "closure_21_components_inside_frobenius_classes": True}
          and geo20["q_from"] == 2 and geo20["q_to"] == Q20
          and geo20["n_f2_orbits"] == 36,
          geo20["checks"])

    info["f1048576"] = {
        "q": Q20, "degree_over_F2": 20, "q_squared_plus_1": BASE20,
        "n_classes": len(part20), "sizes": sizes20, "partition": part20,
        "point_histogram": {str(k): v for k, v in sorted(point_hist20.items())},
        "line_histogram": {str(k): v for k, v in sorted(line_hist20.items())},
        "t20_values": t20_values,
        "orbits_with_27_lines": orbits27_20,
        "rows_checked": len(pred20),
        "all_rows_match_claim": not mism20,
        "recomputed_rows": [pred20[r] for r in reps],
        "closure": {
            "n_components": len(closure_1024_16),
            "component_sizes": sorted((len(g) for g in closure_1024_16),
                                      reverse=True),
            "components": closure_1024_16,
            "matches_claim": closure_1024_16 == claimed_components,
            "every_component_inside_one_f1048576_class": not inside20,
            "each_f1048576_class_union_of_components": union_ok20,
            "n_components_per_f1048576_class": ncomp20,
            "f1024_groups": len(f1024_groups),
            "f16_groups": len(f16_groups),
            "closure_f1024_alone": len(closure_1024_alone),
            "closure_f16_alone": len(closure_16_alone),
            "closure_f1024_f16": len(closure_1024_16),
            "f1024_components_inside_one_g10_class": not inside10,
            "f16_groups_inside_one_g4_class": not inside4,
        },
        "bounds": {"lower": len(part20), "upper": len(closure_1024_16),
                   "claimed": b20},
    }

    # ------------------------------------------------- subfield arithmetic
    crit19 = {d: ((2 ** 19 - 1) % (2 ** d - 1) == 0)
              for d in range(1, 20)}
    div19 = [d for d in range(1, 20) if 19 % d == 0]
    contained19 = [d for d in range(1, 20) if crit19[d]]
    check(checks, failures,
          "f524288_degree19_prime_only_F2_subfield",
          is_prime(19) and div19 == [1, 19]
          and contained19 == [1, 19]
          and all(crit19[d] == (d == 1) for d in range(1, 19)),
          {"divisors": div19, "contained": contained19})
    crit20 = {d: ((2 ** 20 - 1) % (2 ** d - 1) == 0)
              for d in range(1, 21)}
    div20 = [d for d in range(1, 21) if 20 % d == 0]
    contained20 = [d for d in range(1, 21) if crit20[d]]
    check(checks, failures,
          "f1048576_degree20_contains_F4_F16_F32_F1024_only",
          div20 == [1, 2, 4, 5, 10, 20]
          and contained20 == [1, 2, 4, 5, 10, 20]
          and all(crit20[d] == (20 % d == 0) for d in range(1, 21))
          and all(not crit20[d] for d in
                  (3, 6, 7, 8, 9, 11, 12, 13, 14, 15, 16, 17, 18, 19))
          and all(crit20[d] for d in (1, 2, 4, 5, 10, 20)),
          {"divisors": div20, "contained": contained20})
    info["subfields"] = {
        "F524288": {"degree": 19, "is_prime": is_prime(19),
                    "divisors": div19,
                    "contained_fields": ["F%d" % (2 ** d) for d in div19],
                    "contained_degrees_up_to_19": contained19},
        "F1048576": {"degree": 20,
                     "divisors": div20,
                     "contained_fields": ["F%d" % (2 ** d) for d in div20],
                     "contained_degrees_up_to_20": contained20,
                     "F4_subset": 20 % 2 == 0,
                     "F16_subset": 20 % 4 == 0,
                     "F32_subset": 20 % 5 == 0,
                     "F1024_subset": 20 % 10 == 0,
                     "F8_subset": 20 % 3 == 0,
                     "F64_subset": 20 % 6 == 0,
                     "F524288_subset": 20 % 19 == 0},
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

    q2_rows = {int(r["rep"]): r for r in q2geom["rows"]}
    f2_counts = {}
    f2_bad = []
    for rep in reps:
        cnt = sum(1 for x in range(1, 16)
                  if eval_f2(coeffs[rep], x) == 0)
        f2_counts[rep] = cnt
        t1 = trace_k[1][cls_f2[rep]]
        if (cnt != 5 + 2 * t1
                or pc[cls_f2[rep]]["t1"] != t1
                or q2_rows[rep]["n_points"] != cnt
                or q2_rows[rep]["class"] != cls_f2[rep]):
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

    for k, q in ((2, 4), (3, 8), (4, 16), (5, 32), (6, 64), (7, 128),
                 (8, 256), (9, 512), (10, 1024)):
        geo = inputs["f%d_base_change_geometry.json" % q]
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
            exp_lines = sum(d for d in ct if k % d == 0)
            lit_lines = ctype_k[k][cl].count(1)
            ck = "square_class_f4" if q == 4 else "class_f%d" % q
            pk = "n_points_f4" if q == 4 else "n_points_f%d" % q
            lk = "n_lines_f4" if q == 4 else "n_lines_f%d" % q
            problems = []
            if row.get(ck) != exp_cls:
                problems.append(["class", row.get(ck), exp_cls])
            if row.get(pk) != exp_pts:
                problems.append(["points", row.get(pk), exp_pts])
            if row.get(lk) != exp_lines:
                problems.append(["lines", row.get(lk), exp_lines])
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
            "source": "stored counts in f%d_base_change_geometry.json" % q,
            "k": k, "rows_checked": len(reps), "all_36_match": ok,
        }
    info["small_q"] = small_q

    # ================================================ extended tower summary
    check(checks, failures,
          "tower_q_values_and_rows_20_fields_q2_to_1048576",
          tower["q_values"] == QS
          and len(tower["rows"]) == 20
          and [r["q"] for r in tower["rows"]] == QS)
    trows = {}
    duplicate_q = []
    for r in tower["rows"]:
        if r["q"] in trows:
            duplicate_q.append(r["q"])
        trows[r["q"]] = r
    check(checks, failures, "tower_rows_have_20_unique_q",
          len(trows) == 20 and not duplicate_q, duplicate_q)
    check(checks, failures, "tower_degrees_are_log2_q",
          all(r["degree"] == (q.bit_length() - 1) for q, r in trows.items()))

    # Rebuild strict Frobenius partitions + per-rep labels for all 20 fields.
    lab_at = {}
    parts = {}
    lab_at[2] = {r: cls_f2[r] for r in reps}
    parts[2] = normalize_groups(partition_of(lab_at[2]).values())
    f4geo = inputs["f4_base_change_geometry.json"]
    f4rows = {int(r["rep"]): r for r in f4geo["rows"]}
    lab_at[4] = {r: f4rows[r]["square_class_f4"] for r in reps}
    parts[4] = normalize_groups(partition_of(lab_at[4]).values())
    f4_sq_groups = normalize_groups(
        g["reps"] for g in f4geo["partition_by_square_class"])
    check(checks, failures,
          "tower_q4_rows_36_and_class_map_matches_square_partition",
          len(f4rows) == 36 and set(f4rows) == set(reps)
          and f4_sq_groups == parts[4],
          {"n_groups": len(f4_sq_groups)})
    stored_partition_rows_ok = True
    for q in QS:
        if q < 8:
            continue
        geo = inputs["f%d_base_change_geometry.json" % q]
        rows = {int(r["rep"]): r for r in geo["rows"]}
        if len(rows) != 36 or set(rows) != set(reps) or len(geo["rows"]) != 36:
            stored_partition_rows_ok = False
        lab_at[q] = {r: rows[r]["class_f%d" % q] for r in reps}
        parts[q] = normalize_groups(partition_of(lab_at[q]).values())
        claimed_part = {lab: sorted(int(x) for x in v)
                        for lab, v in geo["f%d_frobenius_classes" % q]
                        ["class_to_reps"].items()}
        if claimed_part != partition_of(lab_at[q]):
            stored_partition_rows_ok = False
    check(checks, failures,
          "tower_all_q_ge_8_rows_36_and_stored_partitions_match_rows",
          stored_partition_rows_ok)

    # Per-field recomputation from rows.
    recomputed = {}
    for q in QS:
        labels_q = sorted(set(lab_at[q].values()))
        tvals = sorted({pc[l]["trace"] for l in labels_q})
        if q == 2:
            prs = q2_rows
            points = [q2_rows[r]["n_points"] for r in reps]
            lines = [q2_rows[r]["n_lines"] for r in reps]
            c1 = [r for r in reps if lab_at[2][r] == "C1"]
            n27_by_c1 = len(c1)
            n27_by_lines = sum(1 for x in lines if x == 27)
        else:
            pk = "n_points_f4" if q == 4 else "n_points_f%d" % q
            lk = "n_lines_f4" if q == 4 else "n_lines_f%d" % q
            if q == 4:
                rmap = f4rows
            else:
                geo = inputs["f%d_base_change_geometry.json" % q]
                rmap = {int(r["rep"]): r for r in geo["rows"]}
            points = [rmap[r][pk] for r in reps]
            lines = [rmap[r][lk] for r in reps]
            c1 = [r for r in reps if lab_at[q][r] == "C1"]
            n27_by_c1 = len(c1)
            n27_by_lines = sum(1 for x in lines if x == 27)
        recomputed[q] = {
            "n_frobenius_classes": len(parts[q]),
            "n_27_line_orbits_by_C1": n27_by_c1,
            "n_27_line_orbits_by_27_lines": n27_by_lines,
            "t_values": tvals,
            "min_points": min(points),
            "max_points": max(points),
            "min_points_formula": q * q + 1 + q * min(tvals),
            "max_points_formula": q * q + 1 + q * max(tvals),
            "partition_sizes": {str(k): v for k, v in sorted(
                Counter(len(g) for g in parts[q]).items())},
        }

    row_mismatches = []
    for q in QS:
        tr = trows[q]
        rc = recomputed[q]
        pairs = [
            ("n_frobenius_classes",
             tr["n_frobenius_classes"], rc["n_frobenius_classes"]),
            ("n_27_line_orbits",
             tr["n_27_line_orbits"], rc["n_27_line_orbits_by_C1"]),
            ("t_values", tr["t_values"], rc["t_values"]),
            ("min_points", tr["min_points"], rc["min_points"]),
            ("max_points", tr["max_points"], rc["max_points"]),
            ("partition_sizes", tr["partition_sizes"], rc["partition_sizes"]),
        ]
        for key, a, b in pairs:
            if a != b:
                row_mismatches.append({"q": q, "field": key,
                                       "tower": a, "recomputed": b})
    check(checks, failures,
          "tower_all_20_rows_match_independent_recomputation",
          row_mismatches == [], row_mismatches[:12])
    check(checks, failures,
          "tower_n27_by_C1_equals_n27_by_27_lines_all_20",
          all(recomputed[q]["n_27_line_orbits_by_C1"]
              == recomputed[q]["n_27_line_orbits_by_27_lines"] for q in QS))
    check(checks, failures,
          "tower_point_minmax_formula_equals_rows_all_20",
          all(recomputed[q]["min_points"] == recomputed[q]["min_points_formula"]
              and recomputed[q]["max_points"]
              == recomputed[q]["max_points_formula"] for q in QS))

    # claimed counts / sequences
    nf_list = [trows[q]["n_frobenius_classes"] for q in QS]
    n27_list = [trows[q]["n_27_line_orbits"] for q in QS]
    check(checks, failures,
          "tower_frobenius_counts_20_terms_end_18_6",
          nf_list == EXPECTED_NFROB
          and nf_list == [len(parts[q]) for q in QS]
          and nf_list[-2:] == [18, 6], nf_list)
    check(checks, failures,
          "tower_27_line_counts_20_terms_end_0_9",
          n27_list == EXPECTED_N27
          and n27_list == [recomputed[q]["n_27_line_orbits_by_C1"]
                           for q in QS]
          and n27_list[-2:] == [0, 9], n27_list)

    # exact counts q<=64 and bounds q>=128
    bounds_issues = []
    for q in QS:
        tr = trows[q]
        if q in ISO_EXACT:
            if not (tr["iso_classes_exact"] is True
                    and tr["n_iso_classes_lower"] == ISO_EXACT[q]
                    and tr["n_iso_classes_upper"] == ISO_EXACT[q]):
                bounds_issues.append({"q": q, "kind": "exact", "row": tr})
        else:
            lo = len(parts[q])
            hi = UPPER_EXPECT[q]
            if not (tr["iso_classes_exact"] is False
                    and tr["n_iso_classes_lower"] == lo
                    and tr["n_iso_classes_upper"] == hi):
                bounds_issues.append({"q": q, "kind": "bound",
                                      "expected": [lo, hi],
                                      "row": [tr["n_iso_classes_lower"],
                                              tr["n_iso_classes_upper"]]})
    check(checks, failures,
          "tower_exact_counts_q_le_64_and_bounds_q_ge_128",
          not bounds_issues, bounds_issues[:10])

    # geometry bounds agree with tower upper bounds for q>=256, q=128 summary
    geo_bounds_issues = []
    for q in QS:
        if q < 128:
            continue
        geo = inputs["f%d_base_change_geometry.json" % q]
        bk = "bounds_f%d_classes" % q
        if bk in geo:
            b = geo[bk]
            if not (b["lower"] == len(parts[q])
                    and b["upper"] == UPPER_EXPECT[q]
                    == trows[q]["n_iso_classes_upper"]
                    and b["lower"] == trows[q]["n_iso_classes_lower"]):
                geo_bounds_issues.append({"q": q, "bounds": b})
        else:
            if q != 128:
                geo_bounds_issues.append({"q": q, "error": "no bounds key"})
            elif not (geo["summary"]["lower_bound_f128_classes"]
                      == len(parts[q]) == trows[q]["n_iso_classes_lower"]
                      and trows[q]["n_iso_classes_upper"] == 36):
                geo_bounds_issues.append({"q": q, "error": "q128 summary"})
    check(checks, failures,
          "tower_upper_bounds_match_per_field_geometry_bounds",
          not geo_bounds_issues, geo_bounds_issues[:10])

    # new rows fully hard-coded
    expected_new19 = {
        "q": 524288, "degree": 19, "n_frobenius_classes": 18,
        "n_iso_classes_lower": 18, "n_iso_classes_upper": 36,
        "iso_classes_exact": False, "n_27_line_orbits": 0,
        "t_values": [-2, -1, 0, 1, 2, 3, 4, 5],
        "min_points": 274876858369, "max_points": 274880528385,
        "invariants_complete": None, "aut": None,
        "partition_sizes": {"1": 7, "2": 8, "3": 1, "4": 1, "6": 1},
    }
    expected_new20 = {
        "q": 1048576, "degree": 20, "n_frobenius_classes": 6,
        "n_iso_classes_lower": 6, "n_iso_classes_upper": 21,
        "iso_classes_exact": False, "n_27_line_orbits": 9,
        "t_values": [-2, -1, 1, 4, 7],
        "min_points": 1099509530625, "max_points": 1099518967809,
        "invariants_complete": None, "aut": None,
        "partition_sizes": {"2": 1, "4": 1, "6": 2, "9": 2},
    }
    check(checks, failures,
          "tower_new_row_q524288_exactly_equals_expected",
          trows.get(524288) == expected_new19,
          {"claimed": trows.get(524288), "expected": expected_new19})
    check(checks, failures,
          "tower_new_row_q1048576_exactly_equals_expected",
          trows.get(1048576) == expected_new20,
          {"claimed": trows.get(1048576), "expected": expected_new20})
    # new rows also agree with the verified field JSON rows / summaries
    check(checks, failures,
          "tower_new_rows_agree_with_field_json_summaries_and_bounds",
          trows[524288]["n_frobenius_classes"]
          == geo19["f524288_frobenius_classes"]["n"]
          and trows[524288]["t_values"]
          == geo19["summary"]["t19_values"]
          and trows[524288]["n_27_line_orbits"]
          == geo19["summary"]["n_orbits_with_27_f524288_lines"]
          and trows[524288]["min_points"] == geo19["summary"]["min_points"]
          and trows[524288]["max_points"] == geo19["summary"]["max_points"]
          and trows[1048576]["n_frobenius_classes"]
          == geo20["f1048576_frobenius_classes"]["n"]
          and trows[1048576]["t_values"]
          == geo20["summary"]["t20_values"]
          and trows[1048576]["n_27_line_orbits"]
          == geo20["summary"]["n_orbits_with_27_f1048576_lines"]
          and trows[1048576]["min_points"] == geo20["summary"]["min_points"]
          and trows[1048576]["max_points"] == geo20["summary"]["max_points"]
          and trows[1048576]["n_iso_classes_upper"]
          == geo20["isomorphism_closure"]["n_components"])
    # new rows: invariants/aut untouched (None), old aut/invariants sanity
    check(checks, failures,
          "tower_invariants_and_aut_fields_consistent_old_and_new",
          all(trows[q]["invariants_complete"] is None
              and trows[q]["aut"] is None for q in QS if q >= 128)
          and all(trows[q]["invariants_complete"] is not None for q in QS
                  if q <= 64)
          and all(trows[q]["aut"] == v for q, v in
                  {2: 720, 4: 25920, 16: 25920, 32: 720,
                   64: 25920}.items())
          and all(trows[q]["aut"] is None for q in QS if q >= 128))

    # same_partition_groups
    sig = {}
    for q in QS:
        s = frozenset(frozenset(g) for g in parts[q])
        sig.setdefault(s, []).append(q)
    groups = sorted([sorted(v) for v in sig.values() if len(v) > 1])
    check(checks, failures,
          "tower_same_partition_groups_equals_recomputation_and_expected",
          groups == tower["same_partition_groups"] == EXPECTED_GROUPS
          and [2, 128, 2048, 8192, 131072, 524288]
          in tower["same_partition_groups"],
          {"ours": groups, "claimed": tower["same_partition_groups"]})
    check(checks, failures,
          "tower_q524288_partition_equals_q128_q2_and_1048576_unique",
          parts[524288] == parts[128] == parts[2]
          and all(parts[1048576] != parts[q] for q in QS if q != 1048576)
          and parts[16384] == parts[4]
          and parts[65536] == parts[256])
    check(checks, failures,
          "tower_no_other_equal_partition_pairs",
          sum(1 for i, a in enumerate(QS) for b in QS[i + 1:]
              if parts[a] == parts[b]) == 17,
          {"n_equal_pairs": sum(1 for i, a in enumerate(QS)
                                for b in QS[i + 1:]
                                if parts[a] == parts[b])})

    info["tower"] = {
        "n_rows": len(tower["rows"]),
        "q_values": tower["q_values"],
        "n_frobenius_classes": nf_list,
        "n_27_line_orbits": n27_list,
        "same_partition_groups": tower["same_partition_groups"],
        "recomputed_partition_groups": groups,
        "row_mismatches": row_mismatches,
        "exact_q_le_64": ISO_EXACT,
        "upper_expect": UPPER_EXPECT,
        "new_row_524288": trows[524288],
        "new_row_1048576": trows[1048576],
        "tower_t_values": {str(q): recomputed[q]["t_values"] for q in QS},
        "tower_min_max": {str(q): [recomputed[q]["min_points"],
                                   recomputed[q]["max_points"]]
                          for q in QS},
        "partition_sizes": {str(q): recomputed[q]["partition_sizes"]
                            for q in QS},
    }

    # ------------------------------------------------------------ verdict
    agreement = not failures
    info["frobenius_scope"] = {
        "definition": "The F_q-Frobenius class of a base-changed F2 form is "
                      "the W(E6) class of g^d (d=log_2 q); class(g^d) is "
                      "constant on each W(E6) class (verified literally for "
                      "g^19 and g^20 over all 51840 elements, and for the "
                      "lower powers used by the formulas).",
        "f524288": "19 is prime and 19 mod order is in {0,1,3,4,7,9}; the "
                   "literal class(g^19) equals class(g) for all 25 classes, "
                   "so the F524288 partition is the F2 class(g) partition, "
                   "which coincides with the stored F128 partition (7 does "
                   "not divide 19, so this is not a subfield effect).",
        "f1048576": "20 mod order is in {0,2,4,8}; literal class(g^20) = "
                    "class(g^10)^2 with class(g^10)=power[2][power[5][c]] "
                    "for all 25 classes.  F1048576 contains F4,F16,F32,"
                    "F1024 (2,4,5,10 | 20), so the F1024- and F16-"
                    "isomorphism closures persist and give 21 components.",
    }
    info["scope_notes"] = [
        "N_Fq means the number of F_q-isomorphism classes among the 36 "
        "base-changed F2 forms only, not a census of all smooth cubic "
        "surfaces over F_q.",
        "Point counts and line counts at q=524288 and q=1048576 are "
        "formula-based (#X(Fq)=q^2+1+q*Tr(Frob_q|NS), #lines(Fq)=#fixed "
        "lines of g^d); no direct point enumeration at those q was done. "
        "The formula machinery is checked by direct evaluation over PG(3,2) "
        "and against the stored geometry rows at q=4..1024 (literal g^k).",
        "F524288 partition equals F128 is a pure class-map coincidence "
        "(verified literally on all 51840 elements: g^19 lies in class(g) "
        "for all 25 classes, like g^7).  F128 is not a subfield of "
        "F524288 (7 does not divide 19).",
        "F1048576 upper bound 21 is conditional on the stored F1024- and "
        "F16-isomorphism data; the closure of those two partitions was "
        "recomputed here and equals the claimed 21 components, each inside "
        "a single F1048576-Frobenius class.  No new isomorphism search was "
        "performed in this round.",
        "In the F524288 line formula c1+19*c19 the c19 term is 0 for every "
        "class (no 19-cycles exist), so lines=c1.  In the F1048576 line "
        "formula the 20*c20 term is 0 for every class (no 20-cycles), so "
        "the effective formula is c1+2c2+4c4+5c5+10c10.  Both were checked "
        "literally against the fixed lines of g^19 / g^20.",
        "The '27-line orbits' list is the list of reps whose 27 lines are "
        "all defined over Fq (Frob class C1), not an orbit count of the "
        "group on the 27 lines.  F524288 has none; F1048576 has 9 "
        "(= the 9 reps in class C1).",
    ]
    concerns = []
    if not agreement:
        concerns.append("FAILURES present: see failures list.")
    concerns.append(
        "F1048576 upper bound 21 is conditional on previously stored "
        "F1024/F16 isomorphism data (not re-proved here; closure recomputed).")
    concerns.append(
        "F524288 partition = F128 partition is a coincidence of class maps "
        "(7 and 19 both send g to class(g)), not subfield containment.")
    concerns.append(
        "F1048576's 20*c20 term and F524288's 19*c19 term are identically 0 "
        "because no 20- or 19-cycles exist; harmless but redundant.")

    result = {
        "verifier": "verify_f524288_f1048576_geometry.py",
        "subject": "Round-29 F524288/F1048576 base changes (K2978) and "
                   "20-field tower summary (K2977)",
        "agreement": agreement,
        "n_checks": len(checks),
        "n_checks_passed": sum(1 for v in checks.values() if v),
        "failures": failures,
        "checks": checks,
        "concerns": concerns,
        "info": info,
        "elapsed_seconds": round(time.time() - t_start, 1),
    }
    out_name = "verify_f524288_f1048576_geometry.json"
    with open(os.path.join(OUT, out_name), "w", encoding="utf-8",
              newline="\n") as fh:
        json.dump(result, fh, indent=1, sort_keys=True)
        fh.write("\n")

    print("checks: %d/%d passed; failures: %d"
          % (result["n_checks_passed"], result["n_checks"], len(failures)))
    for f in failures[:30]:
        print("FAIL", f)
    print("F524288: classes=%d sizes=%s" % (len(part19), sizes19))
    print("  ==F128:", part19 == f128_part, "| class map==F128:",
          all(pred19[r]["class_f524288"] == f128_map[r] for r in reps),
          "| t19==t7:", all(pred19[r]["t19"] == f128_rows[r]["t7"]
                            for r in reps))
    print("  point hist:", point_hist19)
    print("  line hist:", line_hist19)
    print("  t19:", t19_values, "27-line reps:", orbits27_19)
    print("F1048576: classes=%d sizes=%s" % (len(part20), sizes20))
    print("  point hist:", point_hist20)
    print("  line hist:", line_hist20)
    print("  t20:", t20_values, "27-line reps:", orbits27_20)
    print("  closure:", len(closure_1024_16), "components;",
          "inside one frob class:", not inside20,
          "; per frob class:", ncomp20)
    print("tower: rows=%d groups=%s" % (len(tower["rows"]), groups))
    print("  nFrob:", nf_list)
    print("  n27:", n27_list)
    print("elapsed:", result["elapsed_seconds"], "s")
    return result


if __name__ == "__main__":
    main()
