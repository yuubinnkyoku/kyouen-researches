"""Independent verification of output/f8192_base_change_geometry.json and
output/f16384_base_change_geometry.json (K2974, Round 25).

Does NOT import f8192_f16384_census.py.  Recomputes everything from the input
JSONs and from a fresh enumeration of W(E6) with e6.enumerate_group (51840
elements, 25 classes):

  1. labels all 51840 elements by (order, 27-line cycle type, trace), checks
     the class sizes and the possible class orders/cycle lengths, computes
     literal g^k for k = 1..8, 12, 13, 14 for every element (naive repeated
     composition; cross-checked against an addition chain and (g^7)^2), and
     verifies for all 25 classes:
        [g^13] = [g]  (identity map),  [g^7] = [g],
        [g^14] = [g^2] = power[2][[g]],
        [g^k] = power[k][[g]] for k = 1..6,
        [g^13] = power[13 mod d], [g^14] = power[14 mod d] (C1 when rem = 0),
     plus traces, cycle types, and literal fixed-line counts.
  2. rebuilds both 36-row tables: F8192-Frobenius classes, t13, #X(F8192) =
     8192^2+1+8192*t13, #F8192-lines = c1 + 13*c13 = c1; t14, #X(F16384) =
     16384^2+1+16384*t14, #F16384-lines = c1 + 2c2 + 7c7 + 14c14, where the
     line counts are also checked as literal fixed points of g^13 / g^14 on
     the 27 lines.  Verifies both partitions, sizes, histograms, t-value sets,
     the 27-line orbit lists, and the full summary/checks/bounds blocks.
  3. verifies the F8192 partition equals the F128 partition and the F2-class
     partition; the F16384 partition equals the F4 square-class partition;
     recomputes the F4-isomorphism closure (25 components) from
     f4_isomorphism_classes.json and checks it equals the claimed closure,
     is a partition of the 36 reps, that every component lies in one
     F16384-Frobenius class (and one F4 square class), and that every
     F16384-Frobenius class is a union of closure components.
  4. checks the bound logic (18 <= N_F8192 <= 36; 10 <= N_F16384 <= 25), the
     subfield arithmetic (13 prime -> only F2 among our fields; divisors of
     14 are 1,2,7,14 -> F4 and F128), and small-q sanity (direct q=2 point
     evaluation for all 36 reps; stored direct q=4,8,16,32,64 rows; stored
     F128 rows for k=7).

Writes only output/verify_f8192_f16384_geometry.json.  Run with:
    uv run --locked python verify_f8192_f16384_geometry.py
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
Q8192 = 8192
Q16384 = 16384
BASE8192 = Q8192 * Q8192 + 1   # 67108865
BASE16384 = Q16384 * Q16384 + 1  # 268435457

INPUT_FILES = [
    "f8192_base_change_geometry.json",
    "f16384_base_change_geometry.json",
    "f2_isomorphism_classes.json",
    "field_spectrum.json",
    "class_power_map.json",
    "f4_isomorphism_classes.json",
    "f4_base_change_geometry.json",
    "f128_base_change_geometry.json",
    "f8_base_change_geometry.json",
    "f16_base_change_geometry.json",
    "f32_base_change_geometry.json",
    "f64_base_change_geometry.json",
]

EXPECTED_POINT_HIST_8192 = {
    67092481: 1, 67100673: 3, 67108865: 8, 67117057: 11,
    67125249: 9, 67133441: 2, 67141633: 1, 67149825: 1}
EXPECTED_LINE_HIST_8192 = {0: 14, 1: 11, 2: 2, 3: 5, 5: 2, 9: 1, 15: 1}
EXPECTED_POINT_HIST_16384 = {
    268402689: 2, 268435457: 2, 268451841: 6, 268468225: 8,
    268484609: 9, 268500993: 7, 268550145: 2}
EXPECTED_LINE_HIST_16384 = {0: 12, 1: 2, 2: 4, 3: 6, 7: 3, 9: 7, 27: 2}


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


def partition_of(mapping, reps):
    by = defaultdict(list)
    for r in reps:
        by[mapping[r]].append(r)
    return {c: sorted(v) for c, v in by.items()}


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
        members = sorted(int(x) for x in grp)
        for x in members[1:]:
            union(idx[members[0]], idx[x])
    byroot = defaultdict(list)
    for r in reps:
        byroot[find(idx[r])].append(r)
    return sorted((sorted(v) for v in byroot.values()), key=lambda v: (-len(v), v))


def check(checks, failures, name, ok, detail=None):
    checks[name] = bool(ok)
    if not ok:
        failures.append({"check": name, "detail": detail})
    return bool(ok)


def main():
    inputs = {name: load_json(name) for name in sorted(set(INPUT_FILES))}
    fs = inputs["field_spectrum.json"]
    iso = inputs["f2_isomorphism_classes.json"]
    cpm = inputs["class_power_map.json"]
    f4 = inputs["f4_isomorphism_classes.json"]
    f4geo = inputs["f4_base_change_geometry.json"]
    f128 = inputs["f128_base_change_geometry.json"]
    g8192 = inputs["f8192_base_change_geometry.json"]
    g16384 = inputs["f16384_base_change_geometry.json"]

    checks = {}
    failures = []
    info = {}

    # ------------------------------------------------------ class dictionary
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
    check(checks, failures, "field_spectrum_25_distinct_class_keys",
          len(key_to_label) == 25)
    check(checks, failures, "field_spectrum_sizes_sum_51840",
          sum(pc[c]["size"] for c in labels) == 51840)
    orders = sorted(set(pc[c]["order"] for c in labels))
    cycle_lengths = sorted(set(d for c in labels for d in pc[c]["cycle_type_27"]))
    allowed_orders = [1, 2, 3, 4, 5, 6, 8, 9, 10, 12]
    allowed_lengths = [1, 2, 3, 4, 5, 6, 8, 9, 10, 12]
    check(checks, failures, "class_orders_are_1_2_3_4_5_6_8_9_10_12",
          orders == allowed_orders, orders)
    check(checks, failures, "cycle_lengths_are_1_2_3_4_5_6_8_9_10_12",
          cycle_lengths == allowed_lengths, cycle_lengths)
    check(checks, failures,
          "no_7_13_14_cycles_anywhere_and_51840_not_divisible_by_7_or_13",
          7 not in cycle_lengths and 13 not in cycle_lengths
          and 14 not in cycle_lengths and 51840 % 7 != 0 and 51840 % 13 != 0,
          {"cycle_lengths": cycle_lengths,
           "51840_mod_7": 51840 % 7, "51840_mod_13": 51840 % 13})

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
    check(checks, failures, "every_group_element_identified_with_a_class",
          unmatched == 0, unmatched)
    ours_sizes = {c: len(group_by_label[c]) for c in labels}
    claimed_sizes = {c: pc[c]["size"] for c in labels}
    check(checks, failures, "class_sizes_equal_field_spectrum",
          ours_sizes == claimed_sizes,
          {c: [ours_sizes[c], claimed_sizes[c]] for c in labels
           if ours_sizes[c] != claimed_sizes[c]})

    # ---------------------- literal powers g^k for all 51840 elements
    POWERS = [1, 2, 3, 4, 5, 6, 7, 8, 12, 13, 14]
    pow_cls = {k: defaultdict(set) for k in POWERS}
    pow_traces = {k: defaultdict(set) for k in POWERS}
    pow_ct = {k: defaultdict(set) for k in POWERS}
    unmatched_powers = 0
    naive13_bad = naive14_bad = g7sq_bad = chain13_bad = chain14_bad = 0

    for p in group:
        p2 = e6.compose(p, p)
        p3 = e6.compose(p2, p)
        p4 = e6.compose(p2, p2)
        p5 = e6.compose(p4, p)
        p6 = e6.compose(p3, p3)
        p7 = e6.compose(p6, p)
        p8 = e6.compose(p4, p4)
        p12 = e6.compose(p6, p6)
        p13 = e6.compose(p12, p)
        p14 = e6.compose(p12, p2)
        # naive repeated composition for 13 and 14
        n13 = p
        for _ in range(12):
            n13 = e6.compose(n13, p)
        n14 = p
        for _ in range(13):
            n14 = e6.compose(n14, p)
        if n13 != p13:
            naive13_bad += 1
        if n14 != p14:
            naive14_bad += 1
        if e6.compose(p7, p7) != p14:
            g7sq_bad += 1
        # independent addition chains g^8 * g^5 and g^8 * g^6
        if e6.compose(p8, p5) != p13:
            chain13_bad += 1
        if e6.compose(p8, p6) != p14:
            chain14_bad += 1
        hs = {1: p, 2: p2, 3: p3, 4: p4, 5: p5, 6: p6, 7: p7,
              8: p8, 12: p12, 13: p13, 14: p14}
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
          "g13_computed_three_ways_agree_all_51840 (naive, g12*g, g8*g5)",
          naive13_bad == 0 and chain13_bad == 0,
          {"naive": naive13_bad, "g8_g5": chain13_bad})
    check(checks, failures,
          "g14_computed_four_ways_agree_all_51840 (naive, g12*g2, g8*g6, (g7)^2)",
          naive14_bad == 0 and chain14_bad == 0 and g7sq_bad == 0,
          {"naive": naive14_bad, "g8_g6": chain14_bad, "g7_squared": g7sq_bad})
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
                        len(pow_ct[k][c])] for c in labels}
           for k in POWERS
           if any(len(pow_cls[k][c]) != 1 or len(pow_traces[k][c]) != 1
                  or len(pow_ct[k][c]) != 1 for c in labels)})

    direct_cls = {k: {c: next(iter(pow_cls[k][c])) if len(pow_cls[k][c]) == 1
                      else None for c in labels} for k in POWERS}
    trace_k = {k: {c: next(iter(pow_traces[k][c]))
                   if len(pow_traces[k][c]) == 1 else None
                   for c in labels} for k in POWERS}
    ctype_k = {k: {c: next(iter(pow_ct[k][c]))
                   if len(pow_ct[k][c]) == 1 else None
                   for c in labels} for k in POWERS}

    direct13, direct14, direct7, direct2 = (direct_cls[13], direct_cls[14],
                                            direct_cls[7], direct_cls[2])
    trace13, trace14 = trace_k[13], trace_k[14]
    ct13, ct14 = ctype_k[13], ctype_k[14]

    g13_identity = all(direct13[c] == c for c in labels)
    g7_identity = all(direct7[c] == c for c in labels)
    check(checks, failures,
          "g13_belongs_to_same_class_for_all_25_classes_identity_map",
          g13_identity, {c: [c, direct13[c]] for c in labels
                         if direct13[c] != c})
    check(checks, failures, "g7_belongs_to_same_class_for_all_25_classes",
          g7_identity, {c: [c, direct7[c]] for c in labels if direct7[c] != c})
    check(checks, failures,
          "g14_class_equals_power2_map_for_all_25_classes",
          all(direct14[c] == cpm["power"]["2"][c] for c in labels),
          {c: [direct14[c], cpm["power"]["2"][c]] for c in labels
           if direct14[c] != cpm["power"]["2"][c]})
    check(checks, failures,
          "g14_class_equals_literal_square_class_and_square_of_g7_class",
          all(direct14[c] == direct2[c] == direct2[direct7[c]]
              for c in labels))
    check(checks, failures,
          "stored_class_power_map_1_to_6_equals_literal_group_powers",
          all(cpm["power"][str(k)][c] == direct_cls[k][c]
              for k in range(1, 7) for c in labels))

    # class from exponent arithmetic: g^n = g^(n mod d), identity when n = 0 mod d
    cls13_mod = {}
    cls14_mod = {}
    rem13 = {}
    rem14 = {}
    for c in labels:
        d = pc[c]["order"]
        k13 = 13 % d
        k14 = 14 % d
        rem13[c] = k13
        rem14[c] = k14
        cls13_mod[c] = "C1" if k13 == 0 else cpm["power"][str(k13)][c]
        cls14_mod[c] = "C1" if k14 == 0 else cpm["power"][str(k14)][c]
    check(checks, failures,
          "literal_g13_class_equals_power_map_at_13_mod_order",
          all(direct13[c] == cls13_mod[c] for c in labels))
    check(checks, failures,
          "literal_g14_class_equals_power_map_at_14_mod_order",
          all(direct14[c] == cls14_mod[c] for c in labels))
    check(checks, failures,
          "13_mod_d_in_0_1_3_4_5_and_14_mod_d_in_0_2_4_5_6_so_stored_map_covers",
          sorted(set(rem13.values())) == [0, 1, 3, 4, 5]
          and sorted(set(rem14.values())) == [0, 2, 4, 5, 6],
          {"13_mod_d": sorted(set(rem13.values())),
           "14_mod_d": sorted(set(rem14.values()))})

    # traces and cycle types of literal powers
    check(checks, failures,
          "trace_g13_equals_class_trace_and_trace_g1_all_25",
          all(trace13[c] == pc[c]["trace"] == trace_k[1][c] for c in labels),
          {c: [trace13[c], pc[c]["trace"], trace_k[1][c]] for c in labels
           if not (trace13[c] == pc[c]["trace"] == trace_k[1][c])})
    check(checks, failures,
          "trace_g14_equals_field_spectrum_trace_of_cls14_all_25",
          all(trace14[c] == pc[direct14[c]]["trace"] for c in labels),
          {c: [trace14[c], pc[direct14[c]]["trace"]] for c in labels
           if trace14[c] != pc[direct14[c]]["trace"]})
    check(checks, failures,
          "cycle_type_g13_equals_class_cycle_type_all_25",
          all(ct13[c] == tuple(sorted(pc[c]["cycle_type_27"], reverse=True))
              for c in labels))
    check(checks, failures,
          "cycle_type_g14_equals_class_cycle_type_of_cls14_all_25",
          all(ct14[c] == tuple(sorted(pc[direct14[c]]["cycle_type_27"],
                                      reverse=True)) for c in labels))

    # ---------------------------------------------------------- F8192 rows
    orbits = iso["orbits"]
    reps = sorted(o["rep"] for o in orbits)
    cls_f2 = {o["rep"]: o["class"] for o in orbits}
    rep_coeffs = {o["rep"]: o["rep_coefficients"] for o in orbits}
    check(checks, failures, "36_f2_orbits_distinct",
          len(reps) == 36 and len(set(reps)) == 36
          and all(c in pc for c in cls_f2.values()))

    def fixed13_of_class(c):
        return ct13[c].count(1)

    def fixed14_of_class(c):
        return ct14[c].count(1)

    pred13 = {}
    pred14 = {}
    fixed_mismatch = []
    for rep in reps:
        cl = cls_f2[rep]
        ct_g = tuple(sorted(pc[cl]["cycle_type_27"], reverse=True))
        # F8192: lines = c1 + 13*c13, and no 13-cycle exists
        c13 = direct13[cl]
        t13 = trace13[cl]
        nl13 = Counter(ct_g).get(1, 0) + 13 * Counter(ct_g).get(13, 0)
        fx13 = fixed13_of_class(cl)
        if not (nl13 == fx13 == fixed_lines_for_power(ct_g, 13)
                == Counter(ct_g).get(1, 0)):
            fixed_mismatch.append({"rep": rep, "formula": nl13, "literal": fx13})
        pred13[rep] = {
            "rep": rep, "class_f2": cl, "class_f8192": c13, "t13": t13,
            "n_points_f8192": BASE8192 + Q8192 * t13,
            "n_lines_f8192": nl13,
        }
        # F16384: lines = c1 + 2*c2 + 7*c7 + 14*c14
        c14 = direct14[cl]
        t14 = trace14[cl]
        cc = Counter(ct_g)
        nl14 = cc.get(1, 0) + 2 * cc.get(2, 0) + 7 * cc.get(7, 0) \
            + 14 * cc.get(14, 0)
        fx14 = fixed14_of_class(cl)
        if not (nl14 == fx14 == fixed_lines_for_power(ct_g, 14)):
            fixed_mismatch.append({"rep": rep, "formula14": nl14,
                                   "literal14": fx14})
        pred14[rep] = {
            "rep": rep, "class_f2": cl, "class_f16384": c14, "t14": t14,
            "n_points_f16384": BASE16384 + Q16384 * t14,
            "n_lines_f16384": nl14,
        }
    check(checks, failures,
          "fixed_line_formulas_equal_literal_fixed_points_g13_g14_all_36",
          not fixed_mismatch, fixed_mismatch[:10])

    # row-by-row comparison with claimed files
    def compare_rows(claimed_rows, pred, name):
        by_rep = defaultdict(list)
        for row in claimed_rows:
            by_rep[row["rep"]].append(row)
        ok = (len(claimed_rows) == 36 and len(by_rep) == 36
              and sorted(by_rep) == reps)
        mismatches = []
        for rep in reps:
            row = by_rep.get(rep, [{}])[0]
            for field, val in pred[rep].items():
                if row.get(field) != val:
                    mismatches.append({"rep": rep, "field": field,
                                       "claimed": row.get(field),
                                       "ours": val})
        check(checks, failures, name + "_are_36_unique_reps_equal_f2_reps", ok)
        check(checks, failures, name + "_all_36_rows_match_claim_every_field",
              not mismatches, mismatches[:15])
        return by_rep

    by_rep13 = compare_rows(g8192["rows"], pred13, "f8192_rows")
    by_rep14 = compare_rows(g16384["rows"], pred14, "f16384_rows")

    # ---------------- F8192 partition / histograms / summary
    part13 = partition_of({r: pred13[r]["class_f8192"] for r in reps}, reps)
    sizes13 = {c: len(v) for c, v in part13.items()}
    claimed13 = g8192["f8192_frobenius_classes"]
    claimed_part13 = {c: sorted(v) for c, v in
                      claimed13["class_to_reps"].items()}
    check(checks, failures, "f8192_frobenius_partition_matches_claim",
          part13 == claimed_part13
          and sizes13 == {k: int(v) for k, v in claimed13["sizes"].items()}
          and claimed13["n"] == len(part13),
          {"ours_sizes": sizes13, "claimed_sizes": claimed13["sizes"]})
    check(checks, failures, "eighteen_f8192_frobenius_classes",
          len(part13) == 18, sizes13)

    part_f2 = partition_of({r: cls_f2[r] for r in reps}, reps)
    check(checks, failures, "f8192_partition_equals_f2_class_partition",
          part13 == part_f2)
    claimed_part128 = {c: sorted(v) for c, v in
                       f128["f128_frobenius_classes"]["class_to_reps"].items()}
    check(checks, failures, "f8192_partition_equals_stored_f128_partition",
          part13 == claimed_part128
          and f128["f128_frobenius_classes"]["n"] == len(part13)
          and sizes13 == {k: int(v) for k, v in
                          f128["f128_frobenius_classes"]["sizes"].items()})
    check(checks, failures, "claim_flags_g13_identity_and_partition_equal_f128",
          g8192.get("g13_class_identity_map") is True
          and g8192.get("partition_equals_f128") is True)

    point_hist13 = dict(Counter(pred13[r]["n_points_f8192"] for r in reps))
    line_hist13 = dict(Counter(pred13[r]["n_lines_f8192"] for r in reps))
    check(checks, failures, "f8192_point_histogram_matches_claim_and_expected",
          point_hist13 == {int(k): int(v) for k, v in
                           g8192["point_count_histogram"].items()}
          == EXPECTED_POINT_HIST_8192,
          {"ours": point_hist13})
    check(checks, failures, "f8192_line_histogram_matches_claim_and_expected",
          line_hist13 == {int(k): int(v) for k, v in
                          g8192["line_count_histogram"].items()}
          == EXPECTED_LINE_HIST_8192,
          {"ours": line_hist13})

    t13_values = sorted(set(pred13[r]["t13"] for r in reps))
    orbits27_13 = sorted(r for r in reps if pred13[r]["n_lines_f8192"] == 27)
    exp_sum13 = {
        "t13_values": t13_values,
        "min_points": min(pred13[r]["n_points_f8192"] for r in reps),
        "max_points": max(pred13[r]["n_points_f8192"] for r in reps),
        "n_orbits_with_27_f8192_lines": len(orbits27_13),
        "orbits_with_27_f8192_lines": orbits27_13,
        "lower_bound_f8192_classes": len(part13),
        "upper_bound_f8192_classes": 36,
    }
    check(checks, failures,
          "f8192_summary_exact (t13_values -2..5; no 27-line orbits)",
          g8192["summary"] == exp_sum13
          and t13_values == [-2, -1, 0, 1, 2, 3, 4, 5]
          and orbits27_13 == [],
          {"claimed": g8192["summary"], "ours": exp_sum13})
    check(checks, failures,
          "f8192_27_line_orbits_are_exactly_identity_frobenius_class_C1",
          orbits27_13 == sorted(r for r in reps
                                if pred13[r]["class_f8192"] == "C1")
          == [],
          orbits27_13)
    check(checks, failures, "f8192_claim_checks_block_all_true",
          all(v is True for v in g8192["checks"].values())
          and g8192["q_from"] == 2 and g8192["q_to"] == 8192
          and g8192["n_f2_orbits"] == 36,
          g8192["checks"])

    # ---------------- F16384 partition / histograms / summary
    part14 = partition_of({r: pred14[r]["class_f16384"] for r in reps}, reps)
    sizes14 = {c: len(v) for c, v in part14.items()}
    claimed14 = g16384["f16384_frobenius_classes"]
    claimed_part14 = {c: sorted(v) for c, v in
                      claimed14["class_to_reps"].items()}
    check(checks, failures, "f16384_frobenius_partition_matches_claim",
          part14 == claimed_part14
          and sizes14 == {k: int(v) for k, v in claimed14["sizes"].items()}
          and claimed14["n"] == len(part14),
          {"ours_sizes": sizes14, "claimed_sizes": claimed14["sizes"]})
    check(checks, failures, "ten_f16384_frobenius_classes",
          len(part14) == 10, sizes14)

    # F4 square-class partition from the F4 geometry rows
    f4rows = {r["rep"]: r for r in f4geo["rows"]}
    sq_part = partition_of({r: f4rows[r]["square_class_f4"] for r in reps}, reps)
    f4geo_part = {c["square_class"]: sorted(int(x) for x in c["reps"])
                  for c in f4geo["partition_by_square_class"]}
    check(checks, failures,
          "f16384_partition_equals_f4_square_class_partition_and_power2_image",
          part14 == sq_part == f4geo_part
          and all(f4rows[r]["square_class_f4"] == direct2[cls_f2[r]]
                  == direct14[cls_f2[r]] for r in reps))
    check(checks, failures,
          "f4_square_rows_counts_and_classes_match_small_q_t2",
          all(f4rows[r]["n_points_f4"] == 17 + 4 * trace_k[2][cls_f2[r]]
              and f4rows[r]["n_lines_f4"]
              == fixed_lines_for_power(tuple(sorted(pc[cls_f2[r]]
                                                    ["cycle_type_27"],
                                                    reverse=True)), 2)
              and f4rows[r]["square_class_f4"] == direct2[cls_f2[r]]
              for r in reps))

    point_hist14 = dict(Counter(pred14[r]["n_points_f16384"] for r in reps))
    line_hist14 = dict(Counter(pred14[r]["n_lines_f16384"] for r in reps))
    check(checks, failures, "f16384_point_histogram_matches_claim_and_expected",
          point_hist14 == {int(k): int(v) for k, v in
                           g16384["point_count_histogram"].items()}
          == EXPECTED_POINT_HIST_16384,
          {"ours": point_hist14})
    check(checks, failures, "f16384_line_histogram_matches_claim_and_expected",
          line_hist14 == {int(k): int(v) for k, v in
                          g16384["line_count_histogram"].items()}
          == EXPECTED_LINE_HIST_16384,
          {"ours": line_hist14})

    t14_values = sorted(set(pred14[r]["t14"] for r in reps))
    orbits27_14 = sorted(r for r in reps if pred14[r]["n_lines_f16384"] == 27)
    exp_sum14 = {
        "t14_values": t14_values,
        "min_points": min(pred14[r]["n_points_f16384"] for r in reps),
        "max_points": max(pred14[r]["n_points_f16384"] for r in reps),
        "n_orbits_with_27_f16384_lines": len(orbits27_14),
        "orbits_with_27_f16384_lines": orbits27_14,
        "lower_bound_f16384_classes": len(part14),
        "upper_bound_f16384_classes": 25,
    }
    check(checks, failures,
          "f16384_summary_exact (t14_values -2..7; 27-line orbits)",
          g16384["summary"] == exp_sum14
          and t14_values == [-2, 0, 1, 2, 3, 4, 7]
          and orbits27_14 == [66880, 66881],
          {"claimed": g16384["summary"], "ours": exp_sum14})
    check(checks, failures,
          "f16384_27_line_orbits_are_exactly_identity_frobenius_class_C1",
          orbits27_14 == sorted(r for r in reps
                                if pred14[r]["class_f16384"] == "C1")
          and len(orbits27_14) == 2,
          orbits27_14)
    check(checks, failures, "f16384_claim_checks_block_all_true",
          all(v is True for v in g16384["checks"].values())
          and g16384["q_from"] == 2 and g16384["q_to"] == 16384
          and g16384["n_f2_orbits"] == 36,
          g16384["checks"])

    # ------------------------------------------ F4 closure for F16384
    f4_groups = [sorted(int(x) for x in c["members"])
                 for c in f4["f4_isomorphism_classes"]]
    flat = [x for grp in f4_groups for x in grp]
    check(checks, failures, "f4_isomorphism_25_classes_partition_36_reps",
          len(f4_groups) == 25
          and f4["n_f4_isomorphism_classes"] == 25
          and sorted(flat) == reps and len(flat) == len(set(flat)),
          {"n_groups": len(f4_groups), "n_flat": len(flat)})
    closure = union_closure(f4_groups, reps)
    claimed_closure = g16384["isomorphism_closure"]
    claimed_components = [sorted(int(x) for x in c)
                          for c in claimed_closure["components"]]
    check(checks, failures,
          "f4_closure_25_components_equals_claimed_components_and_partition",
          len(closure) == 25 and closure == claimed_components
          and claimed_closure["n_components"] == 25
          and partition_set(closure) == partition_set(f4_groups),
          {"ours_n": len(closure),
           "claimed_n": claimed_closure["n_components"],
           "exact_list_equal": closure == claimed_components})
    inside14 = [list(grp) for grp in closure
                if len({pred14[r]["class_f16384"] for r in grp}) != 1]
    check(checks, failures,
          "every_f4_closure_component_inside_one_f16384_frobenius_class",
          not inside14 and claimed_closure
          ["each_component_inside_one_f16384_frobenius_class"] is True,
          inside14[:5])
    inside_sq = [list(grp) for grp in closure
                 if len({f4rows[r]["square_class_f4"] for r in grp}) != 1]
    check(checks, failures,
          "every_f4_closure_component_inside_one_f4_square_class",
          not inside_sq, inside_sq[:5])

    # each F16384-Frobenius class is a union of closure components
    comps_by_class = defaultdict(list)
    for grp in closure:
        comps_by_class[pred14[grp[0]]["class_f16384"]].append(grp)
    union_ok = (set(comps_by_class) == set(part14)
                and all(sorted(x for grp in comps_by_class[c] for x in grp)
                        == part14[c] for c in part14))
    check(checks, failures,
          "each_f16384_frobenius_class_is_union_of_f4_closure_components",
          union_ok,
          {"classes_without_components":
               sorted(set(part14) - set(comps_by_class)),
           "n_components_per_class": {c: len(v) for c, v in
                                      sorted(comps_by_class.items())}})
    closure_sizes = sorted((len(g) for g in closure), reverse=True)
    info["closure"] = {
        "n_components": len(closure),
        "component_sizes": closure_sizes,
        "components": closure,
        "matches_claim": closure == claimed_components,
        "every_component_inside_one_f16384_class": not inside14,
        "every_component_inside_one_f4_square_class": not inside_sq,
        "n_components_per_f16384_class": {c: len(v) for c, v in
                                          sorted(comps_by_class.items())},
    }

    # ---------------------------------------------------------- bounds logic
    b13 = g8192["bounds_f8192_classes"]
    b14 = g16384["bounds_f16384_classes"]
    check(checks, failures,
          "f8192_bounds_18_le_N_le_36_match_recomputed_lower_and_upper",
          b13["lower"] == len(part13) == 18
          and b13["upper"] == len(reps) == 36
          and b13["lower"] <= b13["upper"]
          and g8192["summary"]["lower_bound_f8192_classes"] == 18
          and g8192["summary"]["upper_bound_f8192_classes"] == 36,
          {"lower": len(part13), "upper": len(reps), "claimed": b13})
    check(checks, failures,
          "f16384_bounds_10_le_N_le_25_match_recomputed_lower_and_closure",
          b14["lower"] == len(part14) == 10
          and b14["upper"] == len(closure) == 25
          and b14["lower"] <= b14["upper"] <= len(reps)
          and g16384["summary"]["lower_bound_f16384_classes"] == 10
          and g16384["summary"]["upper_bound_f16384_classes"] == 25,
          {"lower": len(part14), "upper": len(closure), "claimed": b14})
    check(checks, failures,
          "bounds_validity_nesting:_f4_closure_finer_than_f16384_classes",
          not inside14 and union_ok and len(part14) <= len(closure)
          and len(part13) <= len(reps))
    check(checks, failures, "claim_bounds_blocks_use_18_36_and_10_25",
          b13["statement"].startswith("18 <= N_F8192 <= 36")
          and b14["statement"].startswith("10 <= N_F16384 <= 25"))

    info["f8192"] = {
        "n_classes": len(part13),
        "sizes": sizes13,
        "partition": part13,
        "point_histogram": {str(k): v for k, v in
                            sorted(point_hist13.items())},
        "line_histogram": {str(k): v for k, v in
                           sorted(line_hist13.items())},
        "t13_values": t13_values,
        "orbits_with_27_lines": orbits27_13,
        "equals_f2_class_partition": part13 == part_f2,
        "equals_f128_partition": part13 == claimed_part128,
        "g13_identity_map": g13_identity,
        "rows_checked": len(pred13),
        "all_rows_match_claim": all(by_rep13[r][0] == pred13[r] for r in reps),
        "bounds": {"lower": len(part13), "upper": len(reps),
                   "claimed": {"lower": b13["lower"], "upper": b13["upper"]}},
    }
    info["f16384"] = {
        "n_classes": len(part14),
        "sizes": sizes14,
        "partition": part14,
        "point_histogram": {str(k): v for k, v in
                            sorted(point_hist14.items())},
        "line_histogram": {str(k): v for k, v in
                           sorted(line_hist14.items())},
        "t14_values": t14_values,
        "orbits_with_27_lines": orbits27_14,
        "equals_f4_square_partition": part14 == sq_part,
        "rows_checked": len(pred14),
        "all_rows_match_claim": all(by_rep14[r][0] == pred14[r] for r in reps),
        "bounds": {"lower": len(part14), "upper": len(closure),
                   "claimed": {"lower": b14["lower"], "upper": b14["upper"]}},
    }
    info["frobenius"] = {
        "exponents": [13, 14],
        "g13_identity_map": g13_identity,
        "g7_identity_map": g7_identity,
        "cls13_by_class": {c: direct13[c] for c in labels},
        "cls14_by_class": {c: direct14[c] for c in labels},
        "cls14_equals_power2_map": all(direct14[c] == cpm["power"]["2"][c]
                                       for c in labels),
        "cls13_from_13_mod_order": cls13_mod,
        "cls14_from_14_mod_order": cls14_mod,
        "trace13_equals_trace1": all(trace13[c] == trace_k[1][c]
                                     for c in labels),
        "trace14_equals_trace_of_cls14": all(
            trace14[c] == pc[direct14[c]]["trace"] for c in labels),
        "cycle_type_g13_equals_g1": all(
            ct13[c] == tuple(sorted(pc[c]["cycle_type_27"], reverse=True))
            for c in labels),
        "cycle_type_g14_equals_g2": all(
            ct14[c] == ctype_k[2][c] for c in labels),
        "t13_by_class": trace13,
        "t14_by_class": trace14,
        "cycle_type_of_g13_by_class": {c: list(ct13[c]) for c in labels},
        "cycle_type_of_g14_by_class": {c: list(ct14[c]) for c in labels},
        "g13_power_agreement": {"naive_bad": naive13_bad,
                                "g8_g5_bad": chain13_bad},
        "g14_power_agreement": {"naive_bad": naive14_bad,
                                "g8_g6_bad": chain14_bad,
                                "g7_squared_bad": g7sq_bad},
    }

    # ------------------------------------------------------------ subfields
    crit13 = {d: ((2 ** 13 - 1) % (2 ** d - 1) == 0)
              for d in range(1, 14)}
    crit14 = {d: ((2 ** 14 - 1) % (2 ** d - 1) == 0)
              for d in range(1, 15)}
    div13 = [d for d in range(1, 14) if 13 % d == 0]
    div14 = [d for d in range(1, 15) if 14 % d == 0]
    contained13 = ["F%d" % (2 ** d) for d in div13]
    contained14 = ["F%d" % (2 ** d) for d in div14]
    our_fields_contained13 = ["F%d" % (2 ** d) for d in range(1, 13)
                              if 13 % d == 0]
    our_fields_contained14 = ["F%d" % (2 ** d) for d in range(1, 13)
                              if 14 % d == 0]
    check(checks, failures, "13_is_prime_and_subfields_of_F8192_are_F2_F8192",
          div13 == [1, 13] and contained13 == ["F2", "F8192"]
          and our_fields_contained13 == ["F2"]
          and all(crit13[d] == (13 % d == 0) for d in range(1, 14)),
          {"divisors": div13, "contained": contained13,
           "our_fields_contained": our_fields_contained13})
    check(checks, failures,
          "14_divisors_1_2_7_14_subfields_F4_F128_and_not_F8_etc",
          div14 == [1, 2, 7, 14]
          and contained14 == ["F2", "F4", "F128", "F16384"]
          and our_fields_contained14 == ["F2", "F4", "F128"]
          and all(crit14[d] == (14 % d == 0) for d in range(1, 15))
          and 14 % 2 == 0 and 14 % 7 == 0 and 14 % 4 != 0,
          {"divisors": div14, "contained": contained14,
           "our_fields_contained": our_fields_contained14,
           "F4_in_F16384": 14 % 2 == 0, "F128_in_F16384": 14 % 7 == 0,
           "F8_not_in": 14 % 3 != 0, "F16_not_in": 14 % 4 != 0})

    # ----------------------------------------------------- small-q sanity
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
        t1 = trace_k[1][cls_f2[rep]]
        if cnt != 5 + 2 * t1:
            f2_mismatch.append({"rep": rep, "count": cnt,
                                "5_plus_2_t1": 5 + 2 * t1})
    f2_hist = dict(Counter(f2_counts[r] for r in reps))
    check(checks, failures,
          "q2_direct_15_point_counts_equal_5_plus_2_t1_all_36",
          not f2_mismatch, f2_mismatch[:8])
    small_q = {"2": {
        "source": "own direct evaluation at all 15 points of PG(3,2)",
        "point_histogram": {str(k): v for k, v in sorted(f2_hist.items())},
        "all_36_match": not f2_mismatch,
        "all_36_point_counts_are_even": all(v % 2 == 0 for v in f2_counts.values()),
    }}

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
            t = trace_k[k][cl]
            expected_points = q * q + 1 + q * t
            if row.get(pts_key) != expected_points:
                point_mism.append({"rep": rep, "stored": row.get(pts_key),
                                   "formula": expected_points, "t": t})
            ct_g = tuple(sorted(pc[cl]["cycle_type_27"], reverse=True))
            expected_lines = fixed_lines_for_power(ct_g, k)
            if row.get(lines_key) != expected_lines:
                line_mism.append({"rep": rep, "stored": row.get(lines_key),
                                  "formula": expected_lines})
            if row.get(cls_key) != direct_cls[k][cl]:
                class_mism.append({"rep": rep, "stored": row.get(cls_key),
                                   "literal_power_class": direct_cls[k][cl]})
        ok = not point_mism and not line_mism and not class_mism
        check(checks, failures,
              "q%d_stored_direct_points_lines_and_class_match_formula" % q,
              ok, {"points": point_mism[:6], "lines": line_mism[:6],
                   "classes": class_mism[:6]})
        small_q[str(q)] = {"source": "stored direct counts in " + fname,
                           "k": k, "rows_checked": len(reps),
                           "all_36_match": ok}

    # stored F128 rows (k=7; same identity-map phenomenon as k=13)
    f128_rows = {r["rep"]: r for r in f128["rows"]}
    f128_bad = []
    for rep in reps:
        row = f128_rows[rep]
        cl = cls_f2[rep]
        t7 = trace_k[7][cl]
        if not (row.get("t7") == t7
                and row.get("n_points_f128") == 128 * 128 + 1 + 128 * t7
                and row.get("n_lines_f128")
                == fixed_lines_for_power(tuple(sorted(pc[cl]["cycle_type_27"],
                                                      reverse=True)), 7)
                and row.get("class_f128") == direct_cls[7][cl]
                and row.get("class_f2") == cl):
            f128_bad.append(rep)
    check(checks, failures,
          "f128_stored_rows_agree_with_literal_g7_all_36 (k=7 analog)",
          len(f128_rows) == 36 and not f128_bad, f128_bad[:10])
    small_q["128"] = {"source": "stored rows in f128_base_change_geometry.json",
                      "k": 7, "rows_checked": len(reps),
                      "all_36_match": not f128_bad}
    info["small_q"] = small_q

    # ---------------------------------------------------------- verdict
    agreement = not failures
    out = {
        "verifier": "verify_f8192_f16384_geometry.py",
        "targets": ["output/f8192_base_change_geometry.json",
                    "output/f16384_base_change_geometry.json"],
        "claim": "F_8192 (degree 13): g^13 ~ g all 25 classes, 18 Frob classes, "
                 "point hist {67092481:1,...}, no 27-line orbits, 18<=N<=36; "
                 "F_16384 (degree 14): cls(g^14)=power[2][cls], 10 Frob classes, "
                 "27-line orbits [66880,66881], F4 closure 25, 10<=N<=25",
        "verdict": "agreement" if agreement else "discrepancies",
        "agreement": agreement,
        "n_checks": len(checks),
        "n_failed": len(failures),
        "checks": checks,
        "failures": failures,
        "fields": {
            "F8192": {"q": Q8192, "degree_over_F2": 13,
                      "q_squared_plus_1": BASE8192},
            "F16384": {"q": Q16384, "degree_over_F2": 14,
                       "q_squared_plus_1": BASE16384},
        },
        "group": {
            "order": len(group),
            "class_count": len(labels),
            "class_sizes_match_field_spectrum": ours_sizes == claimed_sizes,
            "unmatched_elements": unmatched,
            "element_class_size_by_label": ours_sizes,
            "class_orders": {c: pc[c]["order"] for c in labels},
            "cycle_lengths": cycle_lengths,
        },
        "frobenius_powers": info["frobenius"],
        "f8192_partition": info["f8192"],
        "f16384_partition": info["f16384"],
        "closure": info["closure"],
        "subfields": {
            "F8192": {"degree": 13, "divisors_of_13": div13,
                      "contained": contained13,
                      "contained_among_our_fields": our_fields_contained13,
                      "divisibility_criterion_2d_minus_1_divides_2to13_minus_1":
                          crit13},
            "F16384": {"degree": 14, "divisors_of_14": div14,
                       "contained": contained14,
                       "contained_among_our_fields": our_fields_contained14,
                       "F4_subset": 14 % 2 == 0, "F128_subset": 14 % 7 == 0,
                       "F8_subset": 14 % 3 == 0, "F16_subset": 14 % 4 == 0,
                       "divisibility_criterion_2d_minus_1_divides_2to14_minus_1":
                           crit14},
        },
        "small_q": info["small_q"],
        "inputs_sha256": {name: sha256_file(name)
                          for name in sorted(set(INPUT_FILES))},
        "flaws_considered": [
            "Values at q=8192/16384 are formula-based: #X(F_q)=q^2+1+q*Tr(Frob_q) "
            "and #lines(F_q)=#Fix(Frob_q on 27 lines); no direct 67M/268M point "
            "enumeration. The formula machinery is checked at q=2 (own direct "
            "PG(3,2) evaluation) and against stored direct counts at q=4,8,16,32,64 "
            "and stored F128 rows.",
            "F8192 upper bound 36 is trivial (F2-isomorphisms persist, F2 subset "
            "F8192); no F8192-isomorphism computation beyond F2 is available. "
            "The claim only asserts 18<=N<=36, not equality.",
            "F16384 upper bound 25 uses only the F4-isomorphism closure. Since "
            "F128 is also a subfield of F16384 (7|14), F128-isomorphisms persist "
            "too and could give a tighter upper bound, but F128 isomorphism "
            "classes were not computed; 25 stays valid and non-tight.",
            "The F16384 line formula c1+2c2+7c7+14c14 includes c7,c14, but "
            "W(E6) has order 51840 (not divisible by 7), and the observed 27-line "
            "cycle lengths are {1,2,3,4,5,6,8,9,10,12}; so c7=c14=0 and the "
            "formula reduces to c1+2c2. Verified on all 25 classes and literally "
            "on all 51840 elements' g^14 cycle types.",
            "For F8192 the 'no 13-cycles' claim holds because orders are at most "
            "12 and 13 is prime; g^13~g also forces the cycle type of g^13 to "
            "equal that of g, so #lines=c1 directly. Both checked literally.",
            "The g^13 identity map is not a generic exponent fact; it is specific "
            "to the occurring orders: 13 mod d in {0,1,3,4,5} and the power maps "
            "3,4,5 happen to fix all classes involved. Verified by literal "
            "g^13 for all 51840 elements, independently of the stored power map.",
            "cls14=power[2] relies on g^7~g for every class; verified literally "
            "for all 51840 elements (both g^7 and g^14), and cls(g^14) also "
            "matches power[14 mod d] and the literal square class g^2 for all "
            "25 classes.",
            "The F4 closure is a transitive closure of F4-isomorphism classes; "
            "isomorphisms over F4 persist over F16384 since F4 subset F16384. "
            "The 25 components are a partition of the 36 F2 reps and each lies "
            "inside one F16384-Frobenius class, consistent with lower<=upper.",
            "The two partitions coincide with smaller-field data only because "
            "g^7~g and g^13~g: F8192 partition = F2-class partition = stored "
            "F128 partition; F16384 partition = F4 square-class partition. "
            "These are checks, not assumptions.",
        ],
    }
    with open(os.path.join(OUT, "verify_f8192_f16384_geometry.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")

    print("checks: %d, failed: %d" % (len(checks), len(failures)))
    for f in failures:
        print("FAIL:", f["check"], str(f["detail"])[:500])
    print("F8192 classes:", sizes13, "t13:", t13_values)
    print("  point hist:", point_hist13)
    print("  line hist:", line_hist13, "27-orbits:", orbits27_13)
    print("F16384 classes:", sizes14, "t14:", t14_values)
    print("  point hist:", point_hist14)
    print("  line hist:", line_hist14, "27-orbits:", orbits27_14)
    print("F4 closure:", len(closure), closure_sizes)
    print("bounds: %d <= N_F8192 <= %d ; %d <= N_F16384 <= %d"
          % (len(part13), len(reps), len(part14), len(closure)))
    print("subfields: F8192->", our_fields_contained13,
          " F16384->", our_fields_contained14)
    print("verdict:", out["verdict"])
    return 0 if agreement else 1


if __name__ == "__main__":
    sys.exit(main())
