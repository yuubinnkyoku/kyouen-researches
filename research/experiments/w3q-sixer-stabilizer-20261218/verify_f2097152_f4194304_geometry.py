"""Independent verification of Round-30: F2097152 and F4194304 base changes.

Verifies output/f2097152_base_change_geometry.json,
output/f4194304_base_change_geometry.json and the extended
output/tower_summary.json (22 rows) without importing
f2097152_f4194304_census.py or tower_summary.py.

The verifier:
  1. Enumerates W(E6) from e6.generators()/e6.enumerate_group (51840 elements)
     and labels every element by (order, 27-cycle type, trace) from
     field_spectrum.json.  Recomputes literal g^k for k=1..22 by repeated
     composition over all 51840 elements; g^21 and g^22 (and g^11, g^14) are
     cross-checked through several independent addition chains and a naive
     repeated product.
  2. Verifies the F2097152 / F4194304 Frobenius class maps on all 25 classes:
       - 21 mod order takes values {0,1,3,5,9}; 22 mod order {0,1,2,4,6,10};
       - literal class(g^21) = formula from power[3], power[5], power[1];
       - literal class(g^21) = class(g^3) for all 25 classes;
       - literal class(g^22) = power[2][class] = class(g^2) = class(g^14)
         for all 25 classes; class(g^11) = class(g);
       - literal traces and 27-cycle types equal those of the target class.
  3. Rebuilds all 36 rows for both fields and compares every row, partition,
     point/line histogram, t-value set, 27-line orbit list, summary, bounds
     and checks block against the stored JSONs and hard-coded Round-30
     constants.  Point counts are checked against q^2+1+q*t; line counts against
     c1+3c3+7c7+21c21 (F2097152) / c1+2c2+11c11+22c22 (F4194304), and both
     against the literal number of fixed lines of g^21 / g^22.
  4. Verifies the F2097152 partition equals the stored F8 partition and the
     F4194304 partition equals the stored F16384 partition, plus the
     F4194304 partition equals the stored F4 square-class partition, per rep.
     Recomputes the F8-isomorphism closure (30 components) for F2097152 and
     the F4-isomorphism closure (25 components) for F4194304 from the stored
     F8/F4 isomorphism-class data; checks each component lies in one
     Frobenius class, each Frobenius class is a union of components, and the
     bounds 12<=N<=30 and 10<=N<=25.
  5. Verifies the 22-row tower_summary.json: every row rebuilt from per-field
     rows (exact counts, bounds, Frobenius counts, 27-line counts, t-values,
     point ranges, partition sizes), same_partition_groups including the new
     {8,2097152} and {4,16384,4194304} groups, and the new q=2097152 /
     q=4194304 rows.
  6. Small-q sanity: direct evaluation at all 15 nonzero points of F2^4 for
     the 36 F2 reps, plus the stored q=4..16384 geometry rows checked against
     literal g^k (points q^2+1+q*t, lines = fixed lines of g^k).

Writes only output/verify_f2097152_f4194304_geometry.json.
Run with:  uv run --locked python verify_f2097152_f4194304_geometry.py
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
Q21 = 2097152            # 2^21
Q22 = 4194304            # 2^22
BASE21 = Q21 * Q21 + 1
BASE22 = Q22 * Q22 + 1

# Round-30 claimed constants, hard-coded so a changed JSON cannot move them.
EXPECTED_SIZES_21 = {
    "C1": 2, "C2": 2, "C3": 4, "C4": 4, "C11": 2, "C15": 2, "C16": 4,
    "C17": 3, "C18": 2, "C19": 3, "C20": 6, "C25": 2,
}
EXPECTED_POINT_HIST_21 = {
    4398042316801: 2, 4398044413953: 7, 4398046511105: 2,
    4398048608257: 9, 4398050705409: 2, 4398052802561: 8,
    4398056996865: 4, 4398061191169: 2,
}
EXPECTED_LINE_HIST_21 = {0: 4, 1: 9, 2: 2, 3: 11, 5: 2, 7: 2, 15: 4, 27: 2}
EXPECTED_T21 = [-2, -1, 0, 1, 2, 3, 5, 7]
EXPECTED_ORBITS_27_21 = [66912, 67195]

EXPECTED_SIZES_22 = {
    "C1": 2, "C2": 3, "C4": 6, "C6": 7, "C8": 2, "C9": 4, "C11": 2,
    "C12": 4, "C14": 2, "C15": 4,
}
EXPECTED_POINT_HIST_22 = {
    17592177655809: 2, 17592186044417: 2, 17592190238721: 6,
    17592194433025: 8, 17592198627329: 9, 17592202821633: 7,
    17592215404545: 2,
}
EXPECTED_LINE_HIST_22 = {0: 12, 1: 2, 2: 4, 3: 6, 7: 3, 9: 7, 27: 2}
EXPECTED_T22 = [-2, 0, 1, 2, 3, 4, 7]
EXPECTED_ORBITS_27_22 = [66880, 66881]

QS = [2, 4, 8, 16, 32, 64, 128, 256, 512, 1024, 2048, 4096, 8192,
      16384, 32768, 65536, 131072, 262144, 524288, 1048576, 2097152,
      4194304]
EXPECTED_NFROB = [18, 10, 12, 7, 17, 6, 18, 6, 11, 9, 18, 4, 18, 10,
                  10, 6, 18, 5, 18, 6, 12, 10]
EXPECTED_N27 = [0, 2, 2, 5, 2, 15, 0, 11, 4, 6, 0, 24, 0, 2, 4, 11,
                0, 17, 0, 9, 2, 2]
EXPECTED_GROUPS = [[2, 128, 2048, 8192, 131072, 524288],
                   [4, 16384, 4194304],
                   [8, 2097152],
                   [256, 65536]]
ISO_EXACT = {2: 36, 4: 25, 8: 30, 16: 22, 32: 35, 64: 21}
UPPER_EXPECT = {
    128: 36, 256: 22, 512: 30, 1024: 24, 2048: 36, 4096: 19, 8192: 36,
    16384: 25, 32768: 29, 65536: 22, 131072: 36, 262144: 21,
    524288: 36, 1048576: 21, 2097152: 30, 4194304: 25,
}

INPUT_FILES = [
    "f2097152_base_change_geometry.json",
    "f4194304_base_change_geometry.json",
    "tower_summary.json",
    "f2_isomorphism_classes.json",
    "field_spectrum.json",
    "class_power_map.json",
    "f8_isomorphism_classes.json",
    "f4_isomorphism_classes.json",
    "f8_base_change_geometry.json",
    "f4_base_change_geometry.json",
    "f16384_base_change_geometry.json",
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

    geo21 = inputs["f2097152_base_change_geometry.json"]
    geo22 = inputs["f4194304_base_change_geometry.json"]
    tower = inputs["tower_summary.json"]
    f2 = inputs["f2_isomorphism_classes.json"]
    fs = inputs["field_spectrum.json"]
    cpm = inputs["class_power_map.json"]
    f8iso = inputs["f8_isomorphism_classes.json"]
    f4iso = inputs["f4_isomorphism_classes.json"]
    f8geo = inputs["f8_base_change_geometry.json"]
    f4geo = inputs["f4_base_change_geometry.json"]
    f16384geo = inputs["f16384_base_change_geometry.json"]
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
          "no_21_or_22_cycle_in_any_class_and_no_21_or_22_factor_in_orders",
          21 not in cycle_lengths and 22 not in cycle_lengths
          and all(o % 21 != 0 for o in orders)
          and all(o % 22 != 0 for o in orders)
          and 51840 % 21 != 0 and 51840 % 22 != 0,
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
    POWERS = list(range(1, 23))
    pow_cls = {k: defaultdict(set) for k in POWERS}
    pow_tr = {k: defaultdict(set) for k in POWERS}
    pow_ct = {k: defaultdict(set) for k in POWERS}
    literal_cycle_lengths = {21: set(), 22: set()}
    alt_bad = Counter()
    unmatched_powers = 0

    for p in group:
        # naive repeated composition: hs[k] = p^k for k = 1..22
        hs = {1: p}
        cur = p
        for k in range(2, 23):
            cur = e6.compose(cur, p)
            hs[k] = cur

        # independent addition chains / alternative products
        if e6.compose(e6.compose(hs[16], hs[4]), p) != hs[21]:
            alt_bad["g21_as_g16_g4_g"] += 1
        if e6.compose(hs[10], hs[11]) != hs[21]:
            alt_bad["g21_as_g10_g11"] += 1
        if e6.compose(hs[7], e6.compose(hs[7], hs[7])) != hs[21]:
            alt_bad["g21_as_g7_cubed"] += 1
        p3sq = e6.compose(hs[3], hs[3])
        p3four = e6.compose(p3sq, p3sq)
        p3six = e6.compose(p3sq, p3four)
        if e6.compose(p3six, hs[3]) != hs[21]:
            alt_bad["g21_as_g3_seventh"] += 1
        if e6.compose(hs[11], hs[11]) != hs[22]:
            alt_bad["g22_as_g11_squared"] += 1
        if e6.compose(hs[16], hs[6]) != hs[22]:
            alt_bad["g22_as_g16_g6"] += 1
        if e6.compose(hs[20], hs[2]) != hs[22]:
            alt_bad["g22_as_g20_g2"] += 1
        if e6.compose(hs[21], p) != hs[22]:
            alt_bad["g22_as_g21_g"] += 1
        if e6.compose(hs[18], hs[4]) != hs[22]:
            alt_bad["g22_as_g18_g4"] += 1
        if e6.compose(hs[5], hs[6]) != hs[11]:
            alt_bad["g11_as_g5_g6"] += 1
        if e6.compose(hs[8], hs[3]) != hs[11]:
            alt_bad["g11_as_g8_g3"] += 1
        if e6.compose(hs[10], p) != hs[11]:
            alt_bad["g11_as_g10_g"] += 1
        if e6.compose(hs[7], hs[7]) != hs[14]:
            alt_bad["g14_as_g7_squared"] += 1
        if e6.compose(hs[8], hs[6]) != hs[14]:
            alt_bad["g14_as_g8_g6"] += 1
        if e6.compose(hs[12], hs[2]) != hs[14]:
            alt_bad["g14_as_g12_g2"] += 1
        if e6.compose(hs[2], p) != hs[3]:
            alt_bad["g3_as_g2_g"] += 1

        lab = elem_label[p]
        for k in POWERS:
            h = hs[k]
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
          "g21_computed_four_ways_agree_all_51840 "
          "(g16*g4*g, g10*g11, g7^3, g3^7)",
          alt_bad["g21_as_g16_g4_g"] == 0
          and alt_bad["g21_as_g10_g11"] == 0
          and alt_bad["g21_as_g7_cubed"] == 0
          and alt_bad["g21_as_g3_seventh"] == 0, dict(alt_bad))
    check(checks, failures,
          "g22_computed_five_ways_agree_all_51840 "
          "(g11^2, g16*g6, g20*g2, g21*g, g18*g4)",
          alt_bad["g22_as_g11_squared"] == 0
          and alt_bad["g22_as_g16_g6"] == 0
          and alt_bad["g22_as_g20_g2"] == 0
          and alt_bad["g22_as_g21_g"] == 0
          and alt_bad["g22_as_g18_g4"] == 0, dict(alt_bad))
    check(checks, failures,
          "g11_g14_g3_computed_alternatively_agree_all_51840",
          alt_bad["g11_as_g5_g6"] == 0
          and alt_bad["g11_as_g8_g3"] == 0
          and alt_bad["g11_as_g10_g"] == 0
          and alt_bad["g14_as_g7_squared"] == 0
          and alt_bad["g14_as_g8_g6"] == 0
          and alt_bad["g14_as_g12_g2"] == 0
          and alt_bad["g3_as_g2_g"] == 0, dict(alt_bad))
    check(checks, failures, "all_power_classes_identified",
          unmatched_powers == 0, unmatched_powers)
    check(checks, failures,
          "no_21_cycle_in_literal_g21_and_no_22_cycle_in_literal_g22 "
          "across_all_51840",
          21 not in literal_cycle_lengths[21]
          and 22 not in literal_cycle_lengths[22],
          {str(k): sorted(v) for k, v in literal_cycle_lengths.items()})

    bad_const = {}
    for k in POWERS:
        b = {c: [len(pow_cls[k][c]), len(pow_tr[k][c]),
                 len(pow_ct[k][c])] for c in labels
             if len(pow_cls[k][c]) != 1
             or len(pow_tr[k][c]) != 1
             or len(pow_ct[k][c]) != 1}
        if b:
            bad_const[str(k)] = b
    check(checks, failures,
          "each_power_class_trace_cycle_type_constant_on_class_all_51840",
          not bad_const, bad_const)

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
              for k in range(1, 7) for c in labels),
          {str(k): {c: [power[str(k)][c], direct[k][c]] for c in labels
                    if power[str(k)][c] != direct[k][c]}
           for k in range(1, 7)
           if any(power[str(k)][c] != direct[k][c] for c in labels)})
    check(checks, failures, "stored_power1_is_identity_map_all25",
          all(power["1"][c] == c for c in labels))
    check(checks, failures,
          "literal_g2_g3_g5_equal_power2_power3_power5_all25",
          all(direct[2][c] == power["2"][c]
              and direct[3][c] == power["3"][c]
              and direct[5][c] == power["5"][c] for c in labels),
          {c: [direct[2][c], direct[3][c], direct[5][c],
               power["2"][c], power["3"][c], power["5"][c]]
           for c in labels
           if direct[2][c] != power["2"][c]
           or direct[3][c] != power["3"][c]
           or direct[5][c] != power["5"][c]})
    g9_formula = {c: power["3"][power["3"][c]] for c in labels}
    check(checks, failures,
          "literal_g9_class_equals_power3_after_power3_all_25",
          all(direct[9][c] == g9_formula[c] for c in labels),
          {c: [direct[9][c], g9_formula[c]] for c in labels
           if direct[9][c] != g9_formula[c]})

    # ------------------------------------------ F2097152 class-map claims
    rem21 = {c: 21 % pc[c]["order"] for c in labels}
    check(checks, failures, "21_mod_order_values_0_1_3_5_9_for_all_25",
          sorted(set(rem21.values())) == [0, 1, 3, 5, 9],
          sorted(set(rem21.values())))
    cls21_formula = {}
    for c in labels:
        k = rem21[c]
        if k == 0:
            cls21_formula[c] = "C1"
        elif k == 9:
            cls21_formula[c] = g9_formula[c]
        else:
            cls21_formula[c] = power[str(k)][c]
    check(checks, failures,
          "literal_g21_class_equals_order_power_formula_all_25",
          all(direct[21][c] == cls21_formula[c] for c in labels),
          {c: [direct[21][c], cls21_formula[c]] for c in labels
           if direct[21][c] != cls21_formula[c]})
    check(checks, failures,
          "literal_g21_class_equals_literal_g3_class_all_25",
          all(direct[21][c] == direct[3][c] for c in labels),
          {c: [direct[21][c], direct[3][c]] for c in labels
           if direct[21][c] != direct[3][c]})
    check(checks, failures,
          "g21_is_identity_class_iff_order_divides_21_all25",
          all((direct[21][c] == "C1") == (21 % pc[c]["order"] == 0)
              for c in labels),
          {c: [direct[21][c], pc[c]["order"]] for c in labels
           if (direct[21][c] == "C1") != (21 % pc[c]["order"] == 0)})
    check(checks, failures,
          "trace_g21_equals_field_spectrum_trace_of_cls21_all_25",
          all(trace_k[21][c] == pc[direct[21][c]]["trace"]
              for c in labels),
          {c: [trace_k[21][c], pc[direct[21][c]]["trace"]]
           for c in labels
           if trace_k[21][c] != pc[direct[21][c]]["trace"]})
    check(checks, failures,
          "cycle_type_g21_equals_field_spectrum_cycle_type_of_cls21_all_25",
          all(ctype_k[21][c] == tuple(sorted(
              pc[direct[21][c]]["cycle_type_27"], reverse=True))
              for c in labels))

    # ------------------------------------------ F4194304 class-map claims
    rem22 = {c: 22 % pc[c]["order"] for c in labels}
    check(checks, failures, "22_mod_order_values_0_1_2_4_6_10_for_all_25",
          sorted(set(rem22.values())) == [0, 1, 2, 4, 6, 10],
          sorted(set(rem22.values())))
    check(checks, failures,
          "literal_g11_class_equals_original_class_all_25",
          all(direct[11][c] == c for c in labels),
          {c: [c, direct[11][c]] for c in labels
           if direct[11][c] != c})
    check(checks, failures,
          "literal_g22_class_equals_power2_of_literal_g11_class_all_25",
          all(direct[22][c] == power["2"][direct[11][c]]
              for c in labels))
    check(checks, failures,
          "literal_g22_class_equals_power2_class_all_25",
          all(direct[22][c] == power["2"][c] for c in labels),
          {c: [direct[22][c], power["2"][c]] for c in labels
           if direct[22][c] != power["2"][c]})
    check(checks, failures,
          "literal_g22_class_equals_literal_g2_class_all_25",
          all(direct[22][c] == direct[2][c] for c in labels),
          {c: [direct[22][c], direct[2][c]] for c in labels
           if direct[22][c] != direct[2][c]})
    check(checks, failures,
          "literal_g22_class_equals_literal_g14_class_all_25",
          all(direct[22][c] == direct[14][c] for c in labels),
          {c: [direct[22][c], direct[14][c]] for c in labels
           if direct[22][c] != direct[14][c]})
    check(checks, failures,
          "literal_g14_class_equals_literal_g2_class_all_25",
          all(direct[14][c] == direct[2][c] for c in labels),
          {c: [direct[14][c], direct[2][c]] for c in labels
           if direct[14][c] != direct[2][c]})
    check(checks, failures,
          "g22_is_identity_class_iff_order_divides_22_all25",
          all((direct[22][c] == "C1") == (22 % pc[c]["order"] == 0)
              for c in labels),
          {c: [direct[22][c], pc[c]["order"]] for c in labels
           if (direct[22][c] == "C1") != (22 % pc[c]["order"] == 0)})
    check(checks, failures,
          "trace_g22_equals_field_spectrum_trace_of_cls22_all_25",
          all(trace_k[22][c] == pc[direct[22][c]]["trace"]
              for c in labels),
          {c: [trace_k[22][c], pc[direct[22][c]]["trace"]]
           for c in labels
           if trace_k[22][c] != pc[direct[22][c]]["trace"]})
    check(checks, failures,
          "cycle_type_g22_equals_field_spectrum_cycle_type_of_cls22_all_25",
          all(ctype_k[22][c] == tuple(sorted(
              pc[direct[22][c]]["cycle_type_27"], reverse=True))
              for c in labels))

    info["frobenius"] = {
        "exponents": [21, 22],
        "class_orders": {c: pc[c]["order"] for c in labels},
        "remainder_21_mod_order": rem21,
        "remainder_21_values": sorted(set(rem21.values())),
        "remainder_22_mod_order": rem22,
        "remainder_22_values": sorted(set(rem22.values())),
        "class_map_g21": direct[21],
        "class_map_g22": direct[22],
        "class_map_g3": direct[3],
        "class_map_g14": direct[14],
        "class_map_g2": direct[2],
        "class_map_g11": direct[11],
        "trace_g21_by_class": trace_k[21],
        "trace_g22_by_class": trace_k[22],
        "cycle_type_g21_by_class": {
            c: list(ctype_k[21][c]) for c in labels},
        "cycle_type_g22_by_class": {
            c: list(ctype_k[22][c]) for c in labels},
        "literal_power_agreement": dict(alt_bad),
        "literal_cycle_lengths_g21": sorted(literal_cycle_lengths[21]),
        "literal_cycle_lengths_g22": sorted(literal_cycle_lengths[22]),
        "g21_class_equals_g3_all25": all(
            direct[21][c] == direct[3][c] for c in labels),
        "g22_class_equals_g2_all25": all(
            direct[22][c] == direct[2][c] for c in labels),
        "g22_class_equals_g14_all25": all(
            direct[22][c] == direct[14][c] for c in labels),
        "g14_class_equals_g2_all25": all(
            direct[14][c] == direct[2][c] for c in labels),
        "g11_class_equals_original_all25": all(
            direct[11][c] == c for c in labels),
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

    # ------------------------------------------------- subfield arithmetic
    crit21 = {d: ((2 ** 21 - 1) % (2 ** d - 1) == 0)
              for d in range(1, 22)}
    div21 = [d for d in range(1, 22) if 21 % d == 0]
    contained21 = [d for d in range(1, 22) if crit21[d]]
    check(checks, failures,
          "f2097152_degree21_contains_F8_and_F128_only_among_nontrivial_subfields",
          div21 == [1, 3, 7, 21]
          and contained21 == [1, 3, 7, 21]
          and all(crit21[d] == (21 % d == 0) for d in range(1, 22))
          and 21 % 3 == 0 and 21 % 7 == 0 and 21 % 2 != 0
          and 21 % 4 != 0 and 21 % 5 != 0 and 21 % 6 != 0,
          {"divisors": div21, "contained": contained21})
    crit22 = {d: ((2 ** 22 - 1) % (2 ** d - 1) == 0)
              for d in range(1, 23)}
    div22 = [d for d in range(1, 23) if 22 % d == 0]
    contained22 = [d for d in range(1, 23) if crit22[d]]
    check(checks, failures,
          "f4194304_degree22_contains_F4_and_F2048_only_among_nontrivial_subfields",
          div22 == [1, 2, 11, 22]
          and contained22 == [1, 2, 11, 22]
          and all(crit22[d] == (22 % d == 0) for d in range(1, 23))
          and 22 % 2 == 0 and 22 % 11 == 0 and 22 % 3 != 0
          and 22 % 4 != 0 and 22 % 7 != 0 and 22 % 14 != 0,
          {"divisors": div22, "contained": contained22})
    info["subfields"] = {
        "F2097152": {"degree": 21, "divisors": div21,
                     "contained_degrees": contained21,
                     "contains_F8": 21 % 3 == 0,
                     "contains_F128": 21 % 7 == 0,
                     "contains_F4": 21 % 2 == 0,
                     "F16384_is_subfield": 21 % 14 == 0},
        "F4194304": {"degree": 22, "divisors": div22,
                     "contained_degrees": contained22,
                     "contains_F4": 22 % 2 == 0,
                     "contains_F2048": 22 % 11 == 0,
                     "contains_F8": 22 % 3 == 0,
                     "F16384_is_subfield": 22 % 14 == 0},
    }

    # ========================================================== F2097152
    pred21 = {}
    bad_line21 = []
    for rep in reps:
        cl = cls_f2[rep]
        c21 = direct[21][cl]
        t21 = trace_k[21][cl]
        ct = tuple(sorted(pc[cl]["cycle_type_27"], reverse=True))
        cc = Counter(ct)
        nl21 = sum(d * cc.get(d, 0) for d in (1, 3, 7, 21))
        lit21 = ctype_k[21][cl].count(1)
        cls_c1 = pc[c21]["cycle_type_27"].count(1)
        if not (nl21 == lit21 == cls_c1):
            bad_line21.append({"rep": rep, "formula": nl21,
                               "literal_fixed": lit21,
                               "class_c1": cls_c1})
        pred21[rep] = {
            "rep": rep, "class_f2": cl, "class_f2097152": c21,
            "t21": t21, "n_points_f2097152": BASE21 + Q21 * t21,
            "n_lines_f2097152": nl21,
        }
    check(checks, failures,
          "f2097152_line_formula_c1_3c3_7c7_21c21_equals_literal_fixed_all36",
          not bad_line21, bad_line21[:10])

    by_rep21 = defaultdict(list)
    for row in geo21["rows"]:
        by_rep21[row.get("rep")].append(row)
    check(checks, failures, "f2097152_rows_36_unique_reps_equal_f2_reps",
          len(geo21["rows"]) == 36 and len(by_rep21) == 36
          and sorted(by_rep21) == reps)
    mism21 = [
        {"rep": rep, "claimed": by_rep21.get(rep), "ours": pred21[rep]}
        for rep in reps
        if len(by_rep21.get(rep, [])) != 1
        or by_rep21[rep][0] != pred21[rep]
    ]
    check(checks, failures,
          "f2097152_all_36_rows_exactly_match_recomputed_fields",
          not mism21, mism21[:8])

    part21 = partition_of(
        {r: pred21[r]["class_f2097152"] for r in reps})
    sizes21 = {c: len(v) for c, v in part21.items()}
    claimed21 = geo21["f2097152_frobenius_classes"]
    claimed_part21 = {c: sorted(int(x) for x in v)
                      for c, v in claimed21["class_to_reps"].items()}
    check(checks, failures, "f2097152_frobenius_partition_matches_claim",
          part21 == claimed_part21
          and sizes21 == {k: int(v) for k, v in claimed21["sizes"].items()}
          and claimed21["n"] == len(part21),
          {"ours_sizes": sizes21, "claimed_sizes": claimed21["sizes"]})
    check(checks, failures,
          "f2097152_twelve_frobenius_classes_with_claim_sizes",
          len(part21) == 12 and sizes21 == EXPECTED_SIZES_21, sizes21)

    point_hist21 = dict(Counter(pred21[r]["n_points_f2097152"]
                                for r in reps))
    line_hist21 = dict(Counter(pred21[r]["n_lines_f2097152"]
                               for r in reps))
    claimed_ph21 = {int(k): int(v)
                    for k, v in geo21["point_count_histogram"].items()}
    claimed_lh21 = {int(k): int(v)
                    for k, v in geo21["line_count_histogram"].items()}
    check(checks, failures,
          "f2097152_point_histogram_matches_claim_and_expected",
          point_hist21 == claimed_ph21 == EXPECTED_POINT_HIST_21,
          {"ours": point_hist21})
    check(checks, failures,
          "f2097152_line_histogram_matches_claim_and_expected",
          line_hist21 == claimed_lh21 == EXPECTED_LINE_HIST_21,
          {"ours": line_hist21})
    t21_values = sorted(set(pred21[r]["t21"] for r in reps))
    orbits27_21 = sorted(r for r in reps
                         if pred21[r]["n_lines_f2097152"] == 27)
    check(checks, failures, "f2097152_t21_values_expected",
          t21_values == EXPECTED_T21, t21_values)
    check(checks, failures,
          "f2097152_27_line_orbit_list_matches_claim_and_equals_C1_reps",
          orbits27_21 == EXPECTED_ORBITS_27_21
          == [int(x) for x in geo21["summary"]
              ["orbits_with_27_f2097152_lines"]]
          == sorted(r for r in reps
                    if pred21[r]["class_f2097152"] == "C1"),
          orbits27_21)
    check(checks, failures,
          "f2097152_min_max_points_formula_and_rows",
          min(pred21[r]["n_points_f2097152"] for r in reps)
          == Q21 * Q21 + 1 + Q21 * min(t21_values)
          == 4398042316801
          and max(pred21[r]["n_points_f2097152"] for r in reps)
          == Q21 * Q21 + 1 + Q21 * max(t21_values)
          == 4398061191169)

    # ---- F8 partition equality + F8-isomorphism closure (30 components)
    f8_claimed = f8geo["f8_frobenius_classes"]
    f8_part = {c: sorted(int(x) for x in v)
               for c, v in f8_claimed["class_to_reps"].items()}
    f8_rows = {int(r["rep"]): r for r in f8geo["rows"]}
    f8_map = {r: f8_rows[r]["class_f8"] for r in reps}
    f8_part_literal = partition_of(
        {r: direct[3][cls_f2[r]] for r in reps})
    check(checks, failures,
          "f8_stored_frobenius_partition_equals_literal_g3_partition",
          f8_part == f8_part_literal
          and all(f8_map[r] == direct[3][cls_f2[r]] for r in reps)
          and f8_claimed["n"] == 12,
          {"stored_n": f8_claimed["n"],
           "rows_match_literal": all(f8_map[r] == direct[3][cls_f2[r]]
                                     for r in reps)})
    check(checks, failures,
          "f2097152_partition_equals_stored_f8_partition",
          part21 == f8_part and f8_claimed["n"] == len(part21)
          and part21 == f8_part_literal,
          {"equal": part21 == f8_part,
           "f8_n": f8_claimed["n"]})
    check(checks, failures,
          "f2097152_per_rep_class_map_equals_f8_class_map_all36",
          all(pred21[r]["class_f2097152"] == f8_map[r] for r in reps),
          [r for r in reps if pred21[r]["class_f2097152"] != f8_map[r]])

    f8_groups = normalize_groups(
        g["members"] for g in f8iso["f8_isomorphism_classes"])
    f8_merged = normalize_groups(
        g["members"] for g in f8iso["merged_groups"])
    check(checks, failures,
          "f8_isomorphism_groups_30_partition_36_reps_and_match_merged_groups",
          len(f8_groups) == 30
          and f8iso["n_f8_isomorphism_classes"] == 30
          and f8iso["n_merged_groups"] == 5
          and f8iso["n_singletons"] == 25
          and groups_partition(f8_groups, reps)
          and f8_merged == [g for g in f8_groups if len(g) > 1],
          {"n_groups": len(f8_groups),
           "n_merged": len(f8_merged)})
    check(checks, failures,
          "f8_isomorphism_groups_inside_one_f8_frobenius_class",
          all(len({f8_map[x] for x in g}) == 1 for g in f8_groups),
          [g for g in f8_groups if len({f8_map[x] for x in g}) != 1])

    closure21 = union_closure(f8_groups, reps)
    claimed_closure21 = normalize_groups(
        geo21["isomorphism_closure"]["components"])
    check(checks, failures,
          "f2097152_f8_closure_30_equals_claimed_components",
          len(closure21) == 30
          and closure21 == claimed_closure21
          and geo21["isomorphism_closure"]["n_components"] == 30
          and closure21 == f8_groups,
          {"ours_n": len(closure21),
           "claimed_n": geo21["isomorphism_closure"]["n_components"],
           "exact_list_equal": closure21 == claimed_closure21})
    check(checks, failures,
          "f2097152_closure_components_form_partition_of_36_reps",
          groups_partition(closure21, reps))
    inside21 = [list(g) for g in closure21
                if len({pred21[r]["class_f2097152"] for r in g}) != 1]
    check(checks, failures,
          "every_f2097152_closure_component_inside_one_frob_class",
          not inside21
          and geo21["isomorphism_closure"][
              "each_component_inside_one_f2097152_frobenius_class"] is True,
          inside21[:5])
    comps_by_class21 = defaultdict(list)
    for grp in closure21:
        comps_by_class21[pred21[grp[0]]["class_f2097152"]].append(grp)
    union_ok21 = (set(comps_by_class21) == set(part21)
                  and all(sorted(x for grp in comps_by_class21[c]
                                 for x in grp) == part21[c]
                          for c in part21))
    check(checks, failures,
          "each_f2097152_frob_class_is_union_of_closure_components",
          union_ok21)
    ncomp21 = {c: len(v) for c, v in sorted(
        comps_by_class21.items(), key=lambda kv: int(kv[0][1:]))}

    expected_summary21 = {
        "t21_values": t21_values,
        "min_points": min(pred21[r]["n_points_f2097152"] for r in reps),
        "max_points": max(pred21[r]["n_points_f2097152"] for r in reps),
        "n_orbits_with_27_f2097152_lines": len(orbits27_21),
        "orbits_with_27_f2097152_lines": orbits27_21,
        "lower_bound_f2097152_classes": len(part21),
        "upper_bound_f2097152_classes": len(closure21),
    }
    check(checks, failures,
          "f2097152_summary_block_exactly_equals_recomputation",
          geo21["summary"] == expected_summary21,
          {"claimed": geo21["summary"], "ours": expected_summary21})

    b21 = geo21["bounds_f2097152_classes"]
    stmt21 = ("12 <= N_F2097152 <= 30 (F2097152-Frobenius classes; "
              "F8 closure)")
    check(checks, failures,
          "f2097152_bounds_12_le_N_le_30_match_recomputed_lower_upper",
          b21 == {"lower": len(part21), "upper": len(closure21),
                  "statement": stmt21}
          and b21["lower"] == 12 and b21["upper"] == 30
          and b21["lower"] <= b21["upper"] <= len(reps)
          and geo21["summary"]["lower_bound_f2097152_classes"] == b21["lower"]
          and geo21["summary"]["upper_bound_f2097152_classes"] == b21["upper"],
          {"lower": len(part21), "upper": len(closure21), "claimed": b21})
    check(checks, failures, "f2097152_claim_checks_block_all_true",
          geo21["checks"] == {
              "all_36_rows": True,
              "closure_30_components_inside_frobenius_classes": True,
              "twelve_f2097152_frobenius_classes": True}
          and geo21["q_from"] == 2 and geo21["q_to"] == Q21
          and geo21["n_f2_orbits"] == 36,
          geo21["checks"])

    info["f2097152"] = {
        "q": Q21, "degree_over_F2": 21, "q_squared_plus_1": BASE21,
        "n_classes": len(part21), "sizes": sizes21, "partition": part21,
        "point_histogram": {str(k): v for k, v in sorted(point_hist21.items())},
        "line_histogram": {str(k): v for k, v in sorted(line_hist21.items())},
        "t21_values": t21_values,
        "orbits_with_27_lines": orbits27_21,
        "rows_checked": len(pred21),
        "all_rows_match_claim": not mism21,
        "partition_equals_f8": part21 == f8_part,
        "per_rep_class_map_equals_f8": all(
            pred21[r]["class_f2097152"] == f8_map[r] for r in reps),
        "recomputed_rows": [pred21[r] for r in reps],
        "closure": {
            "n_components": len(closure21),
            "component_sizes": sorted((len(g) for g in closure21),
                                      reverse=True),
            "components": closure21,
            "matches_claim": closure21 == claimed_closure21,
            "every_component_inside_one_f2097152_class": not inside21,
            "each_f2097152_class_union_of_components": union_ok21,
            "n_components_per_f2097152_class": ncomp21,
            "f8_iso_groups": len(f8_groups),
            "closure_f8_alone": len(closure21),
        },
        "bounds": {"lower": len(part21), "upper": len(closure21),
                   "claimed": b21},
    }

    # ========================================================== F4194304
    pred22 = {}
    bad_line22 = []
    for rep in reps:
        cl = cls_f2[rep]
        c22 = direct[22][cl]
        t22 = trace_k[22][cl]
        ct = tuple(sorted(pc[cl]["cycle_type_27"], reverse=True))
        cc = Counter(ct)
        nl22 = sum(d * cc.get(d, 0) for d in (1, 2, 11, 22))
        lit22 = ctype_k[22][cl].count(1)
        cls_c1 = pc[c22]["cycle_type_27"].count(1)
        if not (nl22 == lit22 == cls_c1):
            bad_line22.append({"rep": rep, "formula": nl22,
                               "literal_fixed": lit22,
                               "class_c1": cls_c1})
        pred22[rep] = {
            "rep": rep, "class_f2": cl, "class_f4194304": c22,
            "t22": t22, "n_points_f4194304": BASE22 + Q22 * t22,
            "n_lines_f4194304": nl22,
        }
    check(checks, failures,
          "f4194304_line_formula_c1_2c2_11c11_22c22_equals_literal_fixed_all36",
          not bad_line22, bad_line22[:10])

    by_rep22 = defaultdict(list)
    for row in geo22["rows"]:
        by_rep22[row.get("rep")].append(row)
    check(checks, failures, "f4194304_rows_36_unique_reps_equal_f2_reps",
          len(geo22["rows"]) == 36 and len(by_rep22) == 36
          and sorted(by_rep22) == reps)
    mism22 = [
        {"rep": rep, "claimed": by_rep22.get(rep), "ours": pred22[rep]}
        for rep in reps
        if len(by_rep22.get(rep, [])) != 1
        or by_rep22[rep][0] != pred22[rep]
    ]
    check(checks, failures,
          "f4194304_all_36_rows_exactly_match_recomputed_fields",
          not mism22, mism22[:8])

    part22 = partition_of(
        {r: pred22[r]["class_f4194304"] for r in reps})
    sizes22 = {c: len(v) for c, v in part22.items()}
    claimed22 = geo22["f4194304_frobenius_classes"]
    claimed_part22 = {c: sorted(int(x) for x in v)
                      for c, v in claimed22["class_to_reps"].items()}
    check(checks, failures, "f4194304_frobenius_partition_matches_claim",
          part22 == claimed_part22
          and sizes22 == {k: int(v) for k, v in claimed22["sizes"].items()}
          and claimed22["n"] == len(part22),
          {"ours_sizes": sizes22, "claimed_sizes": claimed22["sizes"]})
    check(checks, failures,
          "f4194304_ten_frobenius_classes_with_claim_sizes",
          len(part22) == 10 and sizes22 == EXPECTED_SIZES_22, sizes22)

    point_hist22 = dict(Counter(pred22[r]["n_points_f4194304"]
                                for r in reps))
    line_hist22 = dict(Counter(pred22[r]["n_lines_f4194304"]
                               for r in reps))
    claimed_ph22 = {int(k): int(v)
                    for k, v in geo22["point_count_histogram"].items()}
    claimed_lh22 = {int(k): int(v)
                    for k, v in geo22["line_count_histogram"].items()}
    check(checks, failures,
          "f4194304_point_histogram_matches_claim_and_expected",
          point_hist22 == claimed_ph22 == EXPECTED_POINT_HIST_22,
          {"ours": point_hist22})
    check(checks, failures,
          "f4194304_line_histogram_matches_claim_and_expected",
          line_hist22 == claimed_lh22 == EXPECTED_LINE_HIST_22,
          {"ours": line_hist22})
    t22_values = sorted(set(pred22[r]["t22"] for r in reps))
    orbits27_22 = sorted(r for r in reps
                         if pred22[r]["n_lines_f4194304"] == 27)
    check(checks, failures, "f4194304_t22_values_expected",
          t22_values == EXPECTED_T22, t22_values)
    check(checks, failures,
          "f4194304_27_line_orbit_list_matches_claim_and_equals_C1_reps",
          orbits27_22 == EXPECTED_ORBITS_27_22
          == [int(x) for x in geo22["summary"]
              ["orbits_with_27_f4194304_lines"]]
          == sorted(r for r in reps
                    if pred22[r]["class_f4194304"] == "C1"),
          orbits27_22)
    check(checks, failures,
          "f4194304_min_max_points_formula_and_rows",
          min(pred22[r]["n_points_f4194304"] for r in reps)
          == Q22 * Q22 + 1 + Q22 * min(t22_values)
          == 17592177655809
          and max(pred22[r]["n_points_f4194304"] for r in reps)
          == Q22 * Q22 + 1 + Q22 * max(t22_values)
          == 17592215404545)

    # ---- F16384 / F4 partition equality + F4-isomorphism closure
    f16384_claimed = f16384geo["f16384_frobenius_classes"]
    f16384_part = {c: sorted(int(x) for x in v)
                   for c, v in f16384_claimed["class_to_reps"].items()}
    f16384_rows = {int(r["rep"]): r for r in f16384geo["rows"]}
    f16384_map = {r: f16384_rows[r]["class_f16384"] for r in reps}
    f16384_part_literal = partition_of(
        {r: direct[14][cls_f2[r]] for r in reps})
    f4_rows = {int(r["rep"]): r for r in f4geo["rows"]}
    f4_map = {r: f4_rows[r]["square_class_f4"] for r in reps}
    f4_part = partition_of({r: f4_map[r] for r in reps})
    f4_part_literal = partition_of(
        {r: direct[2][cls_f2[r]] for r in reps})
    check(checks, failures,
          "f16384_stored_frobenius_partition_equals_literal_g14_partition",
          f16384_part == f16384_part_literal
          and all(f16384_map[r] == direct[14][cls_f2[r]] for r in reps)
          and f16384_claimed["n"] == 10,
          {"stored_n": f16384_claimed["n"]})
    check(checks, failures,
          "f4_stored_square_partition_equals_literal_g2_partition",
          f4_part == f4_part_literal
          and all(f4_map[r] == direct[2][cls_f2[r]] for r in reps))
    check(checks, failures,
          "f16384_partition_equals_f4_square_partition",
          f16384_part == f4_part
          and all(f16384_map[r] == f4_map[r] for r in reps))
    check(checks, failures,
          "f4194304_partition_equals_stored_f16384_partition",
          part22 == f16384_part and f16384_claimed["n"] == len(part22)
          and geo22["partition_equals_f16384"] is True
          and geo22["checks"]["partition_equals_f16384"] is True
          and geo22["summary"]["partition_equals_f16384"] is True,
          {"equal": part22 == f16384_part,
           "f16384_n": f16384_claimed["n"]})
    check(checks, failures,
          "f4194304_per_rep_class_map_and_t22_equal_f16384_class_map_and_t14",
          all(pred22[r]["class_f4194304"] == f16384_map[r]
              and pred22[r]["t22"] == f16384_rows[r]["t14"] for r in reps),
          {"class_differences": [
              r for r in reps if pred22[r]["class_f4194304"] != f16384_map[r]],
           "t_differences": [
               r for r in reps if pred22[r]["t22"] != f16384_rows[r]["t14"]]})
    check(checks, failures,
          "f4194304_partition_equals_f4_square_partition_and_map",
          part22 == f4_part
          and all(pred22[r]["class_f4194304"] == f4_map[r] for r in reps),
          {"equal": part22 == f4_part})

    f4_groups = normalize_groups(
        g["members"] for g in f4iso["f4_isomorphism_classes"])
    f4_merged = normalize_groups(
        g["members"] for g in f4iso["merged_groups"])
    check(checks, failures,
          "f4_isomorphism_groups_25_partition_36_reps_and_match_merged_groups",
          len(f4_groups) == 25
          and f4iso["n_f4_isomorphism_classes"] == 25
          and f4iso["n_merged_groups"] == 9
          and f4iso["n_singletons"] == 16
          and groups_partition(f4_groups, reps)
          and f4_merged == [g for g in f4_groups if len(g) > 1],
          {"n_groups": len(f4_groups), "n_merged": len(f4_merged)})
    check(checks, failures,
          "f4_isomorphism_groups_inside_one_f4_square_class",
          all(len({f4_map[x] for x in g}) == 1 for g in f4_groups),
          [g for g in f4_groups if len({f4_map[x] for x in g}) != 1])

    closure22 = union_closure(f4_groups, reps)
    claimed_closure22 = normalize_groups(
        geo22["isomorphism_closure"]["components"])
    check(checks, failures,
          "f4194304_f4_closure_25_equals_claimed_components",
          len(closure22) == 25
          and closure22 == claimed_closure22
          and geo22["isomorphism_closure"]["n_components"] == 25
          and closure22 == f4_groups,
          {"ours_n": len(closure22),
           "claimed_n": geo22["isomorphism_closure"]["n_components"],
           "exact_list_equal": closure22 == claimed_closure22})
    check(checks, failures,
          "f4194304_closure_components_form_partition_of_36_reps",
          groups_partition(closure22, reps))
    inside22 = [list(g) for g in closure22
                if len({pred22[r]["class_f4194304"] for r in g}) != 1]
    check(checks, failures,
          "every_f4194304_closure_component_inside_one_frob_class",
          not inside22
          and geo22["isomorphism_closure"][
              "each_component_inside_one_f4194304_frobenius_class"] is True,
          inside22[:5])
    comps_by_class22 = defaultdict(list)
    for grp in closure22:
        comps_by_class22[pred22[grp[0]]["class_f4194304"]].append(grp)
    union_ok22 = (set(comps_by_class22) == set(part22)
                  and all(sorted(x for grp in comps_by_class22[c]
                                 for x in grp) == part22[c]
                          for c in part22))
    check(checks, failures,
          "each_f4194304_frob_class_is_union_of_closure_components",
          union_ok22)
    ncomp22 = {c: len(v) for c, v in sorted(
        comps_by_class22.items(), key=lambda kv: int(kv[0][1:]))}

    expected_summary22 = {
        "t22_values": t22_values,
        "min_points": min(pred22[r]["n_points_f4194304"] for r in reps),
        "max_points": max(pred22[r]["n_points_f4194304"] for r in reps),
        "n_orbits_with_27_f4194304_lines": len(orbits27_22),
        "orbits_with_27_f4194304_lines": orbits27_22,
        "lower_bound_f4194304_classes": len(part22),
        "upper_bound_f4194304_classes": len(closure22),
        "partition_equals_f16384": part22 == f16384_part,
    }
    check(checks, failures,
          "f4194304_summary_block_exactly_equals_recomputation",
          geo22["summary"] == expected_summary22,
          {"claimed": geo22["summary"], "ours": expected_summary22})

    b22 = geo22["bounds_f4194304_classes"]
    stmt22 = ("10 <= N_F4194304 <= 25 (F4194304-Frobenius classes; "
              "F4 closure)")
    check(checks, failures,
          "f4194304_bounds_10_le_N_le_25_match_recomputed_lower_upper",
          b22 == {"lower": len(part22), "upper": len(closure22),
                  "statement": stmt22}
          and b22["lower"] == 10 and b22["upper"] == 25
          and b22["lower"] <= b22["upper"] <= len(reps)
          and geo22["summary"]["lower_bound_f4194304_classes"] == b22["lower"]
          and geo22["summary"]["upper_bound_f4194304_classes"] == b22["upper"],
          {"lower": len(part22), "upper": len(closure22), "claimed": b22})
    check(checks, failures, "f4194304_claim_checks_block_all_true",
          geo22["checks"] == {
              "all_36_rows": True,
              "ten_f4194304_frobenius_classes": True,
              "partition_equals_f16384": True,
              "f4_closure_25_components_inside_frobenius_classes": True}
          and geo22["q_from"] == 2 and geo22["q_to"] == Q22
          and geo22["n_f2_orbits"] == 36,
          geo22["checks"])

    info["f4194304"] = {
        "q": Q22, "degree_over_F2": 22, "q_squared_plus_1": BASE22,
        "n_classes": len(part22), "sizes": sizes22, "partition": part22,
        "point_histogram": {str(k): v for k, v in sorted(point_hist22.items())},
        "line_histogram": {str(k): v for k, v in sorted(line_hist22.items())},
        "t22_values": t22_values,
        "orbits_with_27_lines": orbits27_22,
        "rows_checked": len(pred22),
        "all_rows_match_claim": not mism22,
        "partition_equals_f16384": part22 == f16384_part,
        "partition_equals_f4": part22 == f4_part,
        "per_rep_class_map_equals_f16384": all(
            pred22[r]["class_f4194304"] == f16384_map[r] for r in reps),
        "per_rep_class_map_equals_f4": all(
            pred22[r]["class_f4194304"] == f4_map[r] for r in reps),
        "recomputed_rows": [pred22[r] for r in reps],
        "closure": {
            "n_components": len(closure22),
            "component_sizes": sorted((len(g) for g in closure22),
                                      reverse=True),
            "components": closure22,
            "matches_claim": closure22 == claimed_closure22,
            "every_component_inside_one_f4194304_class": not inside22,
            "each_f4194304_class_union_of_components": union_ok22,
            "n_components_per_f4194304_class": ncomp22,
            "f4_iso_groups": len(f4_groups),
            "closure_f4_alone": len(closure22),
        },
        "bounds": {"lower": len(part22), "upper": len(closure22),
                   "claimed": b22},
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
                 (8, 256), (9, 512), (10, 1024), (11, 2048),
                 (12, 4096), (13, 8192), (14, 16384)):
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
          "tower_q_values_and_rows_22_fields_q2_to_4194304",
          tower["q_values"] == QS
          and len(tower["rows"]) == 22
          and [r["q"] for r in tower["rows"]] == QS)
    trows = {}
    duplicate_q = []
    for r in tower["rows"]:
        if r["q"] in trows:
            duplicate_q.append(r["q"])
        trows[r["q"]] = r
    check(checks, failures, "tower_rows_have_22_unique_q",
          len(trows) == 22 and not duplicate_q, duplicate_q)
    check(checks, failures, "tower_degrees_are_log2_q",
          all(r["degree"] == (q.bit_length() - 1) for q, r in trows.items()))

    # Rebuild strict Frobenius partitions + per-rep labels for all 22 fields.
    lab_at = {}
    parts = {}
    lab_at[2] = {r: cls_f2[r] for r in reps}
    parts[2] = normalize_groups(partition_of(lab_at[2]).values())
    lab_at[4] = {r: f4_rows[r]["square_class_f4"] for r in reps}
    parts[4] = normalize_groups(partition_of(lab_at[4]).values())
    f4_sq_groups = normalize_groups(
        g["reps"] for g in f4geo["partition_by_square_class"])
    check(checks, failures,
          "tower_q4_rows_36_and_class_map_matches_square_partition",
          len(f4_rows) == 36 and set(f4_rows) == set(reps)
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
        elif q == 4:
            points = [f4_rows[r]["n_points_f4"] for r in reps]
            lines = [f4_rows[r]["n_lines_f4"] for r in reps]
            c1 = [r for r in reps if lab_at[4][r] == "C1"]
            n27_by_c1 = len(c1)
            n27_by_lines = sum(1 for x in lines if x == 27)
        else:
            geo = inputs["f%d_base_change_geometry.json" % q]
            rmap = {int(r["rep"]): r for r in geo["rows"]}
            points = [rmap[r]["n_points_f%d" % q] for r in reps]
            lines = [rmap[r]["n_lines_f%d" % q] for r in reps]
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
          "tower_all_22_rows_match_independent_recomputation",
          row_mismatches == [], row_mismatches[:12])
    check(checks, failures,
          "tower_n27_by_C1_equals_n27_by_27_lines_all_22",
          all(recomputed[q]["n_27_line_orbits_by_C1"]
              == recomputed[q]["n_27_line_orbits_by_27_lines"] for q in QS))
    check(checks, failures,
          "tower_point_minmax_formula_equals_rows_all_22",
          all(recomputed[q]["min_points"] == recomputed[q]["min_points_formula"]
              and recomputed[q]["max_points"]
              == recomputed[q]["max_points_formula"] for q in QS))

    # claimed counts / sequences
    nf_list = [trows[q]["n_frobenius_classes"] for q in QS]
    n27_list = [trows[q]["n_27_line_orbits"] for q in QS]
    check(checks, failures,
          "tower_frobenius_counts_22_terms_end_12_10",
          nf_list == EXPECTED_NFROB
          and nf_list == [len(parts[q]) for q in QS]
          and nf_list[-2:] == [12, 10], nf_list)
    check(checks, failures,
          "tower_27_line_counts_22_terms_end_2_2",
          n27_list == EXPECTED_N27
          and n27_list == [recomputed[q]["n_27_line_orbits_by_C1"]
                           for q in QS]
          and n27_list[-2:] == [2, 2], n27_list)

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

    # geometry bounds agree with tower bounds for q>=256, q=128 summary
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
    expected_new21 = {
        "q": 2097152, "degree": 21, "n_frobenius_classes": 12,
        "n_iso_classes_lower": 12, "n_iso_classes_upper": 30,
        "iso_classes_exact": False, "n_27_line_orbits": 2,
        "t_values": [-2, -1, 0, 1, 2, 3, 5, 7],
        "min_points": 4398042316801, "max_points": 4398061191169,
        "invariants_complete": None, "aut": None,
        "partition_sizes": {"2": 6, "3": 2, "4": 3, "6": 1},
    }
    expected_new22 = {
        "q": 4194304, "degree": 22, "n_frobenius_classes": 10,
        "n_iso_classes_lower": 10, "n_iso_classes_upper": 25,
        "iso_classes_exact": False, "n_27_line_orbits": 2,
        "t_values": [-2, 0, 1, 2, 3, 4, 7],
        "min_points": 17592177655809, "max_points": 17592215404545,
        "invariants_complete": None, "aut": None,
        "partition_sizes": {"2": 4, "3": 1, "4": 3, "6": 1, "7": 1},
    }
    check(checks, failures,
          "tower_new_row_q2097152_exactly_equals_expected",
          trows.get(2097152) == expected_new21,
          {"claimed": trows.get(2097152), "expected": expected_new21})
    check(checks, failures,
          "tower_new_row_q4194304_exactly_equals_expected",
          trows.get(4194304) == expected_new22,
          {"claimed": trows.get(4194304), "expected": expected_new22})
    # new rows also agree with the field JSON rows / summaries
    check(checks, failures,
          "tower_new_rows_agree_with_field_json_summaries_and_bounds",
          trows[2097152]["n_frobenius_classes"]
          == geo21["f2097152_frobenius_classes"]["n"]
          and trows[2097152]["t_values"]
          == geo21["summary"]["t21_values"]
          and trows[2097152]["n_27_line_orbits"]
          == geo21["summary"]["n_orbits_with_27_f2097152_lines"]
          and trows[2097152]["min_points"] == geo21["summary"]["min_points"]
          and trows[2097152]["max_points"] == geo21["summary"]["max_points"]
          and trows[2097152]["n_iso_classes_lower"]
          == geo21["bounds_f2097152_classes"]["lower"]
          and trows[2097152]["n_iso_classes_upper"]
          == geo21["isomorphism_closure"]["n_components"]
          and trows[4194304]["n_frobenius_classes"]
          == geo22["f4194304_frobenius_classes"]["n"]
          and trows[4194304]["t_values"]
          == geo22["summary"]["t22_values"]
          and trows[4194304]["n_27_line_orbits"]
          == geo22["summary"]["n_orbits_with_27_f4194304_lines"]
          and trows[4194304]["min_points"] == geo22["summary"]["min_points"]
          and trows[4194304]["max_points"] == geo22["summary"]["max_points"]
          and trows[4194304]["n_iso_classes_lower"]
          == geo22["bounds_f4194304_classes"]["lower"]
          and trows[4194304]["n_iso_classes_upper"]
          == geo22["isomorphism_closure"]["n_components"])
    # invariants/aut fields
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
          and [8, 2097152] in tower["same_partition_groups"]
          and [4, 16384, 4194304] in tower["same_partition_groups"],
          {"ours": groups, "claimed": tower["same_partition_groups"]})
    check(checks, failures,
          "tower_q2097152_partition_equals_q8_and_q4194304_equals_q16384_q4",
          parts[2097152] == parts[8]
          and parts[4194304] == parts[16384] == parts[4]
          and parts[2097152] == normalize_groups(part21.values())
          and parts[4194304] == normalize_groups(part22.values()),
          {"q2097152_eq_q8": parts[2097152] == parts[8],
           "q4194304_eq_q16384": parts[4194304] == parts[16384],
           "q4194304_eq_q4": parts[4194304] == parts[4]})
    n_equal_pairs = sum(1 for i, a in enumerate(QS) for b in QS[i + 1:]
                        if parts[a] == parts[b])
    check(checks, failures,
          "tower_no_other_equal_partition_pairs_total_20",
          n_equal_pairs == 20
          and len(tower["same_partition_groups"]) == 4,
          {"n_equal_pairs": n_equal_pairs})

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
        "new_row_2097152": trows[2097152],
        "new_row_4194304": trows[4194304],
        "tower_t_values": {str(q): recomputed[q]["t_values"] for q in QS},
        "tower_min_max": {str(q): [recomputed[q]["min_points"],
                                   recomputed[q]["max_points"]]
                          for q in QS},
        "partition_sizes": {str(q): recomputed[q]["partition_sizes"]
                            for q in QS},
        "n_equal_partition_pairs": n_equal_pairs,
    }

    # ------------------------------------------------------------ verdict
    agreement = not failures
    n_changed21 = sum(1 for c in labels if direct[21][c] != c)
    n_changed22 = sum(1 for c in labels if direct[22][c] != c)
    info["frobenius_scope"] = {
        "definition": "The F_q-Frobenius class of a base-changed F2 form is "
                      "the W(E6) class of g^d (d=log_2 q); class(g^d) is "
                      "constant on each W(E6) class (verified literally for "
                      "g^21 and g^22 over all 51840 elements, plus the lower "
                      "powers used by the formulas).",
        "f2097152": "21 mod order is in {0,1,3,5,9}; literal "
                    "class(g^21) equals class(g^3) for all 25 classes "
                    "(verified over all 51840 elements), so the F2097152 "
                    "partition is the F8 class(g^3) partition.  F8 subset "
                    "F2097152 (3|21) and F128 subset F2097152 (7|21); the "
                    "F8-isomorphism closure gives 30 components -> "
                    "12 <= N <= 30.",
        "f4194304": "22 mod order is in {0,1,2,4,6,10}; literal "
                    "class(g^22) = power[2][class(g)] = class(g^2) for all "
                    "25 classes, and class(g^11) = class(g), class(g^14) = "
                    "class(g^2); so F4194304 partition = F4 partition = "
                    "F16384 partition.  F4 subset F4194304 (2|22) and F2048 "
                    "subset F4194304 (11|22); the F4-isomorphism closure "
                    "gives 25 components -> 10 <= N <= 25.",
    }
    info["scope_notes"] = [
        "N_Fq means the number of F_q-isomorphism classes among the 36 "
        "base-changed F2 forms only, not a census of all smooth cubic "
        "surfaces over F_q.",
        "Point counts and line counts at q=2097152 and q=4194304 are "
        "formula-based (#X(Fq)=q^2+1+q*Tr(Frob_q|NS), #lines(Fq)=#fixed "
        "lines of g^d); no direct point enumeration at those q was done.  "
        "The formula machinery is checked by direct evaluation over PG(3,2) "
        "and against the stored geometry rows at q=4..16384 (literal g^k).",
        "F2097152 partition equals F8 is a class-map fact: literal "
        "class(g^21)=class(g^3) for all 25 classes (not automatic from "
        "F8 subset F2097152).  F128 is also a subfield of F2097152 "
        "(7|21) but its isomorphism classes are not computed, so its "
        "closure could only lower the upper bound; the claimed 30 is a "
        "valid F8-closure upper bound.",
        "F4194304 partition equals F16384 is a class-map coincidence: "
        "14 does NOT divide 22, so F16384 is NOT a subfield of F4194304.  "
        "The valid subfield closure used for the upper bound is F4 (2|22); "
        "F2048 (11|22) is also a subfield but its isomorphism classes are "
        "not computed.  Both F4 and F16384 partitions equal class(g^2).",
        "F2097152 upper bound 30 is conditional on the stored F8-isomorphism "
        "data (30 classes) and F4194304 upper bound 25 on the stored "
        "F4-isomorphism data (25 classes); the closures were recomputed "
        "here, no new isomorphism search was performed in this round.",
        "In the F2097152 line formula c1+3c3+7c7+21c21 the 21*c21 term is 0 "
        "for every class (no 21-cycles exist); in the F4194304 formula "
        "c1+2c2+11c11+22c22 the 11*c11 and 22*c22 terms are 0 (no 11- or "
        "22-cycles exist), leaving c1+2c2.  Both were checked literally "
        "against the fixed lines of g^21 / g^22.",
        "The '27-line orbits' list is the list of reps whose 27 lines are "
        "all defined over Fq (Frob class C1), not an orbit count of the "
        "group on the 27 lines.  F2097152 has 2 (reps 66912, 67195); "
        "F4194304 has 2 (reps 66880, 66881).",
        "g^22 was computed literally as (g^11)^2 and as g^2 / g^14 class "
        "maps; all agree on every one of the 51840 elements because "
        "class(g^22)=class(g^2)=class(g^14) on all 25 classes.  "
        "class(g^21) = class(g^3) on all 25 classes; g^21 changes the "
        "class of %d of 25 classes and g^22 changes the class of %d of 25."
        % (n_changed21, n_changed22),
    ]
    concerns = []
    if not agreement:
        concerns.append("FAILURES present: see failures list.")
    concerns.append(
        "F2097152 upper bound 30 and F4194304 upper bound 25 are conditional "
        "on previously stored F8- and F4-isomorphism data (not re-proved "
        "here; closures recomputed from those partitions).")
    concerns.append(
        "F128 subset F2097152 (7|21) and F2048 subset F4194304 (11|22), "
        "but their isomorphism classes are not computed; the upper bounds "
        "30 and 25 may be loose (valid but not necessarily tight).")
    concerns.append(
        "F4194304 partition = F16384 partition is a class-map coincidence "
        "(14 does not divide 22, so F16384 is not a subfield of F4194304); "
        "the valid closure for the upper bound is F4 closure 25, not "
        "F16384 closure.")
    concerns.append(
        "F4194304 = F4 partition equality is supported by literal "
        "class(g^22)=class(g^2) on all 25 classes; F4 subset F4194304 so "
        "the closure logic is consistent with subfield containment.")
    concerns.append(
        "The 21*c21 term of the F2097152 line formula and the 11*c11 / "
        "22*c22 terms of the F4194304 line formula are identically 0 "
        "because no such cycles exist; harmless but redundant.")

    result = {
        "verifier": "verify_f2097152_f4194304_geometry.py",
        "subject": "Round-30 F2097152/F4194304 base changes (K2979) and "
                   "22-field tower summary (K2977)",
        "agreement": agreement,
        "n_checks": len(checks),
        "n_checks_passed": sum(1 for v in checks.values() if v),
        "failures": failures,
        "checks": checks,
        "concerns": concerns,
        "info": info,
        "elapsed_seconds": round(time.time() - t_start, 1),
    }
    out_name = "verify_f2097152_f4194304_geometry.json"
    with open(os.path.join(OUT, out_name), "w", encoding="utf-8",
              newline="\n") as fh:
        json.dump(result, fh, indent=1, sort_keys=True)
        fh.write("\n")

    print("checks: %d/%d passed; failures: %d"
          % (result["n_checks_passed"], result["n_checks"], len(failures)))
    for f in failures[:30]:
        print("FAIL", f)
    print("F2097152: classes=%d sizes=%s" % (len(part21), sizes21))
    print("  ==F8:", part21 == f8_part, "| class map==F8:",
          all(pred21[r]["class_f2097152"] == f8_map[r] for r in reps),
          "| closure:", len(closure21),
          "| inside:", not inside21)
    print("  point hist:", point_hist21)
    print("  line hist:", line_hist21)
    print("  t21:", t21_values, "27-line reps:", orbits27_21)
    print("F4194304: classes=%d sizes=%s" % (len(part22), sizes22))
    print("  ==F16384:", part22 == f16384_part, "| ==F4:",
          part22 == f4_part, "| class map==F16384:",
          all(pred22[r]["class_f4194304"] == f16384_map[r] for r in reps),
          "| closure:", len(closure22), "| inside:", not inside22)
    print("  point hist:", point_hist22)
    print("  line hist:", line_hist22)
    print("  t22:", t22_values, "27-line reps:", orbits27_22)
    print("tower: rows=%d groups=%s" % (len(tower["rows"]), groups))
    print("  nFrob:", nf_list)
    print("  n27:", n27_list)
    print("elapsed:", result["elapsed_seconds"], "s")
    return result


if __name__ == "__main__":
    main()
